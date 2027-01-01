---
title: "Version 7: an informed agent that chooses where to look, with fewer VLM calls"
subtitle: "1 Jan 2027. An idea only: nothing here is built yet. Parts A-D are the short version: the versions so far, what version 7 changes, the plan in four steps, and how the fixed pipeline became an informed agent. Parts 0-11 give every detail."
---

# How this document is organised

| Part | What it explains |
|---|---|
| A | **Where we are:** versions 1, 5 and 6 in short, with results |
| B | **What version 7 changes**, compared with versions 1, 5 and 6 |
| C | **The plan in four steps:** bug fixes, the offline signal test, version 7-lite, the full informed agent: the problems and how each step solves them |
| D | **From a fixed pipeline to an informed agent:** how code-only decisions were replaced by the new method |
| 0 | The idea on one page |
| 1 | What goes wrong now: the evidence behind version 7 (with a real video) |
| 2 | What the true relations look like, and why that needs two strategies |
| 3 | The version 7 idea, step by step (6 steps) |
| 4 | Worked example: what version 7 would do on the real video 1155 |
| 5 | What is really new, against what we already have (S7, S8) |
| 6 | Risks, and my view of the best strategy |
| 7 | Calls and frames per video |
| 8 | How we would test version 7 later |
| 9 | Decisions we still need to make |
| 10 | **Keeping the agent: code informs, the agent decides** (the informed agent, with a worked example and the key experiment) |
| 11 | Words used |

# Part A. Where we are: versions 1, 5 and 6 in short

All numbers are on the same 80 dev80 videos (action P/R/F1 and spatial recall at tIoU 0.5, lenient labels).

**Version 1: Aditi's agent** (built on VideoSeek)

- A text-only **planner** chooses one tool per step: **overview** (6 frames over the whole video; 4 if the video is 15 s or shorter), **skim** (a window longer than 4 s, 4/6/8 frames), **focus** (up to 4 s), **answer**.
- Frames inside every window are spread **evenly**.
- After every look, a **secretary** call writes triplets, only for the logs.
- The planner gets **no instructions** beyond one line per tool (its instruction file was never in the repository).
- **Result:** action 26.6 / 24.0 / **25.3**, spatial recall **34.2**, 13.3 calls and 27.7 frames per video.

**Version 5: our new base** (agreed with Aditi)

- No secretary call; no fixed time rule; overview with **8** frames; a direction line in the answer prompt ("adult holding cup", never "cup held by adult"); honest focus (the planner is told a long focus is cut to 4 s); a **never-seen-together check** (delete a relation whose two words never appear together in any reply); S4/S7/S8 as switches.
- **Result:** action 28.0 / 20.4 / **23.6**, spatial recall **32.8**, **8.6 calls** and 26.1 frames per video.
- **Decision: drop as a replacement** (recall fell 3.2 points). **Cause:** the planner skimmed less (2.25 skims per video against 2.7), so windows were longer and frames further apart.

**Version 6: Aditi's new prompts** (tested together with the S8 Phase 0 frames)

- The **first real planner instructions** (when to skim, when to focus, when to answer); the photo model is asked to flag unclear moments; people are described by their looks ("man in brown"); strict answer rules (no guesses, no padding).
- **Result:** action 15.8 / 7.8 / **10.4**, spatial recall **18.2**, 10.3 calls and 31.6 frames per video. **Decision: drop.**
- **Good:** the planner skimmed more (3.0 per video, shorter windows) and focused twice as often.
- **Bad:** the seen-together check deleted true relations because replies said "man" instead of "adult"; skim questions became narrow "Track [list]" lists; spans got shorter. This run changed the prompts **and** the frames at once, so the two cannot be separated yet.

**What all three share (the real problems):**

- the planner **never sees a frame**, and does not know where the picture changes or what is still unsure;
- it cuts the video into pieces, skims each once, and **answers when everything is "covered"**;
- it **rarely looks closely** (5 to 10 focus calls in 80 videos);
- actions seen in **one frame** are **deleted** by the code (27-30% of relations);
- **short actions are almost never found** (V5: 94% of true actions whose pieces are all under 5 s are never found with the right words).

# Part B. What version 7 changes, compared with versions 1, 5 and 6

| | V1 | V5 | V6 | **V7 (informed agent, Part 10)** |
|---|---|---|---|---|
| Who chooses the next step | planner (no instructions) | planner (no instructions) | planner (with instructions) | **the agent, with code's instruments** |
| Does the decider see frames? | no | no | no | **yes** (look and decide) |
| Does it know where the picture changes? | no | no | no | **yes: a change map** |
| Does it know what is still unsure? | no | no | partly (prose) | **yes: an evidence list** |
| Does it know the cost of a look? | no | no | no | **yes: a budget line** |
| How frames are chosen | even | even | S8 scores (in this run) | even backbone + **the agent picks windows and frame counts** |
| Tools | overview, skim, focus, answer | overview, skim, focus, answer | overview, skim, focus, answer | overview, **one `look` (many windows per call)**, accept, answer |
| Calls per step | 3 (planner, look, secretary) | 2 | 2 | **1** |
| Single sightings | deleted | deleted | deleted | **kept as short spans; listed as open** |
| Long states ("pillow on sofa") | cut at frame times | cut at frame times | cut shorter (no padding) | **joined across frames when seen in both and no break is reported** |
| Reply format | prose | prose | prose with first/last times | **a table: states per frame + actions with first/last times** |
| Calls per video | 13.3 | 8.6 | 10.3 | **about 3-5** |

# Part C. The plan in four steps

## Step 1. Bug fixes (cheap, almost certain gains)

These are mistakes in today's code, found while analysing V5 and V6. They affect every version, so they come first: without them no comparison is fair.

| Bug | What was happening | The fix | Expected gain |
|---|---|---|---|
| **1. Single sightings deleted** | when an action is seen in one frame, the answer writes a span like 19.2-19.2. The code keeps only spans where end > start, so it throws the span away, and the whole relation if it had no other span. About **42%** of all spans written are lost; **27-30%** of relations vanish (V1, V5, V6 alike). In video 1155 the deleted moments (19.2, 22, 23, 28.8, 62 s) sit inside true caressing and paw-shaking | turn a one-time span into a short span: out to the nearest frame where the action is clearly absent, or else half-way to the neighbouring frames | about **35** more true relations pass tIoU 0.5 in V5: roughly **+4 recall points** |
| **2. Seen-together check against V6's names** | the check looks for the exact word "adult" in the replies. V6's replies say "man", "woman", "person", so it deletes true relations: **6 per video** (V5: 1). In video 1011, "adult" appears 0 times, so 17 of 29 relations were deleted, 4 of them exactly true (adult carrying child, child sitting on adult, adult sitting on sofa, adult on floor) | let the check accept the usual names (adult = person, man, woman; child = kid, boy, girl, toddler, baby), or match by entity ID | in V6, **72** relations with the right words were deleted this way |
| **3. Questions cut at an apostrophe** (small) | "Track the person's hand ..." reaches the tool as "Track the person\\" | read escaped quotes correctly | 2-4% of calls |

**How we check them:** replay the saved answers of V1, V5 and V6 offline with the fixes and score them again. **No API calls.** The fixed scores become the fair base for everything after.

## Step 2. The offline signal test (no API cost)

**What it solves:** before spending money on new runs, it tells us whether a change signal really points at the moments we miss.

**How:** with the change score and the S8 score files we already have, and the true relations of dev80:

- (a) the share of true action starts and ends within 1.5 s of a detected peak, for 4, 6 and 8 peaks per video, against even frames with the same count;
- (b) the share of **short** true actions (under 5 s) that have a peak nearby. This is the key number: V5 never finds **94%** of them;
- (c) the share of true states that stay the same inside quiet stretches (so one frame per stretch is enough);
- each per source (VidOR, EPIC, Ego4D), because head-camera videos move all the time.

**Pass rule:** (a) and (b) clearly above even frames. If not, the signal is not good enough and we fix it first.

## Step 3. Version 7-lite (small steps inside today's agent)

**What it solves:** single sightings that are never checked (P3), long states cut short (P5), states and actions mixed in prose (P6), and it measures each new piece alone.

**How:** keep today's tools and planner, and add pieces one at a time, each as a switch tested against the fixed V5:

1. **structured replies:** states per frame, actions with first/last times;
2. **an evidence list:** every claim and its status (confirmed, seen once, start/end unknown), shown to the planner;
3. **a multi-window look:** several short windows checked in one call;
4. **a budget line:** looks and frames left;
5. **code merge rules:** join states across frames when seen in both and no break is reported; single sightings kept as short spans.

## Step 4. The full informed agent

**What it solves:** the same-state blind spot (P2), the planner's extra calls (P7), finding short actions (94% missed today), and the open question of whether an agent adds value at all.

**How:** everything from Step 3, plus:

- a **change map** (peaks, quiet stretches, camera motion) in every prompt;
- **one `look` tool** replacing skim and focus: the agent picks each window's range, number of frames and question;
- **look and decide:** one VLM call both sees the frames and chooses the next move (no separate planner call);
- the **key experiment:** a blind agent (fixed V5), a fixed pipeline (code decides) and the informed agent, all with the same signal and frame budget (Part 10.14).

# Part D. From a fixed pipeline to an informed agent

**The first design (Parts 3 and 4) let code make every choice:** which moments to check (fixed event rules), how many frames, when to stop. The VLM only described what it was shown. That is a **fixed pipeline**: it removes the agent, and with it any question about agents.

**Then we looked at what today's agent actually decides.** It copies the overview's times for 90% of its skim borders, cuts the video into equal pieces, answers when everything is "covered", and focuses 10 times in 80 videos. **It already behaves like a fixed rule.** The reason is not that agents are useless: it has **no information** (it never sees frames, does not know where things change or what is unsure), **no real options** (it must cover everything anyway) and **no cost** (it never knows what is left).

**The new method: code informs, the agent decides.**

| | Fixed pipeline (first design) | Informed agent (new method) |
|---|---|---|
| Change signal | code picks the peaks to check | code shows a **change map**; the agent decides which peaks matter |
| Open claims | code queues every single sighting | code keeps an **evidence list**; the agent decides what to check and what to accept (with a reason) |
| Frames per window | fixed (7 frames over 3 s) | the agent chooses (a long window with few frames, or a short one with many) |
| Grouping checks | fixed cap per call | the agent groups windows into one look within the **budget** |
| When to stop | when the event list is empty | the agent decides, and says why; code only enforces the hard budget |
| Safety | - | code keeps limits only: budget cap, single sightings never deleted, states joined only with evidence |

**One rule: code never chooses; it only measures, keeps the books and enforces limits.** Every choice is the agent's, and now every choice has real information behind it and a real cost.

**How we will know it was worth it:** the three-way comparison at the same budget (Part 10.14). If the informed agent beats the fixed pipeline, agents add real value; if it only ties, the gains come from the instruments, which is still a clear finding.

Part 10 explains this method in full, step by step, with a worked example.


# Part 0. The idea on one page

**Today (versions 1 to 6)** the planner decides every step: overview, then skims, maybe a focus, then answer. Inside each window the frames are spread **evenly** (or by the S8 scores in the last run). The planner never sees a frame; it only reads the text the photo model writes.

**Version 7** changes three things:

1. **Choose frames by a cheap change signal, not evenly.** Before any VLM call, compute a number for every moment of the video that says how much the picture changed. Quiet stretches (**plateaus**) need only one or two frames; moments of change (**peaks**) get several frames close together. This costs **no VLM calls**.
2. **Let code, not the planner, decide what to look at next, and check many moments in one call.** The code keeps a list of "events to check" (every peak, every single sighting, every change of state) and sends all of them to the VLM in **one or two calls**, instead of one call per window.
3. **Ask the VLM for a table, not prose, and let code build the final graph.** The VLM returns (a) the states it sees in each frame (who is on, in, next to what) and (b) the actions it sees, with first and last frame times. Simple code rules then join and trim the time spans.

**What it should fix:** short actions that fall between frames; actions seen in one frame only; long, constant relations (like "pillow on sofa") that get cut short; and the number of calls.

**Calls per video:** version 5 makes **8.6** calls, and half of them (4.3) are the planner thinking in text. Version 7 aims at **2 to 4**.

**What we already have for it:** the change signal is exactly what S7 (Aditi's change peaks) and S8 (our trained frame scorer) produce. In S8 Phase 0, the simple change score found action boundaries as well as the trained model (0.492 against 0.502), and both were far better than even spacing (0.318).

**The biggest risks:**

- "holding" is **40%** of all true actions and is long and quiet, so it makes **no peak**;
- in head-camera videos (half of dev80) the camera moves all the time, so **peaks are everywhere**;
- packing many frames into one picture makes each frame **small**;
- code rules that join time spans can **invent** long, false spans.

**My view of the best strategy (Part 6):** a **hybrid**:

- an **even backbone** of frames (so nothing is blind) plus **extra frames around change peaks**;
- code decides the events (Part 3), **or better, the agent decides them with code's help (Part 10)**;
- **batch** the event checks into one or two calls;
- **structured** answers from the VLM;
- **code** to merge the spans.

And **fix the two bugs first** (single sightings deleted, the seen-together check and V6 names), or every comparison is unfair.

**But a pipeline where code makes every choice is no longer an agent.** Part 10 shows how to keep the agent in charge: code only **measures** (a change map) and **keeps track** (an evidence list of open claims, and the budget); the agent makes **every** choice, ideally in the same call that looks at the frames. The key experiment then compares a blind agent, a fixed pipeline and this informed agent at the same frame budget.

# Part 1. What goes wrong now

## 1.1 The current loop

```
overview (8 frames over the whole video)  ->  photo model writes text with times
      |
      v   the planner reads the text (it never sees frames)
part of the video not skimmed yet?   -> skim that part     (question: "Track X, Y, Z")
something unclear in a reply?        -> focus there, 4 s   (question: "When does X stop?")
everything skimmed?                  -> answer (writes the graph from all replies)
      |
      v
code cleans the graph (deletes spans with end = start; V5+: seen-together check)
```

Every step costs **two calls**: one for the planner (text only) and one for the tool (frames + text).

## 1.2 A real video: 1155 (86.6 s, a boy and a dog), version 6

| Step | Call | Why (the planner's own words) |
|---|---|---|
| 1 | overview | start. Reply: "0-28.8 s petting; gap 28.8-57.6 not shown; 57.6 sitting back; 79-80 hugging; gap 80-83; 83 sitting" |
| 2 | skim 28.8-57.6 | "large gap where he goes from petting to sitting back" |
| 3 | skim 57.6-79.0 | "21.4 s gap where he goes from sitting back to leaning over the dog" |
| 4 | skim 0-28.8 | "the overview only sampled 0.0 s and 28.8 s". Reply: "hugging at 19.2 s (single sighting); holding paw at 22 s, 23 s" |
| 5 | focus 79-83 | "4 s gap where he goes from hugging to sitting upright". Reply: "hugging until 80.6 s, sitting upright from 81.8 s" |
| 6 | answer | "all phases from 0 to 86.6 s covered" |

![Real data. Blue: the true child-dog actions. Orange bars: what version 6 kept. Orange x: actions the photo model saw in one frame, which the code deleted.](v7_figs/fig_1155.png){width=100%}

**What the picture shows:**

- The boy **caresses the dog 5 times** and **shakes its paw 3 times**, each for 2 to 4 s.
- The skims saw some of these moments **once each** (19.2, 22, 23, 28.8, 62 s). Each was written as a span with one time, and the code **deleted** all of them.
- The planner never asked for a focus on them; its only focus was on the change the overview had flagged (79-83 s).
- Result: **0 of the 3 true child-dog actions** were found. The 2 relations scored right were "dog lying on floor" and "child sitting on floor".

## 1.3 Eight problems, with the numbers

| # | Problem | What we saw | Numbers (dev80, 80 videos) |
|---|---|---|---|
| P1 | **The overview guesses continuity** | from frames at 0 and 28.8 s it wrote "0-28.8 s petting" | - |
| P2 | **Same-state blind spot** | if the frames at both ends of a gap look alike, nothing inside is checked closely. Sitting, hugging, sitting looks like "sitting" | video 1155: 8 of the 9 true action pieces were never focused |
| P3 | **Single sightings are never focused** | the skim reply says "single sighting", the planner moves on | V6: "single sighting" written **63** times; only **10** focus calls in all 80 videos |
| P4 | **Single sightings are deleted by code** | a span like 19.2-19.2 is thrown away (end must be > start); the relation goes if it had no other span | about **42%** of all spans written (V5 41.5%, V6 42.2%); **27-30%** of relations vanish completely (V1, V5, V6 alike) |
| P5 | **Spans start and end only at frame times; long relations are cut short** | "pillow on sofa" 6.6-37 against the truth 0-61 (tIoU 0.498) | 241 of 349 true spatial relations last **90% or more** of the video; V6's median span covers **16%** of the video (V5 29%) |
| P6 | **States and actions mixed in prose** | "sitting" (a state) and "hugging" (an action) are in the same sentences; the answer step must untangle them | - |
| P7 | **Half of all calls are the planner** | the planner writes text before every tool call | V5: 8.6 calls = 4.3 planner + 4.3 tools; V6: 10.3 = 5.1 + 5.1 |
| P8 | **Even frames miss short actions; peak frames cost long ones** | Phase 0 photo test, 16 frames | best-case short-relation overlap: even 6.4%, around peaks ~13%; all relations: even 45.0%, peaks ~41% |

**Not version 7's job (these are bugs, to fix first):**

- the seen-together check deletes true relations when replies say "man" or "woman" instead of "adult" (V6: 6 per video, against 1 in V5);
- a question with an apostrophe gets cut off (2-4% of calls).

# Part 2. What the true relations look like

All 930 true relations in dev80, split by kind (the spatial words are: beside, in, in front of, next to, on, over, hanging from, lying on, sitting on, standing on, wearing; everything else is an action):

| | Spatial (states) | Actions |
|---|---|---|
| Relations | 349 | 581 |
| Pieces shorter than 3 s | 7% | **35%** |
| Pieces of 3-5 s | 5% | 15% |
| Pieces of 5-15 s | 7% | 27% |
| Pieces of 15 s or more | **81%** | 23% |
| Last 90% or more of the video | **241 of 349** | 38 of 581 |
| Happen 2 or more times (2+ pieces) | 23 | **169** |
| Most common | on, next to, in, standing on | **holding 233 (40%)**, opening 54, touching 44, closing 41 |

**Short actions are almost never found today.** In V5, 243 of the 259 true actions whose pieces are all under 5 s (**94%**) are never found with the right words, against 178 of 322 longer ones (55%). The most-missed short ones are quick, visible movements: opening (48), closing (40), short holding such as picking up (57), touching (26). These change the picture, so they make peaks: exactly where version 7 puts its dense windows.

**The lesson behind version 7:** there are two very different kinds of relation.

- **States** are long and constant: one frame in each quiet stretch is enough to see them, and the span should simply run from start to end of that stretch.
- **Actions** are often short and repeated: they need frames close together **at the moment they happen**, to find where they start and end.

One even spacing of frames cannot serve both well. Version 7 uses a different strategy for each.

**A warning from the same table:** "holding" is the most common action, and it is usually **long and quiet**. Picking up and putting down make a peak; holding itself does not. So peaks mark the **ends** of an action, not the action itself.

# Part 3. The version 7 idea, step by step

## 3.1 Step 1: the change signal S(t) (no VLM call)

**What it is.** A number for every moment of the video, 2 to 4 times per second, saying **how much the picture changed** since the moment before. Low = nothing happening; high = something moved, appeared or left.

**How it can be computed** (all are cheap and need no VLM):

| Option | What it measures | Cost | Notes |
|---|---|---|---|
| Pixel difference | how many pixels changed | tiny | fooled by light changes and camera motion |
| Picture-meaning distance | distance between CLIP/SigLIP vectors of two frames: $S(t) = 1 - \cos(e_t, e_{t-1})$ | small (GPU helps) | ignores small pixel noise; sees "what" changed |
| Motion (optical flow) | how much and where things move | medium | can separate **camera** motion from **things** moving |
| Object boxes | a small detector: boxes appearing, leaving, moving, hands touching objects | medium | closest to "relations"; misses unknown objects |

**We already compute all four** in S8: group A (CLIP picture + change), group B (motion, with camera against things), group C (objects and hands), group D (cuts and position). S7's change peaks use the same idea without training.

**Plateaus and peaks.** Quiet stretches are **plateaus**; sharp rises are **peaks**. A peak is a local maximum above a threshold (in our code: the window's mean plus half a spread), with peaks at least 2 s apart.

![Toy example with made-up numbers. Grey areas are plateaus. The three rows below show which frames each method picks.](v7_figs/fig_signal.png){width=100%}

**What the toy picture shows:**

- **Even frames** (top row) land on the "stands up" peak by luck and **miss** the "picks up cup" moment (frames at 17.1 and 21.4 s).
- **Version 7** puts 7 frames, half a second apart, around each real peak, and keeps an even **backbone** so every plateau is still seen.
- The **camera shake** at 24 s is also a peak, but no tracked person or thing changes there, so Call 1 drops it.
- **Holding the cup** (25-30 s) is a plateau: no peak, only the backbone frame at 30 s sees it.

**What S8 Phase 0 already told us about this signal** (finding action boundaries in dev80; average precision, higher is better):

| Method | Boundary AP |
|---|---|
| Even spacing | 0.318 |
| Simple change score (no training) | **0.492** |
| Trained S8 model (PVSG only) | **0.502** (a tie with the change score) |
| S8 model with shuffled labels (sanity check) | 0.366 |
| S8 model with position only (sanity check) | 0.379 |

So a cheap change signal is already a good boundary finder. The trained model will matter only if VidOR training makes it clearly better.

## 3.2 Step 2: choose the frames

Two kinds of frames, for the two kinds of relation:

| Frames | Where | How many | What they are for |
|---|---|---|---|
| **Backbone** (my addition) | evenly, both ends included | about one every 7-8 s (8 for a 60 s video) | nothing is ever blind; quiet actions like holding and looking at |
| **Plateau frames** | the middle of each plateau | 1 (2 if the plateau is long) | the states that hold in that stretch |
| **Event frames** | around each peak: from 1.5 s before to 1.5 s after, 2 per second | 7 per event | where an action starts or ends |

In practice the backbone and plateau frames can be the same frames (choose the backbone points, then nudge each to the middle of its plateau). This is almost the S7/S8 rule we already use ("half evenly, both ends included; then two frames 0.5 s either side of each peak"); version 7 makes the event windows **wider and denser** (7 frames over 3 s instead of 2 frames 1 s apart).

**Example budget for a 60 s video:**

| Part | Frames |
|---|---|
| Backbone / plateau frames | 8 |
| 4 events x 7 frames | 28 |
| **Total** | **36** (V5 sends 26 per video, V6 32) |

## 3.3 Step 3: Call 1, the state map (overview)

**Input:** the backbone/plateau frames (about 8), each labelled with its time, plus the list of peak times from Step 1.

**What the VLM must return (a table, not prose):**

1. **Entities with fixed IDs and looks:** E1 = boy (blond, dark blue t-shirt), E2 = dog (large, white), E3 = sofa (grey), E4 = floor (beige carpet). Every later call uses these IDs. This also fixes the "man" against "adult" naming problem: the code knows E1's category is "child".
2. **States in each frame:** for each frame time, the spatial triplets it shows, for example "0.0 s: E2 lying on E4; E1 sitting on E4; E1 next to E2".
3. **Which peaks matter:** for each peak, does a tracked entity change there? (keep, or drop as camera shake, a cut, light).

**Example of the expected output** (illustrative):

```
{"entities": [{"id": "E1", "category": "child", "looks": "blond boy, dark blue t-shirt"},
              {"id": "E2", "category": "dog", "looks": "large white dog"}, ...],
 "states": [{"t": 0.0, "triplets": [["E2","lying on","E4"], ["E1","sitting on","E4"]]}, ...],
 "peaks":  [{"t": 19.5, "keep": true,  "why": "E1 leans onto E2"},
            {"t": 47.0, "keep": false, "why": "camera moves, nobody changes"}]}
```

## 3.4 Step 4: code builds the list of events to check (the "focus queue")

No VLM call. The code adds an event for:

| Rule | Event window |
|---|---|
| (a) every **kept peak** | 1.5 s before to 1.5 s after the peak |
| (b) every **single sighting** of an action in any reply | 1.5 s before to 1.5 s after the sighting |
| (c) every **state that differs** between two neighbouring backbone frames with **no peak** between them (a slow change) | the gap between the two frames, checked by halving it (look at the middle frame, then the middle of the half that changed) |

Then: join events that overlap; sort them by strength; cap the number per call (for example 4 to 6). This replaces the planner's judgement ("does this gap need a focus?") with a fixed rule, so problems P2 and P3 cannot happen silently.

## 3.5 Step 5: Call 2, check all events at once (batching)

Instead of one focus call per event, **all events go into one call** (two if there are many). Two ways to send the frames:

| Way | How | Calls | Detail per frame | Risk |
|---|---|---|---|---|
| **A. Many images, one call** | send the frames as separate images, grouped by text labels: "[EVENT A, 17.7-20.7 s] ..., [EVENT B, 21.0-24.0 s] ..." | 1 | full size | needs a model that takes many images per call (ours takes 8 per skim today) |
| **B. Contact sheets (grids)** | paste 9 or 12 frames into **one** picture, with the time printed in each corner | 1 | each frame shrinks to about a third of its width | small hands and objects get hard to see; the model must read the printed times correctly |

![Mock-up of a contact sheet: three events, three frames each, in one picture.](v7_figs/fig_sheet.png){width=75%}

**What the VLM must return for each event:**

- **actions with exact bounds:** "E1 caressing E2: first frame 16.0 s, last frame 19.5 s; clearly absent at 15.5 s and 20.0 s";
- **state changes:** "E1 sitting on E4 stops at 19.0 s, E1 leaning over E2 starts at 19.0 s";
- **nothing happened:** if the event was noise.

## 3.6 Step 6: code builds the final graph (no VLM call)

| Rule | What it does | Example |
|---|---|---|
| 1. **Join states** | a state seen in two neighbouring frames, with no event saying it broke between them, is joined into one span; it runs to the edges of the first and last plateau where it is seen | "pillow on sofa" seen at every backbone frame becomes 0-61 s, not 6.6-37 |
| 2. **Bracket actions** | an action's span runs from its first to its last positive frame inside its event window (optionally out to halfway to the nearest clear absence) | "caressing" 16.0-19.5 s |
| 3. **Never delete a single sighting** | if only one frame shows it, the span runs halfway to the neighbouring frames (or to the nearest clear absences) | 19.2 s becomes about 18.9-19.5 s |
| 4. **Fallback call** (rare) | a state changed between two plateaus with no event explaining when: one extra call with the middle frames (halving) | slow posture changes |
| 5. **Stop rule** | finished when the event list is empty; no planner decides "covered" | - |

## 3.7 The whole version 7 flow

```
video
  |  Step 1: change signal S(t), 2-4 values per second        (no VLM call)
  v
plateaus + peaks
  |  Step 2: backbone/plateau frames + event frames            (no VLM call)
  v
Call 1  state map: entities with IDs, states per frame, which peaks matter
  |  Step 4: code builds the event list                        (no VLM call)
  v
Call 2  all events at once (1-2 calls): action bounds, state changes
  |  Step 6: code joins states, brackets actions, keeps single sightings
  v
(rare) fallback call for a slow change with no peak
  v
final scene graph                       VLM calls per video: 2 to 4
```

# Part 4. Worked example: video 1155 under version 7

**Important:** the real change signal for this video is in the S8 score files on the server; it is not in this document. The peak times below are **illustrative**, placed where the true actions start and end, to show how the steps would run. The true relations are real.

**Step 1, signal.** The boy is busy almost all the time: the true actions have **18 start/end times** in 86.6 s (1.8, 4.2, 6.2, 8.8, 15.6, 19.8, 21.6, 25.0, 25.4, 29.0, 35.6, 38.4, 43.0, 46.0, 60.0, 62.8, 78.0, 81.0). With peaks at least 2 s apart, a good signal would show about **15 to 17 peaks**.

**Step 2, frames.** Backbone: 12 frames, one every ~7.9 s (0, 7.9, 15.7, ... 86.6). Events: if we cap at 6 events, only the 6 strongest peaks get 7 frames each (42 frames). Total 54 frames.

**Step 3, Call 1.** Entities: E1 boy (child), E2 dog, E3 sofa, E4 floor. States seen in all backbone frames: E2 lying on E4, E1 sitting on E4 (except around 79-81), E1 next to E2. Peaks: all kept (the boy and dog change at each).

**Step 4, events.** The 6 strongest peaks, plus every single sighting from Call 1 (for example the boy touching the dog's paw in the 23.6 s backbone frame).

**Step 5, Call 2.** For each event: the action with bounds, for example "E1 shaking hand with E2: 21.5-25.0 s", "E1 caressing E2: 16.0-19.5 s".

**Step 6, merge.** "E2 lying on E4" 0-86.6 and "E1 sitting on E4" 0-86.6 (with a short break while he leans over), so tIoU near 1.0 for both, as today. Each action gets one span per event.

**What it would fix here, compared with version 6:**

| True relation | Version 6 | Version 7 (if the steps work as described) |
|---|---|---|
| shaking hand with (3 times) | 0 found (sightings at 22, 23, 62 s deleted) | the pieces whose peaks are among the events, with real bounds |
| caressing (5 times) | 0 (sightings at 19.2, 28.8 s deleted; 79-80.6 called "hugging") | the pieces among the events |
| touching (35.6-38.4) | 0 | found if its peak is among the events |
| lying on / sitting on floor | right | right |

**Where it would still struggle, on this same video:**

- **18 boundaries but only 6 events per call:** the cap would leave several pieces unchecked. The cap must grow with how busy the video is (more events, or a second Call 2), which costs frames.
- **Two pieces of one action:** tIoU counts all pieces of a relation together, so finding 2 of caressing's 5 pieces perfectly still gives under 0.5.
- **Words:** the VLM may still say "hugging" or "petting" where the truth says "caressing". The lenient judge accepts some of these and not others; version 7 does not change that.

# Part 5. What is really new, against what we already have

| Part of version 7 | Do we have it? | Where |
|---|---|---|
| Change signal S(t) | **yes** | S7: `--frame_select scout` (built-in change peaks); S8: `--frame_select scores` (trained score files) |
| Frames around peaks | **yes, partly** | S7/S8 rule: half evenly (ends included), 2 frames 0.5 s either side of each peak (peaks 2 s apart), fill the biggest gaps |
| Even backbone | **yes** | the "half evenly" part of the same rule |
| No planner; code decides what to check | no | today the planner decides every step (pure ReAct) |
| Event list from rules (peaks, single sightings, slow changes) | no | today focus happens only when the planner chooses it (10 times in 80 videos) |
| Many events in one call | no | today one window per call |
| Contact sheets | no | - |
| Fixed entity IDs from the first call | only as a switch | `--entity_anchored` exists, off in all V5/V6 runs |
| Structured output (states per frame, actions with bounds) | partly | V6 asks for first and last times, but still as prose |
| Code merge rules | partly | today: join spans closer than 1.5 s; V5's seen-together check |

**Two ways to build it, from small to large:**

| | Version 7-lite | Version 7-full |
|---|---|---|
| Tools | keep overview, skim, focus, answer | replace them with Call 1, Call 2 and code |
| Planner | kept for skims, or replaced by a fixed even plan | removed |
| Frames | S7/S8 rule as today | backbone + wider, denser event windows |
| New parts | structured skim output; code event list (every single sighting and state change goes to focus automatically, batched); stop rule; code merge | everything in Part 3 |
| Calls | about 5-7 | 2-4 |
| Risk | low: small steps, each testable against V5 | higher: many changes at once |

7-lite is a safer first step: each piece can be switched on alone and measured, as we did with S1-S10.

# Part 6. Risks, and my view of the best strategy

| # | Risk | Evidence | What would reduce it |
|---|---|---|---|
| R1 | **Quiet actions make no peak** | "holding" is 233 of 581 true actions (40%); 50% of action pieces last 5 s or more | keep the even backbone; treat peaks as **action ends** (pick up, put down), and let Call 1 report actions seen in backbone frames too |
| R2 | **Head-camera videos have peaks everywhere** | 40 of 80 dev80 videos are EPIC or Ego4D; in Phase 0, EPIC was the hardest source (best-case overlap 17.9% even with even frames, against 70% for VidOR) | use motion **of things**, not of the camera (S8 group B separates them); let Call 1 drop peaks where no tracked entity changes |
| R3 | **Busy videos have more peaks than the event budget** | video 1155: 18 true boundaries in 86.6 s | the number of events grows with the number of strong peaks, with a hard frame cap per video |
| R4 | **Small frames in contact sheets** | a 3 x 3 grid shrinks each frame to about a third of its width | prefer way A (many images in one call); use grids only if the model limits images per call; test both on the same frames |
| R5 | **Joining states can invent long false spans** | our versions 2-4 widened every span by a fixed 2 s rule; version 5 dropped it so the times are the agent's own | join only when both neighbouring frames show the state **and** no event between them reports a break; log every joined span so it can be checked offline |
| R6 | **Fewer calls but more frames** | the example budget is 36 frames for 60 s (V5: 26) | always compare at a **matched frame budget**, as the S7/S8 runs do (`--frame_budget matched`) |
| R7 | **No follow-up on surprises** | a fixed pipeline cannot ask a new question when something unexpected appears | the fallback call; or keep a small planner step at the end (7-lite) |
| R8 | **Ground-truth style** | words like "others" and scenery like "sofa on floor" | not fixable by frame choice; measure it separately so it does not hide gains |

**My view of the best strategy for choosing frames (the question you asked):**

1. **Never only peaks.** Half of the frame budget stays **even** (both ends included). Long states and quiet actions need it, and it protects head-camera videos.
2. **The other half goes to change peaks**, using the **simple change score first** (it tied the trained model in Phase 0, and costs nothing to train); switch to the S8 model only if the VidOR-trained version beats it clearly.
3. **Peaks are where actions start and end.** Spend event frames densely around them (2 per second over 3 s), not one frame at the peak.
4. **Every single sighting becomes an event** (rule b). This one rule fixes P2, P3 and P4 together.
5. **Remove the planner calls.** They are half of all calls, and the planner's habit (cut into equal pieces, answer when covered) adds little for a task where the goal is always "every relation".
6. **Batch events** into one call with separate images (way A); test grids only as a fallback.
7. **Fix the two bugs first** and re-score V1, V5 and V6 offline, so version 7 is compared against a fair base.

# Part 7. Calls and frames per video

| Version | VLM calls per video | Of which planner (text only) | Frames per video | Action F1 @0.5 | Spatial recall @0.5 |
|---|---|---|---|---|---|
| V1 (Aditi's agent) | 13.3 | 4.8 (+3.8 secretary calls) | 27.7 | 25.3 | 34.2 |
| V5 base | 8.6 | 4.3 | 26.1 | 23.6 | 32.8 |
| V6 + S8 Phase 0 frames | 10.3 | 5.1 | 31.6 | 10.4 | 18.2 |
| **V7-lite (planned)** | about 5-7 | 0-3 | matched to V5 (~26-32) | - | - |
| **V7-full (planned)** | **2-4** | **0** | matched (~26-36) | - | - |

(V1 also makes a secretary call after every look, which writes triplets only for the logs; version 5 removed it.)

# Part 8. How we would test version 7 later (no code now)

| Stage | What | VLM calls | Pass rule |
|---|---|---|---|
| 0 | **Fix the two bugs** (single sightings kept as short spans; seen-together check accepts person/man/woman for adult and kid/boy/girl for child); **re-score V1, V5, V6 offline** with the saved answers | none | - (this becomes the fair base) |
| 1 | **Signal tests on dev80**, with the change score and the S8 score files: (a) share of true action starts/ends within 1.5 s of a detected peak, for 4, 6, 8 peaks per video; (b) share of true short actions (under 5 s) that have a peak nearby; (c) share of true spatial relations that do not change inside a plateau; each per source (VidOR, EPIC, Ego4D) | none | (a) clearly above even spacing at the same frame count |
| 2 | **Small VLM tests, 20 videos:** (a) the same frames as separate images against as a contact sheet; (b) does the structured output parse; (c) are bounds in event windows correct | about 40-60 | grids lose no more than a few points, or we use separate images |
| 3 | **Full dev80, matched frame budget:** V7-lite (then V7-full) against the fixed V5; then switch parts off one at a time (even frames in V7; no event list; LLM answer instead of code merge); then **blind agent, fixed pipeline and informed agent** at the same budget (Part 10.14) | 2-7 per video | the version 5 rule: action F1 @0.5 up with its interval above 0, flips beyond luck, spatial recall not lower, call budget |
| 4 | **Tuning sets** (VidOR tune40, VidVRD tune40), then the **final test once** (PVSG val, VidOR test200, VidVRD 200, SVG2test) | as stage 3 | frozen settings, no choices on test |

Stages 0 and 1 cost no VLM calls and can be done first; they tell us whether the signal is good enough before any money is spent.

# Part 9. Decisions we still need to make

| Question | Options | My suggestion |
|---|---|---|
| Frame budget per video | fixed (for example 32), or by length | matched to V5 at first, so the comparison is fair |
| Signal | change score, or S8 model | change score first; S8 after VidOR training if it wins clearly |
| Event window | width and density | 3 s at 2 frames per second (7 frames) |
| Events per call | 4, 6, or by peak count | by peak count, with a hard frame cap |
| Many images or grids | A or B | A; B only if the model limits images per call |
| Who decides | code (fixed pipeline) or the agent | the agent, with code's instruments (Part 10): Way A (informed planner) first, then Way B (look and decide); compare with the fixed pipeline at the same budget |
| Joining rule for states | strict (both frames + no break) or loose | strict, logged |
| Single sightings | half the gap to the neighbouring frames, or to the nearest clear absence | nearest clear absence when the VLM gives it, else half the gap |

# Part 10. Keeping the agent: code informs, the agent decides

## 10.1 The problem with Parts 3 and 4

In the version 7 described so far, **code makes every choice**: which moments to check (the event rules), how many frames, when to stop. The VLM only describes what it is shown. That is a **fixed pipeline**, not an agent. If we build it, there is no reason to call it an agent, and no research question about agents is left.

So the real question is: **what should an agent decide that code cannot?**

## 10.2 What today's agent actually decides

Before adding anything, look at what the planner does today. The numbers come from the saved runs on dev80:

| Habit | Evidence |
|---|---|
| **Copies the overview's times as skim borders** | V6: 433 of 482 skim start/end times (90%) are times the overview mentioned; 44 are 0 s; only 5 are its own choice |
| **Cuts the video into equal pieces** | V5: the first skim covers about half the video in 51 of 80 videos; "half" appears in 96 skim thoughts |
| **Answers when everything is "covered"** | V5: 77 of 80 answer thoughts say the whole video was covered |
| **Rarely looks closely** | 10 focus calls in 80 videos (V6); 5 (V5) |
| **Asks the same kind of question every time** | V6: 234 of 241 skim questions are "Track [list]"; 85% of their words come from the overview |

**So today's agent already behaves like a fixed rule, just a worse one.** Version 7's code would not be removing a working agent. It would be replacing an agent that, in practice, makes no real decisions.

## 10.3 Why the agent makes no real decisions

An agent's choices only matter if three things are true. Today none of them is:

| What an agent needs | Today |
|---|---|
| **Information that changes the best choice** | it never sees a frame; it does not know where the picture changes; it does not know which claims are still unsure. It only reads prose written by another call |
| **Choices that lead to different results** | it must cover the whole video anyway, so cutting it into halves or thirds looks equally good to it |
| **A cost for each choice** | it is never told how many looks or frames are left, so it has no reason to prefer one look over another |

With no information, no real options and no cost, any agent ends up following a habit. That is what we see.

## 10.4 The principle: code measures and keeps track; the agent judges and chooses

The fix is to move code from **deciding** to **informing**:

| Code does (measuring and bookkeeping; never chooses) | The agent does (judgement; every choice) |
|---|---|
| computes the change signal and shows it as a **change map** | decides **which peaks matter** for this video ("24 s is a camera shake: skip") |
| keeps an **evidence list** of every claim and its status | decides **which open claims are worth checking** and which to accept |
| shows the **budget**: looks and frames left | decides **how to spend it** ("busy video: spend everything on the boy and the dog") |
| offers a **multi-window look** tool | decides **which windows to check together**, how many frames each gets, and what to ask |
| applies **safety rules** (below) | resolves **who is who** and **conflicting replies** |
| builds the graph from the evidence list at the end | decides **when to stop**, and says why |

**One rule to remember: code never chooses; it only measures, keeps the books and enforces limits.**

## 10.5 The three instruments the agent gets

These are pieces of text that code writes into the agent's prompt at every step. They cost no VLM calls.

**(a) The change map.** A short summary of the change signal (Part 3, Step 1):

```
CHANGE MAP  (from the change score; no model call)
strong peaks (s): 2.0 4.2 6.2 9.0 15.8 20.0 22.0 25.2 29.0 35.8 38.5 43.0 46.0 60.2 62.8 78.2 81.0
weak peaks (s):   51.0 70.4
quiet stretches:  46.5-59.8 (13 s), 63.2-77.8 (15 s)
camera motion:    low all video (camera does not move)
```

It tells the agent **where** things probably start or stop, including inside stretches whose two ends look the same (problem P2).

**(b) The evidence list.** Every claim the looks have made, with its status. The VLM returns its findings as a table (Part 3, Step 5); code files each finding here and updates its status:

| Status | Meaning |
|---|---|
| **confirmed** | seen in 2 or more frames, with a first and last time |
| **seen once** | seen in one frame only; start and end unknown |
| **start/end unknown** | seen, but the frames around it do not show where it begins or ends |
| **conflict** | two looks disagree (one says holding, one says not) |
| **accepted** | the agent closed it without looking again, with a reason |

```
EVIDENCE LIST  (after look 2, shortened)
ID  claim                         status             time (s)          from
R1  E2 lying on E4 (floor)        confirmed          0-86.6            all backbone frames
R2  E1 sitting on E4              confirmed          0-78.0, 81.8-86.6 backbone + look 2
R3  E1 caressing E2               confirmed          16.0-19.5         look 2, window A
R4  E1 shaking hand with E2       confirmed          21.5-25.0         look 2, window B
R5  E1 touching E2                seen once          62.0              look 1
R6  E1 caressing E2               start/end unknown  near 43-46        look 1
OPEN: R5, R6; strong peaks not yet checked: 43.0, 46.0, 60.2, 62.8
```

It gives the agent a memory of **what is still unsure**, so single sightings (P3) can no longer be forgotten.

**(c) The budget line.**

```
BUDGET: 1 look and 18 frames left (of 3 looks / 64 frames for this video)
```

It gives every choice a **cost**, so the agent has to choose what matters most.

## 10.6 The tools the agent can use

| Tool | What it does | Cost |
|---|---|---|
| `overview()` | the first look: code picks the backbone frames (even, both ends; Part 3, Step 2); the VLM returns entities with IDs and the states in each frame | 1 look, about 8 frames |
| `look(windows, questions, frames)` | checks **up to 6 windows in one call**; the agent chooses each window (any length), its question, and its number of frames (4 to 8) | 1 look, the frames it asks for |
| `accept(id, reason)` | closes an open claim without looking (for example "a paw touch lasts under 1 s; one frame is enough") | free, but logged |
| `answer()` | stops; code builds the graph from the evidence list | free |

`look` replaces both skim and focus: a long window with few frames is a skim; a short window with many frames is a focus. The agent decides which it needs.

## 10.7 The decisions the agent makes, and what it uses for each

| Decision | Information it uses | Example |
|---|---|---|
| Which peaks to check | change map + the entities from the overview | in a head-camera kitchen video, skip peaks where only the camera moves; in 1155, check the boy-dog peaks |
| What to check first | evidence list + what is most often missed | single sightings of actions before states that are already confirmed |
| How many frames per window | how fast the action is | paw shake: 8 frames over 3 s; slowly sitting down: 4 frames over 6 s |
| Which windows to group | budget | two windows 3 s apart go into one look |
| What to ask | entity IDs + the open claim | "When does E1 start and stop caressing E2?" |
| Check or accept | how strong the evidence is + budget | accept a one-frame paw touch as a short span; check a one-frame "holding" (it may be long) |
| Who is who | entity list + looks | "the man in brown" is E1, an adult |
| When to stop | open claims against the budget | stop when what is left is only states already confirmed elsewhere |

None of these can be written as a simple fixed rule without losing something; each one depends on **what this video is**.

## 10.8 Safety rules code keeps (limits, not choices)

| Rule | Why |
|---|---|
| hard cap on looks and frames per video | the agent cannot overspend |
| a single sighting is **never deleted**: it becomes a short span (to the nearest clear absence, else half-way to the neighbouring frames) | fixes P4 in every case |
| a state is joined across frames only if it is seen in both neighbouring frames and no look reports a break | stops invented long spans (risk R5) |
| the seen-together check uses **entity IDs**, not words | fixes the "man" against "adult" bug |
| windows outside the video are refused | - |
| every agent decision is logged with its reason | so we can study what the agent did, offline |

## 10.9 Two ways to build the informed agent

**Way A: informed planner.** Keep today's structure: a text-only planner call, then a look. The planner now also reads the change map, the evidence list and the budget.

**Way B: look and decide.** **One VLM call looks at the frames and also decides the next move.** It gets the frames, the change map, the evidence list and the budget; it returns what it sees **and** what to do next. There is no separate planner call.

| | Way A: informed planner | Way B: look and decide |
|---|---|---|
| Who decides | a text model that reads summaries | the model that **sees the frames** |
| Calls per step | 2 (planner + look) | **1** |
| Calls per video (estimate) | about 6-8 | **about 3-5** |
| Change from today's code | small | larger |
| Risk | the planner still decides from prose | one model must see and plan at once; longer prompts |
| Good for | a first, safe test | the target design |

My suggestion: build **A first** (small change, quick to test), then **B**. Today the planner's calls are half of all calls, and B removes them while keeping every decision with the agent.

## 10.10 The loop, step by step (Way B)

```
code: change signal -> change map                               (no VLM call)
code: backbone frames
look 1 = overview: frames + change map + budget
     VLM returns: entities with IDs, states per frame, first claims, NEXT MOVE
code: files the claims in the evidence list, updates the budget
look 2: the windows, questions and frame counts the agent chose
     + change map + evidence list + budget
     VLM returns: findings per window (actions with first/last times, state changes), NEXT MOVE
code: updates the evidence list and budget
... repeat until the agent answers or the budget runs out ...
code: builds the graph from the evidence list (safety rules applied)
```

**What one "look and decide" reply looks like** (illustrative):

```
{"seen": [{"claim": ["E1","caressing","E2"], "first": 16.0, "last": 19.5,
           "absent_before": 15.5, "absent_after": 20.0}],
 "states": [{"t": 17.0, "triplets": [["E2","lying on","E4"], ["E1","sitting on","E4"]]}],
 "new_entities": [],
 "accept": [{"id": "R5", "why": "the paw touch lasts under 1 s; one frame is enough"}],
 "next": {"action": "look",
          "windows": [[41.5, 47.5], [59.0, 64.0]],
          "frames": [8, 6],
          "questions": ["When does E1 start and stop caressing E2?",
                        "When does E1 shake E2's paw, and for how long?"],
          "why": "the last strong boy-dog peaks are unchecked; 1 look left"}}
```

**What the prompt for each look contains:**

1. the task (every relation, with times) and the vocabulary;
2. the entity list with IDs and looks;
3. the frames, each with its time;
4. the change map, the evidence list and the budget line;
5. the agent's question for each window;
6. the required reply format (as above).

## 10.11 Worked example: video 1155 with the informed agent (illustrative)

The change map numbers here are **illustrative** (the real ones are in the S8 score files on the server). The true relations are real.

**Look 1 (overview).** 12 backbone frames over 86.6 s, plus the change map (17 strong peaks, camera still).

- Sees: E1 boy, E2 dog, E3 sofa, E4 floor. States in every frame: E2 lying on E4; E1 sitting on E4 (except near 80 s).
- Claims: R5 "E1 touching E2" at 62 s (seen once), R6 "E1 caressing E2" near 43-46 s.
- **Agent's decision:** "The boy and the dog interact all the time and the camera is still, so the peaks are real. Floor and sofa never change. I will spend the budget on boy-dog actions, starting with the strongest peaks."
- Next: 5 windows: 1.0-9.5 (8 frames), 15.0-25.5 (8), 25.0-29.5 (6), 35.0-39.0 (6), 77.5-81.5 (6).

**Look 2.** 34 frames in one call.

- Finds: shaking hand 1.8-4.5 and 21.5-25.0; caressing 6.0-9.0, 16.0-19.5, 25.5-29.0, 78.0-81.0; touching 35.5-38.5.
- Evidence list: R5 (seen once at 62 s) and R6 (near 43-46 s) still open; peaks at 43.0, 46.0, 60.2, 62.8 unchecked.
- **Agent's decision:** "1 look left. R6 and the 43/46 peaks are the same caressing; R5 and the 60/62.8 peaks are probably the paw again. Check both in one look."

**Look 3.** 2 windows: 41.5-47.5 (8 frames) and 59.0-64.0 (6 frames).

- Finds: caressing 43.0-46.0; shaking hand 60.0-62.8 (R5 was part of it).
- **Agent's decision:** "No open claims left on the boy and dog; states confirmed. Answer."

**Result if every step works:** all 9 true action pieces checked with real bounds, plus the two floor states: 3 VLM calls and about 60 frames (12 + 34 + 14), against version 6's 12 calls and 40 frames on this video (which found none of the 9 action pieces). Note the frame count: this busy video needs **more** frames, which the budget must allow. A quiet video would use far fewer.

**What a fixed pipeline would do differently:** it would take the top 6 peaks by strength and stop. It could not notice that R5 and the 60/62.8 peaks belong together, that the camera is still (so every peak is real), or that a quiet video needs no event looks at all.

## 10.12 How the informed agent addresses each problem from Part 1

| Problem | How it is addressed | By code or agent |
|---|---|---|
| P1 overview guesses continuity | claims between two far-apart frames are filed as "start/end unknown" unless seen in between | code (filing), agent (whether to check) |
| P2 same-state blind spot | the change map shows peaks inside a stretch even when both ends look alike | code (map), agent (which to check) |
| P3 single sightings never focused | they stay **open** in the evidence list until checked or accepted with a reason | code (list), agent (check or accept) |
| P4 single sightings deleted | never deleted; they become short spans | code (safety rule) |
| P5 long relations cut short | states are reported per frame and joined only with evidence | code (rule) |
| P6 states and actions mixed | the reply format keeps them apart | the reply format |
| P7 half the calls are the planner | Way B: one call both looks and decides | design |
| P8 even against peak frames | backbone for the overview; the agent picks frames per window | code (backbone), agent (windows) |

## 10.13 Risks of the agent version

| Risk | What would reduce it |
|---|---|
| a VLM that sees many frames may plan worse than a text-only planner | test Way A against Way B on the same videos |
| the agent ignores the evidence list, or loops on the same window | hard caps; repeated windows are flagged in the evidence list; decisions are logged and checked |
| the agent answers too early to save budget | the answer must list any open claims with a reason (logged, not forced); we measure how often this happens |
| the reply format breaks | a repair step; parse rate measured in stage 2 of Part 8 |
| prompts grow long as the evidence list grows | keep the list compact (IDs and times), at most about 40 lines |
| run-to-run luck | the ref against ref2 luck level, as today |

## 10.14 Proving that the agent earns its place

This is the key experiment. All runs use **the same change signal, the same backbone and the same frame budget**; only "who decides" changes:

| Run | Change map | Evidence list | Budget line | Who decides | What it tells us |
|---|---|---|---|---|---|
| V5, bugs fixed | no | no | no | blind agent | the base |
| V7-fixed (Parts 3-4) | used by code | used by code | - | code rules | the fixed pipeline |
| **V7-agent** | yes | yes | yes | **the agent** | **the main claim** |
| V7-agent without the map | no | yes | yes | agent | the value of the change signal |
| V7-agent without the list | yes | no | yes | agent | the value of the bookkeeping |
| V7-agent without the budget line | yes | yes | no | agent | the value of knowing the cost |

**How to read the results:**

- **V7-agent beats V7-fixed** (by the version 5 rule: action F1 @0.5 up with its interval above 0, flips beyond luck, spatial recall not lower, calls within budget): the agent's judgement adds real value. This is the research claim: **an agent with cheap instruments beats both a blind agent and a fixed pipeline.**
- **V7-agent ties V7-fixed:** the gains come from the instruments (signal, evidence list, safety rules), not from the agent. That is still a clear, honest finding, and it tells us where to invest.
- **The three "without" runs** tell us which instrument matters most.

## 10.15 What this changes in the plan

| Before (Parts 3-9) | Now |
|---|---|
| code decides the events | code **suggests** (change map, open claims); the agent decides |
| skim and focus as separate tools | one `look` tool with windows of any size |
| planner + tool calls | Way A first, then Way B (one call looks and decides) |
| test V7 against V5 | test **blind agent, fixed pipeline and informed agent** at the same budget |
| "keep the planner?" (Part 9) | the agent stays; the question is now Way A or Way B |


# Part 11. Words used

| Word | Meaning |
|---|---|
| VLM | the vision-language model that looks at frames and writes text |
| Planner | the text-only model call that decides the next step (today) |
| Change signal S(t) | a number per moment saying how much the picture changed |
| Plateau | a quiet stretch with low change; states usually hold through it |
| Peak | a sharp rise in change; usually where an action starts or ends |
| Backbone | frames spread evenly over the whole video, so nothing is blind |
| Event | a short window (about 3 s) the code decides must be checked closely |
| Focus queue / event list | the code's list of events still to check |
| Contact sheet | one picture made of several frames in a grid, each with its time printed |
| Single sighting | an action seen in one frame only |
| State / spatial relation | a long, constant relation: on, next to, sitting on, wearing, ... |
| Action | something done: holding, opening, touching, caressing, ... |
| tIoU | time overlap: shared time divided by total time, all pieces together |
| Matched frame budget | two methods compared with the same number of frames per video |
| S7 / S8 | Aditi's change-peak frame choice / our trained frame scorer |
| Fixed pipeline | a design where code makes every choice and the VLM only describes |
| Informed agent | a design where code measures and keeps track, and the agent makes every choice |
| Change map | a short text summary of the change signal shown to the agent (peaks, quiet stretches, camera motion) |
| Evidence list | code's record of every claim and its status (confirmed, seen once, start/end unknown, conflict, accepted) |
| Budget line | how many looks and frames are left for this video |
| Look and decide | one VLM call that sees the frames and also chooses the next move (no separate planner call) |
| Safety rule | a limit code enforces (budget cap, never delete a single sighting); not a choice |
