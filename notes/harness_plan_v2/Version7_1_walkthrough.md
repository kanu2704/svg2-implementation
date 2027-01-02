---
title: "Version 7.1, step by step: one video from start to finish"
subtitle: "2 Jan 2027. Version 7.1 = version 7 + labelled peaks + exact timestamps + an agentic grader (patch 0011, switches --v7 --v7_1). Not yet run on real videos: this walkthrough runs the real version 7.1 code on video 1155, with the frames answered from the true labels."
---

# 1. What the system produces (the same as version 7)

A **scene graph**: a list of relations (subject, predicate, object) with the **times** when each is true, for example *child caressing dog, 6.2-8.8 s, 15.6-19.8 s, ...*. A relation counts as right when its words match a true relation and the times overlap enough: **tIoU** (shared time divided by total time) of at least **0.5**.

There are two kinds of relation:

- **States** are long and constant (dog lying on floor);
- **Actions** are things done, often short and repeated (caressing, shaking hand with).

# 2. The four players

| Player | What it is | What it does |
|---|---|---|
| **The video** | 86.6 s, a boy and a dog, still camera | - |
| **The code** | an ordinary program, no judgement | measures the change (change map), keeps the **notebook**, **labels the peaks**, counts the **budget**, checks every choice against the limits (**guardrail**), builds the final graph |
| **The agent** | the vision-language model | looks at frames, reports what is in every frame, proposes the next move |
| **The grader** *(new)* | the same model in a second call, with a different job | reviews the agent's proposal and decides how the remaining frames are spent: which windows, which **exact times**, look again or answer |

**The notebook** keeps one mark per relation per frame: ✓ seen, ✗ not there (both visible), ? unclear. From the marks it knows each piece's status:

| Status | Meaning |
|---|---|
| **confirmed** | seen in 2+ frames, and a "not there" frame within 2 s on both sides |
| **start/end rough** | the nearest "not there" frame on one side is more than 2 s away |
| **seen once** | an action seen in one frame only |

**New in 7.1, the peak labels** (code, before every look):

| Label | Meaning |
|---|---|
| **SPLIT-CHECK** | inside a gap of more than 3 s between two sightings of the same action, nothing checked between: did it stop and start again? |
| **FLANKING** | just outside (within 4 s) an open start or end of an action: the real start or end is probably here |
| **UNEXPLAINED** | no frame within 2 s: a short action may be hiding here |
| **CHECKED** | a frame is already within 2 s |

# 3. The whole pipeline at a glance

```
 1. CODE    change signal -> change map (peaks, quiet stretches, cuts)        [no call]
 2. CODE    backbone frames, empty notebook, budget                           [no call]
 3. AGENT   look 1: sees backbone frames + change map + budget;               [1 call]
            reports every frame, registers entities, proposes next move
 ┌> 4. CODE    update the notebook (version 7 rules); LABEL every peak        [no call]
 │  5. GRADER  sees proposal + labelled map + notebook + budget               [1 call]
 │             + frames already seen; decides windows, exact times,
 │             look or answer  (no call if the agent answers and no
 │             flanking, split-check or strong unexplained peak is left)
 │  6. CODE    guardrail: inside the video, >= 0.25 s from used frames,       [no call]
 │             within the budget
 │  7. AGENT   look n: sees those frames + labelled map + notebook + budget;  [1 call]
 │             reports every frame, proposes next move
 └─ repeat 4-7 until the grader (or the agent) answers or the budget is spent
 8. CODE    build the scene graph from the notebook (version 7 rules)         [no call]
```

# 4. The walkthrough: video 1155

**What is real and what is simulated.** The change map, the budget and the frame times of look 1 are from Aditi's real run. The notebook, the peak labels, the spans and the scores are computed by the **real version 7.1 code**. What the agent "sees" in each frame comes from the **true labels** (a perfect agent), and the grader's choices are written by hand following its instructions. So this shows **how the mechanism works**; only a real run shows how well the model does.

**The true answer** (6 relations, 9 short action pieces):

| True relation | True time (s) |
|---|---|
| dog lying on floor | 0-86.6 |
| child sitting on floor | 0-86.6 |
| sofa on floor | 0-86.6 |
| child shaking hand with dog | 1.8-4.2, 21.6-25.0, 60.0-62.8 |
| child caressing dog | 6.2-8.8, 15.6-19.8, 25.4-29.0, 43.0-46.0, 78.0-81.0 |
| child touching dog | 35.6-38.4 |

![Video 1155 under version 7.1. Top: the real change map. Then the frames of each look. Blue: the true actions. Orange bars: what version 7.1 writes at the end.](v7_figs/fig_v71_1155.png){width=100%}

## Step 1. Code: the change map (real, no model call)

```
strong peaks (s): 1 9 20 25 29 43 46 54 57 78 81 85      weak peaks (s): 5 15
quiet stretches:  30-41 s, 67-76 s
```

## Step 2. Code: the start (real)

- **Backbone frames** (evenly spread, both ends): 0, 7.8, 15.8, 23.6, 31.4, 39.2, 47.2, 55.0, 62.8, 70.6, 78.6, 86.4 s.
- **Budget:** 4 looks and **51 frames** (16 + 0.4 x 86.6); at most 32 frames and 6 windows per call.
- **Notebook:** empty.

## Step 3. Agent: look 1 (overview, 12 frames, 1 call)

It registers E1 = child (blond boy), E2 = dog (large white dog), E4 = floor (beige carpet), and reports every frame. The ✓ frames:

- caressing at **7.8**, **15.8**, **78.6** s;
- shaking hand with at **23.6** and **62.8** s;
- the dog lying on the floor in every frame; the boy sitting on the floor in every frame except **78.6** (he is leaning over the dog).

## Step 4. Code: the notebook and the peak labels after look 1

**Notebook:**

| ID | Relation | Seen in frames | Status | Span (rules) |
|---|---|---|---|---|
| R1 | dog lying on floor | all 12 | confirmed | 0-86.6 |
| R2 | child sitting on floor | 0 ... 70.6, and 86.4 | **start/end rough** (the break near 78.6 is 8 s wide) | 0-74.6, 82.5-86.6 |
| R3 | child caressing dog | 7.8 / 15.8 / 78.6 | **seen once** (three separate times) | 3.9-15.7, 7.9-19.7, 74.6-82.5 |
| R4 | child shaking hand with dog | 23.6 / 62.8 | **seen once** (twice) | 19.7-27.5, 58.9-66.7 |

**Open:** R2 (rough), R3 at 7.8, 15.8 and 78.6, R4 at 23.6 and 62.8. If the video stopped here: caressing tIoU 0.29, shaking hand 0.34, both wrong.

**Peak labels** (this is new in 7.1; version 7 showed only the list of times):

| Peak | Label | Why |
|---|---|---|
| 5 s (weak) | **FLANKING** | before the start of caressing at 7.8 s, nothing checked between |
| 9 s, 15 s | **SPLIT-CHECK** | caressing seen at 7.8 and 15.8 s with nothing checked between: one long caress, or two? |
| 20 s | **FLANKING** | before shaking hand at 23.6 s |
| 25 s | **FLANKING** | after shaking hand at 23.6 s |
| 29 s, 43 s | **UNEXPLAINED** | no frame within 2 s |
| 78 s, 81 s | **FLANKING** | before and after caressing at 78.6 s |
| 1, 46, 54, 57, 85 s | CHECKED | a backbone frame is within 2 s |

## Step 5. Agent: its proposal

The agent proposes its next move. For example, what version 7 really proposed here: three windows, 18-25.5, 60-65.5 and 75-84 s, evenly spread.

## Step 6. Grader: look 2 is decided (1 call)

The grader sees that proposal, the labels, the notebook, the budget (3 looks, 39 frames left), and the frames already seen nearest to the proposal and the useful peaks. It reasons:

> "Five flanking and two split-check peaks sit on open actions. This is a busy video, so spend now. Keep the agent's windows but move their frames next to the expected edges; add the caressing split-check at 5-15 s, which the agent did not propose. Leave the unexplained peaks at 29 and 43 s for the next look."

| Window | Exact times (s) | Serves | Question |
|---|---|---|---|
| A | 5.0, 6.0, 6.8, 9.0, 10.5, 12.0, 14.0, 15.2 | P5 FLANKING, P9 and P15 SPLIT-CHECK (caressing at 7.8 and 15.8) | one caress or two? where does each start and end? |
| B | 20.5, 21.3, 22.0, 24.6, 25.3, 26.0 | P20 and P25 FLANKING (shaking hand at 23.6) | when does the paw shake start and stop? |
| C | 59.2, 60.2, 61.2, 63.4, 64.2 | open shaking hand at 62.8 (no peak) | when does it start and stop? |
| D | 77.2, 77.8, 78.2, 80.6, 81.2, 81.8 | P78 and P81 FLANKING (caressing at 78.6) | when does the caress start and stop? |

**25 frames**, dense around the expected edges, none in the middle of long stretches. 14 frames stay for later.

## Step 7. Code: guardrail

All 25 times are inside the video and at least 0.25 s from the 12 frames already used (the closest is 78.2 s, 0.4 s from 78.6 s). 25 is within 32 per call and the 39 left. Nothing is changed.

## Step 8. Agent: look 2 (25 frames, 1 call), then code updates the notebook

**Notebook after look 2:**

| ID | Relation | Seen in frames | Status | Span |
|---|---|---|---|---|
| R2 | child sitting on floor | ... 77.8 ✓, 78.2-80.6 ✗, 81.2 ✓ ... | confirmed, with a break | 0-78.0, 80.9-86.6 |
| R3 | child caressing dog | 6.8-7.8 | **confirmed** | 6.4-8.4 |
| | | 15.8 | **seen once** | 15.5-18.2 |
| | | 26.0 | **seen once** (new: the frame at 26 s caught the next caress) | 25.7-28.7 |
| | | 78.2-80.6 | **confirmed** | 78.0-80.9 |
| R4 | child shaking hand with dog | 22.0-24.6 | **confirmed** | 21.7-25.0 |
| | | 60.2-62.8 | **confirmed** | 59.7-63.1 |

The split-check answered its question: frames at 9.0-15.2 s show **no** caressing, so 7.8 and 15.8 s are two separate caresses.

**Open:** caressing at 15.8 (seen once) and 26.0 (seen once).

**Peak labels now:** 29 s **FLANKING** (after the caress seen at 26.0 s), 43 s **UNEXPLAINED**, everything else CHECKED.

## Step 9. Grader: look 3 is decided (1 call)

> "Two open caresses and one unexplained peak. 14 frames left: spend them on the two open ends and the blind spot at 43 s."

| Window | Exact times (s) | Serves |
|---|---|---|
| A | 16.6, 17.6, 18.6, 19.6 | the end of the caress seen at 15.8 s |
| B | 26.5, 27.5, 28.5, 29.5 | P29 FLANKING, the end of the caress seen at 26.0 s |
| C | 42.0, 43.0, 44.0, 45.0, 46.0 | P43 UNEXPLAINED |

**13 frames.** 1 frame stays.

## Step 10. Agent: look 3 (13 frames, 1 call), then code updates the notebook

| ID | Relation | Pieces (all confirmed) | Span |
|---|---|---|---|
| R3 | child caressing dog | 6.8-7.8, 15.8-19.6, 26.0-28.5, **43.0-46.0** (new, found at the unexplained peak), 78.2-80.6 | 6.4-8.4, 15.5-20.1, 25.7-29.0, 42.5-46.6, 78.0-80.9 |
| R4 | child shaking hand with dog | 22.0-24.6, 60.2-62.8 | 21.7-25.0, 59.7-63.1 |

**Open: nothing. Peak labels: all 14 CHECKED.**

## Step 11. The stop

The agent answers. Nothing is open and no flanking, split-check or unexplained peak is left, so there is **nothing to grade and no grader call is made**. The run ends after 3 looks, **50 of 51 frames**, **5 model calls** (look 1, grader, look 2, grader, look 3).

## Step 12. Code: the scene graph and its score

| True relation | Written by version 7.1 | tIoU | Right? |
|---|---|---|---|
| dog lying on floor | 0-86.6 | 1.00 | yes |
| child sitting on floor | 0-78.0, 80.9-86.6 | 0.97 | yes |
| child caressing dog (5 pieces) | 6.4-8.4, 15.5-20.1, 25.7-29.0, 42.5-46.6, 78.0-80.9 | **0.87** | yes |
| child shaking hand with dog (3 pieces) | 21.7-25.0, 59.7-63.1 (the piece at 1.8-4.2 is missing) | 0.66 | yes |
| child touching dog (35.6-38.4) | not found | - | no |
| sofa on floor | not found | - | no |

**4 of 6 right**, caressing with a tight span (0.87).

# 5. Two blind spots this example shows

1. **"Checked" can hide a short action.** The peak at **1 s** is labelled CHECKED because the backbone frame at 0 s is within 2 s. But the paw shake at **1.8-4.2 s** happens *after* that frame, so nobody looks and it is missed. A better rule: a peak is checked only if there is a frame within about 1 s **on both sides** of it.
2. **Quiet stretches hide quiet actions.** The touching at **35.6-38.4 s** sits inside the quiet stretch 30-41 s: no peak, no open item, so neither the agent nor the grader looks there. This is what "quiet stretches where people are close" in the grader's instructions is for; a real model may or may not use it.

# 6. Version 7 (real run) and version 7.1 (this simulation) on video 1155

| | Version 7 (real) | Version 7.1 (simulated) |
|---|---|---|
| looks | 4 | 3 |
| frames | 51 | 50 |
| model calls | 4 | 5 |
| caressing | found as "hugging", tIoU 0.72; the piece at 43-46 only seen once | all 5 pieces confirmed, tIoU 0.87 |
| shaking hand | found as "holding" (3 pieces), tIoU 0.75 | 2 pieces, tIoU 0.66 |
| right | 4 of 6 | 4 of 6 |

The two are not directly comparable: the real version 7 agent used its own words and made its own mistakes, while this simulation assumes a perfect agent. What the simulation shows is the **mechanism**: the labels sent frames to the right places (every window of looks 2 and 3 served a labelled peak or an open item), no frame was spent on a checked stretch, the split-check resolved "one caress or two", and the unexplained peak at 43 s found a caress that version 7 only saw once.

# 7. Who does what

| Code | Agent | Grader |
|---|---|---|
| change map; peak labels; notebook; spans; guardrail; final graph | reports every frame; proposes windows with exact times and what each serves | decides windows, exact times, look or answer; can order one more look when useful peaks are left |

# 8. How to run it

```bash
git checkout claude/harness-v5 && git pull
bash scripts/run_harness_v5.sh setup7                             # tests, no API calls
bash scripts/run_harness_v5.sh v71 compare71 report71 publish71   # 40 videos: run, compare with V7 / V5 / V1, push the results
bash scripts/run_harness_v5.sh v71_nograder                       # ablation: 7.1 without the grader
```

Each video's `steps.md` then shows, for every look: the labelled change map the agent saw, the grader's decision (the frames it saw, its reasons, the windows and times it chose), what was seen in each frame, and the notebook after the look.

# 9. Words used

| Word | Meaning |
|---|---|
| Change map | where the picture changes (peaks) and where it is quiet; computed without a model |
| Peak label | split-check, flanking, unexplained or checked: why a peak matters, given the notebook |
| Notebook | one mark (✓, ✗, ?) per relation per frame, and the status of each piece |
| Grader | a second model call before each look that decides how the remaining frames are spent |
| Exact timestamps | the frame times the grader (or agent) picks, instead of evenly spread frames |
| Guardrail | code that keeps times inside the video, 0.25 s apart from used frames, and within the budget |
| tIoU | shared time divided by total time; 0.5 or more counts as right |
