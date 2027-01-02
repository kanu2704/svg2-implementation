"""Models. Every model is an object with ask(system, user, images, info) -> {"text", "usage"}.

  agy/<name>     Gemini through the local `agy` program, using Aditi's cli_backend.py (--aditi_repo)
  sim            reads the true labels instead of the pictures (perfect reader); no calls, for testing
  sim:0.3:0.05   the same, but misses 30% of what is there and invents 5% of what is not
  anything else  a server that speaks the OpenAI chat format (vLLM, hosted): QWEN_BASE_URL, QWEN_API_KEY
"""
import hashlib
import json
import os
import random
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

# Aditi's repo: this folder itself if the agent runs inside it, else the folder next to ours
ADITI = "." if Path("cli_backend.py").is_file() else "../scenegraphgeneration-reactframework"


class CallFailed(Exception):
    pass


class QuotaReached(CallFailed):
    """The account's allowance is used up: stop, and go on later."""


def is_notice(text):
    """agy sends its own errors as an ordinary reply that starts with a warning sign. That is never the model's answer."""
    return (text or "").lstrip().startswith("\u26a0")


def damaged(result):
    """True if an agy error was stored as an answer in this result (by earlier code)."""
    return any(not e.get("blocked") and (is_notice(e["reply"]) or is_notice(e.get("repair_reply"))) for e in result["log"])


BLOCKED = "blocked by content safety filters"       # what agy answers when the provider refuses a request


class Agy:
    def __init__(self, name, aditi_repo):
        if not (Path(aditi_repo) / "cli_backend.py").is_file():
            raise SystemExit(f"cli_backend.py not found in {aditi_repo}: pass --aditi_repo <folder of Aditi's repo>")
        sys.path.append(str(Path(aditi_repo).resolve()))
        from cli_backend import AgyBackend
        self.slug = name.split("/", 1)[1]
        self.settings = {"model": name}
        self.backend = AgyBackend(transport="acp")
        if not self.backend.start():
            raise SystemExit(f"agy did not start: {self.backend.last_error}")

    def ask(self, system, user, images, info=None):
        r = self.backend.generate(prompt=user, model_id=self.slug, system_instruction=system, timeout_secs=600,
                                  images=[{"data": b, "mimeType": "image/jpeg"} for b in images] or None)
        return {"text": r.get("text") or "", "usage": r.get("usage") or {}}

    def close(self):
        self.backend.shutdown()


class OpenAIStyle:
    def __init__(self, name, thinking):
        self.url = os.environ.get("QWEN_BASE_URL", "http://localhost:8000/v1").rstrip("/") + "/chat/completions"
        self.key = os.environ.get("QWEN_API_KEY", "")
        # Same temperature as Aditi's Hydrogen runs. Low thinking = the closest match to gemini-4-hydrogen-low.
        self.settings = {"model": name, "temperature": 0.2, "max_tokens": 32768}
        if thinking == "off":
            self.settings["chat_template_kwargs"] = {"enable_thinking": False}
        else:
            self.settings["reasoning_effort"] = thinking

    def ask(self, system, user, images, info=None):
        content = [{"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b}"}} for b in images]
        body = {**self.settings, "messages": [{"role": "system", "content": system},
                                              {"role": "user", "content": content + [{"type": "text", "text": user}]}]}
        head = {"Content-Type": "application/json", **({"Authorization": f"Bearer {self.key}"} if self.key else {})}
        try:
            with urllib.request.urlopen(urllib.request.Request(self.url, json.dumps(body).encode(), head), timeout=900) as f:
                r = json.load(f)
        except urllib.error.HTTPError as e:
            raise CallFailed(f"HTTP {e.code}: {e.read()[:500].decode(errors='replace')}") from None
        text = r["choices"][0]["message"].get("content") or ""
        return {"text": text.rsplit("</think>", 1)[-1], "usage": r.get("usage") or {},
                "finish": r["choices"][0].get("finish_reason")}

    def close(self):
        pass


class Sim:
    """Answers from the true labels, through the same prompts, replies and parsing as a real model."""

    def __init__(self, name):
        p = [float(x) for x in name.split(":")[1:]] + [0.0, 0.0]
        self.miss, self.invent = p[0], p[1]
        self.settings = {"model": name}

    def ask(self, system, user, images, info=None):
        rec, rng = info["record"], lambda *k: random.Random(repr((rec["id"], info["kind"]) + k)).random()
        ids = {o: f"E{i + 1}" for i, o in enumerate(rec["objects"])}

        def says(i, t):
            on = any(a <= t <= b for a, b in rec["relations"][i][3])
            return rng(i, t) >= self.miss if on else rng(i, t) < self.invent
        if info["kind"] == "check":
            num = {(ids[s], p, ids[o]): i for i, (s, p, o, _) in enumerate(rec["relations"])}
            frames = [{"t": t, "yes": [info["rid"][k] for k in ks if says(num[k], t)],
                       "no": [info["rid"][k] for k in ks if not says(num[k], t)]} for t, ks in info["questions"].items()]
            return {"text": json.dumps({"frames": frames}), "usage": {}}
        frames = [{"t": t, "visible": list(ids.values()),
                   "relations": [[ids[s], p, ids[o]] for i, (s, p, o, _) in enumerate(rec["relations"]) if says(i, t)]}
                  for t in info["times"]]
        new = [{"id": ids[o], "category": c, "looks": ""} for o, c in rec["objects"].items()] if info["part"] == 1 else []
        return {"text": json.dumps({"new_entities": new, "frames": frames}), "usage": {}}

    def close(self):
        pass


class Cached:
    """Adds a disk cache and retries. The same question is never paid for twice, so a stopped run continues where it
    was, and base and double_check share the very same first reading (the comparison is then only the check)."""

    def __init__(self, model, folder, tries=5):
        self.model, self.folder, self.tries = model, Path(folder), tries
        self.settings, self.blind = model.settings, isinstance(model, Sim)      # blind: needs no pictures
        self.locks, self.guard = {}, threading.Lock()
        self.quota = None                            # the message, once the allowance is used up

    def ask(self, system, user, images, info=None):
        h = hashlib.sha256(json.dumps([self.settings, system, user], sort_keys=True).encode())
        for b in images:
            h.update(b.encode())
        if self.blind:
            return {**self.model.ask(system, user, images, info), "seconds": 0, "cached": False, "call": h.hexdigest()[:16]}
        key = h.hexdigest()
        path = self.folder / key[:2] / f"{key}.json"
        with self.guard:
            lock = self.locks.setdefault(key, threading.Lock())
        with lock:
            if path.is_file():
                old = json.loads(path.read_text())
                if not is_notice(old["text"]):       # earlier code stored such notices: ask again
                    return {**old, "cached": True, "call": key[:16]}
            for n in range(self.tries):
                if self.quota:
                    raise QuotaReached(self.quota)
                t0 = time.time()
                try:
                    r = self.model.ask(system, user, images, info)
                    if BLOCKED in r["text"][:200]:       # tried twice, never stored; the frames stay unread and are reported
                        if n == 0:
                            continue
                        return {**r, "blocked": True, "seconds": round(time.time() - t0, 1), "cached": False, "call": key[:16]}
                    if is_notice(r["text"]):
                        raise CallFailed(r["text"].strip())
                    if not r["text"].strip():
                        raise CallFailed("empty reply")
                    break
                except Exception as e:
                    if "quota reached" in str(e).lower():
                        self.quota = str(e)[:300]
                        raise QuotaReached(self.quota) from e
                    final = n + 1 == self.tries or any(c in str(e) for c in ("HTTP 400", "HTTP 401", "HTTP 403", "HTTP 404"))
                    print(f"  call failed ({type(e).__name__}: {str(e)[:200]})" + ("" if final else ", trying again"), flush=True)
                    if final:
                        raise CallFailed(str(e)) from e
                    time.sleep(min(60, 4 * 2 ** n))
            r["seconds"] = round(time.time() - t0, 1)
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix(f".{threading.get_ident()}")
            tmp.write_text(json.dumps(r))
            tmp.replace(path)
            return {**r, "cached": False, "call": key[:16]}

    def close(self):
        self.model.close()


def make(name, cache, aditi_repo=ADITI, thinking="low"):
    m = Sim(name) if name.split(":")[0] == "sim" else Agy(name, aditi_repo) if name.startswith("agy/") else OpenAIStyle(name, thinking)
    return Cached(m, cache)
