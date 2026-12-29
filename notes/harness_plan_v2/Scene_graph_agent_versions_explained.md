---
title: "The scene-graph agent: every version, every result, every conclusion"
subtitle: "Edition 3 (29 Dec 2026). A living document: updated after every new run."
---

# What's new in this edition

| Edition | Date | What changed |
|---|---|---|
| 1 | 29 Dec 2026 | First version: the three versions explained simply, with all Step A results. |
| 2 | 29 Dec 2026 | Added a "What we concluded" section after every version; how frames are chosen today; the frame-gap time rule (replaces the fixed 2 s); do better frames fix the times; what the wrong predictions are; the Stage 0 frame-placement results; the S9 cap problem; the earlier interp findings; a decisions log; open questions; the version 4 plan. |
| 3 | 29 Dec 2026 | Version 4 is built (patch 0002 on branch `claude/harness-v2`): no fixed 2 s anywhere in version 4, only the frame-gap rule; S9 is now time-based skim photos; the comparison tool now judges by F1 + flip test + wrong guesses. Part G updated with how version 4 will be run and judged; decisions log updated. |

**How to read this document.** Part A explains the basics. Part B is where all this started (the interp tests). Parts C, D and E are the three versions that were actually run, each ending with **What we concluded**. Part F has the general findings that apply to all versions. Part G is the plan for version 4. Parts H and I are the decisions log and the open questions. Part J explains the words used.

# Part A. The basics

## A1. One example video, used all the way through

A 60-second kitchen video. A woman picks up a cup at about 10 s, drinks from it until about 20 s, then puts it on the table. The cup stays on the table until the end.

The **human labels** (the answer key) say:

- woman **holding** cup, from 10 s to 20 s
- cup **on** table, from 20 s to 60 s

## A2. How the agent works (the same in every version)

The agent is like a student who cannot watch the video as a movie, only as **photos** (frames):

1. **Overview**: looks at a few photos spread over the whole video and lists what is there (woman, cup, table, kettle ...).
2. **Skim**: looks at about 8 photos from one part, for example 0-30 s, and describes what happens.
3. **Focus**: looks closely at a short part, at most 4 s, for example 10-14 s.
4. **Answer**: writes the final list, for example "woman holding cup 12-16 s, cup on table 22-58 s".

A **planner** (the agent's "brain", the same AI model) decides after each step what to do next: another skim, a focus, or answer. It can take at most 10 steps.

In Aditi's agent there is also a **hidden extra call** after every overview, skim or focus. Think of it as a **secretary** who reads the tool's reply and writes a neat list (subject, relation, object, time) into our notebook. **The agent never reads this notebook.** It only exists for our analysis.

The AI model is `agy/gemini-4-hydrogen-low` (temperature 0.2, so there is some randomness). The judge for lenient scoring is `agy/gemini-helium-low`. The agent is given the PVSG word lists (objects and relations) as a reference.

## A3. How frames (photos) are chosen today

Every tool takes a **fixed number of photos per call, spread evenly** over its window. Nothing looks at what is in the video when choosing them.

| Tool | Window | Photos per call | Placement |
|---|---|---|---|
| Overview | always the whole video | 6 (4 if the video is 15 s or shorter) | evenly, first and last frame included |
| Skim | chosen by the planner | 4 if the window is <= 6 s, 6 if <= 12 s, **8 if longer** | evenly, both ends included |
| Focus | chosen by the planner, cut to at most 4 s | 4 if <= 1.5 s, 6 if <= 3 s, else 8 | evenly |

What this gave in Aditi's run (dev80 videos are 17-316 s long, 76 s typical):

| Tool | Photos per call | Window (typical, range) | Gap between photos (typical, range) |
|---|---|---|---|
| Overview | always 6 | 76 s (17-316 s) | **15 s** (3-63 s) |
| Skim | 8 in 203 of 216 calls | 30 s (8-253 s) | **4.2 s** (1.5-36 s) |
| Focus | 8 | 4 s | **0.6 s** |

**The overview does not choose any interval.** It always looks at the whole video. The **planner** chooses the skim windows, and it mostly just cuts the timeline into equal pieces without looking at where things happen: in 75 of 80 videos the first skim starts at 0 s, the most common plan is "first half, then second half" (29 of 80 videos), then three roughly equal pieces. So whether an action is caught depends on whether an evenly spaced photo happens to land on it. A whole 250 s video skimmed at once gets one photo every 36 s.

## A4. How it is scored

- **Recall** = out of the answer key, how many we got right. The key has 2 relations; getting 1 right = 50%.
- **Precision** = out of what we wrote, how many are right. Writing 5 relations with 1 right = 20%.
- **The time must overlap enough** ("@0.5"). A relation only counts if our time and the human time overlap by **more than half** (shared time divided by the total time covered by both). Key 10-20 s, ours 12-16 s: they share 4 s out of 10 s = 40%, so it **counts as wrong even though the words are right**. "@0.1" means more than 10% overlap is enough.
- **Strict** = the words must be exactly the PVSG words ("cup"). **Lenient** = a judge model accepts the same meaning ("mug" for "cup").
- **Calls** = how many times we ask the AI model something. Each call costs time and money.

## A5. The test set and how numbers are computed

- **dev80** = 80 training videos: 40 VidOR (everyday scenes), 20 EPIC-Kitchens (cooking, filmed from the head), 20 Ego4D (daily life, filmed from the head). It is the 40 "interp40" videos plus 40 more chosen at random. Together they have **930 human relations**.
- The **other 258 train videos** (from Aditi's earlier full train run) are used to double-check offline results on more data.
- **Aditi's tables** (`report_metrics.py`, `compare_runs.py`) average over videos: each video counts equally. They use one-to-one matching. Parts C-E use these numbers.
- **Pooled numbers** (Part F) count all videos together. A written relation counts as right if it matches a human relation.
- **95% range [a, b]**: from re-sampling the videos 10,000 times. If the whole range is above 0, the gain is real.
- **Offline replay**: a rule that only changes the final answer (like the time rule) can be applied to a finished run with no new model calls. The result is exactly what a new run would give with the same answers.

# Part B. Where this started: the interp tests (before version 1)

Before changing the agent, we studied **what kinds of mistakes it makes** on the human labels of the train videos.

## B1. The relation funnel (Test 1, 3,618 train human relations)

Each human relation was followed through the agent's steps to the first place it got lost (lenient; strict in brackets):

| Where it was lost | Share |
|---|---|
| F0: no photo was ever taken inside it | 9% (EPIC 27%, short relations 30%, first third of the video 15%, last third 19%) |
| F1: a photo was there, but the agent did not notice or name it | 22% (36%) |
| F2: an object was missing from the agent's list | 0% (1%) |
| F3: a tool described it, but the answer did not write it | 4% (6%) |
| F4: written with the wrong relation word | 7% (14%) |
| F5: written with the right words, but the time was wrong | 26% (14%) |
| Right | 32% (20%) |

## B2. Other interp findings

- **Test 5 (150 hand-checked misses)**: 43 were renamed or merged objects (for example two children treated as one, or "wooden spoon" for spatula); 35 were seen and then ignored.
- **Direction errors** ("table under cup" instead of "cup on table"): 1-2%.
- **Truly invented relations**: 0.1% of the output.
- **"others"**: the agent used the word "others" in 175 predictions, only 2 were right.
- **Aditi's focus diagnostics**: focus asked for about 8.8-9.5 s but was silently cut to about 3.9 s; 97-100% of focus windows fell inside parts already skimmed; in her older val runs focus was used 1.4-1.9 times per video.
- **Aditi's val run** (62 videos, the official reference for later): triplet recall @0.5 strict 17.6 / lenient 26.7; relation recall 25.8 / 34.8; triplet recall @0.1 30.9 / 47.3; object accuracy 64.5 / 76.2; object recall 57.5 / 68.3.

These findings were used to plan the fixes in versions 2 and 3.

# Part C. Version 1: Aditi's agent ("ref")

## C1. What it does, step by step, on the example

1. Overview (6 photos at 0, 12, 24, 36, 48, 60 s): "a woman, a white cup, a table, a kettle, a spoon ..." Secretary call 1.
2. Skim 0-30 s (8 photos, about 4 s apart): a long paragraph: "the woman picks up the cup at 12 s and holds it until 16 s, the kettle is next to the cup, the spoon is on the counter ..." Secretary call 2.
3. Skim 30-60 s: "the cup is on the table ..." Secretary call 3.
4. Answer: "woman holding cup 12-16 s; cup on table 22-58 s; woman touching kettle; spoon next to cup; woman standing on floor".

Each step also has one planner call, so: 4 planner + 3 looks + 3 secretary + 1 answer = 11 calls in this example.

## C2. Results (dev80)

We ran it twice with the **exact same code**: "V1" (ref, from Exp 1) and "V1 again" (ref2, from Step A).

| | V1 | V1 again |
|---|---|---|
| Lenient triplet recall @0.5 | 31.0 | 29.1 (-1.9 [-4.9, +1.1]) |
| Strict triplet recall @0.5 | 20.6 | 19.6 (-1.0 [-3.8, +1.7]) |
| Lenient precision | 16.3 | 15.6 (-0.7 [-2.3, +0.8]) |
| Strict precision | 10.4 | 10.3 (-0.1 [-1.4, +1.2]) |
| Lenient / strict triplet recall @0.1 | 49.8 / 33.8 | 51.0 / 33.9 |
| Lenient / strict relation recall @0.5 | 42.3 / 33.8 | 41.8 / 32.5 |
| Lenient / strict object accuracy | 79.6 / 66.9 | 81.2 / 67.1 |
| Lenient / strict object recall | 68.9 / 57.7 | 72.1 / 59.9 |
| Model calls per video | 13.25 (planner 4.75, looks 3.75, secretary 3.75, answer 1) | 13.4 |
| Photos per video | 27.7 | 28.1 |
| Input tokens per video | 62.7k | 63.6k |
| Time per video | 105 s | 104 s |
| Skims / focus looks per video | 2.7 / 0.05 | 2.73 / 0.07 |
| Length of a tool reply | 2,140 characters | 2,119 |
| Different relations the tools mentioned per video | 80 | 84 |
| Relations written in the final answer per video | 22.1 | 22.9 |

By dataset (lenient recall / strict recall / lenient precision): VidOR 37.0 / 24.3 / 20.3 (again: 32.9 / 22.2 / 19.4); EPIC 20.2 / 14.6 / 8.9 (21.4 / 14.1 / 8.9); Ego4D 29.8 / 19.2 / 15.8 (29.2 / 19.9 / 14.7).

## C3. Where its 930 human relations stand

| Group | V1 | V1 again |
|---|---|---|
| Right | 30.3% | 30.4% |
| Found with the right words, but the time is off | **39.2%** | 41.6% |
| The pair is found, but with the wrong relation word | 11.7% | 10.0% |
| Never written at all | 18.7% | 18.0% |

The "time is off" group (365 relations in V1) splits into: **44% our span is too short** (it overlaps, but less than half), **33% the right action at the wrong moment** (no overlap at all), **23% our span is too long**. The wrong-moment cases are a median **10.8 s** away from the human time: only 31% within 5 s, 58% within 15 s, 26% more than 30 s away. (V1 again: 41% / 35% / 24%, same median 10.8 s.)

## C4. What it writes

About **18 of the 22 relations written per video are wrong**. What the written relations are (V1, V1 again and the 258 train videos together, 9,055 relations):

| What it wrote | Share |
|---|---|
| Right | 17.7% |
| Right words, time off | 21.6% |
| Right pair, wrong relation word | 12.0% |
| Right pair, reversed | 1.2% |
| Both objects are in the human labels, but that pair is not | 21.5% |
| Uses an object that is not in the human labels | 26.0% |

Wrong-word cases are mostly a general word where the humans wrote a specific one: talking to -> looking at (10), cleaning -> holding (7), playing with -> looking at (7), closing -> holding (4), blowing -> looking at (4), on -> in (7), walking on -> in (5); and "in front of" (254 human uses) -> on / standing on / looking at (32).

## C5. What we concluded about version 1

1. **Luck is about 2 points.** Two runs of the same code differ by 1.9 lenient points, and about 60 human relations flip between right and wrong just by luck (62 became right, 61 became wrong). Any change must be judged against this.
2. **The biggest problem is time, not detection.** 39% of human relations are already found with the right words but have the wrong time. Only 19% are never written.
3. **The agent's spans are always too short by design.** 100% of its start and end times sit exactly on the time of a photo it was shown (99% on the 258 train videos): it writes "from the first photo where I saw it to the last photo where I saw it", while the real start and end lie in the gaps around those photos. (Aditi's skim prompt even asks to "tightly bound start/end to the specific timestamps where the action occurs".)
4. **A third of the time misses are at the wrong moment**, a median 10.8 s away. No small time correction can fix those; only seeing the right moment can.
5. **Photos are sparse and placed blindly.** One photo every 4.2 s in skims, 15 s in the overview; the planner mostly cuts the video into halves or thirds. Focus is almost never used (0.05 per video).
6. **Most of what it writes is wrong (82%)**, but a third of the wrong ones have the right words (time off, wrong word, reversed) and could be fixed. Almost half involve objects or pairs that are not in the human labels: some are wrong, some may be true but unlabelled (PVSG does not label everything).
7. **The secretary calls are pure cost for the agent**: 3.75 of 13.25 calls per video, and the agent never reads their output.

# Part D. Version 2: the old base (Exp 1, branch `claude/harness-switches`)

## D1. What was added, with examples

1. **Forced focus ("focus fix").** Code kept a "to verify" list: action relations with no exact time, shorter than 6 s, or mentioned only once. When the agent wanted to answer while this list was not empty, the answer was **refused once**: "not yet, first check 'woman picks up cup' with focus". Focus could look at **8 s with 2 photos per second** (up to 17 photos), at most 3 times per video. Each extra look = 3 calls (planner + look + secretary).
2. **Reply memory.** The answer step got a list of everything any tool ever said, with the rule "include every relation of this list, relations reported only once are still valid". So "woman touching kettle", mentioned once, went into the answer.
3. **Name mapping.** Code (spelling, plural, verb form) plus one extra call per video turned free words into PVSG words ("mug" -> "cup").
4. **Answer guard.** A final relation that no tool had ever mentioned was removed.

## D2. Results (dev80, against version 1)

| | V1 | V2 old base |
|---|---|---|
| Lenient triplet recall @0.5 | 31.0 | 34.7 (+3.7 [+1.0, +6.5]) |
| Strict triplet recall @0.5 | 20.6 | 23.4 (+2.8 [+0.2, +5.4]) |
| Lenient precision | 16.3 | 15.2 (-1.2 [-2.8, +0.4]) |
| Strict precision | 10.4 | 10.3 (-0.1 [-1.5, +1.3]) |
| Lenient / strict triplet recall @0.1 | 49.8 / 33.8 | 55.7 / 36.6 |
| Lenient / strict relation recall @0.5 | 42.3 / 33.8 | 45.3 / 36.6 |
| Lenient / strict object accuracy | 79.6 / 66.9 | 77.0 / 62.3 |
| Lenient / strict object recall | 68.9 / 57.7 | 73.4 / 59.5 |
| **Model calls per video** | 13.25 | **22.76** (planner 7.9, looks 6.42, secretary 6.42, name mapping 1, answer 1) |
| Photos per video | 27.7 | 73.6 |
| Input tokens per video | 62.7k | 152.5k |
| Time per video | 105 s | 172 s |
| Skims / focus looks per video | 2.7 / 0.05 | 2.6 / **2.83** |
| Answer refusals / guard removals per video | - | 0.54 / 2.19 |
| Length of a tool reply | 2,140 | 1,651 |
| Different relations the tools mentioned | 80 | 102 |
| Relations written per video | 22.1 | 26.5 |

By dataset (lenient recall / strict recall / lenient precision): VidOR 41.0 / 28.1 / 18.5; EPIC 27.5 / 20.3 / 9.6 (EPIC gained the most, +7.3 lenient); Ego4D 29.4 / 17.1 / 14.1 (no gain, and object accuracy fell by 5.2).

In total it wrote 347 more relations than version 1 (1,772 -> 2,119), but only 25 more were right (259 -> 284).

## D3. Where its relations came from, and how often they were right

| Kind of written relation | Count | Right |
|---|---|---|
| Mentioned by 1 tool reply | 607 | 6.8% |
| Mentioned by 2 tool replies | 411 | 10.2% |
| Mentioned by 3 or more | 954 | 20.2% |
| Mentioned by no tool at all | 147 | 5.4% |
| Found **only** by focus | 152 | **5.3%** |
| Found by a skim and **confirmed** by focus | ~500 | **~28%** |
| Spatial relations (on, next to, in ...) | 1,291 (61% of the output) | 9.1% |
| Action relations | 828 | 20.0% |
| Shorter than 2 s | 214 | 6.1% |

Its 930 human relations: right 33.7%, time off 40.2%, wrong word 10.4%, never written 15.7%. Its misses, in detail: right words but time weak (overlap 10-50%) 22.5%, right words but time wrong (< 10%) 17.7%, relation word wrong 10.4%, pair never written 7.1%, object never used 7.0%, pair only reversed 1.6%. Its timing misses: too short inside the human span 36%, no overlap 33%, partial overlap 24%, too long 8%.

**Names**: 98-99% of the final words were already PVSG words in **both** versions; the mapping renamed 0.01 objects per video.

## D4. What we concluded about version 2

1. **It really found more, but it also guessed more.** 89 human relations became right and 58 became wrong (net +31; by luck only 1 time in 100), but wrong guesses went up from 18.4 to **22.4 per video**. Its F1 (Part F2) is the same as version 1's: **no real improvement overall**.
2. **The cost almost doubled** (13.25 -> 22.76 calls, 105 -> 172 s per video). Most of it was forced focus: 2.83 looks per video at 3 calls each.
3. **Focus is good for confirming, bad for finding.** Relations focus confirmed were right about 28% of the time; relations only focus found, 5%.
4. **"Include everything" hurts precision.** A relation mentioned once is right only 6.8% of the time. Reply memory pushed these into the answer.
5. **Name mapping did nothing**, because the words were already PVSG words. The real naming errors are meaning errors (wooden spoon for spatula), which spelling rules cannot fix. It also works against lenient scoring, which already accepts synonyms.
6. **Spatial relations are most of the output but rarely right** (61% of the output, 9.1% right).
7. Lesson for later versions: **count the cost of every change, and judge it on real fixes, not on recall alone.**

# Part E. Version 3: the new base (Step A, branch `claude/harness-v2`)

## E1. What changed, with examples

The four additions of version 2 were **removed** (the guard stayed available as switch S3). Three new changes were **added**, turned on with `--base_v2`:

1. **Fire the secretary, ask the tool for a list.** Each tool reply had to end with a short list in a fixed form ("woman | holding | cup | 12-16"). Code read the list, so the secretary call was not needed. The list was cut out of what the planner and the answer step saw.
2. **Time rule (+2 s).** Every final time was stretched by 2 s at both ends: 12-16 s became 10-18 s, which overlaps 10-20 s by 80%, so it counts as right.
3. **Honest focus.** Focus still covers at most 4 s, but the reply now starts with what was really seen ("I only looked at 10.0-14.0 s; you asked for 10.0-19.0 s").

Also fixed: the "uncommitted changes" flag (now false for Aditi's runs, commit `56bcbb7` on her machine), the judge name in the summary, and the run script.

## E2. Results (dev80)

| | V1 | V1 again | V3 new base |
|---|---|---|---|
| Lenient triplet recall @0.5 | 31.0 | 29.1 | 31.3 (+0.3 [-2.5, +3.0]) |
| Strict triplet recall @0.5 | 20.6 | 19.6 | 22.3 (+1.7 [-0.9, +4.2]) |
| Lenient precision | 16.3 | 15.6 | **22.2 (+5.9 [+3.8, +7.9])** |
| Strict precision | 10.4 | 10.3 | **16.0 (+5.6 [+3.9, +7.3])** |
| Lenient / strict triplet recall @0.1 | 49.8 / 33.8 | 51.0 / 33.9 | 43.6 / 29.7 |
| Lenient / strict relation recall @0.5 | 42.3 / 33.8 | 41.8 / 32.5 | 41.5 / 34.0 |
| Lenient / strict object accuracy | 79.6 / 66.9 | 81.2 / 67.1 | 84.2 / 70.9 |
| Lenient / strict object recall | 68.9 / 57.7 | 72.1 / 59.9 | 62.6 / 52.4 |
| **Model calls per video** | 13.25 | 13.4 | **8.43** (planner 4.21, looks 3.21, answer 1) |
| Photos per video | 27.7 | 28.1 | 23.4 |
| Input tokens per video | 62.7k | 63.6k | 45.6k |
| Time per video | 105 s | 104 s | **61 s** |
| Skims / focus looks per video | 2.7 / 0.05 | 2.73 / 0.07 | 2.15 / 0.06 |
| Average skim window | 36.8 s | 37.0 s | 46.8 s |
| Length of a tool reply | 2,140 | 2,119 | **1,340** |
| Different relations the tools mentioned | 80 | 84 | **34** |
| Relations written per video | 22.1 | 22.9 | **15.8** |

The relation lists were found in all 257 tool replies (no fallback calls). By dataset (lenient recall / strict recall / lenient precision): VidOR 38.6 / 29.3 / 27.6; EPIC 18.6 / 11.7 / 13.5; Ego4D 29.2 / 18.9 / 20.0.

## E3. Why recall did not move: the two changes split apart (offline)

| | Lenient recall | Strict recall | Lenient precision |
|---|---|---|---|
| V1 | 31.0 | 20.6 | 16.3 |
| V3 without the time rule | 26.6 (**-4.4 [-6.8, -1.9]**) | 18.3 (-2.3 [-4.7, +0.1]) | 19.0 (+2.6 [+0.7, +4.6]) |
| V3 with the time rule (as run) | 31.3 | 22.3 | 22.2 |

The list change **lost** 4.4 points (the model wrote shorter replies, mentioned 34 instead of 80 relations, the planner skimmed less over longer windows, the answer wrote 16 instead of 22). The time rule **added** 4.7 points. Precision rose in both steps: first because the left-out relations were mostly weak guesses, then because the time rule made more written relations count as right.

Its 930 human relations: right 29.9%, time off 30.4%, wrong word 12.3%, **never written 27.4%** (up from 18.7%).

## E4. The S1 and S2 switches (offline replays of the version 3 run)

| | Lenient recall | Strict recall | Strict precision | Lenient precision | Rule says |
|---|---|---|---|---|---|
| V3 | 31.3 | 22.3 | 16.0 | 22.2 | - |
| + S1: spatial relations span the whole video (922 of the 1,264 written relations are spatial) | 32.8 (+1.5 [-0.7, +3.6]) | 23.0 (+0.7 [-1.1, +2.3]) | 16.2 (+0.3 [-1.2, +1.5]) | 23.3 (+1.2 [-0.6, +2.8]) | DROP (range touches 0) |
| + S2: keep a spatial relation only if mentioned 3+ times (6.2 removed per video) | 27.1 (-4.1 [-5.8, -2.6]) | 20.3 (-2.0 [-3.2, -1.0]) | 23.6 (+7.6 [+5.7, +9.8]) | 31.0 (+8.8 [+6.6, +11.1]) | DROP (recall lower) |

S1 by dataset: Ego4D +3.9, VidOR +1.7, EPIC -1.3. S1 elsewhere: on V1 + 2 s rule +2.4 [-0.3, +5.0]; on V1 again + 2 s rule +2.2 [-0.3, +4.8]; on the 258 train videos +1.0 [-0.6, +2.6] lenient and **+1.8 [+0.5, +3.2] strict (real)**. S2 elsewhere: on V1 + 2 s rule -5.6 recall / +6.8 precision; on the 258 train videos -8.0 recall / +6.4 precision.

## E5. What we concluded about version 3

1. **It is much cheaper**: 36% fewer calls, 27% fewer tokens, 42% less time than version 1.
2. **Precision really improved** (+5.9 lenient, +5.6 strict; both ranges above 0), but recall did not (+0.3).
3. **Changing what the tools write changed what the agent does.** Asking for a list made the model write 37% shorter replies and mention far fewer relations; the planner skimmed less; the answer wrote less. 76 human relations became wrong and only 37 became right (net -39, by luck only 3 times in 10,000). Lesson: **never change what the agent sees just to save calls.** Saving the secretary call is fine; changing the tool prompt was not.
4. **The time rule works and adds no guesses**: on version 3 it made 44 relations right and 9 wrong; alone on version 1 it made 53 right and 10 wrong (by luck about 1 time in 30 million), and wrong guesses went down (18.4 -> 17.7 per video). All relations it fixed already had the right words.
5. **But the fixed 2 s is a number we chose.** It is replaced by the frame-gap rule (Part F3), which uses only the photos the agent saw.
6. **S1 is a small, consistent gain** (never clearly negative, real for strict on the 258 videos). **S2 buys precision with recall**; keep it as an option for later, not as a default.
7. Version 3 and "version 1 + time rule" have about the same F1 (Part F2): one is more precise, the other finds more. Since the goal is to find more **and** be right, version 4 keeps version 1's behaviour (Part G).

# Part F. General findings (apply to all versions)

## F1. Is a change real, or luck? The flip test

Take each of the 930 human relations and look at it in version A and in version B:

- **became right**: wrong or missing in A, right in B
- **became wrong**: right in A, wrong or missing in B

If a change **does nothing**, these two counts behave like coin flips: about as many go one way as the other (running version 1 twice: 62 and 61). If a change **really helps**, many more become right than wrong: 53 against 10 is like throwing a coin 63 times and getting 53 heads, which almost never happens by luck. The **p-value** says how likely the split is by luck: p = 1 is "perfectly normal luck", p = 0.01 is "1 in 100", p = 0.00000003 is "about 1 in 30 million".

| Change (A -> B) | became right | of which: time fixed / word fixed / newly found | became wrong | net | p (luck) | wrong guesses per video |
|---|---|---|---|---|---|---|
| V1 -> V1 again (luck only) | 62 | 50 / 7 / 5 | 61 | +1 | 1 | 18.4 -> 19.2 |
| V1 -> V2 old base | 89 | 68 / 8 / 13 | 58 | +31 | 0.01 | 18.4 -> **22.4** |
| V1 -> V3 list change alone | 37 | 30 / 4 / 3 | **76** | **-39** | 0.0003 | 18.4 -> 12.6 |
| V3: adding the 2 s rule | 44 | 44 / 0 / 0 | 9 | +35 | 0.000001 | 12.6 -> 12.1 |
| V1 -> V3 new base | 58 | 50 / 6 / 2 | 62 | -4 | 0.8 | 18.4 -> 12.1 |
| V1 -> V1 + 2 s rule | 53 | 53 / 0 / 0 | 10 | **+43** | 0.00000003 | 18.4 -> 17.7 |
| V1 -> V1 + frame-gap rule | 52 | 52 / 0 / 0 | 8 | **+44** | 0.000000005 | 18.4 -> 17.8 |
| V1 + 2 s rule -> + S1 | 54 | 54 / 0 / 0 | 29 | +25 | 0.008 | 17.7 -> 17.0 |
| V1 + frame-gap rule -> + S1 | 54 | 54 / 0 / 0 | 32 | +22 | 0.02 | 17.8 -> 17.1 |

The flip test only looks at the human relations, so it must be read **together with the wrong guesses**: version 2 really found more, but also guessed more.

## F2. F1: one number for recall and precision together

F1 combines recall and precision so that neither trick works: writing everything (recall 90%, precision 5%) gives F1 = 9.5%; writing one sure thing (recall 5%, precision 100%) also gives 9.5%. Only getting more right **without** adding junk raises it.

| Version | Recall | Precision | **F1** | F1 per video | Mean recall per relation type | Relation types with at least 1 right (of 29) |
|---|---|---|---|---|---|---|
| V1 | 30.3 | 16.8 | **21.6** | 23.0 | 30.3 | 25 |
| V1 again | 30.4 | 16.1 | **21.1** | 22.2 | 30.0 | 27 |
| V2 old base | 33.7 | 15.3 | **21.1** | 22.7 | 35.4 | 29 |
| V3 without the time rule | 26.1 | 20.0 | **22.7** | 23.7 | 25.8 | 24 |
| V3 new base | 29.9 | 23.6 | **26.4** | 27.4 | 30.7 | 23 |
| V1 + 2 s rule | 34.9 | 20.1 | **25.5** | 27.3 | 35.0 | 26 |
| V1 + frame-gap rule (version 4 expected) | 35.1 | 19.8 | **25.3** | 26.8 | 33.7 | - |
| V1 + 2 s rule + S1 | 37.6 | 23.3 | **28.8** | 30.4 | 34.7 | 26 |
| V1 + frame-gap rule + S1 | 37.4 | 23.0 | **28.5** | 29.9 | 33.1 | - |

**Mean recall per relation type**: recall for each relation word ("holding", "on", "talking to" ...) separately, then averaged over the 29 words that appear at least 5 times. It stops a version from looking good just by doing well on the two most common words, "on" and "holding". The PVSG paper reports this measure too.

**Recall@K** (for later): scene-graph papers give every method the same number of guesses (top 20, 50 or 100) and count how many are right, so "say everything" is useless. It needs a confidence for each relation, which we can get for free (how many tool replies mentioned it, or a confidence field in the answer).

## F3. The time question: is stretching the time cheating?

**The question**: "isn't stretching by 2 s like the model is not finding it, and we just extend it to get the result?"

**What the agent really writes.** 100% of its start and end times sit exactly on a photo it was shown. Example: skim photos at 8, 12, 16 and 20 s; the woman holds the cup in the photos at 12 and 16 s, not at 8 or 20 s. The agent writes **12-16 s**, but the real start is somewhere **between 8 and 12 s** and the real end **between 16 and 20 s**. 12-16 s is the shortest possible answer, so it is always too short. The gap between photos the agent saw is 3.6 s typical in a video (overview 15.1 s, skim 4.2 s, focus 0.6 s).

**The frame-gap rule** (replaces the fixed 2 s): **move each end halfway to the neighbouring photo the agent saw.** Example: start halfway between 8 and 12 = 10 s, end halfway between 16 and 20 = 18 s, so 10-18 s.

- It uses **no human labels** and **no number we chose**; it is the standard best guess for a boundary that lies between two observations.
- When photos are closer together (focus, more photos, better-placed photos), the stretch **gets smaller by itself**, so the frame switches keep their real effect.

| Run | Rule | Lenient recall | Strict recall | Recall (pooled) | Precision (pooled) | F1 | became right / wrong | Median stretch per end |
|---|---|---|---|---|---|---|---|---|
| V1 (dev80) | none | 31.0 | 20.6 | 30.3 | 16.8 | 21.6 | - | - |
| | 2 s | 35.8 | 24.4 | 34.9 | 20.1 | 25.5 | 53 / 10 | 2.0 s |
| | **frame gap** | **35.6** | **23.9** | 35.1 | 19.8 | 25.3 | 52 / 8 | 1.5 s |
| V1 again (dev80) | none | 29.1 | 19.6 | 30.4 | 16.1 | 21.1 | - | - |
| | 2 s | 35.9 | 25.3 | 35.7 | 20.0 | 25.6 | 57 / 8 | 2.0 s |
| | **frame gap** | **34.9** | **24.1** | 35.7 | 19.3 | 25.0 | 55 / 6 | 1.5 s |
| V3 before the rule (dev80) | none | 26.6 | 18.3 | 26.1 | 20.0 | 22.7 | - | - |
| | 2 s | 31.3 | 22.3 | 29.9 | 23.6 | 26.4 | 44 / 9 | 2.0 s |
| | **frame gap** | **31.0** | **22.1** | 30.0 | 23.7 | 26.5 | 43 / 7 | 1.5 s |
| 258 other train videos | none | 35.1 | 21.8 | 36.6 | 18.5 | 24.6 | - | - |
| | 2 s | 40.8 | 25.2 | 42.9 | 22.5 | 29.5 | 199 / 31 | 2.0 s |
| | **frame gap** | **39.9** | **24.6** | 41.9 | 21.7 | 28.6 | 161 / 18 | 1.1 s |

**What it does and does not do.** It does **not** find new relations: it corrects how the times of relations the agent **already found with the right words** are written. Finding what was never written, and putting actions at the right moment, needs the agent to see more (F4, F5).

## F4. Do better photos fix the times?

Aditi's skims had different lengths, so some relations were seen with photos close together and others with photos far apart. For relations with the right words (V1, V1 again and the 258 train videos), by the gap between the photos around the agent's start and end:

| Gap between photos | Long actions: time right | Long: overlap too small | Long: wrong moment | Short actions (< 5 s): time right | Short: overlap too small | Short: wrong moment |
|---|---|---|---|---|---|---|
| up to 1 s (29 / 36 cases) | 45% | 45% | 10% | 19% | 44% | 36% |
| 1-3 s | **61%** | 36% | 3% | **19%** | 42% | 39% |
| 3-5 s | 58% | 38% | 5% | 7% | 29% | 64% |
| 5-10 s | 52% | 35% | 13% | 0% | 23% | 77% |
| more than 10 s | 38% | 45% | 17% | 0% | 19% | 81% |

- **For short actions, photos are almost everything**: with photos 5 s or more apart, none get the time right, and most are put at the wrong moment.
- **For long actions it matters less** (61% falls to 38%), but still matters.
- **Even with close photos, 35-45% overlap too little**: the boundaries are still off, which is the frame-gap rule's job.
- This is from existing runs, not a controlled test (the planner chose the window lengths), but the pattern is clear.

**Conclusion: the mechanism needs both** better or more photos (so the action is seen at the right moment) **and** the frame-gap rule (so the start and end are placed between the photos, not on them).

## F5. Where to put the photos: the Stage 0 check (Aditi ran it)

How many human relations get at least one photo inside them, for a given number of photos per video (dev80; Aditi's agent sends about 28 per video in total):

| Photos per video | Evenly spread | Scout (where the video changes) | Learned (predicts where relations are) | Short relations: even -> scout | Start third: even -> scout | End third: even -> scout |
|---|---|---|---|---|---|---|
| 8 | 70.5% | 69.2% | 68.5% | 25.0 -> 27.7 | 48.6 -> 57.9 | 52.0 -> 37.1 |
| 16 | 79.1% | 81.4% | 80.8% | 37.9 -> 48.0 | 65.9 -> 71.5 | 64.4 -> 66.3 |
| 24 | 86.6% | 86.5% | 86.2% | 56.2 -> 60.9 | 76.6 -> 75.2 | 75.7 -> 78.2 |
| 32 | 88.7% | 89.7% | 89.6% | 64.1 -> 70.3 | 78.5 -> 79.9 | 80.7 -> 84.2 |

On all 338 train videos: 8 photos 77.6% even vs 77.2% scout; 16: 86.5 vs 86.0; 24: 91.3 vs 90.5; 32: 93.0 vs 93.1.

How scout and learned work (switches S7 and S8, overview and skim only): a scan at 1 photo per second scores how much each second changes (pixel colours on Aditi's machine; the CLIP image model is not installed); the overview then takes the first and last second, the middle of each scene and the busiest moments; a skim takes the window ends, photos around busy peaks, and at least one photo every 15 s. The learned score was trained on the 258 non-dev train videos; it ranks the right seconds better than the change score alone (0.71 vs 0.64, where 0.5 is guessing).

**Conclusions**: with the same number of photos, smarter placement gains little overall (and at 8 photos it moves photos from the end of the video to the start); it helps short actions once there are 16 or more photos (+5 to +10 points). **More photos help far more**: 8 -> 16 even photos lifts coverage from 70.5% to 79.1%, short actions from 25% to 38%. A photo inside an action is needed but not enough: the model still has to notice it (22% "seen but not named" in Part B1).

## F6. The "more photos" switch (S9) does not work yet

`--frame_sampling_factor 2` should double the photos, but the code caps every call at 8: the overview ignores the factor completely, skims longer than 12 s (almost all) already have 8 and stay at 8, and focus has the same cap. Only rare short skims gain (6 -> 8 photos, 13 of 216 skims). **As it is, S9 would test almost nothing.** Fix: sample skims **by time** (for example one photo every 2 s, with an upper limit), so long windows get more photos instead of sparser ones and the gap is the same everywhere.

## F7. What the wrong predictions are, and what fixes each

| What the agent wrote (9,055 relations) | Share | What fixes it |
|---|---|---|
| Right | 17.7% | - |
| Right words, time off | **21.6%** | photos + frame-gap rule (raises recall **and** precision) |
| Right pair, wrong relation word | 12.0% | S10 (definitions of easily confused words) |
| Right pair, reversed | 1.2% | S5 (output rules) |
| Both objects in the human labels, pair not | 21.5% | S2 / S3 (drop weak spatial guesses); hand check needed |
| Uses an object not in the human labels | 26.0% | object naming (S6); hand check needed |

About a third of the wrong predictions could become right by fixing times and words: these are real fixes, not guesses. Almost half involve objects or pairs the humans did not label: we cannot tell how many are truly wrong without checking a sample by hand (planned: 75 predictions). Until then we should not chase precision there blindly.

# Part G. Version 4 (built, waiting for Aditi's run)

## G1. What it is (flag `--base_v4`, patch 0002)

1. **Aditi's agent with her tool prompts and long replies unchanged** (no relation list), **without the secretary call** (nobody reads the notebook). The only prompt change is the planner's focus line, which now also says "a longer window is cut to its first 4 s".
2. **The frame-gap time rule** (Part F3). **There is no fixed 2 s anywhere in version 4.** (`--no_frame_gap` turns the rule off, and the script also measures it offline as `v4_nogap`, so its exact share of any gain is always visible.)
3. **Honest focus** (kept from version 3).
4. For switches that need to know how often the tools mentioned a relation (S2, S3, S4): **one** secretary call per video at the end, instead of one per tool reply.
5. Versions 1-3 stay exactly as they were run (version 3 is still `--base_v2`), so all their results can be redone.

## G2. Expected results (offline, exact for the time rule)

| | V1 | V4 expected | V4 + S1 expected |
|---|---|---|---|
| Lenient recall @0.5 | 31.0 | ~35.6 | ~37.7 |
| Strict recall @0.5 | 20.6 | ~23.9 | ~24.4 |
| F1 (pooled) | 21.6 | ~25.3 | ~28.5 |
| F1 per video | 23.0 | ~26.8 | ~29.9 |
| Wrong guesses per video | 18.4 | ~17.8 | ~17.1 |
| Model calls per video | 13.25 | **~9.5** (28% fewer) | ~9.5 |

## G3. The switches, in order of the problem each targets

| Problem (Part C3, F7) | Switch | Extra calls |
|---|---|---|
| Wrong moment / never written (short actions, sparse photos) | **S9 fixed: time-based skim photos** (`--skim_frame_every 2 --skim_max_frames 24`: a 30 s skim gets 16 photos instead of 8) | 0 calls, more photos |
| | S7 scout / S8 learned photo placement, on top of S9 | 0 |
| Time off (boundaries) | frame-gap rule (in the base); S4 one-call checks of doubtful short actions (confirm, re-time or drop; never add) | at most +2 |
| Never written (renamed or merged objects) | S6 entity anchoring | about +3.75 |
| Wrong relation word | S10 word definitions | 0 |
| Spatial relations cut into pieces | S1 static prior | 0 |
| Weak guesses | S2 (spatial needs 3+ mentions), S3 (guard), S5 (no "others", direction) | 0 (+1 for the end-of-video secretary call) |

## G4. How every change will be judged (now built into `compare_runs.py`)

KEEP a change only if: **F1 per video goes up with its 95% range above 0**, **more human relations became right than wrong beyond luck** (flip test, p < 0.05, with "V1 run twice" as the luck level), and **wrong guesses per video do not go up**. Recall up from guessing more, or precision up from writing less, no longer passes. Cost: at most +2 calls per video, or at least 1 F1 point per extra call.

Checked on the runs we already have (F1 here is per video, one-to-one matching, as in Aditi's tables):

| Run vs V1 | F1 per video | F1 change | became right / wrong | wrong guesses per video | Decision |
|---|---|---|---|---|---|
| V1 (reference) | 20.6 | - | - | 18.4 | - |
| V1 again (luck) | 19.6 | -1.0 [-2.8, +0.8] | 62 / 61 (p = 1) | 19.2 (+0.8) | DROP |
| V2 old base | 20.3 | -0.3 [-2.1, +1.4] | 89 / 58 (p = 0.01) | 22.4 (+4.0 [+2.4, +5.6]) | DROP: F1 not up, more wrong guesses, +9.5 calls |
| V3 new base | 25.1 | +4.5 [+2.5, +6.5] | 58 / 62 (p = 0.8) | 12.1 (-6.3) | DROP: as many became wrong as right (it wrote less) |
| V1 + frame-gap rule (offline) | - | - | 52 / 8 (p = 0.000000005) | 17.8 (-0.7 [-0.9, -0.4]) | the kind of change that passes |

## G5. How it will be run (Aditi; `scripts/run_harness_v2.sh`, folder `output/dev4`)

1. **Step A4**: `v4_base` (1 agent run) and `v4_nogap` (offline), compared with V1 and V1 again (`compare4_base`).
2. **Step B4**: the photo switches first (`v4_s9_frames2s`, `v4_s7_scout`, `v4_s8_learned`), then `v4_s1_static` (offline), `v4_s10_defs`, `v4_s4_focus2`, `v4_s2_spatial3`, `v4_s3_guard`, `v4_s5_rules`, `v4_s6_anchored`; then `compare4_switches`.
3. **Step C4**: version 4 + every KEEP switch (`v4_best`).
4. **Step D4**: once on the 62 val videos (`val4`).

# Part H. Decisions log

| Date | Decision | Why |
|---|---|---|
| 27 Dec 2026 | Built the old base and switches; defined dev80 (80 videos); branch `claude/harness-switches` | Plan from the interp tests (Part B) |
| 28 Dec 2026 | Dropped forced focus, reply memory and name mapping; kept the guard as switch S3 | Exp 1 (Part D): cost almost doubled, precision did not improve, names were already right |
| 28 Dec 2026 | New base with in-reply list, 2 s time rule, honest focus; branch `claude/harness-v2` pushed to Aditi's repo | Cheaper, and the time rule was the biggest offline gain |
| 29 Dec 2026 | Drop the in-reply relation list; keep the agent's prompts exactly as Aditi's | Step A (Part E): it shortened the replies and lost 76 right relations |
| 29 Dec 2026 | Replace the fixed 2 s with the frame-gap rule | 2 s was a chosen number; the frame-gap rule uses only the agent's own photos and gives nearly the same gain |
| 29 Dec 2026 | Judge every change by F1 + flip test + wrong guesses | Recall alone rewards guessing; precision alone rewards writing less |
| 29 Dec 2026 | Fix S9 as time-based skim photos | The current S9 is capped at 8 photos and changes almost nothing |
| 29 Dec 2026 | Hold the Step B agent runs until version 4 is ready | They would test switches on a base we are dropping |
| 29 Dec 2026 | Version 4 built (patch 0002, same branch `claude/harness-v2`); no fixed 2 s in version 4 | Keep the mechanism (the agent's own photos), not a chosen number |
| 29 Dec 2026 | The comparison tool's default rule is now F1 + flip test + wrong guesses (`--rule f1`) | Checked on V1 again, V2 and V3: only real fixes pass |
| 29 Dec 2026 | In Step B4, run the photo switches first | They target the wrong-moment and never-written errors (Part F4) |

# Part I. Open questions and next tests

1. **Hand check of 75 "wrong" predictions** that use pairs or objects not in the human labels: how many are truly wrong, and how many are true but unlabelled?
2. **Do time-based photos (fixed S9) and S7/S8 find the 19% never written, and fix the wrong moments?** (Part F4 says they should, especially for short actions.)
3. **Does S4 (one-call checks) re-time and remove doubtful actions correctly**, and is it worth its +2 calls?
4. **Does S10 reduce wrong relation words** (talking to vs looking at, cleaning vs holding ...)?
5. **Version 4 run on dev80**: does it match the offline expectation (~35.6 lenient, ~9.5 calls)?
6. **Run-to-run luck**: with 80 videos, a change needs about +3 points to show as real. Promising switches may need a second run or more videos.
7. **Val (62 videos)**: run the best combination once at the end, against Aditi's val run (17.6 strict / 26.7 lenient).

# Part J. Words used

- **Frame / photo**: one still image from the video that the agent is shown.
- **tIoU**: time overlap divided by the total time covered by the two spans; "@0.5" means it must be more than half.
- **Lenient / strict**: same meaning accepted by a judge model / exact PVSG word needed.
- **Recall / precision / F1**: what share of the answer key we got / what share of what we wrote is right / both combined.
- **95% range [a, b]**: the likely size of the real difference; if both a and b are above 0, the gain is real.
- **p-value**: how likely a result is by luck alone.
- **Pooled**: all videos counted together, not averaged per video.
- **Flip test**: counting human relations that became right and became wrong between two versions.
- **Offline replay**: applying a rule that only changes the final answer to a finished run, with no new model calls.
- **Secretary call**: the hidden extraction call after each tool reply in Aditi's agent; the agent never reads its output.
- **Switch**: a change that can be turned on or off with a flag, tested alone on the base.
