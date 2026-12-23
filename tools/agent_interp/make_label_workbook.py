"""Put every human-labelling task of one interpretability run into one Excel workbook, with instructions.

    python -m tools.agent_interp.make_label_workbook --results results/agent_interp/pvsg_train_vidor_exp1 \
        --videos "datasets/{source}/videos/{id}.mp4" --title "Exp 1: Pure ReAct, PVSG VidOR train (strict)"

Reads test2/label_unlabelled.csv, test3/label_objects.csv, test4/judge_audit.csv, test5/cases.jsonl and
test5/LABELS.md (whatever exists) and writes <results>/HUMAN_LABELLING.xlsx. Fill the yellow columns only.
Afterwards: save each sheet back to CSV (or use read_back) and run the `--labels` / `agree` steps in the README.
"""
import argparse
import csv
import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

from tools.agent_interp.test5_trace_reader import LABELS

FILL = PatternFill("solid", fgColor="FFF2CC")       # yellow: to fill in
HEAD = PatternFill("solid", fgColor="D9E1F2")
WRAP = Alignment(wrap_text=True, vertical="top")
BOLD = Font(bold=True)


def read_csv(p):
    if not p.exists():
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def video_path(pattern, key):
    source, vid = key.split("/", 1) if "/" in key else ("", key)
    return pattern.format(source=source, id=vid)


def sheet(wb, title, header, rows, fill_cols, widths, choices=None, hidden=()):
    ws = wb.create_sheet(title)
    ws.append(header)
    for c in ws[1]:
        c.font, c.fill, c.alignment = BOLD, HEAD, WRAP
    for r in rows:
        ws.append([r.get(h, "") for h in header])
    for i, h in enumerate(header, start=1):
        col = ws.cell(row=1, column=i).column_letter
        ws.column_dimensions[col].width = widths.get(h, 14)
        if h in hidden:
            ws.column_dimensions[col].hidden = True
        for row in ws.iter_rows(min_row=2, min_col=i, max_col=i):
            for c in row:
                c.alignment = WRAP
                if h in fill_cols:
                    c.fill = FILL
    for h, values in (choices or {}).items():
        col = ws.cell(row=1, column=header.index(h) + 1).column_letter
        dv = DataValidation(type="list", formula1='"' + ",".join(values) + '"', allow_blank=True)
        dv.error, dv.errorTitle = "Pick a value from the list", "Not allowed"
        ws.add_data_validation(dv)
        dv.add(f"{col}2:{col}{max(2, len(rows) + 1)}")
    ws.freeze_panes = "A2"
    return ws


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", required=True)
    ap.add_argument("--videos", default="datasets/{source}/videos/{id}.mp4",
                    help="where a video file is, relative to Aditi's repo; {source} and {id} are filled in")
    ap.add_argument("--title", default="Agent interpretability: human labelling")
    a = ap.parse_args(argv)
    res = Path(a.results)

    t2 = read_csv(res / "test2" / "label_unlabelled.csv")
    t3 = read_csv(res / "test3" / "label_objects.csv")
    t4 = read_csv(res / "test4" / "judge_audit.csv")
    t5 = [json.loads(l) for l in open(res / "test5" / "cases.jsonl", encoding="utf-8")] \
        if (res / "test5" / "cases.jsonl").exists() else []
    for rows in (t2, t3, t4):
        for r in rows:
            if r.get("video"):
                r["video_file"] = video_path(a.videos, r["video"])
    for c in t5:
        c["video_file"] = video_path(a.videos, c["video"])

    wb = Workbook()
    ws = wb.active
    ws.title = "README"
    n5 = len(t5)
    lines = [
        (a.title, True),
        ("", False),
        ("WHAT THIS IS", True),
        ("The automatic tests (1-4 and the suspects check) are done. This workbook holds the few questions only a "
         "person can answer by watching the video. Fill only the YELLOW cells. Each sheet has a dropdown where a fixed "
         "answer is needed. Do not edit the other columns.", False),
        ("Videos: open the file in the 'video_file' column (path inside Aditi's repo folder) and jump to the "
         "seconds given in 'spans' / 'times'. VLC or QuickTime both show the time.", False),
        ("", False),
        ("THE TASKS", True),
        (f"1. T2_predictions ({len(t2)} rows, about 30-40 min, one person). The agent predicted a relation that is NOT "
         "in the human labels. Watch the video at those seconds. verdict = true if the relation really happens then "
         "(the human labels missed it), false if it does not happen (the agent made it up), unsure if you cannot tell. "
         "Why: tells whether the low precision is the agent's fault or the labels' (gives a corrected precision).", False),
        (f"2. T3_objects ({len(t3)} rows, about 15-20 min, one person). The agent mentioned this human object in a tool "
         "reply, but it is missing from the final answer (or never mentioned). Watch the video. verdict = yes if the "
         "object is clearly visible and the agent should have listed it, no if it is tiny / hidden / barely there, "
         "unsure otherwise. Why: separates real agent misses from objects that are hard to see.", False),
    ]
    if t4:
        lines.append((f"3. T4_judge_audit ({len(t4)} rows). The judge said these two labels mean the same. "
                      "acceptable = yes / no / unsure. Do not look at the hidden judge column.", False))
    else:
        lines.append(("3. Judge audit (Test 4, I9): not needed for this run - no judge was run (strict scoring only).",
                      False))
    lines += [
        (f"4. T5_labeller_A and T5_labeller_B ({n5} cases each, about 2-3 min per case). TWO different people, each "
         "fills ONE sheet, without looking at the other's answers. For each human relation the agent missed: watch "
         "the video at 'spans', read the agent's steps in T5_traces (same case_id), then pick ONE main reason from the "
         "dropdown (see T5_label_list), up to two extra reasons (comma separated, same names), the step number where it "
         "went wrong, and a short note. 'stage' shows where the automatic Test 1 placed it - you may disagree.", False),
        ("   Start by doing the first 10 cases together and discussing them, so you read the labels the same way; then "
         "do the rest separately. If a reason keeps coming up as 'other', write it in the note - we may add a label.", False),
        ("", False),
        ("WHEN DONE", True),
        ("Save the workbook and send it back (or push it). The scores are then recomputed with your answers: "
         "corrected precision (T2), visible-object misses (T3), and the agreement between labellers A and B (T5). "
         "If A and B agree on less than about 70% of cases, the unclear labels are merged or redefined and the "
         "disagreements are discussed.", False),
        ("", False),
        ("RULES", True),
        ("Judge only from the video, not from what the agent or the human labels say. When in doubt, choose unsure. "
         "These are TRAIN videos: it is fine to look at them as much as needed.", False),
    ]
    ws.column_dimensions["A"].width = 150
    for text, bold in lines:
        ws.append([text])
        c = ws.cell(row=ws.max_row, column=1)
        c.alignment = WRAP
        if bold:
            c.font = Font(bold=True, size=12)

    if t2:
        sheet(wb, "T2_predictions", ["id", "video", "video_file", "relation", "spans", "verdict", "note", "_bucket"],
              t2, {"verdict", "note"}, {"video": 26, "video_file": 40, "relation": 34, "spans": 22, "verdict": 10,
                                        "note": 40}, {"verdict": ["true", "false", "unsure"]}, hidden={"_bucket"})
    if t3:
        sheet(wb, "T3_objects", ["id", "video", "video_file", "label", "names_given", "first_mention_step", "verdict",
                                 "note", "task"],
              t3, {"verdict", "note"}, {"video": 26, "video_file": 40, "label": 18, "names_given": 18, "verdict": 10,
                                        "note": 40, "task": 50}, {"verdict": ["yes", "no", "unsure"]})
    if t4:
        hdr = list(t4[0].keys()) + (["video_file"] if "video_file" not in t4[0] else [])
        sheet(wb, "T4_judge_audit", hdr, t4, {"acceptable", "note"}, {}, {"acceptable": ["yes", "no", "unsure"]},
              hidden={h for h in hdr if h.startswith("_")})
    if t5:
        label_names = list(LABELS)
        base = ["case_id", "video", "video_file", "relation", "spans", "duration", "stage", "main", "extra", "step",
                "note"]
        w5 = {"video": 26, "video_file": 40, "relation": 30, "spans": 18, "stage": 18, "main": 20, "extra": 24,
              "step": 7, "note": 40}
        for who in ("A", "B"):
            sheet(wb, f"T5_labeller_{who}", base, t5, {"main", "extra", "step", "note"}, w5,
                  {"main": label_names})
        tr = wb.create_sheet("T5_traces")
        tr.append(["case_id", "relation", "spans", "why (automatic)", "final objects", "final relations",
                   "agent trace (steps, frames sent, replies)"])
        for c in tr[1]:
            c.font, c.fill = BOLD, HEAD
        for c in t5:
            tr.append([c["case_id"], c["relation"], c["spans"], c.get("why", ""), str(c.get("objects", ""))[:3000],
                       str(c.get("final", ""))[:3000], c["trace"][:32000]])
        for col, w in zip("ABCDEFG", (8, 28, 16, 30, 30, 30, 120)):
            tr.column_dimensions[col].width = w
        for row in tr.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = WRAP
        tr.freeze_panes = "A2"
        ll = wb.create_sheet("T5_label_list")
        ll.append(["label", "meaning"])
        for c in ll[1]:
            c.font, c.fill = BOLD, HEAD
        for k, v in LABELS.items():
            ll.append([k, v])
        ll.column_dimensions["A"].width = 22
        ll.column_dimensions["B"].width = 110

    out = res / "HUMAN_LABELLING.xlsx"
    wb.save(out)
    print(f"wrote {out}: T2 {len(t2)}, T3 {len(t3)}, T4 {len(t4)}, T5 {len(t5)} x 2 labellers")


if __name__ == "__main__":
    main()
