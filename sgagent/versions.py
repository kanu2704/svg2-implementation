"""All metrics for every earlier version and our runs, on the same 80 PVSG tuning videos, with one scorer and one set
of judge answers. No model calls. Earlier predictions are read from the git branches of Aditi's repo (run "git fetch" there first).

  python -m sgagent.versions --aditi_repo <folder> --ours <run folder> [<run folder> ...]      e.g. runs/sgagent/<model>/stage2
"""
import argparse
import json
import subprocess
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from . import data, models, score
from .run import difference

EARLIER = [   # name, branch, folder
    ("Aditi's agent, train run", "main", "output/pvsg_train_pure_react_hydrogen_low"),
    ("Aditi's agent, ref", "aditi/outputs", "output/dev/ref"),
    ("Aditi's agent, ref2", "aditi/outputs", "output/dev/ref2"),
    ("Version 2 base", "aditi/outputs", "output/dev/base"),
    ("Version 2, s1_static", "aditi/outputs", "output/dev/s1_static"),
    ("Version 2, s2_spatial3", "aditi/outputs", "output/dev/s2_spatial3"),
    ("Version 2, s4_focus2", "aditi/outputs", "output/dev/s4_focus2"),
    ("Version 5 base", "aditi/outputs", "output/dev5/base"),
    ("Version 7 (change map)", "claude/harness-v5", "results/v7_pilot40/videos"),
]
LIMITS = (0.1, 0.3, 0.5)


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"git {' '.join(args[:2])} failed in {repo}: {r.stderr.strip()[:300]}\nTry: git -C {repo} fetch origin \"+refs/heads/*:refs/remotes/origin/*\"")
    return r.stdout


def convert(g, vocab):
    """An earlier prediction file as our graph: ids and categories, and [subject, object, predicate, spans]."""
    names = {o.get("object_id", o.get("id")): o.get("category", o.get("label")) for o in g["objects"]}
    rel = defaultdict(list)
    for s, o, p, spans in g.get("relations_seconds") or []:
        if s in names and o in names:
            rel[s, data.norm(p), o] += [x for x in spans if x[1] > x[0]]
    return {"objects": names, "relations": [{"subject": s, "predicate": p, "object": o, "kind": vocab.kind(p), "spans": data.merge(x)}
                                            for (s, p, o), x in rel.items() if x]}


def numbers(graph, rec, vocab, judge):
    """Counts for one video: {metric: [true, predicted, right]}."""
    gt, pred = score.rows({"graph": graph}, rec, vocab)
    out, want, have = {}, Counter(map(data.norm, rec["objects"].values())), Counter(map(data.norm, graph["objects"].values()))
    for kind, j in (("strict", None), ("lenient", judge)):
        for lim in LIMITS:
            pairs = score.match(gt, pred, j, lim)
            out[f"{kind} {lim}"] = [len(gt), len(pred), len(pairs)]
        out[f"{kind} counts"] = score.counts(gt, pred, pairs)
    act = ([g for g in gt if vocab.kind(g[1]) == "action"], [p for p in pred if vocab.kind(p[1]) == "action"])
    sta = ([g for g in gt if vocab.kind(g[1]) == "state"], [p for p in pred if vocab.kind(p[1]) == "state"])
    out["actions"], out["states"] = ([len(a), len(b), len(score.match(a, b))] for a, b in (act, sta))
    out["objects"] = [sum(want.values()), sum(have.values()), sum((want & have).values())]
    out["unjudged"] = sum(("object" if k != 1 else "predicate", g[k], p[k]) not in judge and g[k] != p[k] for g in gt for p in pred for k in range(3))
    return out


def prf(rows):
    t, p, r = np.sum(rows, 0)
    return 200 * r / max(1, t + p), 100 * r / max(1, p), 100 * r / max(1, t)


def table(title, ids, versions, main_name):
    out = [f"## {title}", "", "| version | strict F1 | P | R | strict F1 @0.3 | @0.1 | lenient F1 | P | R | short-action F1 | action F1 | state F1 | object F1 | relations per video |",
           "|" + "---|" * 14]
    for name, v in versions.items():
        if not all(i in v for i in ids):
            continue
        get = lambda k: [v[i][k] for i in ids]  # noqa: E731
        s, n = prf(get("strict 0.5")), prf(get("lenient 0.5"))
        short = score.rates(np.sum(get("strict counts"), 0))["short_f1"]
        cells = [s[0], s[1], s[2], prf(get("strict 0.3"))[0], prf(get("strict 0.1"))[0], *n, short, prf(get("actions"))[0], prf(get("states"))[0], prf(get("objects"))[0],
                 np.mean([x[1] for x in get("strict 0.5")])]
        out.append(f"| {name} | " + " | ".join(f"{c:.1f}" for c in cells) + " |")
    ours = versions.get(main_name)
    if ours and all(i in ours for i in ids):
        out += ["", f"**{main_name} minus each version** (95% range over videos; if it includes 0 it may be chance)", "",
                "| version | strict F1 | lenient F1 | short-action F1 |", "|---|---|---|---|"]
        for name, v in versions.items():
            if name != main_name and all(i in v for i in ids):
                d = lambda k, s: difference([v[i][k] for i in ids], [ours[i][k] for i in ids], s)  # noqa: E731
                out.append(f"| {name} | {d('strict counts', 'f1')} | {d('lenient counts', 'f1')} | {d('strict counts', 'short_f1')} |")
    missing = {n: sum(v[i]["unjudged"] for i in ids) for n, v in versions.items() if all(i in v for i in ids)}
    if any(missing.values()):
        out += ["", "Word pairs without a judge answer (counted as a mismatch, so lenient is a little too low): " + ", ".join(f"{n} {k}" for n, k in missing.items() if k)]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aditi_repo", default="../scenegraphgeneration-reactframework")
    ap.add_argument("--ours", nargs="*", default=[], help="run folders with PVSG results of stage 2")
    ap.add_argument("--judge_cache", nargs="*", default=[str(p) for p in Path("runs/sgagent").glob("judge_*.json")])
    ap.add_argument("--data", default="data/sgagent")
    ap.add_argument("--out", default="runs/sgagent/versions80.md")
    a = ap.parse_args()
    vocab, recs = data.Vocab("pvsg"), {r["id"]: r for r in data.load("pvsg", a.data, 2)}

    votes, files = defaultdict(Counter), {}
    jobs = []
    for name, branch, folder in EARLIER:
        for line in git(a.aditi_repo, "ls-tree", "-r", "--name-only", f"origin/{branch}", folder + "/").splitlines():
            p = Path(line)
            if p.parent.name in recs and p.name in ("scenegraph_raw.json", "semantic_alignment.json"):
                jobs.append((name, p.parent.name, p.name, f"origin/{branch}:{line}"))
    with ThreadPoolExecutor(8) as ex:
        for (name, vid, kind, _), text in zip(jobs, ex.map(lambda j: git(a.aditi_repo, "show", j[3]), jobs)):
            if kind == "scenegraph_raw.json":
                files[name, vid] = json.loads(text)
            else:
                for r in json.loads(text):
                    votes[r["element_type"], r["ground_truth"], r["prediction"]][r["class"]] += 1
    for f in a.judge_cache:
        for r in json.loads(Path(f).read_text()):
            votes[r["element_type"], r["ground_truth"], r["prediction"]][r["class"]] += 1
    judge = {k: c.most_common(1)[0][0] for k, c in votes.items()}      # one answer per word pair, the same for every version

    versions = {n: {} for n, _, _ in EARLIER}
    for (name, vid), g in files.items():
        versions[name][vid] = numbers(convert(g, vocab), recs[vid], vocab, judge)
    last = None
    for folder in a.ours:
        for method in ("base", "double_check", "change_map"):
            got, bad = {}, 0
            for i in recs:
                f = Path(folder) / method / "pvsg" / f"{i}.json"
                if f.is_file():
                    r = json.loads(f.read_text())
                    if models.damaged(r):
                        bad += 1
                    else:
                        got[i] = numbers(r["graph"], recs[i], vocab, judge)
            if bad:
                print(f"{folder} {method}: {bad} videos left out, Gemini did not answer there. Finish the run first (same command again).")
            if got:
                name = f"Ours: {method}" + (", guide" if "_guide" in folder else "")
                versions[name] = got
                print(f"{name}: {len(got)} of {len(recs)} videos")
                last = name if method == "double_check" else last
    v7 = [i for i in recs if i in versions["Version 7 (change map)"]]
    text = "# All versions on the PVSG tuning videos (dev80), Gemini Hydrogen\n\nF1 at tIoU 0.5 unless another limit is given. P = precision, R = recall.\n\n"
    text += table(f"All {len(recs)} videos", list(recs), versions, last) + "\n" + table(f"The {len(v7)} videos of version 7", v7, versions, last)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(text, encoding="utf-8")
    print("\n" + text + f"\nSaved as {a.out}")
    return versions


if __name__ == "__main__":
    main()
