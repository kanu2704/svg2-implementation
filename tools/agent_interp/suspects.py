"""Known suspects: problems seen in the code / earlier runs that the new runs may still show.

Each suspect has an id (the letter/number from our bug list), what it is, and an automatic signal computed from
the run folders. A signal is a SYMPTOM, not proof: confirm with the matching Test 4 intervention.

    B4  focus window silently cut to 4 s
    B5  Pure ReAct answers after very few steps
    B6  overview sends only 4-6 frames, whatever the video length
    C7  catalog update reads only the first 2000 chars of a reply (overview: 3500)
    C8  catalog update sees only category names, so a second adult / cup is merged
    C9  one extra catalog call per step (cost)
    D10 whole history goes into one answer prompt (long input -> JSON breaks / relations dropped)
    D11 answer fails twice -> the video ends with no graph

    python -m tools.agent_interp.suspects --run ReAct=... --run Anch=... [--gt_file pvsg.json] --out results/agent_interp/suspects
"""
import argparse
import collections
from pathlib import Path

from tools.agent_interp.common import (DEFAULT_LEVEL, Matcher, inside, label_words, load_runs, md_table, pct,
                                       write_csv)
from tools.agent_interp.test1_relation_funnel import stage_of

CATALOG_CUT = 2000
OVERVIEW_CUT = 3500
FOCUS_MAX = 4.0

SUSPECTS = {
    "B4": ("Focus window silently cut to 4 s", "Test 1 F0, Test 4 natural, Test 5 tool_mismatch",
           "requested_window / used_window per step"),
    "B5": ("Pure ReAct answers after very few steps", "Test 1 F0, Test 4 natural + I8, Test 5 answered_early",
           "-"),
    "B6": ("Overview has only 4-6 frames for any length", "Test 3 O1 by video length, Test 1 F0/F1, I3", "-"),
    "C7": ("Catalog update reads only the first 2000 chars", "Test 3 O2 (mentioned, then lost)",
           "catalog_after, catalog_update_input_chars"),
    "C8": ("Second instance of a known kind is merged", "Test 3 counting table", "--gt_file with instances"),
    "C9": ("One extra catalog call per step (cost)", "cost only", "model_calls per step"),
    "D10": ("Whole history in one answer prompt", "Test 1 F3, Test 2 unsupported, Test 5 answer_step_broke, I4",
            "answer_log.json, reply_triplets"),
    "D11": ("Answer fails twice -> no graph", "Test 4 natural; official score must count it as 0",
            "answer_log.json"),
}


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def check_run(name, vids, level):
    out = {}
    rows = []

    # ---- B4: clipped focus windows, and F0 relations that the requested (not the used) window covered
    clipped, focus_total, hidden = 0, 0, 0
    f0_total = 0
    for v in vids:
        clipped_windows = []
        for s in v.tool_steps():
            if s.tool != "focus" or not s.requested_window:
                continue
            focus_total += 1
            a, b = (_num(x) for x in s.requested_window)
            if a is None or b is None:
                continue
            if b - a > FOCUS_MAX + 1e-6:
                clipped += 1
                clipped_windows.append((a, b, s.used_window))
                rows.append(dict(run=name, suspect="B4", video=v.key, step=s.index,
                                 detail=f"asked {a:.1f}-{b:.1f}s, used {s.used_window}"))
        for g in v.gt_relations:
            st, _, _ = stage_of(v, g, level, 0.5)
            if st != 0:
                continue
            f0_total += 1
            if any(any(min(b, e) > max(a, s0) for s0, e in g["spans"]) for a, b, _ in clipped_windows):
                hidden += 1
    out["B4"] = (f"{clipped}/{focus_total} focus calls cut; {hidden}/{f0_total} 'not looked at' (F0) relations "
                 f"were inside a window the agent asked for but never got", clipped > 0)

    # ---- B5: early answers and their F0 share
    early = [v for v in vids if len(v.tool_steps()) <= 3]
    def f0_share(vs):
        st = [stage_of(v, g, level, 0.5)[0] for v in vs for g in v.gt_relations]
        return (sum(x == 0 for x in st) / len(st)) if st else 0.0
    rest = [v for v in vids if len(v.tool_steps()) > 3]
    out["B5"] = (f"{len(early)}/{len(vids)} videos answered after <= 3 tool steps; F0 share {pct(f0_share(early))} "
                 f"in those vs {pct(f0_share(rest))} in the rest", len(early) > 0)
    for v in early:
        rows.append(dict(run=name, suspect="B5", video=v.key, step=len(v.tool_steps()), detail="early answer"))

    # ---- B6: seconds between overview frames, and objects never mentioned by video length
    gaps = []
    by_len = collections.defaultdict(lambda: [0, 0])
    durs = sorted(v.duration for v in vids)
    cut1, cut2 = (durs[len(durs) // 3], durs[2 * len(durs) // 3]) if durs else (0, 0)
    for v in vids:
        ov = [s for s in v.steps if s.tool == "overview"]
        if ov and len(ov[0].frame_times) > 1:
            gaps.append(v.duration / (len(ov[0].frame_times) - 1))
        lb = "short" if v.duration <= cut1 else "medium" if v.duration <= cut2 else "long"
        m = Matcher(v.alignment, "paper")
        for label in set(v.gt_object_labels):
            words = label_words(v, label, m)
            seen = any(any(w in s.reply.lower() for w in words) for s in v.tool_steps())
            by_len[lb][0] += not seen
            by_len[lb][1] += 1
    gtxt = f"median {sorted(gaps)[len(gaps) // 2]:.1f}s, max {max(gaps):.1f}s" if gaps else "n/a"
    otxt = ", ".join(f"{k} videos {pct(a / b)}" for k, (a, b) in sorted(by_len.items()) if b)
    worse = by_len["long"][1] and by_len["short"][1] and \
        by_len["long"][0] / by_len["long"][1] > by_len["short"][0] / by_len["short"][1]
    out["B6"] = (f"gap between overview frames: {gtxt}; objects never mentioned: {otxt}", bool(worse))

    # ---- C7: objects first named only after the cut point of a reply (Anchored only)
    anchored = any(s.catalog_after is not None for v in vids for s in v.steps) or "anch" in name.lower()
    if anchored:
        long_replies = sum(len(s.reply) > (OVERVIEW_CUT if s.tool == "overview" else CATALOG_CUT)
                           for v in vids for s in v.tool_steps())
        n_replies = sum(1 for v in vids for s in v.tool_steps())
        late_only, lost = 0, 0
        for v in vids:
            m = Matcher(v.alignment, "paper")
            preds = set(v.pred_objects.values())
            for label in set(v.gt_object_labels):
                if any(m.ok("object", label, p) for p in preds):
                    continue
                words = label_words(v, label, m)
                hits = []
                for s in v.tool_steps():
                    txt = s.reply.lower()
                    cut = OVERVIEW_CUT if s.tool == "overview" else CATALOG_CUT
                    pos = [txt.find(w) for w in words if txt.find(w) >= 0]
                    if pos:
                        hits.append(min(pos) >= cut)
                if hits:
                    lost += 1
                    if all(hits):
                        late_only += 1
                        rows.append(dict(run=name, suspect="C7", video=v.key, step="", detail=f"'{label}' named only after the cut"))
        out["C7"] = (f"{long_replies}/{n_replies} replies longer than the cut; {late_only}/{lost} lost objects were "
                     f"named ONLY after the cut (the catalog never saw them)", late_only > 0)
    else:
        out["C7"] = ("not an Entity-anchored run", False)

    # ---- C8: instance merging (needs instances from --gt_file)
    if any(v.gt_objects_are_instances for v in vids):
        under, multi = 0, 0
        for v in vids:
            m = Matcher(v.alignment, "middle")
            human = collections.Counter(v.gt_object_labels)
            for label, n_h in human.items():
                if n_h < 2:
                    continue
                multi += 1
                n_p = sum(1 for p in v.pred_objects.values() if m.ok("object", label, p))
                if 0 < n_p < n_h:
                    under += 1
                    rows.append(dict(run=name, suspect="C8", video=v.key, step="", detail=f"{label}: human {n_h}, agent {n_p}"))
        out["C8"] = (f"{under}/{multi} labels with 2+ instances were found but with too few instances", under > 0)
    else:
        out["C8"] = ("n/a: needs --gt_file with object instances (PVSG has them; SVG2 does not)", False)

    # ---- C9: catalog calls
    calls = [c for v in vids for s in v.steps for c in (getattr(s, "model_calls", None) or [])]
    if not anchored:
        out["C9"] = ("not an Entity-anchored run", False)
    else:
        out["C9"] = (("catalog calls logged: " + str(sum(1 for c in calls if c.get("purpose") == "catalog_update")))
                     if calls else f"not logged; up to {sum(len(v.tool_steps()) for v in vids)} extra calls (one per tool step)",
                     False)

    # ---- D10: F3 share by history length (longer history -> more relations not written?)
    hist = []
    for v in vids:
        n = sum(len(s.reply) for s in v.tool_steps())
        st = [stage_of(v, g, level, 0.5)[0] for g in v.gt_relations]
        hist.append((n, st, v))
    hist.sort(key=lambda x: x[0])
    half = len(hist) // 2
    def f3(part):
        st = [x for _, s, _ in part for x in s]
        return (sum(x == 3 for x in st) / len(st)) if st else 0.0
    short_f3, long_f3 = f3(hist[:half]), f3(hist[half:])
    failed = sum(v.failed_answer for v in vids)
    out["D10"] = (f"F3 (not written) share: {pct(short_f3)} in videos with shorter history vs {pct(long_f3)} with longer "
                  f"history; answer step failed in {failed}/{len(vids)} videos", long_f3 > short_f3 or failed > 0)

    # ---- D11: no graph at the end
    empty = [v for v in vids if not v.pred_relations]
    for v in empty:
        rows.append(dict(run=name, suspect="D11", video=v.key, step="",
                         detail="answer failed" if v.failed_answer else "graph has no relations"))
    out["D11"] = (f"{len(empty)}/{len(vids)} videos end with no relations ({sum(v.failed_answer for v in empty)} from a "
                  f"failed answer step). They must count as 0 in the official score, not be skipped", len(empty) > 0)
    return out, rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", action="append", required=True)
    ap.add_argument("--gt_file")
    ap.add_argument("--level", default=DEFAULT_LEVEL)
    ap.add_argument("--out", default="results/agent_interp/suspects")
    a = ap.parse_args(argv)
    runs = load_runs(a.run, a.gt_file)
    lines = ["# Known suspects (problems seen before; check whether they are still there)", "",
             "A flagged signal is a symptom, not proof. Confirm with the Test 4 intervention named in the README.", "",
             md_table(["id", "problem", "caught by", "logging needed"],
                      [[k, v[0], v[1], v[2]] for k, v in SUSPECTS.items()]), ""]
    all_rows = []
    for name, vids in runs.items():
        res, rows = check_run(name, vids, a.level)
        all_rows += rows
        lines += [f"## {name}", md_table(["id", "signal", "still showing?"],
                                         [[k, res[k][0], "YES" if res[k][1] else "-"] for k in SUSPECTS]), ""]
    out = Path(a.out)
    write_csv(out / "suspect_cases.csv", all_rows, ["run", "suspect", "video", "step", "detail"])
    (out / "SUSPECTS.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out}/SUSPECTS.md and suspect_cases.csv ({len(all_rows)} example cases)")


if __name__ == "__main__":
    main()
