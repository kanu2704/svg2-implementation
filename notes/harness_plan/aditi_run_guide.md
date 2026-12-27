---
title: "How to run the new harness code"
subtitle: "Step-by-step guide for Aditi (branch claude/harness-switches)"
geometry: margin=2cm
fontsize: 10pt
---

# 0. What this is (2 minutes)

We used the interpretability tests (Tests 1–5) on your Pure ReAct runs to find out **why**
relations are missed. From that we built:

- **A new base** (turned on with one flag, `--harness_base`). It is your latest code plus 4 fixes:
    1. **Focus fix**: the agent is told when to use `focus`, sees a "to verify" list of short or
       untimed actions, and is refused once if it tries to answer while that list is not empty.
       Focus can look at up to 8 s at 2 frames per second, at most 3 times per video.
    2. **Reply memory**: everything the tools reported is kept in one list and given to the answer step
       (the answer step was dropping relations that were seen only once or early).
    3. **Name mapping**: names are changed to PVSG words (*woman* → *adult*, *holds* → *holding*).
    4. **Guard**: relations that no tool ever reported (made up at the answer step) are removed.
- **Switches** (extra flags) that we test one by one on top of the base:
  `--output_rules`, `--entity_anchored`, `--frame_select scout`, `--frame_select learned`.

**Important:** without `--harness_base` and the switches, the code behaves **exactly like your current code**.

Everything runs on **train videos only**. **Do not run anything on val** until the very end.

# 1. Get the code

In your repo folder (`SceneGraphGeneration-ReActFramework`):

```bash
git fetch origin claude/harness-switches
git checkout claude/harness-switches
```

Your `main` branch is not changed.

# 2. Install and check (once)

Use your `videoseek` conda environment:

```bash
conda activate videoseek
pip install opencv-python-headless matplotlib
pip install open_clip_torch        # optional: better features for frame choice
```

Run the check. It uses **no API calls** (it fakes the model on a small made-up video):

```bash
python -m tests.test_harness_smoke
```

It must end with **`ALL SMOKE TESTS PASSED`**. If not, send us the error.

# 3. Make the dev80 video list (once)

All experiments use **dev80**: 80 train videos = the same 40 interp40 videos as before + 40 more
train videos picked at random (40 VidOR, 20 EPIC, 20 Ego4D). This command makes a copy of the
dataset file that knows the `dev80` split (nothing else changes):

```bash
python -m tools.harness.make_split \
  --gt_file "./datasets/PVSG dataset.json" \
  --out "./datasets/PVSG dev80.json"
```

It should print 40 / 20 / 20 videos and `wrote ./datasets/PVSG dev80.json`.

# 4. Experiment 1: two runs

**Run A, `ref`**: your settings on this branch (no new flags). This is the clean reference,
because your earlier runs were made with uncommitted local changes.

```bash
python evaluate_pvsg_benchmark.py --dataset_root ./datasets \
  --gt_file "./datasets/PVSG dev80.json" --datasets vidor,epic_kitchen,ego4d \
  --split dev80 --model_name agy/gemini-4-hydrogen-low --pure_react \
  --vocab_mode reference --max_steps 10 --num_workers 1 --no_lenient_semantic \
  --output_dir output/dev/ref
```

**Run B, `base`**: the same command with `--harness_base` and a new output folder:

```bash
python evaluate_pvsg_benchmark.py --dataset_root ./datasets \
  --gt_file "./datasets/PVSG dev80.json" --datasets vidor,epic_kitchen,ego4d \
  --split dev80 --model_name agy/gemini-4-hydrogen-low --pure_react \
  --vocab_mode reference --max_steps 10 --num_workers 1 --no_lenient_semantic \
  --output_dir output/dev/base --harness_base
```

Time with 1 worker: Run A about 2.7 h, Run B about 4 h. With 3 API keys you can use
`--num_workers 3`. If a run stops, run the same command again: finished videos are skipped.

# 5. Score each run

Do this for **each** run folder (`output/dev/ref`, then `output/dev/base`). First the lenient
judge, the same one as before:

```bash
python score_parallel.py --pred_dir output/dev/ref \
  --gt_file "./datasets/PVSG dev80.json" --judge_model_name agy/gemini-helium-low
```

Then the summary file (no API calls):

```bash
python report_metrics.py --pred_dir output/dev/ref \
  --gt_file "./datasets/PVSG dev80.json" --output_json output/dev/ref/metrics_report.json
```

(If you scored interp40 with different options, use those same options here, only with the
dev80 file and the new folder.)

# 6. Compare (no API calls)

```bash
python -m tools.harness.compare_runs --reference output/dev/ref \
  --runs output/dev/base --out output/harness/compare
```

It prints a table: strict and lenient Triplet R@0.5, the difference vs `ref` with a 95% interval,
frames sent, model calls, focus use, and **KEEP** or **DROP**.

# 7. Send back after Experiment 1

Zip and send:

- `output/harness/compare/`
- `output/dev/ref/` and `output/dev/base/` (the whole folders: they contain `run_info.json`,
  `config_used.json`, `metrics_report.json` and, per video, `trajectory.json`,
  `harness_log.json`, `scenegraph_raw.json`, `relation_diagnostics.json`)

We look at the results together before the next runs.

# 8. Later experiments (only after we decide)

Every later run = the **Run A command** with a new `--output_dir output/dev/<folder>` and the extra flags below.
Then score it (step 5) and compare it (step 6, add it to `--runs`).

| Exp | folder (inside output/dev/) | extra flags |
|--|--------------|----------------------------------|
| 1b | `base_no_focus` | `--harness_base --no_focus_fix` |
| 1b | `base_no_memory_mapping` | `--harness_base --no_reply_memory --no_name_mapping` |
| 1b | `base_no_guard` | `--harness_base --no_answer_guard` |
| 2 | `base_anchored` | `--harness_base --entity_anchored` |
| 2 | `base_rules` | `--harness_base --output_rules` |
| 3 | `base_best` | `--harness_base` + the switches kept in Exp 2 |
| 4 | `scout` | best so far + `--frame_select scout` |
| 4 | `learned` | best so far + `--frame_select learned --frame_scorer output/harness/frame_scorer.json` |
| 4 | `scout_adaptive` | best so far + `--frame_select scout --frame_budget adaptive` |
| 4 | `factor2` | best so far + `--frame_sampling_factor 2` |
| 5 | val, once | told separately at the end |

**Before Exp 4 only**, two offline scripts (no API calls, no cost, they need `output/dev/ref`):

```bash
python -m tools.harness.train_frame_scorer --dataset_root ./datasets \
  --gt_file "./datasets/PVSG dataset.json" --split train \
  --exclude_run output/dev/ref --out output/harness/frame_scorer.json

python -m tools.harness.coverage_check --dataset_root ./datasets \
  --gt_file "./datasets/PVSG dataset.json" --split train \
  --dev_run output/dev/ref --frame_scorer output/harness/frame_scorer.json \
  --budgets 8,16,24,32 --out output/harness/coverage
```

Send back `output/harness/coverage/` and the printed lines of the first script.

# 9. If something goes wrong

- `No module named ...`: you are not in the `videoseek` environment, or step 2 was skipped.
- A video crashes: the run continues; the error is in `log_errors.json`. Send it to us.
- `metrics_report.json missing`: step 5 was not done for that folder.
- Anything else: send the last 30 lines of the terminal.

More detail (what each fix does, file list): `docs/HARNESS_RUNBOOK.md` in the branch.
