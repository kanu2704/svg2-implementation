"""One video: choose frames, read them 16 at a time, fill the notebook, double-check the turning points, write the graph.

  base          even frames + notebook
  double_check  base, then every frame next to a turning point is asked about once more;
                where the two answers disagree the mark becomes "?"                       (default)
  change_map    base, but half of the frames go to moments where the picture changes      (ablation)
All three look at the same number of different frames. double_check shows some of them a second time.
"""
import json
import re

from . import frames as F
from . import prompts as P
from .notebook import Notebook, nearest

METHODS = ("base", "double_check", "change_map")


def parse(text):
    """The JSON object in a reply, or None."""
    text = re.sub(r"```(?:json)?", "", text or "")
    i, j = text.find("{"), text.rfind("}")
    try:
        d = json.loads(text[i:j + 1]) if 0 <= i < j else None
    except json.JSONDecodeError:
        return None
    return d if isinstance(d, dict) and isinstance(d.get("frames"), list) else None


def ask(model, system, user, images, info, log):
    """One call, one repair call if the reply is not JSON. Everything sent and received goes into the log."""
    r = model.ask(system, user, images, info)
    if r.get("blocked"):                            # the provider refused these pictures: nothing to read or repair
        log.append({"kind": info["kind"], "times": info["times"], "prompt": user, "reply": r["text"], "images": len(info["times"]), "usage": r.get("usage"),
                    "parsed": False, "blocked": True})
        return {}, log[-1]
    reply = parse(r["text"])
    entry = {"kind": info["kind"], "times": info["times"], "prompt": user, "reply": r["text"], "images": len(info["times"]),
             **{k: r.get(k) for k in ("usage", "seconds", "cached", "call", "finish")}, "parsed": reply is not None}
    if reply is None:
        r2 = model.ask(system, P.REPAIR + r["text"][:60000], [], info)
        reply = parse(r2["text"])
        entry.update(repair_reply=r2["text"], repaired=reply is not None)
    log.append(entry)
    return reply or {}, entry


def chunks(xs, n=F.FRAMES_PER_LOOK):
    """Consecutive parts of at most n, as equal as possible."""
    k = -(-len(xs) // n)
    return [xs[len(xs) * i // k:len(xs) * (i + 1) // k] for i in range(k)]


def run(record, video, model, method, vocab, guide=False):
    """video: frames.Video, or None with the sim model (no pictures needed). Returns the result to save."""
    assert method in METHODS, method
    duration = video.duration if video else record["duration"]
    last = video.last if video else max(0.0, duration - 0.04)
    n = F.budget(record["dataset"], duration)
    peaks = None
    if method == "change_map":
        if video is None:
            raise ValueError("change_map needs the real videos: it is computed from the pictures")
        peaks = F.change_peaks(video)
        times = F.with_peaks(last, n, peaks)
    else:
        times = F.even(last, n)
    times = sorted(set(times))
    shots = dict(zip(times, video.jpegs(times))) if video and not model.blind else {}
    nb, log, parts = Notebook(duration, vocab), [], chunks(times)

    for i, ts in enumerate(parts, 1):
        info = {"kind": "look", "part": i, "times": ts, "record": record}
        reply, entry = ask(model, P.look_system(vocab, guide), P.look_user(i, len(parts), ts, nb.text()),
                           [shots[t] for t in ts if t in shots], info, log)
        entry["frames_reported"] = nb.add_look(reply, ts)
    first = nb.timeline()

    checks = []
    if method == "double_check":
        todo = nb.questions()                       # fixed before the check starts
        rid = {k: f"R{i + 1}" for i, k in enumerate(nb.marks)}
        for ts in chunks(list(todo)) if todo else []:
            qs = {t: todo[t] for t in ts}
            info = {"kind": "check", "times": ts, "record": record, "questions": qs, "rid": rid}
            reply, _ = ask(model, P.CHECK, P.check_user(nb.entities, qs, rid), [shots[t] for t in ts if t in shots], info, log)
            said = {}
            for f in reply.get("frames") or []:
                t = nearest(f.get("t"), ts) if isinstance(f, dict) else None
                for mark in ("unclear", "no", "yes"):
                    for r in (f.get(mark) or []) if t is not None and isinstance(f.get(mark), list) else []:
                        said.setdefault((t, str(r).strip().upper()), set()).add(mark)
            for t, ks in qs.items():
                for k in ks:
                    a = said.get((t, rid[k]), set())          # no answer, or two different ones: nothing changes
                    checks.append(nb.recheck(k, t, next(iter(a)) if len(a) == 1 else "unclear"))

    return {
        "dataset": record["dataset"], "id": record["id"], "method": method, "model": model.settings, "duration": duration,
        "guide": guide, "frames": times, "change_peaks": peaks, "graph": nb.graph(),
        "cost": {"frames": len(times), "images_sent": sum(e["images"] for e in log), "calls": len(log) + sum("repair_reply" in e for e in log)},
        "notebook": {"entities": nb.entities, "visible": {str(t): None if v is None else sorted(v) for t, v in sorted(nb.visible.items())},
                     "timeline_first": first, "timeline": nb.timeline(),
                     "pieces": {" ".join(k): nb.pieces(k) for k in nb.marks}, "problems": nb.problems},
        "checks": checks, "log": log,
    }
