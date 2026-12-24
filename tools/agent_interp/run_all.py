"""Run the automatic parts of tests 1-4 (and the Test 5 export) on the same runs in one go.

    python -m tools.agent_interp.run_all --run Ctrl=output/pvsg_train_ctrl --run ReAct=output/pvsg_train_react \
        --run Anch=output/pvsg_train_anch --gt_file datasets/pvsg.json --out results/agent_interp/pvsg_train

Writes <out>/test1 .. test5 and <out>/INDEX.md. No model calls (the Test 5 LLM reader is a separate step).
"""
import argparse
from pathlib import Path

from tools.agent_interp import f3_check as f3
from tools.agent_interp import suspects as sus
from tools.agent_interp import (test1_relation_funnel as t1, test2_prediction_funnel as t2, test3_object_funnel as t3,
                                test4_interventions as t4, test5_trace_reader as t5)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", action="append", required=True)
    ap.add_argument("--gt_file")
    ap.add_argument("--level", default="middle")
    ap.add_argument("--threshold", type=float, default=0.5)
    ap.add_argument("--cases", type=int, default=40, help="Test 5 cases to export for people")
    ap.add_argument("--out", default="results/agent_interp")
    a = ap.parse_args(argv)
    out = Path(a.out)
    runs = sum((["--run", r] for r in a.run), [])
    gt = ["--gt_file", a.gt_file] if a.gt_file else []
    lv = ["--level", a.level, "--threshold", str(a.threshold)]
    t1.main(runs + gt + lv + ["--out", str(out / "test1")])
    t2.main(runs + gt + lv + ["--out", str(out / "test2"), "--export_labels", "50"])
    t3.main(runs + gt + ["--out", str(out / "test3"), "--export_labels", "30"])
    t4.main(["natural"] + runs + gt + ["--out", str(out / "test4")])
    t4.main(["judge-audit", "export"] + runs + ["--per_class", "100", "--out", str(out / "test4")])
    t5.main(["export", "--relations", str(out / "test1" / "relations.csv")] + runs + gt +
            ["--n", str(a.cases), "--out", str(out / "test5")])
    sus.main(runs + gt + ["--out", str(out / "suspects")])
    f3.main(runs + gt + ["--level", a.level, "--out", str(out / "f3_check")])
    (out / "INDEX.md").write_text("\n".join([
        "# Agent interpretability run", "", "Runs: " + ", ".join(a.run), "",
        "- suspects/SUSPECTS.md  known problems from before (B4-D11): still showing?",
        "- test1/REPORT.md  relation funnel (where each human relation is lost)",
        "- test2/REPORT.md  prediction funnel (what each predicted relation is); label_unlabelled.csv for people",
        "- test3/REPORT.md  object funnel; label_objects.csv for people",
        "- test4/NATURAL.md steps, early answers, clipped focus windows; judge_audit.csv for people (I9)",
        "- f3_check/REPORT.md why the answer step drops relations a reply described (F3)",
        "- test5/cases.jsonl + labels_A.csv / labels_B.csv for two people; then `agree`, `llm`, `check`",
    ]), encoding="utf-8")
    print(f"done: {out}/INDEX.md")


if __name__ == "__main__":
    main()
