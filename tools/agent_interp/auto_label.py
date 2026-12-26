"""Model labelling for T2, T3, T4 and T5, checked without people by control questions whose answer is known.

Jobs (the questions people would otherwise answer; see notes/experiments, "Replacing the human labelling"):
  T2   does this "unlabelled" predicted relation really happen at that time?     frames from the relation's time
  T3v  is this object (mentioned, then lost) clearly visible in the video?        frames spread over the video
  T3n  is the agent's name acceptable for the human object label?                 text only
  T4   is the judge's verdict right: is the agent's label acceptable for the human one?   text only
  T5   why was this human relation missed? (one of the 11 Test 5 labels)          the agent's steps + frames

Controls (mixed in at random, the model cannot tell them apart), answer known from the PVSG human labels:
  T2   yes: a human relation of the same video at its time; no: the same with the object swapped for an object
       of another source that is not in this video ("adult - holding - surfboard" in a kitchen)
  T3v  yes: another human object of the same video; no: an object of another source not in this video
  T3n, T4  yes: identical labels; no: a thing vs a stuff label (cup vs floor) or an action vs a spatial predicate
  T5   F0 relations whose cause the logs show: no tool window covered the time -> never_planned;
       a window covered it but no frame fell inside -> too_coarse

Steps
  make    write <results>/auto/questions.jsonl (real + controls; no model call)
  ask     ask one model every question; resumable; --dry-run writes the prompts only; --jobs to do some jobs
  score   control accuracy per job, agreement of two models, final answers (agreeing answers only when two
          models are given), filled label files, and AUTO_REPORT.md

    python -m tools.agent_interp.auto_label make --results results/agent_interp/pvsg_train_full_strict \
        --run ReAct=<Aditi repo>/output/pvsg_train_pure_react_hydrogen_low
    python -m tools.agent_interp.auto_label ask --results results/agent_interp/pvsg_train_full_strict \
        --model agy/gemini-<model> --tag A --videos "<Aditi repo>/datasets/{source}/videos/{id}.mp4" [--jobs T4,T3n]
    python -m tools.agent_interp.auto_label ask ... --model <second model> --tag B
    python -m tools.agent_interp.auto_label score --results results/agent_interp/pvsg_train_full_strict --tags A,B
"""
import argparse
import base64
import collections
import csv
import json
import random
from pathlib import Path

from tools.agent_interp.common import load_runs, md_table, norm_label, overlaps, write_csv
from tools.agent_interp.test5_trace_reader import LABELS, PROMPT as T5_PROMPT, make_asker, relation_frames, trace_text

JOBS = ["T2", "T3v", "T3n", "T4", "T5"]
TRUST = 0.85                 # a job is trusted if the model gets at least this share of its controls right
MIN_KAPPA = 0.6             # with two models, they must also agree on the real questions
TEXT_BATCH = 20              # text questions per call

Q_T2 = ("These {n} frames are from one video, taken between {a:.1f} s and {b:.1f} s (frame times: {times}).\n"
        "Question: does this relation happen in these frames?\n  subject: {s}\n  relation: {p}\n  object: {o}\n"
        "Answer \"yes\" only if you can see it, \"no\" if it clearly does not happen (or one of the two is not "
        "there), \"cannot_tell\" if the frames do not show enough.\n"
        'Answer with JSON only: {{"answer": "yes" | "no" | "cannot_tell", "reason": "<one short sentence>"}}')
Q_T3V = ("These {n} frames are spread over one whole video (frame times: {times}).\n"
         "Question: is a \"{label}\" clearly visible in the video?\n"
         "Answer \"yes\" if you can see one in at least one frame, \"no\" if there is none, \"cannot_tell\" if unsure.\n"
         'Answer with JSON only: {{"answer": "yes" | "no" | "cannot_tell", "reason": "<one short sentence>"}}')
Q_TEXT = ("For each pair below, a person labelled something in a video as HUMAN, and a program called it AGENT.\n"
          "Is AGENT an acceptable name for the same {what} (same thing, a synonym, or a more general / more specific "
          "word for it)? Different things (cup vs bowl, holding vs touching) are not acceptable.\n\n{pairs}\n\n"
          'Answer with JSON only: {{"answers": [{{"id": "<id>", "answer": "yes" | "no" | "cannot_tell"}}, ...]}}')
VIDEO_NOTE_T5 = ("\nFrames from the video around the relation's time are attached (times: {times} s). Use them to "
                 "decide whether the relation is really visible (if not: label_doubt) and whether a reply was wrong "
                 "(vlm_wrong).")


def _rows(path):
    if not Path(path).exists():
        return []
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _src_id(video_key):
    src, vid = video_key.split("/", 1)
    return src, vid


def _rel(text):
    parts = [x.strip() for x in text.split(" - ")]
    return parts if len(parts) == 3 else None


# ---------------------------------------------------------------- make
def make(a):
    R = Path(a.results)
    rng = random.Random(a.seed)
    runs = load_runs(a.run)
    vids = {v.key: v for vs in runs.values() for v in vs}
    objs = _rows(R / "test3/objects.csv")
    kind = {norm_label(r["label"]): r["kind"] for r in objs}
    by_src = collections.defaultdict(set)
    for v in vids.values():
        by_src[v.source] |= {norm_label(x) for x in v.gt_object_labels}
    rels = _rows(R / "test1/relations.csv")
    ptype = {r["predicate"]: r["rel_type"] for r in rels}
    qs = []

    def add(job, kind_, expected=None, **kw):
        qs.append(dict(id=f"{job}-{len([q for q in qs if q['job'] == job])}", job=job, kind=kind_, expected=expected, **kw))

    def foreign_object(v):
        mine = {norm_label(x) for x in v.gt_object_labels}
        pool = sorted(set().union(*[s for k, s in by_src.items() if k != v.source]) - mine)
        return rng.choice(pool) if pool else None

    # T2
    real = _rows(R / "test2/label_unlabelled.csv")
    for r in real:
        t = _rel(r["relation"])
        if t and r["video"] in vids:
            add("T2", "real", video=r["video"], s=t[0], p=t[1], o=t[2], spans=json.loads(r["spans"]), ref=r["id"],
                bucket=r.get("_bucket", ""))
    n_ctrl = max(1, len(real) // 2 // 2)
    pool = [v for v in vids.values() if v.gt_relations]
    for i in range(n_ctrl):
        v = rng.choice(pool)
        g = rng.choice(v.gt_relations)
        add("T2", "control", "yes", video=v.key, s=g["subject"], p=g["predicate"], o=g["object"], spans=g["spans"])
        v = rng.choice(pool)
        g = rng.choice(v.gt_relations)
        fo = foreign_object(v)
        if fo:
            add("T2", "control", "no", video=v.key, s=g["subject"], p=g["predicate"], o=fo, spans=g["spans"])

    # T3v and T3n
    t3 = _rows(R / "test3/label_objects.csv")
    vis = [r for r in t3 if r["id"].startswith("lost")]
    names = [r for r in t3 if not r["id"].startswith("lost")]
    for r in vis:
        if r["video"] in vids:
            add("T3v", "real", video=r["video"], label=r["label"], ref=r["id"])
    for i in range(max(1, len(vis) // 4)):
        v = rng.choice(pool)
        add("T3v", "control", "yes", video=v.key, label=rng.choice(v.gt_object_labels))
        fo = foreign_object(v)
        if fo:
            add("T3v", "control", "no", video=v.key, label=fo)
    for r in names:
        for given in [x for x in r["names_given"].split(";") if x.strip()][:1]:
            add("T3n", "real", what="object", human=r["label"], agent=given.strip(), ref=r["id"])
    things = sorted(k for k, x in kind.items() if x == "thing")
    stuffs = sorted(k for k, x in kind.items() if x == "stuff")

    def text_controls(job, what, n):
        for i in range(n):
            if what == "object":
                lab = rng.choice(things + stuffs)
                add(job, "control", "yes", what=what, human=lab, agent=lab)
                if things and stuffs:
                    add(job, "control", "no", what=what, human=rng.choice(things), agent=rng.choice(stuffs))
            else:
                acts = sorted(p for p, t in ptype.items() if t == "action")
                sps = sorted(p for p, t in ptype.items() if t == "spatial")
                lab = rng.choice(acts + sps)
                add(job, "control", "yes", what=what, human=lab, agent=lab)
                if acts and sps:
                    add(job, "control", "no", what=what, human=rng.choice(sps), agent=rng.choice(acts))
    text_controls("T3n", "object", max(1, len(names) // 4))

    # T4
    audit = _rows(R / "test4/judge_audit.csv")
    for r in audit:
        add("T4", "real", what="object" if r["kind"] == "object" else "relation", human=r["human_label"],
            agent=r["agent_label"], ref=r["id"], judge_class=r.get("_judge_class", ""))
    n_obj = sum(1 for r in audit if r["kind"] == "object")
    text_controls("T4", "object", max(1, n_obj // 4))
    text_controls("T4", "relation", max(1, (len(audit) - n_obj) // 4))

    # T5
    cases_path = R / "test5/cases.jsonl"
    cases = [json.loads(x) for x in open(cases_path, encoding="utf-8")] if cases_path.exists() else []
    for c in cases:
        add("T5", "real", video=c["video"], case=c, ref=str(c["case_id"]))
    used = {(c["video"], c["relation"]) for c in cases}
    f0 = [r for r in rels if r["stage_name"].startswith("F0") and (r["video"], f"{r['subject']} - {r['predicate']} - {r['object']}") not in used]
    rng.shuffle(f0)
    want = {"never_planned": max(1, len(cases) // 4), "too_coarse": max(1, len(cases) // 4)}
    for r in f0:
        if not any(want.values()):
            break
        v = vids.get(r["video"])
        if v is None:
            continue
        spans = json.loads(r["spans"])
        if min(float(x[0]) for x in spans) >= v.duration:
            continue                                   # human time after the video's end: no known answer
        covered = any(s.used_window and overlaps([list(s.used_window)], spans) for s in v.steps
                      if s.tool in ("skim", "focus"))
        lab = "too_coarse" if covered else "never_planned"
        if not want[lab]:
            continue
        want[lab] -= 1
        words = {r["subject"], r["object"]}
        case = dict(case_id=f"ctrl{len(qs)}", run=r["run"], video=r["video"], source=r["source"],
                    relation=f"{r['subject']} - {r['predicate']} - {r['object']}", spans=r["spans"], duration=v.duration,
                    stage=r["stage_name"], why=r["why"], trace=trace_text(v), objects=sorted(set(v.pred_objects.values())),
                    final=[f"{x[0]} - {x[1]} - {x[2]} {x[3]}" for x in v.pred_relations if x[0] in words or x[2] in words][:20])
        add("T5", "control", lab, video=r["video"], case=case)

    rng.shuffle(qs)
    out = R / "auto"
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "questions.jsonl", "w", encoding="utf-8") as f:
        for q in qs:
            f.write(json.dumps(q) + "\n")
    c = collections.Counter((q["job"], q["kind"]) for q in qs)
    print(f"wrote {out}/questions.jsonl")
    for j in JOBS:
        print(f"  {j}: {c[(j, 'real')]} real, {c[(j, 'control')]} controls")


# ---------------------------------------------------------------- ask
def _frames(a, q, whole=False, n=8):
    src, vid = _src_id(q["video"])
    vf = a.videos.format(source=src, id=vid)
    spans = [[0.0, 1e9]] if whole else q["spans"]
    return relation_frames(vf, spans, n=n, pad=0.0 if whole else 0.5)


def _image_msg(text, imgs):
    return [{"role": "user", "content": [{"type": "text", "text": text}] + [
        {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + b}} for b in imgs]}]


def ask(a):
    R = Path(a.results)
    qs = [json.loads(x) for x in open(R / "auto/questions.jsonl", encoding="utf-8")]
    jobs = set(a.jobs.split(",")) if a.jobs else set(JOBS)
    qs = [q for q in qs if q["job"] in jobs]
    path = R / f"auto/answers_{a.tag}.jsonl"
    done = {}
    if path.exists():
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            if r.get("answer"):
                done[r["id"]] = r
    todo = [q for q in qs if q["id"] not in done]
    print(f"{len(qs)} questions, {len(qs) - len(todo)} already answered, {len(todo)} to ask")
    if a.dry_run:
        with open(R / f"auto/prompts_{a.tag}.jsonl", "w", encoding="utf-8") as f:
            for q in todo:
                f.write(json.dumps({"id": q["id"], "job": q["job"], "prompt": _prompt_text(q)}) + "\n")
        print(f"dry run: wrote auto/prompts_{a.tag}.jsonl")
        return
    asker = make_asker(a)
    f = open(path, "a", encoding="utf-8")

    def save(qid, answer, reason="", error="", **more):
        f.write(json.dumps(dict(id=qid, answer=answer, reason=reason[:300], error=error[:300], **more)) + "\n")
        f.flush()

    # text jobs in batches
    text = [q for q in todo if q["job"] in ("T3n", "T4")]
    for i in range(0, len(text), TEXT_BATCH):
        batch = text[i:i + TEXT_BATCH]
        for what in ("object", "relation"):
            part = [q for q in batch if q["what"] == what]
            if not part:
                continue
            pairs = "\n".join(f'{q["id"]}: HUMAN "{q["human"]}"  AGENT "{q["agent"]}"' for q in part)
            try:
                r = asker([{"role": "user", "content": Q_TEXT.format(what=what, pairs=pairs)}])
                got = {str(x.get("id")): str(x.get("answer", "")).lower() for x in r.get("answers", [])}
                for q in part:
                    ans = got.get(q["id"], "")
                    save(q["id"], ans if ans in ("yes", "no", "cannot_tell") else "", error="" if ans else "missing in reply")
            except Exception as e:  # noqa: BLE001
                for q in part:
                    save(q["id"], "", error=str(e))
        if (i // TEXT_BATCH) % 5 == 4 or i + TEXT_BATCH >= len(text):
            print(f"text: {min(i + TEXT_BATCH, len(text))}/{len(text)}")

    # image jobs one by one
    img = [q for q in todo if q["job"] in ("T2", "T3v", "T5")]
    for i, q in enumerate(img, 1):
        try:
            if q["job"] == "T2":
                ims, times = _frames(a, q)
                lo = min(s[0] for s in q["spans"])
                hi = max(s[1] for s in q["spans"])
                msg = _image_msg(Q_T2.format(n=len(ims), a=lo, b=hi, times=times, s=q["s"], p=q["p"], o=q["o"]), ims)
            elif q["job"] == "T3v":
                ims, times = _frames(a, q, whole=True)
                msg = _image_msg(Q_T3V.format(n=len(ims), times=times, label=q["label"]), ims)
            else:
                c = q["case"]
                text_p = _prompt_text(q)
                times, files = [], []
                try:
                    ims, times = relation_frames(a.videos.format(source=c["video"].split("/")[0], id=c["video"].split("/", 1)[1]),
                                                 c["spans"], n=4)
                    msg = _image_msg(text_p + VIDEO_NOTE_T5.format(times=times), ims)
                    fdir = R / "auto" / "frames_T5"          # the exact frames the model saw, for the person checking
                    fdir.mkdir(parents=True, exist_ok=True)
                    for k, (im, t) in enumerate(zip(ims, times)):
                        fp = fdir / f"{q['id']}_{k}_{t}s.jpg"
                        if not fp.exists():
                            fp.write_bytes(base64.b64decode(im))
                        files.append(str(fp.relative_to(R)))
                except Exception:  # noqa: BLE001  (no video: trace only)
                    msg = [{"role": "user", "content": text_p}]
            r = asker(msg)
            if q["job"] == "T5":
                ans = str(r.get("main", "")).strip()
                ex = r.get("extra") or []
                save(q["id"], ans if ans in LABELS else "other", str(r.get("explanation", "")),
                     extra=", ".join(ex) if isinstance(ex, list) else str(ex), step=r.get("step"),
                     evidence=str(r.get("evidence", ""))[:400], frame_times=times, frame_files=files)
            else:
                ans = str(r.get("answer", "")).strip().lower()
                save(q["id"], ans if ans in ("yes", "no", "cannot_tell") else "", str(r.get("reason", "")),
                     "" if ans else "no answer")
        except Exception as e:  # noqa: BLE001
            save(q["id"], "", error=str(e))
        if i % 10 == 0 or i == len(img):
            print(f"[{i}/{len(img)}] image questions")
    f.close()
    print(f"wrote {path}; run again to retry failed questions")


def _prompt_text(q):
    if q["job"] == "T2":
        return Q_T2.format(n=8, a=q["spans"][0][0], b=q["spans"][-1][1], times="...", s=q["s"], p=q["p"], o=q["o"])
    if q["job"] == "T3v":
        return Q_T3V.format(n=8, times="...", label=q["label"])
    if q["job"] in ("T3n", "T4"):
        return Q_TEXT.format(what=q["what"], pairs=f'{q["id"]}: HUMAN "{q["human"]}"  AGENT "{q["agent"]}"')
    c = q["case"]
    labels = "\n".join(f"- {k}: {v}" for k, v in LABELS.items())
    return T5_PROMPT.format(relation=c["relation"], spans=c["spans"], duration=c["duration"], stage=c["stage"],
                            why=c["why"], trace=c["trace"][-24000:], objects=", ".join(c["objects"]),
                            final="; ".join(c["final"]) or "none", labels=labels)


# ---------------------------------------------------------------- score
def _kappa(pairs):
    pairs = [(x, y) for x, y in pairs if x and y]
    n = len(pairs)
    if not n:
        return float("nan"), 0
    po = sum(x == y for x, y in pairs) / n
    cx = collections.Counter(x for x, _ in pairs)
    cy = collections.Counter(y for _, y in pairs)
    pe = sum(cx[k] * cy[k] for k in cx) / n / n
    return ((po - pe) / (1 - pe) if pe < 1 else 1.0), n


def score(a):
    R = Path(a.results)
    qs = {json.loads(x)["id"]: json.loads(x) for x in open(R / "auto/questions.jsonl", encoding="utf-8")}
    tags = a.tags.split(",")
    ans, why, rec = {}, {}, {}
    for t in tags:
        d, w, full = {}, {}, {}
        for line in open(R / f"auto/answers_{t}.jsonl", encoding="utf-8"):
            r = json.loads(line)
            if r.get("answer"):
                d[r["id"]], w[r["id"]], full[r["id"]] = r["answer"], r.get("reason", ""), r
        ans[t], why[t], rec[t] = d, w, full
    lines = ["# Model labelling, checked by control questions", "",
             f"Models (tags): {', '.join(tags)}. A job is trusted if every model gets >= {TRUST:.0%} of its controls right"
             f" and, with two models, they agree on the real questions (kappa >= {MIN_KAPPA}).",
             "With two models, only answers on which both agree are kept (the rest: unsure).", ""]
    body = []
    trusted = {}
    fam_note = []
    for j in JOBS:
        ctrl = [q for q in qs.values() if q["job"] == j and q["kind"] == "control"]
        real = [q for q in qs.values() if q["job"] == j and q["kind"] == "real"]
        if not ctrl and not real:
            continue
        accs = []
        for t in tags:
            got = [q for q in ctrl if q["id"] in ans[t]]
            ok = sum(ans[t][q["id"]] == q["expected"] for q in got)
            yes = [q for q in got if q["expected"] == "yes"]
            no = [q for q in got if q["expected"] == "no"]
            acc = ok / len(got) if got else float("nan")
            accs.append(acc)
            ya = f"{sum(ans[t][q['id']] == 'yes' for q in yes)}/{len(yes)}" if yes else "-"
            na = f"{sum(ans[t][q['id']] == 'no' for q in no)}/{len(no)}" if no else "-"
            ct = sum(ans[t].get(q["id"]) == "cannot_tell" for q in real)
            body.append([j, t, f"{len([q for q in real if q['id'] in ans[t]])}/{len(real)}", f"{ok}/{len(got)}",
                         f"{acc:.0%}" if got else "-", ya, na, ct])
        k, n = _kappa([(ans[tags[0]].get(q["id"]), ans[tags[-1]].get(q["id"])) for q in real]) if len(tags) > 1 else (float("nan"), 0)
        if j == "T5":   # never_planned and too_coarse overlap (the overview covers every time): also count them as one
            cov = {"never_planned", "too_coarse"}
            for t in tags:
                fam = [q for q in ctrl if q["id"] in ans[t]]
                okf = sum((ans[t][q["id"]] in cov) == (q["expected"] in cov) for q in fam)
                fam_note.append(f"T5 controls, {t}: {okf}/{len(fam)} if never_planned and too_coarse count as one "
                                f"('not looked at closely').")
        trusted[j] = bool(accs) and all(x == x and x >= TRUST for x in accs) and (len(tags) == 1 or (n and k >= MIN_KAPPA))
        body[-1].append(f"{k:.2f} (n={n})" if n else "-")
        body[-1].append("YES" if trusted[j] else "no")
    hdr = ["job", "model", "real answered", "controls right", "accuracy", "yes-controls said yes",
           "no-controls said no", "real: cannot_tell", "kappa A-B (real)", "trusted"]
    lines.append(md_table(hdr, [r + [""] * (len(hdr) - len(r)) for r in body]))
    lines += [""] + fam_note
    lines.append("")

    def final(q):
        vals = [ans[t].get(q["id"]) for t in tags]
        if any(v is None for v in vals):
            return ""
        return vals[0] if len(set(vals)) == 1 and vals[0] != "cannot_tell" else "unsure"

    out = R / "auto"
    # T2 -> corrected precision
    t2 = [q for q in qs.values() if q["job"] == "T2" and q["kind"] == "real"]
    rows = [dict(id=q["ref"], run="ReAct", video=q["video"], relation=f"{q['s']} - {q['p']} - {q['o']}",
                 spans=json.dumps(q["spans"]), verdict={"yes": "true", "no": "false"}.get(final(q), "unsure" if final(q) else ""),
                 note="model", _bucket=q["bucket"]) for q in t2]
    write_csv(out / "T2_labels.csv", rows, ["id", "run", "video", "relation", "spans", "verdict", "note", "_bucket"])
    preds = _rows(R / "test2/predictions.csv")
    if t2 and preds:
        lines.append("## T2: are the 'unlabelled' predictions true?")
        cnt = collections.Counter(r["bucket_name"] for r in preds)
        n = len(preds)
        share = {}
        tb = []
        for b in ("unlabelled, supported", "unlabelled, unsupported"):
            v = [r["verdict"] for r in rows if r["_bucket"] == b and r["verdict"] in ("true", "false")]
            share[b] = sum(x == "true" for x in v) / len(v) if v else 0.0
            tb.append([b, len(v), f"{share[b]:.0%}"])
        lines.append(md_table(["bucket", "decided", "true"], tb))
        corr = (cnt["correct"] + share["unlabelled, supported"] * cnt["unlabelled, supported"] +
                share["unlabelled, unsupported"] * cnt["unlabelled, unsupported"]) / n
        lines += ["", f"Precision vs human labels: {cnt['correct'] / n:.0%}. If the true unlabelled ones are counted: "
                  f"{corr:.0%}." + ("" if trusted.get("T2") else " (T2 NOT trusted: controls below the bar)"), ""]
    # T3
    t3 = [q for q in qs.values() if q["job"] in ("T3v", "T3n") and q["kind"] == "real"]
    rows3 = [dict(id=q["ref"], job=q["job"], label=q.get("label") or q.get("human"), agent=q.get("agent", ""),
                  video=q.get("video", ""), verdict=final(q)) for q in t3]
    write_csv(out / "T3_labels.csv", rows3, ["id", "job", "label", "agent", "video", "verdict"])
    for j, title in (("T3v", "T3: were the lost objects (O2) really visible?"), ("T3n", "T3: are the loose names (O3) acceptable?")):
        v = [r["verdict"] for r in rows3 if r["job"] == j and r["verdict"] in ("yes", "no")]
        if v:
            lines += [f"## {title}", f"{sum(x == 'yes' for x in v)}/{len(v)} yes" +
                      ("" if trusted.get(j) else f" ({j} NOT trusted)"), ""]
    # T4
    t4 = [q for q in qs.values() if q["job"] == "T4" and q["kind"] == "real"]
    rows4 = [dict(id=q["ref"], kind=q["what"], human_label=q["human"], agent_label=q["agent"], acceptable=final(q),
                  note="model", _judge_class=q["judge_class"]) for q in t4]
    write_csv(out / "T4_judge_audit.csv", rows4, ["id", "kind", "human_label", "agent_label", "acceptable", "note", "_judge_class"])
    if rows4:
        c = collections.defaultdict(collections.Counter)
        for r in rows4:
            c[r["_judge_class"]][r["acceptable"]] += 1
        tb = [[k, sum(v.values()), v["yes"], v["no"], v["unsure"] + v[""],
               f"{v['yes'] / (v['yes'] + v['no']):.0%}" if v["yes"] + v["no"] else "-"] for k, v in sorted(c.items())]
        lines += ["## T4: judge audit (I9)", md_table(["judge class", "pairs", "acceptable", "not", "unsure", "share acceptable"], tb),
                  "Rule: if < 70% of 'semantic overlap' pairs are acceptable, use the middle level instead of lenient." +
                  ("" if trusted.get("T4") else " (T4 NOT trusted)"), ""]
    # T5
    t5 = [q for q in qs.values() if q["job"] == "T5" and q["kind"] == "real"]
    rows5 = [dict(case_id=q["ref"], video=q["video"], relation=q["case"]["relation"], spans=q["case"]["spans"],
                  stage=q["case"]["stage"], main=final(q),
                  note=" | ".join(f"{t}: {why[t].get(q['id'], '')}" for t in tags),
                  extra=rec[tags[0]].get(q["id"], {}).get("extra", ""),
                  step=rec[tags[0]].get(q["id"], {}).get("step", ""),
                  evidence=rec[tags[0]].get(q["id"], {}).get("evidence", ""),
                  frame_times=json.dumps(rec[tags[0]].get(q["id"], {}).get("frame_times", [])),
                  frame_files=json.dumps(rec[tags[0]].get(q["id"], {}).get("frame_files", []))) for q in t5]
    # T5_labels.csv also feeds `test5_trace_reader review --llm` (one person checks a sample)
    write_csv(out / "T5_labels.csv", rows5, ["case_id", "video", "relation", "spans", "stage", "main", "extra", "step",
                                             "evidence", "note", "frame_times", "frame_files"])
    if rows5:
        c = collections.Counter((r["stage"], r["main"]) for r in rows5 if r["main"] and r["main"] != "unsure")
        lines += ["## T5: why relations were missed", md_table(["Test 1 stage", "reason", "cases"],
                                                              [[k[0], k[1], v] for k, v in sorted(c.items())]),
                  "" if trusted.get("T5") else "(T5 NOT trusted)", ""]
    (out / "AUTO_REPORT.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out}/AUTO_REPORT.md, T2_labels.csv, T3_labels.csv, T4_judge_audit.csv, T5_labels.csv")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("--results", required=True)
    m.add_argument("--run", action="append", required=True)
    m.add_argument("--seed", type=int, default=0)
    k = sub.add_parser("ask")
    k.add_argument("--results", required=True)
    k.add_argument("--model", required=True)
    k.add_argument("--tag", required=True, help="short name for this model, e.g. A or B")
    k.add_argument("--backend", choices=["videoseek", "nim"], default="videoseek")
    k.add_argument("--api_base", default=None)
    k.add_argument("--videos", default="datasets/{source}/videos/{id}.mp4")
    k.add_argument("--jobs", default=None, help="comma list, e.g. T4,T3n (text only, cheap)")
    k.add_argument("--dry-run", action="store_true")
    s = sub.add_parser("score")
    s.add_argument("--results", required=True)
    s.add_argument("--tags", required=True, help="e.g. A or A,B")
    a = ap.parse_args(argv)
    {"make": make, "ask": ask, "score": score}[a.cmd](a)


if __name__ == "__main__":
    main()
