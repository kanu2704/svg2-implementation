"""Test 1: relation funnel. For every human relation, where did the agent lose it?

    F0 not looked at   no frame the tools sent falls inside the relation's time
    F1 not noticed     a tool saw those frames, but no reply describes the relation
                       (logged reply_triplets: a triplet with both objects + overlapping time;
                        fallback: one reply that names both objects)
    F2 object missing  noticed, but subject or object is not in the final object list
    F3 not written     both objects are in the list, but no relation joins them
    F4 word wrong      a relation joins them, but with a different predicate
    F5 time wrong      right triplet, but tIoU below the threshold
    right              right triplet with tIoU >= threshold

Each relation gets the FIRST stage it fails. Output: one row per (run, video, relation) in relations.csv,
and REPORT.md with the shares per run, per source, per relation type and length, with 95% CIs from
resampling videos, plus a paired table "stage in run A -> stage in run B" for the same relation.

    python -m tools.agent_interp.test1_relation_funnel \
        --run Ctrl=output/pvsg_train_ctrl --run ReAct=output/pvsg_train_react --run Anch=output/pvsg_train_anch \
        --out results/agent_interp/test1
"""
import argparse
import collections
from pathlib import Path

from tools.agent_interp.common import (DEFAULT_LEVEL, LEVELS, SPATIAL, bootstrap_share, inside, load_runs, md_table,
                                       mentions, overlaps, label_words, pct, span_length, tiou, write_csv)

STAGES = ["F0 not looked at", "F1 not noticed", "F2 object missing", "F3 not written",
          "F4 word wrong", "F5 time wrong", "right"]


def stage_of(video, g, level, threshold):
    m = video.matcher(level)
    sub, pre, obj, spans = g["subject"], g["predicate"], g["object"], g["spans"]
    saw = [s for s in video.tool_steps() if any(inside(t, spans) for t in s.frame_times)]
    if not saw:
        return 0, "no frame inside " + str(spans), "frames"

    logged = [s for s in saw if s.reply_triplets is not None]
    if logged:
        method = "triplets"
        noticed = any(m.ok("object", sub, t[0]) and m.ok("object", obj, t[2]) and
                      (len(t) < 5 or overlaps(spans, [[t[3], t[4]]]))
                      for s in logged for t in s.reply_triplets)
    else:
        method = "words"
        ws, wo = label_words(video, sub, m), label_words(video, obj, m)
        noticed = any(mentions(s.reply, ws) and mentions(s.reply, wo) for s in saw)
    if not noticed:
        return 1, f"{len(saw)} tool call(s) saw it; no reply links {sub} and {obj}", method

    labels = set(video.pred_objects.values())
    if not any(m.ok("object", sub, p) for p in labels) or not any(m.ok("object", obj, p) for p in labels):
        missing = [x for x in (sub, obj) if not any(m.ok("object", x, p) for p in labels)]
        return 2, "missing from final list: " + ", ".join(missing), method

    pair = [r for r in video.pred_relations if m.ok("object", sub, r[0]) and m.ok("object", obj, r[2])]
    if not pair:
        return 3, "no relation between them in the answer", method
    words = [r for r in pair if m.ok("predicate", pre, r[1])]
    if not words:
        return 4, "wrote " + ", ".join(sorted({r[1] for r in pair})[:3]), method
    best = max(tiou(spans, r[3]) for r in words)
    if best < threshold:
        return 5, f"best tIoU {best:.2f}", method
    return 6, f"tIoU {best:.2f}", method


def length_bin(spans, duration):
    share = span_length(spans) / duration if duration else 0
    return "short (<10% of video)" if share < 0.1 else "medium (10-50%)" if share < 0.5 else "long (>50%)"


def position_bin(spans, duration):
    if not spans or not duration:
        return "?"
    mid = (float(spans[0][0]) + float(spans[-1][1])) / 2 / duration
    return "start third" if mid < 1 / 3 else "middle third" if mid < 2 / 3 else "end third"


def run(runs, level, threshold):
    rows = []
    for name, vids in runs.items():
        for v in vids:
            for i, g in enumerate(v.gt_relations):
                st, why, method = stage_of(v, g, level, threshold)
                rows.append(dict(run=name, video=v.key, source=v.source, rel_index=i,
                                 subject=g["subject"], predicate=g["predicate"], object=g["object"],
                                 spans=g["spans"], stage=st, stage_name=STAGES[st], why=why, method=method,
                                 rel_type="spatial" if g["predicate"] in SPATIAL else "action",
                                 length=length_bin(g["spans"], v.duration),
                                 position=position_bin(g["spans"], v.duration),
                                 answered=v.answered, frames_estimated=any(s.frames_estimated for s in v.tool_steps())))
    return rows


def share_table(rows, group_key, runs):
    header = ["run", group_key or "group", "relations"] + STAGES
    out = []
    for name in runs:
        groups = collections.defaultdict(lambda: collections.defaultdict(list))
        for r in rows:
            if r["run"] == name:
                groups[r[group_key] if group_key else "all"][r["video"]].append(r["stage"])
        for gk in sorted(groups):
            per_video = list(groups[gk].values())
            n = sum(map(len, per_video))
            cells = []
            for st in range(len(STAGES)):
                p, lo, hi = bootstrap_share(per_video, lambda s, st=st: s == st)
                cells.append(f"{pct(p)} [{pct(lo)}-{pct(hi)}]")
            out.append([name, gk, n] + cells)
    return md_table(header, out)


def paired_table(rows, a, b):
    sa = {(r["video"], r["rel_index"]): r["stage"] for r in rows if r["run"] == a}
    sb = {(r["video"], r["rel_index"]): r["stage"] for r in rows if r["run"] == b}
    keys = set(sa) & set(sb)
    if not keys:
        return f"(no shared relations between {a} and {b})"
    c = collections.Counter((sa[k], sb[k]) for k in keys)
    header = [f"{a} \\ {b}"] + [s.split()[0] for s in STAGES]
    body = [[STAGES[i]] + [c[(i, j)] for j in range(len(STAGES))] for i in range(len(STAGES))]
    return md_table(header, body) + f"\n\n{len(keys)} relations seen by both runs."


def report(rows, runs, level, threshold):
    lines = [f"# Test 1: relation funnel (matching level `{level}`, tIoU >= {threshold})", ""]
    methods = collections.Counter(r["method"] for r in rows)
    est = sum(r["frames_estimated"] for r in rows)
    lines += [f"F1 method: {dict(methods)}. 'words' means the reply_triplets log was missing and F1 used word "
              "matching (weaker: see README).",
              f"Frame times estimated (not logged) for {est} of {len(rows)} relations.", ""]
    lines += ["## All videos", share_table(rows, None, runs), ""]
    answered = [r for r in rows if r["answered"]]
    lines += ["## Only videos whose final answer has relations", share_table(answered, None, runs), ""]
    for key in ("source", "rel_type", "length", "position"):
        lines += [f"## By {key}", share_table(rows, key, runs), ""]
    names = list(runs)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            lines += [f"## Same relation: {names[i]} vs {names[j]}", paired_table(rows, names[i], names[j]), ""]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", action="append", required=True, help="NAME=run_dir (repeat; same NAME twice = seeds)")
    ap.add_argument("--gt_file", default=None)
    ap.add_argument("--level", default=DEFAULT_LEVEL, choices=sorted(LEVELS))
    ap.add_argument("--threshold", type=float, default=0.5)
    ap.add_argument("--out", default="results/agent_interp/test1")
    a = ap.parse_args(argv)
    runs = load_runs(a.run, a.gt_file)
    rows = run(runs, a.level, a.threshold)
    out = Path(a.out)
    write_csv(out / "relations.csv", rows, list(rows[0]) if rows else ["run"])
    (out / "REPORT.md").write_text(report(rows, runs, a.level, a.threshold), encoding="utf-8")
    print(f"wrote {out}/relations.csv and {out}/REPORT.md ({len(rows)} relations)")
    return rows


if __name__ == "__main__":
    main()
