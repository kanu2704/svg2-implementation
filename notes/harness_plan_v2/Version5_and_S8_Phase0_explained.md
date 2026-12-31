---
title: "Version 5 and S8 Phase 0: every step, every result"
subtitle: "31 Dec 2026. One real video worked out step by step for Aditi's agent and version 5; the version 5 results; S8 Phase 0; the input-group experiment; what runs next."
---

# How this document is organised

| Part | What it explains |
|---|---|
| 1 | **Aditi's agent (version 1) and version 5, side by side, on one real video**: every step, every photo, every model call, and how each answer was scored |
| 2 | **Version 5 results** on all 80 dev80 videos: what was run, what each measure means, all the tables, why the numbers moved |
| 3 | **S8 Phase 0**: what the frame scorer is, and every step of its first test (inputs, answers, training, checks, tests), with all results |
| 4 | **The input-group experiment**: what it is, how it was done, results, decision |
| 5 | What runs next, with the exact commands |
| 6 | Words used |

# Part 1. Aditi's agent and version 5, on one real video

## 1.1 How the agent works (the same in both versions)

The agent never sees the whole video at once. It looks at a few photos at a time, with four tools:

| Tool | What it looks at | Photos per call |
|---|---|---|
| **overview** | the whole video | version 1: 6 (4 if the video is 15 s or shorter); **version 5: 8** |
| **skim** | a window the planner chooses (for example 0-35 s) | 4 if the window is up to 6 s, 6 if up to 12 s, 8 if longer |
| **focus** | a short window, at most 4 s | 4, 6 or 8 |
| **answer** | no photos: it writes the final scene graph from everything the tools reported | - |

Every **look** (overview, skim or focus) costs:

- **1 planner call**: the planner model reads everything so far and decides the next tool and window;
- **1 VLM call**: the vision model sees the photos and writes a description with relations and times;
- **in version 1 only, 1 "secretary" call**: a hidden extra call that copies the relations out of the description into a list for the logs. **The agent never reads this list.**

The **answer** costs 1 planner call + 1 answer call.

The photos inside a window are always **spread evenly**, both ends included. A 35 s window with 8 photos gets a photo every 5 s; a 45 s window with 8 photos gets one every 6.4 s.

**Times.** The vision model reports a relation from the first photo where it saw it to the last. For example, it saw "dog lying on dog" in the photos at 40 s and 55 s, so it writes 40-55 s.

## 1.2 The six differences

| | Version 1 (Aditi's agent) | Version 5 |
|---|---|---|
| 1. Secretary call after every look | yes | **no** (the agent never read it) |
| 2. Time rule | none | **none** (versions 3 and 4 had one; version 5 keeps the agent's own times) |
| 3. Overview photos | 6 | **8** |
| 4. Answer prompt | Aditi's | Aditi's + one line: "write 'adult holding cup', never 'cup held by adult'" |
| 5. Focus reply | says the window asked for | says the window really looked at (at most 4 s) |
| 6. Final check | none | **never-seen-together check**: drop a relation whose subject and object never appear together in any one tool reply |

## 1.3 The video

**Video `1023_5104630083`** (from VidOR, in dev80). 90 seconds. Two golden retrievers play on a bed with a colourful blanket. A wooden dresser stands behind. An adult is partly visible on the left. Later, one dog gets off the bed onto the floor.

**The human labels (the answer key), 10 relations:**

| # | Subject | Relation | Object | Time (s) | Kind |
|---|---|---|---|---|---|
| 1 | dog | lying on | dog | 38.4-56.2 | spatial |
| 2 | dog | jumping from | dog | 13.2-13.6 | action (0.4 s) |
| 3 | dog | in front of | dog | 17.8-38.4 | spatial |
| 4 | dog | climbing | bed | 16.0-37.8 | action |
| 5 | dog | jumping from | bed | 55.8-57.4 | action (1.6 s) |
| 6 | dog | on | floor | 57.4-88.2 | spatial |
| 7 | adult | sitting on | bed | 0-90 | spatial |
| 8 | bed | in front of | cabinet | 0-90 | spatial |
| 9 | dog | playing with | dog | 0-90 | action |
| 10 | dog | lying on | bed | 0-90 | spatial |

## 1.4 Step by step, side by side

| Step | Version 1 (Aditi's agent) | Version 5 |
|---|---|---|
| **1. Overview** | 6 photos: 0, 17.8, 35.8, 53.8, 71.8, 89.8 s (one every 18 s) | 8 photos: 0, 12.8, 25.6, 38.4, 51.2, 64.0, 76.8, 89.8 s (one every 12.8 s) |
| model calls | planner + VLM + **secretary** = 3 | planner + VLM = 2 |
| what it saw | two golden retrievers on the bed, the dresser, picture frames, a partly visible adult (frames 3-4), floor, rug | the same, described in more detail: the dogs "standing over, playing with, biting" on the bed (frames 1-7), the adult (frames 4-5), a lamp, a tub |
| **2. Planner decides** | "Dog 1 and Dog 2 play on the bed from 0 to 53.8 s, Adult 1 appears around 35.8 s. I will skim 0-35 s" (**about a third of the video**) | "The overview lacks exact times. I will skim the **first half**, 0-45 s" |
| **2. Skim 1** | 0-35 s, 8 photos, **one every 5 s** | 0-45 s, 8 photos, **one every 6.4 s** |
| **3. Skim 2** | 35-70 s, 8 photos, one every 5 s | 45-90 s, 8 photos, one every 6.4 s |
| **4. Skim 3** | 70-90 s, 8 photos, **one every 2.8 s** | (none: the planner goes to the answer) |
| **Last step: answer** | 33 relations written | 18 relations written |
| never-seen-together check | (none) | removed 0 (every pair had been seen together) |
| **Total model calls** | 4 looks x 3 + 2 = **14** | 3 looks x 2 + 2 = **8** |
| **Total photos** | 6 + 24 = **30** | 8 + 16 = **24** |

**The key difference:**

- After its overview, version 1 cut the video into **thirds** (3 skims).
- After its richer overview, version 5 cut it into **halves** (2 skims).

Two skims of 45 s with 8 photos each give **sparser photos** (6.4 s apart instead of 5 s, and the end of the video had 2.8 s photos in version 1).

## 1.5 How each answer was scored

For every human relation, the scorer looks for a written relation with the **same words** and checks the **time overlap (tIoU)**:

- tIoU = (seconds where both spans overlap) / (seconds covered by either span);
- "right" needs tIoU >= 0.5, at least half.

**Lenient** words means a judge model accepts the same meaning, for example "dog on bed" for "dog lying on bed", or "dog next to dog" for "dog in front of dog".

| # | Human relation | Version 1: best written match | tIoU | V1 | Version 5: best written match | tIoU | V5 |
|---|---|---|---|---|---|---|---|
| 1 | dog lying on dog 38.4-56.2 | dog on dog 40-55 | 0.84 | **right** | dog on dog 45-51.4 | 0.36 | time too short |
| 2 | dog jumping from dog 13.2-13.6 | (none) | - | missed | (none) | - | missed |
| 3 | dog in front of dog 17.8-38.4 | dog next to dog 15-35 | 0.74 | **right** | dog next to dog 25.6-32 | 0.31 | time too short |
| 4 | dog climbing bed 16-37.8 | (none) | - | missed | dog on bed 0-57.8 + 70.6-83.4 | 0.31 | time off |
| 5 | dog jumping from bed 55.8-57.4 | (none) | - | missed | (none) | - | missed |
| 6 | dog on floor 57.4-88.2 | dog on mat 70-86.8 | 0.55 | **right** | dog lying on floor 70.6-83.4 | 0.42 | time too short |
| 7 | adult sitting on bed 0-90 | (only "adult next to bed") | - | wrong word | (only "adult next to bed") | - | wrong word |
| 8 | bed in front of cabinet 0-90 | (only "bed in front of wall") | - | missed | cabinet next to bed 45-64.2 | 0.21 | time off |
| 9 | dog playing with dog 0-90 | dog playing with dog 0-55 + 70-86.8 | 0.80 | **right** | dog playing with dog 0-83.4 | 0.93 | **right** |
| 10 | dog lying on bed 0-90 | dog on bed 0-70 | 0.78 | **right** | dog on bed 0-57.8 + 70.6-83.4 | 0.78 | **right** |
| | **Right at tIoU 0.5** | | | **5 of 10** | | | **2 of 10** |
| | **Right words, any overlap (tIoU 0.1)** | | | 5 of 10 | | | **7 of 10** |

**Worked out for relation 1** (dog lying on dog, human 38.4-56.2 s, 17.8 s long):

- **Version 1** wrote 40-55 s. Overlap 40-55 = 15 s; covered by either 38.4-56.2 = 17.8 s; tIoU = 15 / 17.8 = **0.84**, right.
- **Version 5** wrote 45-51.4 s. Its skim photos were at 38.4, 45.0 (skim 1) and 45.0, 51.4, 57.8 (skim 2), and it reported the pose only from 45.0 to 51.4. Overlap 6.4 s; tIoU = 6.4 / 17.8 = **0.36**, too short.

**What this video shows:**

- Version 5 found **more** of the right relations (7 of 10 with any overlap, against 5).
- But with photos 6.4 s apart, its spans were **shorter** than the real ones, and without a time rule they stayed short, so 5 of those 7 fall below half overlap.
- Version 1's denser photos (5 s, then 2.8 s) gave longer spans.
- It also cost 14 calls instead of 8.

# Part 2. Version 5 results on all 80 dev80 videos

## 2.1 What was run

| Run | What | Model calls |
|---|---|---|
| **ref** | Aditi's original agent (version 1), run earlier | yes |
| **ref2** | Aditi's original agent run a **second time**: the difference ref2 - ref is **luck** | yes |
| **v5_base** | version 5 on the same 80 videos | yes |
| **ref_seen** | ref + the never-seen-together check, applied offline to ref's saved answers | no (offline replay) |
| **noseen** | v5_base without the check (its saved answers before the check) | no (offline replay) |
| **compare5_base** | the comparison table below (`tools/harness/compare_runs.py`) | no |

The 80 videos are dev80: 40 VidOR, 20 EPIC-KITCHENS and 20 Ego4D videos from PVSG's training split, the same 80 as in every earlier run. Planner and vision model: `agy/gemini-4-hydrogen-low`. Judge for lenient words: `agy/gemini-helium-low`.

## 2.2 The measures

| Measure | Meaning | In the example video |
|---|---|---|
| **tIoU** | time overlap / time covered by either span | relation 1, version 1: 0.84 |
| **right** | same words (lenient) and tIoU >= 0.5 | version 1: 5 right; version 5: 2 right |
| **action precision** | of the **actions** written, the share that are right | |
| **action recall** | of the human **actions**, the share found right | |
| **action F1** | precision and recall combined; both must be high | |
| **spatial recall** | of the human **spatial** relations (on, in, next to, in front of, over, beside, hanging from, lying on, sitting on, standing on, wearing), the share found right. Spatial precision is shown but not used: the human labels miss many true spatial relations, so many "wrong" spatial guesses are true | |
| **flips** | human relations that **became right** / **became wrong** compared with ref, and how likely that split is by luck (p) | |
| **95% range** | the likely size of the real difference; a change is real only if the whole range is on one side of 0 | |
| **luck level** | ref2 vs ref: the same agent twice gives 62 became right / 61 became wrong, and up to about 1-2 points of difference | |

Totals are over all 80 videos, one written relation per human relation (no double counting).

## 2.3 Main results

| | ref (V1) | ref2 (V1 again, luck) | ref_seen (V1 + check) | noseen (V5, no check) | **v5_base** |
|---|---|---|---|---|---|
| action precision | 26.6 | 25.5 | 27.1 | 27.2 | **28.0** |
| action recall | 24.0 | 23.1 | 23.5 | 20.6 | **20.4** |
| action F1 | 25.3 | 24.3 | 25.2 | 23.4 | **23.6** |
| action F1 change vs ref [95%] | - | -1.0 [-3.6, +1.7] | -0.1 [-0.6, +0.4] | -1.8 [-5.4, +1.7] | **-1.7 [-5.1, +1.9]** |
| spatial recall | 34.2 | 33.9 | 33.9 | 33.0 | **32.8** |
| spatial recall change [95%] | - | -0.3 [-4.4, +3.9] | -0.3 [-1.0, 0.0] | -1.1 [-5.1, +2.4] | **-1.4 [-5.3, +2.1]** |
| spatial precision (not used) | 9.9 | 9.3 | 10.2 | 10.5 | 11.0 |
| became right / became wrong vs ref | - | 62 / 61 (p = 1) | 0 / 4 (p = 0.12) | 44 / 67 (p = 0.04) | **43 / 68 (p = 0.02)** |
| decision (rule v5) | reference | DROP | DROP | DROP | **DROP** |

## 2.4 At three time thresholds

| Run | action P / R / F1 at tIoU 0.1 | at 0.3 | at 0.5 | spatial recall (precision) at 0.1 | at 0.3 | at 0.5 |
|---|---|---|---|---|---|---|
| ref | 44.7 / 40.6 / 42.6 | 36.4 / 32.8 / 34.5 | 26.6 / 24.0 / 25.3 | 52.4 (15.3) | 43.3 (12.5) | 34.2 (9.9) |
| ref2 | 46.8 / 43.7 / 45.2 | 37.0 / 34.7 / 35.8 | 25.5 / 23.1 / 24.3 | 52.7 (15.1) | 44.2 (12.7) | 33.9 (9.3) |
| ref_seen | 45.3 / 39.4 / 42.2 | 37.3 / 32.1 / 34.5 | 27.1 / 23.5 / 25.2 | 52.1 (15.9) | 43.0 (13.0) | 33.9 (10.2) |
| noseen | 45.9 / 34.7 / 39.5 | 39.6 / 29.9 / 34.0 | 27.2 / 20.6 / 23.4 | 50.7 (16.3) | 41.9 (13.4) | 33.0 (10.5) |
| **v5_base** | 47.5 / 34.5 / 40.0 | 40.9 / 29.7 / 34.4 | 28.0 / 20.4 / 23.6 | 50.1 (17.0) | 41.6 (14.1) | 32.8 (11.0) |

## 2.5 Other numbers

| per video, all relations | ref | ref2 | ref_seen | noseen | v5_base |
|---|---|---|---|---|---|
| relations written | 22.1 | 22.9 | 21.2 | 19.8 | 18.8 |
| wrong guesses | 18.4 | 19.2 | 17.5 | 16.4 | **15.4** (-3.0 [-4.5, -1.6]) |
| F1, all relations, per video | 20.6 | 19.6 | 20.8 | 19.9 | 20.4 |
| lenient recall @0.5 | 31.0 | 29.1 | 30.3 | 28.3 | 27.8 (-3.2 [-5.8, -0.6]) |
| strict recall @0.5 | 20.6 | 19.6 | 20.1 | 19.1 | 19.0 |
| lenient precision | 16.3 | 15.6 | 16.9 | 16.3 | 17.1 |
| strict precision | 10.4 | 10.3 | 10.8 | 10.9 | 11.7 |
| **model calls** | 13.25 | 13.4 | 13.25 | 8.64 | **8.64** (-35%) |
| photos | 27.7 | 28.2 | 27.7 | 26.1 | 26.1 |
| relations removed by the check | - | - | 0.97 | - | 1.0 |

## 2.6 Why version 5 found fewer relations

**What the agent did, per video:**

| | ref | ref2 | v5_base |
|---|---|---|---|
| overview photos | 6 | 6 | 8 |
| **skims** | **2.70** | **2.73** | **2.25** |
| skim window length | 36.9 s | 36.0 s | **42.9 s** |
| photos in skims | 21.3 | 21.6 | **17.6** |
| focus uses | 0.05 | 0.07 | 0.06 |
| steps | 4.75 | 4.80 | 4.31 |
| reply length (characters) | 2,146 | 2,098 | 2,154 |
| relations written | 22.2 | 22.9 | 18.8 |

**Video by video**, v5_base against ref:

| Videos where version 5 ... | videos | recall change (lenient @0.5) | relations written | photos |
|---|---|---|---|---|
| **skimmed less** | 29 | **-8.7 points** | -8.9 | -10.6 |
| skimmed the same | 40 | 0.0 | -0.6 | +2.5 |
| skimmed more | 11 | 0.0 | +1.2 | +7.6 |

The same check for **luck** (ref2 against ref):

| Videos where the second run ... | videos | recall change |
|---|---|---|
| skimmed less | 17 | -8.4 |
| skimmed the same | 45 | -2.6 |
| skimmed more | 18 | +6.1 |

**Reading it:**

1. **The whole loss comes from the 29 videos where version 5 skimmed less.** Where it skimmed as often as before, nothing changed (0.0).
2. Skimming less always costs recall, even by luck (-8.4 in ref2). But by luck, "less" and "more" are balanced (17 against 18). **In version 5 it is one-sided: 29 less against 11 more.** So version 5 makes the planner skim less.
3. **What can change how often the planner skims?**
   - The planner sees the overview's reply. In version 5 that reply comes from 8 photos instead of 6.
   - The secretary's list was never shown to the planner, so removing it cannot matter.
   - The direction line is only in the answer step.
   - The focus line changes almost nothing: focus was used 0.06 times per video.
   - The check runs after the answer.
   - So the most likely cause is **the 8-photo overview**: with a richer first look, the planner believes it has seen enough and plans fewer, longer skims (halves instead of thirds, as in the example video). **Not proven yet**: one run of version 5 with a 6-photo overview would tell.
4. The example video (Part 1) shows what fewer skims do: sparser photos, shorter spans, and right relations falling below half time overlap.

## 2.7 The never-seen-together check on its own

| | written per video | removed per video | action F1 | spatial recall | became right / wrong |
|---|---|---|---|---|---|
| ref -> ref_seen (check added to V1) | 22.1 -> 21.2 | 0.97 | 25.3 -> 25.2 | 34.2 -> 33.9 | 0 / 4 |
| noseen -> v5_base (check added to V5) | 19.8 -> 18.8 | 1.0 | 23.4 -> 23.6 | 33.0 -> 32.8 | (about the same) |

The check removes about one relation per video, almost all of them wrong, but now and then a right one. **It is neutral**: harmless, but not where any gain will come from.

## 2.8 What we concluded about version 5

1. **Cheaper:** 8.64 model calls per video instead of 13.25 (35% fewer), because there is no secretary. Nothing was lost by that.
2. **More precise, fewer wrong guesses:**
   - action precision 26.6 -> 28.0;
   - wrong guesses 18.4 -> 15.4 per video;
   - spatial precision 9.9 -> 11.0.
3. **Fewer relations found, and that is not luck:**
   - action recall 24.0 -> 20.4;
   - 43 human relations became right but 68 became wrong (p = 0.02).
4. **Cause:** the planner skims less (2.25 instead of 2.7 skims, wider windows, sparser photos). The likely trigger is the 8-photo overview.
5. **The times are now honest** (no padding), and the example shows why sparse photos make spans too short. That is the problem S7/S8 (where to put the photos) are meant to fix.
6. **Decision:** keep no-secretary, the direction line, honest focus and the check. **Test the overview with 6 photos again**: one run on dev80. If recall comes back, the base is version 5 with a 6-photo overview.

# Part 3. S8 Phase 0: every step

## 3.1 What S8 is

S8 is a small model, the **frame scorer**. It reads a video **second by second** and gives every second three scores between 0 and 1:

| Score | Question | High in the example video |
|---|---|---|
| **boundary** | does a relation start or end here? | around 13.5 s (dog jumps from dog), around 56 s (dog jumps from bed) |
| **short** | is a short relation (under 5 s) happening here? | 13-14 s, 55-57 s |
| **active** | is an action happening here? | almost always (the dogs keep playing) |

The agent then uses these scores to place its photos:

- half of them evenly, so nothing is left blind;
- the rest **just before and just after the strongest boundaries**.

Version 5 reads the scores as **score files**, one per video, with `--frame_select scores`.

**Phase 0 is the first test, with only the PVSG videos already on the server:**

- does the model learn anything?
- is it better than a simple rule?

## 3.2 The videos

PVSG has 400 videos: 338 in its train split and 62 in val. After our overlap rules:

| Role | Videos | Used for |
|---|---|---|
| **S8 training** | 234 = 338 - 80 (dev80) - 24 removed | the model learns from these |
| **tuning (dev80)** | 80 | choosing when to stop training, and the tests below |
| **final test (PVSG val)** | 62 | **not used in Phase 0** (only at the very end) |
| removed | 24 | 4 Ego4D clips from a recording that also has a clip in dev80 or val; 20 EPIC clips of people who are also in dev80 or val (same kitchen). Otherwise the model could have "seen" a test scene |

The split was **frozen** before training: `frozen.json` stores a fingerprint of the list, so it cannot change later.

## 3.3 Step 1: the answers (labels), from the human labels

For every second i (the moment i + 0.5 s), three target values, computed by `s8_frame_scorer/labels.py`:

- **boundary**: 1.0 at a human start or end, falling off over about one second (a bell shape, spread 1 s). Starts/ends within 0.5 s of the video's own start or end are ignored, because they say nothing;
- **short**: the share of that second covered by a relation shorter than 5 s;
- **active**: the share of that second covered by an **action** (not a spatial relation).

**Worked out on the example video** (human relations from Part 1):

| Second | boundary | short | active | Why |
|---|---|---|---|---|
| 12.5 s | 0.78 | 0.00 | 1.00 | close to "dog jumping from dog" starting at 13.2 s |
| 13.5 s | **1.00** | 0.40 | 1.00 | "jumping from dog" 13.2-13.6 s: start and end inside; it covers 0.4 of this second |
| 15.5 s | 0.88 | 0.00 | 1.00 | "climbing bed" starts at 16.0 s |
| 17.5 s | 0.96 | 0.00 | 1.00 | "in front of" starts at 17.8 s |
| 55.5 s | 0.96 | 0.20 | 1.00 | "lying on dog" ends at 56.2 s; "jumping from bed" starts at 55.8 s |
| 56.5 s | 0.96 | **1.00** | 1.00 | inside "jumping from bed" (1.6 s long) |
| 57.5 s | **1.00** | 0.40 | 1.00 | "jumping from bed" ends at 57.4 s; "dog on floor" starts at 57.4 s |
| 59.5 s | 0.11 | 0.00 | 1.00 | nothing starts or ends nearby |

"active" is 1 almost everywhere, because "playing with" lasts the whole video. That is why the active score is easy and the least useful of the three.

## 3.4 Step 2: the inputs (features)

For every second, `s8_frame_scorer/features.py` takes the photo at i + 0.5 s, plus two photos 0.25 s apart (at i + 0.375 and i + 0.625 s) for motion. It writes about 540 numbers in four groups:

| Group | Numbers | How each is computed | Example: a second where a hand grabs a cup |
|---|---|---|---|
| **A. Picture** | 512 + 5 | **CLIP** (an image model) turns the photo into 512 numbers describing what is in it. Plus 5 "change" numbers: how different this photo is from the seconds before and after (1 and 2 s away) and from the average of the last 5 s | the picture changes a little |
| **B. Motion** | 7 | **pixel difference** between the two photos 0.25 s apart, and between this second and the one before; **optical flow** (RAFT, at 256 pixels), which says how every pixel moves: average movement, strong movement (90th percentile), share of pixels moving; **camera motion** (the typical movement of the whole picture) and **things moving** (movement left after removing the camera's) | lots of local movement, the camera is still |
| **C. Objects and hands** | 13 | the **OWLv2** detector searches the photo for PVSG's object words and "hand", keeping boxes with confidence >= 0.2: number of objects, objects appearing or disappearing since the last second, people, best person confidence; hands, **hands touching an object** (a hand box overlapping an object box by more than 10% of the hand), hands touching a person, best hand-object overlap, change in touching hands, best hand confidence; best person-object overlap and its change | "hand touching object" = 1, a cup appears |
| **D. Cuts and position** | 5 | **shot cut**: how much the colour histogram jumps from the last second; **position**: how far into the video (0 to 1), in the first 3 s, in the last 3 s, video length | middle of the video, no cut |

The dataset name and camera type are **never** given, so the model cannot learn a shortcut per dataset. All 376 videos (234 + 80 + 62) were processed: about 4 hours on one free RTX 2080 Ti. Almost all of that is the OWLv2 detector.

## 3.5 Step 3: the model and its training

**The model** (`s8_frame_scorer/scorer.py`, about 0.3 million numbers):

1. squeezes each second's 540 numbers into 128;
2. four layers then mix each second with its neighbours, reaching further each time: 1, 2, 4 and 8 seconds away. In the end every second "sees" about 15 s on each side;
3. it outputs the three scores per second.

**Training** (`s8_frame_scorer/train.py`):

- it takes random 64-second pieces of the training videos, 64 pieces at a time;
- it compares its three scores with the answers and corrects itself. Seconds with a boundary are rare, so mistakes on them count more (up to 20 times);
- every 250 steps it scores the **dev80** videos. It stops when that score has not improved for 4 checks in a row, and keeps the best version;
- **two stages:**
  - `pvsg50`: the first 50% of the training videos (117), in a fixed order;
  - `pvsg100`: all 234.

  Each stage is trained from scratch, and each stage's model is saved.

| Stage | Training videos | dev80 score: boundary / short (pooled AP) |
|---|---|---|
| pvsg50 | 117 | 0.507 / 0.254 |
| pvsg100 | 234 | 0.504 / 0.213 |

## 3.6 Step 4: two "is it cheating?" checks

| Check | How it is built | What it should do |
|---|---|---|
| **shuffled labels** | the same training, but every training video gets the answers of **another** video (cut or padded to length). The inputs and answers no longer belong together | fall clearly below the real model. If it does not, something leaks or a shortcut exists |
| **position only** | the same training, but all inputs are set to 0 except "how far into the video", "first 3 s", "last 3 s" and video length | fall clearly below the real model. If not, the model only learned "things happen at the start and end" |

## 3.7 Step 5: the tests on dev80

**Test A, the score (AP, average precision).**

- Sort all seconds of all 80 videos by the model's score, highest first.
- AP is high when the real boundary seconds (target >= 0.5) come near the top. 1.0 is perfect.
- A model with no information scores the **share of boundary seconds**, called "uniform" in the tables.

Toy example, with 6 seconds sorted by score:

| Rank | Score | Real boundary? | Precision at this rank |
|---|---|---|---|
| 1 | 0.9 | yes | 1/1 = 1.00 |
| 2 | 0.8 | no | |
| 3 | 0.7 | yes | 2/3 = 0.67 |
| 4 | 0.4 | no | |
| 5 | 0.3 | no | |
| 6 | 0.1 | yes | 3/6 = 0.50 |

AP = average of the precision at each "yes" = (1.00 + 0.67 + 0.50) / 3 = **0.72**. With no information, AP would be about 3/6 = 0.50.

**The simple rule to beat: the change score.** No training: the score of a second is simply how much the CLIP picture changed from the second before and after. If the model cannot beat this, training is not worth it.

**Test B, the photos.** For every dev80 video, choose N photos (8, 16, 24 or 32) for the whole video, using **the agent's own photo planner** (`videoseek/harness/frames.py`), then measure:

| Measure | Meaning |
|---|---|
| **M1 coverage** | share of human relations with at least one photo inside (all / short ones) |
| **M2 bracketing** | median seconds from each human start/end to the nearest photo |
| **M3 best-case time overlap** | build each relation's span from its first to its last photo inside (exact photos, no padding), and count the share with tIoU >= 0.3 / 0.5 / 0.7. This is the best the agent could do if it named the relation in every photo where it is visible |
| **M4** | M3 for short relations (under 5 s) only |

**How the planner places 8 photos**, on the 60 s cup video (cup picked up at about 10 s, put down at about 20 s):

- **even:** 0, 8.6, 17.1, 25.7, 34.3, 42.9, 51.4, 60 s;
- **with scores** that peak at 9.5 and 19.5 s:
  1. half the photos evenly, ends included: 0, 20, 40, 60;
  2. two photos around each peak, 0.5 s before and after: 9 and 10, then 19 (20 is already there);
  3. the last photo fills the biggest gap: 50.

  Result: **0, 9, 10, 19, 20, 40, 50, 60 s**;
- **best-case time overlap** for "holding cup" (10-20 s):
  - even photos give only one photo inside (17.1 s), so no span can be built: 0;
  - score photos give 10 and 19 s inside: span 10-19, tIoU 9/10 = **0.9**.

## 3.8 Phase 0 results

**Test A, the scores on dev80** (AP; "model - change" with its 95% range):

| Group | Score | uniform | change | **model (pvsg100)** | shuffled | position only | model - change [95%] |
|---|---|---|---|---|---|---|---|
| all 80 | boundary | 0.318 | 0.492 | **0.502** | 0.366 | 0.379 | +0.011 [-0.033, +0.049] |
| all 80 | short | 0.128 | 0.187 | **0.212** | 0.166 | 0.178 | +0.025 [-0.010, +0.060] |
| all 80 | active | 0.817 | 0.814 | **0.889** | 0.825 | 0.858 | +0.075 [+0.031, +0.114] |
| Ego4D (20) | boundary | 0.230 | 0.361 | 0.400 | 0.294 | 0.319 | +0.039 [-0.018, +0.090] |
| EPIC (20) | boundary | 0.446 | 0.641 | 0.632 | 0.477 | 0.449 | -0.009 [-0.059, +0.038] |
| VidOR (40) | boundary | 0.321 | 0.473 | 0.426 | 0.339 | 0.336 | -0.047 [-0.098, +0.005] |
| EPIC (20) | short | 0.169 | 0.247 | 0.287 | 0.204 | 0.187 | +0.040 [-0.014, +0.088] |
| EPIC (20) | active | 0.783 | 0.736 | 0.887 | 0.824 | 0.848 | +0.152 [+0.082, +0.219] |
| clean 76 (no shared Ego4D recording) | boundary | 0.314 | 0.488 | 0.504 | 0.368 | 0.379 | +0.016 [-0.020, +0.055] |

**Test B, the photos, all 80 videos:**

| Photos | Method | M1 coverage, all | M1 coverage, short | M2 median s | M3 tIoU >= 0.3 | M3 >= 0.5 | M3 >= 0.7 | M4 short >= 0.3 | M4 short >= 0.5 |
|---|---|---|---|---|---|---|---|---|---|
| 8 | even | 60.0 | 23.1 | 2.14 | 35.6 | 33.5 | 28.8 | 2.3 | 2.3 |
| 8 | change | 52.7 | 23.3 | 2.40 | 33.5 | 30.1 | 23.4 | 4.9 | 3.5 |
| 8 | model | 52.2 | 22.3 | 2.67 | 33.4 | 30.7 | 24.5 | 5.2 | 3.1 |
| 16 | even | 71.6 | 37.5 | 1.00 | 48.3 | 45.0 | 37.6 | 6.4 | 6.2 |
| 16 | change | 68.9 | 39.6 | 0.86 | 45.5 | 41.4 | 35.4 | 13.4 | 10.9 |
| 16 | model | 68.5 | 40.0 | 1.00 | 45.9 | 40.9 | 34.8 | 12.8 | 9.3 |
| 16 | shuffled | 67.3 | 34.8 | 1.20 | 44.4 | 40.0 | 34.0 | 12.4 | 9.1 |
| 16 | position only | 69.7 | 36.1 | 1.20 | 44.9 | 41.2 | 34.8 | 7.2 | 5.6 |
| 24 | even | 79.9 | 53.4 | 0.62 | 55.1 | 50.8 | 42.2 | 11.8 | 9.9 |
| 24 | change | 76.8 | 52.6 | 0.51 | 55.0 | 50.2 | 42.2 | 19.8 | 15.9 |
| 24 | model | 76.3 | 53.6 | 0.56 | 54.6 | 48.9 | 41.7 | 21.0 | 15.1 |
| 32 | even | 83.6 | 62.1 | 0.44 | 62.0 | 57.3 | 47.4 | 19.6 | 16.9 |
| 32 | change | 82.4 | 61.2 | 0.40 | 61.0 | 56.2 | 48.4 | 27.6 | 22.3 |
| 32 | model | 82.1 | 62.3 | 0.40 | 60.2 | 55.5 | 47.6 | 28.0 | 22.3 |

**16 photos, per source:**

| Source | Method | M1 coverage | M3 >= 0.5 | M4 short >= 0.3 |
|---|---|---|---|---|
| VidOR (40) | even / change / model | 90.4 / 89.3 / 88.5 | 70.1 / 68.0 / 68.4 | 22.8 / 33.8 / 33.1 |
| EPIC (20) | even / change / model | 51.0 / 50.3 / 50.0 | 17.9 / 12.1 / 10.5 | 0.0 / 5.3 / 6.6 |
| Ego4D (20) | even / change / model | 69.5 / 63.0 / 63.0 | 41.9 / 38.8 / 38.0 | 0.0 / 5.7 / 1.6 |

## 3.9 What we concluded from Phase 0

1. **The model learns something real.**
   - Shuffled labels (0.366) and position-only (0.379) are clearly below the real model (0.502).
   - So it is not leaking, and it did not just learn "things happen at the start and end".
2. **But it is only as good as the simple change score** (0.502 against 0.492, range -0.033 to +0.049: a tie). The Phase 0 pass rule (beat the change score) is **not met**.
3. **More PVSG data did not help** (117 -> 234 videos: 0.507 -> 0.504). PVSG alone is too small. The real test is VidOR, about 27 times more videos.
4. **Photos around peaks help short relations a lot.** With either the rule or the model, the best-case time overlap for short relations roughly doubles: 6.4% -> 13% at 16 photos, 11.8% -> 20% at 24.
5. **But they cost long relations a little.** Fewer photos are left to spread evenly: all relations 45.0% -> 41% at 16 photos. The share of photos kept for even spreading (now half) can be tuned.
6. **EPIC (kitchen, head camera) is the hardest:** 17.9% best-case overlap even with even photos, against 70% for VidOR.
7. **The change score already works as well as the model.** That is good news for Aditi's S7 (photos at action peaks), which works the same way without training.

# Part 4. The input-group experiment

## 4.1 What it is

The model gets four groups of inputs (A picture, B motion, C objects and hands, D cuts and position; see 3.4). The experiment asks: **which groups does it actually need?**

It is done by **taking one group away at a time**, like removing one ingredient from a recipe and tasting the result:

- if the model is **not worse** without a group, that group is not helping, and we can stop paying for it;
- if it **is worse**, that group carries the signal.

## 4.2 How it was done

Four more models were trained, each **exactly like the pvsg100 model** except for one missing group:

- same 234 training videos;
- same settings and same starting seed;
- same stopping rule on dev80.

The missing group's numbers are simply left out of the inputs. They ran on the CPU, limited to 8 cores so other people's jobs were not slowed:

```
for v in drop_A drop_B drop_C drop_D; do
  python s8_frame_scorer/train.py --frozen $W/splits/frozen.json --labels $W/labels.jsonl --features $W/features \
    --out $W/models_phase0 --stages pvsg:100 --variant $v --device cpu
done
```

Then all five models (full + the four) were tested on dev80 with `evaluate.py`, exactly as in 3.7.

## 4.3 Results

**Scores (AP) on dev80:**

| Model | boundary | short | active | boundary - change [95%] | short - change [95%] |
|---|---|---|---|---|---|
| change score (rule) | 0.492 | 0.187 | 0.814 | - | - |
| **full** (A + B + C + D) | 0.502 | 0.212 | 0.889 | +0.011 [-0.033, +0.049] | +0.025 [-0.010, +0.060] |
| without A (picture) | 0.508 | 0.220 | 0.868 | +0.016 [-0.026, +0.052] | +0.033 [+0.006, +0.061] |
| without B (motion) | 0.513 | 0.210 | 0.898 | +0.021 [-0.018, +0.059] | +0.023 [-0.005, +0.049] |
| **without C (objects and hands)** | **0.519** | **0.223** | **0.901** | +0.027 [-0.012, +0.067] | +0.036 [+0.005, +0.069] |
| without D (cuts and position) | 0.476 | 0.218 | 0.895 | -0.016 [-0.052, +0.024] | +0.031 [-0.000, +0.060] |

**Photos (16 per video) on dev80:**

| Model | M1 coverage, all | M1 coverage, short | M3 >= 0.3 | M3 >= 0.5 | M3 >= 0.7 | M4 short >= 0.3 | M4 short >= 0.5 |
|---|---|---|---|---|---|---|---|
| even photos | 71.6 | 37.5 | 48.3 | 45.0 | 37.6 | 6.4 | 6.2 |
| change score | 68.9 | 39.6 | 45.5 | 41.4 | 35.4 | 13.4 | 10.9 |
| full | 68.5 | 40.0 | 45.9 | 40.9 | 34.8 | 12.8 | 9.3 |
| without A | 69.5 | 41.9 | 44.6 | 40.3 | 33.8 | 13.4 | 9.5 |
| without B | 68.9 | 40.6 | 44.9 | 40.9 | 34.4 | 12.4 | 8.9 |
| **without C** | 68.9 | 40.2 | **46.3** | **42.1** | 34.8 | **14.2** | **11.8** |
| without D | 68.7 | 39.2 | 45.3 | 41.5 | 35.2 | 14.0 | 12.0 |

## 4.4 What we concluded

1. **Objects and hands (C) do not help.** Without them the model is even slightly better: boundary 0.519 instead of 0.502, and the best short-action photos. C is also by far the slowest group to compute (the OWLv2 detector took most of the 4 hours).
2. **Cuts and position (D) help the most for boundaries**: without them, boundary falls to 0.476.
3. **Picture (A) and motion (B):** removing either changes little.
4. **All differences are small**: most 95% ranges include 0. With only 234 training videos, the model cannot make full use of 540 numbers. VidOR will show more.
5. **Decision:** the VidOR, VidVRD and SVG2test inputs are computed **without objects and hands** (groups A, B and D). That makes the biggest GPU job several times faster. If VidOR shows the model needs more, OWLv2 can be added later for a subset. The PVSG inputs from Phase 0 are reused, not computed again.

# Part 5. What runs next

## 5.1 Version 5 (Aditi)

One run of version 5 with a **6-photo overview** on dev80, against v5_base. This tests whether the 8-photo overview caused the fewer skims (Part 2.6).

## 5.2 S8 (us, on research2, on the free GPUs)

One queue, in order. Each step stops the queue if something looks wrong:

| Step | What | Where | Time |
|---|---|---|---|
| 1 | the **final split** of all datasets: PVSG, VidOR (7,835 videos), VidVRD (1,000), EPIC (labels only), SVG2test (100) | CPU | seconds |
| 2 | **check the numbers**, then stop if they are wrong: PVSG 234 / 80 / 62; VidVRD 700 / 100 / 200; VidOR tuning 300 with fixed 40, test about 830 with fixed 200 | CPU | seconds |
| 3 | **near-duplicate check**, with CLIP photos compared across roles; stop if fewer than 8,000 videos were read | 1 free GPU | about 30 min |
| 4 | **freeze** the split, then the **labels** in seconds | CPU | minutes |
| 5 | **inputs** for VidOR, VidVRD and SVG2test **without objects and hands**, one part per free GPU; PVSG reused from Phase 0 | the free GPUs | several hours |
| 6 | **staged training**, all from VidOR onwards: VidOR 50%, VidOR 100%, + PVSG 50%, 100%, + VidVRD 50%, 100%. Each stage learns from all data so far, mixed evenly, and is saved | 1 GPU | about 1 h |
| 7 | the two cheating checks (shuffled, position only) on the last stage | 1 GPU | about 20 min |
| 8 | **tests** of every stage on the tuning videos (dev80, VidOR 300, VidVRD 100) | 1 GPU | about 20 min |

The commands are in the message that came with this document. What to send back:

- `s8_out/models/stages.md` (the learning curve: does more data help?);
- `s8_out/eval_tune/eval.md` (does it beat the change score now?).

# Part 6. Words used

| Word | Meaning |
|---|---|
| **dev80** | the 80 tuning videos used for every decision (40 VidOR, 20 EPIC, 20 Ego4D) |
| **look** | one overview, skim or focus: a planner call + a VLM call (+ the secretary in version 1) |
| **planner** | the model call that decides the next tool and window |
| **VLM** | the vision model that sees the photos and describes them |
| **secretary** | version 1's hidden extra call after every look; the agent never read its output |
| **tIoU** | time overlap / time covered by either span |
| **lenient / strict** | the same meaning accepted by a judge model / the exact PVSG word needed |
| **precision / recall / F1** | share of written relations that are right / share of human relations found / both combined |
| **flips** | human relations that became right / became wrong between two runs |
| **95% range** | the likely size of the real difference; real only if the whole range is on one side of 0 |
| **luck level** | how much the same agent changes when run twice (ref2 vs ref) |
| **frame scorer (S8)** | the small trained model that gives every second a boundary / short / active score |
| **features / inputs** | the numbers computed for every second (groups A-D) |
| **labels / answers** | the per-second targets made from the human labels |
| **AP** | average precision: how near the top the real boundary seconds come when all seconds are sorted by score |
| **change score** | the simple rule: how much the picture changed; no training |
| **shuffled / position only** | the two cheating checks |
| **stage** | one step of training (for example "VidOR 50%"), with its own saved model |
| **frozen split** | the list of which video does what, fixed with a fingerprint before any tuning |
| **M1-M4** | the photo tests: coverage, bracketing, best-case time overlap, the same for short relations |
