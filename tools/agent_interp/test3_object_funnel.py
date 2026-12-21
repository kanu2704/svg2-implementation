"""Test 3: object funnel. For every human object label of a video, how far did it get?

    O1 never mentioned        no tool reply names it (or a name the judge accepts for it)
    O2 mentioned, lost        a reply names it, but it is not in the final object list
                              (when catalog_after is logged: O2a never entered the catalog / O2b entered, then dropped)
    O3 found, name lenient    in the final list only under a name the judge accepts at the PAPER level
                              but not at the MIDDLE level (i.e. only "semantic overlap", e.g. chair for table)
    O4 found, name fine       in the final list under the same name or a synonym / hypernym

Split by thing vs stuff (PVSG background classes), and by whether the object takes part in a human relation.
With --gt_file (pvsg.json-style), labels are instances: two adults = two rows, and the report adds
how many instances the agent listed per label (counting).

    python -m tools.agent_interp.test3_object_funnel --run ReAct=... --run Anch=... --gt_file pvsg.json
    python -m tools.agent_interp.test3_object_funnel ... --export_labels 30
"""
import argparse
import collections
import random
from pathlib import Path

from tools.agent_interp.common import (PVSG_STUFF, Matcher, bootstrap_share, label_words, load_runs, md_table, mentions,
                                       pct, write_csv)

STAGES = ["O1 never mentioned", "O2 mentioned, lost", "O3 found, name only lenient", "O4 found, name fine"]


def first_mention(video, words):
    for s in video.tool_steps():
        if mentions(s.reply, words):
            return s.index
    return None


def catalog_history(video, label, m):
    """(entered_step, dropped_step) from logged catalogs, or (None, None) when not logged."""
    logged = [s for s in video.steps if s.catalog_after is not None]
    if not logged:
        return None, None
    entered = dropped = None
    for s in logged:
        present = any(m.ok("object", label, str(e.get("category", ""))) for e in s.catalog_after)
        if present and entered is None:
            entered = s.index
        if entered is not None and not present and dropped is None:
            dropped = s.index
    return entered, dropped


def run(runs):
    rows, counts = [], []
    for name, vids in runs.items():
        for v in vids:
            mid, paper = Matcher(v.alignment, "middle"), Matcher(v.alignment, "paper")
            preds = list(v.pred_objects.values())
            in_rel = {g["subject"] for g in v.gt_relations} | {g["object"] for g in v.gt_relations}
            seen = collections.Counter()
            for label in v.gt_object_labels:
                seen[label] += 1
                if any(mid.ok("object", label, p) for p in preds):
                    st = 3
                elif any(paper.ok("object", label, p) for p in preds):
                    st = 2
                else:
                    st = 1 if first_mention(v, label_words(v, label, paper)) else 0
                entered, dropped = catalog_history(v, label, paper)
                sub = ""
                if st == 1 and entered is not None:
                    sub = "O2b in catalog, then dropped" if dropped else "O2b in catalog, not used in answer"
                elif st == 1 and any(s.catalog_after is not None for s in v.steps):
                    sub = "O2a never entered catalog"
                rows.append(dict(run=name, video=v.key, source=v.source, label=label, instance=seen[label],
                                 stage=st, stage_name=STAGES[st], sub=sub,
                                 kind="stuff" if label in PVSG_STUFF else "thing",
                                 in_relation="in a relation" if label in in_rel else "in no relation",
                                 first_mention_step=first_mention(v, label_words(v, label, paper)),
                                 catalog_entered=entered, catalog_dropped=dropped,
                                 names_given=";".join(sorted({p for p in preds if paper.ok("object", label, p)})[:4]),
                                 instances=v.gt_objects_are_instances))
            if v.gt_objects_are_instances:
                human = collections.Counter(v.gt_object_labels)
                for label, n_h in human.items():
                    n_p = sum(1 for p in preds if mid.ok("object", label, p))
                    counts.append(dict(run=name, video=v.key, label=label, human=n_h, agent=n_p))
    return rows, counts


def table(rows, runs, key=None):
    out = []
    for name in runs:
        groups = collections.defaultdict(lambda: collections.defaultdict(list))
        for r in rows:
            if r["run"] == name:
                groups[r[key] if key else "all"][r["video"]].append(r["stage"])
        for gk in sorted(groups):
            per = list(groups[gk].values())
            cells = []
            for st in range(len(STAGES)):
                p, lo, hi = bootstrap_share(per, lambda x, st=st: x == st)
                cells.append(f"{pct(p)} [{pct(lo)}-{pct(hi)}]")
            out.append([name, gk, sum(map(len, per))] + cells)
    return md_table(["run", key or "group", "labels"] + STAGES, out)


def most_missed(rows, runs, k=15):
    body = []
    for name in runs:
        c, n = collections.Counter(), collections.Counter()
        for r in rows:
            if r["run"] == name:
                n[r["label"]] += 1
                c[r["label"]] += r["stage"] <= 1
        worst = sorted(n, key=lambda L: (-c[L], L))[:k]
        body.append([name, ", ".join(f"{L} {c[L]}/{n[L]}" for L in worst)])
    return md_table(["run", "label missed / seen (most missed first)"], body)


def count_table(counts, runs):
    body = []
    for name in runs:
        cc = [c for c in counts if c["run"] == name]
        if not cc:
            continue
        multi = [c for c in cc if c["human"] > 1]
        under = sum(c["agent"] < c["human"] for c in multi)
        exact = sum(c["agent"] == c["human"] for c in multi)
        body.append([name, len(multi), pct(exact / len(multi)) if multi else "-",
                     pct(under / len(multi)) if multi else "-"])
    return md_table(["run", "labels with >1 instance", "agent lists the right number", "agent lists too few"], body)


def export_labels(rows, n, path, seed=0):
    """Two checks for people: O2 rows (was it really in the video and visible?) and O3 rows (is the name acceptable?)."""
    rng = random.Random(seed)
    o2 = [r for r in rows if r["stage"] == 1]
    o3 = [r for r in rows if r["stage"] == 2]
    rng.shuffle(o2)
    rng.shuffle(o3)
    out = [dict(id=f"lost{i}", task="Is this object clearly visible in the video? Should the agent have listed it?",
                run=r["run"], video=r["video"], label=r["label"], names_given="", first_mention_step=r["first_mention_step"],
                verdict="", note="") for i, r in enumerate(o2[:n])]
    out += [dict(id=f"name{i}", task="Would you accept the agent's name for the human label? (yes / no / unsure)",
                 run=r["run"], video=r["video"], label=r["label"], names_given=r["names_given"],
                 first_mention_step="", verdict="", note="") for i, r in enumerate(o3[:n])]
    write_csv(path, out, ["id", "task", "run", "video", "label", "names_given", "first_mention_step", "verdict", "note"])
    return len(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", action="append", required=True)
    ap.add_argument("--gt_file", default=None, help="pvsg.json-style file: gives object instances (counting)")
    ap.add_argument("--out", default="results/agent_interp/test3")
    ap.add_argument("--export_labels", type=int, default=0)
    a = ap.parse_args(argv)
    runs = load_runs(a.run, a.gt_file)
    rows, counts = run(runs)
    out = Path(a.out)
    write_csv(out / "objects.csv", rows, list(rows[0]) if rows else ["run"])
    rep = ["# Test 3: object funnel", "",
           "Rows are " + ("object instances (from --gt_file)." if rows and rows[0]["instances"]
                          else "object kinds (no --gt_file: instances unknown)."), "",
           "## All", table(rows, runs), "",
           "## Thing vs stuff", table(rows, runs, "kind"), "",
           "## In a human relation or not", table(rows, runs, "in_relation"), "",
           "## By source", table(rows, runs, "source"), "",
           "## Most missed labels (O1 + O2)", most_missed(rows, runs), ""]
    subs = collections.Counter((r["run"], r["sub"]) for r in rows if r["sub"])
    if subs:
        rep += ["## Lost objects and the catalog", md_table(["run", "where", "labels"],
                                                            [[k[0], k[1], v] for k, v in sorted(subs.items())]), ""]
    if counts:
        rep += ["## Counting instances", count_table(counts, runs), ""]
    if a.export_labels:
        k = export_labels(rows, a.export_labels, out / "label_objects.csv")
        rep.append(f"Exported {k} rows to label_objects.csv.")
    (out / "REPORT.md").write_text("\n".join(rep), encoding="utf-8")
    print(f"wrote {out}/objects.csv and {out}/REPORT.md ({len(rows)} object labels)")
    return rows


if __name__ == "__main__":
    main()
