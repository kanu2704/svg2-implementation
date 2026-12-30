---
title: "S8 frame scorer: training set, test sets, features, model and checks"
subtitle: "Plan, edition 5 (30 Dec 2026): source-level overlap, frozen split, dataset balance, cross-dataset test. Edition 4: the code is written and tested (folder s8_frame_scorer/ in Aditi's repo); staged training; how to run it on the server. Nothing is run on real data yet."
---

# 0. Decided on 30 Dec (this replaces the older text below where they differ)

**The code is written** (folder `s8_frame_scorer/` in Aditi's repo, branch `claude/harness-v5`, patch `0004-s8-frame-scorer.patch`). It is tested end to end on fake videos: labels, sharded features, 4 training stages with saved weights, the shuffled-label check, the photo tests, and score files that the agent's photo planner reads.

**What Aditi gets:** score files (one JSON per video, three scores per second), not only weights.

**Hands:** the hand-object detector of Shan et al. (Section 6) is hard to install, so the code uses OWLv2 "hand" boxes and box overlap as a stand-in for the contact state. Version 5 reads them with `--frame_select scores --frame_scores_dir DIR`.

## 0.1 Which videos do what (no video in two roles)

| Dataset | Train the frame scorer | Tuning (every choice; Aditi's agent runs) | Final test (once) |
|---|---|---|---|
| PVSG | train minus dev80 (258), minus 4 Ego4D clips sharing a recording with dev80/val, minus 20 EPIC clips of dev80/val people = **234** | dev80 (80; 76 clean) | val (62; **58 clean**) |
| VidOR | train minus PVSG videos minus 300 (about 6,400) | 300 held out (agent: fixed 40) | val minus PVSG (agent: fixed random 200) |
| VidVRD | 700 of 800 train | 100 held out (agent: fixed 40) | test (200) |
| EPIC-KITCHENS-100 | train minus PVSG's 55 EPIC videos and every video of the 17 people of dev80 / PVSG val | - | - |
| SVG2 | 20K subset minus SVG2test, only if it helps | 500 (S8 only; machine labels, never used to judge the agent) | SVG2test (100) |

The overlap rules are in code (`build_splits.py`), then a CLIP near-duplicate check (`dedup.py`) removes the training or tuning copy, never the test copy. The older "validation set" paragraph in Section 2 is replaced by the tuning column above.

## 0.2 Staged training

The order starts from VidOR: `vidor:50, vidor:100, pvsg:50, pvsg:100, epic:50, epic:100, vidvrd:50, vidvrd:100`, and SVG2 (50, 100) only if it helps.

- **Weights are saved at 50% and 100% of each dataset.**
- **Each stage is trained on all data so far, mixed evenly:** every batch takes windows from every dataset equally often. Nothing learnt earlier is forgotten, and VidOR does not drown the rest.
- Each stage is trained from scratch, so the stages form a clean learning curve (check L3).
- The stage that goes to Aditi is chosen on the tuning videos.

## 0.3 How long, on research2 (only the free RTX 2080 Ti cards, never someone else's job)

| Step | Time |
|---|---|
| Near-duplicate check | about 1-2 h on 1 GPU |
| Phase 0 (PVSG only) | about 1-2 h on 1 GPU |
| All features (about 660K seconds of video; the detector is the slow part) | about half a day on 4 GPUs (1, 3, 4, 6) in parallel |
| All training stages | minutes each, about 1 h in all |
| Checks | about 1 h |

## 0.4 Commands (on research2, inside `/media/nas_mount/kanupriya`)

```bash
cd /media/nas_mount/kanupriya
git clone -b claude/harness-v5 https://github.com/Adeti1705/SceneGraphGeneration-ReActFramework.git sgg
cd sgg
python3 -m venv /media/nas_mount/kanupriya/envs/s8
source /media/nas_mount/kanupriya/envs/s8/bin/activate
nvidia-smi | head -4      # "CUDA Version" top right: 12.1 or higher -> cu121 below; 11.8-12.0 -> cu118
pip install torch==2.5.1 torchvision==0.20.1 --index-url https://download.pytorch.org/whl/cu121
pip install "transformers>=4.40,<5" open_clip_torch opencv-python-headless pillow numpy
bash s8_frame_scorer/run_s8.sh test               # ALL S8 TESTS PASSED
bash s8_frame_scorer/run_s8.sh gpus               # which of 1 3 4 6 are free now
bash s8_frame_scorer/run_s8.sh splits dedup freeze labels
bash s8_frame_scorer/run_s8.sh phase0             # PVSG only: does it learn at all?
bash s8_frame_scorer/run_s8.sh features           # one shard per free GPU, in the background
bash s8_frame_scorer/run_s8.sh status             # progress
bash s8_frame_scorer/run_s8.sh train checks transfer evaluate export
```

Paths are set at the top of `run_s8.sh`:

- `WORK`: everything we write (default `/media/nas_mount/kanupriya/s8_out`);
- `DATA`: the downloads;
- `PVSG`: Aditi's datasets folder with `PVSG dataset.json` and the PVSG videos, copied to the server.

`export` prints the folder of score files to send to Aditi.

## 0.5 Review checks (edition 5): source-level overlap, freezing, balance, transfer

| Check asked for | Status |
|---|---|
| PVSG videos out of VidOR training **and** tuning | was already done: removed by id (`FFFF_VVVV` = `FFFF/VVVV`) from every VidOR split, before the tuning slice is drawn; the CLIP check catches renamed copies |
| SVG2test out of SVG2 training **and** tuning, by **original source id** | now by source id: `source_id` / `sav_id` columns, or `sav_NNNNNN` read from the name. Every clip of an SVG2test source is removed before the subsets are drawn. The subsets are drawn by source video, so one source is never in both training and tuning |
| Ego4D: clips of one recording across PVSG splits | **found and fixed.** PVSG names its Ego4D clips `<recording uuid>_<n>`. On the real ids, 6 recordings span two roles. The 4 training clips of dev80/val recordings are removed. dev80 and val are kept (frozen, used by earlier runs), and their 4 + 4 shared clips are marked not clean. PVSG val is also reported on its clean 58, and S8's early stopping uses only clean tuning clips |
| (found while checking) PVSG's EPIC training clips | the same-person rule that was used for EPIC-100 now also covers PVSG train: 20 clips of dev80/val people are removed (same kitchen) |
| Dataset-balanced weighting | batches were already balanced per dataset. The feature normalisation and the positive weights are now balanced too, and `--dataset_weights` can give SVG2's machine labels a smaller share |
| Freeze every evaluation subset and seed before tuning | `freeze.py`: the sha256 of the manifest, the seeds, and every subset (dev80, tune40, test200, the clean lists) are written to `frozen.json`. Every later step refuses another manifest. Subsets are drawn with a stable hash per id |
| Cross-dataset generalisation | `run_s8.sh transfer`: each dataset alone (`only_X`) and all but one (`without_X`); early stopping never sees the held-out dataset. Result: a train x judge matrix of boundary AP and best-case tIoU |
| Dataset-specific or transferable? | **transferable**: one scorer, no dataset name in the input. The matrix tests this. If a dataset's own model clearly beats it on that dataset, a per-dataset fine-tune is the fallback (not built yet) |

# 1. Goal in one paragraph

S8 decides **which seconds of a video the agent is shown**. It must learn, from human labels, where relations **start and end** and where **short actions** happen, so that the agent:

1. sees relations it misses today (19% of human relations are never written), and
2. gets their times right: a third of the time misses are the right action at the wrong moment, and 35-45% of spans overlap the human span too little.

We judge it on **both**: the scene-graph triplets **and** their temporal overlap (tIoU).

**Rule for every dataset in this plan:** it must have **human relations or actions with a start and an end time**. Datasets without them are not used (Section 5).

# 2. The training set (exact)

## Phase 1: human labels, no licence needed

| Part | Videos | What it is | Relation times | Taken | Removed |
|---|---|---|---|---|---|
| **PVSG train** | 338 -> **258** | the target data: 289 VidOR + 55 EPIC + 56 Ego4D videos in total, 76.5 s average | human, every 0.2 s (5 fps) | the 258 train videos outside dev80 | the 80 dev80 videos; all 62 val videos |
| **VidOR train** | 7,000 -> about **6,700-7,000** | Flickr user videos, third person, about 30-35 s each | human, frame level (start and end frame of every relation; 50 relation words, 80 object words) | all train videos not in PVSG | every video id that is also in PVSG (PVSG's 289 VidOR videos) |
| **EPIC-KITCHENS-100 train** | train split (67,217 action segments) | head camera, 45 kitchens, long videos | human start and end of every action (verb + noun, for example "open fridge") | cut into **120 s windows** (60 s step), the length of PVSG's EPIC videos | every video that is also in PVSG (PVSG's 55 EPIC videos), **and every video of the 11 people whose videos are in PVSG val** (same person, same kitchen) |

**Overlaps found in the PVSG ids (30 Dec):**

- **VidOR:** PVSG's 289 third-person videos are VidOR videos and keep their VidOR names (for example `0018_3057666738` = VidOR folder 0018, video 3057666738). 249 are in PVSG train and 40 in PVSG val. **Neither the PVSG paper nor its data page says whether they come from VidOR train or VidOR val**, and their folders (0001-1203) don't tell. So each must be checked by id against VidOR's own train and val lists (a small download of the annotation files) and removed from both, in both directions:
  - VidOR train must not contain any PVSG val or dev80 video;
  - VidOR val (as a test set) must not contain any video used for training.
- **EPIC:** PVSG's 55 EPIC videos are all original EPIC-KITCHENS recordings (named `PXX_YY`, for example `P01_10`; 44 in PVSG train, 11 in PVSG val) from **21 people**. Each person recorded many other videos in the same kitchen, and those are in EPIC-KITCHENS-100's training split. Removing the 55 videos alone is not enough: a model trained on `P01_11` has seen the kitchen of `P01_10`. So:
  - remove the 55 videos from EPIC train **and** from EPIC val (if any is there);
  - for a clean PVSG val result, **also remove all EPIC videos of the 11 PVSG-val people** (P01, P02, P03, P04, P05, P08, P09, P11, P14, P19, P28) from training;
  - report EPIC val separately, since EPIC's own val split also shares people with its train split by design.

**Balance:** every training batch takes the same number of windows from each of the three parts. Then VidOR (the largest) cannot dominate, and the head-camera part (our weakest: EPIC recall 18-21%) gets a third of the training.

**Validation set** (to choose the model, never a test set): 30 of the 258 PVSG videos, 5% of the VidOR train videos and 5% of the EPIC train videos, all held out from training.

## Phase 2: only if Phase 1 learns (Section 7), and only if it helps on the human-labelled tests

| Part | What it is | Relation times | Notes |
|---|---|---|---|
| **SVG2 train subset** (for example 20K SA-V + 20K PE-Video clips) | SA-V crowdworker videos (14 s) + Meta PE-Video motion clips (16.7 s), mixed cameras | from GPT-5 at 1 photo per second (85% of relations right; 14% of the errors are times) | lower weight; remove every SA-V video that is in SVG2test |
| **Ego4D** (Moment Queries, hand-object PNR frames, EASG) | head cameras worldwide | human | needs a signed Ego4D licence; remove PVSG's 56 Ego4D videos |

# 3. The labels the model learns (per second)

Every training video is put on a **1-second grid** (t = 0, 1, 2, ... s). Every human relation or action span [start, end] gives three targets:

| Target | Value at second t | Why |
|---|---|---|
| **Boundary** | close to 1 when t is within about 1 s of a start or an end (a soft bump: exp(-(t - start)^2 / 2) and the same for the end); the trivial start at 0 s and end at the video's end are skipped | the frames around starts and ends decide the time overlap |
| **Short action** | 1 when a relation shorter than 5 s covers t | short actions are missed or put at the wrong moment |
| **Active** (helper) | 1 when any non-spatial relation is happening at t | helps the model learn what "an action is going on" looks like |

**Time units:** PVSG frame index / 5; VidOR frame index / video fps; EPIC start and end timestamps; SVG2 seconds.

# 4. The test sets (exact): every one has human relation times

| Test set | Videos | Built from | Relation times | Tested for |
|---|---|---|---|---|
| **dev80** | 80 (40 VidOR, 20 EPIC, 20 Ego4D) | PVSG train | human, 5 fps | offline tests + **agent runs** (all switch decisions) |
| **PVSG val** | 62 | PVSG | human, 5 fps | offline tests + **one final agent run** |
| **VidOR val** | 835, minus any PVSG video | Flickr, third person | human, frame level | offline tests (large, third person) |
| **VidVRD test** | 200 | ImageNet-VID, third person (animals, vehicles) | human, frame level | offline tests on a source **never seen in training** |
| **SVG2test** | 100 | SA-V + VSPW | GPT-5 draft corrected by experts | offline tests (optional agent run) |
| **EPIC-KITCHENS-100 val** | val split (9,668 action segments), minus PVSG videos | head camera | human start and end | offline tests (head camera) |

Every test result is reported **per test set and per source** (VidOR / EPIC / Ego4D inside PVSG), never only as one average.

# 5. Not used, and why

| Dataset | Why not |
|---|---|
| Action Genome | labels only a few sampled frames per action: no proper start and end times |
| Kinetics-GEBD | has event boundaries but **no relations or triplets**: cannot test triplets |
| VIPSeg, VSPW | segmentation only, no relations |
| VidOR test (2,165), EPIC-100 test | labels are hidden |
| VidVRD train | kept out on purpose, so VidVRD test is a truly unseen source |

# 6. The features (per second)

For every second we read the photo at that second, plus a few extra photos inside the second for motion.

| Group | Feature | How | Numbers per second | Evidence it helps |
|---|---|---|---|---|
| **A. What is in the picture** | CLIP image embedding (ViT-B/16) | one forward pass per photo | 512 | BOLT and AKS (CVPR 2025): CLIP frame features choose better frames than uniform sampling for video QA; VideoTree: CLIP 1.8 points better than DINOv2 |
| | Change in the CLIP embedding | cosine distance to t-1, t+1, t-2, t+2 and to the average of the last 5 s | 5 | the current S7/S8 change score (S8: 0.71 vs 0.64 for change alone) |
| **B. Motion** | Pixel difference | mean absolute difference of photos 0.25 s apart | 2 | MGSampler (ICCV 2021): motion-guided sampling beats fixed sampling for action recognition |
| | Optical flow | RAFT-small at 256 px: mean, 90th percentile, share of moving pixels | 3 | FocusGraph (2026): optical flow picks keyframes in head-camera video |
| | Camera vs. object motion | median flow (camera moving) and the flow left after removing it (things moving) | 2 | in head-camera videos the camera moves all the time; only object and hand motion marks actions |
| **C. Objects, people, hands** | Open-vocabulary detector (OWLv2 or Grounding DINO) with PVSG's 126 object words | per photo | 5 (objects found, objects appearing, objects disappearing, people, best person score) | T* (CVPR 2025): searching frames with object detectors raised GPT-4o from 50.5 to 53.1 on LongVideoBench XL |
| | Hand-object detector (Shan et al., CVPR 2020) | hands, and each hand's contact state (none / self / person / portable object / fixed object) | 6 (hands, contacts by type, contact changed) | contact starts and stops mark the start and end of hand actions (Ego4D PNR frames, contact-transition work) |
| | Person-object closeness | largest overlap between a person box and an object box, and its change | 2 | interactions (holding, touching) begin when boxes meet |
| **D. Video structure** | Shot cut | colour-histogram jump | 1 | a cut ends every relation at once |
| | Position | t / duration, first 3 s, last 3 s, video length | 4 | coverage of the start and end; checked so the model does not learn **only** this (Section 7) |

About 512 + 30 numbers per second. **The dataset name and camera type are not given to the model**, so it cannot learn a shortcut per dataset.

# 7. The model, and how we prove it learns something

**Model:**

- **Input:** the features of a 64 s window.
- **Layers:** a projection to 128 numbers, then 4 one-dimensional convolution layers over time (dilations 1, 2, 4, 8, so it sees about 15 s on each side).
- **Output:** three per-second scores (boundary, short action, active). About 0.3M weights.
- **Training:** binary cross-entropy against the soft targets, extra weight on the rare positive seconds, AdamW, early stopping on the validation set. Minutes on one GPU once the features exist.

**How it chooses photos** (budget K for a window):

1. the first and last second of the window;
2. at least one photo every G seconds (coverage, as AKS and KFS-Bench show is needed);
3. the rest on the highest boundary and short-action peaks, **one photo just before and one just after each predicted boundary**, so the start and end are bracketed.

**Checks, in order. Each must pass before the next step:**

| Check | Test | Passes when |
|---|---|---|
| L1. It beats simple rules | boundary and short-action average precision on the validation set, against (a) the change score alone, (b) the current S8, (c) a model given only the position features | clearly higher than all three (95% range, re-sampling videos) |
| L2. It is not cheating | train with the labels shuffled between videos | falls to chance; if not, there is a leak or a shortcut |
| L3. More data helps | train on 10%, 25%, 50% and 100% of the data | the scores rise; if they are flat, more data will not help |
| L4. Which features matter | remove group A, B, C or D in turn | shows where the signal is; drop the groups that add nothing |
| L5. It carries over across cameras | train without EPIC and test on EPIC val; train without VidOR and test on VidOR val | stays above the simple rules |
| L6. It works on unseen sources | VidVRD test, SVG2test | stays above the simple rules |

# 8. How we test the time overlap and the triplets

**Offline, no API calls** (at 8, 16, 24 and 32 photos per video, against evenly spread photos, S7 scout and the current S8):

| Measure | What it says |
|---|---|
| M1. Coverage | share of human relations with at least one chosen photo inside (all, short, long) |
| M2. Bracketing | median distance in seconds from each human start and end to the nearest chosen photo |
| M3. **Best-case time overlap** | build each relation's span from the first to the last chosen photo inside it (exact photos, no padding, as version 5), then count the share with tIoU >= 0.3, 0.5 and 0.7. This is the best the agent could do if it named the relation in every photo where it is visible: it tests the timing part directly |
| M4. Same as M3, short relations only | the hardest case |

**Agent runs** (cost API calls; only for the winner): dev80 and the VidOR / VidVRD tuning 40 with version 5 + S8 (`v5_s8`, `tune_vidor_v5_s8`, `tune_vidvrd_v5_s8`). Report:

- action precision, recall and F1 and spatial recall, at tIoU 0.1, 0.3 and 0.5;
- triplet recall (strict and lenient), and relation recall;
- F1, the flip test, wrong guesses, calls, frames.

Then PVSG val once.

# 9. Steps

| Phase | What | Needs | Go on when |
|---|---|---|---|
| **0** | features A-D for PVSG's 400 videos (already on Aditi's machine); train on the 258 videos; checks L1-L4; M1-M4 on dev80 and PVSG val | 1 GPU, about 1-2 hours | L1 and L2 pass |
| **1** | download VidOR (train + val), VidVRD test, EPIC-KITCHENS-100 (train + val); features; train on PVSG 258 + VidOR + EPIC; checks L1-L6; M1-M4 on all six test sets | 1 GPU, about 1-2 days (the object and hand detectors are the slow part: about 660K seconds of video) | L1-L6 pass and M3 beats Phase 0 |
| **2** | add the SVG2 subset (and Ego4D if licensed) | downloads | keep only if M1-M4 improve on the human-labelled test sets |
| **3** | agent runs (Aditi): `v5_s8` on dev80 and the VidOR / VidVRD tuning 40, then the final test sets once (`test5`) | API calls | version 5 rule: action F1 up, flips beyond luck, spatial recall not lower |

Every phase saves a **manifest** (dataset, video id, train / validation / test, removed and why), so anyone can check that no test video was used in training.

# Sources

- SVG2 (arXiv 2602.23543); PE Video Dataset: https://ai.meta.com/datasets/pe-video/ ; SA-V: https://arxiv.org/abs/2408.00714
- PVSG: https://arxiv.org/abs/2311.17058 , https://github.com/LilyDaytoy/OpenPVSG
- VidOR: https://xdshang.github.io/docs/vidor.html
- EPIC-KITCHENS-100: https://arxiv.org/abs/2006.13256 ; splits: https://github.com/epic-kitchens/C1-Action-Recognition-TSN-TRN-TSM
- Ego4D EASG: https://arxiv.org/abs/2312.03391
- Action Genome: https://arxiv.org/abs/1912.06992 ; Kinetics-GEBD: https://arxiv.org/abs/2101.10511
- AKS: https://arxiv.org/abs/2502.21271 ; BOLT: https://arxiv.org/abs/2503.21483 ; KFS-Bench: https://arxiv.org/abs/2512.14017
- T*: https://arxiv.org/abs/2504.02259 ; VideoTree: https://arxiv.org/abs/2405.19209 ; Frame-Voyager: https://arxiv.org/abs/2410.03226
- MGSampler: https://arxiv.org/abs/2104.09952 ; FocusGraph: https://arxiv.org/abs/2603.04349
- Hand-object detector: https://arxiv.org/abs/2006.06669 , https://github.com/ddshan/hand_object_detector ; contact transitions: https://arxiv.org/abs/2611.13486
