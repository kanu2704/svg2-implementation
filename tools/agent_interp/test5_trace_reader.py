"""Test 5: read the traces of failed relations, by people and by an LLM, with one fixed list of labels.

Steps
  1. export   pick failed human relations from Test 1 (stratified by run x stage x source), write
              cases.jsonl (full trace text per case) and two blank label sheets (labels_A.csv, labels_B.csv)
  2. people   two people label the same cases (start with 40) WITHOUT seeing each other's sheet
  3. agree    Cohen's kappa between the two people; list disagreements to settle and to refine the label list
  4. llm      the trace reader labels the cases (NIM model, JSON out); `--dry-run` writes the prompts only
  5. check    kappa between the reader and the settled human labels; only if kappa >= 0.6 is the reader used
              on all failed cases (`llm --all`), and its label counts go in the report

    python -m tools.agent_interp.test5_trace_reader export --relations results/agent_interp/test1/relations.csv \
        --run Ctrl=... --run ReAct=... --run Anch=... --n 40
    python -m tools.agent_interp.test5_trace_reader agree --a labels_A.csv --b labels_B.csv
    python -m tools.agent_interp.test5_trace_reader llm --cases cases.jsonl --model google/gemma-4-31b-it [--dry-run]
    python -m tools.agent_interp.test5_trace_reader check --human labels_settled.csv --llm llm_labels.csv
"""
import argparse
import collections
import csv
import json
import random
from pathlib import Path

from tools.agent_interp.common import load_runs, md_table, write_csv

LABELS = {
    "never_planned": "The agent never planned to look at that time (no tool call covers it).",
    "too_coarse": "A tool covered the time, but with too few frames / too wide a window to see it.",
    "wrong_query": "A tool looked there, but the query asked about something else.",
    "seen_then_ignored": "A tool reply describes the relation (or both objects together), but later steps / the answer ignore it.",
    "answered_early": "The agent answered while steps were left and parts of the video were unchecked.",
    "renamed_or_merged": "The object was seen but given another name, or merged with another object / ID.",
    "tool_mismatch": "The tool did not do what the agent thought (e.g. focus window silently cut to 4 s, wrong frames).",
    "answer_step_broke": "The answer step dropped the relation or broke the output (bad JSON, empty graph).",
    "vlm_wrong": "The VLM reply is wrong about the video (missed or misdescribed it when it should have seen it).",
    "label_doubt": "The human label itself looks wrong or unclear.",
    "other": "None of the above (say what in the note).",
}

PROMPT = """You are checking why a video agent missed one relation from the human labels.
The agent sees only text. Each step it chose a tool: overview (few frames of the whole video), skim (a window,
4-8 frames), focus (a short window, cut to 4 seconds by the tool). The tool sent frames to a vision model and
the reply came back as text. At the end the agent wrote a scene graph.

Missed relation: {relation}  (time: {spans} s, video length {duration:.1f} s)
Funnel stage from the automatic test: {stage} ({why})
Frames each tool sent (seconds): see "frames" per step.

Trace:
{trace}

Final objects: {objects}
Final relations involving these objects: {final}

Choose ONE main label and up to two extra labels from this list:
{labels}

Answer with JSON only:
{{"main": "<label>", "extra": ["<label>", ...], "step": <step number where it went wrong or null>,
  "evidence": "<short quote from the trace>", "explanation": "<one sentence>"}}"""


def trace_text(video, max_reply=1500):
    out = []
    for s in video.steps:
        fr = ", ".join(f"{t:.1f}" for t in s.frame_times) if s.frame_times else "-"
        est = " (estimated)" if s.frames_estimated and s.frame_times else ""
        reply = s.reply if len(s.reply) <= max_reply else s.reply[:max_reply] + " [...]"
        out.append(f"--- step {s.index}: {s.tool}({json.dumps(s.params)[:200]})\nthought: {s.thought[:600]}\n"
                   f"frames{est}: {fr}\nreply: {reply}")
    return "\n".join(out)


def export(a):
    runs = load_runs(a.run, a.gt_file)
    vids = {(v.run, v.key): v for vs in runs.values() for v in vs}
    with open(a.relations, encoding="utf-8") as f:
        rel = [r for r in csv.DictReader(f) if r["stage"] != "6"]
    strata = collections.defaultdict(list)
    for r in rel:
        strata[(r["run"], r["stage"], r["source"])].append(r)
    rng = random.Random(a.seed)
    keys = sorted(strata)
    for k in keys:
        rng.shuffle(strata[k])
    pick = []
    while len(pick) < a.n and any(strata[k] for k in keys):   # round-robin over strata
        for k in keys:
            if strata[k] and len(pick) < a.n:
                pick.append(strata[k].pop())
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    sheet = []
    with open(out / "cases.jsonl", "w", encoding="utf-8") as f:
        for i, r in enumerate(pick):
            v = vids.get((r["run"], r["video"]))
            if v is None:
                continue
            words = {r["subject"], r["object"]}
            final = [f"{x[0]} - {x[1]} - {x[2]} {x[3]}" for x in v.pred_relations if x[0] in words or x[2] in words][:20]
            case = dict(case_id=i, run=r["run"], video=r["video"], source=r["source"],
                        relation=f"{r['subject']} - {r['predicate']} - {r['object']}", spans=r["spans"],
                        duration=v.duration, stage=r["stage_name"], why=r["why"], trace=trace_text(v),
                        objects=sorted(set(v.pred_objects.values())), final=final)
            f.write(json.dumps(case) + "\n")
            sheet.append(dict(case_id=i, run=r["run"], video=r["video"], relation=case["relation"], spans=r["spans"],
                              stage=r["stage_name"], main="", extra="", step="", note=""))
    for who in ("A", "B"):
        write_csv(out / f"labels_{who}.csv", sheet, ["case_id", "run", "video", "relation", "spans", "stage",
                                                    "main", "extra", "step", "note"])
    (out / "LABELS.md").write_text("# Label list\n\n" + "\n".join(f"- `{k}`: {v}" for k, v in LABELS.items()) +
                                   "\n\nWatch the video at the relation's time, then read cases.jsonl for that case_id.\n",
                                   encoding="utf-8")
    print(f"wrote {len(sheet)} cases to {out}/cases.jsonl, labels_A.csv, labels_B.csv, LABELS.md")


def read_sheet(path):
    with open(path, encoding="utf-8") as f:
        return {r["case_id"]: r["main"].strip() for r in csv.DictReader(f) if r.get("main", "").strip()}


def kappa(x, y):
    keys = sorted(set(x) & set(y))
    if not keys:
        return float("nan"), 0, []
    agree = sum(x[k] == y[k] for k in keys) / len(keys)
    cx, cy = collections.Counter(x[k] for k in keys), collections.Counter(y[k] for k in keys)
    chance = sum(cx[c] * cy[c] for c in set(cx) | set(cy)) / len(keys) ** 2
    k = (agree - chance) / (1 - chance) if chance < 1 else 1.0
    return k, len(keys), [kk for kk in keys if x[kk] != y[kk]]


def agree_cmd(a, xa, xb, names):
    x, y = read_sheet(xa), read_sheet(xb)
    k, n, dis = kappa(x, y)
    bad = sorted({v for v in list(x.values()) + list(y.values()) if v not in LABELS})
    lines = [f"# Agreement {names[0]} vs {names[1]}", "", f"cases labelled by both: {n}",
             f"Cohen's kappa: {k:.2f} (>= 0.6 usable, >= 0.8 good)", ""]
    if bad:
        lines += [f"Labels not in the list: {bad}", ""]
    if dis:
        lines += ["## Disagreements to settle", md_table(["case", names[0], names[1]], [[d, x[d], y[d]] for d in dis])]
    conf = collections.Counter((x[kk], y[kk]) for kk in set(x) & set(y))
    lines += ["", "## Pairs", md_table([names[0], names[1], "cases"], [[p[0], p[1], c] for p, c in conf.most_common()])]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"AGREE_{names[0]}_{names[1]}.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"kappa {k:.2f} on {n} cases; wrote {path}")


def llm(a):
    cases = [json.loads(line) for line in open(a.cases, encoding="utf-8")]
    labels = "\n".join(f"- {k}: {v}" for k, v in LABELS.items())
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    prompts = []
    for c in cases:
        p = PROMPT.format(relation=c["relation"], spans=c["spans"], duration=c["duration"], stage=c["stage"],
                          why=c["why"], trace=c["trace"][-a.max_chars:], objects=", ".join(c["objects"]),
                          final="; ".join(c["final"]) or "none", labels=labels)
        prompts.append((c, p))
    if a.dry_run:
        with open(out / "llm_prompts.jsonl", "w", encoding="utf-8") as f:
            for c, p in prompts:
                f.write(json.dumps({"case_id": c["case_id"], "prompt": p}) + "\n")
        print(f"dry run: wrote {len(prompts)} prompts to {out}/llm_prompts.jsonl")
        return
    from tools.nim import ask, nim_client   # needs NVIDIA_API_KEY
    client = nim_client()
    rows = []
    for c, p in prompts:
        try:
            r = ask(client, a.model, [{"role": "user", "content": p}], {"temperature": 0.0})
            main = str(r.get("main", "")).strip()
            rows.append(dict(case_id=c["case_id"], run=c["run"], video=c["video"], relation=c["relation"],
                             stage=c["stage"], main=main if main in LABELS else "other",
                             extra=";".join(x for x in r.get("extra", []) if x in LABELS), step=r.get("step"),
                             evidence=str(r.get("evidence", ""))[:300], note=str(r.get("explanation", ""))[:300]))
        except Exception as e:  # noqa: BLE001
            rows.append(dict(case_id=c["case_id"], run=c["run"], video=c["video"], relation=c["relation"],
                             stage=c["stage"], main="", note=f"reader failed: {e}"))
    write_csv(out / "llm_labels.csv", rows, ["case_id", "run", "video", "relation", "stage", "main", "extra",
                                             "step", "evidence", "note"])
    counts = collections.Counter((r["run"], r["main"]) for r in rows if r["main"])
    (out / "LLM_COUNTS.md").write_text(md_table(["run", "label", "cases"], [[k[0], k[1], v] for k, v in sorted(counts.items())]),
                                       encoding="utf-8")
    print(f"wrote {out}/llm_labels.csv and LLM_COUNTS.md")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export")
    e.add_argument("--relations", required=True, help="relations.csv from Test 1")
    e.add_argument("--run", action="append", required=True)
    e.add_argument("--gt_file")
    e.add_argument("--n", type=int, default=40)
    e.add_argument("--seed", type=int, default=0)
    e.add_argument("--out", default="results/agent_interp/test5")
    g = sub.add_parser("agree")
    g.add_argument("--a", required=True)
    g.add_argument("--b", required=True)
    g.add_argument("--out", default="results/agent_interp/test5")
    m = sub.add_parser("llm")
    m.add_argument("--cases", required=True)
    m.add_argument("--model", default="google/gemma-4-31b-it")
    m.add_argument("--max_chars", type=int, default=24000, help="keep the end of long traces")
    m.add_argument("--dry-run", action="store_true")
    m.add_argument("--out", default="results/agent_interp/test5")
    c = sub.add_parser("check")
    c.add_argument("--human", required=True)
    c.add_argument("--llm", required=True)
    c.add_argument("--out", default="results/agent_interp/test5")
    a = ap.parse_args(argv)
    if a.cmd == "export":
        export(a)
    elif a.cmd == "agree":
        agree_cmd(a, a.a, a.b, ("A", "B"))
    elif a.cmd == "llm":
        llm(a)
    else:
        agree_cmd(a, a.human, a.llm, ("human", "llm"))


if __name__ == "__main__":
    main()
