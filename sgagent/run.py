"""Run and score the agent on the tuning videos.

  python -m sgagent.run --model agy/gemini-4-hydrogen-low                         # Stage 1, all three methods
  python -m sgagent.run --model agy/gemini-4-hydrogen-low --judge agy/gemini-helium-low   # adds lenient scores
Stop it at any time and run the same command again: finished videos and calls are kept.
Output: runs/sgagent/<model>/stage<k>/report.md, and per video <method>/<dataset>/<id>.json (everything) and .md (readable).
"""
import argparse
import json
import re
import subprocess
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

from . import agent, data, explain, frames, models, score


def fingerprint():
    """The exact code version, so results of different code are never mixed up."""
    here = Path(__file__).parent
    git = lambda *a: subprocess.run(["git", "-C", str(here), *a], capture_output=True, text=True).stdout.strip()  # noqa: E731
    return {"commit": git("rev-parse", "--short", "HEAD"), "changed_files": bool(git("status", "--porcelain", "--", "."))}


def one(record, method, model, vocab, args, out):
    path = out / method / record["dataset"] / f"{data.file_id(record['id'])}.json"
    if path.is_file():
        r = json.loads(path.read_text())
        if not models.damaged(r):
            return r                                 # else: an agy error was stored as an answer by earlier code, so redo it
    vp = data.video_path(args.data, record)
    video = frames.Video(vp) if vp.is_file() or not args.model.startswith("sim") else None
    r = agent.run(record, video, model, method, vocab, args.guide == "on")
    r["code"] = args.code
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(r, ensure_ascii=False))
    tmp.replace(path)
    c = r["cost"]
    print(f"  {record['dataset']:7}{record['id'][:40]:42}{method:13}{c['frames']:3} frames {c['images_sent']:4} images {c['calls']:3} calls"
          f"  {len(r['graph']['relations']):3} relations", flush=True)
    return r


def analyse(results, records, vocabs, judge, out):
    """Per video: counts (strict, lenient, ceiling), reasons, double-check quality; writes the readable pages."""
    table = {}
    for (ds, vid, method), r in results.items():
        rec, v = records[ds, vid], vocabs[ds]
        gt, pred = score.rows(r, rec, v)
        pairs = score.match(gt, pred)
        missed, extra = explain.why(gt, pred, pairs, r["frames"], r["notebook"]["entities"])
        _, best = score.rows(explain.ceiling(rec, r, v), rec, v)
        t = {"strict": score.counts(gt, pred, pairs), "ceiling": score.counts(gt, best, score.match(gt, best)), "missed": missed, "extra": extra,
             "short_missed": [m for m, g in zip(missed, gt) if g[4]], "check": explain.check_quality(r, rec), "cost": r["cost"],
             "off_list": sum("not in the word list" in p["what"] for p in r["notebook"]["problems"]),
             "bad_json": sum(not (e["parsed"] or e.get("repaired") or e.get("blocked")) for e in r["log"]),
             "blocked": sum(bool(e.get("blocked")) for e in r["log"]),
             "skipped_frames": sum(x is None for x in r["notebook"]["visible"].values())}
        if judge:
            t["lenient"] = score.counts(gt, pred, score.match(gt, pred, judge(gt, pred) if gt and pred else {}))
        table[ds, vid, method] = t
        (out / method / ds / f"{data.file_id(vid)}.md").write_text(explain.page(r, rec, gt, pred, pairs, missed, extra), encoding="utf-8")
    return table


def difference(a, b, key):
    """b minus a with a 95% range: videos drawn again 2000 times, the same videos for both."""
    a, b, rng = np.array(a), np.array(b), np.random.default_rng(0)
    f = lambda x: score.rates(x.sum(0))[key]  # noqa: E731
    d = [f(b[i]) - f(a[i]) for i in rng.integers(0, len(a), (2000, len(a)))]
    return f"{f(b) - f(a):+.1f} [{np.percentile(d, 2.5):+.1f}, {np.percentile(d, 97.5):+.1f}]"


def report(table, methods, datasets, failed, args, notes=()):
    out = [f"# Stage {args.stage}: {args.model}, labelling guide {args.guide}", "", f"Code {args.code['commit']}{' + uncommitted changes' if args.code['changed_files'] else ''}. "
           "Tuning videos only. F1 at tIoU 0.5; each dataset is scored with its own word lists. "
           "The range in brackets is a 95% range over videos; if it includes 0, the difference may be chance.", ""]
    for n in notes:
        out += [n, ""]
    if failed:
        out += [f"**{len(failed)} runs failed and are missing below (run the command again):**", ""] + [f"- {' '.join(k)}: {e}" for k, e in failed.items()] + [""]
    for ds in datasets:
        vids = sorted({v for d, v, _ in table if d == ds})
        ok = [v for v in vids if all((ds, v, m) in table for m in methods)]
        if not ok:
            out += [f"## {ds}", "", "no video finished with every method", ""]
            continue
        out += [f"## {ds} ({len(ok)} videos{'' if len(ok) == len(vids) else f'; {len(vids) - len(ok)} left out: not finished with every method'})", ""]
        get = lambda m, k: [table[ds, v, m][k] for v in ok]  # noqa: E731
        kinds = ["strict"] + (["lenient"] if all("lenient" in table[ds, v, m] for v in ok for m in methods) else [])
        short = ds != "vidvrd"
        out += ["| method | words | F1 | vs base | precision | recall |" + (" short-action F1 | vs base | short recall |" if short else "") + " images sent per video |",
                "|---|---|---|---|---|---|" + ("---|---|---|" if short else "") + "---|"]
        for kind in kinds:
            for m in methods:
                c = get(m, kind)
                r, vs = score.rates(np.sum(c, 0)), lambda key: difference(get("base", kind), c, key) if "base" in methods and m != "base" else "-"
                out.append(f"| {m} | {kind} | **{r['f1']:.1f}** | {vs('f1')} | {r['precision']:.1f} | {r['recall']:.1f} |"
                           + (f" **{r['short_f1']:.1f}** | {vs('short_f1')} | {r['short_recall']:.1f} |" if short else "")
                           + f" {np.mean([x['images_sent'] for x in get(m, 'cost')]):.0f} |")
        if short:
            out += ["", f"Short actions (1-4 s): {int(np.sum(get(methods[0], 'strict'), 0)[3])} true ones."]
        else:
            out += ["", "Scored only inside the labelled 30-frame windows, so lengths are cut off and short actions are not reported here."]
        out += ["", "**If the model had read the same frames perfectly** (ceiling of frame choice + notebook): " + "; ".join(
            f"{m} {score.rates(np.sum(get(m, 'ceiling'), 0))['f1']:.1f}" + (f" (short {score.rates(np.sum(get(m, 'ceiling'), 0))['short_f1']:.1f})" if short else "") for m in methods), ""]
        for title, field, names in (("Why true relations were missed", "missed", explain.MISSED), ("Short actions only", "short_missed", explain.MISSED),
                                    ("Why predictions did not count", "extra", explain.EXTRA)):
            if field == "short_missed" and not short:
                continue
            tot = {m: [x for xs in get(m, field) for x in xs] for m in methods}
            out += [f"| {title} | " + " | ".join(methods) + " |", "|---|" + "---|" * len(methods)]
            out += [f"| {text} | " + " | ".join(f"{tot[m].count(k)} ({100 * tot[m].count(k) / max(1, len(tot[m])):.0f}%)" for m in methods) + " |" for k, text in names.items()] + [""]
        if "double_check" in methods:
            g, b = np.sum(get("double_check", "check"), 0)
            out.append(f"Double-check: of the marks it put in doubt (\"?\") that the labels can judge, {g} were really wrong and {b} were right.")
        out += ["Model replies: " + "; ".join(f"{m}: {sum(get(m, 'bad_json'))} unreadable, {sum(get(m, 'blocked'))} blocked by the provider's safety filter, {sum(get(m, 'skipped_frames'))} frames skipped, {sum(get(m, 'off_list'))} words not in the list" for m in methods), ""]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True, help="agy/<name>, sim, sim:0.3:0.05, or a model name on the server at QWEN_BASE_URL")
    ap.add_argument("--stage", choices=["1", "2"], default="1", help="1 = 40 videos, 2 = 160 videos")
    ap.add_argument("--methods", default=",".join(agent.METHODS), help="default: all three; double_check is the method itself")
    ap.add_argument("--datasets", default=",".join(data.DATASETS))
    ap.add_argument("--limit", type=int, help="only the first N videos of each dataset (for a try-out)")
    ap.add_argument("--workers", type=int, default=2, help="videos at the same time")
    ap.add_argument("--judge", help="word judge for the lenient score, e.g. agy/gemini-helium-low")
    ap.add_argument("--thinking", choices=["off", "low", "medium", "xhigh"], default="low", help="Qwen only")
    ap.add_argument("--guide", choices=["on", "off"], default="on", help="tell the model how the dataset is labelled (prompts.GUIDE)")
    ap.add_argument("--data", default="data/sgagent", help="made by python -m sgagent.prepare")
    ap.add_argument("--out", default="runs/sgagent")
    ap.add_argument("--aditi_repo", default="../scenegraphgeneration-reactframework", help="for agy and the judge")
    args = ap.parse_args(argv)
    methods, datasets = args.methods.split(","), args.datasets.split(",")
    if set(methods) - set(agent.METHODS) or set(datasets) - set(data.DATASETS):
        ap.error(f"methods: {', '.join(agent.METHODS)}; datasets: {', '.join(data.DATASETS)}")
    args.code = fingerprint()

    vocabs, records = {d: data.Vocab(d) for d in datasets}, {}
    for d in datasets:
        try:
            rows = data.load(d, args.data, args.stage)[:args.limit]
        except FileNotFoundError as e:
            raise SystemExit(f"missing {e.filename}. Run first: python -m sgagent.prepare --stage {args.stage}")
        records.update({(d, r["id"]): r for r in rows})
    if not args.model.startswith("sim"):
        gone = [str(data.video_path(args.data, r)) for r in records.values() if not data.video_path(args.data, r).is_file()]
        if gone:
            raise SystemExit(f"{len(gone)} videos are missing (first: {gone[0]}). Run: python -m sgagent.prepare --stage {args.stage}")
    safe = re.sub(r"[^\w.-]+", "_", args.model) + (f"_thinking-{args.thinking}" if "/" in args.model and not args.model.startswith("agy/") else "")
    safe += "_guide" if args.guide == "on" else ""
    out, cache = Path(args.out) / safe / f"stage{args.stage}", Path(args.out) / "cache"
    model = models.make(args.model, cache, args.aditi_repo, args.thinking)
    judge_model = None
    print(f"{len(records)} videos x {len(methods)} methods, {args.model} -> {out}", flush=True)
    results, failed, notes = {}, {}, []

    def video_job(rec):                              # one video: base first, so double_check reuses its reading
        for m in sorted(methods, key=agent.METHODS.index):
            key = (rec["dataset"], rec["id"], m)
            try:
                results[key] = one(rec, m, model, vocabs[rec["dataset"]], args, out)
            except models.QuotaReached:
                return
            except Exception as e:
                failed[key] = f"{type(e).__name__}: {str(e)[:200]}"
                print(f"  FAILED {' '.join(key)}: {failed[key]}", flush=True)
                if not isinstance(e, models.CallFailed):
                    traceback.print_exc()
    try:
        with ThreadPoolExecutor(args.workers) as ex:
            list(ex.map(video_job, records.values()))
        if model.quota:                              # no report: half-read videos would give wrong scores
            whole = sum(all((d, i, m) in results for m in methods) for d, i in records)
            print(f"\nSTOPPED, no scores yet: {model.quota}\n{whole} of {len(records)} videos are finished and saved. "
                  "Run the same command again after the reset; it goes on from here.")
            return 2
        table = analyse(results, records, vocabs, None, out)
        if args.judge:
            try:
                judge_model = models.make(args.judge, cache, args.aditi_repo)
                judge = score.WordJudge(judge_model, args.aditi_repo, Path(args.out) / f"judge_{re.sub(r'[^a-zA-Z0-9.-]+', '_', args.judge)}.json")
                table = analyse(results, records, vocabs, judge, out)
            except (Exception, SystemExit) as e:     # never lose the strict scores because the judge failed
                notes.append(f"**No lenient scores: the word judge failed ({str(e)[:200]}). Run the command again.**")
    finally:
        model.close()
        if judge_model:
            judge_model.close()
    out.mkdir(parents=True, exist_ok=True)
    versions = sorted({str(r["code"]["commit"]) + ("+" if r["code"]["changed_files"] else "") for r in results.values()})
    if len(versions) > 1:
        notes.append(f"**Careful: these results come from {len(versions)} code versions ({', '.join(versions)}). Use a new --out folder after changing the agent.**")
    text = report(table, methods, datasets, failed, args, notes)
    (out / "report.md").write_text(text, encoding="utf-8")
    (out / "per_video.json").write_text(json.dumps({" ".join(k): v for k, v in sorted(table.items())}, indent=1))
    print("\n" + text + f"\nSaved in {out}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
