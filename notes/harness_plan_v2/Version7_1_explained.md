---
title: "Version 7.1, step by step: labelled peaks, exact timestamps and an agentic grader"
subtitle: "2 Jan 2027. Built as patch 0011 (switches `--v7 --v7_1`); tested with a fake model, not yet run on real videos. Every change is tied to what the 40-video pilot of version 7 showed."
---

# 1. What changed, and why

Each change answers something we measured in the version 7 pilot (16 videos with the full record).

| What we saw in the version 7 pilot | Change in version 7.1 |
|---|---|
| **No window was ever chosen for a peak alone**: of 88 windows, 57 covered an open item and a peak, 31 an open item only, 0 a peak only. **13 strong peaks near a true action were never looked at** (for example the fridge opening at 6 s in P04_07) | **1. Labelled change map.** Before every look, code labels each peak against the notebook: *split-check*, *flanking*, *unexplained*, *checked*, and names the notebook item it concerns |
| **17% of frames added nothing**, mostly middle frames of evenly spread windows (in 13 of 88 windows, half or more frames) | **2. Exact timestamps.** The agent (and the grader) say exactly which times to look at: dense where a change is expected, sparse elsewhere |
| **12 of 16 videos ended with frames left**, and 9 missed action pieces sat near peaks the agent never checked: the agent stops too early | **3. An agentic grader.** A second call before every look reviews the agent's proposal and decides how the remaining frames are spent, including "look once more" when useful peaks are left |
| The final merge of nearby spans (Gemini's "black hole") was **right in 118 of 137 cases** and wrong in 19 | **Not changed.** The notebook rules stay exactly as in version 7 |

# 2. The pipeline at a glance

```
video
 1. CODE    change signal -> change map (peaks, quiet stretches, cuts)        [no call]
 2. CODE    backbone frames, empty notebook, budget                           [no call]
 3. AGENT   look 1: sees backbone frames + change map + budget;               [1 call]
            reports every frame, registers entities, proposes next move
 ┌> 4. CODE    update the notebook (version 7 rules); LABEL every peak        [no call]
 │  5. GRADER  sees proposal + labelled map + notebook + budget               [1 call]
 │             + frames already seen; decides windows, exact times,
 │             look or answer
 │  6. CODE    guardrail: inside the video, >= 0.25 s from used frames,       [no call]
 │             within the budget
 │  7. AGENT   look n: sees those frames + labelled map + notebook + budget;  [1 call]
 │             reports every frame, proposes next move
 └─ repeat 4-7 until the grader (or the agent) answers or the budget is spent
 8. CODE    build the scene graph from the notebook (version 7 rules)         [no call]
```

**Who does what:**

| Code (measures, keeps track, enforces limits) | Agent (looks) | Grader (allocates) |
|---|---|---|
| change map, peak labels, notebook, spans, budget limits | reports every frame; proposes windows with exact times and the item or peak each serves | keeps, merges, drops or adds windows; picks exact times; decides look or answer; can order one more look |

# 3. The three changes, one at a time

## 3.1 Labelled change map

Before every look, code checks each peak against the notebook. The first label that fits is used:

| Label | When | What it tells the agent |
|---|---|---|
| **SPLIT-CHECK** | the peak sits inside a gap of more than 3 s between two sightings of the same action, with nothing checked between | did the action stop and start again here? |
| **FLANKING** | the peak sits just outside (within 4 s) the open start or end of an action, with nothing checked between | the real start or end is probably here |
| **UNEXPLAINED** | no frame of any kind within 2 s | a short action may be hiding here |
| **CHECKED** | frames already cover it | nothing to do |

**Real example: video 1155 after look 1** (built from Aditi's run; this is exactly what version 7.1 would show the agent before look 2):

```
P1   1 s strong SPLIT-CHECK: R4 (E1 hugging E2), seen at 0 and 7.8 s, nothing checked between
P3   9 s strong SPLIT-CHECK: R4 (E1 hugging E2), seen at 7.8 and 15.8 s, nothing checked between
P5  20 s strong FLANKING:    R5 (E1 touching E2), before its start at 23.6 s
P12 78 s strong FLANKING:    R4 (E1 hugging E2), before its start at 78.6 s
P13 81 s strong FLANKING:    R4 (E1 hugging E2), after its end at 78.6 s
P10 54 s strong CHECKED
summary: 4 flanking, 8 split-check, 0 unexplained, 2 checked
```

In version 7 the agent only saw "strong peaks: 1 9 20 25 29 43 46 54 57 78 81 85". Now each peak says **why it matters**. The split-checks at 1 and 9 s sit next to true pieces (shaking hand 1.8-4.2 s, caressing 6.2-8.8 s), and the flanking peaks at 78 and 81 s sit exactly on the true caressing piece 78-81 s.

## 3.2 Exact timestamps

The agent (or the grader) now gives the **exact times** of each window, and says which item or peak it serves:

```
{"start": 77.0, "end": 82.0, "timestamps": [77.2, 77.8, 78.4, 80.6, 81.2, 81.8],
 "serves": ["P12 FLANKING", "P13 FLANKING"], "question": "When does E1 start and stop hugging E2?"}
```

Frames are dense around the two expected edges (78 and 81 s) and none are wasted in between. **Code only enforces limits:**
- times are kept inside the video;
- a time closer than 0.25 s to a frame already used is dropped;
- at most 32 frames per call, 6 windows, and the frames left;
- if too many, the busiest window is thinned first, keeping its first and last frame;
- a window without times gets evenly spread frames, as in version 7.

## 3.3 The agentic grader

**When it runs:** before every look, after the agent has proposed its next move. If the agent wants to answer **and** no flanking, split-check or strong unexplained peak is left, there is nothing to grade and **no call is made**.

**What it sees:**
1. the agent's proposal (its windows, or "answer");
2. the labelled change map;
3. the notebook;
4. the budget;
5. up to 8 frames **already seen**, nearest to the proposed windows and to the useful peaks (so it can judge false alarms such as camera motion).

**What it decides** (it reasons, no fixed formula):

| It judges | For example |
|---|---|
| **false alarms** | "the peak at 20 s is a scene cut in the frames I see: no frames" |
| **value** | flanking peaks of open actions first, then split-checks, then strong unexplained peaks, then quiet stretches where people are close |
| **exact times** | dense near the expected change, sparse elsewhere |
| **consolidation** | merges overlapping windows; at most 6 |
| **pacing** | a busy video spends now; a sparse one keeps frames for fine edges |
| **stopping** | if the agent wants to answer but useful peaks are left and frames remain, it can order one more look |

**What it returns:**
```
{"reasoning": {"visual_assessment": "...", "budget_strategy": "..."},
 "decision": "look",
 "windows": [{"start": ..., "end": ..., "timestamps": [...], "serves": [...], "question": "..."}]}
```
Code then applies the guardrail (3.2) and the next look uses exactly those frames. If the grader's reply is broken, the agent's own proposal is used.

# 4. One look in version 7.1, with video 1155 (illustration)

The labels below are real (from Aditi's run). The grader's decision is an **illustration** of what it is asked to do; only a real run will show what it actually decides.

1. **After look 1**, code updates the notebook and labels the peaks (the list in 3.1).
2. **The agent proposes** (this is what version 7 really proposed): windows 18-25.5, 60-65.5 and 75-84 s, evenly spread.
3. **The grader** sees that proposal, the labels and the frames already seen near them. For example, it keeps 75-84 but puts its frames at 77.2, 77.8, 78.4 and 80.6, 81.2, 81.8 (around flanking P12 and P13); moves part of the budget to the split-check peaks at 1 and 9 s (hugging seen at 0, 7.8 and 15.8 s with nothing checked between); and drops frames where the labels say "checked".
4. **Code** checks the limits and fetches those frames.
5. **The agent** reports every frame. The notebook updates with the same rules as version 7.
6. **Back to step 1**, until the grader (or the agent) answers or the budget is spent.

# 5. What is unchanged, and why

| Unchanged | Why |
|---|---|
| **Notebook rules** (3 s join for actions, states joined until a "not there" frame, plain half-way, final merge of nearby spans) | in the pilot the final merge was right in **118 of 137** cases; changing it would break more than it fixes |
| how frames are reported, entity IDs | worked well in the pilot: 0 broken replies, 626 of 626 frames reported |
| budget rule (16 + 0.4 x seconds, 32 to 72), the pilot list, reports and publishing | so version 7 and version 7.1 are compared on the same videos and the same budget |

# 6. Cost

| | Version 7 | Version 7.1 |
|---|---|---|
| model calls per video | 2.8 | about 5 (one grader call per look; none when there is nothing to grade) |
| frames per video | 38 | the same budget; fewer wasted frames expected |

# 7. How to run it, and how we will judge it

**Push (your Mac, Aditi's repo):** patch 0011 on top of `25f9a46` (see `patches/harness-v5/README.md`).

**Run (Aditi's machine):**
```bash
git checkout claude/harness-v5 && git pull
bash scripts/run_harness_v5.sh setup7                             # tests, no API calls
bash scripts/run_harness_v5.sh v71 compare71 report71 publish71   # 40 videos: run, compare with V7 / V5 / V1, push results/v71_pilot40
bash scripts/run_harness_v5.sh v71_nograder                       # ablation: 7.1 without the grader
```

**How we judge it** (same 40 videos, same budget):

| Measure | Version 7 | Goal for 7.1 |
|---|---|---|
| action F1 @0.5 | 28.3 | higher |
| spatial recall @0.5 | 37.5 | not lower |
| frames that added nothing | 17% | lower |
| missed action pieces with a peak nearby | 13 | fewer |
| videos ending with frames left | 12 of 16 | fewer |
| model calls per video | 2.8 | about 5 |

**With and without the grader** (`v71` vs `v71_nograder`) tells us whether the extra call pays for itself.

The steps report (`results/v71_pilot40/videos/.../steps.md`) shows, for every look, the labelled change map the agent saw and the grader's decision: which frames it saw, its reasons, and the windows and times it chose.
