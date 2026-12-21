"""Test 4: interventions. Change one input, keep the rest fixed, see what moves.

The interventions themselves are switches in the agent harness (Aditi's repo; see README.md for what each one
changes). This script only COMPARES a baseline run with an intervention run on the same videos:

    compare      relation / object recall and precision per video, paired difference with a 95% CI,
                 Test 1 stage shares before -> after, and the registry's decision rule
    natural      no new run: steps used, early answers, focus clipping, answer failures (I3/I8 data we already have)
    judge-audit  I9: export accepted judge pairs per class for people to label; score the filled file

    python -m tools.agent_interp.test4_interventions compare --id I1 \
        --base ReAct=output/train_react --base ReAct=output/train_react_seed2 \
        --new ReAct+oracle_objects=output/train_react_I1 --new ReAct+oracle_objects=output/train_react_I1_seed2
    python -m tools.agent_interp.test4_interventions natural --run ReAct=... --run Anch=...
    python -m tools.agent_interp.test4_interventions judge-audit export --run ReAct=... --per_class 100
    python -m tools.agent_interp.test4_interventions judge-audit score --labels results/agent_interp/test4/judge_audit.csv
"""
import argparse
import collections
import csv
import random
from pathlib import Path

from tools.agent_interp.common import (DEFAULT_LEVEL, LEVELS, load_runs, md_table, object_scores, paired_bootstrap_diff,
                                       pct, relation_scores, write_csv)
from tools.agent_interp.test1_relation_funnel import STAGES, stage_of

# id: (what changes, hypothesis, metric that should move, decision rule)
REGISTRY = {
    "I1": ("Give the agent the human object list (names only)",
           "Relation recall is held back by missing objects (F2)",
           "rel_recall", "If recall rises >= 5 points: fix object discovery first (catalog / object skim)."),
    "I2": ("Add focus calls on the human relation spans",
           "Points are lost by not looking at the right moment (F0/F5)",
           "rel_recall", "If recall rises >= 5 points: fix where/when the agent looks (coverage, paired skim-focus)."),
    "I3": ("Same windows, 4 vs 8 vs 16 frames per skim",
           "Ctrl wins by looking closer, not by its schedule",
           "rel_recall", "If recall rises with frames and F1 falls: raise frame density for skims."),
    "I4": ("Re-run only the answer step on saved replies (5 repeats / shorter input / bin-by-bin graph)",
           "The answer step loses relations the replies already had (F3) and breaks JSON on long input",
           "answered_rate", "If F3 or failures fall: keep the shorter / incremental answer step."),
    "I5": ("Anch catalog from all replies / human list / Ctrl's final list",
           "The catalog limits what the answer can use",
           "obj_recall", "If recall rises with an all-replies catalog: drop the trigger words."),
    "I6": ("Replace skim/focus frames with grey or another video's frames",
           "Some relations are written from habit, not from the video",
           "rel_precision", "Relations that survive blind frames are habit: list them and consider removing them from the prompt."),
    "I7": ("Vocabulary: reference + open / closed list / no list",
           "Naming, not seeing, costs points (F4 / O3)",
           "rel_recall", "Pick the vocabulary mode with the best strict score; report the others."),
    "I8": ("ReAct with 6 / 10 / 16 steps (or a minimum before answer)",
           "ReAct stops too early",
           "rel_recall", "If recall rises with more steps: add a minimum coverage rule before answer."),
    "I9": ("Hand-label accepted judge pairs per class",
           "'Semantic overlap' accepts wrong pairs",
           "-", "If < 70% of 'semantic overlap' pairs are acceptable: drop the class (use the `middle` level)."),
}
MIN_GAIN = 0.05


def per_video_metrics(vids, level, threshold):
    out = {}
    for v in vids:
        rr, rp = relation_scores(v, level, threshold)
        orc, op = object_scores(v, level)
        out[v.key] = dict(rel_recall=rr, rel_precision=rp, obj_recall=orc, obj_precision=op,
                          answered_rate=float(v.answered), steps=len(v.tool_steps()))
    return out


def stage_shares(vids, level, threshold):
    c = collections.Counter(stage_of(v, g, level, threshold)[0] for v in vids for g in v.gt_relations)
    n = sum(c.values()) or 1
    return [c[i] / n for i in range(len(STAGES))]


def compare(a):
    base = load_runs(a.base, a.gt_file)
    new = load_runs(a.new, a.gt_file)
    (bname, bv), (nname, nv) = next(iter(base.items())), next(iter(new.items()))
    bm, nm = per_video_metrics(bv, a.level, a.threshold), per_video_metrics(nv, a.level, a.threshold)
    lines = [f"# Test 4 compare: {bname} -> {nname}", ""]
    if a.id:
        what, hyp, metric, rule = REGISTRY[a.id]
        lines += [f"**{a.id}**: {what}", f"Hypothesis: {hyp}", f"Decision rule: {rule}", ""]
    body = []
    verdict = None
    for metric in ("rel_recall", "rel_precision", "obj_recall", "obj_precision", "answered_rate", "steps"):
        d, lo, hi, n = paired_bootstrap_diff({k: x[metric] for k, x in bm.items()},
                                             {k: x[metric] for k, x in nm.items()})
        bmean = sum(bm[k][metric] for k in bm) / max(len(bm), 1)
        nmean = sum(nm[k][metric] for k in nm) / max(len(nm), 1)
        fmt = (lambda x: f"{x:.1f}") if metric == "steps" else pct
        sig = "yes" if lo > 0 or hi < 0 else "no"
        body.append([metric, fmt(bmean), fmt(nmean), f"{fmt(d)} [{fmt(lo)} to {fmt(hi)}]", n, sig])
        if a.id and metric == REGISTRY[a.id][2]:
            verdict = "KEEP / act on it" if (lo > 0 and d >= MIN_GAIN) else "no clear effect" if lo <= 0 <= hi else "WORSE"
    lines += [md_table(["metric", bname, nname, "paired change [95% CI]", "videos", "CI excludes 0"], body), ""]
    note = ""
    if any("#" in k for k in bm) or any("#" in k for k in nm):
        note = "Several seeds: video keys carry #seed, and only videos present in both runs with the same seed are paired."
    lines += [note, ""]
    sb, sn = stage_shares(bv, a.level, a.threshold), stage_shares(nv, a.level, a.threshold)
    lines += ["## Relation funnel before -> after",
              md_table(["stage", bname, nname, "change"],
                       [[STAGES[i], pct(sb[i]), pct(sn[i]), f"{100 * (sn[i] - sb[i]):+.0f} pts"] for i in range(len(STAGES))]), ""]
    if verdict:
        lines += [f"**Verdict on {REGISTRY[a.id][2]}: {verdict}** (rule: gain >= {pct(MIN_GAIN)} and CI above 0)", ""]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"compare_{a.id or 'x'}_{bname}_vs_{nname}.md".replace("/", "_").replace("+", "_")
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {path}")


def natural(a):
    runs = load_runs(a.run, a.gt_file)
    body, clip_rows = [], []
    for name, vids in runs.items():
        steps = [len(v.tool_steps()) for v in vids]
        early = sum(1 for v in vids if len(v.tool_steps()) <= 3)
        failed = sum(1 for v in vids if v.failed_answer)
        empty = sum(1 for v in vids if not v.answered)
        clipped = 0
        for v in vids:
            for s in v.tool_steps():
                if s.tool == "focus" and s.requested_window and s.requested_window[1] is not None:
                    try:
                        L = float(s.requested_window[1]) - float(s.requested_window[0])
                    except (TypeError, ValueError):
                        continue
                    if L > 4.0:
                        clipped += 1
                        clip_rows.append(dict(run=name, video=v.key, step=s.index, requested=s.requested_window,
                                              used=s.used_window, reply_start=s.reply[:200]))
        total_focus = sum(1 for v in vids for s in v.tool_steps() if s.tool == "focus")
        tools = collections.Counter(s.tool for v in vids for s in v.tool_steps())
        body.append([name, len(vids), f"{sum(steps) / max(len(steps), 1):.1f}", early, failed, empty,
                     f"{clipped}/{total_focus}", dict(tools)])
        # does recall grow with steps used? (confounded: harder videos may get more steps)
    rep = ["# Test 4 natural data (no new runs)", "",
           md_table(["run", "videos", "mean tool steps", "answered after <= 3 tool steps", "answer step failed",
                     "no relations in answer", "focus windows > 4 s (silently clipped)", "tool calls"], body), "",
           "Steps vs recall is confounded (the agent decides how long to look): use I8 for the causal answer.", ""]
    out = Path(a.out)
    write_csv(out / "focus_clipped.csv", clip_rows, ["run", "video", "step", "requested", "used", "reply_start"])
    (out / "NATURAL.md").write_text("\n".join(rep), encoding="utf-8")
    print(f"wrote {out}/NATURAL.md and focus_clipped.csv")


def judge_export(a):
    runs = load_runs(a.run, a.gt_file)
    pool = collections.defaultdict(set)
    for vids in runs.values():
        for v in vids:
            for (kind, gt, pred), c in v.alignment.items():
                if c != "mismatch" and gt != pred:
                    pool[c].add((kind, gt, pred))
    rng = random.Random(0)
    rows = []
    for c, pairs in sorted(pool.items()):
        pairs = sorted(pairs)
        rng.shuffle(pairs)
        rows += [dict(kind=k, human_label=g, agent_label=p, _judge_class=c, acceptable="", note="")
                 for k, g, p in pairs[:a.per_class]]
    rng.shuffle(rows)
    for i, r in enumerate(rows):
        r["id"] = i
    out = Path(a.out)
    write_csv(out / "judge_audit.csv", rows, ["id", "kind", "human_label", "agent_label", "acceptable", "note", "_judge_class"])
    print(f"wrote {out}/judge_audit.csv ({len(rows)} pairs; fill `acceptable` with yes / no / unsure; "
          "hide the _judge_class column while labelling)")


def judge_score(a):
    with open(a.labels, encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r.get("acceptable", "").strip()]
    c = collections.defaultdict(collections.Counter)
    for r in rows:
        c[(r["_judge_class"], r["kind"])][r["acceptable"].strip().lower()] += 1
    body = []
    for (cls, kind), x in sorted(c.items()):
        n = sum(x.values())
        body.append([cls, kind, n, pct(x["yes"] / n), pct(x["no"] / n), pct(x["unsure"] / n)])
    rep = ["# I9 judge audit", "", md_table(["judge class", "kind", "labelled", "acceptable", "not", "unsure"], body), "",
           REGISTRY["I9"][3]]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "JUDGE_AUDIT.md").write_text("\n".join(rep), encoding="utf-8")
    print(f"wrote {out}/JUDGE_AUDIT.md")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--gt_file", default=None)
    common.add_argument("--level", default=DEFAULT_LEVEL, choices=sorted(LEVELS))
    common.add_argument("--threshold", type=float, default=0.5)
    common.add_argument("--out", default="results/agent_interp/test4")
    c = sub.add_parser("compare", parents=[common])
    c.add_argument("--id", choices=sorted(REGISTRY))
    c.add_argument("--base", action="append", required=True)
    c.add_argument("--new", action="append", required=True)
    n = sub.add_parser("natural", parents=[common])
    n.add_argument("--run", action="append", required=True)
    j = sub.add_parser("judge-audit", parents=[common])
    j.add_argument("action", choices=["export", "score"])
    j.add_argument("--run", action="append")
    j.add_argument("--per_class", type=int, default=100)
    j.add_argument("--labels")
    sub.add_parser("list")
    a = ap.parse_args(argv)
    if a.cmd == "compare":
        compare(a)
    elif a.cmd == "natural":
        natural(a)
    elif a.cmd == "judge-audit":
        judge_export(a) if a.action == "export" else judge_score(a)
    else:
        for k, (what, hyp, metric, rule) in REGISTRY.items():
            print(f"{k}: {what}\n    hypothesis: {hyp}\n    watch: {metric}\n    rule: {rule}")


if __name__ == "__main__":
    main()
