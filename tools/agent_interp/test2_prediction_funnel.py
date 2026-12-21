"""Test 2: prediction funnel. For every relation the agent WROTE, what is it?

    correct                 matches a human relation (both objects, predicate, tIoU >= threshold)
    wrong time              right triplet, tIoU too low
    wrong word              right object pair, other predicate
    reversed                subject and object swapped
    unlabelled, supported   no human relation for this pair, but a tool reply says it
                            (logged reply_triplets, else: one reply names both objects and the predicate)
    unlabelled, unsupported no human relation and no reply says it (made up at the answer step)

"unlabelled, supported" is NOT proof that the relation is wrong: the human labels are incomplete.
`--export_labels` writes a sample of those rows for people to judge (true / false / unsure); `--labels`
reads the filled file back and reports a corrected precision.

    python -m tools.agent_interp.test2_prediction_funnel --run ReAct=... --run Anch=... --out results/agent_interp/test2
    python -m tools.agent_interp.test2_prediction_funnel ... --export_labels 50
    python -m tools.agent_interp.test2_prediction_funnel ... --labels results/agent_interp/test2/label_unlabelled.csv
"""
import argparse
import collections
import csv
import random
from pathlib import Path

from tools.agent_interp.common import (DEFAULT_LEVEL, LEVELS, SPATIAL, bootstrap_share, load_runs, md_table, mentions,
                                       overlaps, pct, tiou, write_csv)

BUCKETS = ["correct", "wrong time", "wrong word", "reversed", "unlabelled, supported", "unlabelled, unsupported"]


def supported(video, m, s, p, o, spans):
    steps = video.tool_steps()
    logged = [st for st in steps if st.reply_triplets is not None]
    if logged:
        for st in logged:
            for t in st.reply_triplets:
                if (m.ok("object", s, t[0]) or s == t[0]) and (m.ok("object", o, t[2]) or o == t[2]) \
                        and (len(t) < 5 or overlaps(spans, [[t[3], t[4]]])):
                    return True, st.index
        return False, None
    head = p.split()[0] if p else ""
    for st in steps:
        if mentions(st.reply, {s}) and mentions(st.reply, {o}) and (mentions(st.reply, {p}) or mentions(st.reply, {head})):
            return True, st.index
    return False, None


def bucket_of(video, rel, level, threshold):
    m = video.matcher(level)
    s, p, o, spans = rel[:4]
    gts = video.gt_relations
    pair = [g for g in gts if m.ok("object", g["subject"], s) and m.ok("object", g["object"], o)]
    full = [g for g in pair if m.ok("predicate", g["predicate"], p)]
    if full:
        g = max(full, key=lambda g: tiou(g["spans"], spans))
        t = tiou(g["spans"], spans)
        return (0 if t >= threshold else 1), g, f"tIoU {t:.2f}", None
    if pair:
        return 2, pair[0], "human: " + ", ".join(sorted({g["predicate"] for g in pair})[:3]), None
    rev = [g for g in gts if m.ok("object", g["subject"], o) and m.ok("object", g["object"], s)]
    if rev:
        return 3, rev[0], "", None
    sup, step = supported(video, m, s, p, o, spans)
    return (4 if sup else 5), None, (f"said at step {step}" if sup else "no reply says it"), step


def run(runs, level, threshold):
    rows = []
    for name, vids in runs.items():
        for v in vids:
            for i, rel in enumerate(v.pred_relations):
                b, g, why, step = bucket_of(v, rel, level, threshold)
                rows.append(dict(run=name, video=v.key, source=v.source, pred_index=i,
                                 subject=rel[0], predicate=rel[1], object=rel[2], spans=rel[3],
                                 bucket=b, bucket_name=BUCKETS[b], why=why, support_step=step,
                                 human=(f"{g['subject']} - {g['predicate']} - {g['object']} {g['spans']}" if g else ""),
                                 rel_type="spatial" if rel[1] in SPATIAL else "action"))
    return rows


def table(rows, runs, key=None):
    out = []
    for name in runs:
        groups = collections.defaultdict(lambda: collections.defaultdict(list))
        for r in rows:
            if r["run"] == name:
                groups[r[key] if key else "all"][r["video"]].append(r["bucket"])
        for gk in sorted(groups):
            per = list(groups[gk].values())
            cells = []
            for b in range(len(BUCKETS)):
                p, lo, hi = bootstrap_share(per, lambda x, b=b: x == b)
                cells.append(f"{pct(p)} [{pct(lo)}-{pct(hi)}]")
            out.append([name, gk, sum(map(len, per))] + cells)
    return md_table(["run", key or "group", "predicted"] + BUCKETS, out)


def export_labels(rows, n, path, seed=0):
    """Sample of 'unlabelled, supported' (n) and 'unsupported' (n // 2) rows for people to judge against the video."""
    rng = random.Random(seed)
    pick = []
    for b, k in ((4, n), (5, n // 2)):
        pool = [r for r in rows if r["bucket"] == b]
        rng.shuffle(pool)
        pick += pool[:k]
    rng.shuffle(pick)   # the labeller should not know the bucket
    out = [dict(id=i, run=r["run"], video=r["video"], relation=f"{r['subject']} - {r['predicate']} - {r['object']}",
                spans=r["spans"], verdict="", note="", _bucket=r["bucket_name"]) for i, r in enumerate(pick)]
    write_csv(path, out, ["id", "run", "video", "relation", "spans", "verdict", "note", "_bucket"])
    return len(out)


def corrected_precision(rows, labels_path):
    """verdict: true / false / unsure. Precision if every 'true' unlabelled relation had been in the human labels."""
    with open(labels_path, encoding="utf-8") as f:
        lab = [r for r in csv.DictReader(f) if r.get("verdict", "").strip()]
    lines = ["## Human check of unlabelled relations", ""]
    by = collections.defaultdict(collections.Counter)
    for r in lab:
        by[(r["run"], r["_bucket"])][r["verdict"].strip().lower()] += 1
    body = []
    for (run_name, b), c in sorted(by.items()):
        n = sum(c.values())
        body.append([run_name, b, n, pct(c["true"] / n), pct(c["false"] / n), pct(c["unsure"] / n)])
    lines.append(md_table(["run", "bucket", "labelled", "true", "false", "unsure"], body))
    lines.append("")
    body = []
    for run_name in sorted({r["run"] for r in rows}):
        rr = [r for r in rows if r["run"] == run_name]
        n = len(rr)
        if not n:
            continue
        c = collections.Counter(r["bucket"] for r in rr)
        t4 = by[(run_name, BUCKETS[4])]
        t5 = by[(run_name, BUCKETS[5])]
        r4 = t4["true"] / sum(t4.values()) if sum(t4.values()) else 0
        r5 = t5["true"] / sum(t5.values()) if sum(t5.values()) else 0
        strict = c[0] / n
        loose = (c[0] + r4 * c[4] + r5 * c[5]) / n
        body.append([run_name, n, pct(strict), pct(loose)])
    lines.append(md_table(["run", "predicted", "precision vs human labels", "precision if true unlabelled counted"], body))
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", action="append", required=True)
    ap.add_argument("--gt_file", default=None)
    ap.add_argument("--level", default=DEFAULT_LEVEL, choices=sorted(LEVELS))
    ap.add_argument("--threshold", type=float, default=0.5)
    ap.add_argument("--out", default="results/agent_interp/test2")
    ap.add_argument("--export_labels", type=int, default=0, help="write label_unlabelled.csv with this many rows")
    ap.add_argument("--labels", default=None, help="filled label_unlabelled.csv")
    a = ap.parse_args(argv)
    runs = load_runs(a.run, a.gt_file)
    rows = run(runs, a.level, a.threshold)
    out = Path(a.out)
    write_csv(out / "predictions.csv", rows, list(rows[0]) if rows else ["run"])
    rep = [f"# Test 2: prediction funnel (level `{a.level}`, tIoU >= {a.threshold})", "",
           "## All", table(rows, runs), "", "## By source", table(rows, runs, "source"), "",
           "## By relation type", table(rows, runs, "rel_type"), ""]
    if a.export_labels:
        k = export_labels(rows, a.export_labels, out / "label_unlabelled.csv")
        rep.append(f"Exported {k} rows to label_unlabelled.csv (fill `verdict` with true / false / unsure).")
    if a.labels:
        rep.append(corrected_precision(rows, a.labels))
    (out / "REPORT.md").write_text("\n".join(rep), encoding="utf-8")
    print(f"wrote {out}/predictions.csv and {out}/REPORT.md ({len(rows)} predicted relations)")
    return rows


if __name__ == "__main__":
    main()
