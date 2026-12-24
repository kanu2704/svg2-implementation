"""F3 check: why does the answer step drop relations that a tool reply described? No agent, no model calls.

Takes every human relation that a reply described (passed F1) and whose two objects are in the final graph
(passed F2), and splits them into
    dropped   F3: the final graph has no relation between the two objects
    kept      F4 / F5 / right: the final graph has some relation between them
For each, it reads the reply triplets that described it and records facts that could explain a drop:

    reversed_in_final  the final graph joins them the other way round (object -> subject): not really dropped
    support            how many reply triplets described it (1, 2-3, 4+)
    tools              which tools described it (overview only / skim or focus)
    reply_time         did the supporting triplets give a time (or only [0, 0] / none)
    pred_in_vocab      is a supporting reply predicate a PVSG predicate (as used in the human labels)
    last_seen          was the last supporting step early or late in the trajectory (recency)
    history            how many reply triplets the whole video had (answer prompt size)
    rel_type           spatial / action

The report gives, for each fact, the drop rate (dropped / (dropped + kept)). A fact whose drop rate is much
higher than the overall rate points to a cause. Output: <out>/cases.csv and <out>/REPORT.md.

    python -m tools.agent_interp.f3_check --run ReAct=output/pvsg_train_pure_react_hydrogen_low --level strict \
        --out results/agent_interp/pvsg_train_full_strict/f3_check
"""
import argparse
import collections
from pathlib import Path

from tools.agent_interp.common import (DEFAULT_LEVEL, LEVELS, SPATIAL, inside, load_runs, md_table, norm_pred,
                                       triplet_time_ok, write_csv)


def bin_support(n):
    return "1" if n == 1 else "2-3" if n <= 3 else "4+"


def bin_history(n):
    return "<50" if n < 50 else "50-99" if n < 100 else "100-199" if n < 200 else "200+"


def cases_for_video(video, level, vocab):
    m = video.matcher(level)
    tool_steps = video.tool_steps()
    n_tool = len(tool_steps)
    history = sum(len(s.reply_triplets or []) for s in tool_steps)
    labels = set(video.pred_objects.values())
    out = []
    for g in video.gt_relations:
        sub, pre, obj, spans = g["subject"], g["predicate"], g["object"], g["spans"]
        saw = [s for s in tool_steps if any(inside(t, spans) for t in s.frame_times)]
        support = [(k, s, t) for k, s in enumerate(tool_steps) if s in saw and s.reply_triplets
                   for t in s.reply_triplets
                   if m.ok("object", sub, t[0]) and m.ok("object", obj, t[2]) and triplet_time_ok(spans, t)]
        if not support:
            continue                                   # F0 / F1
        if not any(m.ok("object", sub, p) for p in labels) or not any(m.ok("object", obj, p) for p in labels):
            continue                                   # F2
        pair = [r for r in video.pred_relations if m.ok("object", sub, r[0]) and m.ok("object", obj, r[2])]
        rev = [r for r in video.pred_relations if m.ok("object", obj, r[0]) and m.ok("object", sub, r[2])]
        tools = {s.tool for _, s, _ in support}
        timed = any(len(t) >= 5 and t[3] is not None and not (float(t[3]) == 0 and float(t[4] or 0) == 0)
                    for _, _, t in support)
        last = max(k for k, _, _ in support)
        out.append({
            "video": video.key, "source": video.source,
            "relation": f"{sub} | {pre} | {obj}", "spans": spans,
            "outcome": "dropped" if not pair else "kept",
            "reversed_in_final": "yes" if (not pair and rev) else "no",
            "support": bin_support(len(support)),
            "tools": "overview only" if tools == {"overview"} else "skim/focus",
            "reply_time": "given" if timed else "none / [0,0]",
            "pred_in_vocab": "yes" if any(norm_pred(t[1]) in vocab for _, _, t in support) else "no",
            "last_seen": "last tool step" if last == n_tool - 1 else "earlier step",
            "history": bin_history(history),
            "rel_type": "spatial" if pre in SPATIAL else "action",
            "reply_triplets": " ; ".join(f"{t[0]} | {t[1]} | {t[2]} @ {t[3:5]} ({s.tool})" for _, s, t in support[:4]),
            "final_between": " ; ".join(f"{r[0]} | {r[1]} | {r[2]}" for r in (pair or rev)[:4]),
        })
    return out


FACTS = ["reversed_in_final", "support", "tools", "reply_time", "pred_in_vocab", "last_seen", "history", "rel_type",
         "source"]


def report(rows, level):
    n = len(rows)
    dropped = [r for r in rows if r["outcome"] == "dropped"]
    base = len(dropped) / n if n else 0
    lines = [f"# F3 check: why the answer step drops described relations (level `{level}`)", "",
             f"Relations described by a reply with both objects in the final graph: **{n}**. "
             f"Dropped (F3): **{len(dropped)}** = **{100 * base:.1f}%** (the overall drop rate). "
             "Kept = the final graph has some relation between the two (F4, F5 or right).", "",
             "For each fact: how many relations have it, and how many of those were dropped. "
             "A drop rate well above the overall rate (and with enough relations) points to a cause.", ""]
    for f in FACTS:
        groups = collections.defaultdict(lambda: [0, 0])
        for r in rows:
            groups[r[f]][0] += 1
            groups[r[f]][1] += r["outcome"] == "dropped"
        tab = [[k, tot, d, f"{100 * d / tot:.1f}%", f"{100 * d / max(1, len(dropped)):.0f}%"]
               for k, (tot, d) in sorted(groups.items())]
        lines += [f"## {f}", "", md_table(["value", "relations", "dropped", "drop rate", "share of all drops"], tab), ""]
    rev = sum(r["reversed_in_final"] == "yes" for r in dropped)
    lines += ["## Reading it", "",
              f"- {rev} of the {len(dropped)} dropped relations are in the final graph the other way round "
              "(object -> subject): they were not dropped, only reversed.",
              "- Example cases are in cases.csv (column reply_triplets: what the replies said; final_between: what "
              "the final graph has between the two objects)."]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", action="append", required=True)
    ap.add_argument("--gt_file")
    ap.add_argument("--level", default=DEFAULT_LEVEL, choices=sorted(LEVELS))
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    runs = load_runs(a.run, a.gt_file)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for name, vids in runs.items():
        vocab = {g["predicate"] for v in vids for g in v.gt_relations}
        for v in vids:
            for r in cases_for_video(v, a.level, vocab):
                rows.append({"run": name, **r})
    write_csv(out / "cases.csv", rows, ["run"] + list(rows[0].keys())[1:] if rows else ["run"])
    (out / "REPORT.md").write_text(report(rows, a.level), encoding="utf-8")
    print(f"wrote {out}/REPORT.md ({len(rows)} relations)")


if __name__ == "__main__":
    main()
