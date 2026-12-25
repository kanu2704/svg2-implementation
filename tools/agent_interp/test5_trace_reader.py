"""Test 5: read the traces of failed relations, by people and by an LLM, with one fixed list of labels.

Steps
  1. export   pick failed human relations from Test 1 (stratified by run x stage x source), write
              cases.jsonl (full trace text per case) and two blank label sheets (labels_A.csv, labels_B.csv)
  2. people   two people label the same cases (start with 40) WITHOUT seeing each other's sheet
  3. agree    Cohen's kappa between the two people; list disagreements to settle and to refine the label list
  4. llm      the trace reader labels the cases (NIM model, JSON out); `--dry-run` writes the prompts only
  4b. review  cheapest version: ONE person checks a sample (~25) of the model's labels in an Excel sheet;
     review-check gives the model's accuracy (use its labels for all cases if about 80% or more)
  5. check    kappa between the reader and the settled human labels; only if kappa >= 0.6 is the reader used
              on all failed cases (`llm --all`), and its label counts go in the report

    python -m tools.agent_interp.test5_trace_reader export --relations results/agent_interp/test1/relations.csv \
        --run Ctrl=... --run ReAct=... --run Anch=... --n 40
    python -m tools.agent_interp.test5_trace_reader agree --a labels_A.csv --b labels_B.csv
    python -m tools.agent_interp.test5_trace_reader llm --cases cases.jsonl --model agy/gemini-4-hydrogen-low \
        --videos "datasets/{source}/videos/{id}.mp4"       # from Aditi's repo folder; add --dry-run to test
    python -m tools.agent_interp.test5_trace_reader review --llm llm_labels.csv --cases cases.jsonl --n 25
    python -m tools.agent_interp.test5_trace_reader review-check --review REVIEW_model_labels.xlsx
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
    if a.per_stage:                            # fixed number per Test 1 stage, round-robin over run x source
        for part in a.per_stage.split(","):
            stage, want = part.split(":")
            fk = [k for k in keys if k[1] == stage.strip()]
            got = 0
            while got < int(want) and any(strata[k] for k in fk):
                for k in fk:
                    if strata[k] and got < int(want):
                        pick.append(strata[k].pop())
                        got += 1
        a.n = len(pick)
    elif a.focus_stage is not None:              # first a fixed number from one stage (round-robin over run x source)
        fk = [k for k in keys if k[1] == str(a.focus_stage)]
        while len(pick) < min(a.focus_n, a.n) and any(strata[k] for k in fk):
            for k in fk:
                if strata[k] and len(pick) < min(a.focus_n, a.n):
                    pick.append(strata[k].pop())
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


VIDEO_NOTE = """
Frames from the video around the relation's time are attached (times in seconds: {times}). Use them to decide
whether the relation is really visible (if not: label_doubt) and whether a VLM reply about this moment was wrong
(vlm_wrong)."""

NEEDS_VIDEO = {"vlm_wrong", "label_doubt", "renamed_or_merged"}


def relation_frames(video_file, spans, n=4, pad=1.0):
    """n JPEG frames (base64) spread over the relation's time +- pad seconds, and their times."""
    import base64
    import io
    import decord
    from PIL import Image
    vr = decord.VideoReader(str(video_file))
    fps = float(vr.get_avg_fps()) or 1.0
    dur = len(vr) / fps
    spans = json.loads(spans) if isinstance(spans, str) else spans
    a = max(0.0, min(float(x[0]) for x in spans) - pad)
    b = min(dur, max(float(x[1]) for x in spans) + pad)
    times = [a + (b - a) * (i + 0.5) / n for i in range(n)]
    out = []
    for t in times:
        img = Image.fromarray(vr[min(len(vr) - 1, int(t * fps))].asnumpy())
        img.thumbnail((768, 768))
        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=85)
        out.append(base64.b64encode(buf.getvalue()).decode())
    return out, [round(t, 1) for t in times]


def make_asker(a):
    """Returns ask(messages) -> dict. Backends: nim (tools/nim.py) or videoseek (Aditi's call_llm_api: any of her
    model names, e.g. agy/gemini-4-hydrogen-low; run from her repo folder with her package installed)."""
    if a.backend == "nim":
        from tools.nim import ask, nim_client
        client = nim_client()
        return lambda msgs: ask(client, a.model, msgs, {"temperature": 0.0})
    import os
    from tools.nim import extract_json
    from videoseek.utils import call_llm_api, get_message_content

    def ask_vs(msgs):
        r = call_llm_api(model_name=a.model, messages=msgs, api_base=a.api_base,
                         api_key=os.environ.get("NVIDIA_API_KEY") or os.environ.get("NVIDIA_NIM_API") or "dummy",
                         max_tokens=2048, temperature=0.0, seed=42, return_json=True)
        parsed = extract_json(get_message_content(r) or "")
        if parsed is None:
            raise RuntimeError("no JSON in reply")
        return parsed
    return ask_vs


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
    ask = make_asker(a)
    done = {}
    path = out / "llm_labels.csv"
    if path.exists() and not a.no_resume:           # resume: keep cases that already have a label
        with open(path, encoding="utf-8") as f:
            done = {r["case_id"]: r for r in csv.DictReader(f) if r.get("main")}
    rows = []
    for i, (c, p) in enumerate(prompts, 1):
        if str(c["case_id"]) in done:
            rows.append(done[str(c["case_id"])])
            continue
        content, times = p, None
        if a.videos:
            vf = a.videos.format(source=c["video"].split("/")[0], id=c["video"].split("/")[-1])
            try:
                imgs, times = relation_frames(vf, c["spans"], n=a.frames)
                content = [{"type": "text", "text": p + VIDEO_NOTE.format(times=times)}] + [
                    {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + b}} for b in imgs]
            except Exception as e:  # noqa: BLE001
                print(f"case {c['case_id']}: no frames ({e}); text only")
        try:
            r = ask([{"role": "user", "content": content}])
            main = str(r.get("main", "")).strip()
            rows.append(dict(case_id=c["case_id"], run=c["run"], video=c["video"], relation=c["relation"],
                             spans=c["spans"], stage=c["stage"], main=main if main in LABELS else "other",
                             extra=";".join(x for x in r.get("extra", []) if x in LABELS), step=r.get("step"),
                             evidence=str(r.get("evidence", ""))[:300], note=str(r.get("explanation", ""))[:300],
                             frames=times))
        except Exception as e:  # noqa: BLE001
            rows.append(dict(case_id=c["case_id"], run=c["run"], video=c["video"], relation=c["relation"],
                             spans=c["spans"], stage=c["stage"], main="", note=f"reader failed: {e}"))
        print(f"[{i}/{len(prompts)}] case {c['case_id']}: {rows[-1]['main'] or rows[-1]['note'][:80]}")
        write_csv(path, rows, ["case_id", "run", "video", "relation", "spans", "stage", "main", "extra", "step",
                               "evidence", "note", "frames"])
    counts = collections.Counter((r["run"], r["main"]) for r in rows if r["main"])
    (out / "LLM_COUNTS.md").write_text(md_table(["run", "label", "cases"], [[k[0], k[1], v] for k, v in sorted(counts.items())]),
                                       encoding="utf-8")
    failed = sum(1 for r in rows if not r["main"])
    print(f"wrote {path} and LLM_COUNTS.md ({failed} failed; run again to retry them)")


def review(a):
    """One person checks a sample of the model's labels: an Excel sheet, stratified by the model's label."""
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    with open(a.llm, encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r.get("main")]
    cases = {str(json.loads(l)["case_id"]): json.loads(l) for l in open(a.cases, encoding="utf-8")}
    by = collections.defaultdict(list)
    for r in rows:
        by[r["main"]].append(r)
    rng = random.Random(a.seed)
    for k in by:
        rng.shuffle(by[k])
    pick = []
    while len(pick) < a.n and any(by.values()):               # round-robin over the model's labels
        for k in sorted(by):
            if by[k] and len(pick) < a.n:
                pick.append(by[k].pop())
    wb = Workbook()
    ws = wb.active
    ws.title = "README"
    ws.column_dimensions["A"].width = 140
    for t in [
        "Test 5, model + one person: check the model's reasons",
        "",
        f"A model read the agent's steps (and frames from the video) for every missed relation and chose ONE reason. "
        f"Check {len(pick)} of its answers in the sheet 'review'. Fill only the yellow cells.",
        "correct = yes if the model's main reason is right, no if not. If no, pick the right one in right_label "
        "(see 'label_list'). unsure if you cannot tell.",
        "Rows with needs_video = yes (vlm_wrong, label_doubt, renamed_or_merged): open video_file at the 'spans' "
        "seconds and look. Other rows: reading the agent's steps in 'traces' is enough. The 4 frames the model saw "
        "are shown at the end of each row (columns Q-T), with their times in column P.",
        "About 1-3 min per row. When done, save and send back; the agreement is then computed. "
        "If the model is right on about 80% or more, its labels are used for all cases.",
    ]:
        ws.append([t])
        ws.cell(row=ws.max_row, column=1).alignment = Alignment(wrap_text=True)
    ws["A1"].font = Font(bold=True, size=12)
    rv = wb.create_sheet("review")
    hdr = ["case_id", "video", "video_file", "relation", "spans", "stage", "model_label", "model_extra", "model_step",
           "model_evidence", "model_explanation", "needs_video", "correct", "right_label", "note",
           "frames the model saw (s)", "frame 1", "frame 2", "frame 3", "frame 4"]
    rv.append(hdr)
    for c in rv[1]:
        c.font, c.fill = Font(bold=True), PatternFill("solid", fgColor="D9E1F2")
    for r in pick:
        src, vid = r["video"].split("/", 1)
        rv.append([r["case_id"], r["video"], a.videos.format(source=src, id=vid), r["relation"], r["spans"],
                   r["stage"], r["main"], r.get("extra", ""), r.get("step", ""), r.get("evidence", ""),
                   r.get("note", ""), "yes" if r["main"] in NEEDS_VIDEO else "no", "", "", "",
                   ", ".join(str(t) for t in json.loads(r.get("frame_times") or "[]")), "", "", "", ""])
    yellow = PatternFill("solid", fgColor="FFF2CC")
    for row in rv.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if hdr[cell.column - 1] in ("correct", "right_label", "note"):
                cell.fill = yellow
    for col, w in zip("ABCDEFGHIJKLMNO", (7, 24, 36, 28, 16, 16, 18, 16, 8, 40, 40, 9, 9, 18, 30)):
        rv.column_dimensions[col].width = w
    last = len(pick) + 1
    for col, vals in (("M", ["yes", "no", "unsure"]), ("N", list(LABELS))):
        dv = DataValidation(type="list", formula1='"' + ",".join(vals) + '"', allow_blank=True)
        rv.add_data_validation(dv)
        dv.add(f"{col}2:{col}{last}")
    rv.freeze_panes = "A2"
    # the exact frames the model saw, shown in the row (saved by auto_label ask under results/.../auto/frames_T5)
    from openpyxl.drawing.image import Image as XLImage
    base = Path(a.llm).resolve().parent.parent
    rv.column_dimensions["P"].width = 14
    for col in "QRST":
        rv.column_dimensions[col].width = 30
    for i, r in enumerate(pick, start=2):
        files = json.loads(r.get("frame_files") or "[]")
        for col, fp in zip("QRST", files):
            fp = base / fp
            if fp.exists():
                img = XLImage(str(fp))
                scale = 200 / max(img.width, img.height)
                img.width, img.height = int(img.width * scale), int(img.height * scale)
                rv.add_image(img, f"{col}{i}")
                rv.row_dimensions[i].height = 160
    tr = wb.create_sheet("traces")
    tr.append(["case_id", "relation", "spans", "why (Test 1)", "final relations with these objects", "agent trace"])
    for r in pick:
        c = cases.get(str(r["case_id"]), {})
        tr.append([r["case_id"], r["relation"], r["spans"], c.get("why", ""), "\n".join(c.get("final", [])),
                   c.get("trace", "")[:32000]])
    for col, w in zip("ABCDEF", (8, 28, 16, 30, 40, 130)):
        tr.column_dimensions[col].width = w
    for row in tr.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ll = wb.create_sheet("label_list")
    for k, v in LABELS.items():
        ll.append([k, v, "watch the video" if k in NEEDS_VIDEO else "trace is enough"])
    ll.column_dimensions["A"].width, ll.column_dimensions["B"].width, ll.column_dimensions["C"].width = 22, 100, 18
    path = Path(a.out) / "REVIEW_model_labels.xlsx"
    wb.save(path)
    print(f"wrote {path} ({len(pick)} cases to check)")


def review_check(a):
    """Model accuracy from the filled review sheet."""
    from openpyxl import load_workbook
    ws = load_workbook(a.review)["review"]
    hdr = [c.value for c in ws[1]]
    rows = [dict(zip(hdr, [c.value for c in r])) for r in ws.iter_rows(min_row=2)]
    rows = [r for r in rows if str(r.get("correct") or "").strip().lower() in ("yes", "no")]
    per = collections.defaultdict(lambda: [0, 0])
    for r in rows:
        per[r["model_label"]][0] += str(r["correct"]).strip().lower() == "yes"
        per[r["model_label"]][1] += 1
    ok = sum(v[0] for v in per.values())
    n = sum(v[1] for v in per.values())
    acc = ok / n if n else float("nan")
    fixes = collections.Counter((r["model_label"], r.get("right_label") or "?") for r in rows
                                if str(r["correct"]).strip().lower() == "no")
    lines = ["# Test 5: model labels checked by a person", "",
             f"checked: {n} cases (unsure left out); model correct: {ok} = {acc:.0%}",
             "Use the model's labels for all cases if this is about 80% or more; drop or fix labels that are often wrong.",
             "", md_table(["model label", "checked", "correct", "share"],
                          [[k, v[1], v[0], f"{v[0] / v[1]:.0%}"] for k, v in sorted(per.items())]),
             "", "## Corrections (model label -> right label)",
             md_table(["model", "person", "cases"], [[k[0], k[1], c] for k, c in fixes.most_common()])]
    path = Path(a.out) / "REVIEW_RESULT.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    print(f"model correct on {ok}/{n} = {acc:.0%}; wrote {path}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export")
    e.add_argument("--relations", required=True, help="relations.csv from Test 1")
    e.add_argument("--run", action="append", required=True)
    e.add_argument("--gt_file")
    e.add_argument("--n", type=int, default=40)
    e.add_argument("--seed", type=int, default=0)
    e.add_argument("--focus_stage", type=int, default=None, help="Test 1 stage number to over-sample (1 = F1)")
    e.add_argument("--focus_n", type=int, default=30, help="cases taken from --focus_stage first")
    e.add_argument("--per_stage", default=None,
                   help='cases per Test 1 stage number, e.g. "1:60,4:30,5:20,0:15,3:15,2:10" (overrides --n)')
    e.add_argument("--out", default="results/agent_interp/test5")
    g = sub.add_parser("agree")
    g.add_argument("--a", required=True)
    g.add_argument("--b", required=True)
    g.add_argument("--out", default="results/agent_interp/test5")
    m = sub.add_parser("llm")
    m.add_argument("--cases", required=True)
    m.add_argument("--model", default="agy/gemini-4-hydrogen-low")
    m.add_argument("--backend", choices=["videoseek", "nim"], default="videoseek",
                   help="videoseek = Aditi's call_llm_api (agy/... models); nim = NVIDIA NIM via tools/nim.py")
    m.add_argument("--api_base", default=None)
    m.add_argument("--videos", default=None, help='attach frames, e.g. "datasets/{source}/videos/{id}.mp4"')
    m.add_argument("--frames", type=int, default=4)
    m.add_argument("--no_resume", action="store_true")
    m.add_argument("--max_chars", type=int, default=24000, help="keep the end of long traces")
    m.add_argument("--dry-run", action="store_true")
    m.add_argument("--out", default="results/agent_interp/test5")
    r = sub.add_parser("review", help="Excel sheet for ONE person to check a sample of the model's labels")
    r.add_argument("--llm", required=True, help="llm_labels.csv")
    r.add_argument("--cases", required=True, help="cases.jsonl")
    r.add_argument("--videos", default="datasets/{source}/videos/{id}.mp4")
    r.add_argument("--n", type=int, default=25)
    r.add_argument("--seed", type=int, default=0)
    r.add_argument("--out", default="results/agent_interp/test5")
    rc = sub.add_parser("review-check", help="model accuracy from the filled review sheet")
    rc.add_argument("--review", required=True)
    rc.add_argument("--out", default="results/agent_interp/test5")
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
    elif a.cmd == "review":
        review(a)
    elif a.cmd == "review-check":
        review_check(a)
    else:
        agree_cmd(a, a.human, a.llm, ("human", "llm"))


if __name__ == "__main__":
    main()
