---
title: "Version 7, step by step: one video from start to finish"
subtitle: "1 Jan 2027. Built as patch 0008 for Aditi's repo (switch --v7); not run on real videos yet. This document follows one real video through the whole version 7 pipeline, in order. Every word is explained the first time it appears."
---

# 1. What the system has to produce

The system watches a video and writes a **scene graph**: a list of **relations**. Each relation has four parts:

| Part | Example |
|---|---|
| **subject** (who or what does it) | child |
| **predicate** (what the relation is) | caressing |
| **object** (to whom or what) | dog |
| **time spans** (when it is true) | 6.2-8.8 s, 15.6-19.8 s, 25.4-29.0 s, 43.0-46.0 s, 78.0-81.0 s |

There are two kinds of relation:

- **States** are long and constant: *dog lying on floor*, *child sitting on floor*, *pillow on sofa*. They often last the whole video.
- **Actions** are things someone does: *caressing*, *shaking hand with*, *opening*, *holding*. They are often **short** (a few seconds) and often **repeated**.

**How an answer is scored.** A predicted relation counts as right when its three words match a true relation and its time overlaps the true time well enough. The overlap is measured by **tIoU**: the time both share, divided by the total time either covers. It must be at least **0.5**.

- true 6.2-8.8 s, predicted 6.5-8.9 s: shared 2.3 s, total 2.7 s, tIoU 0.85: **right**;
- true 6.2-8.8 s, predicted 19.2-19.2 s (a single moment): no length: **cannot count**.

**Why this is hard.** A video has thousands of frames (pictures). The model can only look at a few at a time, and every look is a paid call. So the whole game is: **which frames do we show, and when?**

# 2. The three players

**1. The video.**

**2. The agent.** A **vision-language model (VLM)**: a model that takes pictures and text in, and writes text out. In version 7 the same model **looks at the frames and decides what to look at next**.

**3. The code.** An ordinary program. It **measures** and **keeps track**, but never makes a judgement. It keeps three things for the agent:

| What the code keeps | What it is | Example |
|---|---|---|
| **Change map** | where in the video the picture changes a lot (**peaks**) and where it stays the same (**quiet stretches**) | "peaks at 2.0, 4.2, 6.2 ... s; camera does not move" |
| **Notebook** | a list of everything the agent has claimed so far, each with a **status** | "child caressing dog: seen once at 7.9 s" |
| **Budget** | how many looks and frames are left for this video | "2 looks and 52 frames left" |

The notebook uses four statuses:

| Status | Meaning |
|---|---|
| **confirmed** | seen in two or more frames, with a start and an end |
| **seen once** | seen in one frame only: we do not know when it starts or ends |
| **gap** | a state that was seen, then not seen, then seen again |
| **accepted** | the agent decided to close it without looking again, and wrote why |

The agent can do four things:

| Action | What happens |
|---|---|
| **overview** | the first look, at frames spread over the whole video |
| **look** | the agent picks one or more **windows** (time ranges, for example 35-39 s), how many frames each window gets, and a question for each. All windows are checked **in one call** |
| **accept** | close a notebook item without looking again (with a reason) |
| **answer** | stop; the code builds the scene graph from the notebook |

A **long window with few frames** is a quick scan; a **short window with many frames** is a close look. The agent chooses which it needs.

# 3. The whole pipeline at a glance

![The version 7 pipeline. Grey boxes are code (no judgement); blue boxes are the agent.](v7_figs/fig_pipeline.png){width=88%}

In words:

1. The **code** measures the change in the video and makes the **change map**. No model call.
2. The **code** picks evenly spread **backbone** frames, opens an empty notebook and sets the budget.
3. **Look 1 (overview):** the agent sees the backbone frames and the change map. It writes who is in the video, what never changes, anything it saw once, and its **plan** for the next look.
4. The **code** writes those claims into the notebook and takes the frames used off the budget.
5. **Look 2, 3, ...:** the agent looks at the windows **it** chose. It sees those frames, the change map, the notebook and the budget. It writes what it found (with start and end times) and its next move. The code updates the notebook. **Steps 4 and 5 repeat** until the agent answers or the budget runs out.
6. The **code** turns the notebook into the final scene graph.
7. The scene graph comes out and is scored.

**The key idea:** every **choice** (where to look, how closely, what to ask, when to stop) is made by the agent. The code only gives it the information to choose well.

# 4. The walkthrough: video 1155

**The video:** 86.6 s, a living room, a still camera. A blond boy plays with a large white dog lying on the carpet: he caresses it, shakes its paw, touches it, leans over it.

**The true answer** (from the dataset) has 6 relations:

| True relation | True time (s) |
|---|---|
| dog lying on floor | 0-86.6 |
| child sitting on floor | 0-86.6 |
| sofa on floor | 0-86.6 |
| child shaking hand with dog | 1.8-4.2, 21.6-25.0, 60.0-62.8 |
| child caressing dog | 6.2-8.8, 15.6-19.8, 25.4-29.0, 43.0-46.0, 78.0-81.0 |
| child touching dog | 35.6-38.4 |

So there are **9 short action pieces** (3 + 5 + 1), each 2 to 4 s long.

**Important:** version 7 is not built. What follows is what we **expect** if each step works as designed. The change signal below is **illustrative** (the real one is in the S8 score files on the server); the frame times and the arithmetic are exact.

![Top: an illustrative change signal for video 1155, with the windows the agent will choose in look 2 (orange) and look 3 (green). Bottom: the 12 backbone frames of look 1, and the true actions.](v7_figs/fig_walk_timeline.png){width=100%}

## Step 1. The code measures the change (no model call)

**What goes in:** the video.

**What happens:** the code takes about 3 frames per second and compares each frame with the one before it. A big difference means something moved, appeared or left. This gives a number for every moment: the **change signal** (the blue line in the figure). Where the line jumps is a **peak**; where it stays low is a **quiet stretch**. (How the difference is measured can vary: pixel difference, the distance between CLIP picture vectors, or motion. We already compute these in S8.)

**What comes out:** the **change map**:

```
CHANGE MAP
strong peaks (s): 2.0 4.2 6.2 9.0 15.8 20.0 22.0 25.2 29.0 35.8 38.5 43.0 46.0 60.2 62.8 78.2 81.0
quiet stretches:  46.5-59.8 s, 63.2-77.8 s
camera motion:    none (the camera does not move)
```

**Why this step exists:** frames spread evenly can fall on either side of a short action and miss it. At 31.5 s and at 39.4 s the boy is just sitting next to the dog, but between those two frames, from 35.6 to 38.4 s, he touches it, and no evenly spread frame falls inside. The change map shows two peaks there (35.8 and 38.5 s): **something happens in between**, even though the frames on either side look the same. Today, V5 never finds 94% of the short actions in dev80; this is the step that points at them.

**Next:** the code prepares the first look.

## Step 2. The code prepares the start

**Backbone frames.** 12 frames spread evenly over the video, both ends included, about one every 7.9 s:

0, 7.9, 15.7, 23.6, 31.5, 39.4, 47.2, 55.1, 63.0, 70.9, 78.7, 86.6 s.

**Why evenly:** so no part of the video is completely unseen, and so long states (the dog lying on the floor) are seen all the way through.

**Notebook:** empty.

**Budget:** 3 looks and 64 frames for this video. We set the budget before running, and every method we compare gets the same one.

**Next:** the agent's first look.

## Step 3. Look 1 (overview): the agent looks

**What the agent receives:**

1. the task: "find every relation, with its times";
2. the 12 backbone frames, each labelled with its time;
3. the change map;
4. the budget;
5. the format its reply must follow.

**What it writes back:**

- **Who is there, with fixed IDs:** E1 = child (blond boy, dark blue t-shirt), E2 = dog (large, white), E3 = sofa, E4 = floor (beige carpet). Every later look uses these IDs, so the names never get mixed up ("man in brown" against "adult" was a real bug in version 6).
- **What it sees in each frame (states):** in all 12 frames, the dog is lying on the floor and the boy is next to the dog. The boy is sitting on the floor in 11 frames; at 78.7 s he is leaning over the dog instead.
- **Actions seen once:** the boy caressing the dog at 7.9, 15.7 and 78.7 s; the boy shaking the dog's paw at 23.6 s. Each was seen in one frame only.
- **Its plan:**

> "The camera does not move, so the peaks are real movements of the boy or the dog. The floor and sofa never change, so those are settled. The boy touches the dog in many different ways, and I saw some of them only once each. I will look closely around the strongest groups of peaks, which also contain those single sightings."

**Next:** the code writes this into the notebook.

## Step 4. The code writes it into the notebook

**The notebook after look 1:**

| ID | Claim | Status | Time (s) |
|---|---|---|---|
| R1 | dog lying on floor | confirmed | all 12 frames (0-86.6) |
| R2 | child sitting on floor | **gap** | 11 of 12 frames; not at 78.7 |
| R3 | child next to dog | confirmed | all 12 frames (0-86.6) |
| R4 | child caressing dog | **seen once** (three times) | 7.9; 15.7; 78.7 |
| R5 | child shaking hand with dog | **seen once** | 23.6 |

**Still open:** R2's gap, R4's three single sightings, R5, and all 17 peaks (none checked closely yet).

**Budget:** 2 looks and 52 frames left (12 used).

**Next:** the agent plans look 2.

## Step 5. Look 2: the agent looks where it chose

**The agent's choice.** With 2 looks and 52 frames left, it picks 5 windows for one call:

| Window (s) | Frames | Why |
|---|---|---|
| 1.0-9.5 | 8 | 4 peaks (2.0, 4.2, 6.2, 9.0) and the caressing sighting at 7.9 |
| 15.0-25.0 | 8 | 3 peaks (15.8, 20.0, 22.0), the caressing sighting at 15.7 and the paw shake at 23.6 |
| 25.0-29.5 | 6 | 2 peaks (25.2, 29.0) |
| 35.0-39.0 | 6 | 2 peaks (35.8, 38.5) |
| 77.5-81.5 | 6 | 2 peaks (78.2, 81.0), the caressing sighting at 78.7 and the sitting gap |

Each window gets its own question, for example *"When does E1 start and stop caressing E2?"*.

**What it sees:** 34 frames in one call (inside a window the frames are spread evenly; for example 35.0, 35.8, 36.6, 37.4, 38.2, 39.0 s), plus the change map, the notebook and the budget.

**What it writes back** (each action with the first and last frame where it is seen):

| Found | First-last frame seen (s) |
|---|---|
| child shaking hand with dog | 2.2-3.4 |
| child caressing dog | 7.1-8.3 |
| child caressing dog | 16.4-19.3 |
| child shaking hand with dog | 22.1-25.0 |
| child caressing dog | 25.9-28.6 |
| child touching dog | 35.8-38.2 |
| child caressing dog (leaning over it) | 78.3-80.7; the boy stops sitting while he does this |

**The notebook after look 2:**

| ID | Claim | Status | Time (s) |
|---|---|---|---|
| R1 | dog lying on floor | confirmed | 0-86.6 |
| R2 | child sitting on floor | confirmed, with a break | stops while he leans over the dog (78.3-80.7) |
| R3 | child next to dog | confirmed | 0-86.6 |
| R4 | child caressing dog | confirmed | 4 pieces (7.1-8.3, 16.4-19.3, 25.9-28.6, 78.3-80.7) |
| R5 | child shaking hand with dog | confirmed | 2 pieces (2.2-3.4, 22.1-25.0) |
| R6 | child touching dog | confirmed (new) | 35.8-38.2 |

**Still open:** 4 peaks not yet checked: 43.0, 46.0, 60.2, 62.8. (The backbone frames near them, at 39.4, 47.2, 55.1 and 63.0 s, showed nothing, so whatever happens there is short.)

**Budget:** 1 look and 18 frames left (34 used).

**Next:** because something is still open and budget is left, the loop goes round again (Step 4, then Step 5).

## Step 5 again. Look 3

**The agent's reasoning:**

> "One look and 18 frames left. Two groups of unchecked peaks remain, 43-46 s and 60-63 s, both on the boy and the dog. I will check both in one look: 8 frames for 41.5-47.5 s and 6 frames for 59.0-64.0 s."

**What it writes back:**

| Found | First-last frame seen (s) |
|---|---|
| child caressing dog | 43.2-45.8 |
| child shaking hand with dog | 60.0-62.0 |

**The notebook after look 3:** R4 now has 5 pieces, R5 has 3 pieces. **Nothing is open.**

**Budget:** 0 looks left (14 frames used; 60 in total).

**The agent's decision:** *"Nothing is open on the boy and the dog, and the states are confirmed. Answer."*

**Next:** the code builds the scene graph.

## Step 6. The code turns the notebook into the scene graph

The code uses three fixed rules. They are **limits**, not choices:

**Rule 1: an action's span.** It runs from half-way between the last frame **without** the action and the first frame **with** it, to half-way between the last frame with it and the next frame without it. Example, touching: it is not seen in the frame at 35.0 s, it is seen from 35.8 to 38.2 s, and it is not seen at 39.0 s. So its span is (35.0 + 35.8) / 2 = **35.4** s to (38.2 + 39.0) / 2 = **38.6** s. For actions, each side reaches at most **3 s** beyond the nearest frame where the action is seen, so a far-away neighbouring frame cannot make a span very long.

**Rule 2: a state's span.** A state seen in two neighbouring frames, with no look reporting a break between them, is joined across the gap. "Dog lying on floor" is seen in every backbone frame and no look reports a break, so its span is the whole video, **0-86.6 s**. "Child sitting on floor" has a reported break while he leans over the dog, so it becomes **0-77.9 and 81.1-86.6 s**.

**Rule 3: a single sighting is never thrown away.** If something was seen only once and never checked, it still becomes a short span using Rule 1 with its neighbouring frames. Example: had look 2 not checked the paw shake, it would have been seen only at 23.6 s, with neighbouring frames at 15.7 and 31.5 s. Half-way would give 19.7-27.6 s; with the 3 s cap it becomes **20.6-26.6 s** (tIoU 0.57 against the true 21.6-25.0 s). In this video nothing is left that way.

**The scene graph that comes out** (the IDs are turned back into category words: E1 = child, E2 = dog, E4 = floor):

| Relation | Time spans (s) |
|---|---|
| dog lying on floor | 0-86.6 |
| child sitting on floor | 0-77.9, 81.1-86.6 |
| child next to dog | 0-86.6 |
| child shaking hand with dog | 1.6-4.0, 21.4-25.4, 59.5-62.5 |
| child caressing dog | 6.5-8.9, 15.7-20.0, 25.4-29.0, 42.8-46.2, 77.9-81.1 |
| child touching dog | 35.4-38.6 |

## Step 7. The scene graph is scored

| True relation | Predicted | tIoU | Right? |
|---|---|---|---|
| dog lying on floor | 0-86.6 | 1.00 | yes |
| child sitting on floor | 0-77.9, 81.1-86.6 | 0.96 | yes |
| child shaking hand with dog (3 pieces) | 3 pieces | 0.82 | yes |
| child caressing dog (5 pieces) | 5 pieces | 0.93 | yes |
| child touching dog | 35.4-38.6 | 0.88 | yes |
| sofa on floor | not predicted | - | no |

**Expected result: 5 of 6 right.** "Sofa on floor" is missed (the agent never describes where the furniture stands). "Child next to dog" is extra: it is probably true, but it is not in the dataset's answer, so it lowers precision.

**What could still go wrong on this video:**

- **Words:** the agent might say "petting" or "hugging" instead of "caressing". The lenient judge accepts some close words and not others.
- **The real signal may be messier** than the illustration: missed peaks, or extra peaks.
- **Frames:** this busy video needs 60 frames. A quiet video would need far fewer; the budget must allow for busy ones.

# 5. The same video: what really happened in version 6, and what version 7 should do

![Real data from the version 6 run. Blue: the true child-dog actions. Orange bars: what version 6 kept. Orange x: actions seen in one frame, which the code threw away.](v7_figs/fig_1155.png){width=100%}

**What happened in version 6:**

1. The overview's frames were far apart, and its reply described the video in big phases ("0-28.8 s petting").
2. The planner (which never sees a frame) cut the video at the overview's times and skimmed each piece once.
3. The skims saw the boy touching or hugging the dog **once each** (at 0, 19.2, 22, 23, 28.8, 62 and 77 s). The answer wrote them as one-moment spans, and **the code threw them away**.
4. The planner never looked closely at those moments. It focused only once (79-83 s), then answered because "everything was covered".

| | Version 6 (real run) | Version 7 (expected) |
|---|---|---|
| Model calls | 12 | **3** |
| Frames | 40 | 60 |
| True relations right | 2 of 6 | **5 of 6** |
| True action pieces found | **0 of 9** | 9 of 9 |

# 6. Why each step exists

| Step | The problem it solves (measured on dev80) |
|---|---|
| Change map | short actions fall between evenly spread frames: **94%** of short true actions are never found in V5 |
| Backbone frames | long states must be seen all the way through: **241 of 349** true states last almost the whole video; "holding" (40% of actions) is long and quiet |
| The agent sees the frames and decides | today's planner never sees a frame and follows a habit: it copies the overview's times for **90%** of its skim borders and focuses only **10** times in 80 videos |
| Notebook | actions seen once were forgotten: V6's replies mention **63** single sightings, but only 10 close looks happened |
| Budget | a choice only matters if it has a cost |
| One look with many windows | fewer calls: V5 needs **8.6** per video (half of them the planner thinking); version 7 aims at **3-5** |
| Code rules at the end | one-moment spans were thrown away (**42%** of all spans written); long states were cut short |

# 7. Who does what

| The code (measures, keeps track, enforces limits) | The agent (looks and decides) |
|---|---|
| computes the change map | decides which peaks matter ("the camera shakes here: skip") |
| keeps the notebook | decides which open items to check, and which to accept |
| keeps the budget | decides how to spend it (busy video: spend it all; quiet video: stop early) |
| checks all chosen windows in one call | chooses the windows, the frames per window and the questions |
| applies the three end rules | decides who is who (fixed IDs) |
| builds the scene graph from the notebook | decides when to stop, and says why |

**If the code made these choices instead**, the system would be a fixed pipeline, not an agent. Today's agent already behaves like a fixed rule, because it has nothing to decide with. Version 7 keeps the agent in charge and gives it the information to decide well.

# 8. How we get there

| Step | What | Cost |
|---|---|---|
| 1 | **Fix two bugs in today's code** (one-moment spans thrown away; the seen-together check not recognising "man"/"woman" as "adult") and score the old runs again | no model calls |
| 2 | **Check the change signal offline**: do the peaks sit where the missed short actions are? | no model calls |
| 3 | **A small version inside today's agent**: add the notebook, the multi-window look, the budget and the end rules, one piece at a time, each measured | a few runs |
| 4 | **The full version**: the agent looks and decides in one call. Then the fair test: today's agent, a code-only pipeline and this agent, all with the same frames | full runs |

# 9. Words used

| Word | Meaning |
|---|---|
| Scene graph | the list of relations the system writes, each with time spans |
| Relation | subject, predicate, object (for example child caressing dog) |
| State | a long, constant relation (lying on, sitting on, next to, on) |
| Action | something done (caressing, shaking hand with, opening, holding) |
| tIoU | time overlap: shared time divided by total time; 0.5 or more counts as right |
| VLM | vision-language model: takes pictures and text in, writes text out |
| Agent | in version 7, the VLM that looks at frames and decides what to look at next |
| Frame | one picture from the video |
| Change signal | a number for every moment saying how much the picture changed |
| Peak | a moment of big change: usually where an action starts or stops |
| Quiet stretch | a stretch with little change: states usually hold through it |
| Change map | the short text summary of the change signal shown to the agent |
| Backbone frames | frames spread evenly over the whole video, used in the first look |
| Window | a time range the agent chooses to look at, for example 35-39 s |
| Notebook | the code's list of every claim and its status |
| Budget | how many looks and frames are left for this video |
| Look | one model call that checks one or more windows |
