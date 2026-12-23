# Agent interpretability tests (tests 1-5)

Code for the plan in `notes/interp_plan/interp_plan.pdf`. It reads the output folders of the VideoSeek scene-graph
agent (Controlled, ReAct, Entity-anchored) and asks **where and why** points are lost. Run it on **train** only;
val/test stay held out.

The tests only read files. The only step that calls a model is the Test 5 LLM reader.

| File | What it does |
|---|---|
| `common.py` | Loads runs, does label matching (3 levels), tIoU, one-to-one recall/precision, and bootstrap CIs |
| `test1_relation_funnel.py` | For each **human relation**: the first stage where it is lost (F0-F5 / right) |
| `test2_prediction_funnel.py` | For each **predicted relation**: correct / wrong time / wrong word / reversed / unlabelled (supported or not) |
| `test3_object_funnel.py` | For each **human object**: never mentioned / mentioned then lost / found under a lenient-only name / found |
| `test4_interventions.py` | Compares a baseline run with an intervention run (I1-I9); `natural` stats; I9 judge audit |
| `test5_trace_reader.py` | Exports failed cases for people, computes agreement, runs the LLM trace reader, and checks it against people |
| `suspects.py` | Checks known problems from before (B4-D11): are they still there? |
| `run_all.py` | Runs everything automatic in one call |

## Matching levels

`--level` sets which judge classes count as a match:

- `strict`: exact names only.
- `middle` (default): identical, synonym, or hypernym/hyponym. This drops "semantic overlap", which accepted adult↔child and chair↔table.
- `paper`: every class except mismatch (the SVG2 paper rule).

Report `middle` as the main level and `paper` alongside it.

## Logging the tests need (ask Aditi to add before the re-run)

The code runs without this logging, but some stages then fall back to estimates. Each report states when it used a fallback.

Add these fields to every step in `trajectory.json`:

```json
{
  "step_id": 3,
  "thought": "...", "action": {"function": "focus", "parameters": {"start_time": 50.8, "end_time": 101.6, "query": "..."}},
  "observation": "full VLM reply, never cut",
  "frame_times": [50.8, 51.37, 51.94, 52.51, 53.08, 53.65, 54.22, 54.8],
  "requested_window": [50.8, 101.6],
  "used_window": [50.8, 54.8],
  "reply_triplets": [["adult", "holding", "bag", 51.0, 53.0]],
  "catalog_after": [{"object_id": 1, "category": "adult"}, {"object_id": 2, "category": "bag"}],
  "tokens_in": 5123, "tokens_out": 640
}
```

- `frame_times`: the seconds of the frames that were actually sent. Without it, they are estimated from the window using the tool's own rules.
- `requested_window` / `used_window`: show when a focus window is silently cut to 4 s. On PVSG val this happened to 56 of 87 ReAct focus calls.
- `reply_triplets`: one cheap text-only call per tool reply that turns the reply into triplets. The plain VLM reply also stays in the log. Without this field, F1 ("noticed") uses word matching, which is weaker: two objects named in the same reply does not mean the relation between them was seen.
- `catalog_after`: the entity-anchored catalog after each step, so Test 3 can tell "never entered the catalog" from "entered, then dropped".
- Also keep the **full** raw answer-step reply and the parse error in `error.txt`.

## Commands

```bash
python -m tools.agent_interp.run_all --run Ctrl=output/pvsg_train_ctrl --run ReAct=output/pvsg_train_react --run Anch=output/pvsg_train_anch --gt_file datasets/pvsg.json --out results/agent_interp/pvsg_train
```

```bash
python -m tools.agent_interp.test4_interventions compare --id I1 --base ReAct=output/train_react --new ReAct_I1=output/train_react_I1
```

```bash
python -m tools.agent_interp.test5_trace_reader llm --cases results/agent_interp/pvsg_train/test5/cases.jsonl --dry-run
```

To use several seeds, pass the same name twice (`--run ReAct=seed1_dir --run ReAct=seed2_dir`). Videos are then
kept apart per seed.

## Human labelling (who labels what)

| Test | Task | Size | Why it is needed |
|---|---|---|---|
| 1 | Check the reply→triplet extractor: for each of 30 replies, list the triplets yourself and compare | 30 replies | F1 is only as good as the extractor |
| 1 | Spot-check stage assignments: watch the clip and say whether the stage is right | 50 relations (~8 per stage) | Catch bugs in the funnel rules |
| 2 | `label_unlabelled.csv`: is the relation really true in the video? (true / false / unsure) | 50 "supported" + 25 "unsupported" | Human labels are incomplete; this gives a corrected precision |
| 3 | `label_objects.csv` part 1: is the "mentioned then lost" object clearly visible? | 30 | Separates agent misses from objects that are barely visible |
| 3 | `label_objects.csv` part 2: would you accept the agent's name? | 30 | Decides whether "lenient-only" names are fair |
| 3 | Count instances for a few videos if `--gt_file` has no instance list (SVG2) | 10 videos | Counting test |
| 4 | I9 `judge_audit.csv`: is each judge-accepted pair acceptable? Hide the judge class while labelling | 100 per class | Decides whether "semantic overlap" stays |
| 4 | I6: for relations that survive blind frames, is each a real habit or a lucky guess? | ~30 | Tells habit apart from chance |
| 5 | Two people (Kanu and Aditi) label the same 40 cases separately (`labels_A.csv`, `labels_B.csv`), then settle disagreements and refine the label list | 40 (+40 if kappa < 0.6) | Ground truth for the LLM reader; the reader is used only if kappa ≥ 0.6 |

Rough time: Test 5 takes ~2-3 h per person (watching clips is the slow part). Everything else together takes ~4-5 h.

## Known suspects (problems seen before; check if they are still there)

`suspects.py` (also run by `run_all.py`) writes `suspects/SUSPECTS.md`. It checks problems we found in the code
and in the old runs. We are **not** fixing these before the re-run: first measure them, then fix each one as a
Test 4 intervention. A flagged signal is a symptom, not proof.

| Id | Problem | Signal the script computes | Old PVSG val (ReAct / Anch) | Confirm with |
|---|---|---|---|---|
| B4 | Focus window silently cut to 4 s (reply shows the asked window) | focus calls over 4 s; F0 relations inside an asked-for but unused window | 56/87, 57/93 calls cut | I2, Test 5 `tool_mismatch` |
| B5 | Pure ReAct answers after very few steps | videos answered after ≤3 tool steps; their F0 share | 17/62, 15/62 videos | I8, Test 5 `answered_early` |
| B6 | Overview has 4-6 frames for any length | seconds between overview frames; objects never mentioned by video length | median 12.9 s, max 63 s | I3 |
| C7 | Catalog update reads only the first 2000 chars (overview 3500) | lost objects named only after the cut | Anch: 61/279 replies too long | I5 (catalog from full replies) |
| C8 | Catalog update sees only category names, so a 2nd adult/cup is merged | labels found with too few instances (needs `--gt_file`) | not measured yet | I5, Test 3 counting |
| C9 | One extra catalog call per step | catalog calls (cost only) | up to 279 calls | cost table |
| D10 | Whole history in one answer prompt | F3 share for longer vs shorter histories; failed answer steps | Anch F3 16% vs 26%; Ctrl 31/62 failed | I4 |
| D11 | Answer fails twice, so the video has no graph | videos with no relations | Ctrl 40/62, ReAct 13/62 | must count as 0 in the official score |

### Test 5, cheapest version (model labels + one person checks)

1. `export --n 150` (done for Exp 1: `results/agent_interp/pvsg_train_vidor_exp1/test5_model/cases.jsonl`).
2. `llm`: a model reads each trace **and 4 frames from the video around the relation's time**, and picks one label.
   Run it from this repo on a machine that has Aditi's package installed and the videos:
   `python -m tools.agent_interp.test5_trace_reader llm --cases <dir>/cases.jsonl --model agy/gemini-4-hydrogen-low --videos "<path to Aditi's repo>/datasets/{source}/videos/{id}.mp4" --out <dir>`
   (resumable: run again to retry failed cases; `--backend nim --model <nim model>` for NVIDIA NIM).
3. `review --llm <dir>/llm_labels.csv --cases <dir>/cases.jsonl --n 25`: Excel sheet for ONE person. They mark each
   model label correct yes/no (and the right label if no). Rows with `vlm_wrong`, `label_doubt` or
   `renamed_or_merged` need the video; the rest only need the trace.
4. `review-check --review <dir>/REVIEW_model_labels.xlsx`: model accuracy per label. About 80% or more: use the
   model's label counts (`LLM_COUNTS.md`) for all 150 cases.

### Labelling without people (`auto_label.py`)

Models answer the T2, T3, T4 and T5 questions. Control questions whose answer is known from the human labels are
mixed in. A job is trusted only if each model gets at least 85% of its controls right and two models agree
(kappa >= 0.6). Steps: `make` (questions + controls), `ask` (per model, resumable, `--jobs T4,T3n` for the cheap
text jobs), `score --tags A,B` (writes `auto/AUTO_REPORT.md` and filled label files). Full steps:
`notes/experiments/experiments.pdf`, section "Replacing the human labelling with models".

## Hypotheses and fixes, per test

Each row is "if the test shows X, the likely cause is Y, try fix Z". Every fix is confirmed with a Test 4 run on
train (same videos, ≥ 2 seeds) before it is kept.

### Test 1: relation funnel

| If this stage is large | Likely cause | Fix to try | Confirm with |
|---|---|---|---|
| F0 not looked at (ReAct/Anch) | The agent answers after 3-4 steps and leaves gaps | Coverage guardrail: `answer` is refused until skims cover ≥ 90% of the video; give a step budget per video length | I8, I2 |
| F0 from clipped focus | `focus` silently cuts the window to 4 s, so the agent thinks it saw 50 s | Refuse focus windows > 4 s with an error message (or turn them into a skim), and say in the reply which seconds were seen | natural (`focus_clipped.csv`), then re-run |
| F1 not noticed (Epic/Ego4D, small hands-and-objects) | Too few frames per window; the query asks about something else | More frames per skim (I3); a fixed "list every object touched" query on skims; a separate object-discovery skim | I3 |
| F2 object missing | The object is in the replies but not in the final list (catalog trigger words, the `.keys()` bug) | Build the catalog from every reply, with no trigger words; vocabulary = real thing+stuff words; keep instances separate | I1, I5 |
| F3 not written (Ctrl biggest) | Answer step: long input, JSON breaks, relations dropped | Build the graph step by step (one partial graph per bin, then merge); retry on bad JSON; shorter per-bin summaries | I4 |
| F4 word wrong | Predicate naming: open vocabulary, or the prompt does not show the list | Closed predicate list in the answer prompt; give a definition for confusable pairs (holding / carrying) | I7 |
| F5 time wrong (largest for everyone on the common videos) | The spans come from coarse skims; no refinement | Paired skim→focus to set start/end; ask for start/end per relation in the focus query; merge neighbouring spans | I2, F5 share |

### Test 2: prediction funnel

| If this is large | Likely cause | Fix to try |
|---|---|---|
| wrong time | Same as F5 | Same as F5 |
| wrong word | Same as F4 | Same as F4 |
| reversed | Prompt does not fix the subject→object direction | Add "subject does the action" and one example to the answer prompt |
| unlabelled, supported, and people say **true** | Human labels are incomplete | Report precision both ways; do not "fix" the agent for this |
| unlabelled, supported, and people say **false** | The VLM reply is wrong; background/support relations (on floor, in front of wall) | Verification step: one focus call to confirm each relation before answering; fewer free spatial relations |
| unlabelled, unsupported | Made up at the answer step | Rule: every relation must cite the step it came from; drop relations with no cited step |

### Test 3: object funnel

| If this is large | Likely cause | Fix to try |
|---|---|---|
| O1 never mentioned (stuff: floor, wall, sky) | Prompts ask about people and objects, never the background | Add "list background regions (floor, wall, ground, sky…)" to the overview query |
| O1 never mentioned (small things) | Frames too sparse / too small | Object-discovery skim with more frames; crop or zoom on hands for egocentric video |
| O2 mentioned, lost: O2a never entered the catalog | Trigger words; only the first 2000 characters are read; the `.keys()` bug | Update the catalog from every reply, read the full reply, use the real vocabulary |
| O2b entered, then dropped | Catalog rewrite loses entries | Catalog is add-only; an entry is removed only on an explicit "not present" |
| O3 name only lenient | Open naming or the hard-coded "PVSG" list on SVG2 | Dataset-neutral catalog prompt; closed list per dataset; map names with a fixed equivalence table |
| Counting: too few instances (Anch) | The catalog stores one entry per kind | One entry per instance ("adult 1", "adult 2") with a short appearance description |

### Test 4: interventions (what each one tests and what to do next)

| Id | Change (switch in the harness) | If it helps | If it does not |
|---|---|---|---|
| I1 | Give the human object list (names only) | Object discovery is the bottleneck: fix O1/O2 first | Objects are not the problem: look at F3-F5 |
| I2 | Add focus calls on the human relation spans | Looking at the right time is the bottleneck: coverage + paired skim→focus | Seeing is fine: look at the answer step |
| I3 | 4 / 8 / 16 frames per skim | Raise frame density (cost check: tokens per video) | Ctrl's lead comes from its schedule, not density |
| I4 | Re-run only the answer step (5 repeats, shorter input, bin by bin) | Keep the incremental answer step | F3 comes from the replies, not the answer step |
| I5 | Anch catalog from all replies / human list / Ctrl's list | Drop the trigger words; the catalog is limiting | The catalog is fine; the anchoring prompt is the issue |
| I6 | Grey / other-video frames | Relations that survive are habit: remove biased examples from the prompt | Predictions are grounded |
| I7 | Reference+open / closed / no list | Use the best mode as the main run | Naming is not the problem |
| I8 | 6 / 10 / 16 steps, or a minimum before answer | Add the coverage guardrail | Early answers are not costing recall |
| I9 | Judge audit | If < 70% of "semantic overlap" pairs are acceptable, report the `middle` level | Keep the paper level |

### Test 5: trace reader labels → fixes

| Most common label | Fix to try |
|---|---|
| `never_planned` | Coverage guardrail; give the planner a "seen so far" timeline each step |
| `too_coarse` | Frame density; automatic focus inside skim windows where something changes |
| `wrong_query` | Fixed relation-focused query template for skims; the query must name the objects to check |
| `seen_then_ignored` | Running graph memory (relations added as they are seen, not only at the end) |
| `answered_early` | Minimum coverage before `answer`; step budget per video length |
| `renamed_or_merged` | Add-only catalog with instance IDs; the answer must use catalog IDs |
| `tool_mismatch` | Reject over-long focus windows with a message; report the frames actually used in the reply |
| `answer_step_broke` | Retry on bad JSON; incremental graph; save the full raw reply |
| `vlm_wrong` | Verification step; a stronger VLM for focus calls only |
| `label_doubt` | Report to the dataset check; exclude from the fix decisions |

## Limits

- Without `frame_times`, F0 uses estimated frames (same rules as the tools, so this should be close).
- Without `reply_triplets`, F1 is word matching: it over-counts "noticed".
- The judge's verdicts are reused from `semantic_alignment.json`. A pair it never saw counts as a mismatch, so the
  `middle` and `paper` levels are lower bounds.
- Natural statistics (steps vs recall) are confounded. Only the Test 4 runs give causes.
