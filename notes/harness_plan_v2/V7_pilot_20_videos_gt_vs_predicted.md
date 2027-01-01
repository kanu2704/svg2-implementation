---
title: "Version 7 pilot: human labels against what V7 wrote, video by video"
subtitle: "20 of the 40 pilot videos (dev80), tIoU 0.5, one-to-one matching exactly as the scorer does it. Data: Aditi's run, results/v7_pilot40 on branch claude/harness-v5."
---

# How to read these tables

- **Human relation / time:** the dataset's answer (subject, predicate, object) and when it is true.
- **V7's relation / time:** the relation V7 wrote that was matched to it (or, if none was matched, the closest one, shown in brackets).
- **tIoU:** time overlap between the two (shared time divided by total time).
- **Strict = yes:** V7 used **exactly the same three words** and tIoU is 0.5 or more.
- **Lenient = yes:** the judge model says V7's three words mean **the same or close** (for example carpet for floor, hugging for caressing) and tIoU is 0.5 or more.
- Each human relation can be matched by at most one written relation, and each written relation can be used once (as in the scorer).
- **Written by V7 but not in the human labels:** relations that matched no human relation (lenient). Many are true but were not annotated (for example looking at, next to).
- **Why not right:** for every row that is not right, the reason: **words** (the judge did not accept one of the three words; which word is named), **time** (the words were accepted but the time overlap is below 0.5), **used up** (words and time were fine, but that written relation was already matched to another human relation, and each can count once), or **nothing close** (V7 wrote nothing with a close subject and object or predicate). For rows right with lenient but not strict: which word differs.
- **The graph above each table** (one per video): the top row is V7's **change map** as the run computed it, before any model call (orange lines = peaks, tall = strong, short = weak; grey band = quiet stretch; triangle = scene cut). On Aditi's machine the change scan used small pixel features (CLIP is not installed there). The next rows show **where V7 looked**: look 1 = the evenly spread backbone frames; looks 2-4 = the windows the agent chose (shaded) and their frames (dots). The blue rows are the **true action pieces** (up to 8 action relations). So you can see whether the peaks sit where true actions start and end, and whether the agent looked there.
- **The full trajectory** (below each graph, for the 16 videos with the full record): Step 1 (change map) and Step 2 (start), then every look: why the agent chose it, the windows with their questions, the frames shown, what the agent reported for each frame, what it accepted, its next move, the **notebook after the look** and the budget left; then the graph the code built. After that comes the table of human labels against what V7 wrote.
- For the last 4 videos the judge file was not saved (scores-only videos), so only **Strict** can be shown; **Lenient** is marked n/a and the reasons use exact words.

# 0018_3057666738 (vidor, 90.0 s)

![Change map and looks for 0018_3057666738](v7_pilot_maps/0018_3057666738.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 0 8 22 28 37 85
- weak peaks (s): 19
- quiet stretches: 43-64 s
- scene cuts (s): 28 29 83 85 86

### Step 2. The code prepares the start

- backbone frames (s): 0, 8.16, 16.33, 24.49, 32.65, 40.82, 48.98, 57.15, 65.31, 73.47, 81.64, 89.8
- budget: 4 looks and 52 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (12):** 0, 8.2, 16.4, 24.4, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 81.6, 89.8 s  (reported back: 12; reply parsed: True)

**New entities:** E1 = baby (baby in a white shirt and light blue pants); E2 = dog (brown and white husky-like dog); E3 = blanket (large olive-green blanket on the floor); E4 = carpet (beige and brown rug on the floor); E5 = floor (brown wooden floor); E6 = toy (orange plush bear toy); E7 = pillow (light green U-shaped nursing pillow)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E1 touching E2 | - |
| 8.2 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E2 looking at E1 | - |
| 16.4 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E1 touching E2; E2 looking at E1 | - |
| 24.4 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 32.6 | E1 E2 E3 E4 E5 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E7 on E3; E1 next to E2 | - | - |
| 40.8 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 49.0 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 57.2 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 65.4 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 73.4 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 81.6 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 standing on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 89.8 | E1 E3 | E1 lying on E3 | - | - |

**Next move:** look: Refine the timing of E1 touching E2, E2 looking at E1, and E2 standing up and leaving.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (baby) lying on E3 (blanket) | state | 0, 8.2, 16.4, 24.4, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 81.6, 89.8 | 0-90 (confirmed) |
| R2 | E2 (dog) lying on E4 (carpet) | state | 0, 8.2, 16.4, 24.4, 32.6, 40.8, 49, 57.2, 65.4, 73.4 | 0-77.5 (start/end rough) |
| R3 | E3 (blanket) on E5 (floor) | state | 0, 8.2, 16.4, 24.4, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 81.6 | 0-85.7 (start/end rough) |
| R4 | E4 (carpet) on E5 (floor) | state | 0, 8.2, 16.4, 24.4, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 81.6 | 0-85.7 (start/end rough) |
| R5 | E6 (toy) on E3 (blanket) | state | 0, 8.2, 16.4, 24.4, 40.8, 49, 57.2, 65.4, 73.4, 81.6 | 0-85.7 (start/end rough) |
| R6 | E1 (baby) next to E2 (dog) | state | 0, 8.2, 16.4, 24.4, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 81.6 | 0-85.7 (start/end rough) |
| R7 | E1 (baby) touching E2 (dog) | action | 0; 16.4; 24.4; 65.4 | 0-4.1 (seen once); 12.3-24.5 (seen once); 16.3-28.5 (seen once); 61.3-69.4 (seen once) |
| R8 | E2 (dog) looking at E1 (baby) | action | 8.2; 16.4 | 4.1-16.3 (seen once); 8.2-20.4 (seen once) |
| R9 | E7 (pillow) on E3 (blanket) | state | 24.4, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 81.6 | 20.4-85.7 (start/end rough) |
| R10 | E2 (dog) standing on E4 (carpet) | state | 81.6 | 77.5-85.7 (start/end rough) |

**Still open:** R2 0-73.4 s (start/end rough); R3 0-81.6 s (start/end rough); R4 0-81.6 s (start/end rough); R5 0-81.6 s (start/end rough); R6 0-81.6 s (start/end rough); R7 0-0 s (seen once); R7 16.4-16.4 s (seen once); R7 24.4-24.4 s (seen once); R7 65.4-65.4 s (seen once); R8 8.2-8.2 s (seen once); R8 16.4-16.4 s (seen once); R9 24.4-81.6 s (start/end rough); R10 81.6-81.6 s (start/end rough)

**Budget after:** 3 look(s) and 40 frame(s) left

### Look 2 (look)

**Why this look:** Refine the timing of E1 touching E2, E2 looking at E1, and E2 standing up and leaving.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 5-12 | 4 | When does E2 look at E1 around 8.2s? | 5.0-12.0 s, 4 frames |
| B | 15-27 | 5 | When does E1 start and stop touching E2? | 15.0-27.0 s, 5 frames |
| C | 75-85 | 5 | When does E2 stand up and leave? | 75.0-85.0 s, 5 frames |

**Frames shown (14):** 5, 7.4, 9.6, 12, 15, 18, 21, 24, 27, 75, 77.6, 80, 82.4, 85 s  (reported back: 14; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 5.0 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | - | - |
| 7.4 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | - | - |
| 9.6 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E2 licking E1; E2 looking at E1 | - |
| 12.0 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E2 looking at E1; E1 touching E2 | - |
| 15.0 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E1 touching E2; E2 looking at E1 | - |
| 18.0 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E1 touching E2 | - |
| 21.0 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E1 touching E2 | - |
| 24.0 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 27.0 | E1 E2 E3 E5 E6 E7 | E1 lying on E3; E3 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | E1 touching E2 |
| 75.0 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 77.6 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 standing on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 80.0 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 standing on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E2 walking on E4 | - |
| 82.4 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 standing on E3; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E2 walking on E3; E1 touching E6 | - |
| 85.0 | E1 E3 E6 E7 | E1 lying on E3; E6 on E3; E7 on E3 | E1 touching E6 | - |

**Next move:** look: Check E2 licking E1 around 9.6s, the strong peak around 37s, and E1 touching E2 around 65.4s.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (baby) lying on E3 (blanket) | state | 0, 5, 7.4, 8.2, 9.6, 12, 15, 16.4, 18, 21, 24, 24.4, 27, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 75, 77.6, 80, 81.6, 82.4, 85, 89.8 | 0-90 (confirmed) |
| R2 | E2 (dog) lying on E4 (carpet) | state | 0, 5, 7.4, 8.2, 9.6, 12, 15, 16.4, 18, 21, 24, 24.4, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 75 | 0-76.3 (start/end rough) |
| R3 | E3 (blanket) on E5 (floor) | state | 0, 5, 7.4, 8.2, 9.6, 12, 15, 16.4, 18, 21, 24, 24.4, 27, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 75, 77.6, 80, 81.6, 82.4 | 0-83.7 (start/end rough) |
| R4 | E4 (carpet) on E5 (floor) | state | 0, 5, 7.4, 8.2, 9.6, 12, 15, 16.4, 18, 21, 24, 24.4, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 75, 77.6, 80, 81.6, 82.4 | 0-83.7 (start/end rough) |
| R5 | E6 (toy) on E3 (blanket) | state | 0, 5, 7.4, 8.2, 9.6, 12, 15, 16.4, 18, 21, 24, 24.4, 27, 40.8, 49, 57.2, 65.4, 73.4, 75, 77.6, 80, 81.6, 82.4, 85 | 0-87.4 (start/end rough) |
| R6 | E1 (baby) next to E2 (dog) | state | 0, 5, 7.4, 8.2, 9.6, 12, 15, 16.4, 18, 21, 24, 24.4, 27, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 75, 77.6, 80, 81.6, 82.4 | 0-83.7 (start/end rough) |
| R7 | E1 (baby) touching E2 (dog) | action | 0; 12, 15, 16.4, 18, 21, 24, 24.4; 65.4 | 0-2.5 (seen once); 10.8-28.5 (start/end rough); 61.3-69.4 (seen once) |
| R8 | E2 (dog) looking at E1 (baby) | action | 8.2, 9.6, 12, 15, 16.4 | 7.8-17.2 (confirmed) |
| R9 | E7 (pillow) on E3 (blanket) | state | 24, 24.4, 27, 32.6, 40.8, 49, 57.2, 65.4, 73.4, 75, 77.6, 80, 81.6, 82.4, 85 | 22.5-87.4 (start/end rough) |
| R10 | E2 (dog) standing on E4 (carpet) | state | 77.6, 80, 81.6 | 76.3-82 (start/end rough) |
| R11 | E2 (dog) licking E1 (baby) | action | 9.6 | 8.9-10.8 (seen once) |
| R12 | E2 (dog) walking on E4 (carpet) | action | 80 | 78.8-80.8 (seen once) |
| R13 | E2 (dog) standing on E3 (blanket) | state | 82.4 | 82-83.7 (start/end rough) |
| R14 | E2 (dog) walking on E3 (blanket) | action | 82.4 | 82-83.7 (seen once) |
| R15 | E1 (baby) touching E6 (toy) | action | 82.4, 85 | 82-87.4 (start/end rough) |

**Still open:** R2 0-75 s (start/end rough); R3 0-82.4 s (start/end rough); R4 0-82.4 s (start/end rough); R5 0-85 s (start/end rough); R6 0-82.4 s (start/end rough); R7 0-0 s (seen once); R7 12-24.4 s (start/end rough); R7 65.4-65.4 s (seen once); R9 24-85 s (start/end rough); R10 77.6-81.6 s (start/end rough); R11 9.6-9.6 s (seen once); R12 80-80 s (seen once); R13 82.4-82.4 s (start/end rough); R14 82.4-82.4 s (seen once); R15 82.4-85 s (start/end rough)

**Budget after:** 2 look(s) and 26 frame(s) left

### Look 3 (look)

**Why this look:** Check E2 licking E1 around 9.6s, the strong peak around 37s, and E1 touching E2 around 65.4s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 8.5-11 | 4 | When does E2 start and stop licking E1? | 8.5-11.0 s, 4 frames |
| B | 35-42 | 4 | What happens around the strong peak at 37s? | 35.0-42.0 s, 4 frames |
| C | 62-69 | 4 | When does E1 start and stop touching E2 around 65.4s? | 62.0-69.0 s, 4 frames |

**Frames shown (12):** 8.4, 9.4, 10.2, 11, 35, 37.4, 39.6, 42, 62, 64.4, 66.6, 69 s  (reported back: 12; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 8.4 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E2 looking at E1 | - |
| 9.4 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E2 looking at E1; E2 licking E1 | - |
| 10.2 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E2 looking at E1; E2 licking E1 | - |
| 11.0 | E1 E2 E3 E4 E5 E6 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E1 next to E2 | E2 looking at E1; E1 touching E2 | - |
| 35.0 | E1 E2 E3 E4 E5 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E7 on E3; E1 next to E2 | - | - |
| 37.4 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 39.6 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 42.0 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 looking at E2 | - |
| 62.0 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | - | - |
| 64.4 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 looking at E2 | - |
| 66.6 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 69.0 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 lying on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |

**Next move:** look: Use the final look to resolve the open actions around 77-86s (E2 standing/walking, E1 touching E6) and around 23-28s (E1 touching E2 end and 28s peak).

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (baby) lying on E3 (blanket) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 24, 24.4, 27, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77.6, 80, 81.6, 82.4, 85, 89.8 | 0-90 (confirmed) |
| R2 | E2 (dog) lying on E4 (carpet) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 24, 24.4, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75 | 0-76.3 (start/end rough) |
| R3 | E3 (blanket) on E5 (floor) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 24, 24.4, 27, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77.6, 80, 81.6, 82.4 | 0-83.7 (start/end rough) |
| R4 | E4 (carpet) on E5 (floor) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 24, 24.4, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77.6, 80, 81.6, 82.4 | 0-83.7 (start/end rough) |
| R5 | E6 (toy) on E3 (blanket) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 24, 24.4, 27, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77.6, 80, 81.6, 82.4, 85 | 0-87.4 (start/end rough) |
| R6 | E1 (baby) next to E2 (dog) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 24, 24.4, 27, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77.6, 80, 81.6, 82.4 | 0-83.7 (start/end rough) |
| R7 | E1 (baby) touching E2 (dog) | action | 0; 11, 12, 15, 16.4, 18, 21, 24, 24.4; 65.4, 66.6, 69 | 0-2.5 (seen once); 10.6-28.5 (start/end rough); 64.9-71.2 (start/end rough) |
| R8 | E2 (dog) looking at E1 (baby) | action | 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4 | 7.8-17.2 (confirmed) |
| R9 | E7 (pillow) on E3 (blanket) | state | 24, 24.4, 27, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77.6, 80, 81.6, 82.4, 85 | 22.5-87.4 (start/end rough) |
| R10 | E2 (dog) standing on E4 (carpet) | state | 77.6, 80, 81.6 | 76.3-82 (start/end rough) |
| R11 | E2 (dog) licking E1 (baby) | action | 9.4, 9.6, 10.2 | 8.9-10.6 (confirmed) |
| R12 | E2 (dog) walking on E4 (carpet) | action | 80 | 78.8-80.8 (seen once) |
| R13 | E2 (dog) standing on E3 (blanket) | state | 82.4 | 82-83.7 (start/end rough) |
| R14 | E2 (dog) walking on E3 (blanket) | action | 82.4 | 82-83.7 (seen once) |
| R15 | E1 (baby) touching E6 (toy) | action | 82.4, 85 | 82-87.4 (start/end rough) |
| R16 | E1 (baby) looking at E2 (dog) | action | 42; 64.4 | 41.4-45.5 (seen once); 63.2-64.9 (seen once) |

**Still open:** R2 0-75 s (start/end rough); R3 0-82.4 s (start/end rough); R4 0-82.4 s (start/end rough); R5 0-85 s (start/end rough); R6 0-82.4 s (start/end rough); R7 0-0 s (seen once); R7 11-24.4 s (start/end rough); R7 65.4-69 s (start/end rough); R9 24-85 s (start/end rough); R10 77.6-81.6 s (start/end rough); R12 80-80 s (seen once); R13 82.4-82.4 s (start/end rough); R14 82.4-82.4 s (seen once); R15 82.4-85 s (start/end rough); R16 42-42 s (seen once); R16 64.4-64.4 s (seen once)

**Budget after:** 1 look(s) and 14 frame(s) left

### Look 4 (look)

**Why this look:** Use the final look to resolve the open actions around 77-86s (E2 standing/walking, E1 touching E6) and around 23-28s (E1 touching E2 end and 28s peak).

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 23-28.5 | 6 | When does E1 stop touching E2 and what happens at the 28s peak? | 23.0-28.5 s, 6 frames |
| B | 77-86 | 8 | When does E2 stand and walk on E4 and E3, and when does E1 touch E6? | 77.0-86.0 s, 8 frames |

**Frames shown (14):** 23, 24, 25.2, 26.4, 27.4, 28.4, 77, 78.2, 79.6, 80.8, 82.2, 83.4, 84.8, 86 s  (reported back: 14; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 23.0 | E1 E2 E3 E5 E6 E7 | E1 lying on E3; E3 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 24.0 | E1 E2 E3 E5 E6 E7 | E1 lying on E3; E3 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 25.2 | E1 E2 E3 E5 E6 E7 | E1 lying on E3; E3 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 26.4 | E1 E2 E3 E5 E6 E7 | E1 lying on E3; E3 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 27.4 | E1 E2 E3 E5 E6 E7 | E1 lying on E3; E3 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 28.4 | E1 E2 E3 E5 E6 E7 | E1 lying on E3; E3 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E2 | - |
| 77.0 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 standing on E4; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E6 | - |
| 78.2 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 standing on E4; E2 standing on E3; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E6 | - |
| 79.6 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 standing on E4; E2 standing on E3; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E6 | - |
| 80.8 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 standing on E4; E2 standing on E3; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E2 walking on E4; E2 walking on E3; E1 touching E6 | - |
| 82.2 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E2 standing on E4; E2 standing on E3; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E2 walking on E4; E2 walking on E3; E1 touching E6 | - |
| 83.4 | E1 E2 E3 E4 E5 E6 E7 | E1 lying on E3; E3 on E5; E4 on E5; E6 on E3; E7 on E3; E1 next to E2 | E1 touching E6 | - |
| 84.8 | E1 E3 E5 E6 E7 | E1 lying on E3; E3 on E5; E6 on E3; E7 on E3 | E1 touching E6 | - |
| 86.0 | E1 E3 E4 | E1 lying on E3 | - | - |

**Next move:** answer: Budget is spent and all key windows have been inspected.

**Notebook after look 4:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (baby) lying on E3 (blanket) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 23, 24, 24.4, 25.2, 26.4, 27, 27.4, 28.4, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77, 77.6, 78.2, 79.6, 80, 80.8, 81.6, 82.2, 82.4, 83.4, 84.8, 85, 86, 89.8 | 0-90 (confirmed) |
| R2 | E2 (dog) lying on E4 (carpet) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 24, 24.4, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75 | 0-76 (confirmed) |
| R3 | E3 (blanket) on E5 (floor) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 23, 24, 24.4, 25.2, 26.4, 27, 27.4, 28.4, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77, 77.6, 78.2, 79.6, 80, 80.8, 81.6, 82.2, 82.4, 83.4, 84.8 | 0-84.9 (confirmed) |
| R4 | E4 (carpet) on E5 (floor) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 24, 24.4, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77, 77.6, 78.2, 79.6, 80, 80.8, 81.6, 82.2, 82.4, 83.4 | 0-84.1 (confirmed) |
| R5 | E6 (toy) on E3 (blanket) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 23, 24, 24.4, 25.2, 26.4, 27, 27.4, 28.4, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77, 77.6, 78.2, 79.6, 80, 80.8, 81.6, 82.2, 82.4, 83.4, 84.8, 85 | 0-85.5 (confirmed) |
| R6 | E1 (baby) next to E2 (dog) | state | 0, 5, 7.4, 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4, 18, 21, 23, 24, 24.4, 25.2, 26.4, 27, 27.4, 28.4, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77, 77.6, 78.2, 79.6, 80, 80.8, 81.6, 82.2, 82.4, 83.4 | 0-84.1 (confirmed) |
| R7 | E1 (baby) touching E2 (dog) | action | 0; 11, 12, 15, 16.4, 18, 21, 23, 24, 24.4, 25.2, 26.4, 27.4, 28.4; 65.4, 66.6, 69 | 0-2.5 (seen once); 10.6-30.5 (start/end rough); 64.9-71.2 (start/end rough) |
| R8 | E2 (dog) looking at E1 (baby) | action | 8.2, 8.4, 9.4, 9.6, 10.2, 11, 12, 15, 16.4 | 7.8-17.2 (confirmed) |
| R9 | E7 (pillow) on E3 (blanket) | state | 23, 24, 24.4, 25.2, 26.4, 27, 27.4, 28.4, 32.6, 35, 37.4, 39.6, 40.8, 42, 49, 57.2, 62, 64.4, 65.4, 66.6, 69, 73.4, 75, 77, 77.6, 78.2, 79.6, 80, 80.8, 81.6, 82.2, 82.4, 83.4, 84.8, 85 | 22-85.5 (confirmed) |
| R10 | E2 (dog) standing on E4 (carpet) | state | 77, 77.6, 78.2, 79.6, 80, 80.8, 81.6, 82.2 | 76-82.3 (confirmed) |
| R11 | E2 (dog) licking E1 (baby) | action | 9.4, 9.6, 10.2 | 8.9-10.6 (confirmed) |
| R12 | E2 (dog) walking on E4 (carpet) | action | 80, 80.8; 82.2 | 79.8-81.2 (confirmed); 81.9-82.3 (seen once) |
| R13 | E2 (dog) standing on E3 (blanket) | state | 78.2, 79.6; 80.8; 82.2, 82.4 | 77.9-79.8 (confirmed); 80.4-81.2 (confirmed); 81.9-82.9 (confirmed) |
| R14 | E2 (dog) walking on E3 (blanket) | action | 80.8; 82.2, 82.4 | 80.4-81.2 (seen once); 81.9-82.9 (confirmed) |
| R15 | E1 (baby) touching E6 (toy) | action | 77; 78.2, 79.6; 80.8; 82.2, 82.4, 83.4, 84.8, 85 | 76-77.3 (seen once); 77.9-79.8 (confirmed); 80.4-81.2 (seen once); 81.9-85.5 (confirmed) |
| R16 | E1 (baby) looking at E2 (dog) | action | 42; 64.4 | 41.4-45.5 (seen once); 63.2-64.9 (seen once) |

**Still open:** R7 0-0 s (seen once); R7 11-28.4 s (start/end rough); R7 65.4-69 s (start/end rough); R12 82.2-82.2 s (seen once); R14 80.8-80.8 s (seen once); R15 77-77 s (seen once); R15 80.8-80.8 s (seen once); R16 42-42 s (seen once); R16 64.4-64.4 s (seen once)

**Budget after:** 0 look(s) and 0 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| baby **lying on** blanket | 0-90 |
| dog **lying on** carpet | 0-76 |
| blanket **on** floor | 0-84.9 |
| carpet **on** floor | 0-84.1 |
| toy **on** blanket | 0-85.5 |
| baby **next to** dog | 0-84.1 |
| baby **touching** dog | 0-2.5, 10.6-30.5, 64.9-71.2 |
| dog **looking at** baby | 7.8-17.2 |
| pillow **on** blanket | 22-85.5 |
| dog **standing on** carpet | 76-82.3 |
| dog **licking** baby | 8.9-10.6 |
| dog **walking on** carpet | 79.8-82.3 |
| dog **standing on** blanket | 77.9-82.9 |
| dog **walking on** blanket | 80.4-82.9 |
| baby **touching** toy | 76-85.5 |
| baby **looking at** dog | 41.4-45.5, 63.2-64.9 |


## Human labels against what V7 wrote

**Human relations: 16. Right: strict 2 of 16, lenient 7 of 16. V7 wrote 16 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | dog **lying on** towel | 0-75 | dog **lying on** carpet | 0-76 | 0.99 | no | yes | strict no: different words (object 'towel' vs 'carpet'); lenient yes |
| 2 | dog **sitting on** towel | 75-77.2 | (dog **standing on** carpet) | 76-82.3 | 0.16 | no | no | time: overlap 0.16, needs 0.5 (words accepted) |
| 3 | dog **walking on** towel | 77.2-83.8 | dog **standing on** blanket | 77.9-82.9 | 0.76 | no | yes | strict no: different words (predicate 'walking on' vs 'standing on'; object 'towel' vs 'blanket'); lenient yes |
| 4 | dog **licking** baby | 9.4-10.6 | dog **licking** baby | 8.9-10.6 | 0.71 | yes | yes | - |
| 5 | baby **lying on** towel | 0-90 | baby **lying on** blanket | 0-90 | 1.00 | no | yes | strict no: different words (object 'towel' vs 'blanket'); lenient yes |
| 6 | baby **touching** dog | 0-31.6 | baby **touching** dog | 0-2.5, 10.6-30.5, 64.9-71.2 | 0.59 | yes | yes | - |
| 7 | baby **next to** toy | 57.6-62.2 | (baby **touching** toy) | 76-85.5 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 8 | baby **next to** toy | 68.4-90 | (baby **touching** toy) | 76-85.5 | 0.44 | no | no | time: overlap 0.44, needs 0.5 (words accepted) |
| 9 | baby **lying on** dog | 65-70.4 | (baby **touching** dog) | 0-2.5, 10.6-30.5, 64.9-71.2 | 0.19 | no | no | time: overlap 0.19, needs 0.5 (words accepted) |
| 10 | towel **lying on** floor | 0-90 | blanket **on** floor | 0-84.9 | 0.94 | no | yes | strict no: different words (subject 'towel' vs 'blanket'; predicate 'lying on' vs 'on'); lenient yes |
| 11 | toy **lying on** towel | 0-90 | toy **on** blanket | 0-85.5 | 0.95 | no | yes | strict no: different words (predicate 'lying on' vs 'on'; object 'towel' vs 'blanket'); lenient yes |
| 12 | toy **lying on** towel | 0-90 | (toy **on** blanket) | 0-85.5 | 0.95 | no | no | used up: that relation already counts for row 11 |
| 13 | toy **next to** toy | 0-90 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 14 | toy **lying on** towel | 0-90 | (toy **on** blanket) | 0-85.5 | 0.95 | no | no | used up: that relation already counts for row 11 |
| 15 | toy **lying on** towel | 0-90 | (toy **on** blanket) | 0-85.5 | 0.95 | no | no | used up: that relation already counts for row 11 |
| 16 | chair **standing on** floor | 0-90 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |

**Written by V7 but not in the human labels (9):** carpet on floor (0-84.1); baby next to dog (0-84.1); dog looking at baby (7.8-17.2); pillow on blanket (22-85.5); dog standing on carpet (76-82.3); dog walking on carpet (79.8-82.3); dog walking on blanket (80.4-82.9); baby touching toy (76-85.5); baby looking at dog (41.4-45.5, 63.2-64.9)

# 0078_4964516093 (vidor, 54.8 s)

![Change map and looks for 0078_4964516093](v7_pilot_maps/0078_4964516093.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 1 4 8 12 35 37 44
- weak peaks (s): 29
- quiet stretches: none
- scene cuts (s): 35

### Step 2. The code prepares the start

- backbone frames (s): 0, 7.8, 15.6, 23.4, 31.2, 39, 46.8, 54.6
- budget: 4 looks and 38 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (8):** 0, 7.8, 15.6, 23.4, 31.2, 39, 46.8, 54.6 s  (reported back: 8; reply parsed: True)

**New entities:** E1 = child (child in a black outfit); E2 = child (child in a white dress); E3 = hat (black top hat); E4 = cloth (white veil); E5 = carpet (brown patterned carpet on wooden floor); E6 = fan (white standing fan)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 | E1 wearing E3; E2 wearing E4; E1 next to E2 | E2 hugging E1; E1 hugging E2 | - |
| 7.8 | E1 E2 E3 E4 | E1 wearing E3; E2 wearing E4; E1 next to E2 | E2 hugging E1; E1 hugging E2 | - |
| 15.6 | E1 E2 E3 E4 | E1 wearing E3; E2 wearing E4; E1 next to E2 | E2 hugging E1; E1 hugging E2 | - |
| 23.4 | E1 E2 E3 E4 E5 E6 | E1 wearing E3; E2 wearing E4; E1 next to E2; E6 on E5 | E1 hugging E2; E2 hugging E1 | - |
| 31.2 | E1 E2 E3 E4 | E1 wearing E3; E2 wearing E4; E1 next to E2 | E2 hugging E1 | - |
| 39.0 | E1 E2 E4 E6 | E2 wearing E4; E1 next to E2 | E1 touching E2 | - |
| 46.8 | E1 E2 E4 E5 E6 | E1 lying on E5; E2 lying on E5; E2 wearing E4; E6 on E5 | E1 touching E4 | - |
| 54.6 | E1 E2 E3 E4 E5 E6 | E6 on E5; E1 next to E2 | E2 holding E4; E1 holding E3 | - |

**Next move:** look: Check the scene cut and strong peaks at 35s, 37s, and 44s, and see when E1 and E2 stop hugging, lie on the carpet, and hold the hat and veil.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (child) wearing E3 (hat) | state | 0, 7.8, 15.6, 23.4, 31.2 | 0-42.9 (start/end rough) |
| R2 | E2 (child) wearing E4 (cloth) | state | 0, 7.8, 15.6, 23.4, 31.2, 39, 46.8 | 0-50.7 (start/end rough) |
| R3 | E1 (child) next to E2 (child) | state | 0, 7.8, 15.6, 23.4, 31.2, 39; 54.6 | 0-42.9 (start/end rough); 50.7-54.8 (start/end rough) |
| R4 | E2 (child) hugging E1 (child) | action | 0; 7.8; 15.6; 23.4; 31.2 | 0-19.5 (seen once); 3.9-23.4 (seen once); 11.7-27.3 (seen once); 19.5-31.2 (seen once); 27.3-35.1 (seen once) |
| R5 | E1 (child) hugging E2 (child) | action | 0; 7.8; 15.6; 23.4 | 0-15.6 (seen once); 3.9-19.5 (seen once); 11.7-23.4 (seen once); 19.5-27.3 (seen once) |
| R6 | E6 (fan) on E5 (carpet) | state | 23.4, 46.8, 54.6 | 19.5-54.8 (start/end rough) |
| R7 | E1 (child) touching E2 (child) | action | 39 | 35.1-42.9 (seen once) |
| R8 | E1 (child) lying on E5 (carpet) | state | 46.8 | 35.1-50.7 (start/end rough) |
| R9 | E2 (child) lying on E5 (carpet) | state | 46.8 | 35.1-50.7 (start/end rough) |
| R10 | E1 (child) touching E4 (cloth) | action | 46.8 | 42.9-50.7 (seen once) |
| R11 | E2 (child) holding E4 (cloth) | action | 54.6 | 50.7-54.8 (seen once) |
| R12 | E1 (child) holding E3 (hat) | action | 54.6 | 42.9-54.8 (seen once) |

**Still open:** R1 0-31.2 s (start/end rough); R2 0-46.8 s (start/end rough); R3 0-39 s (start/end rough); R3 54.6-54.6 s (start/end rough); R4 0-0 s (seen once); R4 7.8-7.8 s (seen once); R4 15.6-15.6 s (seen once); R4 23.4-23.4 s (seen once); R4 31.2-31.2 s (seen once); R5 0-0 s (seen once); R5 7.8-7.8 s (seen once); R5 15.6-15.6 s (seen once); R5 23.4-23.4 s (seen once); R6 23.4-54.6 s (start/end rough); R7 39-39 s (seen once); R8 46.8-46.8 s (start/end rough); R9 46.8-46.8 s (start/end rough); R10 46.8-46.8 s (seen once); R11 54.6-54.6 s (seen once); R12 54.6-54.6 s (seen once)

**Budget after:** 3 look(s) and 30 frame(s) left

### Look 2 (look)

**Why this look:** Check the scene cut and strong peaks at 35s, 37s, and 44s, and see when E1 and E2 stop hugging, lie on the carpet, and hold the hat and veil.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 33-39 | 5 | When do E1 and E2 stop hugging and what happens around the 35s cut? | 33.0-39.0 s, 5 frames |
| B | 42-47 | 5 | When do E1 and E2 lie down on E5? | 42.0-47.0 s, 5 frames |
| C | 48-54 | 5 | When do E1 and E2 get up and start holding E3 and E4? | 48.0-54.0 s, 5 frames |

**Frames shown (15):** 33, 34.4, 36, 37.6, 39, 42, 43.2, 44.4, 45.8, 47, 48, 49.6, 51, 52.4, 54 s  (reported back: 15; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 33.0 | E1 E2 E3 E4 | E1 wearing E3; E2 wearing E4; E1 next to E2 | - | - |
| 34.4 | E1 E2 E3 E4 | E1 wearing E3; E2 wearing E4; E1 next to E2 | - | - |
| 36.0 | E2 E4 E6 | E2 wearing E4 | - | - |
| 37.6 | E2 E4 E5 | E2 wearing E4 | - | - |
| 39.0 | E1 E2 E4 E5 E6 | E2 wearing E4; E1 next to E2 | E1 touching E2 | - |
| 42.0 | E1 E2 E3 E4 E6 | E1 wearing E3; E2 wearing E4; E1 next to E2 | E1 hugging E2; E2 hugging E1 | - |
| 43.2 | E1 E2 E3 E4 E5 E6 | E1 wearing E3; E2 wearing E4; E1 next to E2 | E1 hugging E2; E2 hugging E1 | - |
| 44.4 | E1 E2 E3 E4 E5 E6 | E1 lying on E5; E2 lying on E5; E1 next to E2; E3 on E5 | - | E2 wearing E4 |
| 45.8 | E1 E2 E3 E4 E5 E6 | E1 lying on E5; E2 lying on E5; E1 next to E2; E3 on E5; E2 wearing E4 | - | - |
| 47.0 | E1 E2 E3 E4 E5 E6 | E1 lying on E5; E2 lying on E5; E1 next to E2; E3 on E5; E2 wearing E4 | - | - |
| 48.0 | E1 E2 E4 E5 E6 | E1 lying on E5; E2 lying on E5; E1 next to E2; E2 wearing E4 | - | - |
| 49.6 | E1 E2 E3 E4 E5 E6 | E1 sitting on E5; E2 sitting on E5; E1 next to E2; E2 wearing E4 | E1 holding E3 | - |
| 51.0 | E1 E2 E4 E5 E6 | E1 sitting on E5; E2 sitting on E5; E1 next to E2; E2 wearing E4 | E1 touching E4 | - |
| 52.4 | E1 E2 E3 E4 E5 E6 | E1 next to E2 | E1 holding E3; E2 holding E4 | - |
| 54.0 | E1 E2 E3 E4 E5 E6 | E4 on E6 | E1 holding E3 | - |

**Accepted without looking again:** R4: hugging bouts at 0-31.2s are already captured as separate short moments; R5: hugging bouts at 0-23.4s are already captured as separate short moments; R7: brief touch at 39s; R10: brief touch at 46.8s

**Next move:** answer: All key states and actions across the video, including the 35s cut, hugging, lying down on the carpet, getting up, and holding the hat and veil, have been observed and bounded.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (child) wearing E3 (hat) | state | 0, 7.8, 15.6, 23.4, 31.2, 33, 34.4, 42, 43.2 | 0-43.8 (confirmed) |
| R2 | E2 (child) wearing E4 (cloth) | state | 0, 7.8, 15.6, 23.4, 31.2, 33, 34.4, 36, 37.6, 39, 42, 43.2, 45.8, 46.8, 47, 48, 49.6, 51 | 0-51.7 (confirmed) |
| R3 | E1 (child) next to E2 (child) | state | 0, 7.8, 15.6, 23.4, 31.2, 33, 34.4, 39, 42, 43.2, 44.4, 45.8; 47, 48, 49.6, 51, 52.4; 54.6 | 0-46.3 (confirmed); 46.9-53.2 (confirmed); 54.3-54.8 (confirmed) |
| R4 | E2 (child) hugging E1 (child) | action | 0; 7.8; 15.6; 23.4; 31.2; 42, 43.2 | 0-16.5 (seen once); 3.9-20.4 (seen once); 11.7-24.3 (seen once); 19.5-28.2 (seen once); 27.3-32.1 (seen once); 40.5-43.8 (start/end rough) ACCEPTED: hugging bouts at 0-31.2s are already captured as separate short moments |
| R5 | E1 (child) hugging E2 (child) | action | 0; 7.8; 15.6; 23.4; 42, 43.2 | 0-15.6 (seen once); 3.9-19.5 (seen once); 11.7-23.4 (seen once); 19.5-27.3 (seen once); 40.5-43.8 (start/end rough) ACCEPTED: hugging bouts at 0-23.4s are already captured as separate short moments |
| R6 | E6 (fan) on E5 (carpet) | state | 23.4; 46.8; 54.6 | 19.5-33.3 (start/end rough); 46.3-46.9 (confirmed); 54.3-54.8 (confirmed) |
| R7 | E1 (child) touching E2 (child) | action | 39 | 36.7-40.5 (seen once) ACCEPTED: brief touch at 39s |
| R8 | E1 (child) lying on E5 (carpet) | state | 44.4, 45.8, 46.8, 47, 48 | 43.8-48.8 (confirmed) |
| R9 | E2 (child) lying on E5 (carpet) | state | 44.4, 45.8, 46.8, 47, 48 | 43.8-48.8 (confirmed) |
| R10 | E1 (child) touching E4 (cloth) | action | 46.8; 51 | 46.3-46.9 (seen once); 50.3-51.7 (seen once) ACCEPTED: brief touch at 46.8s |
| R11 | E2 (child) holding E4 (cloth) | action | 52.4; 54.6 | 51.7-53.2 (seen once); 54.3-54.8 (seen once) |
| R12 | E1 (child) holding E3 (hat) | action | 49.6, 52.4, 54, 54.6 | 48.3-54.8 (start/end rough) |
| R13 | E3 (hat) on E5 (carpet) | state | 44.4, 45.8, 47 | 43.8-48.3 (start/end rough) |
| R14 | E1 (child) sitting on E5 (carpet) | state | 49.6, 51 | 48.8-51.7 (confirmed) |
| R15 | E2 (child) sitting on E5 (carpet) | state | 49.6, 51 | 48.8-51.7 (confirmed) |
| R16 | E4 (cloth) on E6 (fan) | state | 54 | 53.2-54.3 (confirmed) |

**Still open:** R6 23.4-23.4 s (start/end rough); R11 52.4-52.4 s (seen once); R11 54.6-54.6 s (seen once); R12 49.6-54.6 s (start/end rough); R13 44.4-47 s (start/end rough)

**Budget after:** 2 look(s) and 15 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| child **wearing** hat | 0-43.8 |
| child **wearing** cloth | 0-51.7 |
| child **next to** child | 0-54.8 |
| child **hugging** child | 0-32.1, 40.5-43.8 |
| child **hugging** child | 0-27.3, 40.5-43.8 |
| fan **on** carpet | 19.5-33.3, 46.3-46.9, 54.3-54.8 |
| child **touching** child | 36.7-40.5 |
| child **lying on** carpet | 43.8-48.8 |
| child **lying on** carpet | 43.8-48.8 |
| child **touching** cloth | 46.3-46.9, 50.3-51.7 |
| child **holding** cloth | 51.7-54.8 |
| child **holding** hat | 48.3-54.8 |
| hat **on** carpet | 43.8-48.3 |
| child **sitting on** carpet | 48.8-51.7 |
| child **sitting on** carpet | 48.8-51.7 |
| cloth **on** fan | 53.2-54.3 |


## Human labels against what V7 wrote

**Human relations: 8. Right: strict 5 of 8, lenient 5 of 8. V7 wrote 16 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | child **wearing** hat | 0-35.8, 38.8-43.6 | child **wearing** hat | 0-43.8 | 0.93 | yes | yes | - |
| 2 | child **holding** hat | 51-54.8 | child **holding** hat | 48.3-54.8 | 0.58 | yes | yes | - |
| 3 | child **lying on** carpet | 43.8-49.2 | child **lying on** carpet | 43.8-48.8 | 0.93 | yes | yes | - |
| 4 | child **lying on** carpet | 43.8-49.2 | child **lying on** carpet | 43.8-48.8 | 0.93 | yes | yes | - |
| 5 | child **in front of** wall | 0-54.8 | (child **next to** child) | 0-54.8 | 1.00 | no | no | words: object 'wall' vs 'child' rejected by the judge |
| 6 | child **in front of** wall | 0-54.8 | (child **next to** child) | 0-54.8 | 1.00 | no | no | words: object 'wall' vs 'child' rejected by the judge |
| 7 | child **kissing** child | 16.8-19 | (child **hugging** child) | 0-27.3, 40.5-43.8 | 0.07 | no | no | time: overlap 0.07, needs 0.5 (words accepted) |
| 8 | child **hugging** child | 0-24.2, 26.4-34.2, 40.4-43.8 | child **hugging** child | 0-32.1, 40.5-43.8 | 0.88 | yes | yes | - |

**Written by V7 but not in the human labels (10):** child wearing cloth (0-51.7); child next to child (0-54.8); child hugging child (0-27.3, 40.5-43.8); fan on carpet (19.5-33.3, 46.3-46.9, 54.3-54.8); child touching child (36.7-40.5); child touching cloth (46.3-46.9, 50.3-51.7); hat on carpet (43.8-48.3); child sitting on carpet (48.8-51.7); child sitting on carpet (48.8-51.7); cloth on fan (53.2-54.3)

# 1008_8843452460 (vidor, 37.6 s)

![Change map and looks for 1008_8843452460](v7_pilot_maps/1008_8843452460.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 2 8 30
- weak peaks (s): 27
- quiet stretches: 14-25 s
- scene cuts (s): 3 8 9 30 31 32

### Step 2. The code prepares the start

- backbone frames (s): 0, 7.48, 14.96, 22.44, 29.92, 37.4
- budget: 4 looks and 32 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (6):** 0, 7.4, 15, 22.4, 30, 37.4 s  (reported back: 6; reply parsed: True)

**New entities:** E1 = adult (woman in a green shirt and grey shorts); E2 = baby (baby in a light yellow outfit); E3 = ball (green striped watermelon-patterned ball); E4 = bed (bed with green and yellow striped sheet); E5 = toy (blue and white plush stick toy)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4 | E1 holding E3; E1 looking at E2 | - |
| 7.4 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4; E3 on E4 | E1 looking at E2 | - |
| 15.0 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4; E3 on E4 | - | - |
| 22.4 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4; E3 on E4 | - | - |
| 30.0 | E1 E2 E4 E5 | E1 sitting on E4; E2 lying on E4 | E1 holding E5 | - |
| 37.4 | E1 E2 E4 E5 | E1 sitting on E4; E2 lying on E4; E5 on E4 | E1 touching E5 | - |

**Next move:** look: Check the strong peaks and scene cuts to bound E1 holding E3, E1 holding E5, and any actions around 8s.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) sitting on E4 (bed) | state | 0, 7.4, 15, 22.4, 30, 37.4 | 0-37.6 (confirmed) |
| R2 | E2 (baby) lying on E4 (bed) | state | 0, 7.4, 15, 22.4, 30, 37.4 | 0-37.6 (confirmed) |
| R3 | E1 (adult) holding E3 (ball) | action | 0 | 0-3.7 (seen once) |
| R4 | E1 (adult) looking at E2 (baby) | action | 0; 7.4 | 0-7.5 (seen once); 3.7-11.2 (seen once) |
| R5 | E3 (ball) on E4 (bed) | state | 7.4, 15, 22.4 | 3.7-26.2 (start/end rough) |
| R6 | E1 (adult) holding E5 (toy) | action | 30 | 26.2-33.7 (seen once) |
| R7 | E5 (toy) on E4 (bed) | state | 37.4 | 33.7-37.6 (start/end rough) |
| R8 | E1 (adult) touching E5 (toy) | action | 37.4 | 33.7-37.6 (seen once) |

**Still open:** R3 0-0 s (seen once); R4 0-0 s (seen once); R4 7.4-7.4 s (seen once); R5 7.4-22.4 s (start/end rough); R6 30-30 s (seen once); R7 37.4-37.4 s (start/end rough); R8 37.4-37.4 s (seen once)

**Budget after:** 3 look(s) and 26 frame(s) left

### Look 2 (look)

**Why this look:** Check the strong peaks and scene cuts to bound E1 holding E3, E1 holding E5, and any actions around 8s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 0.5-5 | 6 | When does E1 stop holding E3? | 0.5-5.0 s, 6 frames |
| B | 7-11.5 | 6 | What actions happen around 8-9s? | 7.0-11.5 s, 6 frames |
| C | 26.5-32.5 | 7 | When does E1 start holding E5? | 26.5-32.5 s, 7 frames |

**Frames shown (19):** 0.4, 1.4, 2.4, 3.2, 4, 5, 7, 8, 8.8, 9.6, 10.6, 11.6, 26.4, 27.6, 28.4, 29.6, 30.4, 31.6, 32.4 s  (reported back: 19; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.4 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4 | E1 holding E3; E1 looking at E2 | - |
| 1.4 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4 | E1 throwing E3; E1 looking at E3 | - |
| 2.4 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4 | E1 holding E3; E1 looking at E3 | - |
| 3.2 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4 | E1 holding E3; E2 touching E3; E1 looking at E2 | - |
| 4.0 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4 | E1 touching E3; E2 holding E3; E1 looking at E2 | - |
| 5.0 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4 | E1 holding E3; E2 touching E3; E1 looking at E2 | - |
| 7.0 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4; E3 on E4 | E1 looking at E2 | - |
| 8.0 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4; E3 on E4 | - | E1 looking at E2 |
| 8.8 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4; E3 on E4 | E2 looking at E3 | E1 looking at E2 |
| 9.6 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4; E3 on E4 | - | E1 looking at E2 |
| 10.6 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4; E3 on E4 | - | E1 looking at E2 |
| 11.6 | E1 E2 E3 E4 | E1 sitting on E4; E2 lying on E4; E3 on E4 | E2 looking at E3 | E1 looking at E2 |
| 26.4 | E1 E2 E3 E4 E5 | E1 sitting on E4; E2 lying on E4; E3 on E4 | E1 holding E5 | E1 looking at E2 |
| 27.6 | E1 E2 E3 E4 E5 | E1 sitting on E4; E2 lying on E4; E3 on E4; E5 on E4 | E1 touching E3; E2 looking at E3 | E1 looking at E2 |
| 28.4 | E1 E2 E4 E5 | E1 sitting on E4; E2 lying on E4 | E1 holding E5 | E1 looking at E2 |
| 29.6 | E1 E2 E4 E5 | E1 sitting on E4; E2 lying on E4 | E1 holding E5 | E1 looking at E2 |
| 30.4 | E1 E2 E4 E5 | E1 sitting on E4; E2 lying on E4 | E1 holding E5 | E1 looking at E2 |
| 31.6 | E1 E2 E4 E5 | E1 sitting on E4; E2 lying on E4 | E1 holding E5 | E1 looking at E2 |
| 32.4 | E1 E2 E4 E5 | E1 sitting on E4; E2 lying on E4 | E1 holding E5 | E1 looking at E2 |

**Accepted without looking again:** R8: A brief touch at the end of the video; one frame is enough.

**Next move:** answer: All major states and actions have been localized and confirmed.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) sitting on E4 (bed) | state | 0, 0.4, 1.4, 2.4, 3.2, 4, 5, 7, 7.4, 8, 8.8, 9.6, 10.6, 11.6, 15, 22.4, 26.4, 27.6, 28.4, 29.6, 30, 30.4, 31.6, 32.4, 37.4 | 0-37.6 (confirmed) |
| R2 | E2 (baby) lying on E4 (bed) | state | 0, 0.4, 1.4, 2.4, 3.2, 4, 5, 7, 7.4, 8, 8.8, 9.6, 10.6, 11.6, 15, 22.4, 26.4, 27.6, 28.4, 29.6, 30, 30.4, 31.6, 32.4, 37.4 | 0-37.6 (confirmed) |
| R3 | E1 (adult) holding E3 (ball) | action | 0, 0.4; 2.4, 3.2; 5 | 0-0.9 (confirmed); 1.9-3.6 (confirmed); 4.5-6 (seen once) |
| R4 | E1 (adult) looking at E2 (baby) | action | 0, 0.4; 3.2, 4, 5, 7, 7.4 | 0-0.9 (confirmed); 2.8-11.2 (start/end rough) |
| R5 | E3 (ball) on E4 (bed) | state | 7, 7.4, 8, 8.8, 9.6, 10.6, 11.6, 15, 22.4, 26.4, 27.6 | 6-28 (confirmed) |
| R6 | E1 (adult) holding E5 (toy) | action | 26.4; 28.4, 29.6, 30, 30.4, 31.6, 32.4 | 24.4-27 (seen once); 28-34.9 (start/end rough) |
| R7 | E5 (toy) on E4 (bed) | state | 27.6; 37.4 | 27-28 (confirmed); 34.9-37.6 (start/end rough) |
| R8 | E1 (adult) touching E5 (toy) | action | 37.4 | 34.9-37.6 (seen once) ACCEPTED: A brief touch at the end of the video; one frame is enough. |
| R9 | E1 (adult) throwing E3 (ball) | action | 1.4 | 0.9-1.9 (seen once) |
| R10 | E1 (adult) looking at E3 (ball) | action | 1.4, 2.4 | 0.9-2.8 (confirmed) |
| R11 | E2 (baby) touching E3 (ball) | action | 3.2; 5 | 2.8-3.6 (seen once); 4.5-6 (seen once) |
| R12 | E1 (adult) touching E3 (ball) | action | 4; 27.6 | 3.6-4.5 (seen once); 27-28 (seen once) |
| R13 | E2 (baby) holding E3 (ball) | action | 4 | 3.6-4.5 (seen once) |
| R14 | E2 (baby) looking at E3 (ball) | action | 8.8; 11.6; 27.6 | 8.4-9.2 (seen once); 11.1-13.3 (seen once); 27-28 (seen once) |

**Still open:** R3 5-5 s (seen once); R4 3.2-7.4 s (start/end rough); R6 26.4-26.4 s (seen once); R6 28.4-32.4 s (start/end rough); R7 37.4-37.4 s (start/end rough); R9 1.4-1.4 s (seen once); R11 3.2-3.2 s (seen once); R11 5-5 s (seen once); R12 4-4 s (seen once); R12 27.6-27.6 s (seen once); R13 4-4 s (seen once); R14 8.8-8.8 s (seen once); R14 11.6-11.6 s (seen once); R14 27.6-27.6 s (seen once)

**Budget after:** 2 look(s) and 7 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| adult **sitting on** bed | 0-37.6 |
| baby **lying on** bed | 0-37.6 |
| adult **holding** ball | 0-6 |
| adult **looking at** baby | 0-0.9, 2.8-11.2 |
| ball **on** bed | 6-28 |
| adult **holding** toy | 24.4-34.9 |
| toy **on** bed | 27-28, 34.9-37.6 |
| adult **touching** toy | 34.9-37.6 |
| adult **throwing** ball | 0.9-1.9 |
| adult **looking at** ball | 0.9-2.8 |
| baby **touching** ball | 2.8-6 |
| adult **touching** ball | 3.6-4.5, 27-28 |
| baby **holding** ball | 3.6-4.5 |
| baby **looking at** ball | 8.4-9.2, 11.1-13.3, 27-28 |


## Human labels against what V7 wrote

**Human relations: 10. Right: strict 3 of 10, lenient 4 of 10. V7 wrote 14 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **holding** ball | 0-1.2, 2-6.4 | adult **holding** ball | 0-6 | 0.81 | yes | yes | - |
| 2 | adult **throwing** ball | 1.2-2 | adult **throwing** ball | 0.9-1.9 | 0.64 | yes | yes | - |
| 3 | pillow **on** bed | 0-37.6 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 4 | child **holding** ball | 16.2-29 | (adult **holding** toy) | 24.4-34.9 | 0.25 | no | no | time: overlap 0.25, needs 0.5 (words accepted) |
| 5 | ball **on** bed | 35-134 | (toy **on** bed) | 27-28, 34.9-37.6 | 0.03 | no | no | time: overlap 0.03, needs 0.5 (words accepted) |
| 6 | adult **holding** toy | 22.8-27.6, 29.4-31.6 | (adult **holding** toy) | 24.4-34.9 | 0.45 | no | no | time: overlap 0.45, needs 0.5 (words accepted) |
| 7 | toy **touching** ball | 25.8-26.2 | (ball **on** bed) | 6-28 | 0.02 | no | no | words: object 'ball' vs 'bed' rejected by the judge |
| 8 | adult **sitting on** bed | 0-37.6 | adult **sitting on** bed | 0-37.6 | 1.00 | yes | yes | - |
| 9 | child **lying on** bed | 0-37.6 | baby **lying on** bed | 0-37.6 | 1.00 | no | yes | strict no: different words (subject 'child' vs 'baby'); lenient yes |
| 10 | pillow **on** bed | 0-37.6 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |

**Written by V7 but not in the human labels (10):** adult looking at baby (0-0.9, 2.8-11.2); ball on bed (6-28); adult holding toy (24.4-34.9); toy on bed (27-28, 34.9-37.6); adult touching toy (34.9-37.6); adult looking at ball (0.9-2.8); baby touching ball (2.8-6); adult touching ball (3.6-4.5, 27-28); baby holding ball (3.6-4.5); baby looking at ball (8.4-9.2, 11.1-13.3, 27-28)

# 1011_8212773822 (vidor, 61.0 s)

![Change map and looks for 1011_8212773822](v7_pilot_maps/1011_8212773822.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 33 37 39 43 56 59
- weak peaks (s): none
- quiet stretches: 2-22 s
- scene cuts (s): 55 56 57 60

### Step 2. The code prepares the start

- backbone frames (s): 0, 7.6, 15.2, 22.8, 30.4, 38, 45.6, 53.2, 60.8
- budget: 4 looks and 40 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (9):** 0, 7.6, 15.2, 22.8, 30.4, 38, 45.6, 53.2, 60.8 s  (reported back: 9; reply parsed: True)

**New entities:** E1 = adult (woman in a grey long-sleeve shirt and black pants); E2 = adult (man in a brown t-shirt and dark jeans); E3 = child (young child in a striped shirt and jeans); E4 = sofa (black leather sofa); E5 = cup (white mug held by E1); E6 = floor (light-colored carpeted floor); E7 = dog (large white dog); E8 = blanket (light blue blanket on the floor); E9 = hat (red hat on the blue blanket); E10 = tv (television in the background); E11 = cup (striped mug on the foreground table); E12 = table (black foreground table or ottoman)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 | E1 sitting on E4; E3 sitting on E2; E2 on E6; E8 on E6; E9 on E8 | E1 holding E5; E2 carrying E3; E1 looking at E2 | - |
| 7.6 | E1 E2 E3 E4 E5 E6 E8 E9 E10 | E1 sitting on E4; E3 sitting on E2; E2 on E6; E8 on E6; E9 on E8 | E1 holding E5; E2 carrying E3; E1 looking at E2 | - |
| 15.2 | E1 E2 E3 E4 E5 E6 E8 E9 E10 | E1 sitting on E4; E3 sitting on E2; E2 on E6; E8 on E6; E9 on E8 | E1 holding E5; E2 carrying E3; E1 looking at E2 | - |
| 22.8 | E1 E2 E3 E4 E6 E7 E8 E9 E10 | E1 sitting on E4; E3 sitting on E2; E2 on E6; E7 on E6; E8 on E6; E9 on E8 | E2 carrying E3; E1 looking at E7 | E1 holding E5 |
| 30.4 | E1 E2 E3 E4 E5 E6 E7 E8 E10 | E1 sitting on E4; E2 on E6; E3 on E8; E7 on E6; E8 on E6 | E1 holding E5 | - |
| 38.0 | E1 E2 E4 E5 E6 E7 E11 E12 | E1 sitting on E4; E2 on E6; E11 on E12 | E1 holding E5 | - |
| 45.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E4; E3 sitting on E2; E2 on E6; E8 on E6; E9 on E8 | E1 holding E5; E2 carrying E3; E1 looking at E2 | - |
| 53.2 | E1 E2 E3 E4 E5 E6 E10 | E1 sitting on E4; E3 sitting on E2; E2 on E6 | E1 holding E5; E2 carrying E3; E2 holding E3 | - |
| 60.8 | E1 E2 E4 E6 E8 E9 E11 E12 | E1 sitting on E4; E2 on E6; E8 on E6; E9 on E8; E11 on E12 | E2 touching E9 | - |

**Next move:** look: Check when E3 gets off and back on E2's back, and inspect the strong peaks at 33-43s and 56-59s.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) sitting on E4 (sofa) | state | 0, 7.6, 15.2, 22.8, 30.4, 38, 45.6, 53.2, 60.8 | 0-61 (confirmed) |
| R2 | E3 (child) sitting on E2 (adult) | state | 0, 7.6, 15.2, 22.8; 45.6, 53.2 | 0-26.6 (start/end rough); 38-57 (start/end rough) |
| R3 | E2 (adult) on E6 (floor) | state | 0, 7.6, 15.2, 22.8, 30.4, 38, 45.6, 53.2, 60.8 | 0-61 (confirmed) |
| R4 | E8 (blanket) on E6 (floor) | state | 0, 7.6, 15.2, 22.8, 30.4, 45.6, 60.8 | 0-61 (confirmed) |
| R5 | E9 (hat) on E8 (blanket) | state | 0, 7.6, 15.2, 22.8, 45.6, 60.8 | 0-61 (confirmed) |
| R6 | E1 (adult) holding E5 (cup) | action | 0; 7.6; 15.2; 30.4; 38; 45.6; 53.2 | 0-3.8 (seen once); 3.8-11.4 (seen once); 11.4-19 (seen once); 26.6-34.2 (seen once); 34.2-41.8 (seen once); 41.8-49.4 (seen once); 49.4-57 (seen once) |
| R7 | E2 (adult) carrying E3 (child) | action | 0; 7.6; 15.2; 22.8; 45.6; 53.2 | 0-15.2 (seen once); 3.8-19 (seen once); 11.4-22.8 (seen once); 19-26.6 (seen once); 38-49.4 (seen once); 41.8-57 (seen once) |
| R8 | E1 (adult) looking at E2 (adult) | action | 0; 7.6; 15.2; 45.6 | 0-11.4 (seen once); 3.8-15.2 (seen once); 11.4-19 (seen once); 41.8-49.4 (seen once) |
| R9 | E7 (dog) on E6 (floor) | state | 22.8, 30.4 | 19-34.2 (start/end rough) |
| R10 | E1 (adult) looking at E7 (dog) | action | 22.8 | 19-26.6 (seen once) |
| R11 | E3 (child) on E8 (blanket) | state | 30.4 | 26.6-38 (start/end rough) |
| R12 | E11 (cup) on E12 (table) | state | 38, 60.8 | 34.2-61 (start/end rough) |
| R13 | E2 (adult) holding E3 (child) | action | 53.2 | 49.4-57 (seen once) |
| R14 | E2 (adult) touching E9 (hat) | action | 60.8 | 53.2-61 (seen once) |

**Still open:** R2 0-22.8 s (start/end rough); R2 45.6-53.2 s (start/end rough); R6 0-0 s (seen once); R6 7.6-7.6 s (seen once); R6 15.2-15.2 s (seen once); R6 30.4-30.4 s (seen once); R6 38-38 s (seen once); R6 45.6-45.6 s (seen once); R6 53.2-53.2 s (seen once); R7 0-0 s (seen once); R7 7.6-7.6 s (seen once); R7 15.2-15.2 s (seen once); R7 22.8-22.8 s (seen once); R7 45.6-45.6 s (seen once); R7 53.2-53.2 s (seen once); R8 0-0 s (seen once); R8 7.6-7.6 s (seen once); R8 15.2-15.2 s (seen once); R8 45.6-45.6 s (seen once); R9 22.8-30.4 s (start/end rough); R10 22.8-22.8 s (seen once); R11 30.4-30.4 s (start/end rough); R12 38-60.8 s (start/end rough); R13 53.2-53.2 s (seen once); R14 60.8-60.8 s (seen once)

**Budget after:** 3 look(s) and 31 frame(s) left

### Look 2 (look)

**Why this look:** Check when E3 gets off and back on E2's back, and inspect the strong peaks at 33-43s and 56-59s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 24-30 | 5 | When does E3 get off E2's back? | 24.0-30.0 s, 5 frames |
| B | 38-45 | 6 | When does E3 get back on E2's back? | 38.0-45.0 s, 6 frames |
| C | 54-60.8 | 5 | What happens during the peaks at 56s and 59s? | 54.0-60.8 s, 5 frames |

**Frames shown (16):** 24, 25.6, 27, 28.4, 30, 38, 39.4, 40.8, 42.2, 43.6, 45, 54, 55.6, 57.4, 59.2, 60.8 s  (reported back: 16; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 24.0 | E1 E2 E3 E4 E6 E7 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 sitting on E2; E7 on E6; E8 on E6; E9 on E8 | E1 looking at E2; E2 carrying E3 | - |
| 25.6 | E1 E2 E3 E4 E6 E7 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 sitting on E2; E7 on E6; E8 on E6; E9 on E8 | E1 looking at E2; E2 carrying E3 | - |
| 27.0 | E1 E2 E3 E4 E6 E7 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 on E6; E7 on E6; E8 on E6; E9 on E8 | E1 looking at E2; E2 touching E3 | - |
| 28.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 on E8; E7 on E6; E8 on E6; E9 on E8 | E1 holding E5; E1 looking at E2; E2 looking at E3; E2 touching E3 | - |
| 30.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 on E8; E7 on E6; E8 on E6; E9 on E8 | E1 holding E5; E1 looking at E2; E2 looking at E3 | - |
| 38.0 | E1 E2 E4 E5 E6 E7 E11 E12 | E1 sitting on E4; E2 on E6; E7 on E6; E11 on E12 | E1 holding E5 | - |
| 39.4 | E1 E2 E3 E4 E5 E6 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 sitting on E2; E8 on E6; E9 on E8 | E1 holding E5; E1 looking at E2; E2 carrying E3 | - |
| 40.8 | E1 E2 E3 E4 E5 E6 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 sitting on E2; E8 on E6; E9 on E8 | E1 holding E5; E1 looking at E2; E2 carrying E3 | - |
| 42.2 | E1 E2 E3 E4 E5 E6 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 sitting on E2; E8 on E6; E9 on E8 | E1 holding E5; E2 carrying E3 | - |
| 43.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 sitting on E2; E7 on E6; E8 on E6; E9 on E8 | E1 holding E5; E2 carrying E3 | - |
| 45.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 sitting on E2; E7 on E6; E8 on E6; E9 on E8 | E1 holding E5; E1 looking at E2; E2 carrying E3 | - |
| 54.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 | E1 sitting on E4; E2 on E6; E3 sitting on E2; E8 on E6; E9 on E8 | E1 holding E5; E1 looking at E2; E2 carrying E3; E2 holding E3 | - |
| 55.6 | E1 E2 E4 E5 E6 E8 E10 E11 E12 | E1 sitting on E4; E2 on E6; E8 on E6; E11 on E12 | E1 holding E5; E1 looking at E2 | - |
| 57.4 | E1 E2 E4 E5 E6 E8 E9 E10 E12 | E1 sitting on E4; E2 on E6; E8 on E6; E9 on E8 | E1 holding E5; E1 looking at E2 | - |
| 59.2 | E1 E2 E6 E8 E9 E11 E12 | E2 on E6; E8 on E6; E9 on E8; E11 on E12 | - | - |
| 60.8 | E1 E2 E6 E8 E9 E11 E12 | E2 on E6; E8 on E6; E9 on E8; E11 on E12 | E2 touching E9 | - |

**Next move:** answer: All key state transitions (E3 getting off E2 between 25.6s and 27.0s, and getting back on between 38.0s and 39.4s) and the peaks at 56s and 59s (camera motion) have been resolved.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) sitting on E4 (sofa) | state | 0, 7.6, 15.2, 22.8, 24, 25.6, 27, 28.4, 30, 30.4, 38, 39.4, 40.8, 42.2, 43.6, 45, 45.6, 53.2, 54, 55.6, 57.4, 60.8 | 0-61 (confirmed) |
| R2 | E3 (child) sitting on E2 (adult) | state | 0, 7.6, 15.2, 22.8, 24, 25.6; 39.4, 40.8, 42.2, 43.6, 45, 45.6, 53.2, 54 | 0-26.3 (confirmed); 34.9-54.8 (start/end rough) |
| R3 | E2 (adult) on E6 (floor) | state | 0, 7.6, 15.2, 22.8, 24, 25.6, 27, 28.4, 30, 30.4, 38, 39.4, 40.8, 42.2, 43.6, 45, 45.6, 53.2, 54, 55.6, 57.4, 59.2, 60.8 | 0-61 (confirmed) |
| R4 | E8 (blanket) on E6 (floor) | state | 0, 7.6, 15.2, 22.8, 24, 25.6, 27, 28.4, 30, 30.4, 39.4, 40.8, 42.2, 43.6, 45, 45.6, 54, 55.6, 57.4, 59.2, 60.8 | 0-61 (confirmed) |
| R5 | E9 (hat) on E8 (blanket) | state | 0, 7.6, 15.2, 22.8, 24, 25.6, 27, 28.4, 30, 39.4, 40.8, 42.2, 43.6, 45, 45.6, 54, 57.4, 59.2, 60.8 | 0-61 (confirmed) |
| R6 | E1 (adult) holding E5 (cup) | action | 0; 7.6; 15.2; 28.4, 30, 30.4; 38, 39.4, 40.8, 42.2, 43.6, 45, 45.6; 53.2, 54, 55.6, 57.4 | 0-3.8 (seen once); 3.8-11.4 (seen once); 11.4-19 (seen once); 27.7-34.2 (start/end rough); 34.2-49.4 (start/end rough); 49.4-58.3 (start/end rough) |
| R7 | E2 (adult) carrying E3 (child) | action | 0; 7.6; 15.2; 22.8, 24, 25.6; 39.4, 40.8, 42.2, 43.6, 45, 45.6; 53.2, 54 | 0-13.5 (seen once); 3.8-17.3 (seen once); 11.4-21.1 (seen once); 19-26.3 (start/end rough); 34.9-49.4 (start/end rough); 41.8-54.8 (start/end rough) |
| R8 | E1 (adult) looking at E2 (adult) | action | 0; 7.6; 15.2; 24, 25.6, 27, 28.4, 30; 39.4, 40.8; 45, 45.6; 54, 55.6, 57.4 | 0-11.4 (seen once); 3.8-15.2 (seen once); 11.4-19 (seen once); 23.4-30.2 (confirmed); 38.7-41.5 (confirmed); 44.3-49.4 (start/end rough); 53.6-58.3 (confirmed) |
| R9 | E7 (dog) on E6 (floor) | state | 22.8, 24, 25.6, 27, 28.4, 30, 30.4, 38, 43.6, 45 | 19-45.3 (start/end rough) |
| R10 | E1 (adult) looking at E7 (dog) | action | 22.8 | 19-23.4 (seen once) |
| R11 | E3 (child) on E8 (blanket) | state | 28.4, 30, 30.4 | 27.7-34.9 (start/end rough) |
| R12 | E11 (cup) on E12 (table) | state | 38, 55.6, 59.2, 60.8 | 34.2-61 (start/end rough) |
| R13 | E2 (adult) holding E3 (child) | action | 53.2, 54 | 49.4-54.8 (start/end rough) |
| R14 | E2 (adult) touching E9 (hat) | action | 60.8 | 60-61 (seen once) |
| R15 | E3 (child) on E6 (floor) | state | 27 | 26.3-27.7 (confirmed) |
| R16 | E2 (adult) touching E3 (child) | action | 27, 28.4 | 26.3-29.2 (confirmed) |
| R17 | E2 (adult) looking at E3 (child) | action | 28.4, 30 | 27.7-30.2 (confirmed) |

**Still open:** R2 39.4-54 s (start/end rough); R6 0-0 s (seen once); R6 7.6-7.6 s (seen once); R6 15.2-15.2 s (seen once); R6 28.4-30.4 s (start/end rough); R6 38-45.6 s (start/end rough); R6 53.2-57.4 s (start/end rough); R7 0-0 s (seen once); R7 7.6-7.6 s (seen once); R7 15.2-15.2 s (seen once); R7 22.8-25.6 s (start/end rough); R7 39.4-45.6 s (start/end rough); R7 53.2-54 s (start/end rough); R8 0-0 s (seen once); R8 7.6-7.6 s (seen once); R8 15.2-15.2 s (seen once); R8 45-45.6 s (start/end rough); R9 22.8-45 s (start/end rough); R10 22.8-22.8 s (seen once); R11 28.4-30.4 s (start/end rough); R12 38-60.8 s (start/end rough); R13 53.2-54 s (start/end rough); R14 60.8-60.8 s (seen once)

**Budget after:** 2 look(s) and 15 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| adult **sitting on** sofa | 0-61 |
| child **sitting on** adult | 0-26.3, 34.9-54.8 |
| adult **on** floor | 0-61 |
| blanket **on** floor | 0-61 |
| hat **on** blanket | 0-61 |
| adult **holding** cup | 0-19, 27.7-58.3 |
| adult **carrying** child | 0-26.3, 34.9-54.8 |
| adult **looking at** adult | 0-19, 23.4-30.2, 38.7-41.5, 44.3-49.4, 53.6-58.3 |
| dog **on** floor | 19-45.3 |
| adult **looking at** dog | 19-23.4 |
| child **on** blanket | 27.7-34.9 |
| cup **on** table | 34.2-61 |
| adult **holding** child | 49.4-54.8 |
| adult **touching** hat | 60-61 |
| child **on** floor | 26.3-27.7 |
| adult **touching** child | 26.3-29.2 |
| adult **looking at** child | 27.7-30.2 |


## Human labels against what V7 wrote

**Human relations: 10. Right: strict 4 of 10, lenient 5 of 10. V7 wrote 17 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | pillow **on** sofa | 0-61 | (blanket **on** floor) | 0-61 | 1.00 | no | no | words: object 'sofa' vs 'floor' rejected by the judge |
| 2 | pillow **on** others | 0-61 | (blanket **on** floor) | 0-61 | 1.00 | no | no | words: object 'others' vs 'floor' rejected by the judge |
| 3 | hat **on** others | 0-61 | (hat **on** blanket) | 0-61 | 1.00 | no | no | words: object 'others' vs 'blanket' rejected by the judge |
| 4 | child **climbing** adult | 34-39 | (adult **touching** child) | 26.3-29.2 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 5 | adult **sitting on** sofa | 0-61 | adult **sitting on** sofa | 0-61 | 1.00 | yes | yes | - |
| 6 | adult **on** floor | 0-61 | adult **on** floor | 0-61 | 1.00 | yes | yes | - |
| 7 | adult **carrying** child | 0-27.2, 38.8-61 | adult **carrying** child | 0-26.3, 34.9-54.8 | 0.79 | yes | yes | - |
| 8 | child **sitting on** adult | 0-24.6, 39-55 | child **sitting on** adult | 0-26.3, 34.9-54.8 | 0.87 | yes | yes | - |
| 9 | dog **walking on** floor | 19.2-34.2 | dog **on** floor | 19-45.3 | 0.57 | no | yes | strict no: different words (predicate 'walking on' vs 'on'); lenient yes |
| 10 | sofa **in front of** sofa | 0-61 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |

**Written by V7 but not in the human labels (12):** blanket on floor (0-61); hat on blanket (0-61); adult holding cup (0-19, 27.7-58.3); adult looking at adult (0-19, 23.4-30.2, 38.7-41.5, 44.3-49.4, 53.6-58.3); adult looking at dog (19-23.4); child on blanket (27.7-34.9); cup on table (34.2-61); adult holding child (49.4-54.8); adult touching hat (60-61); child on floor (26.3-27.7); adult touching child (26.3-29.2); adult looking at child (27.7-30.2)

# 1019_6076181626 (vidor, 46.4 s)

![Change map and looks for 1019_6076181626](v7_pilot_maps/1019_6076181626.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 4 17
- weak peaks (s): none
- quiet stretches: 27-38 s
- scene cuts (s): none

### Step 2. The code prepares the start

- backbone frames (s): 0, 7.7, 15.4, 23.1, 30.8, 38.5, 46.2
- budget: 4 looks and 35 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (7):** 0, 7.6, 15.4, 23.2, 30.8, 38.4, 46.2 s  (reported back: 7; reply parsed: True)

**New entities:** E1 = cat (black and white cat); E2 = cat (black cat with a collar); E3 = box (brown cardboard box); E4 = toy (fuzzy cat wand toy); E5 = floor (grey carpeted floor and tiled floor); E6 = wall (white wall)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E5 E6 | E1 on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E3; E1 playing with E4 | - |
| 7.6 | E1 E2 E3 E4 E5 E6 | E1 lying on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 looking at E4 | - |
| 15.4 | E1 E2 E3 E4 E5 E6 | E1 lying on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E1 touching E4; E2 looking at E4 | - |
| 23.2 | E1 E2 E3 E4 E5 E6 | E1 lying on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E4; E1 looking at E4 | - |
| 30.8 | E1 E2 E3 E4 E5 E6 | E1 on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 looking at E4 | - |
| 38.4 | E1 E2 E3 E4 E5 E6 | E1 on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 looking at E4; E1 touching E3 | - |
| 46.2 | E1 E4 E5 E6 | E1 on E5; E1 next to E6 | E1 looking at E4 | - |

**Next move:** look: Check the strong peaks at 4s and 17s, and the transition between 38.4s and 46.2s.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (cat) on E5 (floor) | state | 0; 30.8, 38.4, 46.2 | 0-3.8 (start/end rough); 27-46.4 (start/end rough) |
| R2 | E2 (cat) on E5 (floor) | state | 0, 7.6, 15.4, 23.2, 30.8, 38.4 | 0-42.3 (start/end rough) |
| R3 | E3 (box) on E5 (floor) | state | 0, 7.6, 15.4, 23.2, 30.8, 38.4 | 0-42.3 (start/end rough) |
| R4 | E3 (box) next to E6 (wall) | state | 0, 7.6, 15.4, 23.2, 30.8, 38.4 | 0-42.3 (start/end rough) |
| R5 | E1 (cat) next to E3 (box) | state | 0, 7.6, 15.4, 23.2, 30.8, 38.4 | 0-42.3 (start/end rough) |
| R6 | E2 (cat) next to E3 (box) | state | 0, 7.6, 15.4, 23.2, 30.8, 38.4 | 0-42.3 (start/end rough) |
| R7 | E2 (cat) touching E3 (box) | action | 0 | 0-3.8 (seen once) |
| R8 | E1 (cat) playing with E4 (toy) | action | 0 | 0-3.8 (seen once) |
| R9 | E1 (cat) lying on E5 (floor) | state | 7.6, 15.4, 23.2 | 3.8-27 (start/end rough) |
| R10 | E2 (cat) looking at E4 (toy) | action | 7.6; 15.4; 30.8; 38.4 | 3.8-15.4 (seen once); 7.7-19.3 (seen once); 27-34.6 (seen once); 30.8-42.3 (seen once) |
| R11 | E1 (cat) touching E4 (toy) | action | 15.4 | 11.5-19.3 (seen once) |
| R12 | E2 (cat) touching E4 (toy) | action | 23.2 | 19.3-27 (seen once) |
| R13 | E1 (cat) looking at E4 (toy) | action | 23.2; 46.2 | 19.3-27 (seen once); 42.3-46.4 (seen once) |
| R14 | E1 (cat) touching E3 (box) | action | 38.4 | 34.6-42.3 (seen once) |
| R15 | E1 (cat) next to E6 (wall) | state | 46.2 | 42.3-46.4 (start/end rough) |

**Still open:** R1 0-0 s (start/end rough); R1 30.8-46.2 s (start/end rough); R2 0-38.4 s (start/end rough); R3 0-38.4 s (start/end rough); R4 0-38.4 s (start/end rough); R5 0-38.4 s (start/end rough); R6 0-38.4 s (start/end rough); R7 0-0 s (seen once); R8 0-0 s (seen once); R9 7.6-23.2 s (start/end rough); R10 7.6-7.6 s (seen once); R10 15.4-15.4 s (seen once); R10 30.8-30.8 s (seen once); R10 38.4-38.4 s (seen once); R11 15.4-15.4 s (seen once); R12 23.2-23.2 s (seen once); R13 23.2-23.2 s (seen once); R13 46.2-46.2 s (seen once); R14 38.4-38.4 s (seen once); R15 46.2-46.2 s (start/end rough)

**Budget after:** 3 look(s) and 28 frame(s) left

### Look 2 (look)

**Why this look:** Check the strong peaks at 4s and 17s, and the transition between 38.4s and 46.2s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 2-6 | 4 | What happens around the 4s peak with E1, E2, and E4? | 2.0-6.0 s, 4 frames |
| B | 15-19 | 4 | What happens around the 17s peak with E1, E2, and E4? | 15.0-19.0 s, 4 frames |
| C | 39-45 | 4 | When do E2 and E3 leave the view? | 39.0-45.0 s, 4 frames |

**Frames shown (12):** 2, 3.4, 4.6, 6, 15, 16.4, 17.6, 19, 39, 41, 43, 45 s  (reported back: 12; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 2.0 | E1 E2 E3 E4 E5 E6 | E1 on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E3; E2 playing with E4 | - |
| 3.4 | E1 E2 E3 E4 E5 E6 | E1 on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E3; E1 playing with E4; E2 looking at E4 | - |
| 4.6 | E1 E2 E3 E4 E5 E6 | E1 on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E3; E1 looking at E4; E2 looking at E4 | - |
| 6.0 | E1 E2 E3 E5 E6 | E1 on E5; E1 lying on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E3 | - |
| 15.0 | E1 E2 E3 E4 E5 E6 | E1 on E5; E1 lying on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E3; E1 touching E4; E2 looking at E4 | - |
| 16.4 | E1 E2 E3 E4 E5 E6 | E1 on E5; E1 lying on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E3; E1 looking at E4; E2 looking at E4 | - |
| 17.6 | E1 E2 E3 E4 E5 E6 | E1 on E5; E1 lying on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E1 touching E4; E2 looking at E4 | - |
| 19.0 | E1 E2 E3 E4 E5 E6 | E1 on E5; E1 lying on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E3; E1 touching E4 | - |
| 39.0 | E1 E2 E3 E4 E5 E6 | E1 on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3; E2 next to E3 | E2 touching E3; E2 touching E4 | - |
| 41.0 | E3 E5 E6 | E3 on E5; E3 next to E6 | - | - |
| 43.0 | E1 E2 E3 E4 E5 E6 | E1 on E5; E2 on E5; E3 on E5; E3 next to E6; E1 next to E3 | E2 touching E4 | - |
| 45.0 | E1 E3 E4 E5 E6 | E1 on E5; E1 next to E6; E3 on E5 | E1 looking at E4 | - |

**Accepted without looking again:** R7: brief paw touch on the box; R8: brief play with the wand toy; R10: brief glances at the moving toy; R11: brief paw touch on the toy; R12: brief paw touch on the toy; R13: brief glances at the moving toy; R14: brief paw touch on the box

**Next move:** answer: All strong peaks and the end of the video have been inspected, and the main states and actions are well-established.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (cat) on E5 (floor) | state | 0, 2, 3.4, 4.6, 6; 15; 16.4, 17.6, 19; 30.8, 38.4, 39, 43, 45, 46.2 | 0-6.8 (confirmed); 11.3-15.2 (start/end rough); 15.9-21.1 (start/end rough); 27-46.4 (start/end rough) |
| R2 | E2 (cat) on E5 (floor) | state | 0, 2, 3.4, 4.6, 6, 7.6, 15, 15.4, 16.4, 17.6, 19, 23.2, 30.8, 38.4, 39, 43 | 0-44 (confirmed) |
| R3 | E3 (box) on E5 (floor) | state | 0, 2, 3.4, 4.6, 6, 7.6, 15, 15.4, 16.4, 17.6, 19, 23.2, 30.8, 38.4, 39, 41, 43, 45 | 0-45.6 (confirmed) |
| R4 | E3 (box) next to E6 (wall) | state | 0, 2, 3.4, 4.6, 6, 7.6, 15, 15.4, 16.4, 17.6, 19, 23.2, 30.8, 38.4, 39, 41, 43 | 0-44 (confirmed) |
| R5 | E1 (cat) next to E3 (box) | state | 0, 2, 3.4, 4.6, 6, 7.6, 15, 15.4, 16.4, 17.6, 19, 23.2, 30.8, 38.4, 39, 43 | 0-44 (confirmed) |
| R6 | E2 (cat) next to E3 (box) | state | 0, 2, 3.4, 4.6, 6, 7.6, 15, 15.4, 16.4, 17.6, 19, 23.2, 30.8, 38.4, 39 | 0-41 (start/end rough) |
| R7 | E2 (cat) touching E3 (box) | action | 0, 2, 3.4, 4.6, 6; 15; 16.4; 19; 39 | 0-6.8 (confirmed); 11.3-15.2 (seen once); 15.9-17 (seen once); 18.3-21.1 (seen once); 38.7-41 (seen once) ACCEPTED: brief paw touch on the box |
| R8 | E1 (cat) playing with E4 (toy) | action | 0; 3.4 | 0-1 (seen once); 2.7-4 (seen once) ACCEPTED: brief play with the wand toy |
| R9 | E1 (cat) lying on E5 (floor) | state | 6, 7.6, 15, 15.4, 16.4, 17.6, 19, 23.2 | 5.3-27 (start/end rough) |
| R10 | E2 (cat) looking at E4 (toy) | action | 3.4, 4.6, 7.6; 15, 15.4, 16.4, 17.6; 30.8; 38.4 | 2.7-13.3 (start/end rough); 8.5-18.3 (start/end rough); 27-34.9 (seen once); 30.8-38.7 (seen once) ACCEPTED: brief glances at the moving toy |
| R11 | E1 (cat) touching E4 (toy) | action | 15, 15.4; 17.6, 19 | 11.3-15.9 (start/end rough); 17-21.1 (start/end rough) ACCEPTED: brief paw touch on the toy |
| R12 | E2 (cat) touching E4 (toy) | action | 23.2; 39; 43 | 21.1-27 (seen once); 38.7-40 (seen once); 40.7-44 (seen once) ACCEPTED: brief paw touch on the toy |
| R13 | E1 (cat) looking at E4 (toy) | action | 4.6; 16.4; 23.2; 45, 46.2 | 4-6.1 (seen once); 15.9-17 (seen once); 21.1-27 (seen once); 44-46.4 (confirmed) ACCEPTED: brief glances at the moving toy |
| R14 | E1 (cat) touching E3 (box) | action | 38.4 | 34.6-38.7 (seen once) ACCEPTED: brief paw touch on the box |
| R15 | E1 (cat) next to E6 (wall) | state | 45, 46.2 | 44-46.4 (confirmed) |
| R16 | E2 (cat) playing with E4 (toy) | action | 2 | 1-2.7 (seen once) |

**Still open:** R1 15-15 s (start/end rough); R1 16.4-19 s (start/end rough); R1 30.8-46.2 s (start/end rough); R6 0-39 s (start/end rough); R9 6-23.2 s (start/end rough); R16 2-2 s (seen once)

**Budget after:** 2 look(s) and 16 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| cat **on** floor | 0-6.8, 11.3-21.1, 27-46.4 |
| cat **on** floor | 0-44 |
| box **on** floor | 0-45.6 |
| box **next to** wall | 0-44 |
| cat **next to** box | 0-44 |
| cat **next to** box | 0-41 |
| cat **touching** box | 0-6.8, 11.3-21.1, 38.7-41 |
| cat **playing with** toy | 0-1, 2.7-4 |
| cat **lying on** floor | 5.3-27 |
| cat **looking at** toy | 2.7-18.3, 27-38.7 |
| cat **touching** toy | 11.3-21.1 |
| cat **touching** toy | 21.1-27, 38.7-44 |
| cat **looking at** toy | 4-6.1, 15.9-17, 21.1-27, 44-46.4 |
| cat **touching** box | 34.6-38.7 |
| cat **next to** wall | 44-46.4 |
| cat **playing with** toy | 1-2.7 |


## Human labels against what V7 wrote

**Human relations: 10. Right: strict 2 of 10, lenient 4 of 10. V7 wrote 16 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | cat **walking on** mat | 39.8-41.2 | (cat **on** floor) | 0-6.8, 11.3-21.1, 27-46.4 | 0.04 | no | no | time: overlap 0.04, needs 0.5 (words accepted) |
| 2 | box **on** mat | 0-46.4 | box **on** floor | 0-45.6 | 0.98 | no | yes | strict no: different words (object 'mat' vs 'floor'); lenient yes |
| 3 | adult **holding** toy | 0-46.4 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 4 | cat **playing with** toy | 2.4-39.8, 43.2-44 | (cat **touching** toy) | 11.3-21.1 | 0.26 | no | no | time: overlap 0.26, needs 0.5 (words accepted) |
| 5 | cat **in** box | 0.4-2.4, 32-33.2 | (cat **touching** box) | 0-6.8, 11.3-21.1, 38.7-41 | 0.10 | no | no | words: predicate 'in' vs 'touching' rejected by the judge |
| 6 | cat **lying on** mat | 4.6-26.4 | cat **lying on** floor | 5.3-27 | 0.94 | no | yes | strict no: different words (object 'mat' vs 'floor'); lenient yes |
| 7 | cat **playing with** toy | 0-43.2 | (cat **touching** toy) | 21.1-27, 38.7-44 | 0.24 | no | no | time: overlap 0.24, needs 0.5 (words accepted) |
| 8 | box **next to** wall | 0-44 | box **next to** wall | 0-44 | 1.00 | yes | yes | - |
| 9 | cat **next to** box | 0-37.8 | cat **next to** box | 0-41 | 0.92 | yes | yes | - |
| 10 | cat **sitting on** floor | 41.2-44.2 | (cat **on** floor) | 0-6.8, 11.3-21.1, 27-46.4 | 0.08 | no | no | time: overlap 0.08, needs 0.5 (words accepted) |

**Written by V7 but not in the human labels (12):** cat on floor (0-6.8, 11.3-21.1, 27-46.4); cat on floor (0-44); cat next to box (0-44); cat touching box (0-6.8, 11.3-21.1, 38.7-41); cat playing with toy (0-1, 2.7-4); cat looking at toy (2.7-18.3, 27-38.7); cat touching toy (11.3-21.1); cat touching toy (21.1-27, 38.7-44); cat looking at toy (4-6.1, 15.9-17, 21.1-27, 44-46.4); cat touching box (34.6-38.7); cat next to wall (44-46.4); cat playing with toy (1-2.7)

# 1024_3915869562 (vidor, 39.6 s)

![Change map and looks for 1024_3915869562](v7_pilot_maps/1024_3915869562.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 0 15 32
- weak peaks (s): 10 26 34
- quiet stretches: none
- scene cuts (s): none

### Step 2. The code prepares the start

- backbone frames (s): 0, 7.88, 15.76, 23.64, 31.52, 39.4
- budget: 4 looks and 32 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (6):** 0, 7.8, 15.8, 23.6, 31.6, 39.4 s  (reported back: 6; reply parsed: True)

**New entities:** E1 = adult (woman in light grey shirt and olive pants crouching on left); E2 = adult (person in grey TUAPA t-shirt and blue jeans on right); E3 = dog (fluffy golden dog lying on its back); E4 = dog (yellow labrador-like dog in background); E5 = dog (small brown and white dog on right); E6 = dog (black dog with red leash on right); E7 = floor (greyish-brown floor); E8 = cart (metal carts in background)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E5 standing on E7; E6 standing on E7; E8 on E7 | E1 caressing E3; E2 holding E6 | - |
| 7.8 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E5 sitting on E7; E6 standing on E7; E8 on E7 | E1 caressing E3; E2 holding E6 | - |
| 15.8 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E5 lying on E7; E6 standing on E7; E8 on E7 | E1 caressing E3; E2 caressing E3; E2 holding E6 | - |
| 23.6 | E1 E2 E3 E4 E5 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E5 lying on E7; E8 on E7 | E1 caressing E3 | - |
| 31.6 | E1 E3 E4 E7 | E1 on E7; E3 lying on E7; E4 sitting on E7 | E1 caressing E3 | - |
| 39.4 | E1 E2 E3 E4 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | - | - |

**Next move:** look: Refine when E2 starts and stops caressing E3 around 15.8s, and when E1 stops caressing E3 after 31.6s.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) on E7 (floor) | state | 0, 7.8, 15.8, 23.6, 31.6, 39.4 | 0-39.6 (confirmed) |
| R2 | E2 (adult) on E7 (floor) | state | 0, 7.8, 15.8, 23.6, 39.4 | 0-39.6 (confirmed) |
| R3 | E3 (dog) lying on E7 (floor) | state | 0, 7.8, 15.8, 23.6, 31.6, 39.4 | 0-39.6 (confirmed) |
| R4 | E4 (dog) sitting on E7 (floor) | state | 0, 7.8, 15.8, 23.6, 31.6, 39.4 | 0-39.6 (confirmed) |
| R5 | E5 (dog) standing on E7 (floor) | state | 0 | 0-3.9 (start/end rough) |
| R6 | E6 (dog) standing on E7 (floor) | state | 0, 7.8, 15.8 | 0-19.7 (start/end rough) |
| R7 | E8 (cart) on E7 (floor) | state | 0, 7.8, 15.8, 23.6, 39.4 | 0-39.6 (confirmed) |
| R8 | E1 (adult) caressing E3 (dog) | action | 0; 7.8; 15.8; 23.6; 31.6 | 0-19.7 (seen once); 3.9-23.6 (seen once); 11.8-27.6 (seen once); 19.7-31.5 (seen once); 27.6-35.5 (seen once) |
| R9 | E2 (adult) holding E6 (dog) | action | 0; 7.8; 15.8 | 0-3.9 (seen once); 3.9-11.8 (seen once); 11.8-19.7 (seen once) |
| R10 | E5 (dog) sitting on E7 (floor) | state | 7.8 | 3.9-11.8 (start/end rough) |
| R11 | E5 (dog) lying on E7 (floor) | state | 15.8, 23.6 | 11.8-27.6 (start/end rough) |
| R12 | E2 (adult) caressing E3 (dog) | action | 15.8 | 11.8-19.7 (seen once) |

**Still open:** R5 0-0 s (start/end rough); R6 0-15.8 s (start/end rough); R8 0-0 s (seen once); R8 7.8-7.8 s (seen once); R8 15.8-15.8 s (seen once); R8 23.6-23.6 s (seen once); R8 31.6-31.6 s (seen once); R9 0-0 s (seen once); R9 7.8-7.8 s (seen once); R9 15.8-15.8 s (seen once); R10 7.8-7.8 s (start/end rough); R11 15.8-23.6 s (start/end rough); R12 15.8-15.8 s (seen once)

**Budget after:** 3 look(s) and 26 frame(s) left

### Look 2 (look)

**Why this look:** Refine when E2 starts and stops caressing E3 around 15.8s, and when E1 stops caressing E3 after 31.6s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 14-18 | 5 | When does E2 start and stop caressing E3? | 14.0-18.0 s, 5 frames |
| B | 31.5-36.5 | 5 | When does E1 stop caressing E3? | 31.5-36.5 s, 5 frames |

**Frames shown (10):** 14, 15, 16, 17, 18, 31.6, 32.8, 34, 35.2, 36.4 s  (reported back: 10; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 14.0 | E1 E2 E3 E4 E6 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E6 standing on E7; E8 on E7 | E1 caressing E3; E2 caressing E3 | - |
| 15.0 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E6 standing on E7; E8 on E7 | E1 caressing E3; E2 caressing E3 | E5 lying on E7 |
| 16.0 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E5 lying on E7; E6 standing on E7; E8 on E7 | E1 caressing E3; E2 caressing E3; E2 holding E6 | - |
| 17.0 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E5 lying on E7; E6 standing on E7; E8 on E7 | E1 caressing E3; E2 holding E6 | - |
| 18.0 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E5 lying on E7; E6 standing on E7; E8 on E7 | E1 caressing E3; E2 holding E6 | - |
| 31.6 | E1 E3 E4 E7 | E1 on E7; E3 lying on E7; E4 sitting on E7 | E1 caressing E3 | - |
| 32.8 | E1 E2 E3 E4 E7 E8 | E1 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | E1 caressing E3 | - |
| 34.0 | E1 E2 E3 E4 E7 E8 | E1 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | E1 caressing E3 | - |
| 35.2 | E1 E2 E3 E4 E7 E8 | E1 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | E1 caressing E3 | - |
| 36.4 | E1 E3 E4 E6 E7 E8 | E1 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | E1 caressing E3 | E6 standing on E7 |

**Next move:** look: Find when E2 starts caressing E3 before 14.0s, and check if E1 stops caressing E3 before the end of the video.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) on E7 (floor) | state | 0, 7.8, 14, 15, 15.8, 16, 17, 18, 23.6, 31.6, 32.8, 34, 35.2, 36.4, 39.4 | 0-39.6 (confirmed) |
| R2 | E2 (adult) on E7 (floor) | state | 0, 7.8, 14, 15, 15.8, 16, 17, 18, 23.6; 39.4 | 0-28.2 (start/end rough); 37.3-39.6 (start/end rough) |
| R3 | E3 (dog) lying on E7 (floor) | state | 0, 7.8, 14, 15, 15.8, 16, 17, 18, 23.6, 31.6, 32.8, 34, 35.2, 36.4, 39.4 | 0-39.6 (confirmed) |
| R4 | E4 (dog) sitting on E7 (floor) | state | 0, 7.8, 14, 15, 15.8, 16, 17, 18, 23.6, 31.6, 32.8, 34, 35.2, 36.4, 39.4 | 0-39.6 (confirmed) |
| R5 | E5 (dog) standing on E7 (floor) | state | 0 | 0-3.9 (start/end rough) |
| R6 | E6 (dog) standing on E7 (floor) | state | 0, 7.8, 14, 15, 15.8, 16, 17, 18 | 0-20.8 (start/end rough) |
| R7 | E8 (cart) on E7 (floor) | state | 0, 7.8, 14, 15, 15.8, 16, 17, 18, 23.6, 32.8, 34, 35.2, 36.4, 39.4 | 0-39.6 (confirmed) |
| R8 | E1 (adult) caressing E3 (dog) | action | 0; 7.8; 14, 15, 15.8, 16, 17, 18; 23.6; 31.6, 32.8, 34, 35.2, 36.4 | 0-19.7 (seen once); 3.9-23.6 (seen once); 10.9-28.7 (start/end rough); 20.8-31.5 (seen once); 27.6-37.9 (start/end rough) |
| R9 | E2 (adult) holding E6 (dog) | action | 0; 7.8; 15.8, 16, 17, 18 | 0-7 (seen once); 3.9-10.9 (seen once); 15.4-20.8 (start/end rough) |
| R10 | E5 (dog) sitting on E7 (floor) | state | 7.8 | 3.9-11.4 (start/end rough) |
| R11 | E5 (dog) lying on E7 (floor) | state | 15.8, 16, 17, 18, 23.6 | 11.8-27.6 (start/end rough) |
| R12 | E2 (adult) caressing E3 (dog) | action | 14, 15, 15.8, 16 | 10.9-16.5 (start/end rough) |

**Still open:** R2 0-23.6 s (start/end rough); R2 39.4-39.4 s (start/end rough); R5 0-0 s (start/end rough); R6 0-18 s (start/end rough); R8 0-0 s (seen once); R8 7.8-7.8 s (seen once); R8 14-18 s (start/end rough); R8 23.6-23.6 s (seen once); R8 31.6-36.4 s (start/end rough); R9 0-0 s (seen once); R9 7.8-7.8 s (seen once); R9 15.8-18 s (start/end rough); R10 7.8-7.8 s (start/end rough); R11 15.8-23.6 s (start/end rough); R12 14-16 s (start/end rough)

**Budget after:** 2 look(s) and 16 frame(s) left

### Look 3 (look)

**Why this look:** Find when E2 starts caressing E3 before 14.0s, and check if E1 stops caressing E3 before the end of the video.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 10.5-14 | 4 | When does E2 start caressing E3? | 10.5-14.0 s, 4 frames |
| B | 36.5-39.4 | 4 | Does E1 stop caressing E3 before the end of the video? | 36.5-39.5 s, 4 frames |

**Frames shown (8):** 10.4, 11.6, 12.8, 14, 36.4, 37.4, 38.4, 39.4 s  (reported back: 8; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 10.4 | E1 E2 E3 E4 E5 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E5 lying on E7; E8 on E7 | E1 caressing E3 | - |
| 11.6 | E1 E2 E3 E4 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | E1 caressing E3; E2 caressing E3 | - |
| 12.8 | E1 E2 E3 E4 E7 E8 | E1 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | E1 caressing E3; E2 caressing E3 | - |
| 14.0 | E1 E2 E3 E4 E6 E7 E8 | E1 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | E1 caressing E3; E2 caressing E3 | - |
| 36.4 | E1 E3 E4 E6 E7 E8 | E1 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | E1 caressing E3 | - |
| 37.4 | E1 E3 E4 E6 E7 E8 | E1 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | - | - |
| 38.4 | E1 E2 E3 E4 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | - | - |
| 39.4 | E1 E2 E3 E4 E7 E8 | E1 on E7; E2 on E7; E3 lying on E7; E4 sitting on E7; E8 on E7 | - | - |

**Next move:** answer: Both questions are answered: E2 starts caressing E3 between 10.4s and 11.6s, and E1 stops caressing E3 between 36.4s and 37.4s.

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) on E7 (floor) | state | 0, 7.8, 10.4, 11.6, 12.8, 14, 15, 15.8, 16, 17, 18, 23.6, 31.6, 32.8, 34, 35.2, 36.4, 37.4, 38.4, 39.4 | 0-39.6 (confirmed) |
| R2 | E2 (adult) on E7 (floor) | state | 0, 7.8, 10.4, 11.6; 14, 15, 15.8, 16, 17, 18, 23.6; 38.4, 39.4 | 0-12.2 (confirmed); 13.4-28.2 (start/end rough); 36.8-39.6 (start/end rough) |
| R3 | E3 (dog) lying on E7 (floor) | state | 0, 7.8, 10.4, 11.6, 12.8, 14, 15, 15.8, 16, 17, 18, 23.6, 31.6, 32.8, 34, 35.2, 36.4, 37.4, 38.4, 39.4 | 0-39.6 (confirmed) |
| R4 | E4 (dog) sitting on E7 (floor) | state | 0, 7.8, 10.4, 11.6, 12.8, 14, 15, 15.8, 16, 17, 18, 23.6, 31.6, 32.8, 34, 35.2, 36.4, 37.4, 38.4, 39.4 | 0-39.6 (confirmed) |
| R5 | E5 (dog) standing on E7 (floor) | state | 0 | 0-3.9 (start/end rough) |
| R6 | E6 (dog) standing on E7 (floor) | state | 0, 7.8, 14, 15, 15.8, 16, 17, 18 | 0-27.7 (start/end rough) |
| R7 | E8 (cart) on E7 (floor) | state | 0, 7.8, 10.4, 11.6, 12.8, 14, 15, 15.8, 16, 17, 18, 23.6, 32.8, 34, 35.2, 36.4, 37.4, 38.4, 39.4 | 0-39.6 (confirmed) |
| R8 | E1 (adult) caressing E3 (dog) | action | 0; 7.8, 10.4, 11.6, 12.8, 14, 15, 15.8, 16, 17, 18; 23.6; 31.6, 32.8, 34, 35.2, 36.4 | 0-18.7 (seen once); 3.9-27.7 (start/end rough); 20.8-30.5 (seen once); 27.6-36.9 (start/end rough) |
| R9 | E2 (adult) holding E6 (dog) | action | 0; 7.8; 15.8, 16, 17, 18 | 0-7 (seen once); 3.9-10.9 (seen once); 15.4-20.8 (start/end rough) |
| R10 | E5 (dog) sitting on E7 (floor) | state | 7.8 | 3.9-9.1 (start/end rough) |
| R11 | E5 (dog) lying on E7 (floor) | state | 10.4, 15.8, 16, 17, 18, 23.6 | 9.1-27.6 (start/end rough) |
| R12 | E2 (adult) caressing E3 (dog) | action | 11.6, 12.8, 14, 15, 15.8, 16 | 11-16.5 (confirmed) |

**Still open:** R2 14-23.6 s (start/end rough); R2 38.4-39.4 s (start/end rough); R5 0-0 s (start/end rough); R6 0-18 s (start/end rough); R8 0-0 s (seen once); R8 7.8-18 s (start/end rough); R8 23.6-23.6 s (seen once); R8 31.6-36.4 s (start/end rough); R9 0-0 s (seen once); R9 7.8-7.8 s (seen once); R9 15.8-18 s (start/end rough); R10 7.8-7.8 s (start/end rough); R11 10.4-23.6 s (start/end rough)

**Budget after:** 1 look(s) and 8 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| adult **on** floor | 0-39.6 |
| adult **on** floor | 0-28.2, 36.8-39.6 |
| dog **lying on** floor | 0-39.6 |
| dog **sitting on** floor | 0-39.6 |
| dog **standing on** floor | 0-27.7 |
| cart **on** floor | 0-39.6 |
| adult **caressing** dog | 0-36.9 |
| adult **holding** dog | 0-10.9, 15.4-20.8 |
| dog **sitting on** floor | 3.9-9.1 |
| dog **lying on** floor | 9.1-27.6 |
| adult **caressing** dog | 11-16.5 |


## Human labels against what V7 wrote

**Human relations: 11. Right: strict 4 of 11, lenient 4 of 11. V7 wrote 11 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **caressing** dog | 11.4-16.8 | adult **caressing** dog | 11-16.5 | 0.88 | yes | yes | - |
| 2 | dog **sitting on** floor | 0-39.6 | dog **sitting on** floor | 0-39.6 | 1.00 | yes | yes | - |
| 3 | dog **in front of** adult | 0-39.6 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 4 | dog **in front of** dog | 0-39.6 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 5 | dog **in front of** dog | 0-39.6 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 6 | dog **lying on** floor | 0-39.6 | dog **lying on** floor | 0-39.6 | 1.00 | yes | yes | - |
| 7 | dog **in front of** dog | 0-39.6 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 8 | adult **caressing** dog | 0-39.6 | adult **caressing** dog | 0-36.9 | 0.93 | yes | yes | - |
| 9 | adult **in front of** dog | 0-39.6 | (adult **caressing** dog) | 0-36.9 | 0.93 | no | no | words: predicate 'in front of' vs 'caressing' rejected by the judge |
| 10 | adult **in front of** adult | 0-39.6 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 11 | adult **in front of** dog | 0-39.6 | (adult **caressing** dog) | 0-36.9 | 0.93 | no | no | words: predicate 'in front of' vs 'caressing' rejected by the judge |

**Written by V7 but not in the human labels (7):** adult on floor (0-39.6); adult on floor (0-28.2, 36.8-39.6); dog standing on floor (0-27.7); cart on floor (0-39.6); adult holding dog (0-10.9, 15.4-20.8); dog sitting on floor (3.9-9.1); dog lying on floor (9.1-27.6)

# 1120_7471812372 (vidor, 57.2 s)

![Change map and looks for 1120_7471812372](v7_pilot_maps/1120_7471812372.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 2 21 29 38 40
- weak peaks (s): 5 10
- quiet stretches: 45-53 s
- scene cuts (s): 2 22

### Step 2. The code prepares the start

- backbone frames (s): 0, 8.14, 16.29, 24.43, 32.57, 40.71, 48.86, 57
- budget: 4 looks and 39 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (8):** 0, 8.2, 16.2, 24.4, 32.6, 40.8, 48.8, 57 s  (reported back: 8; reply parsed: True)

**New entities:** E1 = adult (person in a red shirt and green pants); E2 = dog (black and white puppy); E3 = toy (blue toy); E4 = wall (white brick wall); E5 = bag (white waist pouch)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3; E2 playing with E3; E2 touching E1 | - |
| 8.2 | E1 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 touching E5 | - |
| 16.2 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3; E1 touching E2 | - |
| 24.4 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 touching E5; E2 touching E1 | - |
| 32.6 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 caressing E2; E2 touching E1 | - |
| 40.8 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3 | - |
| 48.8 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3; E1 touching E2; E2 playing with E3 | - |
| 57.0 | E1 E2 E3 E4 | E1 in front of E4 | E1 holding E2; E2 playing with E3 | - |

**Next move:** look: Check the strong peaks at 2s, 21s, 29s, 38s, and 40s to bound the actions.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) in front of E4 (wall) | state | 0, 8.2, 16.2, 24.4, 32.6, 40.8, 48.8, 57 | 0-57.2 (confirmed) |
| R2 | E1 (adult) wearing E5 (bag) | state | 0, 8.2, 16.2, 24.4, 32.6, 40.8, 48.8 | 0-52.9 (start/end rough) |
| R3 | E1 (adult) holding E3 (toy) | action | 0; 16.2; 40.8; 48.8 | 0-28.5 (seen once); 12.2-36.6 (seen once); 36.7-48.9 (seen once); 44.8-52.9 (seen once) |
| R4 | E2 (dog) playing with E3 (toy) | action | 0; 48.8; 57 | 0-8.1 (seen once); 44.8-52.9 (seen once); 48.9-57.2 (seen once) |
| R5 | E2 (dog) touching E1 (adult) | action | 0; 24.4; 32.6 | 0-8.1 (seen once); 20.3-32.6 (seen once); 24.4-36.7 (seen once) |
| R6 | E1 (adult) touching E5 (bag) | action | 8.2; 24.4 | 4.1-12.2 (seen once); 20.3-28.5 (seen once) |
| R7 | E1 (adult) touching E2 (dog) | action | 16.2; 48.8 | 8.1-20.3 (seen once); 44.8-52.9 (seen once) |
| R8 | E1 (adult) caressing E2 (dog) | action | 32.6 | 28.5-36.7 (seen once) |
| R9 | E1 (adult) holding E2 (dog) | action | 57 | 52.9-57.2 (seen once) |

**Still open:** R2 0-48.8 s (start/end rough); R3 0-0 s (seen once); R3 16.2-16.2 s (seen once); R3 40.8-40.8 s (seen once); R3 48.8-48.8 s (seen once); R4 0-0 s (seen once); R4 48.8-48.8 s (seen once); R4 57-57 s (seen once); R5 0-0 s (seen once); R5 24.4-24.4 s (seen once); R5 32.6-32.6 s (seen once); R6 8.2-8.2 s (seen once); R6 24.4-24.4 s (seen once); R7 16.2-16.2 s (seen once); R7 48.8-48.8 s (seen once); R8 32.6-32.6 s (seen once); R9 57-57 s (seen once)

**Budget after:** 3 look(s) and 31 frame(s) left

### Look 2 (look)

**Why this look:** Check the strong peaks at 2s, 21s, 29s, 38s, and 40s to bound the actions.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 1-4 | 4 | What happens around the 2s peak/cut? | 1.0-4.0 s, 4 frames |
| B | 20-23.5 | 4 | What happens around the 21s peak and 22s cut? | 20.0-23.5 s, 4 frames |
| C | 28-31 | 4 | When does E1 start caressing E2 around 29s? | 28.0-31.0 s, 4 frames |
| D | 37-42 | 5 | What happens with E1, E2, and E3 around 38-40s? | 37.0-42.0 s, 5 frames |

**Frames shown (17):** 1, 2, 3, 4, 20, 21.2, 22.4, 23.6, 28, 29, 30, 31, 37, 38.2, 39.6, 40.8, 42 s  (reported back: 17; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 1.0 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3; E2 playing with E3; E2 touching E1 | - |
| 2.0 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3; E2 playing with E3 | - |
| 3.0 | E1 E4 E5 | E1 in front of E4; E1 wearing E5 | - | - |
| 4.0 | E1 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3 | - |
| 20.0 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3; E2 playing with E3 | - |
| 21.2 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | - | E1 touching E2 |
| 22.4 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 touching E2 | - |
| 23.6 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 touching E2 | - |
| 28.0 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E2 touching E1 | - |
| 29.0 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E2 touching E1 | - |
| 30.0 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 caressing E2; E1 touching E2 | - |
| 31.0 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 caressing E2; E1 touching E2 | - |
| 37.0 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | - | - |
| 38.2 | E1 E4 E5 | E1 in front of E4; E1 wearing E5 | - | - |
| 39.6 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3 | - |
| 40.8 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3 | - |
| 42.0 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E3; E2 playing with E3; E2 touching E1 | - |

**Next move:** look: Check the remaining open actions around 48.8s and 57s, and confirm R2 (E1 wearing E5) at the end of the video.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) in front of E4 (wall) | state | 0, 1, 2, 3, 4, 8.2, 16.2, 20, 21.2, 22.4, 23.6, 24.4, 28, 29, 30, 31, 32.6, 37, 38.2, 39.6, 40.8, 42, 48.8, 57 | 0-57.2 (confirmed) |
| R2 | E1 (adult) wearing E5 (bag) | state | 0, 1, 2, 3, 4, 8.2, 16.2, 20, 21.2, 22.4, 23.6, 24.4, 28, 29, 30, 31, 32.6, 37, 38.2, 39.6, 40.8, 42, 48.8 | 0-52.9 (start/end rough) |
| R3 | E1 (adult) holding E3 (toy) | action | 0, 1, 2, 4; 16.2; 20; 39.6, 40.8, 42; 48.8 | 0-30.5 (start/end rough); 12.2-36.6 (seen once); 18.1-38.5 (seen once); 38.9-49.5 (start/end rough); 45.4-52.9 (seen once) |
| R4 | E2 (dog) playing with E3 (toy) | action | 0, 1, 2; 20; 42; 48.8; 57 | 0-9.1 (start/end rough); 18.1-29.8 (seen once); 41.4-45.4 (seen once); 44.8-52.9 (seen once); 48.9-57.2 (seen once) |
| R5 | E2 (dog) touching E1 (adult) | action | 0, 1; 24.4; 28, 29; 32.6; 42 | 0-1.5 (confirmed); 24-27.2 (seen once); 25.8-29.5 (start/end rough); 31.8-34.8 (seen once); 41.4-45.4 (seen once) |
| R6 | E1 (adult) touching E5 (bag) | action | 8.2; 24.4 | 6.1-12.2 (seen once); 24-26.2 (seen once) |
| R7 | E1 (adult) touching E2 (dog) | action | 16.2; 22.4, 23.6; 30, 31; 48.8 | 9.1-18.1 (seen once); 21.2-24 (start/end rough); 29.5-31.8 (confirmed); 45.4-52.9 (seen once) |
| R8 | E1 (adult) caressing E2 (dog) | action | 30, 31, 32.6 | 29.5-34.8 (start/end rough) |
| R9 | E1 (adult) holding E2 (dog) | action | 57 | 52.9-57.2 (seen once) |

**Still open:** R2 0-48.8 s (start/end rough); R3 0-4 s (start/end rough); R3 16.2-16.2 s (seen once); R3 20-20 s (seen once); R3 39.6-42 s (start/end rough); R3 48.8-48.8 s (seen once); R4 0-2 s (start/end rough); R4 20-20 s (seen once); R4 42-42 s (seen once); R4 48.8-48.8 s (seen once); R4 57-57 s (seen once); R5 24.4-24.4 s (seen once); R5 28-29 s (start/end rough); R5 32.6-32.6 s (seen once); R5 42-42 s (seen once); R6 8.2-8.2 s (seen once); R6 24.4-24.4 s (seen once); R7 16.2-16.2 s (seen once); R7 22.4-23.6 s (start/end rough); R7 48.8-48.8 s (seen once); R8 30-32.6 s (start/end rough); R9 57-57 s (seen once)

**Budget after:** 2 look(s) and 14 frame(s) left

### Look 3 (look)

**Why this look:** Check the remaining open actions around 48.8s and 57s, and confirm R2 (E1 wearing E5) at the end of the video.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 47-51 | 5 | What happens around 48.8s with E1, E2, and E3? | 47.0-51.0 s, 5 frames |
| B | 54-57 | 5 | When does E1 hold E2, does E2 play with E3, and is E1 still wearing E5? | 54.0-57.2 s, 5 frames |

**Frames shown (10):** 47, 48, 49, 50, 51, 54, 54.8, 55.6, 56.2, 57 s  (reported back: 10; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 47.0 | E1 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | - | - |
| 48.0 | E1 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 touching E5 | - |
| 49.0 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 touching E2; E2 playing with E3 | - |
| 50.0 | E1 E4 E5 | E1 in front of E4; E1 wearing E5 | - | - |
| 51.0 | E1 E4 E5 | E1 in front of E4; E1 wearing E5 | - | - |
| 54.0 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E2; E2 playing with E3 | - |
| 54.8 | E1 E2 E3 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E2; E2 playing with E3 | - |
| 55.6 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E2 | - |
| 56.2 | E1 E2 E4 E5 | E1 in front of E4; E1 wearing E5 | E1 holding E2 | - |
| 57.0 | E1 E2 E3 E4 | E1 in front of E4 | E1 holding E2; E2 playing with E3 | - |

**Accepted without looking again:** R2: E1 is wearing E5 throughout the video up to 56.2s (out of frame at 57.0s).; R9: E1 holding E2 is confirmed from 54.0s to 57.0s.

**Next move:** answer: The main states and actions across the video are now well-covered, and only 4 frames remain in the budget.

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) in front of E4 (wall) | state | 0, 1, 2, 3, 4, 8.2, 16.2, 20, 21.2, 22.4, 23.6, 24.4, 28, 29, 30, 31, 32.6, 37, 38.2, 39.6, 40.8, 42, 47, 48, 48.8, 49, 50, 51, 54, 54.8, 55.6, 56.2, 57 | 0-57.2 (confirmed) |
| R2 | E1 (adult) wearing E5 (bag) | state | 0, 1, 2, 3, 4, 8.2, 16.2, 20, 21.2, 22.4, 23.6, 24.4, 28, 29, 30, 31, 32.6, 37, 38.2, 39.6, 40.8, 42, 47, 48, 48.8, 49, 50, 51, 54, 54.8, 55.6, 56.2 | 0-56.6 (confirmed) ACCEPTED: E1 is wearing E5 throughout the video up to 56.2s (out of frame at 57.0s). |
| R3 | E1 (adult) holding E3 (toy) | action | 0, 1, 2, 4; 16.2; 20; 39.6, 40.8, 42; 48.8 | 0-25.5 (start/end rough); 12.2-31.6 (seen once); 18.1-33.5 (seen once); 38.9-44.5 (start/end rough); 48.4-48.9 (seen once) |
| R4 | E2 (dog) playing with E3 (toy) | action | 0, 1, 2; 20; 42; 48.8, 49; 54, 54.8, 57 | 0-9.1 (start/end rough); 18.1-29.8 (seen once); 41.4-44.5 (seen once); 44.8-49.5 (start/end rough); 47.4-57.2 (start/end rough) |
| R5 | E2 (dog) touching E1 (adult) | action | 0, 1; 24.4; 28, 29; 32.6; 42 | 0-1.5 (confirmed); 24-27.2 (seen once); 25.8-29.5 (start/end rough); 31.8-34.8 (seen once); 41.4-45.4 (seen once) |
| R6 | E1 (adult) touching E5 (bag) | action | 8.2; 24.4; 48 | 6.1-12.2 (seen once); 24-26.2 (seen once); 47.5-48.4 (seen once) |
| R7 | E1 (adult) touching E2 (dog) | action | 16.2; 22.4, 23.6; 30, 31; 48.8, 49 | 9.1-18.1 (seen once); 21.2-24 (start/end rough); 29.5-31.8 (confirmed); 45.4-51.5 (start/end rough) |
| R8 | E1 (adult) caressing E2 (dog) | action | 30, 31, 32.6 | 29.5-34.8 (start/end rough) |
| R9 | E1 (adult) holding E2 (dog) | action | 54, 54.8, 55.6, 56.2, 57 | 51.5-57.2 (start/end rough) ACCEPTED: E1 holding E2 is confirmed from 54.0s to 57.0s. |

**Still open:** R3 0-4 s (start/end rough); R3 16.2-16.2 s (seen once); R3 20-20 s (seen once); R3 39.6-42 s (start/end rough); R3 48.8-48.8 s (seen once); R4 0-2 s (start/end rough); R4 20-20 s (seen once); R4 42-42 s (seen once); R4 48.8-49 s (start/end rough); R4 54-57 s (start/end rough); R5 24.4-24.4 s (seen once); R5 28-29 s (start/end rough); R5 32.6-32.6 s (seen once); R5 42-42 s (seen once); R6 8.2-8.2 s (seen once); R6 24.4-24.4 s (seen once); R6 48-48 s (seen once); R7 16.2-16.2 s (seen once); R7 22.4-23.6 s (start/end rough); R7 48.8-49 s (start/end rough); R8 30-32.6 s (start/end rough)

**Budget after:** 1 look(s) and 4 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| adult **in front of** wall | 0-57.2 |
| adult **wearing** bag | 0-56.6 |
| adult **holding** toy | 0-33.5, 38.9-44.5, 48.4-48.9 |
| dog **playing with** toy | 0-9.1, 18.1-29.8, 41.4-57.2 |
| dog **touching** adult | 0-1.5, 24-29.5, 31.8-34.8, 41.4-45.4 |
| adult **touching** bag | 6.1-12.2, 24-26.2, 47.5-48.4 |
| adult **touching** dog | 9.1-18.1, 21.2-24, 29.5-31.8, 45.4-51.5 |
| adult **caressing** dog | 29.5-34.8 |
| adult **holding** dog | 51.5-57.2 |


## Human labels against what V7 wrote

**Human relations: 7. Right: strict 1 of 7, lenient 1 of 7. V7 wrote 9 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **carrying** bag | 0-57.2 | (adult **touching** bag) | 6.1-12.2, 24-26.2, 47.5-48.4 | 0.16 | no | no | time: overlap 0.16, needs 0.5 (words accepted) |
| 2 | adult **playing with** dog | 0-57.2 | (adult **touching** dog) | 9.1-18.1, 21.2-24, 29.5-31.8, 45.4-51.5 | 0.35 | no | no | time: overlap 0.35, needs 0.5 (words accepted) |
| 3 | adult **holding** toy | 0.4-2.2, 3.8-7, 11.6-21, 39.4-43 | (adult **holding** toy) | 0-33.5, 38.9-44.5, 48.4-48.9 | 0.45 | no | no | time: overlap 0.45, needs 0.5 (words accepted) |
| 4 | adult **feeding** dog | 11.6-17.2, 27-29.4 | (adult **touching** dog) | 9.1-18.1, 21.2-24, 29.5-31.8, 45.4-51.5 | 0.25 | no | no | words: predicate 'feeding' vs 'touching' rejected by the judge |
| 5 | adult **caressing** dog | 23-25.8, 29.4-37.2 | (adult **caressing** dog) | 29.5-34.8 | 0.50 | no | no | time: overlap 0.50, needs 0.5 (words accepted) |
| 6 | dog **biting** toy | 1-2.8, 5.4-7.2, 9.8-11.6, 42-44.4, 45.4-57.2 | (dog **playing with** toy) | 0-9.1, 18.1-29.8, 41.4-57.2 | 0.46 | no | no | time: overlap 0.46, needs 0.5 (words accepted) |
| 7 | adult **holding** dog | 51.8-57.2 | adult **holding** dog | 51.5-57.2 | 0.95 | yes | yes | - |

**Written by V7 but not in the human labels (8):** adult in front of wall (0-57.2); adult wearing bag (0-56.6); adult holding toy (0-33.5, 38.9-44.5, 48.4-48.9); dog playing with toy (0-9.1, 18.1-29.8, 41.4-57.2); dog touching adult (0-1.5, 24-29.5, 31.8-34.8, 41.4-45.4); adult touching bag (6.1-12.2, 24-26.2, 47.5-48.4); adult touching dog (9.1-18.1, 21.2-24, 29.5-31.8, 45.4-51.5); adult caressing dog (29.5-34.8)

# 1155_5810255954 (vidor, 86.6 s)

![Change map and looks for 1155_5810255954](v7_pilot_maps/1155_5810255954.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 1 9 20 25 29 43 46 54 57 78 81 85
- weak peaks (s): 5 15
- quiet stretches: 30-41 s, 67-76 s
- scene cuts (s): 2 5 16 20 26 47 82

### Step 2. The code prepares the start

- backbone frames (s): 0, 7.85, 15.71, 23.56, 31.42, 39.27, 47.13, 54.98, 62.84, 70.69, 78.55, 86.4
- budget: 4 looks and 51 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (12):** 0, 7.8, 15.8, 23.6, 31.4, 39.2, 47.2, 55, 62.8, 70.6, 78.6, 86.4 s  (reported back: 12; reply parsed: True)

**New entities:** E1 = child (boy in a dark blue shirt and black shorts with white stripes); E2 = dog (large white fluffy dog); E3 = floor (beige carpeted floor); E4 = sofa (grey sofa)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 7.8 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 15.8 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 23.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 touching E2; E1 looking at E2 | - |
| 31.4 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 39.2 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 47.2 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 55.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | - | - |
| 62.8 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 touching E2; E1 looking at E2 | - |
| 70.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 78.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 86.4 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |

**Next move:** look: Check when hugging ends and touching starts/ends around 18-25s, when touching around 62.8s starts/ends, and when hugging around 78.6s starts/ends.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (child) sitting on E3 (floor) | state | 0, 7.8, 15.8, 23.6, 31.4, 39.2, 47.2, 55, 62.8, 70.6, 78.6, 86.4 | 0-86.6 (confirmed) |
| R2 | E2 (dog) lying on E3 (floor) | state | 0, 7.8, 15.8, 23.6, 31.4, 39.2, 47.2, 55, 62.8, 70.6, 78.6, 86.4 | 0-86.6 (confirmed) |
| R3 | E1 (child) next to E2 (dog) | state | 0, 7.8, 15.8, 23.6, 31.4, 39.2, 47.2, 55, 62.8, 70.6, 78.6, 86.4 | 0-86.6 (confirmed) |
| R4 | E1 (child) hugging E2 (dog) | action | 0; 7.8; 15.8; 78.6 | 0-11.8 (seen once); 3.9-15.7 (seen once); 11.8-19.7 (seen once); 74.6-82.5 (seen once) |
| R5 | E1 (child) touching E2 (dog) | action | 23.6; 62.8 | 19.7-27.5 (seen once); 58.9-66.7 (seen once) |
| R6 | E1 (child) looking at E2 (dog) | action | 23.6; 31.4; 39.2; 47.2; 62.8; 70.6; 86.4 | 19.7-39.3 (seen once); 23.6-43.2 (seen once); 27.5-47.1 (seen once); 31.5-51.1 (seen once); 58.9-70.7 (seen once); 62.8-74.6 (seen once); 82.5-86.6 (seen once) |

**Still open:** R4 0-0 s (seen once); R4 7.8-7.8 s (seen once); R4 15.8-15.8 s (seen once); R4 78.6-78.6 s (seen once); R5 23.6-23.6 s (seen once); R5 62.8-62.8 s (seen once); R6 23.6-23.6 s (seen once); R6 31.4-31.4 s (seen once); R6 39.2-39.2 s (seen once); R6 47.2-47.2 s (seen once); R6 62.8-62.8 s (seen once); R6 70.6-70.6 s (seen once); R6 86.4-86.4 s (seen once)

**Budget after:** 3 look(s) and 39 frame(s) left

### Look 2 (look)

**Why this look:** Check when hugging ends and touching starts/ends around 18-25s, when touching around 62.8s starts/ends, and when hugging around 78.6s starts/ends.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 18-25.5 | 6 | When does E1 stop hugging E2 and start/stop touching E2? | 18.0-25.5 s, 6 frames |
| B | 60-65.5 | 6 | When does E1 start and stop touching E2? | 60.0-65.5 s, 6 frames |
| C | 75-84 | 8 | When does E1 start and stop hugging E2? | 75.0-84.0 s, 8 frames |

**Frames shown (20):** 18, 19.6, 21, 22.4, 24, 25.6, 60, 61.2, 62.2, 63.2, 64.4, 65.6, 75, 76.2, 77.6, 78.8, 80.2, 81.4, 82.8, 84 s  (reported back: 20; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 18.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 19.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | - | - |
| 21.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 22.4 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 holding E2; E1 touching E2 | - |
| 24.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 holding E2; E1 touching E2; E1 looking at E2 | - |
| 25.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2; E1 touching E2 | - |
| 60.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 holding E2; E1 touching E2; E1 looking at E2 | - |
| 61.2 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 holding E2; E1 touching E2 | - |
| 62.2 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 holding E2; E1 touching E2 | - |
| 63.2 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 touching E2; E1 looking at E2 | - |
| 64.4 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 touching E2; E1 looking at E2 | - |
| 65.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 75.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 76.2 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 77.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 78.8 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 80.2 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 81.4 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 82.8 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 84.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |

**Next move:** look: Resolve open hugging (R4) intervals at 0s, 7.8s, and 15.8s, and check strong peaks around 46-57s.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (child) sitting on E3 (floor) | state | 0, 7.8, 15.8, 18, 19.6, 21, 22.4, 23.6, 24, 25.6, 31.4, 39.2, 47.2, 55, 60, 61.2, 62.2, 62.8, 63.2, 64.4, 65.6, 70.6, 75, 76.2, 77.6, 78.6, 78.8, 80.2, 81.4, 82.8, 84, 86.4 | 0-86.6 (confirmed) |
| R2 | E2 (dog) lying on E3 (floor) | state | 0, 7.8, 15.8, 18, 19.6, 21, 22.4, 23.6, 24, 25.6, 31.4, 39.2, 47.2, 55, 60, 61.2, 62.2, 62.8, 63.2, 64.4, 65.6, 70.6, 75, 76.2, 77.6, 78.6, 78.8, 80.2, 81.4, 82.8, 84, 86.4 | 0-86.6 (confirmed) |
| R3 | E1 (child) next to E2 (dog) | state | 0, 7.8, 15.8, 18, 19.6, 21, 22.4, 23.6, 24, 25.6, 31.4, 39.2, 47.2, 55, 60, 61.2, 62.2, 62.8, 63.2, 64.4, 65.6, 70.6, 75, 76.2, 77.6, 78.6, 78.8, 80.2, 81.4, 82.8, 84, 86.4 | 0-86.6 (confirmed) |
| R4 | E1 (child) hugging E2 (dog) | action | 0; 7.8; 15.8, 18; 25.6; 77.6, 78.6, 78.8, 80.2 | 0-9.8 (seen once); 3.9-13.7 (seen once); 11.8-18.8 (start/end rough); 24.8-28.5 (seen once); 76.9-80.8 (confirmed) |
| R5 | E1 (child) touching E2 (dog) | action | 22.4, 23.6, 24, 25.6; 60, 61.2, 62.2, 62.8, 63.2, 64.4 | 21.7-28.5 (start/end rough); 57.5-65 (start/end rough) |
| R6 | E1 (child) looking at E2 (dog) | action | 21; 23.6, 24; 31.4; 39.2; 47.2; 60; 62.8, 63.2, 64.4, 65.6; 70.6; 75, 76.2; 81.4, 82.8, 84, 86.4 | 20.3-21.7 (seen once); 23-24.8 (confirmed); 28.5-43.2 (seen once); 32.4-47.1 (seen once); 36.4-51.1 (seen once); 57.5-60.6 (seen once); 62.5-71.6 (start/end rough); 66.4-74.1 (seen once); 68.6-76.9 (start/end rough); 80.8-86.6 (confirmed) |
| R7 | E1 (child) holding E2 (dog) | action | 22.4; 24; 60, 61.2, 62.2 | 21.7-23 (seen once); 23.8-24.8 (seen once); 57.5-62.5 (start/end rough) |

**Still open:** R4 0-0 s (seen once); R4 7.8-7.8 s (seen once); R4 15.8-18 s (start/end rough); R4 25.6-25.6 s (seen once); R5 22.4-25.6 s (start/end rough); R5 60-64.4 s (start/end rough); R6 21-21 s (seen once); R6 31.4-31.4 s (seen once); R6 39.2-39.2 s (seen once); R6 47.2-47.2 s (seen once); R6 60-60 s (seen once); R6 62.8-65.6 s (start/end rough); R6 70.6-70.6 s (seen once); R6 75-76.2 s (start/end rough); R7 22.4-22.4 s (seen once); R7 24-24 s (seen once); R7 60-62.2 s (start/end rough)

**Budget after:** 2 look(s) and 19 frame(s) left

### Look 3 (look)

**Why this look:** Resolve open hugging (R4) intervals at 0s, 7.8s, and 15.8s, and check strong peaks around 46-57s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 0-9.5 | 6 | When does E1 hug E2 between 0 and 9.5 s? | 0.0-9.5 s, 6 frames |
| B | 14-18 | 4 | When does E1 start hugging E2 around 15.8 s? | 14.0-18.0 s, 4 frames |
| C | 45-58 | 6 | What actions happen at the strong peaks around 46, 54, and 57 s? | 45.0-58.0 s, 6 frames |

**Frames shown (16):** 0, 2, 3.8, 5.6, 7.6, 9.6, 14, 15.4, 16.6, 18, 45, 47.6, 50.2, 52.8, 55.4, 58 s  (reported back: 16; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 2.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 holding E2; E1 looking at E2 | - |
| 3.8 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 holding E2; E1 looking at E2 | - |
| 5.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 touching E2; E1 looking at E2 | - |
| 7.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 9.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 14.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 15.4 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 touching E2; E1 looking at E2 | - |
| 16.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 18.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 45.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 47.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 50.2 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 looking at E2 | - |
| 52.8 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | - | - |
| 55.4 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | - | - |
| 58.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | - | - |

**Next move:** look: Use the remaining 3 frames to bound the open hugging action R4 at 25.6 s.

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (child) sitting on E3 (floor) | state | 0, 2, 3.8, 5.6, 7.6, 7.8, 9.6, 14, 15.4, 15.8, 16.6, 18, 19.6, 21, 22.4, 23.6, 24, 25.6, 31.4, 39.2, 45, 47.2, 47.6, 50.2, 52.8, 55, 55.4, 58, 60, 61.2, 62.2, 62.8, 63.2, 64.4, 65.6, 70.6, 75, 76.2, 77.6, 78.6, 78.8, 80.2, 81.4, 82.8, 84, 86.4 | 0-86.6 (confirmed) |
| R2 | E2 (dog) lying on E3 (floor) | state | 0, 2, 3.8, 5.6, 7.6, 7.8, 9.6, 14, 15.4, 15.8, 16.6, 18, 19.6, 21, 22.4, 23.6, 24, 25.6, 31.4, 39.2, 45, 47.2, 47.6, 50.2, 52.8, 55, 55.4, 58, 60, 61.2, 62.2, 62.8, 63.2, 64.4, 65.6, 70.6, 75, 76.2, 77.6, 78.6, 78.8, 80.2, 81.4, 82.8, 84, 86.4 | 0-86.6 (confirmed) |
| R3 | E1 (child) next to E2 (dog) | state | 0, 2, 3.8, 5.6, 7.6, 7.8, 9.6, 14, 15.4, 15.8, 16.6, 18, 19.6, 21, 22.4, 23.6, 24, 25.6, 31.4, 39.2, 45, 47.2, 47.6, 50.2, 52.8, 55, 55.4, 58, 60, 61.2, 62.2, 62.8, 63.2, 64.4, 65.6, 70.6, 75, 76.2, 77.6, 78.6, 78.8, 80.2, 81.4, 82.8, 84, 86.4 | 0-86.6 (confirmed) |
| R4 | E1 (child) hugging E2 (dog) | action | 0; 7.6, 7.8; 15.8, 16.6, 18; 25.6; 45; 77.6, 78.6, 78.8, 80.2 | 0-1 (seen once); 6.6-8.7 (confirmed); 15.6-18.8 (confirmed); 24.8-28.5 (seen once); 42.1-46.1 (seen once); 76.9-80.8 (confirmed) |
| R5 | E1 (child) touching E2 (dog) | action | 5.6; 15.4; 22.4, 23.6, 24, 25.6; 60, 61.2, 62.2, 62.8, 63.2, 64.4 | 4.7-6.6 (seen once); 14.7-15.6 (seen once); 21.7-28.5 (start/end rough); 59-65 (confirmed) |
| R6 | E1 (child) looking at E2 (dog) | action | 2, 3.8, 5.6; 9.6; 14, 15.4; 21; 23.6, 24; 31.4; 39.2; 47.2, 47.6, 50.2; 60; 62.8, 63.2, 64.4, 65.6; 70.6; 75, 76.2; 81.4, 82.8, 84, 86.4 | 1-6.6 (confirmed); 8.7-12.7 (seen once); 10.9-15.6 (start/end rough); 20.3-21.7 (seen once); 23-24.8 (confirmed); 28.5-38.2 (seen once); 32.4-42.1 (seen once); 46.1-51.5 (start/end rough); 59-60.6 (seen once); 62.5-71.6 (start/end rough); 66.4-74.1 (seen once); 68.6-76.9 (start/end rough); 80.8-86.6 (confirmed) |
| R7 | E1 (child) holding E2 (dog) | action | 2, 3.8; 22.4; 24; 60, 61.2, 62.2 | 1-4.7 (confirmed); 21.7-23 (seen once); 23.8-24.8 (seen once); 59-62.5 (confirmed) |

**Still open:** R4 0-0 s (seen once); R4 25.6-25.6 s (seen once); R4 45-45 s (seen once); R5 5.6-5.6 s (seen once); R5 15.4-15.4 s (seen once); R5 22.4-25.6 s (start/end rough); R6 9.6-9.6 s (seen once); R6 14-15.4 s (start/end rough); R6 21-21 s (seen once); R6 31.4-31.4 s (seen once); R6 39.2-39.2 s (seen once); R6 47.2-50.2 s (start/end rough); R6 60-60 s (seen once); R6 62.8-65.6 s (start/end rough); R6 70.6-70.6 s (seen once); R6 75-76.2 s (start/end rough); R7 22.4-22.4 s (seen once); R7 24-24 s (seen once)

**Budget after:** 1 look(s) and 3 frame(s) left

### Look 4 (look)

**Why this look:** Use the remaining 3 frames to bound the open hugging action R4 at 25.6 s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 24.5-27.5 | 3 | When does E1 hug E2 around 25.6 s? | 24.5-27.5 s, 3 frames |

**Frames shown (3):** 24.4, 26, 27.6 s  (reported back: 3; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 24.4 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 holding E2; E1 touching E2; E1 looking at E2 | - |
| 26.0 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |
| 27.6 | E1 E2 E3 E4 | E1 sitting on E3; E2 lying on E3; E1 next to E2 | E1 hugging E2 | - |

**Next move:** answer: Budget is spent and the hugging action around 25.6 s is now confirmed.

**Notebook after look 4:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (child) sitting on E3 (floor) | state | 0, 2, 3.8, 5.6, 7.6, 7.8, 9.6, 14, 15.4, 15.8, 16.6, 18, 19.6, 21, 22.4, 23.6, 24, 24.4, 25.6, 26, 27.6, 31.4, 39.2, 45, 47.2, 47.6, 50.2, 52.8, 55, 55.4, 58, 60, 61.2, 62.2, 62.8, 63.2, 64.4, 65.6, 70.6, 75, 76.2, 77.6, 78.6, 78.8, 80.2, 81.4, 82.8, 84, 86.4 | 0-86.6 (confirmed) |
| R2 | E2 (dog) lying on E3 (floor) | state | 0, 2, 3.8, 5.6, 7.6, 7.8, 9.6, 14, 15.4, 15.8, 16.6, 18, 19.6, 21, 22.4, 23.6, 24, 24.4, 25.6, 26, 27.6, 31.4, 39.2, 45, 47.2, 47.6, 50.2, 52.8, 55, 55.4, 58, 60, 61.2, 62.2, 62.8, 63.2, 64.4, 65.6, 70.6, 75, 76.2, 77.6, 78.6, 78.8, 80.2, 81.4, 82.8, 84, 86.4 | 0-86.6 (confirmed) |
| R3 | E1 (child) next to E2 (dog) | state | 0, 2, 3.8, 5.6, 7.6, 7.8, 9.6, 14, 15.4, 15.8, 16.6, 18, 19.6, 21, 22.4, 23.6, 24, 24.4, 25.6, 26, 27.6, 31.4, 39.2, 45, 47.2, 47.6, 50.2, 52.8, 55, 55.4, 58, 60, 61.2, 62.2, 62.8, 63.2, 64.4, 65.6, 70.6, 75, 76.2, 77.6, 78.6, 78.8, 80.2, 81.4, 82.8, 84, 86.4 | 0-86.6 (confirmed) |
| R4 | E1 (child) hugging E2 (dog) | action | 0; 7.6, 7.8; 15.8, 16.6, 18; 25.6, 26, 27.6; 45; 77.6, 78.6, 78.8, 80.2 | 0-1 (seen once); 6.6-8.7 (confirmed); 15.6-18.8 (confirmed); 25-29.5 (start/end rough); 42.1-46.1 (seen once); 76.9-80.8 (confirmed) |
| R5 | E1 (child) touching E2 (dog) | action | 5.6; 15.4; 22.4, 23.6, 24, 24.4, 25.6; 60, 61.2, 62.2, 62.8, 63.2, 64.4 | 4.7-6.6 (seen once); 14.7-15.6 (seen once); 21.7-25.8 (confirmed); 59-65 (confirmed) |
| R6 | E1 (child) looking at E2 (dog) | action | 2, 3.8, 5.6; 9.6; 14, 15.4; 21; 23.6, 24, 24.4; 31.4; 39.2; 47.2, 47.6, 50.2; 60; 62.8, 63.2, 64.4, 65.6; 70.6; 75, 76.2; 81.4, 82.8, 84, 86.4 | 1-6.6 (confirmed); 8.7-12.7 (seen once); 10.9-15.6 (start/end rough); 20.3-21.7 (seen once); 23-25 (confirmed); 29.5-38.2 (seen once); 33.4-42.1 (seen once); 46.1-51.5 (start/end rough); 59-60.6 (seen once); 62.5-71.6 (start/end rough); 66.4-74.1 (seen once); 68.6-76.9 (start/end rough); 80.8-86.6 (confirmed) |
| R7 | E1 (child) holding E2 (dog) | action | 2, 3.8; 22.4; 24, 24.4; 60, 61.2, 62.2 | 1-4.7 (confirmed); 21.7-23 (seen once); 23.8-25 (confirmed); 59-62.5 (confirmed) |

**Still open:** R4 0-0 s (seen once); R4 25.6-27.6 s (start/end rough); R4 45-45 s (seen once); R5 5.6-5.6 s (seen once); R5 15.4-15.4 s (seen once); R6 9.6-9.6 s (seen once); R6 14-15.4 s (start/end rough); R6 21-21 s (seen once); R6 31.4-31.4 s (seen once); R6 39.2-39.2 s (seen once); R6 47.2-50.2 s (start/end rough); R6 60-60 s (seen once); R6 62.8-65.6 s (start/end rough); R6 70.6-70.6 s (seen once); R6 75-76.2 s (start/end rough); R7 22.4-22.4 s (seen once)

**Budget after:** 0 look(s) and 0 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| child **sitting on** floor | 0-86.6 |
| dog **lying on** floor | 0-86.6 |
| child **next to** dog | 0-86.6 |
| child **hugging** dog | 0-1, 6.6-8.7, 15.6-18.8, 25-29.5, 42.1-46.1, 76.9-80.8 |
| child **touching** dog | 4.7-6.6, 14.7-15.6, 21.7-25.8, 59-65 |
| child **looking at** dog | 1-6.6, 8.7-15.6, 20.3-25, 29.5-42.1, 46.1-51.5, 59-60.6, 62.5-76.9, 80.8-86.6 |
| child **holding** dog | 1-4.7, 21.7-25, 59-62.5 |


## Human labels against what V7 wrote

**Human relations: 6. Right: strict 2 of 6, lenient 4 of 6. V7 wrote 7 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | child **shaking hand with** dog | 1.8-4.2, 21.6-25, 60-62.8 | child **holding** dog | 1-4.7, 21.7-25, 59-62.5 | 0.75 | no | yes | strict no: different words (predicate 'shaking hand with' vs 'holding'); lenient yes |
| 2 | child **caressing** dog | 6.2-8.8, 15.6-19.8, 25.4-29, 43-46, 78-81 | child **hugging** dog | 0-1, 6.6-8.7, 15.6-18.8, 25-29.5, 42.1-46.1, 76.9-80.8 | 0.72 | no | yes | strict no: different words (predicate 'caressing' vs 'hugging'); lenient yes |
| 3 | child **touching** dog | 35.6-38.4 | (child **next to** dog) | 0-86.6 | 0.03 | no | no | time: overlap 0.03, needs 0.5 (words accepted) |
| 4 | dog **lying on** floor | 0-86.6 | dog **lying on** floor | 0-86.6 | 1.00 | yes | yes | - |
| 5 | child **sitting on** floor | 0-86.6 | child **sitting on** floor | 0-86.6 | 1.00 | yes | yes | - |
| 6 | sofa **on** floor | 0-86.6 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |

**Written by V7 but not in the human labels (3):** child next to dog (0-86.6); child touching dog (4.7-6.6, 14.7-15.6, 21.7-25.8, 59-65); child looking at dog (1-6.6, 8.7-15.6, 20.3-25, 29.5-42.1, 46.1-51.5, 59-60.6, 62.5-76.9, 80.8-86.6)

# 1162_8177922734 (vidor, 19.0 s)

![Change map and looks for 1162_8177922734](v7_pilot_maps/1162_8177922734.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 11 14
- weak peaks (s): 6
- quiet stretches: none
- scene cuts (s): none

### Step 2. The code prepares the start

- backbone frames (s): 0, 3.76, 7.52, 11.28, 15.04, 18.8
- budget: 4 looks and 32 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (6):** 0, 3.8, 7.6, 11.2, 15, 18.8 s  (reported back: 6; reply parsed: True)

**New entities:** E1 = child (young girl in a purple shirt and pink patterned pants); E2 = grass (green grass lawn); E3 = bat (yellow plastic toy bat); E4 = stand (blue and red plastic tee-ball stand); E5 = ball (white plastic ball); E6 = adult (person's hand)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 on E2; E5 on E4 | E1 holding E3 | - |
| 3.8 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 on E2; E5 on E4 | E1 holding E3; E1 swinging E3 | - |
| 7.6 | E1 E2 E3 E4 | E1 standing on E2; E4 on E2; E3 touching E2 | E1 holding E3 | - |
| 11.2 | E1 E2 E5 E6 | E1 standing on E2 | E6 holding E5 | - |
| 15.0 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 lying on E2; E5 on E2; E3 touching E2 | E1 holding E3 | - |
| 18.8 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 lying on E2; E5 on E2 | E1 holding E3 | - |

**Next move:** look: Check when E1 hits E5 off E4 (around 3.8-7.6s) and what happens around the strong peaks at 11s and 14s (E6 holding E5, E4 falling on E2).

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (child) standing on E2 (grass) | state | 0, 3.8, 7.6, 11.2, 15, 18.8 | 0-19 (confirmed) |
| R2 | E4 (stand) on E2 (grass) | state | 0, 3.8, 7.6 | 0-11.3 (start/end rough) |
| R3 | E5 (ball) on E4 (stand) | state | 0, 3.8 | 0-9.4 (start/end rough) |
| R4 | E1 (child) holding E3 (bat) | action | 0; 3.8; 7.6; 15; 18.8 | 0-1.9 (seen once); 1.9-5.7 (seen once); 5.7-9.4 (seen once); 13.1-16.9 (seen once); 16.9-19 (seen once) |
| R5 | E1 (child) swinging E3 (bat) | action | 3.8 | 1.9-5.7 (seen once) |
| R6 | E3 (bat) touching E2 (grass) | action | 7.6; 15 | 5.7-13.2 (seen once); 9.4-16.9 (seen once) |
| R7 | E6 (adult) holding E5 (ball) | action | 11.2 | 9.4-13.1 (seen once) |
| R8 | E4 (stand) lying on E2 (grass) | state | 15, 18.8 | 11.3-19 (start/end rough) |
| R9 | E5 (ball) on E2 (grass) | state | 15, 18.8 | 13.1-19 (start/end rough) |

**Still open:** R2 0-7.6 s (start/end rough); R3 0-3.8 s (start/end rough); R4 0-0 s (seen once); R4 3.8-3.8 s (seen once); R4 7.6-7.6 s (seen once); R4 15-15 s (seen once); R4 18.8-18.8 s (seen once); R5 3.8-3.8 s (seen once); R6 7.6-7.6 s (seen once); R6 15-15 s (seen once); R7 11.2-11.2 s (seen once); R8 15-18.8 s (start/end rough); R9 15-18.8 s (start/end rough)

**Budget after:** 3 look(s) and 26 frame(s) left

### Look 2 (look)

**Why this look:** Check when E1 hits E5 off E4 (around 3.8-7.6s) and what happens around the strong peaks at 11s and 14s (E6 holding E5, E4 falling on E2).

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 3-7.5 | 6 | When does E1 hit E5 with E3, and when does E5 leave E4? | 3.0-7.5 s, 6 frames |
| B | 10-15 | 6 | When does E6 hold E5, and when does E4 fall onto E2? | 10.0-15.0 s, 6 frames |

**Frames shown (12):** 3, 4, 4.8, 5.6, 6.6, 7.6, 10, 11, 12, 13, 14, 15 s  (reported back: 12; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 3.0 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 on E2; E5 on E4 | E1 holding E3 | - |
| 4.0 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 on E2; E5 on E4 | E1 holding E3; E1 swinging E3 | - |
| 4.8 | E1 E2 E3 E4 | E1 standing on E2; E4 on E2 | E1 holding E3 | - |
| 5.6 | E1 E2 E3 E4 | E1 standing on E2; E4 on E2 | E1 holding E3; E3 touching E2 | - |
| 6.6 | E1 E2 E3 E4 | E1 standing on E2; E4 on E2 | E1 holding E3; E3 touching E2 | - |
| 7.6 | E1 E2 E3 E4 | E1 standing on E2; E4 on E2 | E1 holding E3; E3 touching E2 | - |
| 10.0 | E1 E2 E3 | E1 standing on E2 | E1 holding E3 | - |
| 11.0 | E1 E2 E5 E6 | E1 standing on E2 | E6 holding E5 | - |
| 12.0 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 on E2; E5 on E4 | E1 holding E3 | - |
| 13.0 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 on E2; E5 on E4 | E1 holding E3; E1 swinging E3 | - |
| 14.0 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 lying on E2; E5 on E2 | E1 holding E3; E1 swinging E3 | - |
| 15.0 | E1 E2 E3 E4 E5 | E1 standing on E2; E4 lying on E2; E5 on E2 | E1 holding E3; E3 touching E2 | - |

**Accepted without looking again:** R7: E6 holding E5 is a brief action around 11.0-11.2 s

**Next move:** answer: All key states and actions have been observed and their boundaries are well-established.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (child) standing on E2 (grass) | state | 0, 3, 3.8, 4, 4.8, 5.6, 6.6, 7.6, 10, 11, 11.2, 12, 13, 14, 15, 18.8 | 0-19 (confirmed) |
| R2 | E4 (stand) on E2 (grass) | state | 0, 3, 3.8, 4, 4.8, 5.6, 6.6, 7.6, 12, 13 | 0-13.5 (confirmed) |
| R3 | E5 (ball) on E4 (stand) | state | 0, 3, 3.8, 4, 12, 13 | 0-13.5 (confirmed) |
| R4 | E1 (child) holding E3 (bat) | action | 0, 3, 3.8, 4, 4.8, 5.6, 6.6, 7.6, 10, 12, 13, 14, 15; 18.8 | 0-16.9 (start/end rough); 16.9-19 (seen once) |
| R5 | E1 (child) swinging E3 (bat) | action | 3.8, 4; 13, 14 | 3.4-4.4 (confirmed); 12.5-14.5 (confirmed) |
| R6 | E3 (bat) touching E2 (grass) | action | 5.6, 6.6, 7.6; 15 | 5.2-8.8 (start/end rough); 14.5-16.9 (seen once) |
| R7 | E6 (adult) holding E5 (ball) | action | 11, 11.2 | 10.5-11.6 (confirmed) ACCEPTED: E6 holding E5 is a brief action around 11.0-11.2 s |
| R8 | E4 (stand) lying on E2 (grass) | state | 14, 15, 18.8 | 13.5-19 (confirmed) |
| R9 | E5 (ball) on E2 (grass) | state | 14, 15, 18.8 | 13.5-19 (confirmed) |

**Still open:** R4 0-15 s (start/end rough); R4 18.8-18.8 s (seen once); R6 5.6-7.6 s (start/end rough); R6 15-15 s (seen once)

**Budget after:** 2 look(s) and 14 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| child **standing on** grass | 0-19 |
| stand **on** grass | 0-13.5 |
| ball **on** stand | 0-13.5 |
| child **holding** bat | 0-19 |
| child **swinging** bat | 3.4-4.4, 12.5-14.5 |
| bat **touching** grass | 5.2-8.8, 14.5-16.9 |
| adult **holding** ball | 10.5-11.6 |
| stand **lying on** grass | 13.5-19 |
| ball **on** grass | 13.5-19 |


## Human labels against what V7 wrote

**Human relations: 7. Right: strict 3 of 7, lenient 3 of 7. V7 wrote 9 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | child **hitting** ball | 3.6-4.6, 12.8-14 | (child **swinging** bat) | 3.4-4.4, 12.5-14.5 | 0.62 | no | no | words: object 'ball' vs 'bat' rejected by the judge |
| 2 | ball **on** stand | 0-4, 11-13.6 | (ball **on** stand) | 0-13.5 | 0.48 | no | no | time: overlap 0.48, needs 0.5 (words accepted) |
| 3 | child **swinging** bat | 0-5 | (child **swinging** bat) | 3.4-4.4, 12.5-14.5 | 0.14 | no | no | time: overlap 0.14, needs 0.5 (words accepted) |
| 4 | child **holding** bat | 0-19 | child **holding** bat | 0-19 | 1.00 | yes | yes | - |
| 5 | adult **holding** ball | 9.8-11 | (adult **holding** ball) | 10.5-11.6 | 0.28 | no | no | time: overlap 0.28, needs 0.5 (words accepted) |
| 6 | stand **lying on** grass | 14.4-19 | stand **lying on** grass | 13.5-19 | 0.84 | yes | yes | - |
| 7 | ball **on** grass | 14.4-19 | ball **on** grass | 13.5-19 | 0.84 | yes | yes | - |

**Written by V7 but not in the human labels (6):** child standing on grass (0-19); stand on grass (0-13.5); ball on stand (0-13.5); child swinging bat (3.4-4.4, 12.5-14.5); bat touching grass (5.2-8.8, 14.5-16.9); adult holding ball (10.5-11.6)

# P04_07 (epic_kitchen, 123.0 s)

![Change map and looks for P04_07](v7_pilot_maps/P04_07.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 2 6 13 43 48 51 74 76 81 87 97 101 106 122
- weak peaks (s): 17 84 90
- quiet stretches: 21-35 s, 58-72 s, 108-120 s
- scene cuts (s): 14

### Step 2. The code prepares the start

- backbone frames (s): 0, 8.19, 16.37, 24.56, 32.75, 40.93, 49.12, 57.31, 65.49, 73.68, 81.87, 90.05, 98.24, 106.43, 114.61, 122.8
- budget: 4 looks and 65 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (16):** 0, 8.2, 16.4, 24.6, 32.8, 41, 49.2, 57.4, 65.4, 73.6, 81.8, 90, 98.2, 106.4, 114.6, 122.8 s  (reported back: 16; reply parsed: True)

**New entities:** E1 = adult (person wearing camera, hands and arms visible); E2 = countertop (grey granite kitchen countertop); E3 = stove (black induction cooktop built into countertop); E4 = pan (empty black frying pan on front-left of stove); E5 = pan (frying pan with vegetables and meat on back-left of stove); E6 = pan (frying pan with orange-brown food on back-right of stove); E7 = spatula (yellow-green silicone spatula); E8 = spatula (black spatula); E9 = box (clear plastic food container with blue-rimmed lid); E10 = paper (white paper towel); E11 = cabinet (grey kitchen cabinet and spice drawer); E12 = condiment (spice jars with orange and white lids); E13 = floor (dark kitchen floor); E14 = towel (green kitchen towel); E15 = oven (built-in black oven below stove); E16 = sink (stainless steel kitchen sink); E17 = microwave (silver and black microwave); E18 = pot (silver rice cooker pot); E19 = teapot (silver electric kettle); E21 = dustbin (black and silver trash bin); E22 = board (wooden cutting board with rolling pin)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E2 E3 E4 E5 E6 E7 E12 E14 E15 E16 E17 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E12 on E2; E14 hanging from E15; E16 in E2; E17 on E2; E18 on E2; E19 on E2; E22 on E2 | - | - |
| 8.2 | E1 E2 E3 E4 E5 E6 E7 E11 E12 E14 E15 | E4 on E3; E6 on E3; E7 in E6; E12 on E2; E14 hanging from E15 | - | E1 opening E11 |
| 16.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E9; E1 opening E9 | - |
| 24.6 | E1 E2 E3 E4 E5 E6 E7 E9 E12 E19 E22 | E4 on E3; E5 on E3; E12 on E2; E19 on E2; E22 on E2 | E1 holding E6; E1 holding E7; E1 stirring E6 | - |
| 32.8 | E1 E2 E3 E4 E5 E6 E7 E9 E12 E14 E19 E22 | E4 on E3; E5 on E3; E9 on E3; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 holding E6; E1 holding E7 | - |
| 41.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E14 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E14 hanging from E15; E18 on E2; E19 on E2; E22 on E2 | E1 holding E9 | - |
| 49.2 | E1 E2 E11 E13 E14 | - | - | E1 touching E11 |
| 57.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E14 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E9 on E3; E12 on E2; E14 hanging from E15; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 65.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E14 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E9 on E3; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 73.6 | E1 E2 E3 E4 E5 E6 E7 E8 E12 E17 E18 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E17 on E2; E18 on E2; E22 on E2 | E1 touching E3 | - |
| 81.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E12 E14 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E14 hanging from E15; E18 on E2; E19 on E2; E22 on E2 | E1 holding E10 | - |
| 90.0 | E2 E3 E4 E5 E6 E7 E8 E12 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | - | - |
| 98.2 | E13 E21 | E21 on E13 | - | - |
| 106.4 | E1 E11 E12 E13 E14 E16 | - | E1 holding E12 | - |
| 114.6 | E1 E11 E12 E13 | E12 in E11 | E1 touching E12 | - |
| 122.8 | E2 E3 E4 E14 E15 E16 E17 E18 E22 | E4 on E3; E14 hanging from E15; E16 in E2; E17 on E2; E18 on E2; E22 on E2 | - | - |

**Next move:** look: Refine start/end times of open actions and check strong peaks.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E4 (pan) on E3 (stove) | state | 0, 8.2, 16.4, 24.6, 32.8, 41, 57.4, 65.4, 73.6, 81.8, 90, 122.8 | 0-123 (confirmed) |
| R2 | E5 (pan) on E3 (stove) | state | 0; 16.4, 24.6, 32.8, 41; 73.6, 81.8, 90 | 0-4.1 (start/end rough); 12.3-49.2 (start/end rough); 69.5-94.1 (start/end rough) |
| R3 | E6 (pan) on E3 (stove) | state | 0, 8.2, 16.4; 41, 57.4, 65.4, 73.6, 81.8, 90 | 0-20.5 (start/end rough); 36.9-94.1 (start/end rough) |
| R4 | E7 (spatula) in E6 (pan) | state | 0, 8.2, 16.4; 41, 57.4, 65.4, 73.6, 81.8, 90 | 0-20.5 (start/end rough); 36.9-94.1 (start/end rough) |
| R5 | E12 (condiment) on E2 (countertop) | state | 0, 8.2, 16.4, 24.6, 32.8, 41, 57.4, 65.4, 73.6, 81.8, 90 | 0-94.1 (start/end rough) |
| R6 | E14 (towel) hanging from E15 (oven) | state | 0, 8.2, 32.8, 41, 57.4, 65.4, 81.8, 122.8 | 0-123 (confirmed) |
| R7 | E16 (sink) in E2 (countertop) | state | 0, 122.8 | 0-123 (confirmed) |
| R8 | E17 (microwave) on E2 (countertop) | state | 0, 73.6, 122.8 | 0-123 (confirmed) |
| R9 | E18 (pot) on E2 (countertop) | state | 0, 16.4, 41, 57.4, 73.6, 81.8, 90, 122.8 | 0-123 (confirmed) |
| R10 | E19 (teapot) on E2 (countertop) | state | 0, 16.4, 24.6, 32.8, 41, 57.4, 65.4, 81.8, 90 | 0-94.1 (start/end rough) |
| R11 | E22 (board) on E2 (countertop) | state | 0, 16.4, 24.6, 32.8, 41, 57.4, 65.4, 73.6, 81.8, 90, 122.8 | 0-123 (confirmed) |
| R12 | E1 (adult) opening E11 (cabinet) | action | - | - |
| R13 | E8 (spatula) in E5 (pan) | state | 16.4, 41; 73.6, 81.8, 90 | 12.3-49.2 (start/end rough); 69.5-94.1 (start/end rough) |
| R14 | E1 (adult) holding E9 (box) | action | 16.4; 41 | 12.3-20.5 (seen once); 36.9-49.2 (seen once) |
| R15 | E1 (adult) opening E9 (box) | action | 16.4 | 12.3-20.5 (seen once) |
| R16 | E1 (adult) holding E6 (pan) | action | 24.6; 32.8 | 20.5-32.8 (seen once); 24.6-36.9 (seen once) |
| R17 | E1 (adult) holding E7 (spatula) | action | 24.6; 32.8 | 20.5-32.8 (seen once); 24.6-36.9 (seen once) |
| R18 | E1 (adult) stirring E6 (pan) | action | 24.6 | 20.5-28.7 (seen once) |
| R19 | E9 (box) on E3 (stove) | state | 32.8; 57.4, 65.4, 81.8 | 28.7-36.9 (start/end rough); 49.2-85.9 (start/end rough) |
| R20 | E1 (adult) touching E11 (cabinet) | action | - | - |
| R21 | E1 (adult) holding E5 (pan) | action | 57.4; 65.4 | 49.2-65.5 (seen once); 53.2-69.5 (seen once) |
| R22 | E1 (adult) holding E8 (spatula) | action | 57.4; 65.4 | 49.2-65.5 (seen once); 53.2-69.5 (seen once) |
| R23 | E1 (adult) touching E3 (stove) | action | 73.6 | 69.5-77.7 (seen once) |
| R24 | E1 (adult) holding E10 (paper) | action | 81.8 | 77.7-85.9 (seen once) |
| R25 | E21 (dustbin) on E13 (floor) | state | 98.2 | 94.1-102.3 (start/end rough) |
| R26 | E1 (adult) holding E12 (condiment) | action | 106.4 | 94.1-110.5 (seen once) |
| R27 | E12 (condiment) in E11 (cabinet) | state | 114.6 | 110.5-118.7 (start/end rough) |
| R28 | E1 (adult) touching E12 (condiment) | action | 114.6 | 110.5-118.7 (seen once) |

**Still open:** R2 0-0 s (start/end rough); R2 16.4-41 s (start/end rough); R2 73.6-90 s (start/end rough); R3 0-16.4 s (start/end rough); R3 41-90 s (start/end rough); R4 0-16.4 s (start/end rough); R4 41-90 s (start/end rough); R5 0-90 s (start/end rough); R10 0-90 s (start/end rough); R13 16.4-41 s (start/end rough); R13 73.6-90 s (start/end rough); R14 16.4-16.4 s (seen once); R14 41-41 s (seen once); R15 16.4-16.4 s (seen once); R16 24.6-24.6 s (seen once); R16 32.8-32.8 s (seen once); R17 24.6-24.6 s (seen once); R17 32.8-32.8 s (seen once); R18 24.6-24.6 s (seen once); R19 32.8-32.8 s (start/end rough); R19 57.4-81.8 s (start/end rough); R21 57.4-57.4 s (seen once); R21 65.4-65.4 s (seen once); R22 57.4-57.4 s (seen once); R22 65.4-65.4 s (seen once); R23 73.6-73.6 s (seen once); R24 81.8-81.8 s (seen once); R25 98.2-98.2 s (start/end rough); R26 106.4-106.4 s (seen once); R27 114.6-114.6 s (start/end rough); R28 114.6-114.6 s (seen once)

**Budget after:** 3 look(s) and 49 frame(s) left

### Look 2 (look)

**Why this look:** Refine start/end times of open actions and check strong peaks.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 12-17 | 5 | When does E1 start holding and opening E9? | 12.0-17.0 s, 5 frames |
| B | 23-35 | 6 | When does E1 start and stop holding E6 and E7? | 23.0-35.0 s, 6 frames |
| C | 42-52 | 6 | What happens with E9, E11, E5, and E8 around 43-51s? | 42.0-52.0 s, 6 frames |
| D | 73-83 | 6 | When does E1 touch E3 and hold E10? | 73.0-83.0 s, 6 frames |
| E | 100-108 | 5 | When does E1 pick up and hold E12? | 100.0-108.0 s, 5 frames |

**Frames shown (28):** 12, 13.2, 14.4, 15.8, 17, 23, 25.4, 27.8, 30.2, 32.6, 35, 42, 44, 46, 48, 50, 52, 73, 75, 77, 79, 81, 83, 100, 102, 104, 106, 108 s  (reported back: 28; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 12.0 | E1 E9 E11 E13 E15 | E9 in E11 | E1 touching E9 | - |
| 13.2 | E1 E9 E11 E13 E14 E15 | E14 hanging from E15 | E1 holding E9 | - |
| 14.4 | E2 E3 E4 E5 E6 E7 E8 E12 E14 E15 E16 E17 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E14 hanging from E15; E16 in E2; E17 on E2; E18 on E2; E19 on E2; E22 on E2 | - | - |
| 15.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E14 E17 E18 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E14 hanging from E15; E17 on E2; E18 on E2; E22 on E2 | E1 holding E9 | - |
| 17.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E9; E1 opening E9 | - |
| 23.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E13 E14 E19 E22 | E4 on E3; E5 on E3; E8 in E5; E9 on E3; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 holding E6; E1 holding E7 | - |
| 25.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E13 E14 E19 E22 | E4 on E3; E5 on E3; E8 in E5; E9 on E3; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 holding E6; E1 holding E7 | - |
| 27.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E13 E14 E19 E22 | E4 on E3; E5 on E3; E8 in E5; E9 on E3; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 holding E6; E1 holding E7 | - |
| 30.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E13 E14 E19 E22 | E4 on E3; E5 on E3; E8 in E5; E9 on E3; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 holding E6; E1 holding E7 | - |
| 32.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E13 E14 E19 E22 | E4 on E3; E5 on E3; E8 in E5; E9 on E3; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 holding E6; E1 holding E7 | - |
| 35.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E13 E14 E19 E22 | E4 on E3; E5 on E3; E8 in E5; E9 on E3; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 holding E6; E1 holding E7 | - |
| 42.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E14 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 holding E9 | - |
| 44.0 | E1 E2 E3 E6 E7 E9 E12 | E6 on E3; E7 in E6; E12 on E2 | E1 holding E9 | - |
| 46.0 | E1 E9 | - | E1 holding E9 | - |
| 48.0 | E1 E2 E3 E4 E5 E6 E7 E8 E12 E14 E16 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E14 hanging from E15; E16 in E2; E18 on E2; E19 on E2; E22 on E2 | - | - |
| 50.0 | E2 E3 E4 E5 E6 E7 E8 E12 E14 E19 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E14 hanging from E15; E19 on E2 | - | - |
| 52.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E19 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E19 on E2 | E1 holding E9 | - |
| 73.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E13 E14 E17 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E9 on E3; E12 on E2; E14 hanging from E15; E17 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 75.0 | E1 E2 E3 E4 E5 E6 E7 E8 E12 E17 E18 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E17 on E2; E18 on E2; E22 on E2 | E1 holding E5 | - |
| 77.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E19 on E2; E22 on E2 | - | - |
| 79.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E13 E14 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E14 hanging from E15; E19 on E2; E22 on E2 | E1 touching E9 | - |
| 81.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E12 E19 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E19 on E2 | E1 holding E10 | - |
| 83.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E12 E14 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E14 hanging from E15; E18 on E2; E19 on E2; E22 on E2 | E1 holding E10 | - |
| 100.0 | E1 E14 E15 | E14 hanging from E15 | - | - |
| 102.0 | E1 E2 E3 E4 E5 E6 E7 E8 E12 E14 E19 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E14 hanging from E15; E19 on E2 | E1 touching E12 | - |
| 104.0 | E1 E2 E3 E4 E5 E6 E7 E8 E12 E14 E19 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E14 hanging from E15; E19 on E2 | E1 holding E12 | - |
| 106.0 | E2 E3 E4 E5 E14 E15 E22 | E4 on E3; E14 hanging from E15; E22 on E2 | - | - |
| 108.0 | E1 E11 E12 E13 | E12 in E11 | E1 holding E11 | - |

**Accepted without looking again:** R18: brief stirring action; R23: brief touch on stove

**Next move:** look: Check open actions R21 and R22 (holding E5 and E8) around 56-68s, and strong peaks at 87s and 97s.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E4 (pan) on E3 (stove) | state | 0, 8.2, 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 52, 57.4, 65.4, 73, 73.6, 75, 77, 79, 81, 81.8, 83, 90, 102, 104, 106, 122.8 | 0-123 (confirmed) |
| R2 | E5 (pan) on E3 (stove) | state | 0; 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 52; 73.6, 75, 77, 79, 81, 81.8, 83, 90, 102, 104 | 0-4.1 (start/end rough); 11.3-54.7 (start/end rough); 73.3-105 (confirmed) |
| R3 | E6 (pan) on E3 (stove) | state | 0, 8.2, 14.4, 15.8, 16.4, 17; 41, 42, 44, 48, 50, 52, 57.4, 65.4, 73, 73.6, 75, 77, 79, 81, 81.8, 83, 90, 102, 104 | 0-20 (start/end rough); 38-105 (start/end rough) |
| R4 | E7 (spatula) in E6 (pan) | state | 0, 8.2, 14.4, 15.8, 16.4, 17; 41, 42, 44, 48, 50, 52, 57.4, 65.4, 73, 73.6, 75, 77, 79, 81, 81.8, 83, 90, 102, 104 | 0-20 (start/end rough); 38-105 (start/end rough) |
| R5 | E12 (condiment) on E2 (countertop) | state | 0, 8.2, 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 44, 48, 50, 52, 57.4, 65.4, 73, 73.6, 75, 77, 79, 81, 81.8, 83, 90, 102 | 0-103 (confirmed) |
| R6 | E14 (towel) hanging from E15 (oven) | state | 0, 8.2, 13.2, 14.4, 15.8, 23, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 57.4, 65.4, 73, 79, 81.8, 83, 100, 102, 104, 106, 122.8 | 0-123 (confirmed) |
| R7 | E16 (sink) in E2 (countertop) | state | 0, 14.4, 48, 122.8 | 0-123 (confirmed) |
| R8 | E17 (microwave) on E2 (countertop) | state | 0, 14.4, 15.8, 73, 73.6, 75, 122.8 | 0-123 (confirmed) |
| R9 | E18 (pot) on E2 (countertop) | state | 0, 14.4, 15.8, 16.4, 17, 41, 48, 57.4, 73, 73.6, 75, 81.8, 83, 90, 122.8 | 0-123 (confirmed) |
| R10 | E19 (teapot) on E2 (countertop) | state | 0, 14.4, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 52, 57.4, 65.4, 73, 77, 79, 81, 81.8, 83, 90, 102, 104 | 0-105 (confirmed) |
| R11 | E22 (board) on E2 (countertop) | state | 0, 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 57.4, 65.4, 73, 73.6, 75, 77, 79, 81.8, 83, 90, 106, 122.8 | 0-123 (confirmed) |
| R12 | E1 (adult) opening E11 (cabinet) | action | - | - |
| R13 | E8 (spatula) in E5 (pan) | state | 14.4, 15.8, 16.4, 17, 23, 25.4, 27.8, 30.2, 32.6, 35, 41, 42, 48, 50, 52; 73.6, 75, 77, 79, 81, 81.8, 83, 90, 102, 104 | 13.8-54.7 (start/end rough); 73.3-105 (confirmed) |
| R14 | E1 (adult) holding E9 (box) | action | 13.2, 15.8, 16.4, 17; 41, 42, 44, 46; 52 | 12.6-20 (start/end rough); 38-51.7 (start/end rough); 43.5-54.7 (seen once) |
| R15 | E1 (adult) opening E9 (box) | action | 16.4, 17 | 16.1-20 (start/end rough) |
| R16 | E1 (adult) holding E6 (pan) | action | 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35 | 20-38 (start/end rough) |
| R17 | E1 (adult) holding E7 (spatula) | action | 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35 | 20-38 (start/end rough) |
| R18 | E1 (adult) stirring E6 (pan) | action | 24.6 | 23.8-25 (seen once) ACCEPTED: brief stirring action |
| R19 | E9 (box) on E3 (stove) | state | 23; 25.4, 27.8, 30.2, 32.6, 32.8, 35; 57.4, 65.4, 73, 77, 79, 81, 81.8, 83 | 20-23.8 (start/end rough); 25-38 (start/end rough); 54.7-86.5 (start/end rough) |
| R20 | E1 (adult) touching E11 (cabinet) | action | - | - |
| R21 | E1 (adult) holding E5 (pan) | action | 57.4; 65.4; 73; 75 | 54.7-65.5 (seen once); 58.7-69.5 (seen once); 62.5-73.3 (seen once); 74.3-76 (seen once) |
| R22 | E1 (adult) holding E8 (spatula) | action | 57.4; 65.4; 73 | 54.7-65.5 (seen once); 58.7-69.5 (seen once); 62.5-73.3 (seen once) |
| R23 | E1 (adult) touching E3 (stove) | action | 73.6 | 73.3-74.3 (seen once) ACCEPTED: brief touch on stove |
| R24 | E1 (adult) holding E10 (paper) | action | 81, 81.8, 83 | 80-86.5 (start/end rough) |
| R25 | E21 (dustbin) on E13 (floor) | state | 98.2 | 94.1-99.1 (start/end rough) |
| R26 | E1 (adult) holding E12 (condiment) | action | 104, 106.4 | 103-107.2 (confirmed) |
| R27 | E12 (condiment) in E11 (cabinet) | state | 108, 114.6 | 107.2-118.7 (start/end rough) |
| R28 | E1 (adult) touching E12 (condiment) | action | 102; 114.6 | 92.5-103 (seen once); 111.3-118.7 (seen once) |
| R29 | E9 (box) in E11 (cabinet) | state | 12 | 10.1-12.6 (start/end rough) |
| R30 | E1 (adult) touching E9 (box) | action | 12; 79 | 10.1-12.6 (seen once); 78-80 (seen once) |
| R31 | E1 (adult) holding E11 (cabinet) | action | 108 | 107.2-111.3 (seen once) |

**Still open:** R2 0-0 s (start/end rough); R2 14.4-52 s (start/end rough); R3 0-17 s (start/end rough); R3 41-104 s (start/end rough); R4 0-17 s (start/end rough); R4 41-104 s (start/end rough); R13 14.4-52 s (start/end rough); R14 13.2-17 s (start/end rough); R14 41-46 s (start/end rough); R14 52-52 s (seen once); R15 16.4-17 s (start/end rough); R16 23-35 s (start/end rough); R17 23-35 s (start/end rough); R19 23-23 s (start/end rough); R19 25.4-35 s (start/end rough); R19 57.4-83 s (start/end rough); R21 57.4-57.4 s (seen once); R21 65.4-65.4 s (seen once); R21 73-73 s (seen once); R21 75-75 s (seen once); R22 57.4-57.4 s (seen once); R22 65.4-65.4 s (seen once); R22 73-73 s (seen once); R24 81-83 s (start/end rough); R25 98.2-98.2 s (start/end rough); R27 108-114.6 s (start/end rough); R28 102-102 s (seen once); R28 114.6-114.6 s (seen once); R29 12-12 s (start/end rough); R30 12-12 s (seen once); R30 79-79 s (seen once); R31 108-108 s (seen once)

**Budget after:** 2 look(s) and 21 frame(s) left

### Look 3 (look)

**Why this look:** Check open actions R21 and R22 (holding E5 and E8) around 56-68s, and strong peaks at 87s and 97s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 56-68 | 6 | When does E1 start and stop holding E5 and E8? | 56.0-68.0 s, 6 frames |
| B | 85-98 | 6 | What happens around the strong peaks at 87s and 97s? | 85.0-98.0 s, 6 frames |

**Frames shown (12):** 56, 58.4, 60.8, 63.2, 65.6, 68, 85, 87.6, 90.2, 92.8, 95.4, 98 s  (reported back: 12; reply parsed: True)

**New entities:** E23 = fridge (white refrigerator)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 56.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E9 on E3; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 58.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E12 E13 E14 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E9 on E3; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 60.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E12 E13 E14 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E9 on E3; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 63.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E12 E13 E14 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E9 on E3; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 65.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E12 E13 E14 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E9 on E3; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 68.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E12 E13 E14 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E9 on E3; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 85.0 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E17 E18 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E17 on E2; E18 on E2; E22 on E2 | E1 holding E10 | - |
| 87.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E12 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E19 on E2; E22 on E2 | E1 holding E9 | - |
| 90.2 | E2 E3 E4 E5 E6 E7 E10 E12 E19 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E12 on E2; E19 on E2 | - | - |
| 92.8 | E2 E3 E6 E7 E10 E12 E23 | E6 on E3; E7 in E6; E12 on E2 | - | - |
| 95.4 | E1 E2 E3 E5 E6 E7 E9 E10 E12 E23 | E5 on E3; E6 on E3; E7 in E6; E9 in E23; E12 on E2 | E1 touching E23 | - |
| 98.0 | E1 E10 E11 E13 E21 | E21 on E13 | E1 holding E10 | - |

**Next move:** look: Check the exact start and end of E1 holding E5 and E8 using the remaining 9 frames.

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E4 (pan) on E3 (stove) | state | 0, 8.2, 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 52, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 75, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 90.2, 102, 104, 106, 122.8 | 0-123 (confirmed) |
| R2 | E5 (pan) on E3 (stove) | state | 0; 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 52; 73.6, 75, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 90.2, 95.4, 102, 104 | 0-4.1 (start/end rough); 11.3-54 (start/end rough); 73.3-105 (confirmed) |
| R3 | E6 (pan) on E3 (stove) | state | 0, 8.2, 14.4, 15.8, 16.4, 17; 41, 42, 44, 48, 50, 52, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 75, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 90.2, 92.8, 95.4, 102, 104 | 0-20 (start/end rough); 38-105 (start/end rough) |
| R4 | E7 (spatula) in E6 (pan) | state | 0, 8.2, 14.4, 15.8, 16.4, 17; 41, 42, 44, 48, 50, 52, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 75, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 90.2, 92.8, 95.4, 102, 104 | 0-20 (start/end rough); 38-105 (start/end rough) |
| R5 | E12 (condiment) on E2 (countertop) | state | 0, 8.2, 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 44, 48, 50, 52, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 75, 77, 79, 81, 81.8, 83, 87.6, 90, 90.2, 92.8, 95.4, 102 | 0-103 (confirmed) |
| R6 | E14 (towel) hanging from E15 (oven) | state | 0, 8.2, 13.2, 14.4, 15.8, 23, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 57.4, 65.4, 73, 79, 81.8, 83, 100, 102, 104, 106, 122.8 | 0-123 (confirmed) |
| R7 | E16 (sink) in E2 (countertop) | state | 0, 14.4, 48, 122.8 | 0-123 (confirmed) |
| R8 | E17 (microwave) on E2 (countertop) | state | 0, 14.4, 15.8, 73, 73.6, 75, 85, 122.8 | 0-123 (confirmed) |
| R9 | E18 (pot) on E2 (countertop) | state | 0, 14.4, 15.8, 16.4, 17, 41, 48, 56, 57.4, 58.4, 60.8, 63.2, 65.6, 68, 73, 73.6, 75, 81.8, 83, 85, 90, 122.8 | 0-123 (confirmed) |
| R10 | E19 (teapot) on E2 (countertop) | state | 0, 14.4, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 52, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 77, 79, 81, 81.8, 83, 87.6, 90, 90.2, 102, 104 | 0-105 (confirmed) |
| R11 | E22 (board) on E2 (countertop) | state | 0, 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 75, 77, 79, 81.8, 83, 85, 87.6, 90, 106, 122.8 | 0-123 (confirmed) |
| R12 | E1 (adult) opening E11 (cabinet) | action | - | - |
| R13 | E8 (spatula) in E5 (pan) | state | 14.4, 15.8, 16.4, 17, 23, 25.4, 27.8, 30.2, 32.6, 35, 41, 42, 48, 50, 52; 73.6, 75, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 102, 104 | 13.8-54 (start/end rough); 73.3-105 (confirmed) |
| R14 | E1 (adult) holding E9 (box) | action | 13.2, 15.8, 16.4, 17; 41, 42, 44, 46; 52; 87.6 | 12.6-20 (start/end rough); 38-51 (start/end rough); 43.5-54 (seen once); 85.3-91.5 (seen once) |
| R15 | E1 (adult) opening E9 (box) | action | 16.4, 17 | 16.1-20 (start/end rough) |
| R16 | E1 (adult) holding E6 (pan) | action | 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35 | 20-38 (start/end rough) |
| R17 | E1 (adult) holding E7 (spatula) | action | 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35 | 20-38 (start/end rough) |
| R18 | E1 (adult) stirring E6 (pan) | action | 24.6 | 23.8-25 (seen once) ACCEPTED: brief stirring action |
| R19 | E9 (box) on E3 (stove) | state | 23; 25.4, 27.8, 30.2, 32.6, 32.8, 35; 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 77, 79, 81, 81.8, 83, 87.6 | 20-23.8 (start/end rough); 25-38 (start/end rough); 54-91.5 (start/end rough) |
| R20 | E1 (adult) touching E11 (cabinet) | action | - | - |
| R21 | E1 (adult) holding E5 (pan) | action | 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68; 73; 75 | 54-70.8 (start/end rough); 62.5-73.3 (seen once); 74.3-76 (seen once) |
| R22 | E1 (adult) holding E8 (spatula) | action | 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68; 73 | 54-70.8 (start/end rough); 62.5-73.3 (seen once) |
| R23 | E1 (adult) touching E3 (stove) | action | 73.6 | 73.3-74.3 (seen once) ACCEPTED: brief touch on stove |
| R24 | E1 (adult) holding E10 (paper) | action | 81, 81.8, 83, 85; 98 | 74.5-86.3 (start/end rough); 96.7-98.1 (seen once) |
| R25 | E21 (dustbin) on E13 (floor) | state | 98, 98.2 | 96.7-99.1 (start/end rough) |
| R26 | E1 (adult) holding E12 (condiment) | action | 104, 106.4 | 103-107.2 (confirmed) |
| R27 | E12 (condiment) in E11 (cabinet) | state | 108, 114.6 | 107.2-118.7 (start/end rough) |
| R28 | E1 (adult) touching E12 (condiment) | action | 102; 114.6 | 98.7-103 (seen once); 111.3-118.7 (seen once) |
| R29 | E9 (box) in E11 (cabinet) | state | 12 | 10.1-12.6 (start/end rough) |
| R30 | E1 (adult) touching E9 (box) | action | 12; 79 | 10.1-12.6 (seen once); 78-80 (seen once) |
| R31 | E1 (adult) holding E11 (cabinet) | action | 108 | 107.2-111.3 (seen once) |
| R32 | E9 (box) in E23 (fridge) | state | 95.4 | 94.1-96.7 (start/end rough) |
| R33 | E1 (adult) touching E23 (fridge) | action | 95.4 | 94.1-96.7 (seen once) |

**Still open:** R2 0-0 s (start/end rough); R2 14.4-52 s (start/end rough); R3 0-17 s (start/end rough); R3 41-104 s (start/end rough); R4 0-17 s (start/end rough); R4 41-104 s (start/end rough); R13 14.4-52 s (start/end rough); R14 13.2-17 s (start/end rough); R14 41-46 s (start/end rough); R14 52-52 s (seen once); R14 87.6-87.6 s (seen once); R15 16.4-17 s (start/end rough); R16 23-35 s (start/end rough); R17 23-35 s (start/end rough); R19 23-23 s (start/end rough); R19 25.4-35 s (start/end rough); R19 56-87.6 s (start/end rough); R21 56-68 s (start/end rough); R21 73-73 s (seen once); R21 75-75 s (seen once); R22 56-68 s (start/end rough); R22 73-73 s (seen once); R24 81-85 s (start/end rough); R24 98-98 s (seen once); R25 98-98.2 s (start/end rough); R27 108-114.6 s (start/end rough); R28 102-102 s (seen once); R28 114.6-114.6 s (seen once); R29 12-12 s (start/end rough); R30 12-12 s (seen once); R30 79-79 s (seen once); R31 108-108 s (seen once); R32 95.4-95.4 s (start/end rough); R33 95.4-95.4 s (seen once)

**Budget after:** 1 look(s) and 9 frame(s) left

### Look 4 (look)

**Why this look:** Check the exact start and end of E1 holding E5 and E8 using the remaining 9 frames.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 48-56 | 5 | When does E1 start holding E5 and E8? | 48.0-56.0 s, 5 frames |
| B | 73-77 | 4 | When does E1 stop holding E5 and E8? | 73.0-77.0 s, 4 frames |

**Frames shown (9):** 48, 50, 52, 54, 56, 73, 74.4, 75.6, 77 s  (reported back: 9; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 48.0 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E12 E13 E14 E15 E16 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E14 hanging from E15; E16 in E2; E18 on E2; E19 on E2; E22 on E2 | - | - |
| 50.0 | E2 E3 E4 E5 E6 E7 E12 E14 E15 E19 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E12 on E2; E14 hanging from E15; E19 on E2 | - | E8 in E5 |
| 52.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E12 on E2; E19 on E2; E22 on E2 | E1 holding E9 | - |
| 54.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E18 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E9 | - |
| 56.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 73.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E17 E18 E19 E22 | E4 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E17 on E2; E18 on E2; E19 on E2; E22 on E2 | E1 holding E5; E1 holding E8 | - |
| 74.4 | E1 E2 E3 E4 E5 E6 E7 E8 E17 E18 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E17 on E2; E18 on E2; E22 on E2 | - | - |
| 75.6 | E1 E2 E3 E4 E5 E6 E7 E8 E17 E18 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E17 on E2; E18 on E2; E22 on E2 | E1 holding E5 | - |
| 77.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E12 E19 E22 | E4 on E3; E5 on E3; E6 on E3; E7 in E6; E8 in E5; E9 on E3; E12 on E2; E19 on E2; E22 on E2 | - | - |

**Next move:** answer: budget spent

**Notebook after look 4:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E4 (pan) on E3 (stove) | state | 0, 8.2, 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 52, 54, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 74.4, 75, 75.6, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 90.2, 102, 104, 106, 122.8 | 0-123 (confirmed) |
| R2 | E5 (pan) on E3 (stove) | state | 0; 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 52, 54; 73.6, 74.4, 75, 75.6, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 90.2, 95.4, 102, 104 | 0-4.1 (start/end rough); 11.3-55 (start/end rough); 73.3-105 (confirmed) |
| R3 | E6 (pan) on E3 (stove) | state | 0, 8.2, 14.4, 15.8, 16.4, 17; 41, 42, 44, 48, 50, 52, 54, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 74.4, 75, 75.6, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 90.2, 92.8, 95.4, 102, 104 | 0-20 (start/end rough); 38-105 (start/end rough) |
| R4 | E7 (spatula) in E6 (pan) | state | 0, 8.2, 14.4, 15.8, 16.4, 17; 41, 42, 44, 48, 50, 52, 54, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 74.4, 75, 75.6, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 90.2, 92.8, 95.4, 102, 104 | 0-20 (start/end rough); 38-105 (start/end rough) |
| R5 | E12 (condiment) on E2 (countertop) | state | 0, 8.2, 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 44, 48, 50, 52, 54, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 75, 77, 79, 81, 81.8, 83, 87.6, 90, 90.2, 92.8, 95.4, 102 | 0-103 (confirmed) |
| R6 | E14 (towel) hanging from E15 (oven) | state | 0, 8.2, 13.2, 14.4, 15.8, 23, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 57.4, 65.4, 73, 79, 81.8, 83, 100, 102, 104, 106, 122.8 | 0-123 (confirmed) |
| R7 | E16 (sink) in E2 (countertop) | state | 0, 14.4, 48, 122.8 | 0-123 (confirmed) |
| R8 | E17 (microwave) on E2 (countertop) | state | 0, 14.4, 15.8, 73, 73.6, 74.4, 75, 75.6, 85, 122.8 | 0-123 (confirmed) |
| R9 | E18 (pot) on E2 (countertop) | state | 0, 14.4, 15.8, 16.4, 17, 41, 48, 54, 56, 57.4, 58.4, 60.8, 63.2, 65.6, 68, 73, 73.6, 74.4, 75, 75.6, 81.8, 83, 85, 90, 122.8 | 0-123 (confirmed) |
| R10 | E19 (teapot) on E2 (countertop) | state | 0, 14.4, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 50, 52, 54, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 77, 79, 81, 81.8, 83, 87.6, 90, 90.2, 102, 104 | 0-105 (confirmed) |
| R11 | E22 (board) on E2 (countertop) | state | 0, 14.4, 15.8, 16.4, 17, 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35, 41, 42, 48, 52, 54, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 73.6, 74.4, 75, 75.6, 77, 79, 81.8, 83, 85, 87.6, 90, 106, 122.8 | 0-123 (confirmed) |
| R12 | E1 (adult) opening E11 (cabinet) | action | - | - |
| R13 | E8 (spatula) in E5 (pan) | state | 14.4, 15.8, 16.4, 17, 23, 25.4, 27.8, 30.2, 32.6, 35, 41, 42, 48, 50, 52, 54, 56; 73, 73.6, 74.4, 75, 75.6, 77, 79, 81, 81.8, 83, 85, 87.6, 90, 102, 104 | 13.8-56.7 (confirmed); 70.5-105 (start/end rough) |
| R14 | E1 (adult) holding E9 (box) | action | 13.2, 15.8, 16.4, 17; 41, 42, 44, 46; 52, 54; 87.6 | 12.6-20 (start/end rough); 38-51 (start/end rough); 43.5-55 (start/end rough); 85.3-91.5 (seen once) |
| R15 | E1 (adult) opening E9 (box) | action | 16.4, 17 | 16.1-20 (start/end rough) |
| R16 | E1 (adult) holding E6 (pan) | action | 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35 | 20-38 (start/end rough) |
| R17 | E1 (adult) holding E7 (spatula) | action | 23, 24.6, 25.4, 27.8, 30.2, 32.6, 32.8, 35 | 20-38 (start/end rough) |
| R18 | E1 (adult) stirring E6 (pan) | action | 24.6 | 23.8-25 (seen once) ACCEPTED: brief stirring action |
| R19 | E9 (box) on E3 (stove) | state | 23; 25.4, 27.8, 30.2, 32.6, 32.8, 35; 54, 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68, 73, 77, 79, 81, 81.8, 83, 87.6 | 20-23.8 (start/end rough); 25-38 (start/end rough); 53-91.5 (start/end rough) |
| R20 | E1 (adult) touching E11 (cabinet) | action | - | - |
| R21 | E1 (adult) holding E5 (pan) | action | 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68; 73; 75, 75.6 | 55-70.8 (start/end rough); 63.5-73.3 (seen once); 74.7-76.3 (confirmed) |
| R22 | E1 (adult) holding E8 (spatula) | action | 56, 57.4, 58.4, 60.8, 63.2, 65.4, 65.6, 68; 73 | 55-70.8 (start/end rough); 63.5-73.3 (seen once) |
| R23 | E1 (adult) touching E3 (stove) | action | 73.6 | 73.3-74 (seen once) ACCEPTED: brief touch on stove |
| R24 | E1 (adult) holding E10 (paper) | action | 81, 81.8, 83, 85; 98 | 74.5-86.3 (start/end rough); 96.7-98.1 (seen once) |
| R25 | E21 (dustbin) on E13 (floor) | state | 98, 98.2 | 96.7-99.1 (start/end rough) |
| R26 | E1 (adult) holding E12 (condiment) | action | 104, 106.4 | 103-107.2 (confirmed) |
| R27 | E12 (condiment) in E11 (cabinet) | state | 108, 114.6 | 107.2-118.7 (start/end rough) |
| R28 | E1 (adult) touching E12 (condiment) | action | 102; 114.6 | 98.7-103 (seen once); 111.3-118.7 (seen once) |
| R29 | E9 (box) in E11 (cabinet) | state | 12 | 10.1-12.6 (start/end rough) |
| R30 | E1 (adult) touching E9 (box) | action | 12; 79 | 10.1-12.6 (seen once); 78-80 (seen once) |
| R31 | E1 (adult) holding E11 (cabinet) | action | 108 | 107.2-111.3 (seen once) |
| R32 | E9 (box) in E23 (fridge) | state | 95.4 | 94.1-96.7 (start/end rough) |
| R33 | E1 (adult) touching E23 (fridge) | action | 95.4 | 94.1-96.7 (seen once) |

**Still open:** R2 0-0 s (start/end rough); R2 14.4-54 s (start/end rough); R3 0-17 s (start/end rough); R3 41-104 s (start/end rough); R4 0-17 s (start/end rough); R4 41-104 s (start/end rough); R13 73-104 s (start/end rough); R14 13.2-17 s (start/end rough); R14 41-46 s (start/end rough); R14 52-54 s (start/end rough); R14 87.6-87.6 s (seen once); R15 16.4-17 s (start/end rough); R16 23-35 s (start/end rough); R17 23-35 s (start/end rough); R19 23-23 s (start/end rough); R19 25.4-35 s (start/end rough); R19 54-87.6 s (start/end rough); R21 56-68 s (start/end rough); R21 73-73 s (seen once); R22 56-68 s (start/end rough); R22 73-73 s (seen once); R24 81-85 s (start/end rough); R24 98-98 s (seen once); R25 98-98.2 s (start/end rough); R27 108-114.6 s (start/end rough); R28 102-102 s (seen once); R28 114.6-114.6 s (seen once); R29 12-12 s (start/end rough); R30 12-12 s (seen once); R30 79-79 s (seen once); R31 108-108 s (seen once); R32 95.4-95.4 s (start/end rough); R33 95.4-95.4 s (seen once)

**Budget after:** 0 look(s) and 0 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| pan **on** stove | 0-123 |
| pan **on** stove | 0-4.1, 11.3-55, 73.3-105 |
| pan **on** stove | 0-20, 38-105 |
| spatula **in** pan | 0-20, 38-105 |
| condiment **on** countertop | 0-103 |
| towel **hanging from** oven | 0-123 |
| sink **in** countertop | 0-123 |
| microwave **on** countertop | 0-123 |
| pot **on** countertop | 0-123 |
| teapot **on** countertop | 0-105 |
| board **on** countertop | 0-123 |
| spatula **in** pan | 13.8-56.7, 70.5-105 |
| adult **holding** box | 12.6-20, 38-55, 85.3-91.5 |
| adult **opening** box | 16.1-20 |
| adult **holding** pan | 20-38 |
| adult **holding** spatula | 20-38 |
| adult **stirring** pan | 23.8-25 |
| box **on** stove | 20-38, 53-91.5 |
| adult **holding** pan | 55-76.3 |
| adult **holding** spatula | 55-73.3 |
| adult **touching** stove | 73.3-74 |
| adult **holding** paper | 74.5-86.3, 96.7-98.1 |
| dustbin **on** floor | 96.7-99.1 |
| adult **holding** condiment | 103-107.2 |
| condiment **in** cabinet | 107.2-118.7 |
| adult **touching** condiment | 98.7-103, 111.3-118.7 |
| box **in** cabinet | 10.1-12.6 |
| adult **touching** box | 10.1-12.6, 78-80 |
| adult **holding** cabinet | 107.2-111.3 |
| box **in** fridge | 94.1-96.7 |
| adult **touching** fridge | 94.1-96.7 |


## Human labels against what V7 wrote

**Human relations: 21. Right: strict 2 of 21, lenient 4 of 21. V7 wrote 31 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **holding** cover | 1.2-3.8 | (adult **holding** box) | 12.6-20, 38-55, 85.3-91.5 | 0.00 | no | no | words: object 'cover' vs 'box' rejected by the judge |
| 2 | adult **holding** box | 4.4-7 | (adult **holding** box) | 12.6-20, 38-55, 85.3-91.5 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 3 | adult **opening** fridge | 5.8-6.8, 42.6-44 | (adult **touching** stove) | 73.3-74 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 4 | box **in** fridge | 6.8-7.8 | (box **in** cabinet) | 10.1-12.6 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 5 | adult **closing** fridge | 7.6-8, 47.8-48.2 | (adult **touching** stove) | 73.3-74 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 6 | adult **opening** cabinet | 8.2-8.8, 48.6-49.4 | (adult **holding** box) | 12.6-20, 38-55, 85.3-91.5 | 0.03 | no | no | time: overlap 0.03, needs 0.5 (words accepted) |
| 7 | adult **holding** box | 12.8-18.6, 40.4-47.8 | (adult **holding** box) | 12.6-20, 38-55, 85.3-91.5 | 0.43 | no | no | time: overlap 0.43, needs 0.5 (words accepted) |
| 8 | adult **holding** box | 50.2-94 | (adult **holding** box) | 12.6-20, 38-55, 85.3-91.5 | 0.17 | no | no | time: overlap 0.17, needs 0.5 (words accepted) |
| 9 | box **on** stove | 19.4-37.4 | (box **on** stove) | 20-38, 53-91.5 | 0.30 | no | no | time: overlap 0.30, needs 0.5 (words accepted) |
| 10 | adult **touching** spatula | 19.4-36.8 | adult **holding** spatula | 20-38 | 0.90 | no | yes | strict no: different words (predicate 'touching' vs 'holding'); lenient yes |
| 11 | adult **holding** pan | 19-37.2 | adult **holding** pan | 20-38 | 0.91 | yes | yes | - |
| 12 | vegetable **in** box | 21.6-36 | (condiment **in** cabinet) | 107.2-118.7 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 13 | box **in** fridge | 47.4-47.8 | (box **in** cabinet) | 10.1-12.6 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 14 | adult **touching** spatula | 55.2-73.4 | adult **holding** spatula | 55-73.3 | 0.98 | no | yes | strict no: different words (predicate 'touching' vs 'holding'); lenient yes |
| 15 | adult **holding** pan | 54.6-77.2 | adult **holding** pan | 55-76.3 | 0.94 | yes | yes | - |
| 16 | adult **cleaning** stove | 83.6-87 | (adult **touching** stove) | 73.3-74 | 0.00 | no | no | words: predicate 'cleaning' vs 'touching' rejected by the judge |
| 17 | adult **stepping on** dustbin | 99-100.2 | (adult **touching** box) | 10.1-12.6, 78-80 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 18 | adult **picking** bottle | 102.2-109.6 | (adult **holding** box) | 12.6-20, 38-55, 85.3-91.5 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 19 | adult **opening** drawer | 107.6-109 | (adult **holding** cabinet) | 107.2-111.3 | 0.34 | no | no | time: overlap 0.34, needs 0.5 (words accepted) |
| 20 | bottle **in** drawer | 109.2-121 | (box **in** cabinet) | 10.1-12.6 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 21 | adult **closing** drawer | 121-122.4 | (adult **touching** box) | 10.1-12.6, 78-80 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |

**Written by V7 but not in the human labels (27):** pan on stove (0-123); pan on stove (0-4.1, 11.3-55, 73.3-105); pan on stove (0-20, 38-105); spatula in pan (0-20, 38-105); condiment on countertop (0-103); towel hanging from oven (0-123); sink in countertop (0-123); microwave on countertop (0-123); pot on countertop (0-123); teapot on countertop (0-105); board on countertop (0-123); spatula in pan (13.8-56.7, 70.5-105); adult holding box (12.6-20, 38-55, 85.3-91.5); adult opening box (16.1-20); adult stirring pan (23.8-25); box on stove (20-38, 53-91.5); adult touching stove (73.3-74); adult holding paper (74.5-86.3, 96.7-98.1); dustbin on floor (96.7-99.1); adult holding condiment (103-107.2); condiment in cabinet (107.2-118.7); adult touching condiment (98.7-103, 111.3-118.7); box in cabinet (10.1-12.6); adult touching box (10.1-12.6, 78-80); adult holding cabinet (107.2-111.3); box in fridge (94.1-96.7); adult touching fridge (94.1-96.7)

# P11_23 (epic_kitchen, 62.8 s)

![Change map and looks for P11_23](v7_pilot_maps/P11_23.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 3 24 27 30 52 60
- weak peaks (s): 9 12 22 33 35 43
- quiet stretches: none
- scene cuts (s): none

### Step 2. The code prepares the start

- backbone frames (s): 0, 7.83, 15.65, 23.48, 31.3, 39.12, 46.95, 54.77, 62.6
- budget: 4 looks and 41 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (9):** 0, 7.8, 15.6, 23.4, 31.2, 39.2, 47, 54.8, 62.6 s  (reported back: 9; reply parsed: True)

**New entities:** E1 = adult (person in grey t-shirt and plaid shorts (first-person POV)); E2 = floor (beige kitchen and room floor); E3 = stove (silver electric stove on countertop); E4 = countertop (black speckled kitchen countertop); E5 = oven (silver oven under the stove); E6 = cloth (blue oven cloth hanging on oven handle); E7 = fridge (small white under-counter fridge); E8 = dustbin (round trash bin on floor); E9 = cabinet (white kitchen wall cabinet above sink); E10 = bowl (white ceramic bowl); E11 = sink (metal kitchen sink); E12 = spoon (silver metal spoon); E13 = bottle (plastic milk bottle with blue cap); E14 = beverage (white milk in bowl); E15 = chair (blue rolling office chair); E16 = table (white desk table); E17 = box (purple cereal box); E18 = grain (brown cereal flakes); E19 = pot (cooking pot with glass lid on stove); E20 = paper (green and white leaflet on table)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 standing on E2; E3 on E4; E6 hanging from E5; E8 on E2 | - | - |
| 7.8 | E1 E9 E10 E11 | E10 in E9 | E1 touching E10 | - |
| 15.6 | E1 E2 E3 E4 E10 E12 E13 | E1 standing on E2; E3 on E4; E10 on E4; E12 in E10 | E1 holding E13 | - |
| 23.4 | E1 E2 E3 E4 E7 E10 E12 E13 E14 | E1 standing on E2; E3 on E4; E10 on E4; E12 in E10; E14 in E10 | E1 holding E13; E1 closing E7 | - |
| 31.2 | E1 E2 E7 E8 E15 E16 | E1 standing on E2; E8 on E2; E15 on E2; E16 on E2 | - | - |
| 39.2 | E1 E2 E17 | - | E1 grabbing E17 | - |
| 47.0 | E1 E2 E3 E4 E5 E6 E17 E19 | E1 standing on E2; E3 on E4; E6 hanging from E5; E19 on E3 | E1 holding E17; E1 opening E17 | - |
| 54.8 | E1 E2 E3 E4 E8 E10 E14 E17 E18 | E1 standing on E2; E3 on E4; E8 on E2; E10 on E4; E14 in E10; E18 in E10 | E1 holding E17 | - |
| 62.6 | E1 E2 E7 E10 E12 E14 E15 E16 E17 E18 E20 | E1 sitting on E15; E10 on E16; E12 in E10; E14 in E10; E18 in E10; E17 on E2; E20 on E16 | - | - |

**Next move:** look: Check open actions: picking bowl from cabinet, holding/pouring milk and closing fridge, grabbing/opening/pouring cereal box, and sitting down at the table.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) standing on E2 (floor) | state | 0, 15.6, 23.4, 31.2; 47, 54.8 | 0-35.2 (start/end rough); 43.1-58.7 (start/end rough) |
| R2 | E3 (stove) on E4 (countertop) | state | 0, 15.6, 23.4, 47, 54.8 | 0-58.7 (start/end rough) |
| R3 | E6 (cloth) hanging from E5 (oven) | state | 0, 47 | 0-50.9 (start/end rough) |
| R4 | E8 (dustbin) on E2 (floor) | state | 0, 31.2, 54.8 | 0-58.7 (start/end rough) |
| R5 | E10 (bowl) in E9 (cabinet) | state | 7.8 | 3.9-11.7 (start/end rough) |
| R6 | E1 (adult) touching E10 (bowl) | action | 7.8 | 3.9-11.7 (seen once) |
| R7 | E10 (bowl) on E4 (countertop) | state | 15.6, 23.4, 54.8 | 11.7-58.7 (start/end rough) |
| R8 | E12 (spoon) in E10 (bowl) | state | 15.6, 23.4, 62.6 | 11.7-62.8 (start/end rough) |
| R9 | E1 (adult) holding E13 (bottle) | action | 15.6; 23.4 | 11.7-19.5 (seen once); 19.5-27.3 (seen once) |
| R10 | E14 (beverage) in E10 (bowl) | state | 23.4, 54.8, 62.6 | 19.5-62.8 (start/end rough) |
| R11 | E1 (adult) closing E7 (fridge) | action | 23.4 | 11.7-27.3 (seen once) |
| R12 | E15 (chair) on E2 (floor) | state | 31.2 | 27.3-46.9 (start/end rough) |
| R13 | E16 (table) on E2 (floor) | state | 31.2 | 27.3-46.9 (start/end rough) |
| R14 | E1 (adult) grabbing E17 (box) | action | 39.2 | 35.2-43.1 (seen once) |
| R15 | E19 (pot) on E3 (stove) | state | 47 | 43.1-50.9 (start/end rough) |
| R16 | E1 (adult) holding E17 (box) | action | 47; 54.8 | 43.1-54.8 (seen once); 47-58.7 (seen once) |
| R17 | E1 (adult) opening E17 (box) | action | 47 | 43.1-50.9 (seen once) |
| R18 | E18 (grain) in E10 (bowl) | state | 54.8, 62.6 | 50.9-62.8 (start/end rough) |
| R19 | E1 (adult) sitting on E15 (chair) | state | 62.6 | 46.9-62.8 (start/end rough) |
| R20 | E10 (bowl) on E16 (table) | state | 62.6 | 58.7-62.8 (start/end rough) |
| R21 | E17 (box) on E2 (floor) | state | 62.6 | 58.7-62.8 (start/end rough) |
| R22 | E20 (paper) on E16 (table) | state | 62.6 | 58.7-62.8 (start/end rough) |

**Still open:** R1 0-31.2 s (start/end rough); R1 47-54.8 s (start/end rough); R2 0-54.8 s (start/end rough); R3 0-47 s (start/end rough); R4 0-54.8 s (start/end rough); R5 7.8-7.8 s (start/end rough); R6 7.8-7.8 s (seen once); R7 15.6-54.8 s (start/end rough); R8 15.6-62.6 s (start/end rough); R9 15.6-15.6 s (seen once); R9 23.4-23.4 s (seen once); R10 23.4-62.6 s (start/end rough); R11 23.4-23.4 s (seen once); R12 31.2-31.2 s (start/end rough); R13 31.2-31.2 s (start/end rough); R14 39.2-39.2 s (seen once); R15 47-47 s (start/end rough); R16 47-47 s (seen once); R16 54.8-54.8 s (seen once); R17 47-47 s (seen once); R18 54.8-62.6 s (start/end rough); R19 62.6-62.6 s (start/end rough); R20 62.6-62.6 s (start/end rough); R21 62.6-62.6 s (start/end rough); R22 62.6-62.6 s (start/end rough)

**Budget after:** 3 look(s) and 32 frame(s) left

### Look 2 (look)

**Why this look:** Check open actions: picking bowl from cabinet, holding/pouring milk and closing fridge, grabbing/opening/pouring cereal box, and sitting down at the table.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 6-13 | 4 | When does E1 touch/pick E10 from E9? | 6.0-13.0 s, 4 frames |
| B | 14.5-26.5 | 5 | When does E1 hold E13, pour milk, and close E7? | 14.5-26.5 s, 5 frames |
| C | 38-49 | 5 | When does E1 grab, hold, and open E17? | 38.0-49.0 s, 5 frames |
| D | 51-58 | 4 | When does E1 pour cereal from E17 into E10? | 51.0-58.0 s, 4 frames |
| E | 58.5-62.6 | 4 | When does E1 sit on E15 and place E10 on E16? | 58.5-62.8 s, 4 frames |

**Frames shown (22):** 6, 8.4, 10.6, 13, 14.4, 17.6, 20.4, 23.6, 26.4, 38, 40.8, 43.6, 46.2, 49, 51, 53.4, 55.6, 58, 58.4, 59.8, 61.2, 62.6 s  (reported back: 22; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 6.0 | E1 E9 E11 | - | E1 opening E9 | - |
| 8.4 | E1 E9 E10 E11 | - | E1 holding E10 | - |
| 10.6 | E9 E11 | - | - | - |
| 13.0 | E1 E2 E3 E4 E7 E8 E10 E13 E16 | E1 standing on E2; E3 on E4; E7 on E2; E8 on E2; E13 on E4; E16 on E2 | E1 holding E10 | - |
| 14.4 | E1 E2 E3 E4 E6 E10 E12 E13 E19 | E1 standing on E2; E3 on E4; E19 on E3; E6 hanging from E5; E10 on E4; E12 in E10; E13 on E4 | - | - |
| 17.6 | E1 E2 E3 E4 E6 E7 E8 E10 E12 E13 E14 E19 | E1 standing on E2; E3 on E4; E19 on E3; E6 hanging from E5; E8 on E2; E10 on E4; E12 in E10; E14 in E10 | E1 holding E13 | - |
| 20.4 | E1 E2 E3 E4 E6 E7 E8 E10 E12 E13 E14 E19 | E1 standing on E2; E3 on E4; E19 on E3; E6 hanging from E5; E8 on E2; E10 on E4; E12 in E10; E14 in E10 | E1 holding E13 | - |
| 23.6 | E1 E2 E3 E4 E7 E10 E12 E13 E14 | E1 standing on E2; E3 on E4; E10 on E4; E12 in E10; E14 in E10 | E1 holding E13; E1 closing E7 | - |
| 26.4 | E1 E2 E7 E8 E15 E16 E17 | E1 standing on E2; E7 on E2; E8 on E2; E15 on E2; E16 on E2 | E1 holding E17; E1 opening E17 | - |
| 38.0 | E1 E2 | E1 standing on E2 | - | - |
| 40.8 | E1 E2 | - | - | - |
| 43.6 | E1 E2 E3 E4 E5 E6 E7 E8 E16 E17 | E1 standing on E2; E3 on E4; E6 hanging from E5; E7 on E2; E8 on E2; E16 on E2 | E1 holding E17 | - |
| 46.2 | E1 E2 E3 E4 E10 E14 E17 E19 | E1 standing on E2; E3 on E4; E19 on E3; E10 on E4; E14 in E10 | E1 holding E17; E1 opening E17 | - |
| 49.0 | E1 E2 E3 E4 E10 E14 E17 E19 | E1 standing on E2; E3 on E4; E19 on E3; E10 on E4; E14 in E10 | E1 holding E17; E1 opening E17 | - |
| 51.0 | E1 E2 E3 E4 E17 E19 | E1 standing on E2; E3 on E4; E19 on E3 | E1 holding E17; E1 opening E17 | - |
| 53.4 | E1 E2 E3 E4 E8 E10 E12 E14 E17 E18 | E1 standing on E2; E3 on E4; E8 on E2; E10 on E4; E12 in E10; E14 in E10 | E1 holding E17 | - |
| 55.6 | E1 E2 E3 E4 E8 E10 E14 E17 E18 | E1 standing on E2; E3 on E4; E8 on E2; E10 on E4; E14 in E10; E18 in E10 | E1 holding E17 | - |
| 58.0 | E1 E2 E3 E4 E6 E10 E12 E14 E17 E18 | E1 standing on E2; E3 on E4; E6 hanging from E5; E10 on E4; E12 in E10; E14 in E10; E18 in E10; E17 on E4 | E1 holding E10 | - |
| 58.4 | E1 E2 E3 E4 E6 E10 E12 E14 E17 E18 | E1 standing on E2; E3 on E4; E6 hanging from E5; E10 on E4; E12 in E10; E14 in E10; E18 in E10; E17 on E4 | E1 holding E10 | - |
| 59.8 | E1 E2 E10 E12 E14 E15 E16 E18 E20 | E1 standing on E2; E12 in E10; E14 in E10; E18 in E10; E15 on E2; E16 on E2; E20 on E16 | E1 holding E10 | - |
| 61.2 | E1 E10 E12 E14 E16 E18 E20 | E12 in E10; E14 in E10; E18 in E10; E20 on E16 | E1 holding E10 | - |
| 62.6 | E1 E2 E10 E12 E14 E15 E16 E17 E18 E20 | E1 sitting on E15; E15 on E2; E16 on E2; E10 on E16; E12 in E10; E14 in E10; E18 in E10; E17 on E2; E20 on E16 | - | - |

**Next move:** answer: All main actions and states have been bounded across the video.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) standing on E2 (floor) | state | 0, 13, 14.4, 15.6, 17.6, 20.4, 23.4, 23.6, 26.4, 31.2, 38; 43.6, 46.2, 47, 49, 51, 53.4, 54.8, 55.6, 58, 58.4, 59.8 | 0-38.6 (confirmed); 42.2-61.2 (start/end rough) |
| R2 | E3 (stove) on E4 (countertop) | state | 0, 13, 14.4, 15.6, 17.6, 20.4, 23.4, 23.6, 43.6, 46.2, 47, 49, 51, 53.4, 54.8, 55.6, 58, 58.4 | 0-59.1 (confirmed) |
| R3 | E6 (cloth) hanging from E5 (oven) | state | 0, 14.4, 17.6, 20.4, 43.6, 47, 58, 58.4 | 0-59.1 (confirmed) |
| R4 | E8 (dustbin) on E2 (floor) | state | 0, 13, 17.6, 20.4, 26.4, 31.2, 43.6, 53.4, 54.8, 55.6 | 0-56.8 (start/end rough) |
| R5 | E10 (bowl) in E9 (cabinet) | state | 7.8 | 6.9-8.1 (confirmed) |
| R6 | E1 (adult) touching E10 (bowl) | action | 7.8 | 6.9-8.1 (seen once) |
| R7 | E10 (bowl) on E4 (countertop) | state | 14.4, 15.6, 17.6, 20.4, 23.4, 23.6, 46.2, 49, 53.4, 54.8, 55.6, 58, 58.4 | 13.7-59.1 (confirmed) |
| R8 | E12 (spoon) in E10 (bowl) | state | 14.4, 15.6, 17.6, 20.4, 23.4, 23.6, 53.4, 58, 58.4, 59.8, 61.2, 62.6 | 13.7-62.8 (confirmed) |
| R9 | E1 (adult) holding E13 (bottle) | action | 15.6, 17.6, 20.4, 23.4, 23.6 | 15-25 (start/end rough) |
| R10 | E14 (beverage) in E10 (bowl) | state | 17.6, 20.4, 23.4, 23.6, 46.2, 49, 53.4, 54.8, 55.6, 58, 58.4, 59.8, 61.2, 62.6 | 16.6-62.8 (start/end rough) |
| R11 | E1 (adult) closing E7 (fridge) | action | 23.4, 23.6 | 21.9-25 (start/end rough) |
| R12 | E15 (chair) on E2 (floor) | state | 26.4, 31.2, 59.8, 62.6 | 25-62.8 (start/end rough) |
| R13 | E16 (table) on E2 (floor) | state | 13, 26.4, 31.2, 43.6, 59.8, 62.6 | 11.8-62.8 (start/end rough) |
| R14 | E1 (adult) grabbing E17 (box) | action | 39.2 | 32.8-41.4 (seen once) |
| R15 | E19 (pot) on E3 (stove) | state | 14.4, 17.6, 20.4, 46.2, 47, 49, 51 | 13.7-52.2 (start/end rough) |
| R16 | E1 (adult) holding E17 (box) | action | 26.4; 43.6, 46.2, 47, 49, 51, 53.4, 54.8, 55.6 | 25-32.8 (seen once); 41.4-56.8 (start/end rough) |
| R17 | E1 (adult) opening E17 (box) | action | 26.4; 46.2, 47, 49, 51 | 25-32.8 (seen once); 44.9-52.2 (start/end rough) |
| R18 | E18 (grain) in E10 (bowl) | state | 54.8, 55.6, 58, 58.4, 59.8, 61.2, 62.6 | 54.1-62.8 (confirmed) |
| R19 | E1 (adult) sitting on E15 (chair) | state | 62.6 | 61.2-62.8 (start/end rough) |
| R20 | E10 (bowl) on E16 (table) | state | 62.6 | 61.9-62.8 (confirmed) |
| R21 | E17 (box) on E2 (floor) | state | 62.6 | 60.5-62.8 (start/end rough) |
| R22 | E20 (paper) on E16 (table) | state | 59.8, 61.2, 62.6 | 59.1-62.8 (confirmed) |
| R23 | E1 (adult) opening E9 (cabinet) | action | 6 | 3-6.9 (seen once) |
| R24 | E1 (adult) holding E10 (bowl) | action | 8.4; 13; 58, 58.4, 59.8, 61.2 | 8.1-11.4 (seen once); 10.4-13.7 (seen once); 56.8-61.9 (start/end rough) |
| R25 | E7 (fridge) on E2 (floor) | state | 13; 26.4; 43.6 | 6.5-15.3 (start/end rough); 25-28.8 (start/end rough); 37.4-44.9 (start/end rough) |
| R26 | E13 (bottle) on E4 (countertop) | state | 13, 14.4 | 11.8-15 (start/end rough) |
| R27 | E17 (box) on E4 (countertop) | state | 58, 58.4 | 56.8-59.1 (start/end rough) |

**Still open:** R1 43.6-59.8 s (start/end rough); R4 0-55.6 s (start/end rough); R6 7.8-7.8 s (seen once); R9 15.6-23.6 s (start/end rough); R10 17.6-62.6 s (start/end rough); R11 23.4-23.6 s (start/end rough); R12 26.4-62.6 s (start/end rough); R13 13-62.6 s (start/end rough); R14 39.2-39.2 s (seen once); R15 14.4-51 s (start/end rough); R16 26.4-26.4 s (seen once); R16 43.6-55.6 s (start/end rough); R17 26.4-26.4 s (seen once); R17 46.2-51 s (start/end rough); R19 62.6-62.6 s (start/end rough); R21 62.6-62.6 s (start/end rough); R23 6-6 s (seen once); R24 8.4-8.4 s (seen once); R24 13-13 s (seen once); R24 58-61.2 s (start/end rough); R25 13-13 s (start/end rough); R25 26.4-26.4 s (start/end rough); R25 43.6-43.6 s (start/end rough); R26 13-14.4 s (start/end rough); R27 58-58.4 s (start/end rough)

**Budget after:** 2 look(s) and 10 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| adult **standing on** floor | 0-38.6, 42.2-61.2 |
| stove **on** countertop | 0-59.1 |
| cloth **hanging from** oven | 0-59.1 |
| dustbin **on** floor | 0-56.8 |
| bowl **in** cabinet | 6.9-8.1 |
| adult **touching** bowl | 6.9-8.1 |
| bowl **on** countertop | 13.7-59.1 |
| spoon **in** bowl | 13.7-62.8 |
| adult **holding** bottle | 15-25 |
| beverage **in** bowl | 16.6-62.8 |
| adult **closing** fridge | 21.9-25 |
| chair **on** floor | 25-62.8 |
| table **on** floor | 11.8-62.8 |
| adult **grabbing** box | 32.8-41.4 |
| pot **on** stove | 13.7-52.2 |
| adult **holding** box | 25-32.8, 41.4-56.8 |
| adult **opening** box | 25-32.8, 44.9-52.2 |
| grain **in** bowl | 54.1-62.8 |
| adult **sitting on** chair | 61.2-62.8 |
| bowl **on** table | 61.9-62.8 |
| box **on** floor | 60.5-62.8 |
| paper **on** table | 59.1-62.8 |
| adult **opening** cabinet | 3-6.9 |
| adult **holding** bowl | 8.1-13.7, 56.8-61.9 |
| fridge **on** floor | 6.5-15.3, 25-28.8, 37.4-44.9 |
| bottle **on** countertop | 11.8-15 |
| box **on** countertop | 56.8-59.1 |


## Human labels against what V7 wrote

**Human relations: 9. Right: strict 2 of 9, lenient 2 of 9. V7 wrote 27 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **opening** fridge | 0.6-1.6, 23-23.8 | (adult **opening** cabinet) | 3-6.9 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 2 | adult **holding** bottle | 2.6-3.8, 14.6-24.2 | adult **holding** bottle | 15-25 | 0.79 | yes | yes | - |
| 3 | adult **opening** cabinet | 5.6-6.4 | (adult **opening** cabinet) | 3-6.9 | 0.21 | no | no | time: overlap 0.21, needs 0.5 (words accepted) |
| 4 | adult **closing** cabinet | 8.6-9.4 | (adult **closing** fridge) | 21.9-25 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 5 | adult **holding** bowl | 12.2-14.6 | (adult **holding** bowl) | 8.1-13.7, 56.8-61.9 | 0.13 | no | no | time: overlap 0.13, needs 0.5 (words accepted) |
| 6 | adult **holding** spoon | 13.4-14.4 | (adult **holding** bowl) | 8.1-13.7, 56.8-61.9 | 0.03 | no | no | words: object 'spoon' vs 'bowl' rejected by the judge |
| 7 | adult **holding** box | 25.2-27.8 | (adult **holding** box) | 25-32.8, 41.4-56.8 | 0.11 | no | no | time: overlap 0.11, needs 0.5 (words accepted) |
| 8 | adult **holding** box | 39-58.4 | adult **holding** box | 25-32.8, 41.4-56.8 | 0.57 | yes | yes | - |
| 9 | adult **holding** bowl | 58.4-61.2 | (adult **holding** bowl) | 8.1-13.7, 56.8-61.9 | 0.26 | no | no | time: overlap 0.26, needs 0.5 (words accepted) |

**Written by V7 but not in the human labels (25):** adult standing on floor (0-38.6, 42.2-61.2); stove on countertop (0-59.1); cloth hanging from oven (0-59.1); dustbin on floor (0-56.8); bowl in cabinet (6.9-8.1); adult touching bowl (6.9-8.1); bowl on countertop (13.7-59.1); spoon in bowl (13.7-62.8); beverage in bowl (16.6-62.8); adult closing fridge (21.9-25); chair on floor (25-62.8); table on floor (11.8-62.8); adult grabbing box (32.8-41.4); pot on stove (13.7-52.2); adult opening box (25-32.8, 44.9-52.2); grain in bowl (54.1-62.8); adult sitting on chair (61.2-62.8); bowl on table (61.9-62.8); box on floor (60.5-62.8); paper on table (59.1-62.8); adult opening cabinet (3-6.9); adult holding bowl (8.1-13.7, 56.8-61.9); fridge on floor (6.5-15.3, 25-28.8, 37.4-44.9); bottle on countertop (11.8-15); box on countertop (56.8-59.1)

# P18_12 (epic_kitchen, 208.0 s)

![Change map and looks for P18_12](v7_pilot_maps/P18_12.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 3 73 83 97 127 132 139 152 158 161 185 191 194 201
- weak peaks (s): 44 105 147 206
- quiet stretches: 25-42 s, 59-67 s, 86-94 s, 168-181 s
- scene cuts (s): 3 4 83 85 97 98 132 140 147 152 153 159 162 185 186 192 194 195 202 206

### Step 2. The code prepares the start

- backbone frames (s): 0, 13.85, 27.71, 41.56, 55.41, 69.27, 83.12, 96.97, 110.83, 124.68, 138.53, 152.39, 166.24, 180.09, 193.95, 207.8
- budget: 4 looks and 72 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (16):** 0, 13.8, 27.8, 41.6, 55.4, 69.2, 83.2, 97, 110.8, 124.6, 138.6, 152.4, 166.2, 180, 194, 207.8 s  (reported back: 16; reply parsed: True)

**New entities:** E1 = adult (person whose hands and arms are visible); E2 = sink (stainless steel kitchen sink); E3 = countertop (dark granite kitchen countertop); E4 = bowl (yellow plastic bowl); E5 = plate (white ceramic plate); E6 = knife (metal knife with black handle); E7 = fork (metal fork); E8 = sponge (green kitchen sponge); E9 = bottle (clear and green dish soap bottle); E10 = rack (wire dish rack on patterned mat); E11 = faucet (silver kitchen faucet); E12 = fridge (white refrigerator); E13 = floor (wooden and tiled kitchen floor); E14 = cabinet (white kitchen cabinet under countertop); E15 = others (metal sink drain strainer); E16 = glass (clear drinking glass); E17 = stove (white kitchen stove); E18 = teapot (black kettle on stove); E19 = towel (striped kitchen towel)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E12 E13 E14 | E2 in E3; E12 next to E14; E14 on E13; E12 on E13 | E1 holding E4 | - |
| 13.8 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E2; E5 in E2; E6 on E5; E8 on E2; E9 on E3; E10 on E3; E16 in E10 | E1 holding E6; E1 cleaning E5 | - |
| 27.8 | E1 E2 E3 E4 E5 E6 E7 E9 E10 E11 E16 | E2 in E3; E5 in E2; E6 on E5; E7 on E5; E9 on E3; E10 on E3; E16 in E10 | E1 holding E4; E1 cleaning E4 | - |
| 41.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E5 in E2; E6 on E5; E7 on E5; E9 on E3; E10 on E3; E16 in E10 | E1 holding E4; E1 holding E8; E1 cleaning E4 | - |
| 55.4 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E5 in E2; E6 on E5; E8 on E2; E9 on E3; E10 on E3; E16 in E10 | E1 holding E4; E1 cleaning E4 | - |
| 69.2 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E5 in E2; E6 on E5; E8 on E2; E9 on E3; E10 on E3; E16 in E10 | E1 holding E4; E1 cleaning E4 | - |
| 83.2 | E1 E2 E3 E4 E5 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E2; E7 on E5; E9 on E3; E10 on E3; E16 in E10 | E1 holding E8; E1 cleaning E5 | - |
| 97.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E2; E6 in E10; E8 on E2; E9 on E3; E10 on E3; E16 in E10 | E1 touching E5 | - |
| 110.8 | E1 E2 E3 E4 E5 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E9 on E3; E10 on E3; E16 in E10 | E1 holding E5; E1 holding E8; E1 cleaning E5 | - |
| 124.6 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E6 in E10; E8 on E2; E9 on E3; E10 on E3; E16 in E10 | E1 holding E5; E1 cleaning E5 | - |
| 138.6 | E1 E2 E3 E8 E15 | E2 in E3; E8 on E2 | E1 holding E15 | - |
| 152.4 | E1 E2 E3 E13 E14 E15 | E2 in E3; E14 on E13 | E1 holding E15; E1 opening E14 | - |
| 166.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E7 in E10; E8 on E2; E10 on E3; E16 in E10 | E1 holding E9 | - |
| 180.0 | E1 E2 E3 E4 E5 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E10; E8 on E2; E9 on E3; E10 on E3; E16 in E10 | E1 cleaning E1 | - |
| 194.0 | E1 E2 E3 E4 E5 E6 E10 E16 E17 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E10 on E3; E16 in E10 | - | - |
| 207.8 | E2 E3 E4 E5 E6 E10 E13 E14 E16 E17 E18 E19 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E10 on E3; E14 on E13; E16 in E10; E18 on E17; E19 hanging from E17 | - | - |

**Next move:** look: Check transitions around strong peaks where dishes are swapped, strainer is handled, cabinet is opened, and soap/handwashing happens.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E2 (sink) in E3 (countertop) | state | 0, 13.8, 27.8, 41.6, 55.4, 69.2, 83.2, 97, 110.8, 124.6, 138.6, 152.4, 166.2, 180, 194, 207.8 | 0-208 (confirmed) |
| R2 | E12 (fridge) next to E14 (cabinet) | state | 0 | 0-6.9 (start/end rough) |
| R3 | E14 (cabinet) on E13 (floor) | state | 0, 152.4, 207.8 | 0-208 (confirmed) |
| R4 | E12 (fridge) on E13 (floor) | state | 0 | 0-6.9 (start/end rough) |
| R5 | E1 (adult) holding E4 (bowl) | action | 0; 27.8; 41.6; 55.4; 69.2 | 0-6.9 (seen once); 20.8-55.5 (seen once); 27.7-62.4 (seen once); 34.6-69.3 (seen once); 41.5-76.2 (seen once) |
| R6 | E4 (bowl) in E2 (sink) | state | 13.8 | 6.9-20.8 (start/end rough) |
| R7 | E5 (plate) in E2 (sink) | state | 13.8, 27.8, 41.6, 55.4, 69.2, 83.2, 97 | 6.9-103.9 (start/end rough) |
| R8 | E6 (knife) on E5 (plate) | state | 13.8, 27.8, 41.6, 55.4, 69.2 | 6.9-83.1 (start/end rough) |
| R9 | E8 (sponge) on E2 (sink) | state | 13.8; 55.4, 69.2; 97; 124.6, 138.6, 166.2, 180 | 6.9-27.7 (start/end rough); 48.5-76.2 (start/end rough); 90.1-103.9 (start/end rough); 117.7-187 (start/end rough) |
| R10 | E9 (bottle) on E3 (countertop) | state | 13.8, 27.8, 41.6, 55.4, 69.2, 83.2, 97, 110.8, 124.6; 180 | 6.9-145.4 (start/end rough); 173.1-187 (start/end rough) |
| R11 | E10 (rack) on E3 (countertop) | state | 13.8, 27.8, 41.6, 55.4, 69.2, 83.2, 97, 110.8, 124.6, 166.2, 180, 194, 207.8 | 6.9-208 (start/end rough) |
| R12 | E16 (glass) in E10 (rack) | state | 13.8, 27.8, 41.6, 55.4, 69.2, 83.2, 97, 110.8, 124.6, 166.2, 180, 194, 207.8 | 6.9-208 (start/end rough) |
| R13 | E1 (adult) holding E6 (knife) | action | 13.8 | 6.9-20.8 (seen once) |
| R14 | E1 (adult) cleaning E5 (plate) | action | 13.8; 83.2; 110.8; 124.6 | 6.9-20.8 (seen once); 76.2-90.1 (seen once); 103.9-138.5 (seen once); 110.8-145.4 (seen once) |
| R15 | E7 (fork) on E5 (plate) | state | 27.8, 41.6, 83.2 | 20.8-124.7 (start/end rough) |
| R16 | E1 (adult) cleaning E4 (bowl) | action | 27.8; 41.6; 55.4; 69.2 | 20.8-55.5 (seen once); 27.7-62.4 (seen once); 34.6-69.3 (seen once); 41.5-76.2 (seen once) |
| R17 | E1 (adult) holding E8 (sponge) | action | 41.6; 83.2; 110.8 | 27.7-48.5 (seen once); 76.2-90.1 (seen once); 103.9-117.7 (seen once) |
| R18 | E4 (bowl) in E10 (rack) | state | 83.2, 97, 110.8, 124.6, 166.2, 180, 194, 207.8 | 76.2-208 (start/end rough) |
| R19 | E6 (knife) in E10 (rack) | state | 97, 124.6, 166.2, 194, 207.8 | 83.1-208 (start/end rough) |
| R20 | E1 (adult) touching E5 (plate) | action | 97 | 90.1-103.9 (seen once) |
| R21 | E1 (adult) holding E5 (plate) | action | 110.8; 124.6 | 103.9-138.5 (seen once); 110.8-145.4 (seen once) |
| R22 | E1 (adult) holding E15 (others) | action | 138.6; 152.4 | 131.6-145.5 (seen once); 145.5-159.3 (seen once) |
| R23 | E1 (adult) opening E14 (cabinet) | action | 152.4 | 76.2-159.3 (seen once) |
| R24 | E5 (plate) in E10 (rack) | state | 166.2, 180, 194, 207.8 | 145.4-208 (start/end rough) |
| R25 | E7 (fork) in E10 (rack) | state | 166.2 | 124.7-173.1 (start/end rough) |
| R26 | E1 (adult) holding E9 (bottle) | action | 166.2 | 145.4-173.1 (seen once) |
| R27 | E1 (adult) cleaning E1 (adult) | action | 180 | 173.1-187 (seen once) |
| R28 | E18 (teapot) on E17 (stove) | state | 207.8 | 200.9-208 (start/end rough) |
| R29 | E19 (towel) hanging from E17 (stove) | state | 207.8 | 200.9-208 (start/end rough) |

**Still open:** R2 0-0 s (start/end rough); R4 0-0 s (start/end rough); R5 0-0 s (seen once); R5 27.8-27.8 s (seen once); R5 41.6-41.6 s (seen once); R5 55.4-55.4 s (seen once); R5 69.2-69.2 s (seen once); R6 13.8-13.8 s (start/end rough); R7 13.8-97 s (start/end rough); R8 13.8-69.2 s (start/end rough); R9 13.8-13.8 s (start/end rough); R9 55.4-69.2 s (start/end rough); R9 97-97 s (start/end rough); R9 124.6-180 s (start/end rough); R10 13.8-124.6 s (start/end rough); R10 180-180 s (start/end rough); R11 13.8-207.8 s (start/end rough); R12 13.8-207.8 s (start/end rough); R13 13.8-13.8 s (seen once); R14 13.8-13.8 s (seen once); R14 83.2-83.2 s (seen once); R14 110.8-110.8 s (seen once); R14 124.6-124.6 s (seen once); R15 27.8-83.2 s (start/end rough); R16 27.8-27.8 s (seen once); R16 41.6-41.6 s (seen once); R16 55.4-55.4 s (seen once); R16 69.2-69.2 s (seen once); R17 41.6-41.6 s (seen once); R17 83.2-83.2 s (seen once); R17 110.8-110.8 s (seen once); R18 83.2-207.8 s (start/end rough); R19 97-207.8 s (start/end rough); R20 97-97 s (seen once); R21 110.8-110.8 s (seen once); R21 124.6-124.6 s (seen once); R22 138.6-138.6 s (seen once); R22 152.4-152.4 s (seen once); R23 152.4-152.4 s (seen once); R24 166.2-207.8 s (start/end rough); R25 166.2-166.2 s (start/end rough); R26 166.2-166.2 s (seen once); R27 180-180 s (seen once); R28 207.8-207.8 s (start/end rough); R29 207.8-207.8 s (start/end rough)

**Budget after:** 3 look(s) and 56 frame(s) left

### Look 2 (look)

**Why this look:** Check transitions around strong peaks where dishes are swapped, strainer is handled, cabinet is opened, and soap/handwashing happens.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 13-22 | 5 | When does E1 stop holding E6 and start holding/cleaning E4? | 13.0-22.0 s, 5 frames |
| B | 70-80 | 5 | When does E1 put E4 in E10 and start cleaning E5? | 70.0-80.0 s, 5 frames |
| C | 125-139 | 6 | When does E1 finish cleaning E5 and pick up E15? | 125.0-139.0 s, 6 frames |
| D | 152-167 | 6 | When does E1 stop holding E15, close E14, and pick up E9? | 152.0-167.0 s, 6 frames |
| E | 178-186 | 4 | When does E1 stop washing hands? | 178.0-186.0 s, 4 frames |

**Frames shown (26):** 13, 15.2, 17.6, 19.8, 22, 70, 72.4, 75, 77.6, 80, 125, 127.8, 130.6, 133.4, 136.2, 139, 152, 155, 158, 161, 164, 167, 178, 180.6, 183.4, 186 s  (reported back: 26; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 13.0 | E1 E2 E3 E4 E5 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E2; E5 in E2; E7 on E5; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E4 | - |
| 15.2 | E1 E2 E3 E4 E5 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E2; E5 in E2; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E5; E1 holding E7 | - |
| 17.6 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E2; E5 in E2; E6 on E5; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E5; E1 holding E6 | - |
| 19.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E2; E5 in E2; E6 on E5; E7 on E5; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 touching E11; E1 touching E8 | - |
| 22.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E2; E5 in E2; E6 on E5; E7 on E5; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 touching E11; E1 holding E8 | - |
| 70.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E2; E5 in E2; E6 on E5; E7 on E5; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E4; E1 cleaning E4 | - |
| 72.4 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E14 E16 | E2 in E3; E5 in E2; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E4 | E6 on E5; E7 on E5 |
| 75.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E2; E6 on E5; E7 on E5; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 touching E5; E1 holding E6 | - |
| 77.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E2; E7 on E5; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E6; E1 holding E8; E1 cleaning E6 | - |
| 80.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E2; E7 on E5; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E6; E1 holding E8; E1 cleaning E7 | - |
| 125.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E6 in E10; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E5; E1 cleaning E5 | - |
| 127.8 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E15 E16 | E2 in E3; E4 in E10; E5 in E2; E6 in E10; E8 on E2; E9 on E3; E10 on E3; E15 in E2; E16 in E10; E11 on E2 | E1 holding E5; E1 touching E15 | - |
| 130.6 | E1 E2 E3 E4 E5 E6 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E5; E1 touching E4 | - |
| 133.4 | E1 E2 E3 E4 E8 E9 E10 E11 E13 E14 E15 E16 | E2 in E3; E4 in E10; E8 on E2; E9 on E3; E10 on E3; E14 on E13; E15 in E2; E16 in E10; E11 on E2 | E1 opening E14; E1 touching E15 | - |
| 136.2 | E1 E2 E3 E4 E5 E8 E9 E10 E11 E15 E16 | E2 in E3; E4 in E10; E5 in E10; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 holding E15 | - |
| 139.0 | E1 E2 E3 E8 E9 E10 E11 E13 E14 E15 | E2 in E3; E8 on E2; E9 on E3; E10 on E3; E14 on E13; E11 on E2 | E1 holding E15; E1 touching E14 | - |
| 152.0 | E1 E2 E3 E13 E14 E15 | E2 in E3; E14 on E13 | E1 holding E15 | - |
| 155.0 | E1 E2 E3 E4 E8 E9 E10 E11 E15 E16 | E2 in E3; E4 in E10; E8 on E2; E9 on E3; E10 on E3; E15 in E2; E16 in E10; E11 on E2 | E1 touching E15 | - |
| 158.0 | E1 E2 E3 E10 E13 E14 | E2 in E3; E10 on E3; E14 on E13 | E1 closing E14 | - |
| 161.0 | E1 E2 E3 E13 E14 | E2 in E3; E14 on E13 | E1 closing E14 | - |
| 164.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 touching E9 | - |
| 167.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E8 on E2; E10 on E3; E16 in E10; E11 on E2 | E1 holding E9 | - |
| 178.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 cleaning E1 | - |
| 180.6 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | E1 cleaning E1 | - |
| 183.4 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E8 on E2; E9 on E3; E10 on E3; E16 in E10; E11 on E2 | - | - |
| 186.0 | E1 E3 E13 E14 E17 E18 E19 | E14 on E13; E18 on E17; E19 hanging from E17 | E1 touching E19 | - |

**Accepted without looking again:** R2: Static state E12 next to E14.; R4: Static state E12 on E13.

**Next move:** look: Check remaining strong peaks at 83, 97, 191, 194, and 201 s.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E2 (sink) in E3 (countertop) | state | 0, 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 83.2, 97, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 138.6, 139, 152, 152.4, 155, 158, 161, 164, 166.2, 167, 178, 180, 180.6, 183.4, 194, 207.8 | 0-208 (confirmed) |
| R2 | E12 (fridge) next to E14 (cabinet) | state | 0 | 0-6.5 (start/end rough) ACCEPTED: Static state E12 next to E14. |
| R3 | E14 (cabinet) on E13 (floor) | state | 0, 133.4, 139, 152, 152.4, 158, 161, 186, 207.8 | 0-208 (confirmed) |
| R4 | E12 (fridge) on E13 (floor) | state | 0 | 0-6.5 (start/end rough) ACCEPTED: Static state E12 on E13. |
| R5 | E1 (adult) holding E4 (bowl) | action | 0; 13; 27.8; 41.6; 55.4; 69.2, 70, 72.4 | 0-6.9 (seen once); 6.5-13.4 (seen once); 24.9-51.4 (seen once); 31.8-58.3 (seen once); 38.7-65.2 (seen once); 45.6-73.7 (start/end rough) |
| R6 | E4 (bowl) in E2 (sink) | state | 13, 13.8, 15.2, 17.6, 19.8, 22; 70 | 6.5-24.9 (start/end rough); 69.6-71.2 (start/end rough) |
| R7 | E5 (plate) in E2 (sink) | state | 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 83.2, 97; 127.8 | 6.5-103.9 (start/end rough); 126.4-129.2 (start/end rough) |
| R8 | E6 (knife) on E5 (plate) | state | 13.8, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 75 | 13.4-76.3 (start/end rough) |
| R9 | E8 (sponge) on E2 (sink) | state | 13, 13.8, 15.2, 17.6, 19.8; 55.4, 69.2, 70, 72.4, 75; 97; 124.6, 125, 127.8, 133.4, 136.2, 138.6, 139, 155, 164, 166.2, 167, 178, 180, 180.6, 183.4 | 6.5-20.9 (start/end rough); 48.5-76.3 (start/end rough); 90.1-103.9 (start/end rough); 117.7-184.7 (start/end rough) |
| R10 | E9 (bottle) on E3 (countertop) | state | 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 83.2, 97, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 139, 155, 164; 178, 180, 180.6, 183.4 | 6.5-165.1 (start/end rough); 172.5-184.7 (start/end rough) |
| R11 | E10 (rack) on E3 (countertop) | state | 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 83.2, 97, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 139, 155, 158, 164, 166.2, 167, 178, 180, 180.6, 183.4, 194, 207.8 | 6.5-208 (start/end rough) |
| R12 | E16 (glass) in E10 (rack) | state | 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 83.2, 97, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 155, 164, 166.2, 167, 178, 180, 180.6, 183.4, 194, 207.8 | 6.5-208 (start/end rough) |
| R13 | E1 (adult) holding E6 (knife) | action | 13.8; 17.6; 75, 77.6, 80 | 13.4-16.8 (seen once); 16.4-18.7 (seen once); 73.7-88.5 (start/end rough) |
| R14 | E1 (adult) cleaning E5 (plate) | action | 13.8; 83.2; 110.8; 124.6, 125 | 13.4-14.5 (seen once); 81.6-90.1 (seen once); 103.9-119.3 (seen once); 110.8-126.4 (start/end rough) |
| R15 | E7 (fork) on E5 (plate) | state | 13; 19.8, 22, 27.8, 41.6, 70, 75, 77.6, 80, 83.2 | 6.5-14.1 (start/end rough); 17.5-124.7 (start/end rough) |
| R16 | E1 (adult) cleaning E4 (bowl) | action | 27.8; 41.6; 55.4; 69.2, 70 | 24.9-50.1 (seen once); 31.8-57 (seen once); 38.7-63.9 (seen once); 45.6-71.2 (start/end rough) |
| R17 | E1 (adult) holding E8 (sponge) | action | 22; 41.6; 77.6, 80; 83.2; 110.8 | 20.9-38.7 (seen once); 30.7-48.5 (seen once); 76.3-88.5 (start/end rough); 79.1-90.1 (seen once); 103.9-117.7 (seen once) |
| R18 | E4 (bowl) in E10 (rack) | state | 75, 77.6, 80, 83.2, 97, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 155, 164, 166.2, 167, 178, 180, 180.6, 183.4, 194, 207.8 | 73.7-208 (start/end rough) |
| R19 | E6 (knife) in E10 (rack) | state | 97, 124.6, 125, 127.8, 130.6, 164, 166.2, 167, 178, 180.6, 183.4, 194, 207.8 | 88.5-208 (start/end rough) |
| R20 | E1 (adult) touching E5 (plate) | action | 75; 97 | 73.7-76.3 (seen once); 90.1-103.9 (seen once) |
| R21 | E1 (adult) holding E5 (plate) | action | 15.2, 17.6; 110.8; 124.6, 125, 127.8, 130.6 | 14.5-18.7 (start/end rough); 103.9-123.5 (seen once); 110.8-133.4 (start/end rough) |
| R22 | E1 (adult) holding E15 (others) | action | 136.2, 138.6, 139; 152, 152.4 | 134.8-147 (start/end rough); 142.7-153.7 (start/end rough) |
| R23 | E1 (adult) opening E14 (cabinet) | action | 133.4; 152.4 | 102.9-136.2 (seen once); 152.2-155.2 (seen once) |
| R24 | E5 (plate) in E10 (rack) | state | 130.6, 136.2, 164, 166.2, 167, 178, 180, 180.6, 183.4, 194, 207.8 | 129.2-208 (start/end rough) |
| R25 | E7 (fork) in E10 (rack) | state | 166.2 | 124.7-166.6 (start/end rough) |
| R26 | E1 (adult) holding E9 (bottle) | action | 166.2, 167 | 165.1-172.5 (start/end rough) |
| R27 | E1 (adult) cleaning E1 (adult) | action | 178, 180, 180.6 | 172.5-182 (start/end rough) |
| R28 | E18 (teapot) on E17 (stove) | state | 186, 207.8 | 184.7-208 (start/end rough) |
| R29 | E19 (towel) hanging from E17 (stove) | state | 186, 207.8 | 184.7-208 (start/end rough) |
| R30 | E11 (faucet) on E2 (sink) | state | 13; 15.2, 17.6, 19.8, 22; 70, 72.4, 75, 77.6, 80; 125, 127.8, 130.6, 133.4, 136.2, 139, 155, 164; 167, 178; 180.6, 183.4 | 6.5-13.4 (start/end rough); 14.5-24.9 (start/end rough); 69.6-81.6 (start/end rough); 124.8-165.1 (start/end rough); 166.6-179 (confirmed); 180.3-184.7 (start/end rough) |
| R31 | E1 (adult) holding E7 (fork) | action | 15.2 | 14.1-17.5 (seen once) |
| R32 | E1 (adult) touching E11 (faucet) | action | 19.8, 22 | 18.7-24.9 (start/end rough) |
| R33 | E1 (adult) touching E8 (sponge) | action | 19.8 | 18.7-20.9 (seen once) |
| R34 | E1 (adult) cleaning E6 (knife) | action | 77.6 | 76.3-78.8 (seen once) |
| R35 | E1 (adult) cleaning E7 (fork) | action | 80 | 78.8-81.6 (seen once) |
| R36 | E15 (others) in E2 (sink) | state | 127.8, 133.4; 155 | 126.4-134.8 (start/end rough); 153.7-156.5 (start/end rough) |
| R37 | E1 (adult) touching E15 (others) | action | 127.8; 133.4; 155 | 126.4-132 (seen once); 132-134.8 (seen once); 153.7-156.5 (seen once) |
| R38 | E1 (adult) touching E4 (bowl) | action | 130.6 | 129.2-132 (seen once) |
| R39 | E1 (adult) touching E14 (cabinet) | action | 139 | 136.2-145.5 (seen once) |
| R40 | E1 (adult) closing E14 (cabinet) | action | 158, 161 | 155.2-173.5 (start/end rough) |
| R41 | E1 (adult) touching E9 (bottle) | action | 164 | 159.5-165.1 (seen once) |
| R42 | E1 (adult) touching E19 (towel) | action | 186 | 184.7-190 (seen once) |

**Still open:** R5 0-0 s (seen once); R5 13-13 s (seen once); R5 27.8-27.8 s (seen once); R5 41.6-41.6 s (seen once); R5 55.4-55.4 s (seen once); R5 69.2-72.4 s (start/end rough); R6 13-22 s (start/end rough); R6 70-70 s (start/end rough); R7 13-97 s (start/end rough); R7 127.8-127.8 s (start/end rough); R8 13.8-75 s (start/end rough); R9 13-19.8 s (start/end rough); R9 55.4-75 s (start/end rough); R9 97-97 s (start/end rough); R9 124.6-183.4 s (start/end rough); R10 13-164 s (start/end rough); R10 178-183.4 s (start/end rough); R11 13-207.8 s (start/end rough); R12 13-207.8 s (start/end rough); R13 13.8-13.8 s (seen once); R13 17.6-17.6 s (seen once); R13 75-80 s (start/end rough); R14 13.8-13.8 s (seen once); R14 83.2-83.2 s (seen once); R14 110.8-110.8 s (seen once); R14 124.6-125 s (start/end rough); R15 13-13 s (start/end rough); R15 19.8-83.2 s (start/end rough); R16 27.8-27.8 s (seen once); R16 41.6-41.6 s (seen once); R16 55.4-55.4 s (seen once); R16 69.2-70 s (start/end rough); R17 22-22 s (seen once); R17 41.6-41.6 s (seen once); R17 77.6-80 s (start/end rough); R17 83.2-83.2 s (seen once); R17 110.8-110.8 s (seen once); R18 75-207.8 s (start/end rough); R19 97-207.8 s (start/end rough); R20 75-75 s (seen once); R20 97-97 s (seen once); R21 15.2-17.6 s (start/end rough); R21 110.8-110.8 s (seen once); R21 124.6-130.6 s (start/end rough); R22 136.2-139 s (start/end rough); R22 152-152.4 s (start/end rough); R23 133.4-133.4 s (seen once); R23 152.4-152.4 s (seen once); R24 130.6-207.8 s (start/end rough); R25 166.2-166.2 s (start/end rough); R26 166.2-167 s (start/end rough); R27 178-180.6 s (start/end rough); R28 186-207.8 s (start/end rough); R29 186-207.8 s (start/end rough); R30 13-13 s (start/end rough); R30 15.2-22 s (start/end rough); R30 70-80 s (start/end rough); R30 125-164 s (start/end rough); R30 180.6-183.4 s (start/end rough); R31 15.2-15.2 s (seen once); R32 19.8-22 s (start/end rough); R33 19.8-19.8 s (seen once); R34 77.6-77.6 s (seen once); R35 80-80 s (seen once); R36 127.8-133.4 s (start/end rough); R36 155-155 s (start/end rough); R37 127.8-127.8 s (seen once); R37 133.4-133.4 s (seen once); R37 155-155 s (seen once); R38 130.6-130.6 s (seen once); R39 139-139 s (seen once); R40 158-161 s (start/end rough); R41 164-164 s (seen once); R42 186-186 s (seen once)

**Budget after:** 2 look(s) and 30 frame(s) left

### Look 3 (look)

**Why this look:** Check remaining strong peaks at 83, 97, 191, 194, and 201 s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 82-88 | 4 | When does E1 finish cleaning E6/E7 and start cleaning E5? | 82.0-88.0 s, 4 frames |
| B | 95-100 | 4 | What happens at peak 97 s with E5 and E6? | 95.0-100.0 s, 4 frames |
| C | 187-196 | 5 | What happens at peaks 191 and 194 s? | 187.0-196.0 s, 5 frames |
| D | 199-207 | 5 | What happens at peaks 201 and 206 s? | 199.0-207.0 s, 5 frames |

**Frames shown (18):** 82, 84, 86, 88, 95, 96.6, 98.4, 100, 187, 189.2, 191.6, 193.8, 196, 199, 201, 203, 205, 207 s  (reported back: 18; reply parsed: True)

**New entities:** E20 = towel (white paper towel on a holder); E21 = glass (clear glass cup)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 82.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E5 in E2; E7 on E5 | E1 holding E8; E1 holding E6; E1 cleaning E6 | - |
| 84.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E13 E14 E16 | E2 in E3; E4 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E5 in E2; E7 on E5; E14 on E13 | E1 holding E8; E1 holding E6 | - |
| 86.0 | E1 E2 E3 E4 E5 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E5 in E2 | E1 holding E8; E1 holding E7 | - |
| 88.0 | E1 E2 E3 E4 E5 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E5 in E2 | E1 holding E8; E1 holding E7; E1 cleaning E7 | - |
| 95.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E6 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E8 on E2; E5 in E2 | E1 holding E7 | - |
| 96.6 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E13 E14 E16 | E2 in E3; E4 in E10; E6 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E8 on E2; E5 in E2; E14 on E13 | E1 touching E5 | - |
| 98.4 | E1 E2 E3 E4 E5 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E8 on E2; E5 in E2 | E1 holding E5 | - |
| 100.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 E16 | E2 in E3; E4 in E10; E6 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E5 in E2 | E1 holding E5; E1 holding E8; E1 cleaning E5 | - |
| 187.0 | E1 E3 E17 E20 | E20 on E3 | E1 holding E20; E1 cleaning E1 | - |
| 189.2 | E1 E3 E17 E20 | E20 on E3 | E1 holding E20; E1 cleaning E1 | - |
| 191.6 | E1 E3 E13 E14 E17 E18 E19 | E18 on E17; E19 hanging from E17; E14 on E13 | - | - |
| 193.8 | E1 E3 E4 E5 E10 E14 E17 E18 | E18 on E17; E4 in E10; E5 in E10; E10 on E3 | - | - |
| 196.0 | E1 E2 E3 E4 E5 E8 E9 E10 E11 E16 E21 | E2 in E3; E4 in E10; E5 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E8 on E2 | E1 holding E21; E1 touching E11 | - |
| 199.0 | E1 E2 E3 E4 E5 E8 E9 E10 E11 E16 E21 | E2 in E3; E4 in E10; E5 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E8 on E2 | E1 holding E21; E1 touching E11 | - |
| 201.0 | E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E13 E14 E15 E16 E21 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E7 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E8 on E2; E15 in E2; E14 on E13 | E1 holding E21; E1 drinking from E21 | - |
| 203.0 | E2 E3 E4 E5 E6 E7 E9 E10 E13 E14 E15 E16 E17 E19 E21 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E7 in E10; E16 in E10; E10 on E3; E9 on E3; E15 in E2; E14 on E13; E19 hanging from E17 | E1 holding E21; E1 drinking from E21 | - |
| 205.0 | E1 E2 E3 E4 E5 E6 E7 E9 E10 E11 E13 E14 E15 E16 E17 E19 E21 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E7 in E10; E16 in E10; E10 on E3; E9 on E3; E11 on E2; E15 in E2; E14 on E13; E19 hanging from E17 | E1 holding E21 | - |
| 207.0 | E1 E2 E3 E4 E5 E6 E10 E13 E14 E16 E17 E18 E19 | E2 in E3; E4 in E10; E5 in E10; E6 in E10; E16 in E10; E10 on E3; E14 on E13; E18 on E17; E19 hanging from E17 | - | - |

**Next move:** answer: All key peaks and actions have been observed across the video.

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E2 (sink) in E3 (countertop) | state | 0, 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 82, 83.2, 84, 86, 88, 95, 96.6, 97, 98.4, 100, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 138.6, 139, 152, 152.4, 155, 158, 161, 164, 166.2, 167, 178, 180, 180.6, 183.4, 194, 196, 199, 201, 203, 205, 207, 207.8 | 0-208 (confirmed) |
| R2 | E12 (fridge) next to E14 (cabinet) | state | 0 | 0-6.5 (start/end rough) ACCEPTED: Static state E12 next to E14. |
| R3 | E14 (cabinet) on E13 (floor) | state | 0, 84, 96.6, 133.4, 139, 152, 152.4, 158, 161, 186, 191.6, 201, 203, 205, 207, 207.8 | 0-208 (confirmed) |
| R4 | E12 (fridge) on E13 (floor) | state | 0 | 0-6.5 (start/end rough) ACCEPTED: Static state E12 on E13. |
| R5 | E1 (adult) holding E4 (bowl) | action | 0; 13; 27.8; 41.6; 55.4; 69.2, 70, 72.4 | 0-6.9 (seen once); 6.5-13.4 (seen once); 24.9-51.4 (seen once); 31.8-58.3 (seen once); 38.7-65.2 (seen once); 45.6-73.7 (start/end rough) |
| R6 | E4 (bowl) in E2 (sink) | state | 13, 13.8, 15.2, 17.6, 19.8, 22; 70 | 6.5-24.9 (start/end rough); 69.6-71.2 (start/end rough) |
| R7 | E5 (plate) in E2 (sink) | state | 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 82, 83.2, 84, 86, 88, 95, 96.6, 97, 98.4, 100; 127.8 | 6.5-105.4 (start/end rough); 126.4-129.2 (start/end rough) |
| R8 | E6 (knife) on E5 (plate) | state | 13.8, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 75 | 13.4-76.3 (start/end rough) |
| R9 | E8 (sponge) on E2 (sink) | state | 13, 13.8, 15.2, 17.6, 19.8; 55.4, 69.2, 70, 72.4, 75; 95, 96.6, 97, 98.4; 124.6, 125, 127.8, 133.4, 136.2, 138.6, 139, 155, 164, 166.2, 167, 178, 180, 180.6, 183.4, 196, 199, 201 | 6.5-20.9 (start/end rough); 48.5-76.3 (start/end rough); 91.5-99.2 (start/end rough); 117.7-202 (start/end rough) |
| R10 | E9 (bottle) on E3 (countertop) | state | 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 82, 83.2, 84, 86, 88, 95, 96.6, 97, 98.4, 100, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 139, 155, 164; 178, 180, 180.6, 183.4, 196, 199, 201, 203, 205 | 6.5-165.1 (start/end rough); 172.5-206 (start/end rough) |
| R11 | E10 (rack) on E3 (countertop) | state | 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 82, 83.2, 84, 86, 88, 95, 96.6, 97, 98.4, 100, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 139, 155, 158, 164, 166.2, 167, 178, 180, 180.6, 183.4, 193.8, 194, 196, 199, 201, 203, 205, 207, 207.8 | 6.5-208 (start/end rough) |
| R12 | E16 (glass) in E10 (rack) | state | 13, 13.8, 15.2, 17.6, 19.8, 22, 27.8, 41.6, 55.4, 69.2, 70, 72.4, 75, 77.6, 80, 82, 83.2, 84, 86, 88, 95, 96.6, 97, 98.4, 100, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 155, 164, 166.2, 167, 178, 180, 180.6, 183.4, 194, 196, 199, 201, 203, 205, 207, 207.8 | 6.5-208 (start/end rough) |
| R13 | E1 (adult) holding E6 (knife) | action | 13.8; 17.6; 75, 77.6, 80, 82, 84 | 13.4-16.8 (seen once); 16.4-18.7 (seen once); 73.7-89.5 (start/end rough) |
| R14 | E1 (adult) cleaning E5 (plate) | action | 13.8; 83.2; 100; 110.8; 124.6, 125 | 13.4-14.5 (seen once); 82.6-83.6 (seen once); 99.2-113.9 (seen once); 104.6-119.3 (seen once); 111.5-126.4 (start/end rough) |
| R15 | E7 (fork) on E5 (plate) | state | 13; 19.8, 22, 27.8, 41.6, 70, 75, 77.6, 80, 82, 83.2, 84 | 6.5-14.1 (start/end rough); 17.5-85 (start/end rough) |
| R16 | E1 (adult) cleaning E4 (bowl) | action | 27.8; 41.6; 55.4; 69.2, 70 | 24.9-50.1 (seen once); 31.8-57 (seen once); 38.7-63.9 (seen once); 45.6-71.2 (start/end rough) |
| R17 | E1 (adult) holding E8 (sponge) | action | 22; 41.6; 77.6, 80, 82, 83.2, 84, 86, 88; 100; 110.8 | 20.9-38.7 (seen once); 30.7-48.5 (seen once); 76.3-91.5 (start/end rough); 99.2-112.3 (seen once); 104.6-117.7 (seen once) |
| R18 | E4 (bowl) in E10 (rack) | state | 75, 77.6, 80, 82, 83.2, 84, 86, 88, 95, 96.6, 97, 98.4, 100, 110.8, 124.6, 125, 127.8, 130.6, 133.4, 136.2, 155, 164, 166.2, 167, 178, 180, 180.6, 183.4, 193.8, 194, 196, 199, 201, 203, 205, 207, 207.8 | 73.7-208 (start/end rough) |
| R19 | E6 (knife) in E10 (rack) | state | 95, 96.6, 97, 100, 124.6, 125, 127.8, 130.6, 164, 166.2, 167, 178, 180.6, 183.4, 194, 201, 203, 205, 207, 207.8 | 89.5-208 (start/end rough) |
| R20 | E1 (adult) touching E5 (plate) | action | 75; 96.6, 97 | 73.7-76.3 (seen once); 95.8-97.7 (confirmed) |
| R21 | E1 (adult) holding E5 (plate) | action | 15.2, 17.6; 98.4, 100; 110.8; 124.6, 125, 127.8, 130.6 | 14.5-18.7 (start/end rough); 97.7-118.1 (start/end rough); 103.9-123.5 (seen once); 110.8-133.4 (start/end rough) |
| R22 | E1 (adult) holding E15 (others) | action | 136.2, 138.6, 139; 152, 152.4 | 134.8-147 (start/end rough); 142.7-153.7 (start/end rough) |
| R23 | E1 (adult) opening E14 (cabinet) | action | 133.4; 152.4 | 115-136.2 (seen once); 152.2-155.2 (seen once) |
| R24 | E5 (plate) in E10 (rack) | state | 130.6, 136.2, 164, 166.2, 167, 178, 180, 180.6, 183.4, 193.8, 194, 196, 199, 201, 203, 205, 207, 207.8 | 129.2-208 (start/end rough) |
| R25 | E7 (fork) in E10 (rack) | state | 166.2, 201, 203, 205 | 130.6-206 (start/end rough) |
| R26 | E1 (adult) holding E9 (bottle) | action | 166.2, 167 | 165.1-172.5 (start/end rough) |
| R27 | E1 (adult) cleaning E1 (adult) | action | 178, 180, 180.6; 187, 189.2 | 172.5-182 (start/end rough); 186.5-190.4 (start/end rough) |
| R28 | E18 (teapot) on E17 (stove) | state | 186, 191.6, 193.8, 207, 207.8 | 184.7-208 (start/end rough) |
| R29 | E19 (towel) hanging from E17 (stove) | state | 186, 191.6, 203, 205, 207, 207.8 | 184.7-208 (start/end rough) |
| R30 | E11 (faucet) on E2 (sink) | state | 13; 15.2, 17.6, 19.8, 22; 70, 72.4, 75, 77.6, 80, 82; 84, 86, 88, 95, 96.6; 98.4, 100; 125, 127.8, 130.6, 133.4, 136.2, 139, 155, 164; 167, 178; 180.6, 183.4, 196, 199, 201, 205 | 6.5-13.4 (start/end rough); 14.5-24.9 (start/end rough); 69.6-82.6 (confirmed); 83.6-96.8 (confirmed); 97.7-105.4 (start/end rough); 124.8-165.1 (start/end rough); 166.6-179 (confirmed); 180.3-206 (confirmed) |
| R31 | E1 (adult) holding E7 (fork) | action | 15.2; 86, 88; 95 | 14.1-17.5 (seen once); 85-127.1 (start/end rough); 89.5-130.6 (seen once) |
| R32 | E1 (adult) touching E11 (faucet) | action | 19.8, 22; 196, 199 | 18.7-24.9 (start/end rough); 189.7-200 (start/end rough) |
| R33 | E1 (adult) touching E8 (sponge) | action | 19.8 | 18.7-20.9 (seen once) |
| R34 | E1 (adult) cleaning E6 (knife) | action | 77.6; 82 | 76.3-78.8 (seen once); 81-83 (seen once) |
| R35 | E1 (adult) cleaning E7 (fork) | action | 80; 88 | 78.8-81 (seen once); 87-91.5 (seen once) |
| R36 | E15 (others) in E2 (sink) | state | 127.8, 133.4; 155, 201, 203, 205 | 126.4-134.8 (start/end rough); 153.7-206 (start/end rough) |
| R37 | E1 (adult) touching E15 (others) | action | 127.8; 133.4; 155 | 126.4-132 (seen once); 132-134.8 (seen once); 153.7-178 (seen once) |
| R38 | E1 (adult) touching E4 (bowl) | action | 130.6 | 129.2-132 (seen once) |
| R39 | E1 (adult) touching E14 (cabinet) | action | 139 | 136.2-145.5 (seen once) |
| R40 | E1 (adult) closing E14 (cabinet) | action | 158, 161 | 155.2-173.5 (start/end rough) |
| R41 | E1 (adult) touching E9 (bottle) | action | 164 | 159.5-165.1 (seen once) |
| R42 | E1 (adult) touching E19 (towel) | action | 186 | 184.7-188.8 (seen once) |
| R43 | E20 (towel) on E3 (countertop) | state | 187, 189.2 | 186.5-190.4 (start/end rough) |
| R44 | E1 (adult) holding E20 (towel) | action | 187, 189.2 | 186.5-190.4 (start/end rough) |
| R45 | E1 (adult) holding E21 (glass) | action | 196, 199, 201, 203, 205 | 195-206 (confirmed) |
| R46 | E1 (adult) drinking from E21 (glass) | action | 201, 203 | 200-204 (confirmed) |

**Still open:** R5 0-0 s (seen once); R5 13-13 s (seen once); R5 27.8-27.8 s (seen once); R5 41.6-41.6 s (seen once); R5 55.4-55.4 s (seen once); R5 69.2-72.4 s (start/end rough); R6 13-22 s (start/end rough); R6 70-70 s (start/end rough); R7 13-100 s (start/end rough); R7 127.8-127.8 s (start/end rough); R8 13.8-75 s (start/end rough); R9 13-19.8 s (start/end rough); R9 55.4-75 s (start/end rough); R9 95-98.4 s (start/end rough); R9 124.6-201 s (start/end rough); R10 13-164 s (start/end rough); R10 178-205 s (start/end rough); R11 13-207.8 s (start/end rough); R12 13-207.8 s (start/end rough); R13 13.8-13.8 s (seen once); R13 17.6-17.6 s (seen once); R13 75-84 s (start/end rough); R14 13.8-13.8 s (seen once); R14 83.2-83.2 s (seen once); R14 100-100 s (seen once); R14 110.8-110.8 s (seen once); R14 124.6-125 s (start/end rough); R15 13-13 s (start/end rough); R15 19.8-84 s (start/end rough); R16 27.8-27.8 s (seen once); R16 41.6-41.6 s (seen once); R16 55.4-55.4 s (seen once); R16 69.2-70 s (start/end rough); R17 22-22 s (seen once); R17 41.6-41.6 s (seen once); R17 77.6-88 s (start/end rough); R17 100-100 s (seen once); R17 110.8-110.8 s (seen once); R18 75-207.8 s (start/end rough); R19 95-207.8 s (start/end rough); R20 75-75 s (seen once); R21 15.2-17.6 s (start/end rough); R21 98.4-100 s (start/end rough); R21 110.8-110.8 s (seen once); R21 124.6-130.6 s (start/end rough); R22 136.2-139 s (start/end rough); R22 152-152.4 s (start/end rough); R23 133.4-133.4 s (seen once); R23 152.4-152.4 s (seen once); R24 130.6-207.8 s (start/end rough); R25 166.2-205 s (start/end rough); R26 166.2-167 s (start/end rough); R27 178-180.6 s (start/end rough); R27 187-189.2 s (start/end rough); R28 186-207.8 s (start/end rough); R29 186-207.8 s (start/end rough); R30 13-13 s (start/end rough); R30 15.2-22 s (start/end rough); R30 98.4-100 s (start/end rough); R30 125-164 s (start/end rough); R31 15.2-15.2 s (seen once); R31 86-88 s (start/end rough); R31 95-95 s (seen once); R32 19.8-22 s (start/end rough); R32 196-199 s (start/end rough); R33 19.8-19.8 s (seen once); R34 77.6-77.6 s (seen once); R34 82-82 s (seen once); R35 80-80 s (seen once); R35 88-88 s (seen once); R36 127.8-133.4 s (start/end rough); R36 155-205 s (start/end rough); R37 127.8-127.8 s (seen once); R37 133.4-133.4 s (seen once); R37 155-155 s (seen once); R38 130.6-130.6 s (seen once); R39 139-139 s (seen once); R40 158-161 s (start/end rough); R41 164-164 s (seen once); R42 186-186 s (seen once); R43 187-189.2 s (start/end rough); R44 187-189.2 s (start/end rough)

**Budget after:** 1 look(s) and 12 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| sink **in** countertop | 0-208 |
| fridge **next to** cabinet | 0-6.5 |
| cabinet **on** floor | 0-208 |
| fridge **on** floor | 0-6.5 |
| adult **holding** bowl | 0-13.4, 24.9-73.7 |
| bowl **in** sink | 6.5-24.9, 69.6-71.2 |
| plate **in** sink | 6.5-105.4, 126.4-129.2 |
| knife **on** plate | 13.4-76.3 |
| sponge **on** sink | 6.5-20.9, 48.5-76.3, 91.5-99.2, 117.7-202 |
| bottle **on** countertop | 6.5-165.1, 172.5-206 |
| rack **on** countertop | 6.5-208 |
| glass **in** rack | 6.5-208 |
| adult **holding** knife | 13.4-18.7, 73.7-89.5 |
| adult **cleaning** plate | 13.4-14.5, 82.6-83.6, 99.2-126.4 |
| fork **on** plate | 6.5-14.1, 17.5-85 |
| adult **cleaning** bowl | 24.9-71.2 |
| adult **holding** sponge | 20.9-48.5, 76.3-91.5, 99.2-117.7 |
| bowl **in** rack | 73.7-208 |
| knife **in** rack | 89.5-208 |
| adult **touching** plate | 73.7-76.3, 95.8-97.7 |
| adult **holding** plate | 14.5-18.7, 97.7-133.4 |
| adult **holding** others | 134.8-153.7 |
| adult **opening** cabinet | 115-136.2, 152.2-155.2 |
| plate **in** rack | 129.2-208 |
| fork **in** rack | 130.6-206 |
| adult **holding** bottle | 165.1-172.5 |
| adult **cleaning** adult | 172.5-182, 186.5-190.4 |
| teapot **on** stove | 184.7-208 |
| towel **hanging from** stove | 184.7-208 |
| faucet **on** sink | 6.5-24.9, 69.6-105.4, 124.8-206 |
| adult **holding** fork | 14.1-17.5, 85-130.6 |
| adult **touching** faucet | 18.7-24.9, 189.7-200 |
| adult **touching** sponge | 18.7-20.9 |
| adult **cleaning** knife | 76.3-78.8, 81-83 |
| adult **cleaning** fork | 78.8-81, 87-91.5 |
| others **in** sink | 126.4-134.8, 153.7-206 |
| adult **touching** others | 126.4-134.8, 153.7-178 |
| adult **touching** bowl | 129.2-132 |
| adult **touching** cabinet | 136.2-145.5 |
| adult **closing** cabinet | 155.2-173.5 |
| adult **touching** bottle | 159.5-165.1 |
| adult **touching** towel | 184.7-188.8 |
| towel **on** countertop | 186.5-190.4 |
| adult **holding** towel | 186.5-190.4 |
| adult **holding** glass | 195-206 |
| adult **drinking from** glass | 200-204 |


## Human labels against what V7 wrote

**Human relations: 16. Right: strict 7 of 16, lenient 8 of 16. V7 wrote 46 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **holding** bowl | 0-7.8, 22.8-74.6 | adult **holding** bowl | 0-13.4, 24.9-73.7 | 0.87 | yes | yes | - |
| 2 | adult **holding** plate | 0-6.6, 14-18.2, 98.4-131.2 | adult **holding** plate | 14.5-18.7, 97.7-133.4 | 0.78 | yes | yes | - |
| 3 | adult **touching** faucet | 7.2-8.6, 18.4-20.2, 45.8-46.8, 126.4-127.6, 162.2-200 | (adult **touching** faucet) | 18.7-24.9, 189.7-200 | 0.25 | no | no | time: overlap 0.25, needs 0.5 (words accepted) |
| 4 | adult **cleaning** bowl | 7.6-13.8 | (adult **cleaning** plate) | 13.4-14.5, 82.6-83.6, 99.2-126.4 | 0.01 | no | no | time: overlap 0.01, needs 0.5 (words accepted) |
| 5 | adult **holding** fork | 14-18.6, 85.2-98.2 | (adult **holding** fork) | 14.1-17.5, 85-130.6 | 0.33 | no | no | time: overlap 0.33, needs 0.5 (words accepted) |
| 6 | adult **holding** knife | 14-18.2, 74.6-84.8 | adult **holding** knife | 13.4-18.7, 73.7-89.5 | 0.68 | yes | yes | - |
| 7 | adult **holding** sponge | 20.8-44.4, 76-89.8, 99-112.8 | adult **holding** sponge | 20.9-48.5, 76.3-91.5, 99.2-117.7 | 0.82 | yes | yes | - |
| 8 | adult **touching** bowl | 129.4-131.4 | adult **touching** bowl | 129.2-132 | 0.71 | yes | yes | - |
| 9 | adult **opening** cabinet | 133-134.2, 157.8-159 | (adult **opening** cabinet) | 115-136.2, 152.2-155.2 | 0.05 | no | no | time: overlap 0.05, needs 0.5 (words accepted) |
| 10 | adult **holding** others | 134.4-154.6 | adult **holding** others | 134.8-153.7 | 0.94 | yes | yes | - |
| 11 | adult **holding** dustbin | 138.8-152 | (adult **holding** others) | 134.8-153.7 | 0.70 | no | no | words: object 'dustbin' vs 'others' rejected by the judge |
| 12 | adult **closing** cabinet | 152.4-153.6, 160.6-162 | (adult **closing** cabinet) | 155.2-173.5 | 0.07 | no | no | time: overlap 0.07, needs 0.5 (words accepted) |
| 13 | adult **touching** sink | 154.8-157.4 | (adult **touching** faucet) | 18.7-24.9, 189.7-200 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 14 | adult **holding** bottle | 164.2-167.4 | (adult **holding** bottle) | 165.1-172.5 | 0.28 | no | no | time: overlap 0.28, needs 0.5 (words accepted) |
| 15 | adult **touching** towel | 186.8-191.8 | adult **holding** towel | 186.5-190.4 | 0.68 | no | yes | strict no: different words (predicate 'touching' vs 'holding'); lenient yes |
| 16 | adult **holding** glass | 194.2-206.8 | adult **holding** glass | 195-206 | 0.87 | yes | yes | - |

**Written by V7 but not in the human labels (38):** sink in countertop (0-208); fridge next to cabinet (0-6.5); cabinet on floor (0-208); fridge on floor (0-6.5); bowl in sink (6.5-24.9, 69.6-71.2); plate in sink (6.5-105.4, 126.4-129.2); knife on plate (13.4-76.3); sponge on sink (6.5-20.9, 48.5-76.3, 91.5-99.2, 117.7-202); bottle on countertop (6.5-165.1, 172.5-206); rack on countertop (6.5-208); glass in rack (6.5-208); adult cleaning plate (13.4-14.5, 82.6-83.6, 99.2-126.4); fork on plate (6.5-14.1, 17.5-85); adult cleaning bowl (24.9-71.2); bowl in rack (73.7-208); knife in rack (89.5-208); adult touching plate (73.7-76.3, 95.8-97.7); adult opening cabinet (115-136.2, 152.2-155.2); plate in rack (129.2-208); fork in rack (130.6-206); adult holding bottle (165.1-172.5); adult cleaning adult (172.5-182, 186.5-190.4); teapot on stove (184.7-208); towel hanging from stove (184.7-208); faucet on sink (6.5-24.9, 69.6-105.4, 124.8-206); adult holding fork (14.1-17.5, 85-130.6); adult touching faucet (18.7-24.9, 189.7-200); adult touching sponge (18.7-20.9); adult cleaning knife (76.3-78.8, 81-83); adult cleaning fork (78.8-81, 87-91.5); others in sink (126.4-134.8, 153.7-206); adult touching others (126.4-134.8, 153.7-178); adult touching cabinet (136.2-145.5); adult closing cabinet (155.2-173.5); adult touching bottle (159.5-165.1); adult touching towel (184.7-188.8); towel on countertop (186.5-190.4); adult drinking from glass (200-204)

# 03f2ed96-1719-427d-acf4-8bf504f1d66d (ego4d, 176.8 s)

![Change map and looks for 03f2ed96-1719-427d-acf4-8bf504f1d66d](v7_pilot_maps/03f2ed96-1719-427d-acf4-8bf504f1d66d.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 3 6 12 18 21 24 26 31 40 70 72 99 103 159 168
- weak peaks (s): 0 64 90 109 123 128 131 135 137 141 148 165 172
- quiet stretches: 42-51 s
- scene cuts (s): 18 19 27 29 31 41

### Step 2. The code prepares the start

- backbone frames (s): 0, 11.77, 23.55, 35.32, 47.09, 58.87, 70.64, 82.41, 94.19, 105.96, 117.73, 129.51, 141.28, 153.05, 164.83, 176.6
- budget: 4 looks and 72 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (16):** 0, 11.8, 23.6, 35.4, 47, 58.8, 70.6, 82.4, 94.2, 106, 117.8, 129.6, 141.2, 153, 164.8, 176.6 s  (reported back: 16; reply parsed: True)

**New entities:** E1 = adult (person in a blue shirt and beige pants); E2 = door (white louvered door with a brass doorknob); E3 = brush (paintbrush); E4 = others (paint roller); E5 = can (round paint can); E6 = tray (white paint tray); E7 = mat (black mat on the drop cloth); E8 = cloth (white drop cloth on the floor); E9 = floor (tiled floor); E10 = glasses (glasses hanging on E1's shirt)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E1 standing on E9; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8 | - | - |
| 11.8 | E1 E2 E4 E5 E7 E8 E9 | E1 standing on E9; E8 on E9; E7 on E8; E5 on E7 | E1 holding E4; E1 touching E2; E1 painting E2 | - |
| 23.6 | E1 E2 E3 E7 E8 E9 | E1 standing on E9; E8 on E9; E7 on E8 | E1 holding E3; E1 touching E2; E1 painting E2 | - |
| 35.4 | E1 E2 E3 E7 E8 E9 | E1 standing on E9; E8 on E9; E7 on E8 | E1 holding E3; E1 touching E2; E1 painting E2 | - |
| 47.0 | E1 E2 E3 E8 E9 | E1 standing on E9; E8 on E9 | E1 holding E3; E1 touching E2; E1 painting E2 | - |
| 58.8 | E1 E2 E3 E7 E8 E9 | E1 standing on E9; E8 on E9; E7 on E8 | E1 holding E3; E1 touching E2; E1 painting E2 | - |
| 70.6 | E1 E2 E3 E5 E7 E8 E9 | E1 standing on E8; E8 on E9; E7 on E8; E5 on E7 | E1 holding E3; E1 painting E2 | - |
| 82.4 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E8 on E9; E7 on E8; E5 on E7; E6 on E8; E10 hanging from E1 | E1 holding E3; E1 touching E2; E1 painting E2 | - |
| 94.2 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E1 sitting on E8; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E10 hanging from E1 | E1 holding E3; E1 touching E2; E1 painting E2 | - |
| 106.0 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E10 hanging from E1 | E1 holding E3 | - |
| 117.8 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E10 hanging from E1 | E1 holding E3 | - |
| 129.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8; E10 hanging from E1 | E1 holding E4; E1 touching E2; E1 painting E2 | - |
| 141.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6; E10 hanging from E1 | E1 holding E3; E1 painting E2 | - |
| 153.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6; E10 hanging from E1 | E1 holding E3; E1 painting E2 | - |
| 164.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6; E10 hanging from E1 | E1 holding E3; E1 painting E2 | - |
| 176.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8; E4 on E6; E10 hanging from E1 | - | - |

**Next move:** look: Check tool switches and start/stop times of painting with the roller and brush.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) standing on E9 (floor) | state | 0, 11.8, 23.6, 35.4, 47, 58.8 | 0-64.7 (start/end rough) |
| R2 | E10 (glasses) hanging from E1 (adult) | state | 0, 82.4, 94.2, 106, 117.8, 129.6, 141.2, 153, 164.8, 176.6 | 0-176.8 (confirmed) |
| R3 | E8 (cloth) on E9 (floor) | state | 0, 11.8, 23.6, 35.4, 47, 58.8, 70.6, 82.4, 94.2, 106, 117.8, 129.6, 141.2, 153, 164.8, 176.6 | 0-176.8 (confirmed) |
| R4 | E7 (mat) on E8 (cloth) | state | 0, 11.8, 23.6, 35.4, 58.8, 70.6, 82.4, 94.2, 106, 117.8, 129.6, 141.2, 153, 164.8, 176.6 | 0-176.8 (confirmed) |
| R5 | E5 (can) on E7 (mat) | state | 0, 11.8, 70.6, 82.4, 94.2, 106, 117.8, 129.6, 141.2, 153, 164.8, 176.6 | 0-176.8 (confirmed) |
| R6 | E3 (brush) on E5 (can) | state | 0; 129.6; 176.6 | 0-35.3 (start/end rough); 123.7-135.4 (start/end rough); 170.7-176.8 (start/end rough) |
| R7 | E6 (tray) on E8 (cloth) | state | 0, 82.4, 94.2, 106, 117.8, 129.6, 141.2, 153, 164.8, 176.6 | 0-176.8 (confirmed) |
| R8 | E1 (adult) holding E4 (others) | action | 11.8; 129.6 | 5.9-76.5 (seen once); 123.7-135.4 (seen once) |
| R9 | E1 (adult) touching E2 (door) | action | 11.8; 23.6; 35.4; 47; 58.8; 82.4; 94.2; 129.6 | 5.9-41.2 (seen once); 11.8-47.1 (seen once); 17.7-53 (seen once); 23.5-58.8 (seen once); 29.4-64.7 (seen once); 76.5-94.2 (seen once); 82.4-100.1 (seen once); 123.7-135.4 (seen once) |
| R10 | E1 (adult) painting E2 (door) | action | 11.8; 23.6; 35.4; 47; 58.8; 70.6; 82.4; 94.2; 129.6; 141.2; 153; 164.8 | 5.9-58.9 (seen once); 11.8-64.8 (seen once); 17.7-70.7 (seen once); 23.5-76.5 (seen once); 29.4-82.4 (seen once); 35.3-88.3 (seen once); 41.2-94.2 (seen once); 47.1-100.1 (seen once); 123.7-153.1 (seen once); 129.5-158.9 (seen once); 135.4-164.8 (seen once); 141.3-170.7 (seen once) |
| R11 | E1 (adult) holding E3 (brush) | action | 23.6; 35.4; 47; 58.8; 70.6; 82.4; 94.2; 106; 117.8; 141.2; 153; 164.8 | 11.8-76.6 (seen once); 17.7-82.5 (seen once); 23.5-88.3 (seen once); 29.4-94.2 (seen once); 35.3-100.1 (seen once); 41.2-106 (seen once); 47.1-111.9 (seen once); 53-117.8 (seen once); 58.9-123.7 (seen once); 135.4-158.9 (seen once); 141.3-164.8 (seen once); 147.2-170.7 (seen once) |
| R12 | E1 (adult) standing on E8 (cloth) | state | 70.6 | 64.7-76.5 (start/end rough) |
| R13 | E1 (adult) sitting on E8 (cloth) | state | 94.2 | 88.3-100.1 (start/end rough) |
| R14 | E1 (adult) sitting on E7 (mat) | state | 106, 117.8, 129.6, 141.2, 153, 164.8, 176.6 | 100.1-176.8 (start/end rough) |
| R15 | E4 (others) on E6 (tray) | state | 141.2, 153, 164.8, 176.6 | 135.4-176.8 (start/end rough) |

**Still open:** R1 0-58.8 s (start/end rough); R6 0-0 s (start/end rough); R6 129.6-129.6 s (start/end rough); R6 176.6-176.6 s (start/end rough); R8 11.8-11.8 s (seen once); R8 129.6-129.6 s (seen once); R9 11.8-11.8 s (seen once); R9 23.6-23.6 s (seen once); R9 35.4-35.4 s (seen once); R9 47-47 s (seen once); R9 58.8-58.8 s (seen once); R9 82.4-82.4 s (seen once); R9 94.2-94.2 s (seen once); R9 129.6-129.6 s (seen once); R10 11.8-11.8 s (seen once); R10 23.6-23.6 s (seen once); R10 35.4-35.4 s (seen once); R10 47-47 s (seen once); R10 58.8-58.8 s (seen once); R10 70.6-70.6 s (seen once); R10 82.4-82.4 s (seen once); R10 94.2-94.2 s (seen once); R10 129.6-129.6 s (seen once); R10 141.2-141.2 s (seen once); R10 153-153 s (seen once); R10 164.8-164.8 s (seen once); R11 23.6-23.6 s (seen once); R11 35.4-35.4 s (seen once); R11 47-47 s (seen once); R11 58.8-58.8 s (seen once); R11 70.6-70.6 s (seen once); R11 82.4-82.4 s (seen once); R11 94.2-94.2 s (seen once); R11 106-106 s (seen once); R11 117.8-117.8 s (seen once); R11 141.2-141.2 s (seen once); R11 153-153 s (seen once); R11 164.8-164.8 s (seen once); R12 70.6-70.6 s (start/end rough); R13 94.2-94.2 s (start/end rough); R14 106-176.6 s (start/end rough); R15 141.2-176.6 s (start/end rough)

**Budget after:** 3 look(s) and 56 frame(s) left

### Look 2 (look)

**Why this look:** Check tool switches and start/stop times of painting with the roller and brush.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 0-12 | 6 | When does E1 pick up E4 and start painting E2? | 0.0-12.0 s, 6 frames |
| B | 12-24 | 6 | When does E1 switch from E4 to E3? | 12.0-24.0 s, 6 frames |
| C | 118-141 | 8 | When does E1 switch to E4 and then back to E3? | 118.0-141.0 s, 8 frames |
| D | 165-176.6 | 5 | When does E1 stop painting E2 and put E3 on E5? | 165.0-176.6 s, 5 frames |

**Frames shown (24):** 0, 2.4, 4.8, 7.2, 9.6, 12, 14.4, 16.8, 19.2, 21.6, 24, 118, 121.2, 124.6, 127.8, 131.2, 134.4, 137.8, 141, 165, 168, 170.8, 173.6, 176.6 s  (reported back: 24; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 standing on E9; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8; E4 on E6 | - | - |
| 2.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 | E1 standing on E8; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8 | E1 holding E4 | - |
| 4.8 | E1 E2 E3 E4 E5 E7 E8 E9 | E8 on E9; E7 on E8; E5 on E7; E3 on E5 | E1 holding E4; E1 painting E2 | - |
| 7.2 | E1 E2 E3 E4 E5 E7 E8 E9 | E8 on E9; E7 on E8; E5 on E7; E3 on E5 | E1 holding E4; E1 painting E2; E1 touching E2 | - |
| 9.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 | E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8 | E1 holding E4; E1 painting E2; E1 touching E2 | - |
| 12.0 | E1 E2 E3 E4 E5 E7 E8 E9 | E8 on E9; E7 on E8; E5 on E7; E3 on E5 | E1 holding E4; E1 painting E2; E1 touching E2 | - |
| 14.4 | E1 E2 E4 E8 E9 | E8 on E9 | E1 holding E4; E1 painting E2; E1 touching E2 | - |
| 16.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 standing on E8; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8 | E1 holding E4; E1 painting E2 | - |
| 19.2 | E1 E2 E3 E5 E7 E8 E9 E10 | E1 standing on E8; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7 | E1 holding E3; E1 painting E2; E1 touching E2 | - |
| 21.6 | E1 E2 E3 E9 | - | E1 holding E3; E1 painting E2; E1 touching E2 | - |
| 24.0 | E1 E2 E3 E5 E6 E7 E8 E9 | E8 on E9; E7 on E8; E5 on E7; E6 on E8 | E1 holding E3; E1 painting E2; E1 touching E2 | - |
| 118.0 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8 | E1 holding E3; E1 painting E2 | - |
| 121.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8 | E1 holding E4 | - |
| 124.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8 | E1 holding E4; E1 painting E2; E1 touching E2 | - |
| 127.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8 | E1 holding E4; E1 painting E2; E1 touching E2 | - |
| 131.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6 | E1 holding E3 | - |
| 134.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6 | E1 holding E3; E1 painting E2 | - |
| 137.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6 | E1 holding E3; E1 painting E2 | - |
| 141.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6 | E1 holding E3; E1 painting E2 | - |
| 165.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6 | E1 holding E3; E1 painting E2 | - |
| 168.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6 | E1 holding E3; E1 painting E2 | - |
| 170.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 | E1 sitting on E7; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6 | E1 holding E3; E1 painting E2 | - |
| 173.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6 | E1 holding E3; E1 painting E2 | - |
| 176.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E3 on E5; E6 on E8; E4 on E6 | - | - |

**Next move:** look: Check when E1 transitions from standing on E8 to sitting on E7/E8 between 70 and 106 s.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) standing on E9 (floor) | state | 0; 11.8; 23.6; 35.4, 47, 58.8 | 0-1.2 (start/end rough); 10.7-11.9 (start/end rough); 22.6-23.8 (confirmed); 29.7-64.7 (start/end rough) |
| R2 | E10 (glasses) hanging from E1 (adult) | state | 0, 16.8, 19.2, 82.4, 94.2, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 141.2, 153, 164.8, 165, 173.6, 176.6 | 0-176.8 (confirmed) |
| R3 | E8 (cloth) on E9 (floor) | state | 0, 2.4, 4.8, 7.2, 9.6, 11.8, 12, 14.4, 16.8, 19.2, 23.6, 24, 35.4, 47, 58.8, 70.6, 82.4, 94.2, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-176.8 (confirmed) |
| R4 | E7 (mat) on E8 (cloth) | state | 0, 2.4, 4.8, 7.2, 9.6, 11.8, 12, 16.8, 19.2, 23.6, 24, 35.4, 58.8, 70.6, 82.4, 94.2, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-176.8 (confirmed) |
| R5 | E5 (can) on E7 (mat) | state | 0, 2.4, 4.8, 7.2, 9.6, 11.8, 12, 16.8, 19.2, 24, 70.6, 82.4, 94.2, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-176.8 (confirmed) |
| R6 | E3 (brush) on E5 (can) | state | 0, 2.4, 4.8, 7.2, 9.6, 12, 16.8; 121.2, 124.6, 127.8, 129.6; 176.6 | 0-18 (start/end rough); 119.6-130.4 (start/end rough); 175.1-176.8 (start/end rough) |
| R7 | E6 (tray) on E8 (cloth) | state | 0, 2.4, 9.6, 16.8, 24, 82.4, 94.2, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-176.8 (confirmed) |
| R8 | E1 (adult) holding E4 (others) | action | 2.4, 4.8, 7.2, 9.6, 11.8, 12, 14.4, 16.8; 121.2; 124.6; 127.8, 129.6 | 1.2-74 (start/end rough); 119.6-126.2 (seen once); 122.9-127.9 (seen once); 126.2-130.4 (start/end rough) |
| R9 | E1 (adult) touching E2 (door) | action | 7.2, 9.6, 11.8, 12, 14.4; 19.2, 21.6, 23.6, 24; 35.4; 47; 58.8; 82.4; 94.2; 124.6; 127.8, 129.6 | 6-15.6 (start/end rough); 18-47.3 (start/end rough); 26.1-53 (seen once); 31.9-58.8 (seen once); 37.8-64.7 (seen once); 76.5-94.2 (seen once); 82.4-100.1 (seen once); 122.9-127.9 (seen once); 124.5-130.4 (start/end rough) |
| R10 | E1 (adult) painting E2 (door) | action | 4.8, 7.2, 9.6, 11.8, 12, 14.4, 16.8, 19.2, 21.6, 23.6, 24; 35.4; 47; 58.8; 70.6; 82.4; 94.2; 118; 124.6; 127.8, 129.6; 134.4; 137.8; 141, 141.2; 153; 164.8, 165, 168, 170.8, 173.6 | 3.6-65 (start/end rough); 18.9-70.7 (seen once); 24.7-76.5 (seen once); 30.6-82.4 (seen once); 36.5-88.3 (seen once); 42.4-94.2 (seen once); 48.3-100.1 (seen once); 117.9-119.6 (seen once); 122.9-127.9 (seen once); 124.5-130.4 (start/end rough); 132.8-155.5 (seen once); 134.5-157.2 (seen once); 136.1-158.9 (start/end rough); 142.1-164.8 (seen once); 148-175.1 (start/end rough) |
| R11 | E1 (adult) holding E3 (brush) | action | 19.2, 21.6, 23.6, 24; 35.4; 47; 58.8; 70.6; 82.4; 94.2; 106; 117.8, 118; 131.2; 134.4; 137.8; 141, 141.2; 153; 164.8, 165, 168, 170.8, 173.6 | 18-72.6 (start/end rough); 26.1-78.3 (seen once); 31.9-84.1 (seen once); 37.8-90 (seen once); 43.7-95.9 (seen once); 49.6-101.8 (seen once); 55.5-107.7 (seen once); 61.4-113.6 (seen once); 67.3-119.6 (start/end rough); 130.4-153.9 (seen once); 132-155.5 (seen once); 133.7-157.2 (seen once); 135.3-158.9 (start/end rough); 141.3-164.8 (seen once); 147.2-175.1 (start/end rough) |
| R12 | E1 (adult) standing on E8 (cloth) | state | 2.4; 16.8, 19.2; 70.6 | 1.2-3.6 (start/end rough); 15.6-21.4 (start/end rough); 64.7-76.5 (start/end rough) |
| R13 | E1 (adult) sitting on E8 (cloth) | state | 94.2 | 88.3-100.1 (start/end rough) |
| R14 | E1 (adult) sitting on E7 (mat) | state | 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 100.1-176.8 (start/end rough) |
| R15 | E4 (others) on E6 (tray) | state | 0; 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-1.2 (start/end rough); 130.4-176.8 (confirmed) |

**Still open:** R1 0-0 s (start/end rough); R1 11.8-11.8 s (start/end rough); R1 35.4-58.8 s (start/end rough); R6 0-16.8 s (start/end rough); R6 121.2-129.6 s (start/end rough); R6 176.6-176.6 s (start/end rough); R8 2.4-16.8 s (start/end rough); R8 121.2-121.2 s (seen once); R8 124.6-124.6 s (seen once); R8 127.8-129.6 s (start/end rough); R9 7.2-14.4 s (start/end rough); R9 19.2-24 s (start/end rough); R9 35.4-35.4 s (seen once); R9 47-47 s (seen once); R9 58.8-58.8 s (seen once); R9 82.4-82.4 s (seen once); R9 94.2-94.2 s (seen once); R9 124.6-124.6 s (seen once); R9 127.8-129.6 s (start/end rough); R10 4.8-24 s (start/end rough); R10 35.4-35.4 s (seen once); R10 47-47 s (seen once); R10 58.8-58.8 s (seen once); R10 70.6-70.6 s (seen once); R10 82.4-82.4 s (seen once); R10 94.2-94.2 s (seen once); R10 118-118 s (seen once); R10 124.6-124.6 s (seen once); R10 127.8-129.6 s (start/end rough); R10 134.4-134.4 s (seen once); R10 137.8-137.8 s (seen once); R10 141-141.2 s (start/end rough); R10 153-153 s (seen once); R10 164.8-173.6 s (start/end rough); R11 19.2-24 s (start/end rough); R11 35.4-35.4 s (seen once); R11 47-47 s (seen once); R11 58.8-58.8 s (seen once); R11 70.6-70.6 s (seen once); R11 82.4-82.4 s (seen once); R11 94.2-94.2 s (seen once); R11 106-106 s (seen once); R11 117.8-118 s (start/end rough); R11 131.2-131.2 s (seen once); R11 134.4-134.4 s (seen once); R11 137.8-137.8 s (seen once); R11 141-141.2 s (start/end rough); R11 153-153 s (seen once); R11 164.8-173.6 s (start/end rough); R12 2.4-2.4 s (start/end rough); R12 16.8-19.2 s (start/end rough); R12 70.6-70.6 s (start/end rough); R13 94.2-94.2 s (start/end rough); R14 106-176.6 s (start/end rough); R15 0-0 s (start/end rough)

**Budget after:** 2 look(s) and 32 frame(s) left

### Look 3 (look)

**Why this look:** Check when E1 transitions from standing on E8 to sitting on E7/E8 between 70 and 106 s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 70-106 | 6 | When does E1 stop standing on E8 and start sitting on E7/E8? | 70.0-106.0 s, 6 frames |

**Frames shown (6):** 70, 77.2, 84.4, 91.6, 98.8, 106 s  (reported back: 6; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 70.0 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E1 standing on E8; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8 | E1 holding E3; E1 painting E2; E1 touching E2 | - |
| 77.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E1 sitting on E8; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8; E4 on E6 | E1 holding E3; E1 painting E2; E1 touching E2 | - |
| 84.4 | E1 E2 E3 E5 E6 E7 E8 E9 | E8 on E9; E7 on E8; E5 on E7; E6 on E8 | E1 holding E3; E1 touching E2 | E1 sitting on E7; E1 sitting on E8; E1 painting E2 |
| 91.6 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E1 sitting on E8; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8 | E1 holding E3; E1 painting E2; E1 touching E2 | - |
| 98.8 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E1 sitting on E8; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8 | E1 holding E3 | - |
| 106.0 | E1 E2 E3 E5 E6 E7 E8 E9 E10 | E1 sitting on E7; E1 sitting on E8; E10 hanging from E1; E8 on E9; E7 on E8; E5 on E7; E6 on E8 | E1 holding E3 | - |

**Next move:** answer: The transition from standing on E8 to sitting on E7/E8 is resolved (between 70.0 s and 77.2 s), and the main states and actions across the video are well-covered.

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) standing on E9 (floor) | state | 0; 11.8; 23.6; 35.4, 47, 58.8 | 0-1.2 (start/end rough); 10.7-11.9 (start/end rough); 22.6-23.8 (confirmed); 29.7-64.4 (start/end rough) |
| R2 | E10 (glasses) hanging from E1 (adult) | state | 0, 16.8, 19.2, 70, 77.2, 82.4, 91.6, 94.2, 98.8, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 141.2, 153, 164.8, 165, 173.6, 176.6 | 0-176.8 (confirmed) |
| R3 | E8 (cloth) on E9 (floor) | state | 0, 2.4, 4.8, 7.2, 9.6, 11.8, 12, 14.4, 16.8, 19.2, 23.6, 24, 35.4, 47, 58.8, 70, 70.6, 77.2, 82.4, 84.4, 91.6, 94.2, 98.8, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-176.8 (confirmed) |
| R4 | E7 (mat) on E8 (cloth) | state | 0, 2.4, 4.8, 7.2, 9.6, 11.8, 12, 16.8, 19.2, 23.6, 24, 35.4, 58.8, 70, 70.6, 77.2, 82.4, 84.4, 91.6, 94.2, 98.8, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-176.8 (confirmed) |
| R5 | E5 (can) on E7 (mat) | state | 0, 2.4, 4.8, 7.2, 9.6, 11.8, 12, 16.8, 19.2, 24, 70, 70.6, 77.2, 82.4, 84.4, 91.6, 94.2, 98.8, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-176.8 (confirmed) |
| R6 | E3 (brush) on E5 (can) | state | 0, 2.4, 4.8, 7.2, 9.6, 12, 16.8; 121.2, 124.6, 127.8, 129.6; 176.6 | 0-18 (start/end rough); 119.6-130.4 (start/end rough); 175.1-176.8 (start/end rough) |
| R7 | E6 (tray) on E8 (cloth) | state | 0, 2.4, 9.6, 16.8, 24, 70, 77.2, 82.4, 84.4, 91.6, 94.2, 98.8, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-176.8 (confirmed) |
| R8 | E1 (adult) holding E4 (others) | action | 2.4, 4.8, 7.2, 9.6, 11.8, 12, 14.4, 16.8; 121.2; 124.6; 127.8, 129.6 | 1.2-47 (start/end rough); 99.2-126.2 (seen once); 100.9-127.9 (seen once); 102.5-130.4 (start/end rough) |
| R9 | E1 (adult) touching E2 (door) | action | 7.2, 9.6, 11.8, 12, 14.4; 19.2, 21.6, 23.6, 24; 35.4; 47; 58.8; 70; 77.2; 82.4, 84.4; 91.6, 94.2; 124.6; 127.8, 129.6 | 6-15.6 (start/end rough); 18-47.3 (start/end rough); 26.1-53 (seen once); 31.9-58.8 (seen once); 37.8-64.7 (seen once); 43.4-70.3 (seen once); 73.9-88 (seen once); 76.5-91.6 (start/end rough); 81.1-96.5 (start/end rough); 122.9-127.9 (seen once); 124.5-130.4 (start/end rough) |
| R10 | E1 (adult) painting E2 (door) | action | 4.8, 7.2, 9.6, 11.8, 12, 14.4, 16.8, 19.2, 21.6, 23.6, 24; 35.4; 47; 58.8; 70, 70.6; 77.2; 82.4; 91.6, 94.2; 118; 124.6; 127.8, 129.6; 134.4; 137.8; 141, 141.2; 153; 164.8, 165, 168, 170.8, 173.6 | 3.6-61.4 (start/end rough); 18.9-67.1 (seen once); 24.7-72.9 (seen once); 30.6-78.8 (seen once); 36.2-84.7 (start/end rough); 39.8-88 (seen once); 42.4-90.6 (seen once); 47-96.5 (start/end rough); 117.9-119.6 (seen once); 122.9-127.9 (seen once); 124.5-130.4 (start/end rough); 132.8-155.5 (seen once); 134.5-157.2 (seen once); 136.1-158.9 (start/end rough); 142.1-164.8 (seen once); 148-175.1 (start/end rough) |
| R11 | E1 (adult) holding E3 (brush) | action | 19.2, 21.6, 23.6, 24; 35.4; 47; 58.8; 70, 70.6; 77.2; 82.4, 84.4; 91.6, 94.2; 98.8; 106; 117.8, 118; 131.2; 134.4; 137.8; 141, 141.2; 153; 164.8, 165, 168, 170.8, 173.6 | 18-72.6 (start/end rough); 26.1-78.3 (seen once); 31.9-84.1 (seen once); 37.8-90 (seen once); 43.4-95.9 (start/end rough); 47-99.2 (seen once); 49.6-102.8 (start/end rough); 54.2-107.7 (start/end rough); 57.8-110 (seen once); 61.4-113.6 (seen once); 67.3-119.6 (start/end rough); 130.4-153.9 (seen once); 132-155.5 (seen once); 133.7-157.2 (seen once); 135.3-158.9 (start/end rough); 141.3-164.8 (seen once); 147.2-175.1 (start/end rough) |
| R12 | E1 (adult) standing on E8 (cloth) | state | 2.4; 16.8, 19.2; 70, 70.6 | 1.2-3.6 (start/end rough); 15.6-21.4 (start/end rough); 64.4-73.9 (start/end rough) |
| R13 | E1 (adult) sitting on E8 (cloth) | state | 77.2; 91.6, 94.2, 98.8, 106 | 73.9-79.8 (start/end rough); 87-111.9 (start/end rough) |
| R14 | E1 (adult) sitting on E7 (mat) | state | 77.2; 91.6; 98.8, 106, 117.8, 118, 121.2, 124.6, 127.8, 129.6, 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 73.9-79.8 (start/end rough); 87-92.9 (start/end rough); 96.5-176.8 (start/end rough) |
| R15 | E4 (others) on E6 (tray) | state | 0; 77.2; 131.2, 134.4, 137.8, 141, 141.2, 153, 164.8, 165, 168, 170.8, 173.6, 176.6 | 0-1.2 (start/end rough); 47-99.2 (start/end rough); 130.4-176.8 (confirmed) |

**Still open:** R1 0-0 s (start/end rough); R1 11.8-11.8 s (start/end rough); R1 35.4-58.8 s (start/end rough); R6 0-16.8 s (start/end rough); R6 121.2-129.6 s (start/end rough); R6 176.6-176.6 s (start/end rough); R8 2.4-16.8 s (start/end rough); R8 121.2-121.2 s (seen once); R8 124.6-124.6 s (seen once); R8 127.8-129.6 s (start/end rough); R9 7.2-14.4 s (start/end rough); R9 19.2-24 s (start/end rough); R9 35.4-35.4 s (seen once); R9 47-47 s (seen once); R9 58.8-58.8 s (seen once); R9 70-70 s (seen once); R9 77.2-77.2 s (seen once); R9 82.4-84.4 s (start/end rough); R9 91.6-94.2 s (start/end rough); R9 124.6-124.6 s (seen once); R9 127.8-129.6 s (start/end rough); R10 4.8-24 s (start/end rough); R10 35.4-35.4 s (seen once); R10 47-47 s (seen once); R10 58.8-58.8 s (seen once); R10 70-70.6 s (start/end rough); R10 77.2-77.2 s (seen once); R10 82.4-82.4 s (seen once); R10 91.6-94.2 s (start/end rough); R10 118-118 s (seen once); R10 124.6-124.6 s (seen once); R10 127.8-129.6 s (start/end rough); R10 134.4-134.4 s (seen once); R10 137.8-137.8 s (seen once); R10 141-141.2 s (start/end rough); R10 153-153 s (seen once); R10 164.8-173.6 s (start/end rough); R11 19.2-24 s (start/end rough); R11 35.4-35.4 s (seen once); R11 47-47 s (seen once); R11 58.8-58.8 s (seen once); R11 70-70.6 s (start/end rough); R11 77.2-77.2 s (seen once); R11 82.4-84.4 s (start/end rough); R11 91.6-94.2 s (start/end rough); R11 98.8-98.8 s (seen once); R11 106-106 s (seen once); R11 117.8-118 s (start/end rough); R11 131.2-131.2 s (seen once); R11 134.4-134.4 s (seen once); R11 137.8-137.8 s (seen once); R11 141-141.2 s (start/end rough); R11 153-153 s (seen once); R11 164.8-173.6 s (start/end rough); R12 2.4-2.4 s (start/end rough); R12 16.8-19.2 s (start/end rough); R12 70-70.6 s (start/end rough); R13 77.2-77.2 s (start/end rough); R13 91.6-106 s (start/end rough); R14 77.2-77.2 s (start/end rough); R14 91.6-91.6 s (start/end rough); R14 98.8-176.6 s (start/end rough); R15 0-0 s (start/end rough); R15 77.2-77.2 s (start/end rough)

**Budget after:** 1 look(s) and 26 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| adult **standing on** floor | 0-1.2, 10.7-11.9, 22.6-23.8, 29.7-64.4 |
| glasses **hanging from** adult | 0-176.8 |
| cloth **on** floor | 0-176.8 |
| mat **on** cloth | 0-176.8 |
| can **on** mat | 0-176.8 |
| brush **on** can | 0-18, 119.6-130.4, 175.1-176.8 |
| tray **on** cloth | 0-176.8 |
| adult **holding** others | 1.2-47, 99.2-130.4 |
| adult **touching** door | 6-15.6, 18-70.3, 73.9-96.5, 122.9-130.4 |
| adult **painting** door | 3.6-96.5, 117.9-119.6, 122.9-130.4, 132.8-175.1 |
| adult **holding** brush | 18-119.6, 130.4-175.1 |
| adult **standing on** cloth | 1.2-3.6, 15.6-21.4, 64.4-73.9 |
| adult **sitting on** cloth | 73.9-79.8, 87-111.9 |
| adult **sitting on** mat | 73.9-79.8, 87-92.9, 96.5-176.8 |
| others **on** tray | 0-1.2, 47-99.2, 130.4-176.8 |


## Human labels against what V7 wrote

**Human relations: 8. Right: strict 3 of 8, lenient 6 of 8. V7 wrote 15 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **holding** brush | 1.4-17.8, 120.6-131 | (adult **holding** brush) | 18-119.6, 130.4-175.1 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 2 | adult **holding** door | 3.6-97.2, 123-130.6 | adult **touching** door | 6-15.6, 18-70.3, 73.9-96.5, 122.9-130.4 | 0.91 | no | yes | strict no: different words (predicate 'holding' vs 'touching'); lenient yes |
| 3 | adult **brushing** door | 4.6-17.2, 19.4-38.6, 41-71.4, 74.8-98, 99.4-119.4, 123-130.4, 132.6-174.4 | adult **painting** door | 3.6-96.5, 117.9-119.6, 122.9-130.4, 132.8-175.1 | 0.82 | no | yes | strict no: different words (predicate 'brushing' vs 'painting'); lenient yes |
| 4 | brush **in** can | 39.2-40.6, 73.2-74.2, 98.2-98.8, 131.8-132.6 | (brush **on** can) | 0-18, 119.6-130.4, 175.1-176.8 | 0.00 | no | no | words: predicate 'in' vs 'on' rejected by the judge |
| 5 | adult **holding** brush | 18.4-120.6, 130.8-175.8 | adult **holding** brush | 18-119.6, 130.4-175.1 | 0.98 | yes | yes | - |
| 6 | can **on** mat | 0-176.8 | can **on** mat | 0-176.8 | 1.00 | yes | yes | - |
| 7 | mat **on** ground | 0-176.8 | cloth **on** floor | 0-176.8 | 1.00 | no | yes | strict no: different words (subject 'mat' vs 'cloth'; object 'ground' vs 'floor'); lenient yes |
| 8 | adult **sitting on** mat | 0-176.8 | adult **sitting on** mat | 73.9-79.8, 87-92.9, 96.5-176.8 | 0.52 | yes | yes | - |

**Written by V7 but not in the human labels (9):** adult standing on floor (0-1.2, 10.7-11.9, 22.6-23.8, 29.7-64.4); glasses hanging from adult (0-176.8); mat on cloth (0-176.8); brush on can (0-18, 119.6-130.4, 175.1-176.8); tray on cloth (0-176.8); adult holding others (1.2-47, 99.2-130.4); adult standing on cloth (1.2-3.6, 15.6-21.4, 64.4-73.9); adult sitting on cloth (73.9-79.8, 87-111.9); others on tray (0-1.2, 47-99.2, 130.4-176.8)

# 6e0a6558-c212-4cab-b374-007671edb59c_1 (ego4d, 74.0 s)

![Change map and looks for 6e0a6558-c212-4cab-b374-007671edb59c_1](v7_pilot_maps/6e0a6558-c212-4cab-b374-007671edb59c_1.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 3 6 44 64 67 73.8
- weak peaks (s): 9 21
- quiet stretches: 23-41 s
- scene cuts (s): 73.8

### Step 2. The code prepares the start

- backbone frames (s): 0, 8.2, 16.4, 24.6, 32.8, 41, 49.2, 57.4, 65.6, 73.8
- budget: 4 looks and 46 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (10):** 0, 8.2, 16.4, 24.6, 32.8, 41, 49.2, 57.4, 65.6, 73.8 s  (reported back: 10; reply parsed: True)

**New entities:** E1 = adult (person wearing black pants and black shoes); E2 = floor (tiled floor); E3 = mop (mop with silver and blue handle); E4 = bucket (white and blue spin mop bucket); E5 = sink (white utility sink with metal rim); E6 = faucet (silver faucet on the sink); E7 = mop (mop with green handle); E8 = door (dark brown door)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 | E1 standing on E2; E3 on E2; E4 on E2 | E1 holding E3; E1 cleaning E2 | - |
| 8.2 | E1 E2 E3 E4 E8 | E1 standing on E2; E4 on E2 | E1 holding E3; E1 walking on E2 | - |
| 16.4 | E1 E2 E4 E5 E6 E7 | E1 standing on E2; E4 on E2; E6 on E5; E7 in E5 | E1 holding E7 | - |
| 24.6 | E1 E2 E4 E5 E6 E7 | E1 standing on E2; E4 on E2; E6 on E5; E7 in E5 | E1 holding E7 | - |
| 32.8 | E1 E2 E4 E5 E6 E7 | E1 standing on E2; E4 on E2; E6 on E5; E7 in E5 | E1 holding E7 | - |
| 41.0 | E1 E2 E4 E5 E7 | E1 standing on E2; E4 on E2; E7 in E5 | E1 holding E7 | - |
| 49.2 | E1 E2 E4 E5 E7 | E1 standing on E2; E4 on E2; E7 in E5 | E1 touching E4 | - |
| 57.4 | E1 E2 E5 E6 E7 | E1 standing on E2; E6 on E5; E7 in E5 | E1 touching E6 | - |
| 65.6 | E1 E2 E8 | E1 standing on E2 | E1 walking on E2 | - |
| 73.8 | E2 E8 | - | - | - |

**Next move:** look: Check strong and weak peaks to bound mopping, rinsing, bucket handling, handwashing, and walking out.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) standing on E2 (floor) | state | 0, 8.2, 16.4, 24.6, 32.8, 41, 49.2, 57.4, 65.6 | 0-69.7 (start/end rough) |
| R2 | E3 (mop) on E2 (floor) | state | 0 | 0-4.1 (start/end rough) |
| R3 | E4 (bucket) on E2 (floor) | state | 0, 8.2, 16.4, 24.6, 32.8, 41, 49.2 | 0-53.3 (start/end rough) |
| R4 | E1 (adult) holding E3 (mop) | action | 0; 8.2 | 0-4.1 (seen once); 4.1-12.3 (seen once) |
| R5 | E1 (adult) cleaning E2 (floor) | action | 0 | 0-4.1 (seen once) |
| R6 | E1 (adult) walking on E2 (floor) | action | 8.2; 65.6 | 4.1-12.3 (seen once); 61.5-69.7 (seen once) |
| R7 | E6 (faucet) on E5 (sink) | state | 16.4, 24.6, 32.8, 57.4 | 12.3-61.5 (start/end rough) |
| R8 | E7 (mop) in E5 (sink) | state | 16.4, 24.6, 32.8, 41, 49.2, 57.4 | 12.3-61.5 (start/end rough) |
| R9 | E1 (adult) holding E7 (mop) | action | 16.4; 24.6; 32.8; 41 | 12.3-32.8 (seen once); 20.5-36.9 (seen once); 28.7-41 (seen once); 36.9-45.1 (seen once) |
| R10 | E1 (adult) touching E4 (bucket) | action | 49.2 | 45.1-53.3 (seen once) |
| R11 | E1 (adult) touching E6 (faucet) | action | 57.4 | 45.1-61.5 (seen once) |

**Still open:** R1 0-65.6 s (start/end rough); R2 0-0 s (start/end rough); R3 0-49.2 s (start/end rough); R4 0-0 s (seen once); R4 8.2-8.2 s (seen once); R5 0-0 s (seen once); R6 8.2-8.2 s (seen once); R6 65.6-65.6 s (seen once); R7 16.4-57.4 s (start/end rough); R8 16.4-57.4 s (start/end rough); R9 16.4-16.4 s (seen once); R9 24.6-24.6 s (seen once); R9 32.8-32.8 s (seen once); R9 41-41 s (seen once); R10 49.2-49.2 s (seen once); R11 57.4-57.4 s (seen once)

**Budget after:** 3 look(s) and 36 frame(s) left

### Look 2 (look)

**Why this look:** Check strong and weak peaks to bound mopping, rinsing, bucket handling, handwashing, and walking out.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 0-10 | 6 | When does E1 stop cleaning E2 with E3 and walk into the utility room? | 0.0-10.0 s, 6 frames |
| B | 14-23 | 5 | When does E1 start holding E7 and put it in E5? | 14.0-23.0 s, 5 frames |
| C | 42-52 | 6 | When does E1 stop holding E7 and touch E4? | 42.0-52.0 s, 6 frames |
| D | 55-69 | 7 | When does E1 wash hands at E6 and walk out? | 55.0-69.0 s, 7 frames |

**Frames shown (24):** 0, 2, 4, 6, 8, 10, 14, 16.2, 18.4, 20.8, 23, 42, 44, 46, 48, 50, 52, 55, 57.4, 59.6, 62, 64.4, 66.6, 69 s  (reported back: 24; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 | E1 standing on E2; E3 on E2; E4 on E2 | E1 holding E3; E1 cleaning E2 | - |
| 2.0 | E1 E2 E3 E4 E8 | E1 standing on E2; E3 on E2; E4 on E2 | E1 holding E3; E1 cleaning E2 | - |
| 4.0 | E1 E2 E4 E8 | E1 standing on E2; E4 on E2 | E1 walking on E2 | - |
| 6.0 | E1 E2 E4 E8 | E1 standing on E2; E4 on E2 | E1 walking on E2 | - |
| 8.0 | E1 E2 E3 E4 E8 | E1 standing on E2; E4 on E2 | E1 holding E3; E1 walking on E2 | - |
| 10.0 | E1 E2 E4 E5 E6 E7 E8 | E1 standing on E2; E6 on E5; E7 in E5 | E1 holding E4; E1 walking on E2 | - |
| 14.0 | E1 E2 E4 E5 E6 E7 | E1 standing on E2; E6 on E5; E7 in E5 | E1 holding E4 | - |
| 16.2 | E1 E2 E4 E5 E6 E7 | E1 standing on E2; E4 on E2; E6 on E5; E7 in E5 | E1 holding E7 | - |
| 18.4 | E1 E2 E4 E5 E6 E7 | E1 standing on E2; E4 on E2; E6 on E5; E7 in E5 | E1 holding E7; E1 touching E4 | - |
| 20.8 | E1 E2 E4 E5 E6 E7 | E1 standing on E2; E4 on E2; E6 on E5; E7 in E5 | E1 holding E7; E1 touching E6 | - |
| 23.0 | E1 E2 E5 E6 E7 | E1 standing on E2; E6 on E5; E7 in E5 | E1 holding E7 | - |
| 42.0 | E1 E2 E4 E5 E6 E7 | E1 standing on E2; E4 on E2; E6 on E5; E7 in E5 | E1 holding E7 | - |
| 44.0 | E1 E2 E4 E8 | E1 standing on E2; E4 on E2 | E1 walking on E2 | - |
| 46.0 | E1 E2 E3 E4 E8 | E1 standing on E2; E3 on E2; E4 on E2 | E1 holding E3; E1 walking on E2 | - |
| 48.0 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 standing on E2; E3 on E2; E4 on E2; E6 on E5; E7 in E5 | E1 holding E3; E1 walking on E2 | - |
| 50.0 | E1 E2 E3 E4 E5 E7 | E1 standing on E2; E3 on E2; E4 on E2; E7 in E5 | E1 touching E4 | - |
| 52.0 | E1 E2 E3 E4 E5 E6 E7 E8 | E1 standing on E2; E4 on E2; E6 on E5; E7 in E5 | E1 holding E3 | - |
| 55.0 | E1 E2 E3 E4 E5 E6 E7 | E1 standing on E2; E3 in E4; E4 on E2; E6 on E5; E7 in E5 | E1 touching E6 | - |
| 57.4 | E1 E2 E5 E6 E7 | E1 standing on E2; E6 on E5; E7 in E5 | E1 touching E6 | - |
| 59.6 | E1 E2 E5 E6 E7 | E1 standing on E2; E6 on E5; E7 in E5 | E1 touching E6 | - |
| 62.0 | E1 E2 E5 E6 E7 | E1 standing on E2; E6 on E5; E7 in E5 | E1 touching E6 | - |
| 64.4 | E1 E2 E5 E6 E7 E8 | E1 standing on E2; E6 on E5; E7 in E5 | - | - |
| 66.6 | E1 E2 E8 | E1 standing on E2 | E1 walking on E2 | - |
| 69.0 | E1 E2 E8 | E1 standing on E2 | E1 walking on E2 | - |

**Next move:** look: Check the end of the video (69-74 s) around the 73.8 s scene cut to close R1 and R6.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) standing on E2 (floor) | state | 0, 2, 4, 6, 8, 8.2, 10, 14, 16.2, 16.4, 18.4, 20.8, 23, 24.6, 32.8, 41, 42, 44, 46, 48, 49.2, 50, 52, 55, 57.4, 59.6, 62, 64.4, 65.6, 66.6, 69 | 0-71.4 (start/end rough) |
| R2 | E3 (mop) on E2 (floor) | state | 0, 2; 46, 48, 50 | 0-5 (start/end rough); 27.1-51 (start/end rough) |
| R3 | E4 (bucket) on E2 (floor) | state | 0, 2, 4, 6, 8, 8.2; 16.2, 16.4, 18.4, 20.8, 24.6, 32.8, 41, 42, 44, 46, 48, 49.2, 50, 52, 55 | 0-9.1 (confirmed); 15.1-56.2 (start/end rough) |
| R4 | E1 (adult) holding E3 (mop) | action | 0, 2; 8, 8.2; 46, 48; 52 | 0-26 (start/end rough); 7-29.1 (start/end rough); 45-49 (confirmed); 51-53.5 (seen once) |
| R5 | E1 (adult) cleaning E2 (floor) | action | 0, 2 | 0-3 (confirmed) |
| R6 | E1 (adult) walking on E2 (floor) | action | 4, 6, 8, 8.2, 10; 44, 46, 48; 65.6, 66.6, 69 | 3-12 (start/end rough); 43-48.6 (confirmed); 65-71.4 (start/end rough) |
| R7 | E6 (faucet) on E5 (sink) | state | 10, 14, 16.2, 16.4, 18.4, 20.8, 23, 24.6, 32.8, 42, 48, 52, 55, 57.4, 59.6, 62, 64.4 | 9.1-65 (confirmed) |
| R8 | E7 (mop) in E5 (sink) | state | 10, 14, 16.2, 16.4, 18.4, 20.8, 23, 24.6, 32.8, 41, 42, 48, 49.2, 50, 52, 55, 57.4, 59.6, 62, 64.4 | 9.1-65 (confirmed) |
| R9 | E1 (adult) holding E7 (mop) | action | 16.2, 16.4, 18.4, 20.8, 23, 24.6; 32.8; 41, 42 | 15.1-36.3 (start/end rough); 23.4-40.4 (seen once); 27.5-45 (start/end rough) |
| R10 | E1 (adult) touching E4 (bucket) | action | 18.4; 49.2, 50 | 17.4-19.6 (seen once); 48.6-51 (confirmed) |
| R11 | E1 (adult) touching E6 (faucet) | action | 20.8; 55, 57.4, 59.6, 62 | 19.6-21.9 (seen once); 53.5-63.2 (start/end rough) |
| R12 | E1 (adult) holding E4 (bucket) | action | 10; 14 | 9.1-13.1 (seen once); 11.1-15.1 (seen once) |
| R13 | E3 (mop) in E4 (bucket) | state | 55 | 53.5-56.2 (start/end rough) |

**Still open:** R1 0-69 s (start/end rough); R2 0-2 s (start/end rough); R2 46-50 s (start/end rough); R3 16.2-55 s (start/end rough); R4 0-2 s (start/end rough); R4 8-8.2 s (start/end rough); R4 52-52 s (seen once); R6 4-10 s (start/end rough); R6 65.6-69 s (start/end rough); R9 16.2-24.6 s (start/end rough); R9 32.8-32.8 s (seen once); R9 41-42 s (start/end rough); R10 18.4-18.4 s (seen once); R11 20.8-20.8 s (seen once); R11 55-62 s (start/end rough); R12 10-10 s (seen once); R12 14-14 s (seen once); R13 55-55 s (start/end rough)

**Budget after:** 2 look(s) and 12 frame(s) left

### Look 3 (look)

**Why this look:** Check the end of the video (69-74 s) around the 73.8 s scene cut to close R1 and R6.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 69-73.8 | 4 | Does E1 keep walking on E2 until the end of the video? | 69.0-74.0 s, 4 frames |

**Frames shown (4):** 69, 70.6, 72.2, 73.8 s  (reported back: 4; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 69.0 | E1 E2 E8 | E1 standing on E2 | E1 walking on E2 | - |
| 70.6 | E1 E2 E8 | E1 standing on E2 | E1 touching E8; E1 opening E8 | - |
| 72.2 | E2 E8 | - | - | - |
| 73.8 | E2 E8 | - | - | - |

**Accepted without looking again:** R10: brief touch on bucket at 18.4 s; R11: brief touch on faucet at 20.8 s; R12: brief holds on bucket at 10 s and 14 s

**Next move:** answer: We have covered the end of the video (E1 walks on E2, opens E8 at 70.6 s, and exits) and resolved the main timeline.

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E1 (adult) standing on E2 (floor) | state | 0, 2, 4, 6, 8, 8.2, 10, 14, 16.2, 16.4, 18.4, 20.8, 23, 24.6, 32.8, 41, 42, 44, 46, 48, 49.2, 50, 52, 55, 57.4, 59.6, 62, 64.4, 65.6, 66.6, 69, 70.6 | 0-71.4 (confirmed) |
| R2 | E3 (mop) on E2 (floor) | state | 0, 2; 46, 48, 50 | 0-5 (start/end rough); 27.1-51 (start/end rough) |
| R3 | E4 (bucket) on E2 (floor) | state | 0, 2, 4, 6, 8, 8.2; 16.2, 16.4, 18.4, 20.8, 24.6, 32.8, 41, 42, 44, 46, 48, 49.2, 50, 52, 55 | 0-9.1 (confirmed); 15.1-56.2 (start/end rough) |
| R4 | E1 (adult) holding E3 (mop) | action | 0, 2; 8, 8.2; 46, 48; 52 | 0-26 (start/end rough); 7-29.1 (start/end rough); 45-49 (confirmed); 51-53.5 (seen once) |
| R5 | E1 (adult) cleaning E2 (floor) | action | 0, 2 | 0-3 (confirmed) |
| R6 | E1 (adult) walking on E2 (floor) | action | 4, 6, 8, 8.2, 10; 44, 46, 48; 65.6, 66.6, 69 | 3-12 (start/end rough); 43-48.6 (confirmed); 65-69.8 (confirmed) |
| R7 | E6 (faucet) on E5 (sink) | state | 10, 14, 16.2, 16.4, 18.4, 20.8, 23, 24.6, 32.8, 42, 48, 52, 55, 57.4, 59.6, 62, 64.4 | 9.1-65 (confirmed) |
| R8 | E7 (mop) in E5 (sink) | state | 10, 14, 16.2, 16.4, 18.4, 20.8, 23, 24.6, 32.8, 41, 42, 48, 49.2, 50, 52, 55, 57.4, 59.6, 62, 64.4 | 9.1-65 (confirmed) |
| R9 | E1 (adult) holding E7 (mop) | action | 16.2, 16.4, 18.4, 20.8, 23, 24.6; 32.8; 41, 42 | 15.1-36.3 (start/end rough); 23.4-40.4 (seen once); 27.5-45 (start/end rough) |
| R10 | E1 (adult) touching E4 (bucket) | action | 18.4; 49.2, 50 | 17.4-19.6 (seen once); 48.6-51 (confirmed) ACCEPTED: brief touch on bucket at 18.4 s |
| R11 | E1 (adult) touching E6 (faucet) | action | 20.8; 55, 57.4, 59.6, 62 | 19.6-21.9 (seen once); 53.5-63.2 (start/end rough) ACCEPTED: brief touch on faucet at 20.8 s |
| R12 | E1 (adult) holding E4 (bucket) | action | 10; 14 | 9.1-13.1 (seen once); 11.1-15.1 (seen once) ACCEPTED: brief holds on bucket at 10 s and 14 s |
| R13 | E3 (mop) in E4 (bucket) | state | 55 | 53.5-56.2 (start/end rough) |
| R14 | E1 (adult) touching E8 (door) | action | 70.6 | 69.8-71.4 (seen once) |
| R15 | E1 (adult) opening E8 (door) | action | 70.6 | 69.8-71.4 (seen once) |

**Still open:** R2 0-2 s (start/end rough); R2 46-50 s (start/end rough); R3 16.2-55 s (start/end rough); R4 0-2 s (start/end rough); R4 8-8.2 s (start/end rough); R4 52-52 s (seen once); R6 4-10 s (start/end rough); R9 16.2-24.6 s (start/end rough); R9 32.8-32.8 s (seen once); R9 41-42 s (start/end rough); R13 55-55 s (start/end rough); R14 70.6-70.6 s (seen once); R15 70.6-70.6 s (seen once)

**Budget after:** 1 look(s) and 8 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| adult **standing on** floor | 0-71.4 |
| mop **on** floor | 0-5, 27.1-51 |
| bucket **on** floor | 0-9.1, 15.1-56.2 |
| adult **holding** mop | 0-29.1, 45-49, 51-53.5 |
| adult **cleaning** floor | 0-3 |
| adult **walking on** floor | 3-12, 43-48.6, 65-69.8 |
| faucet **on** sink | 9.1-65 |
| mop **in** sink | 9.1-65 |
| adult **holding** mop | 15.1-45 |
| adult **touching** bucket | 17.4-19.6, 48.6-51 |
| adult **touching** faucet | 19.6-21.9, 53.5-63.2 |
| adult **holding** bucket | 9.1-15.1 |
| mop **in** bucket | 53.5-56.2 |
| adult **touching** door | 69.8-71.4 |
| adult **opening** door | 69.8-71.4 |


## Human labels against what V7 wrote

**Human relations: 14. Right: strict 2 of 14, lenient 4 of 14. V7 wrote 15 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | bucket **on** floor | 0-5.4 | (bucket **on** floor) | 0-9.1, 15.1-56.2 | 0.11 | no | no | time: overlap 0.11, needs 0.5 (words accepted) |
| 2 | adult **holding** bucket | 4.8-20, 49-51 | (adult **holding** bucket) | 9.1-15.1 | 0.35 | no | no | time: overlap 0.35, needs 0.5 (words accepted) |
| 3 | adult **holding** mop | 0-9.8, 45.2-54.2 | (adult **holding** mop) | 0-29.1, 45-49, 51-53.5 | 0.42 | no | no | time: overlap 0.42, needs 0.5 (words accepted) |
| 4 | adult **walking on** floor | 2-11.6, 43.2-45.2, 46.4-49, 66.6-70 | adult **walking on** floor | 3-12, 43-48.6, 65-69.8 | 0.76 | yes | yes | - |
| 5 | adult **pouring** bucket | 11.6-15 | adult **holding** bucket | 9.1-15.1 | 0.57 | no | yes | strict no: different words (predicate 'pouring' vs 'holding'); lenient yes |
| 6 | adult **holding** mop | 15-42.8 | adult **holding** mop | 15.1-45 | 0.92 | yes | yes | - |
| 7 | adult **opening** faucet | 20.6-21.6, 54.2-55.2 | (adult **touching** faucet) | 19.6-21.9, 53.5-63.2 | 0.17 | no | no | time: overlap 0.17, needs 0.5 (words accepted) |
| 8 | adult **holding** bag | 22.2-24.2 | (adult **touching** bucket) | 17.4-19.6, 48.6-51 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 9 | adult **cleaning** mop | 24.2-35 | (adult **holding** mop) | 15.1-45 | 0.36 | no | no | words: predicate 'cleaning' vs 'holding' rejected by the judge |
| 10 | adult **touching** faucet | 34.8-36 | (adult **touching** faucet) | 19.6-21.9, 53.5-63.2 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |
| 11 | adult **closing** faucet | 36.6-38.2, 62-63.4 | (adult **touching** faucet) | 19.6-21.9, 53.5-63.2 | 0.09 | no | no | time: overlap 0.09, needs 0.5 (words accepted) |
| 12 | adult **touching** wall | 66.8-68.2 | (adult **walking on** floor) | 3-12, 43-48.6, 65-69.8 | 0.07 | no | no | time: overlap 0.07, needs 0.5 (words accepted) |
| 13 | adult **closing** door | 70-72 | adult **touching** door | 69.8-71.4 | 0.64 | no | yes | strict no: different words (predicate 'closing' vs 'touching'); lenient yes |
| 14 | adult **standing on** floor | 72-73 | (adult **standing on** floor) | 0-71.4 | 0.00 | no | no | time: overlap 0.00, needs 0.5 (words accepted) |

**Written by V7 but not in the human labels (11):** adult standing on floor (0-71.4); mop on floor (0-5, 27.1-51); bucket on floor (0-9.1, 15.1-56.2); adult holding mop (0-29.1, 45-49, 51-53.5); adult cleaning floor (0-3); faucet on sink (9.1-65); mop in sink (9.1-65); adult touching bucket (17.4-19.6, 48.6-51); adult touching faucet (19.6-21.9, 53.5-63.2); mop in bucket (53.5-56.2); adult opening door (69.8-71.4)

# a95dcb11-e878-47c0-9a3a-c2252aae40ba (ego4d, 308.0 s)

![Change map and looks for a95dcb11-e878-47c0-9a3a-c2252aae40ba](v7_pilot_maps/a95dcb11-e878-47c0-9a3a-c2252aae40ba.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 3 6 8 12 19 27 34 37 40 132 135 174 178 184 189 197 232 253 259 294
- weak peaks (s): 267
- quiet stretches: 44-86 s, 98-126 s, 138-162 s, 212-228 s, 271-280 s
- scene cuts (s): 1 2 3 4 5 6 7 8 9 10 11 12 13 14 17 18 19 20 21 22 27 28 29 30 34 35 36 37 38 40 41 42 132 133 134 135 136 137 174 175 177 178 179 180 181 183 184 185 188 189 190 193 194 197 198 231 232 233 248 253 254 259 260 267 268 269 292 293 294 295 296 297 298 300

### Step 2. The code prepares the start

- backbone frames (s): 0, 20.52, 41.04, 61.56, 82.08, 102.6, 123.12, 143.64, 164.16, 184.68, 205.2, 225.72, 246.24, 266.76, 287.28, 307.8
- budget: 4 looks and 72 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (16):** 0, 20.6, 41, 61.6, 82, 102.6, 123.2, 143.6, 164.2, 184.6, 205.2, 225.8, 246.2, 266.8, 287.2, 307.8 s  (reported back: 16; reply parsed: True)

**New entities:** E1 = adult (person in pink shirt and dark shorts); E2 = floor (tiled kitchen floor); E3 = countertop (white kitchen countertop); E4 = board (green cutting board); E5 = knife (kitchen knife with black handle); E6 = sink (metal kitchen sink); E7 = faucet (metal kitchen faucet); E8 = dustbin (small white trash bin); E9 = oven (stainless steel oven); E10 = vegetable (white daikon radish); E11 = others (pink vegetable peeler); E12 = bowl (white bowl)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E2 E3 E4 E5 E6 E7 E8 E9 | E4 on E3; E5 on E4; E7 over E6; E8 on E2 | - | - |
| 20.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 | E1 standing on E2; E4 on E3; E5 on E4; E7 over E6; E8 on E2 | E1 holding E10 | - |
| 41.0 | E1 E2 E8 E9 E11 | E1 standing on E2; E8 on E2 | E1 holding E11 | - |
| 61.6 | E1 E2 E8 E9 E10 E11 | E1 standing on E2; E8 on E2 | E1 holding E10; E1 holding E11; E1 peeling E10 | - |
| 82.0 | E1 E2 E8 E9 E10 E11 | E1 standing on E2; E8 on E2 | E1 holding E10; E1 holding E11; E1 peeling E10 | - |
| 102.6 | E1 E2 E8 E9 E10 E11 | E1 standing on E2; E8 on E2 | E1 holding E10; E1 holding E11; E1 peeling E10 | - |
| 123.2 | E1 E2 E8 E9 E10 E11 | E1 standing on E2; E8 on E2 | E1 holding E10; E1 holding E11; E1 peeling E10 | - |
| 143.6 | E1 E2 E8 E9 E10 E11 | E1 standing on E2; E8 on E2 | E1 holding E10; E1 holding E11; E1 peeling E10 | - |
| 164.2 | E1 E2 E8 E9 E10 E11 | E1 standing on E2; E8 on E2 | E1 holding E10; E1 holding E11; E1 peeling E10 | - |
| 184.6 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E7 over E6; E10 on E4 | E1 holding E10; E1 washing E10 | - |
| 205.2 | E1 E2 E3 E4 E5 E6 E7 E9 E10 E11 | E4 on E3; E11 on E4; E7 over E6; E10 on E4 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 225.8 | E1 E2 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E11 on E4; E7 over E6; E10 on E4 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 246.2 | E1 E2 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E7 over E6; E10 on E4 | - | - |
| 266.8 | E1 E2 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E11 on E4; E7 over E6; E10 on E4 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 287.2 | E1 E2 E3 E4 E5 E6 E7 E9 E10 E11 | E4 on E3; E11 on E4; E7 over E6; E10 on E4 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 307.8 | E1 E2 E3 E4 E5 E6 E7 E9 E10 E11 E12 | E4 on E3; E5 on E4; E11 on E4; E7 over E6; E10 on E4; E12 on E3 | E1 holding E10; E1 touching E12 | - |

**Next move:** look: Refine boundaries of washing E10, cutting E10, and putting E10 into E12.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E4 (board) on E3 (countertop) | state | 0, 20.6, 184.6, 205.2, 225.8, 246.2, 266.8, 287.2, 307.8 | 0-308 (confirmed) |
| R2 | E5 (knife) on E4 (board) | state | 0, 20.6, 184.6; 246.2; 307.8 | 0-194.9 (start/end rough); 236-256.5 (start/end rough); 297.5-308 (start/end rough) |
| R3 | E7 (faucet) over E6 (sink) | state | 0, 20.6, 184.6, 205.2, 225.8, 246.2, 266.8, 287.2, 307.8 | 0-308 (confirmed) |
| R4 | E8 (dustbin) on E2 (floor) | state | 0, 20.6, 41, 61.6, 82, 102.6, 123.2, 143.6, 164.2 | 0-174.4 (start/end rough) |
| R5 | E1 (adult) standing on E2 (floor) | state | 20.6, 41, 61.6, 82, 102.6, 123.2, 143.6, 164.2 | 10.3-184.7 (start/end rough) |
| R6 | E1 (adult) holding E10 (vegetable) | action | 20.6; 61.6; 82; 102.6; 123.2; 143.6; 164.2; 184.6; 307.8 | 10.3-112.9 (seen once); 51.3-133.4 (seen once); 71.8-143.6 (seen once); 92.3-153.9 (seen once); 112.9-164.2 (seen once); 133.4-174.4 (seen once); 153.9-184.7 (seen once); 174.4-194.9 (seen once); 297.5-308 (seen once) |
| R7 | E1 (adult) holding E11 (others) | action | 41; 61.6; 82; 102.6; 123.2; 143.6; 164.2 | 30.8-112.8 (seen once); 51.3-123.1 (seen once); 71.8-133.3 (seen once); 92.3-143.6 (seen once); 112.9-153.9 (seen once); 133.4-164.1 (seen once); 153.9-174.4 (seen once) |
| R8 | E1 (adult) peeling E10 (vegetable) | action | 61.6; 82; 102.6; 123.2; 143.6; 164.2 | 41.1-123.1 (seen once); 51.3-133.3 (seen once); 61.6-143.6 (seen once); 71.9-153.9 (seen once); 82.1-164.1 (seen once); 92.4-174.4 (seen once) |
| R9 | E11 (others) on E4 (board) | state | 184.6, 205.2, 225.8, 246.2, 266.8, 287.2, 307.8 | 174.4-308 (start/end rough) |
| R10 | E10 (vegetable) on E4 (board) | state | 184.6, 205.2, 225.8, 246.2, 266.8, 287.2, 307.8 | 102.6-308 (start/end rough) |
| R11 | E1 (adult) washing E10 (vegetable) | action | 184.6 | 174.4-194.9 (seen once) |
| R12 | E1 (adult) holding E5 (knife) | action | 205.2; 225.8; 266.8; 287.2 | 194.9-225.7 (seen once); 205.2-236 (seen once); 256.5-287.3 (seen once); 266.7-297.5 (seen once) |
| R13 | E1 (adult) touching E10 (vegetable) | action | 205.2; 225.8; 266.8; 287.2 | 194.9-225.7 (seen once); 205.2-236 (seen once); 256.5-287.3 (seen once); 266.7-297.5 (seen once) |
| R14 | E1 (adult) cutting E10 (vegetable) | action | 205.2; 225.8; 266.8; 287.2 | 194.9-225.7 (seen once); 205.2-236 (seen once); 256.5-287.3 (seen once); 266.7-297.5 (seen once) |
| R15 | E12 (bowl) on E3 (countertop) | state | 307.8 | 297.5-308 (start/end rough) |
| R16 | E1 (adult) touching E12 (bowl) | action | 307.8 | 297.5-308 (seen once) |

**Still open:** R2 0-184.6 s (start/end rough); R2 246.2-246.2 s (start/end rough); R2 307.8-307.8 s (start/end rough); R4 0-164.2 s (start/end rough); R5 20.6-164.2 s (start/end rough); R6 20.6-20.6 s (seen once); R6 61.6-61.6 s (seen once); R6 82-82 s (seen once); R6 102.6-102.6 s (seen once); R6 123.2-123.2 s (seen once); R6 143.6-143.6 s (seen once); R6 164.2-164.2 s (seen once); R6 184.6-184.6 s (seen once); R6 307.8-307.8 s (seen once); R7 41-41 s (seen once); R7 61.6-61.6 s (seen once); R7 82-82 s (seen once); R7 102.6-102.6 s (seen once); R7 123.2-123.2 s (seen once); R7 143.6-143.6 s (seen once); R7 164.2-164.2 s (seen once); R8 61.6-61.6 s (seen once); R8 82-82 s (seen once); R8 102.6-102.6 s (seen once); R8 123.2-123.2 s (seen once); R8 143.6-143.6 s (seen once); R8 164.2-164.2 s (seen once); R9 184.6-307.8 s (start/end rough); R10 184.6-307.8 s (start/end rough); R11 184.6-184.6 s (seen once); R12 205.2-205.2 s (seen once); R12 225.8-225.8 s (seen once); R12 266.8-266.8 s (seen once); R12 287.2-287.2 s (seen once); R13 205.2-205.2 s (seen once); R13 225.8-225.8 s (seen once); R13 266.8-266.8 s (seen once); R13 287.2-287.2 s (seen once); R14 205.2-205.2 s (seen once); R14 225.8-225.8 s (seen once); R14 266.8-266.8 s (seen once); R14 287.2-287.2 s (seen once); R15 307.8-307.8 s (start/end rough); R16 307.8-307.8 s (seen once)

**Budget after:** 3 look(s) and 56 frame(s) left

### Look 2 (look)

**Why this look:** Refine boundaries of washing E10, cutting E10, and putting E10 into E12.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 173-184 | 5 | When does E1 stop peeling and start washing E10? | 173.0-184.0 s, 5 frames |
| B | 188-200 | 5 | When does E1 stop washing E10 and start cutting E10? | 188.0-200.0 s, 5 frames |
| C | 231-261 | 6 | When does E1 pause and resume cutting E10? | 231.0-261.0 s, 6 frames |
| D | 292-302 | 5 | When does E1 stop cutting E10 and start putting E10 into E12? | 292.0-302.0 s, 5 frames |

**Frames shown (21):** 173, 175.8, 178.4, 181.2, 184, 188, 191, 194, 197, 200, 231, 237, 243, 249, 255, 261, 292, 294.4, 297, 299.6, 302 s  (reported back: 21; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 173.0 | E1 E2 E8 E9 E10 E11 | E8 on E2; E1 standing on E2 | E1 holding E10; E1 holding E11 | - |
| 175.8 | E1 E2 E8 E9 E10 E11 | E8 on E2; E1 standing on E2 | E1 holding E10; E1 holding E11 | - |
| 178.4 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 | E4 on E3; E5 on E4; E7 over E6; E8 on E2; E10 on E4; E1 standing on E2 | E1 holding E11 | - |
| 181.2 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E5 on E4; E7 over E6; E10 on E4; E11 on E4 | E1 holding E10; E1 washing E10 | - |
| 184.0 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 | E4 on E3; E5 on E4; E7 over E6; E8 on E2; E10 on E4; E11 on E4 | E1 touching E10 | - |
| 188.0 | E1 E2 E3 E4 E5 E6 E7 E9 E10 E11 | E4 on E3; E5 on E4; E7 over E6; E10 on E4; E11 on E4 | E1 holding E10 | - |
| 191.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E7 over E6; E10 on E4; E11 on E4 | E1 holding E5; E1 touching E10 | - |
| 194.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E7 over E6; E10 on E4; E11 on E4 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 197.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E7 over E6; E10 on E4; E11 on E4 | E1 holding E5; E1 holding E10 | - |
| 200.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E7 over E6; E10 on E4; E11 on E4 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 231.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E7 over E6; E10 on E4; E11 on E4 | E1 holding E5; E1 touching E10 | - |
| 237.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E5 on E4; E7 over E6; E10 on E4; E11 on E4 | E1 holding E10 | - |
| 243.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E5 on E4; E7 over E6; E10 on E4; E11 on E4 | E1 holding E10 | - |
| 249.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E7 over E6; E10 on E4; E11 on E4 | E1 holding E5; E1 touching E10 | - |
| 255.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E7 over E6; E10 on E4; E11 on E4 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 261.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E7 over E6; E10 on E4; E11 on E4 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 292.0 | E1 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E7 over E6; E10 on E4; E11 on E4 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 294.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E4 on E3; E5 on E4; E7 over E6; E8 on E2; E10 on E4; E11 on E4; E1 standing on E2 | E1 touching E3 | - |
| 297.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E4 on E3; E5 on E4; E7 over E6; E8 on E2; E10 on E4; E11 on E4 | E1 holding E12 | - |
| 299.6 | E1 E3 E4 E5 E6 E7 E10 E11 E12 | E4 on E3; E5 on E4; E7 over E6; E10 on E4; E11 on E4; E12 on E3 | E1 touching E10 | - |
| 302.0 | E1 E3 E4 E5 E6 E7 E10 E11 E12 | E4 on E3; E5 on E4; E7 over E6; E10 on E4; E11 on E4; E12 on E3 | E1 touching E12 | - |

**Next move:** look: Check the strong peaks at 0-42 s to resolve when E1 enters, starts holding E10, holding E11, and peeling E10.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E4 (board) on E3 (countertop) | state | 0, 20.6, 178.4, 181.2, 184, 184.6, 188, 191, 194, 197, 200, 205.2, 225.8, 231, 237, 243, 246.2, 249, 255, 261, 266.8, 287.2, 292, 294.4, 297, 299.6, 302, 307.8 | 0-308 (confirmed) |
| R2 | E5 (knife) on E4 (board) | state | 0, 20.6, 178.4, 181.2, 184, 184.6, 188; 237, 243, 246.2; 294.4, 297, 299.6, 302, 307.8 | 0-189.5 (start/end rough); 234-247.6 (start/end rough); 293.2-308 (start/end rough) |
| R3 | E7 (faucet) over E6 (sink) | state | 0, 20.6, 178.4, 181.2, 184, 184.6, 188, 191, 194, 197, 200, 205.2, 225.8, 231, 237, 243, 246.2, 249, 255, 261, 266.8, 287.2, 292, 294.4, 297, 299.6, 302, 307.8 | 0-308 (confirmed) |
| R4 | E8 (dustbin) on E2 (floor) | state | 0, 20.6, 41, 61.6, 82, 102.6, 123.2, 143.6, 164.2, 173, 175.8, 178.4, 184, 294.4, 297 | 0-298.3 (start/end rough) |
| R5 | E1 (adult) standing on E2 (floor) | state | 20.6, 41, 61.6, 82, 102.6, 123.2, 143.6, 164.2, 173, 175.8, 178.4; 294.4 | 10.3-181.2 (start/end rough); 290.8-295.7 (start/end rough) |
| R6 | E1 (adult) holding E10 (vegetable) | action | 20.6; 61.6; 82; 102.6; 123.2; 143.6; 164.2; 173, 175.8; 181.2; 184.6; 188; 197; 237; 243; 307.8 | 10.3-99.5 (seen once); 51.3-120 (seen once); 71.8-130.2 (seen once); 92.3-140.5 (seen once); 112.9-150.8 (seen once); 133.4-161 (seen once); 153.9-171.3 (seen once); 168.6-177.1 (start/end rough); 179.8-182.6 (seen once); 184.3-187.8 (seen once); 186-189.5 (seen once); 195.5-198.5 (seen once); 234-241.6 (seen once); 237-244.6 (seen once); 304.9-308 (seen once) |
| R7 | E1 (adult) holding E11 (others) | action | 41; 61.6; 82; 102.6; 123.2; 143.6; 164.2; 173, 175.8, 178.4 | 30.8-111.1 (seen once); 51.3-121.4 (seen once); 71.8-131.6 (seen once); 92.3-141.9 (seen once); 112.9-152.2 (seen once); 133.4-162.4 (seen once); 153.9-172.7 (seen once); 168.6-179.8 (start/end rough) |
| R8 | E1 (adult) peeling E10 (vegetable) | action | 61.6; 82; 102.6; 123.2; 143.6; 164.2 | 41.1-117.3 (seen once); 51.3-127.5 (seen once); 61.6-137.8 (seen once); 71.9-148.1 (seen once); 82.1-158.3 (seen once); 92.4-168.6 (seen once) |
| R9 | E11 (others) on E4 (board) | state | 181.2, 184, 184.6, 188, 191, 194, 197, 200, 205.2, 225.8, 231, 237, 243, 246.2, 249, 255, 261, 266.8, 287.2, 292, 294.4, 297, 299.6, 302, 307.8 | 179.8-308 (start/end rough) |
| R10 | E10 (vegetable) on E4 (board) | state | 178.4, 181.2, 184, 184.6, 188, 191, 194, 197, 200, 205.2, 225.8, 231, 237, 243, 246.2, 249, 255, 261, 266.8, 287.2, 292, 294.4, 297, 299.6, 302, 307.8 | 99.5-308 (start/end rough) |
| R11 | E1 (adult) washing E10 (vegetable) | action | 181.2; 184.6 | 179.8-182.6 (seen once); 184.3-186.3 (seen once) |
| R12 | E1 (adult) holding E5 (knife) | action | 191, 194, 197, 200; 205.2; 225.8; 231; 249; 255; 261; 266.8; 287.2; 292 | 189.5-218.5 (start/end rough); 196.6-221.1 (seen once); 206.9-231.4 (seen once); 209.5-234 (seen once); 247.6-271.7 (seen once); 250.6-274.7 (seen once); 253.6-277.7 (seen once); 256.5-280.6 (seen once); 266.7-290.8 (seen once); 269.1-293.2 (seen once) |
| R13 | E1 (adult) touching E10 (vegetable) | action | 184; 191, 194; 200; 205.2; 225.8; 231; 249; 255; 261; 266.8; 287.2; 292; 299.6 | 182.6-184.3 (seen once); 189.5-195.5 (start/end rough); 198.5-218.5 (seen once); 201.1-221.1 (seen once); 211.4-231.4 (seen once); 214-234 (seen once); 247.6-271.7 (seen once); 250.6-274.7 (seen once); 253.6-277.7 (seen once); 256.5-280.6 (seen once); 266.7-290.8 (seen once); 269.1-293.2 (seen once); 298.3-300.8 (seen once) |
| R14 | E1 (adult) cutting E10 (vegetable) | action | 194; 200; 205.2; 225.8; 255; 261; 266.8; 287.2; 292 | 192.5-195.5 (seen once); 198.5-215.5 (seen once); 201.1-218.1 (seen once); 211.4-228.4 (seen once); 252-274.7 (seen once); 255-277.7 (seen once); 257.9-280.6 (seen once); 268.1-290.8 (seen once); 270.5-293.2 (seen once) |
| R15 | E12 (bowl) on E3 (countertop) | state | 299.6, 302, 307.8 | 298.3-308 (start/end rough) |
| R16 | E1 (adult) touching E12 (bowl) | action | 302; 307.8 | 300.8-304.9 (seen once); 303.7-308 (seen once) |
| R17 | E1 (adult) touching E3 (countertop) | action | 294.4 | 293.2-295.7 (seen once) |
| R18 | E1 (adult) holding E12 (bowl) | action | 297 | 295.7-298.3 (seen once) |

**Still open:** R2 0-188 s (start/end rough); R2 237-246.2 s (start/end rough); R2 294.4-307.8 s (start/end rough); R4 0-297 s (start/end rough); R5 20.6-178.4 s (start/end rough); R5 294.4-294.4 s (start/end rough); R6 20.6-20.6 s (seen once); R6 61.6-61.6 s (seen once); R6 82-82 s (seen once); R6 102.6-102.6 s (seen once); R6 123.2-123.2 s (seen once); R6 143.6-143.6 s (seen once); R6 164.2-164.2 s (seen once); R6 173-175.8 s (start/end rough); R6 181.2-181.2 s (seen once); R6 184.6-184.6 s (seen once); R6 188-188 s (seen once); R6 197-197 s (seen once); R6 237-237 s (seen once); R6 243-243 s (seen once); R6 307.8-307.8 s (seen once); R7 41-41 s (seen once); R7 61.6-61.6 s (seen once); R7 82-82 s (seen once); R7 102.6-102.6 s (seen once); R7 123.2-123.2 s (seen once); R7 143.6-143.6 s (seen once); R7 164.2-164.2 s (seen once); R7 173-178.4 s (start/end rough); R8 61.6-61.6 s (seen once); R8 82-82 s (seen once); R8 102.6-102.6 s (seen once); R8 123.2-123.2 s (seen once); R8 143.6-143.6 s (seen once); R8 164.2-164.2 s (seen once); R9 181.2-307.8 s (start/end rough); R10 178.4-307.8 s (start/end rough); R11 181.2-181.2 s (seen once); R11 184.6-184.6 s (seen once); R12 191-200 s (start/end rough); R12 205.2-205.2 s (seen once); R12 225.8-225.8 s (seen once); R12 231-231 s (seen once); R12 249-249 s (seen once); R12 255-255 s (seen once); R12 261-261 s (seen once); R12 266.8-266.8 s (seen once); R12 287.2-287.2 s (seen once); R12 292-292 s (seen once); R13 184-184 s (seen once); R13 191-194 s (start/end rough); R13 200-200 s (seen once); R13 205.2-205.2 s (seen once); R13 225.8-225.8 s (seen once); R13 231-231 s (seen once); R13 249-249 s (seen once); R13 255-255 s (seen once); R13 261-261 s (seen once); R13 266.8-266.8 s (seen once); R13 287.2-287.2 s (seen once); R13 292-292 s (seen once); R13 299.6-299.6 s (seen once); R14 194-194 s (seen once); R14 200-200 s (seen once); R14 205.2-205.2 s (seen once); R14 225.8-225.8 s (seen once); R14 255-255 s (seen once); R14 261-261 s (seen once); R14 266.8-266.8 s (seen once); R14 287.2-287.2 s (seen once); R14 292-292 s (seen once); R15 299.6-307.8 s (start/end rough); R16 302-302 s (seen once); R16 307.8-307.8 s (seen once); R17 294.4-294.4 s (seen once); R18 297-297 s (seen once)

**Budget after:** 2 look(s) and 35 frame(s) left

### Look 3 (look)

**Why this look:** Check the strong peaks at 0-42 s to resolve when E1 enters, starts holding E10, holding E11, and peeling E10.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 0-22 | 6 | When does E1 enter, stand on E2, and start holding E10? | 0.0-22.0 s, 6 frames |
| B | 25-42 | 6 | When does E1 start holding E11 and peeling E10? | 25.0-42.0 s, 6 frames |

**Frames shown (12):** 0, 4.4, 8.8, 13.2, 17.6, 22, 25, 28.4, 31.8, 35.2, 38.6, 42 s  (reported back: 12; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E2 E3 E4 E5 E6 E7 E8 E9 | E4 on E3; E5 on E4; E7 over E6; E8 on E2 | - | - |
| 4.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 | E1 standing on E2; E4 on E3; E5 on E4; E7 over E6; E8 on E2 | - | - |
| 8.8 | E2 E3 E4 E5 E6 E7 E8 E9 | E4 on E3; E5 on E4; E7 over E6; E8 on E2 | - | - |
| 13.2 | E1 E2 E3 E8 | E1 standing on E2; E8 on E2 | - | - |
| 17.6 | E1 E2 E3 E8 E10 | E1 standing on E2; E8 on E2 | E1 holding E10 | - |
| 22.0 | E1 E2 E3 E4 E5 E6 E8 E10 | E1 standing on E2; E4 on E3; E5 on E4; E8 on E2 | E1 holding E10 | - |
| 25.0 | E1 E2 E3 E4 E5 E6 E7 E8 E10 | E1 standing on E2; E4 on E3; E5 on E4; E7 over E6; E8 on E2 | E1 holding E10 | - |
| 28.4 | E1 E2 E3 E4 E5 E6 E7 E10 E11 | E1 standing on E2; E4 on E3; E5 on E4; E7 over E6; E10 on E4 | E1 holding E10 | - |
| 31.8 | E1 E2 E3 E4 E5 E6 E7 E10 | E1 standing on E2; E4 on E3; E7 over E6; E10 on E4 | E1 holding E5; E1 holding E10; E1 cutting E10 | - |
| 35.2 | E1 E2 E3 E4 E5 E6 E7 E8 E10 | E1 standing on E2; E4 on E3; E7 over E6; E8 on E2; E10 on E4 | E1 holding E5 | - |
| 38.6 | E1 E2 E3 E4 E5 E6 E7 E11 | E1 standing on E2; E4 on E3; E5 on E4; E7 over E6 | E1 touching E11 | - |
| 42.0 | E1 E2 E8 E9 E10 E11 | E1 standing on E2; E8 on E2 | E1 holding E10; E1 holding E11 | - |

**Next move:** look: Use the final look to refine key open boundaries: the transition from peeling to washing and cutting (172-192 s), the mid-cutting pause (235-250 s), and the end of cutting with bowl E12 (290-308 s).

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E4 (board) on E3 (countertop) | state | 0, 4.4, 8.8, 20.6, 22, 25, 28.4, 31.8, 35.2, 38.6, 178.4, 181.2, 184, 184.6, 188, 191, 194, 197, 200, 205.2, 225.8, 231, 237, 243, 246.2, 249, 255, 261, 266.8, 287.2, 292, 294.4, 297, 299.6, 302, 307.8 | 0-308 (confirmed) |
| R2 | E5 (knife) on E4 (board) | state | 0, 4.4, 8.8, 20.6, 22, 25, 28.4; 38.6, 178.4, 181.2, 184, 184.6, 188; 237, 243, 246.2; 294.4, 297, 299.6, 302, 307.8 | 0-30.1 (start/end rough); 36.9-189.5 (start/end rough); 234-247.6 (start/end rough); 293.2-308 (start/end rough) |
| R3 | E7 (faucet) over E6 (sink) | state | 0, 4.4, 8.8, 20.6, 25, 28.4, 31.8, 35.2, 38.6, 178.4, 181.2, 184, 184.6, 188, 191, 194, 197, 200, 205.2, 225.8, 231, 237, 243, 246.2, 249, 255, 261, 266.8, 287.2, 292, 294.4, 297, 299.6, 302, 307.8 | 0-308 (confirmed) |
| R4 | E8 (dustbin) on E2 (floor) | state | 0, 4.4, 8.8, 13.2, 17.6, 20.6, 22, 25, 35.2, 41, 42, 61.6, 82, 102.6, 123.2, 143.6, 164.2, 173, 175.8, 178.4, 184, 294.4, 297 | 0-298.3 (start/end rough) |
| R5 | E1 (adult) standing on E2 (floor) | state | 4.4, 13.2, 17.6, 20.6, 22, 25, 28.4, 31.8, 35.2, 38.6, 41, 42, 61.6, 82, 102.6, 123.2, 143.6, 164.2, 173, 175.8, 178.4; 294.4 | 2.2-181.2 (start/end rough); 290.8-295.7 (start/end rough) |
| R6 | E1 (adult) holding E10 (vegetable) | action | 17.6, 20.6, 22, 25; 28.4; 31.8; 42; 61.6; 82; 102.6; 123.2; 143.6; 164.2; 173, 175.8; 181.2; 184.6; 188; 197; 237; 243; 307.8 | 15.4-30.1 (start/end rough); 26.7-31.8 (seen once); 30.1-33.5 (seen once); 38.6-110.2 (seen once); 48.4-120 (seen once); 58.6-130.2 (seen once); 68.9-140.5 (seen once); 79.2-150.8 (seen once); 89.4-161 (seen once); 99.7-171.3 (seen once); 104.1-177.1 (start/end rough); 179.8-182.6 (seen once); 184.3-187.8 (seen once); 186-189.5 (seen once); 195.5-198.5 (seen once); 234-241.6 (seen once); 237-244.6 (seen once); 304.9-308 (seen once) |
| R7 | E1 (adult) holding E11 (others) | action | 41, 42; 61.6; 82; 102.6; 123.2; 143.6; 164.2; 173, 175.8, 178.4 | 39.8-111.6 (start/end rough); 50.1-121.4 (seen once); 60.3-131.6 (seen once); 70.6-141.9 (seen once); 80.9-152.2 (seen once); 91.1-162.4 (seen once); 101.4-172.7 (seen once); 105.8-179.8 (start/end rough) |
| R8 | E1 (adult) peeling E10 (vegetable) | action | 61.6; 82; 102.6; 123.2; 143.6; 164.2 | 51.8-117.3 (seen once); 62-127.5 (seen once); 72.3-137.8 (seen once); 82.6-148.1 (seen once); 92.8-158.3 (seen once); 103.1-168.6 (seen once) |
| R9 | E11 (others) on E4 (board) | state | 181.2, 184, 184.6, 188, 191, 194, 197, 200, 205.2, 225.8, 231, 237, 243, 246.2, 249, 255, 261, 266.8, 287.2, 292, 294.4, 297, 299.6, 302, 307.8 | 179.8-308 (start/end rough) |
| R10 | E10 (vegetable) on E4 (board) | state | 28.4, 31.8, 35.2, 178.4, 181.2, 184, 184.6, 188, 191, 194, 197, 200, 205.2, 225.8, 231, 237, 243, 246.2, 249, 255, 261, 266.8, 287.2, 292, 294.4, 297, 299.6, 302, 307.8 | 26.7-308 (start/end rough) |
| R11 | E1 (adult) washing E10 (vegetable) | action | 181.2; 184.6 | 179.8-182.6 (seen once); 184.3-186.3 (seen once) |
| R12 | E1 (adult) holding E5 (knife) | action | 31.8; 35.2; 191, 194, 197, 200; 205.2; 225.8; 231; 249; 255; 261; 266.8; 287.2; 292 | 30.1-35.2 (seen once); 31.8-36.9 (seen once); 189.5-218.5 (start/end rough); 196.6-221.1 (seen once); 206.9-231.4 (seen once); 209.5-234 (seen once); 247.6-271.7 (seen once); 250.6-274.7 (seen once); 253.6-277.7 (seen once); 256.5-280.6 (seen once); 266.7-290.8 (seen once); 269.1-293.2 (seen once) |
| R13 | E1 (adult) touching E10 (vegetable) | action | 184; 191, 194; 200; 205.2; 225.8; 231; 249; 255; 261; 266.8; 287.2; 292; 299.6 | 182.6-184.3 (seen once); 189.5-195.5 (start/end rough); 198.5-218.5 (seen once); 201.1-221.1 (seen once); 211.4-231.4 (seen once); 214-234 (seen once); 247.6-271.7 (seen once); 250.6-274.7 (seen once); 253.6-277.7 (seen once); 256.5-280.6 (seen once); 266.7-290.8 (seen once); 269.1-293.2 (seen once); 298.3-300.8 (seen once) |
| R14 | E1 (adult) cutting E10 (vegetable) | action | 31.8; 194; 200; 205.2; 225.8; 255; 261; 266.8; 287.2; 292 | 30.1-33.5 (seen once); 192.5-195.5 (seen once); 198.5-215.5 (seen once); 201.1-218.1 (seen once); 211.4-228.4 (seen once); 252-274.7 (seen once); 255-277.7 (seen once); 257.9-280.6 (seen once); 268.1-290.8 (seen once); 270.5-293.2 (seen once) |
| R15 | E12 (bowl) on E3 (countertop) | state | 299.6, 302, 307.8 | 298.3-308 (start/end rough) |
| R16 | E1 (adult) touching E12 (bowl) | action | 302; 307.8 | 300.8-304.9 (seen once); 303.7-308 (seen once) |
| R17 | E1 (adult) touching E3 (countertop) | action | 294.4 | 293.2-295.7 (seen once) |
| R18 | E1 (adult) holding E12 (bowl) | action | 297 | 295.7-298.3 (seen once) |
| R19 | E1 (adult) touching E11 (others) | action | 38.6 | 33.5-39.8 (seen once) |

**Still open:** R2 0-28.4 s (start/end rough); R2 38.6-188 s (start/end rough); R2 237-246.2 s (start/end rough); R2 294.4-307.8 s (start/end rough); R4 0-297 s (start/end rough); R5 4.4-178.4 s (start/end rough); R5 294.4-294.4 s (start/end rough); R6 17.6-25 s (start/end rough); R6 28.4-28.4 s (seen once); R6 31.8-31.8 s (seen once); R6 42-42 s (seen once); R6 61.6-61.6 s (seen once); R6 82-82 s (seen once); R6 102.6-102.6 s (seen once); R6 123.2-123.2 s (seen once); R6 143.6-143.6 s (seen once); R6 164.2-164.2 s (seen once); R6 173-175.8 s (start/end rough); R6 181.2-181.2 s (seen once); R6 184.6-184.6 s (seen once); R6 188-188 s (seen once); R6 197-197 s (seen once); R6 237-237 s (seen once); R6 243-243 s (seen once); R6 307.8-307.8 s (seen once); R7 41-42 s (start/end rough); R7 61.6-61.6 s (seen once); R7 82-82 s (seen once); R7 102.6-102.6 s (seen once); R7 123.2-123.2 s (seen once); R7 143.6-143.6 s (seen once); R7 164.2-164.2 s (seen once); R7 173-178.4 s (start/end rough); R8 61.6-61.6 s (seen once); R8 82-82 s (seen once); R8 102.6-102.6 s (seen once); R8 123.2-123.2 s (seen once); R8 143.6-143.6 s (seen once); R8 164.2-164.2 s (seen once); R9 181.2-307.8 s (start/end rough); R10 28.4-307.8 s (start/end rough); R11 181.2-181.2 s (seen once); R11 184.6-184.6 s (seen once); R12 31.8-31.8 s (seen once); R12 35.2-35.2 s (seen once); R12 191-200 s (start/end rough); R12 205.2-205.2 s (seen once); R12 225.8-225.8 s (seen once); R12 231-231 s (seen once); R12 249-249 s (seen once); R12 255-255 s (seen once); R12 261-261 s (seen once); R12 266.8-266.8 s (seen once); R12 287.2-287.2 s (seen once); R12 292-292 s (seen once); R13 184-184 s (seen once); R13 191-194 s (start/end rough); R13 200-200 s (seen once); R13 205.2-205.2 s (seen once); R13 225.8-225.8 s (seen once); R13 231-231 s (seen once); R13 249-249 s (seen once); R13 255-255 s (seen once); R13 261-261 s (seen once); R13 266.8-266.8 s (seen once); R13 287.2-287.2 s (seen once); R13 292-292 s (seen once); R13 299.6-299.6 s (seen once); R14 31.8-31.8 s (seen once); R14 194-194 s (seen once); R14 200-200 s (seen once); R14 205.2-205.2 s (seen once); R14 225.8-225.8 s (seen once); R14 255-255 s (seen once); R14 261-261 s (seen once); R14 266.8-266.8 s (seen once); R14 287.2-287.2 s (seen once); R14 292-292 s (seen once); R15 299.6-307.8 s (start/end rough); R16 302-302 s (seen once); R16 307.8-307.8 s (seen once); R17 294.4-294.4 s (seen once); R18 297-297 s (seen once); R19 38.6-38.6 s (seen once)

**Budget after:** 1 look(s) and 23 frame(s) left

### Look 4 (look)

**Why this look:** Use the final look to refine key open boundaries: the transition from peeling to washing and cutting (172-192 s), the mid-cutting pause (235-250 s), and the end of cutting with bowl E12 (290-308 s).

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 172-192 | 6 | When does E1 stop holding E11, wash E10, and start holding E5 and cutting E10? | 172.0-192.0 s, 6 frames |
| B | 235-250 | 5 | When does E1 hold E10, put E5 on E4, and resume holding E5 and cutting E10? | 235.0-250.0 s, 5 frames |
| C | 290-307.8 | 6 | When does E1 stop cutting E10, put E5 on E4, and interact with E12 and E10? | 290.0-308.0 s, 6 frames |

**Frames shown (17):** 172, 176, 180, 184, 188, 192, 235, 238.8, 242.4, 246.2, 250, 290, 293.6, 297.2, 300.6, 304.2, 307.8 s  (reported back: 17; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 172.0 | E1 E2 E8 E9 E10 E11 | E8 on E2 | E1 holding E10; E1 holding E11 | - |
| 176.0 | E1 E2 E8 E9 E11 | E8 on E2; E1 standing on E2 | E1 holding E11 | - |
| 180.0 | E1 E2 E3 E4 E5 E6 E7 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6 | E1 holding E10 | - |
| 184.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6; E8 on E2 | E1 holding E10 | - |
| 188.0 | E1 E2 E3 E4 E5 E6 E7 E9 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6 | E1 holding E10; E1 washing E10 | - |
| 192.0 | E1 E2 E3 E4 E5 E6 E7 E9 E10 E11 | E4 on E3; E11 on E4; E10 on E4; E7 over E6 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 235.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6; E8 on E2 | E1 holding E10 | - |
| 238.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6; E8 on E2 | E1 holding E10 | - |
| 242.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6; E8 on E2 | E1 holding E10 | - |
| 246.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6; E8 on E2 | E1 holding E10; E1 touching E10 | - |
| 250.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E4 on E3; E11 on E4; E10 on E4; E7 over E6; E8 on E2 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 290.0 | E1 E2 E3 E4 E5 E6 E7 E9 E10 E11 | E4 on E3; E11 on E4; E10 on E4; E7 over E6 | E1 holding E5; E1 touching E10; E1 cutting E10 | - |
| 293.6 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E8 on E2; E1 standing on E2 | - | - |
| 297.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6; E8 on E2 | E1 holding E12 | - |
| 300.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6; E8 on E2; E12 on E3 | E1 holding E10 | - |
| 304.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6; E8 on E2; E12 on E3 | E1 holding E10; E1 touching E10 | - |
| 307.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E4 on E3; E5 on E4; E11 on E4; E10 on E4; E7 over E6; E8 on E2; E12 on E3 | E1 holding E10; E1 touching E12 | - |

**Next move:** answer: All looks are spent and the key transitions in the video have been observed.

**Notebook after look 4:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E4 (board) on E3 (countertop) | state | 0, 4.4, 8.8, 20.6, 22, 25, 28.4, 31.8, 35.2, 38.6, 178.4, 180, 181.2, 184, 184.6, 188, 191, 192, 194, 197, 200, 205.2, 225.8, 231, 235, 237, 238.8, 242.4, 243, 246.2, 249, 250, 255, 261, 266.8, 287.2, 290, 292, 293.6, 294.4, 297, 297.2, 299.6, 300.6, 302, 304.2, 307.8 | 0-308 (confirmed) |
| R2 | E5 (knife) on E4 (board) | state | 0, 4.4, 8.8, 20.6, 22, 25, 28.4; 38.6, 178.4, 180, 181.2, 184, 184.6, 188; 235, 237, 238.8, 242.4, 243, 246.2; 293.6, 294.4, 297, 297.2, 299.6, 300.6, 302, 304.2, 307.8 | 0-30.1 (start/end rough); 36.9-189.5 (start/end rough); 233-247.6 (start/end rough); 292.8-308 (confirmed) |
| R3 | E7 (faucet) over E6 (sink) | state | 0, 4.4, 8.8, 20.6, 25, 28.4, 31.8, 35.2, 38.6, 178.4, 180, 181.2, 184, 184.6, 188, 191, 192, 194, 197, 200, 205.2, 225.8, 231, 235, 237, 238.8, 242.4, 243, 246.2, 249, 250, 255, 261, 266.8, 287.2, 290, 292, 294.4, 297, 297.2, 299.6, 300.6, 302, 304.2, 307.8 | 0-308 (confirmed) |
| R4 | E8 (dustbin) on E2 (floor) | state | 0, 4.4, 8.8, 13.2, 17.6, 20.6, 22, 25, 35.2, 41, 42, 61.6, 82, 102.6, 123.2, 143.6, 164.2, 172, 173, 175.8, 176, 178.4, 184, 235, 238.8, 242.4, 246.2, 250, 293.6, 294.4, 297, 297.2, 300.6, 304.2, 307.8 | 0-308 (confirmed) |
| R5 | E1 (adult) standing on E2 (floor) | state | 4.4, 13.2, 17.6, 20.6, 22, 25, 28.4, 31.8, 35.2, 38.6, 41, 42, 61.6, 82, 102.6, 123.2, 143.6, 164.2; 173, 175.8, 176, 178.4; 293.6, 294.4 | 2.2-168.1 (start/end rough); 172.5-179.2 (confirmed); 291.8-295.7 (start/end rough) |
| R6 | E1 (adult) holding E10 (vegetable) | action | 17.6, 20.6, 22, 25; 28.4; 31.8; 42; 61.6; 82; 102.6; 123.2; 143.6; 164.2; 172, 173, 175.8; 180, 181.2, 184, 184.6; 188; 197; 235, 237, 238.8; 242.4, 243; 246.2; 300.6; 304.2; 307.8 | 15.4-30.1 (start/end rough); 26.7-31.8 (seen once); 30.1-33.5 (seen once); 38.6-110.2 (seen once); 48.4-120 (seen once); 58.6-130.2 (seen once); 68.9-140.5 (seen once); 79.2-150.8 (seen once); 89.4-161 (seen once); 99.7-171.3 (seen once); 103.6-177.1 (start/end rough); 179.2-187.8 (start/end rough); 183.2-189.5 (seen once); 195.5-198.5 (seen once); 233-243.9 (start/end rough); 236.7-246 (start/end rough); 238.6-247.6 (seen once); 300.1-301.3 (seen once); 303.1-306 (seen once); 304.9-308 (seen once) |
| R7 | E1 (adult) holding E11 (others) | action | 41, 42; 61.6; 82; 102.6; 123.2; 143.6; 164.2; 172, 173, 175.8, 176, 178.4 | 39.8-111 (start/end rough); 50.1-120.8 (seen once); 60.3-131 (seen once); 70.6-141.3 (seen once); 80.9-151.6 (seen once); 91.1-161.8 (seen once); 101.4-172.1 (seen once); 105.3-179.2 (start/end rough) |
| R8 | E1 (adult) peeling E10 (vegetable) | action | 61.6; 82; 102.6; 123.2; 143.6; 164.2 | 51.8-116.8 (seen once); 62-127 (seen once); 72.3-137.3 (seen once); 82.6-147.6 (seen once); 92.8-157.8 (seen once); 103.1-168.1 (seen once) |
| R9 | E11 (others) on E4 (board) | state | 180, 181.2, 184, 184.6, 188, 191, 192, 194, 197, 200, 205.2, 225.8, 231, 235, 237, 238.8, 242.4, 243, 246.2, 249, 250, 255, 261, 266.8, 287.2, 290, 292, 293.6, 294.4, 297, 297.2, 299.6, 300.6, 302, 304.2, 307.8 | 179.2-308 (confirmed) |
| R10 | E10 (vegetable) on E4 (board) | state | 28.4, 31.8, 35.2, 178.4, 180, 181.2, 184, 184.6, 188, 191, 192, 194, 197, 200, 205.2, 225.8, 231, 235, 237, 238.8, 242.4, 243, 246.2, 249, 250, 255, 261, 266.8, 287.2, 290, 292, 293.6, 294.4, 297, 297.2, 299.6, 300.6, 302, 304.2, 307.8 | 26.7-308 (start/end rough) |
| R11 | E1 (adult) washing E10 (vegetable) | action | 181.2; 184.6; 188 | 180.6-182.6 (seen once); 184.3-187.8 (seen once); 186-189.5 (seen once) |
| R12 | E1 (adult) holding E5 (knife) | action | 31.8; 35.2; 191, 192, 194, 197, 200; 205.2; 225.8; 231; 249, 250; 255; 261; 266.8; 287.2, 290, 292 | 30.1-35.2 (seen once); 31.8-36.9 (seen once); 189.5-217.5 (start/end rough); 196.6-220.1 (seen once); 206.9-230.4 (seen once); 209.5-233 (seen once); 247.6-271.8 (start/end rough); 250.6-274.3 (seen once); 253.6-277.3 (seen once); 256.5-280.2 (seen once); 266.7-292.8 (start/end rough) |
| R13 | E1 (adult) touching E10 (vegetable) | action | 184; 191, 192, 194; 200; 205.2; 225.8; 231; 246.2, 249, 250; 255; 261; 266.8; 287.2, 290, 292; 299.6; 304.2 | 182.6-184.3 (seen once); 189.5-195.5 (start/end rough); 198.5-217.5 (seen once); 201.1-220.1 (seen once); 211.4-230.4 (seen once); 214-233 (seen once); 244.6-271.8 (start/end rough); 249-274.3 (seen once); 252-277.3 (seen once); 254.9-280.2 (seen once); 265.1-292.8 (start/end rough); 298.4-300.1 (seen once); 303.1-306 (seen once) |
| R14 | E1 (adult) cutting E10 (vegetable) | action | 31.8; 192, 194; 200; 205.2; 225.8; 250; 255; 261; 266.8; 287.2, 290, 292 | 30.1-33.5 (seen once); 191.5-195.5 (start/end rough); 198.5-215.5 (seen once); 201.1-218.1 (seen once); 211.4-228.4 (seen once); 249.5-271.8 (seen once); 252-274.3 (seen once); 255-277.3 (seen once); 257.9-280.2 (seen once); 268.1-292.8 (start/end rough) |
| R15 | E12 (bowl) on E3 (countertop) | state | 299.6, 300.6, 302, 304.2, 307.8 | 298.4-308 (start/end rough) |
| R16 | E1 (adult) touching E12 (bowl) | action | 302; 307.8 | 301.3-303.1 (seen once); 306-308 (seen once) |
| R17 | E1 (adult) touching E3 (countertop) | action | 294.4 | 294-295.7 (seen once) |
| R18 | E1 (adult) holding E12 (bowl) | action | 297, 297.2 | 295.7-298.4 (start/end rough) |
| R19 | E1 (adult) touching E11 (others) | action | 38.6 | 33.5-39.8 (seen once) |

**Still open:** R2 0-28.4 s (start/end rough); R2 38.6-188 s (start/end rough); R2 235-246.2 s (start/end rough); R5 4.4-164.2 s (start/end rough); R5 293.6-294.4 s (start/end rough); R6 17.6-25 s (start/end rough); R6 28.4-28.4 s (seen once); R6 31.8-31.8 s (seen once); R6 42-42 s (seen once); R6 61.6-61.6 s (seen once); R6 82-82 s (seen once); R6 102.6-102.6 s (seen once); R6 123.2-123.2 s (seen once); R6 143.6-143.6 s (seen once); R6 164.2-164.2 s (seen once); R6 172-175.8 s (start/end rough); R6 180-184.6 s (start/end rough); R6 188-188 s (seen once); R6 197-197 s (seen once); R6 235-238.8 s (start/end rough); R6 242.4-243 s (start/end rough); R6 246.2-246.2 s (seen once); R6 300.6-300.6 s (seen once); R6 304.2-304.2 s (seen once); R6 307.8-307.8 s (seen once); R7 41-42 s (start/end rough); R7 61.6-61.6 s (seen once); R7 82-82 s (seen once); R7 102.6-102.6 s (seen once); R7 123.2-123.2 s (seen once); R7 143.6-143.6 s (seen once); R7 164.2-164.2 s (seen once); R7 172-178.4 s (start/end rough); R8 61.6-61.6 s (seen once); R8 82-82 s (seen once); R8 102.6-102.6 s (seen once); R8 123.2-123.2 s (seen once); R8 143.6-143.6 s (seen once); R8 164.2-164.2 s (seen once); R10 28.4-307.8 s (start/end rough); R11 181.2-181.2 s (seen once); R11 184.6-184.6 s (seen once); R11 188-188 s (seen once); R12 31.8-31.8 s (seen once); R12 35.2-35.2 s (seen once); R12 191-200 s (start/end rough); R12 205.2-205.2 s (seen once); R12 225.8-225.8 s (seen once); R12 231-231 s (seen once); R12 249-250 s (start/end rough); R12 255-255 s (seen once); R12 261-261 s (seen once); R12 266.8-266.8 s (seen once); R12 287.2-292 s (start/end rough); R13 184-184 s (seen once); R13 191-194 s (start/end rough); R13 200-200 s (seen once); R13 205.2-205.2 s (seen once); R13 225.8-225.8 s (seen once); R13 231-231 s (seen once); R13 246.2-250 s (start/end rough); R13 255-255 s (seen once); R13 261-261 s (seen once); R13 266.8-266.8 s (seen once); R13 287.2-292 s (start/end rough); R13 299.6-299.6 s (seen once); R13 304.2-304.2 s (seen once); R14 31.8-31.8 s (seen once); R14 192-194 s (start/end rough); R14 200-200 s (seen once); R14 205.2-205.2 s (seen once); R14 225.8-225.8 s (seen once); R14 250-250 s (seen once); R14 255-255 s (seen once); R14 261-261 s (seen once); R14 266.8-266.8 s (seen once); R14 287.2-292 s (start/end rough); R15 299.6-307.8 s (start/end rough); R16 302-302 s (seen once); R16 307.8-307.8 s (seen once); R17 294.4-294.4 s (seen once); R18 297-297.2 s (start/end rough); R19 38.6-38.6 s (seen once)

**Budget after:** 0 look(s) and 6 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| board **on** countertop | 0-308 |
| knife **on** board | 0-30.1, 36.9-189.5, 233-247.6, 292.8-308 |
| faucet **over** sink | 0-308 |
| dustbin **on** floor | 0-308 |
| adult **standing on** floor | 2.2-168.1, 172.5-179.2, 291.8-295.7 |
| adult **holding** vegetable | 15.4-33.5, 38.6-177.1, 179.2-189.5, 195.5-198.5, 233-247.6, 300.1-301.3, 303.1-308 |
| adult **holding** others | 39.8-179.2 |
| adult **peeling** vegetable | 51.8-168.1 |
| others **on** board | 179.2-308 |
| vegetable **on** board | 26.7-308 |
| adult **washing** vegetable | 180.6-182.6, 184.3-189.5 |
| adult **holding** knife | 30.1-36.9, 189.5-233, 247.6-292.8 |
| adult **touching** vegetable | 182.6-184.3, 189.5-195.5, 198.5-233, 244.6-292.8, 298.4-300.1, 303.1-306 |
| adult **cutting** vegetable | 30.1-33.5, 191.5-195.5, 198.5-228.4, 249.5-292.8 |
| bowl **on** countertop | 298.4-308 |
| adult **touching** bowl | 301.3-303.1, 306-308 |
| adult **touching** countertop | 294-295.7 |
| adult **holding** bowl | 295.7-298.4 |
| adult **touching** others | 33.5-39.8 |


## Human labels against what V7 wrote

**Human relations: 15. Right: strict 5 of 15, lenient 8 of 15. V7 wrote 19 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **on** floor | 0-307.8 | adult **standing on** floor | 2.2-168.1, 172.5-179.2, 291.8-295.7 | 0.57 | no | yes | strict no: different words (predicate 'on' vs 'standing on'); lenient yes |
| 2 | paper **on** countertop | 0-19.2 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 3 | bag **on** countertop | 0-19.2 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 4 | adult **holding** vegetable | 17.6-293.6 | adult **holding** vegetable | 15.4-33.5, 38.6-177.1, 179.2-189.5, 195.5-198.5, 233-247.6, 300.1-301.3, 303.1-308 | 0.64 | yes | yes | - |
| 5 | adult **cutting** vegetable | 29.6-37, 191-293 | adult **cutting** vegetable | 30.1-33.5, 191.5-195.5, 198.5-228.4, 249.5-292.8 | 0.74 | yes | yes | - |
| 6 | adult **holding** others | 38.4-163.2 | adult **holding** others | 39.8-179.2 | 0.88 | yes | yes | - |
| 7 | dustbin **on** floor | 0-307.8 | dustbin **on** floor | 0-308 | 1.00 | yes | yes | - |
| 8 | board **on** table | 0-307.8 | board **on** countertop | 0-308 | 1.00 | no | yes | strict no: different words (object 'table' vs 'countertop'); lenient yes |
| 9 | knife **on** board | 0-29.8, 37.6-191.2 | knife **on** board | 0-30.1, 36.9-189.5, 233-247.6, 292.8-308 | 0.85 | yes | yes | - |
| 10 | board **in front of** wall | 0-307.8 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |
| 11 | vegetable **on** plate | 301.2-307.8 | (vegetable **on** board) | 26.7-308 | 0.02 | no | no | time: overlap 0.02, needs 0.5 (words accepted) |
| 12 | sink **on** table | 0-307.8 | (faucet **over** sink) | 0-308 | 1.00 | no | no | words: object 'table' vs 'sink' rejected by the judge |
| 13 | faucet **on** sink | 0-307.8 | faucet **over** sink | 0-308 | 1.00 | no | yes | strict no: different words (predicate 'on' vs 'over'); lenient yes |
| 14 | board **in front of** board | 19.6-307.8 | (board **on** countertop) | 0-308 | 0.94 | no | no | words: predicate 'in front of' vs 'on' rejected by the judge |
| 15 | dustbin **in front of** adult | 41.6-131.4, 137-176 | (nothing close) | | | no | no | nothing close: no relation with a close subject and object or predicate |

**Written by V7 but not in the human labels (10):** adult peeling vegetable (51.8-168.1); others on board (179.2-308); vegetable on board (26.7-308); adult washing vegetable (180.6-182.6, 184.3-189.5); adult holding knife (30.1-36.9, 189.5-233, 247.6-292.8); bowl on countertop (298.4-308); adult touching bowl (301.3-303.1, 306-308); adult touching countertop (294-295.7); adult holding bowl (295.7-298.4); adult touching others (33.5-39.8)

# ec2e69c1-fd07-48ec-adff-0b2cf3ab25b6 (ego4d, 82.4 s)

![Change map and looks for ec2e69c1-fd07-48ec-adff-0b2cf3ab25b6](v7_pilot_maps/ec2e69c1-fd07-48ec-adff-0b2cf3ab25b6.png){width=100%}

## The full trajectory: the agent's reasons, its windows and questions, what it saw in each frame, and the notebook after every look

*(From this video's steps.md in Aditi's run. Notebook statuses: confirmed = seen in 2+ frames with both ends known; seen once = one frame only; start/end rough = the nearest frame without it is more than 2 s away; ACCEPTED = closed by the agent without another look.)*

### Step 1. The code measures the change (no model call)

- source: built-in change scan, 1 per s (pixels)
- strong peaks (s): 7 28 44 47 54
- weak peaks (s): 11 14 65
- quiet stretches: 30-42 s
- scene cuts (s): 5 7

### Step 2. The code prepares the start

- backbone frames (s): 0, 8.22, 16.44, 24.66, 32.88, 41.1, 49.32, 57.54, 65.76, 73.98, 82.2
- budget: 4 looks and 49 frames (auto: 16 + 0.4 x seconds, 32..72); at most 32 frames and 6 windows per look
- notebook: empty

### Look 1 (overview)

**Why this look:** Start: look at evenly spread frames over the whole video.

**Frames shown (11):** 0, 8.2, 16.4, 24.6, 32.8, 41.2, 49.4, 57.6, 65.8, 74, 82.2 s  (reported back: 11; reply parsed: True)

**New entities:** E1 = adult (person in a black polo shirt (camera wearer)); E2 = table (round table with floral tablecloth); E3 = bowl (white plastic bowl with chips); E4 = plate (white plastic plate); E5 = cup (pink plastic cup); E6 = cup (yellow and white plastic cup); E7 = card (playing cards held by E1); E8 = adult (person in a blue jacket); E9 = adult (person in a yellow shirt); E10 = chair (wooden chair on the right); E11 = chair (green plastic chair); E12 = card (playing cards on the table)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E3; E1 touching E2 | - |
| 8.2 | E1 E2 E3 E4 E5 E6 E8 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2 | E1 touching E2 | - |
| 16.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 24.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 32.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 41.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 49.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 57.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 65.8 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 74.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 82.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |

**Next move:** look: Check when E1 stops holding E3 (0.5-8.0s), when E1 starts holding E7 (8.5-16.0s), and check strong change peaks at 28s and 44-54s.

**Notebook after look 1:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E3 (bowl) on E2 (table) | state | 0, 8.2, 16.4, 24.6, 32.8, 41.2, 49.4, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R2 | E4 (plate) on E2 (table) | state | 0, 8.2, 16.4, 24.6, 32.8, 41.2, 49.4, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R3 | E5 (cup) on E2 (table) | state | 0, 8.2, 16.4, 24.6, 32.8, 41.2, 49.4, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R4 | E6 (cup) on E2 (table) | state | 0, 8.2, 16.4, 24.6, 32.8, 41.2, 49.4, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R5 | E1 (adult) next to E2 (table) | state | 0, 8.2, 16.4, 24.6, 32.8, 41.2, 49.4, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R6 | E8 (adult) next to E2 (table) | state | 0, 8.2, 16.4, 24.6, 32.8, 41.2, 49.4, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R7 | E9 (adult) next to E2 (table) | state | 0, 16.4, 24.6, 32.8, 41.2, 49.4, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R8 | E1 (adult) holding E3 (bowl) | action | 0 | 0-4.1 (seen once) |
| R9 | E1 (adult) touching E2 (table) | action | 0; 8.2 | 0-8.2 (seen once); 4.1-12.3 (seen once) |
| R10 | E1 (adult) holding E7 (card) | action | 16.4; 24.6; 32.8; 41.2; 49.4; 57.6; 65.8; 74; 82.2 | 12.3-20.5 (seen once); 20.5-28.7 (seen once); 28.7-37 (seen once); 37-45.3 (seen once); 45.3-53.5 (seen once); 53.5-61.7 (seen once); 61.7-69.9 (seen once); 69.9-78.1 (seen once); 78.1-82.4 (seen once) |
| R11 | E1 (adult) looking at E7 (card) | action | 16.4; 24.6; 32.8; 41.2; 49.4; 57.6; 65.8; 74; 82.2 | 12.3-20.5 (seen once); 20.5-28.7 (seen once); 28.7-37 (seen once); 37-45.3 (seen once); 45.3-53.5 (seen once); 53.5-61.7 (seen once); 61.7-69.9 (seen once); 69.9-78.1 (seen once); 78.1-82.4 (seen once) |
| R12 | E12 (card) on E2 (table) | state | 24.6, 32.8, 49.4, 57.6, 65.8, 74 | 20.5-78.1 (start/end rough) |

**Still open:** R8 0-0 s (seen once); R9 0-0 s (seen once); R9 8.2-8.2 s (seen once); R10 16.4-16.4 s (seen once); R10 24.6-24.6 s (seen once); R10 32.8-32.8 s (seen once); R10 41.2-41.2 s (seen once); R10 49.4-49.4 s (seen once); R10 57.6-57.6 s (seen once); R10 65.8-65.8 s (seen once); R10 74-74 s (seen once); R10 82.2-82.2 s (seen once); R11 16.4-16.4 s (seen once); R11 24.6-24.6 s (seen once); R11 32.8-32.8 s (seen once); R11 41.2-41.2 s (seen once); R11 49.4-49.4 s (seen once); R11 57.6-57.6 s (seen once); R11 65.8-65.8 s (seen once); R11 74-74 s (seen once); R11 82.2-82.2 s (seen once); R12 24.6-74 s (start/end rough)

**Budget after:** 3 look(s) and 38 frame(s) left

### Look 2 (look)

**Why this look:** Check when E1 stops holding E3 (0.5-8.0s), when E1 starts holding E7 (8.5-16.0s), and check strong change peaks at 28s and 44-54s.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 0.5-8 | 6 | When does E1 stop holding E3? | 0.5-8.0 s, 6 frames |
| B | 8.5-16 | 6 | When does E1 start holding E7? | 8.5-16.0 s, 6 frames |
| C | 26.5-30 | 4 | What happens around the 28s peak? | 26.5-30.0 s, 4 frames |
| D | 43-56 | 6 | What happens around the 44s, 47s, and 54s peaks? | 43.0-56.0 s, 6 frames |

**Frames shown (22):** 0.4, 2, 3.6, 5, 6.4, 8, 8.4, 10, 11.6, 13, 14.4, 16, 26.4, 27.6, 28.8, 30, 43, 45.6, 48.2, 50.8, 53.4, 56 s  (reported back: 22; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 0.4 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 touching E3; E1 touching E2 | - |
| 2.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | - | - |
| 3.6 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | - | - |
| 5.0 | E1 E2 E3 E4 E5 E6 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 touching E2 | - |
| 6.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E7 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 touching E7 | - |
| 8.0 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2 | E1 holding E7; E1 touching E2 | - |
| 8.4 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2 | E1 holding E7; E1 touching E2 | - |
| 10.0 | E1 E2 E3 E4 E5 E7 E8 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E1 next to E2; E8 next to E2 | E1 holding E7; E1 touching E2 | - |
| 11.6 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 13.0 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 14.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 16.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 26.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 27.6 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 28.8 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 30.0 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 43.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 45.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 48.2 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 50.8 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2 | E1 holding E7; E1 touching E12 | - |
| 53.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |
| 56.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2 | E1 holding E7; E1 looking at E7 | - |

**Accepted without looking again:** R8: E1 holding/touching E3 is a brief action at the start of the video (0-0.4s)

**Next move:** look: Check the weak peak around 65s to see if E1 plays or picks up cards.

**Notebook after look 2:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E3 (bowl) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R2 | E4 (plate) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R3 | E5 (cup) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R4 | E6 (cup) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R5 | E1 (adult) next to E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R6 | E8 (adult) next to E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R7 | E9 (adult) next to E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 14.4, 16, 16.4, 24.6, 26.4, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 53.4, 56, 57.6, 65.8, 74, 82.2 | 0-82.4 (confirmed) |
| R8 | E1 (adult) holding E3 (bowl) | action | 0 | 0-0.2 (seen once) ACCEPTED: E1 holding/touching E3 is a brief action at the start of the video (0-0.4s) |
| R9 | E1 (adult) touching E2 (table) | action | 0, 0.4; 5; 8, 8.2, 8.4, 10 | 0-1.2 (confirmed); 4.3-5.7 (seen once); 7.2-10.8 (confirmed) |
| R10 | E1 (adult) holding E7 (card) | action | 8, 8.4, 10, 11.6, 13, 14.4, 16, 16.4; 24.6, 26.4, 27.6, 28.8, 30, 32.8; 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6; 65.8; 74; 82.2 | 7.2-20.5 (start/end rough); 15.5-37 (start/end rough); 23.8-61.7 (start/end rough); 36.1-69.9 (seen once); 40.2-78.1 (seen once); 44.3-82.4 (seen once) |
| R11 | E1 (adult) looking at E7 (card) | action | 11.6, 13, 14.4, 16, 16.4; 24.6, 26.4, 27.6, 28.8, 30, 32.8; 41.2, 43, 45.6, 48.2, 49.4; 53.4, 56, 57.6; 65.8; 74; 82.2 | 10.8-33.6 (start/end rough); 17.3-41.8 (start/end rough); 25.6-50.1 (start/end rough); 52.1-61.7 (start/end rough); 58.3-69.9 (seen once); 62.4-78.1 (seen once); 66.5-82.4 (seen once) |
| R12 | E12 (card) on E2 (table) | state | 24.6, 27.6, 28.8, 32.8, 45.6, 49.4, 50.8, 56, 57.6, 65.8, 74 | 20.5-78.1 (start/end rough) |
| R13 | E1 (adult) touching E3 (bowl) | action | 0.4 | 0.2-1.2 (seen once) |
| R14 | E7 (card) on E2 (table) | state | 6.4 | 5.7-7.2 (confirmed) |
| R15 | E1 (adult) touching E7 (card) | action | 6.4 | 5.7-7.2 (seen once) |
| R16 | E1 (adult) touching E12 (card) | action | 50.8 | 50.1-53.4 (seen once) |

**Still open:** R9 5-5 s (seen once); R10 8-16.4 s (start/end rough); R10 24.6-32.8 s (start/end rough); R10 41.2-57.6 s (start/end rough); R10 65.8-65.8 s (seen once); R10 74-74 s (seen once); R10 82.2-82.2 s (seen once); R11 11.6-16.4 s (start/end rough); R11 24.6-32.8 s (start/end rough); R11 41.2-49.4 s (start/end rough); R11 53.4-57.6 s (start/end rough); R11 65.8-65.8 s (seen once); R11 74-74 s (seen once); R11 82.2-82.2 s (seen once); R12 24.6-74 s (start/end rough); R13 0.4-0.4 s (seen once); R15 6.4-6.4 s (seen once); R16 50.8-50.8 s (seen once)

**Budget after:** 2 look(s) and 16 frame(s) left

### Look 3 (look)

**Why this look:** Check the weak peak around 65s to see if E1 plays or picks up cards.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 62-68 | 5 | What happens around the 65s peak? | 62.0-68.0 s, 5 frames |

**Frames shown (5):** 62, 63.6, 65, 66.4, 68 s  (reported back: 5; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 62.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 63.6 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 65.0 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 66.4 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 68.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E12 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |

**Accepted without looking again:** R13: brief touch on the bowl at the start of the video; R15: brief touch on the cards on the table; R16: brief touch on the cards on the table

**Next move:** look: Check the remaining gaps for E1 holding/looking at E7 (16-24s and 74-82s) using the final look.

**Notebook after look 3:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E3 (bowl) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 82.2 | 0-82.4 (confirmed) |
| R2 | E4 (plate) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 82.2 | 0-82.4 (confirmed) |
| R3 | E5 (cup) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 82.2 | 0-82.4 (confirmed) |
| R4 | E6 (cup) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 82.2 | 0-82.4 (confirmed) |
| R5 | E1 (adult) next to E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 82.2 | 0-82.4 (confirmed) |
| R6 | E8 (adult) next to E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 82.2 | 0-82.4 (confirmed) |
| R7 | E9 (adult) next to E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 14.4, 16, 16.4, 24.6, 26.4, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 53.4, 56, 57.6, 62, 63.6, 65.8, 66.4, 68, 74, 82.2 | 0-82.4 (confirmed) |
| R8 | E1 (adult) holding E3 (bowl) | action | 0 | 0-0.2 (seen once) ACCEPTED: E1 holding/touching E3 is a brief action at the start of the video (0-0.4s) |
| R9 | E1 (adult) touching E2 (table) | action | 0, 0.4; 5; 8, 8.2, 8.4, 10 | 0-1.2 (confirmed); 4.3-5.7 (seen once); 7.2-10.8 (confirmed) |
| R10 | E1 (adult) holding E7 (card) | action | 8, 8.4, 10, 11.6, 13, 14.4, 16, 16.4; 24.6, 26.4, 27.6, 28.8, 30, 32.8; 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6; 62, 63.6, 65, 65.8, 66.4, 68; 74; 82.2 | 7.2-20.5 (start/end rough); 15.5-37 (start/end rough); 23.8-59.8 (start/end rough); 34.2-71 (start/end rough); 40.2-78.1 (seen once); 44.3-82.4 (seen once) |
| R11 | E1 (adult) looking at E7 (card) | action | 11.6, 13, 14.4, 16, 16.4; 24.6, 26.4, 27.6, 28.8, 30, 32.8; 41.2, 43, 45.6, 48.2, 49.4; 53.4, 56, 57.6; 62, 63.6, 65, 65.8, 66.4, 68; 74; 82.2 | 10.8-33.6 (start/end rough); 17.3-41.8 (start/end rough); 25.6-50.1 (start/end rough); 52.1-59.8 (start/end rough); 56.4-71 (start/end rough); 62.4-78.1 (seen once); 66.5-82.4 (seen once) |
| R12 | E12 (card) on E2 (table) | state | 24.6, 27.6, 28.8, 32.8, 45.6, 49.4, 50.8, 56, 57.6, 65.8, 66.4, 68, 74 | 20.5-78.1 (start/end rough) |
| R13 | E1 (adult) touching E3 (bowl) | action | 0.4 | 0.2-1.2 (seen once) ACCEPTED: brief touch on the bowl at the start of the video |
| R14 | E7 (card) on E2 (table) | state | 6.4 | 5.7-7.2 (confirmed) |
| R15 | E1 (adult) touching E7 (card) | action | 6.4 | 5.7-7.2 (seen once) ACCEPTED: brief touch on the cards on the table |
| R16 | E1 (adult) touching E12 (card) | action | 50.8 | 50.1-53.4 (seen once) ACCEPTED: brief touch on the cards on the table |
| R17 | E1 (adult) sitting on E11 (chair) | state | 62, 63.6, 65; 66.4, 68 | 59.8-65.4 (start/end rough); 66.1-71 (start/end rough) |

**Still open:** R9 5-5 s (seen once); R10 8-16.4 s (start/end rough); R10 24.6-32.8 s (start/end rough); R10 41.2-57.6 s (start/end rough); R10 62-68 s (start/end rough); R10 74-74 s (seen once); R10 82.2-82.2 s (seen once); R11 11.6-16.4 s (start/end rough); R11 24.6-32.8 s (start/end rough); R11 41.2-49.4 s (start/end rough); R11 53.4-57.6 s (start/end rough); R11 62-68 s (start/end rough); R11 74-74 s (seen once); R11 82.2-82.2 s (seen once); R12 24.6-74 s (start/end rough); R17 62-65 s (start/end rough); R17 66.4-68 s (start/end rough)

**Budget after:** 1 look(s) and 11 frame(s) left

### Look 4 (look)

**Why this look:** Check the remaining gaps for E1 holding/looking at E7 (16-24s and 74-82s) using the final look.

| Window | Time (s) | Frames | Question | Asked for |
|---|---|---|---|---|
| A | 16-24 | 5 | Is E1 holding and looking at E7 between 16s and 24s? | 16.0-24.0 s, 5 frames |
| B | 74-82 | 5 | Is E1 holding and looking at E7 between 74s and 82s? | 74.0-82.0 s, 5 frames |

**Frames shown (10):** 16, 18, 20, 22, 24, 74, 76, 78, 80, 82 s  (reported back: 10; reply parsed: True)

**What the agent reported for each frame:**

| t (s) | Visible | States | Actions | Unclear |
|---|---|---|---|---|
| 16.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 18.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 20.0 | E1 E2 E3 E4 E5 E6 E7 E8 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 22.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 24.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 74.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E12 on E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 76.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E12 on E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 78.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E12 on E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 80.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |
| 82.0 | E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 | E3 on E2; E4 on E2; E5 on E2; E6 on E2; E1 next to E2; E8 next to E2; E9 next to E2; E1 sitting on E11 | E1 holding E7; E1 looking at E7 | - |

**Next move:** answer: Budget is spent (0 looks left).

**Notebook after look 4:**

| ID | Relation | Kind | Frames where seen | Pieces: span (status) |
|---|---|---|---|---|
| R1 | E3 (bowl) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 18, 20, 22, 24, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 76, 78, 80, 82, 82.2 | 0-82.4 (confirmed) |
| R2 | E4 (plate) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 18, 20, 22, 24, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 76, 78, 80, 82, 82.2 | 0-82.4 (confirmed) |
| R3 | E5 (cup) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 18, 20, 22, 24, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 76, 78, 80, 82, 82.2 | 0-82.4 (confirmed) |
| R4 | E6 (cup) on E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 11.6, 13, 14.4, 16, 16.4, 18, 20, 22, 24, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 76, 78, 80, 82, 82.2 | 0-82.4 (confirmed) |
| R5 | E1 (adult) next to E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 18, 20, 22, 24, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 76, 78, 80, 82, 82.2 | 0-82.4 (confirmed) |
| R6 | E8 (adult) next to E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 8, 8.2, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 18, 20, 22, 24, 24.6, 26.4, 27.6, 28.8, 30, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6, 62, 63.6, 65, 65.8, 66.4, 68, 74, 76, 78, 80, 82, 82.2 | 0-82.4 (confirmed) |
| R7 | E9 (adult) next to E2 (table) | state | 0, 0.4, 2, 3.6, 5, 6.4, 14.4, 16, 16.4, 18, 22, 24, 24.6, 26.4, 32.8, 41.2, 43, 45.6, 48.2, 49.4, 53.4, 56, 57.6, 62, 63.6, 65.8, 66.4, 68, 74, 76, 78, 80, 82, 82.2 | 0-82.4 (confirmed) |
| R8 | E1 (adult) holding E3 (bowl) | action | 0 | 0-0.2 (seen once) ACCEPTED: E1 holding/touching E3 is a brief action at the start of the video (0-0.4s) |
| R9 | E1 (adult) touching E2 (table) | action | 0, 0.4; 5; 8, 8.2, 8.4, 10 | 0-1.2 (confirmed); 4.3-5.7 (seen once); 7.2-10.8 (confirmed) |
| R10 | E1 (adult) holding E7 (card) | action | 8, 8.4, 10, 11.6, 13, 14.4, 16, 16.4, 18, 20, 22, 24, 24.6, 26.4, 27.6, 28.8, 30, 32.8; 41.2, 43, 45.6, 48.2, 49.4, 50.8, 53.4, 56, 57.6; 62, 63.6, 65, 65.8, 66.4, 68; 74, 76, 78, 80, 82, 82.2 | 7.2-37 (start/end rough); 23.8-59.8 (start/end rough); 34.2-71 (start/end rough); 40.2-82.4 (start/end rough) |
| R11 | E1 (adult) looking at E7 (card) | action | 11.6, 13, 14.4, 16, 16.4, 18, 20, 22, 24, 24.6, 26.4, 27.6, 28.8, 30, 32.8; 41.2, 43, 45.6, 48.2, 49.4; 53.4, 56, 57.6; 62, 63.6, 65, 65.8, 66.4, 68; 74, 76, 78, 80, 82, 82.2 | 10.8-41.8 (start/end rough); 25.6-50.1 (start/end rough); 52.1-59.8 (start/end rough); 56.4-71 (start/end rough); 62.4-82.4 (start/end rough) |
| R12 | E12 (card) on E2 (table) | state | 24.6, 27.6, 28.8, 32.8, 45.6, 49.4, 50.8, 56, 57.6, 65.8, 66.4, 68, 74, 76, 78 | 24.3-79 (confirmed) |
| R13 | E1 (adult) touching E3 (bowl) | action | 0.4 | 0.2-1.2 (seen once) ACCEPTED: brief touch on the bowl at the start of the video |
| R14 | E7 (card) on E2 (table) | state | 6.4 | 5.7-7.2 (confirmed) |
| R15 | E1 (adult) touching E7 (card) | action | 6.4 | 5.7-7.2 (seen once) ACCEPTED: brief touch on the cards on the table |
| R16 | E1 (adult) touching E12 (card) | action | 50.8 | 50.1-53.4 (seen once) ACCEPTED: brief touch on the cards on the table |
| R17 | E1 (adult) sitting on E11 (chair) | state | 16; 18, 20, 22, 24; 62, 63.6, 65; 66.4, 68, 74, 76, 78, 80, 82 | 15.2-16.2 (confirmed); 17.2-24.3 (confirmed); 59.8-65.4 (start/end rough); 66.1-82.1 (confirmed) |

**Still open:** R9 5-5 s (seen once); R10 8-32.8 s (start/end rough); R10 41.2-57.6 s (start/end rough); R10 62-68 s (start/end rough); R10 74-82.2 s (start/end rough); R11 11.6-32.8 s (start/end rough); R11 41.2-49.4 s (start/end rough); R11 53.4-57.6 s (start/end rough); R11 62-68 s (start/end rough); R11 74-82.2 s (start/end rough); R17 62-65 s (start/end rough)

**Budget after:** 0 look(s) and 1 frame(s) left

### The code builds the scene graph (rules 1-3)

| Relation | Time spans (s) |
|---|---|
| bowl **on** table | 0-82.4 |
| plate **on** table | 0-82.4 |
| cup **on** table | 0-82.4 |
| cup **on** table | 0-82.4 |
| adult **next to** table | 0-82.4 |
| adult **next to** table | 0-82.4 |
| adult **next to** table | 0-82.4 |
| adult **holding** bowl | 0-0.2 |
| adult **touching** table | 0-1.2, 4.3-10.8 |
| adult **holding** card | 7.2-82.4 |
| adult **looking at** card | 10.8-50.1, 52.1-82.4 |
| card **on** table | 24.3-79 |
| adult **touching** bowl | 0.2-1.2 |
| card **on** table | 5.7-7.2 |
| adult **touching** card | 5.7-7.2 |
| adult **touching** card | 50.1-53.4 |
| adult **sitting on** chair | 15.2-24.3, 59.8-82.1 |


## Human labels against what V7 wrote

**Human relations: 9. Right: strict 0 of 9, lenient 0 of 9. V7 wrote 17 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **holding** card | 9.4-175.4 | (adult **holding** card) | 7.2-82.4 | 0.43 | no | no | time: overlap 0.43, needs 0.5 (words accepted) |
| 2 | adult **holding** card | 6.8-26.8 | (adult **holding** card) | 7.2-82.4 | 0.26 | no | no | time: overlap 0.26, needs 0.5 (words accepted) |
| 3 | adult **holding** card | 43.6-64.8 | (adult **holding** card) | 7.2-82.4 | 0.28 | no | no | time: overlap 0.28, needs 0.5 (words accepted) |
| 4 | adult **holding** card | 6-175.4 | (adult **holding** card) | 7.2-82.4 | 0.44 | no | no | time: overlap 0.44, needs 0.5 (words accepted) |
| 5 | cup **on** table | 0-175.4 | (bowl **on** table) | 0-82.4 | 0.47 | no | no | time: overlap 0.47, needs 0.5 (words accepted) |
| 6 | cup **on** table | 0-175.4 | (bowl **on** table) | 0-82.4 | 0.47 | no | no | time: overlap 0.47, needs 0.5 (words accepted) |
| 7 | plate **on** table | 0-175.4 | (bowl **on** table) | 0-82.4 | 0.47 | no | no | time: overlap 0.47, needs 0.5 (words accepted) |
| 8 | plate **on** table | 0-175.4 | (bowl **on** table) | 0-82.4 | 0.47 | no | no | time: overlap 0.47, needs 0.5 (words accepted) |
| 9 | adult **moving** plate | 0-1.6 | (adult **touching** bowl) | 0.2-1.2 | 0.62 | no | no | words: predicate 'moving' vs 'touching' rejected by the judge |

**Written by V7 but not in the human labels (17):** bowl on table (0-82.4); plate on table (0-82.4); cup on table (0-82.4); cup on table (0-82.4); adult next to table (0-82.4); adult next to table (0-82.4); adult next to table (0-82.4); adult holding bowl (0-0.2); adult touching table (0-1.2, 4.3-10.8); adult holding card (7.2-82.4); adult looking at card (10.8-50.1, 52.1-82.4); card on table (24.3-79); adult touching bowl (0.2-1.2); card on table (5.7-7.2); adult touching card (5.7-7.2); adult touching card (50.1-53.4); adult sitting on chair (15.2-24.3, 59.8-82.1)

# 0052_3159914409 (vidor, 42.6 s)

*No change map saved for this video (scores-only video: its harness_log.json was not kept).*

*No trajectory saved for this video (scores-only video).*

## Human labels against what V7 wrote

**Human relations: 10. Right: strict 6 of 10, lenient n/a. V7 wrote 11 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | child **looking at** toy | 0-1.2, 6-9.6 | (child **looking at** toy) | 0-19.9 | 0.24 | no | n/a | time: overlap 0.24, needs 0.5 (words accepted) |
| 2 | child **picking** toy | 18.8-20.6 | (child **touching** toy) | 17.8-19.5 | 0.25 | no | n/a | words (exact words needed): predicate 'picking' vs 'touching' |
| 3 | child **holding** toy | 20.4-42.6 | child **holding** toy | 19.5-42.6 | 0.96 | yes | n/a | - |
| 4 | bag **on** floor | 0-42.6 | (nothing close) | | | no | n/a | nothing close: no relation with a close subject and object or predicate |
| 5 | ball **on** floor | 0-42.6 | ball **on** floor | 0-42.6 | 1.00 | yes | n/a | - |
| 6 | child **standing on** floor | 0-42.6 | child **standing on** floor | 0-42.6 | 1.00 | yes | n/a | - |
| 7 | child **holding** toy | 0-13 | child **holding** toy | 0-11.4 | 0.88 | yes | n/a | - |
| 8 | child **looking at** toy | 22-42.2 | child **looking at** toy | 17.8-19.5, 21.2-42.6 | 0.87 | yes | n/a | - |
| 9 | sofa **on** floor | 0-42.6 | (nothing close) | | | no | n/a | nothing close: no relation with a close subject and object or predicate |
| 10 | toy **on** floor | 12.2-42.6 | toy **on** floor | 11.4-28.4 | 0.52 | yes | n/a | - |

**Written by V7 but not in the human labels (5):** child next to chair (0-42.6); child looking at toy (0-19.9); blanket on chair (16.2-42.6); child touching toy (11.4-19.9); child touching toy (17.8-19.5)

# 1023_4664554429 (vidor, 40.0 s)

*No change map saved for this video (scores-only video: its harness_log.json was not kept).*

*No trajectory saved for this video (scores-only video).*

## Human labels against what V7 wrote

**Human relations: 7. Right: strict 4 of 7, lenient n/a. V7 wrote 12 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | child **sitting on** chair | 24.6-28.8 | child **sitting on** chair | 25.2-28.3 | 0.74 | yes | n/a | - |
| 2 | child **licking** cake | 36-37.6 | (child **looking at** cake) | 0-26.4, 29.7-40 | 0.04 | no | n/a | words (exact words needed): predicate 'licking' vs 'looking at' |
| 3 | child **blowing** candle | 16-24.4, 29.4-31.4 | (child **blowing** candle) | 15.7-17.2, 27.1-31.1 | 0.22 | no | n/a | time: overlap 0.22, needs 0.5 (words accepted) |
| 4 | candle **on** cake | 0-40 | candle **on** cake | 0-40 | 1.00 | yes | n/a | - |
| 5 | fork **on** table | 0-40 | fork **on** table | 0-40 | 1.00 | yes | n/a | - |
| 6 | cake **on** table | 0-40 | (cake **on** plate) | 0-40 | 1.00 | no | n/a | words (exact words needed): object 'table' vs 'plate' |
| 7 | child **in front of** wall | 0-40 | child **in front of** wall | 0-26.4, 29.7-40 | 0.92 | yes | n/a | - |

**Written by V7 but not in the human labels (8):** child in front of chair (0-40); cake on plate (0-40); plate on table (0-40); child touching table (0-4, 10.5-24.1, 37-40); child looking at cake (0-26.4, 29.7-40); child blowing candle (15.7-17.2, 27.1-31.1); child in front of window (25.2-28.3); chair in front of window (25.2-28.3)

# P15_01 (epic_kitchen, 46.8 s)

*No change map saved for this video (scores-only video: its harness_log.json was not kept).*

*No trajectory saved for this video (scores-only video).*

## Human labels against what V7 wrote

**Human relations: 16. Right: strict 7 of 16, lenient n/a. V7 wrote 18 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **opening** cabinet | 3-4.4 | (nothing close) | | | no | n/a | nothing close: no relation with a close subject and object or predicate |
| 2 | adult **closing** cabinet | 6-7 | (adult **closing** drawer) | 24.1-26 | 0.00 | no | n/a | words (exact words needed): object 'cabinet' vs 'drawer' |
| 3 | adult **holding** bowl | 4.8-9 | adult **holding** bowl | 2.5-8.4 | 0.55 | yes | n/a | - |
| 4 | adult **opening** fridge | 9.8-11 | (nothing close) | | | no | n/a | nothing close: no relation with a close subject and object or predicate |
| 5 | adult **closing** fridge | 12.4-14.2 | (adult **closing** drawer) | 24.1-26 | 0.00 | no | n/a | words (exact words needed): object 'fridge' vs 'drawer' |
| 6 | adult **holding** beverage | 12-15, 28.8-37.6 | adult **holding** beverage | 12-20, 29-37 | 0.65 | yes | n/a | - |
| 7 | adult **holding** box | 16.6-19.2, 28.8-29.4, 37.8-39 | (adult **holding** beverage) | 12-20, 29-37 | 0.17 | no | n/a | words (exact words needed): object 'box' vs 'beverage' |
| 8 | adult **opening** drawer | 20.4-21.6 | (adult **touching** drawer) | 20-24.1 | 0.29 | no | n/a | words (exact words needed): predicate 'opening' vs 'touching' |
| 9 | adult **closing** drawer | 25.2-26.8 | (adult **closing** drawer) | 24.1-26 | 0.30 | no | n/a | time: overlap 0.30, needs 0.5 (words accepted) |
| 10 | adult **opening** beverage | 30.2-30.8 | (adult **holding** beverage) | 12-20, 29-37 | 0.04 | no | n/a | words (exact words needed): predicate 'opening' vs 'holding' |
| 11 | adult **closing** beverage | 35.4-37 | (adult **holding** beverage) | 12-20, 29-37 | 0.10 | no | n/a | words (exact words needed): predicate 'closing' vs 'holding' |
| 12 | adult **holding** spoon | 24-27.4 | adult **holding** spoon | 25-27.5 | 0.69 | yes | n/a | - |
| 13 | adult **holding** bag | 39-45 | adult **holding** bag | 37-45.3 | 0.72 | yes | n/a | - |
| 14 | bowl **on** countertop | 8.4-46.8 | bowl **on** countertop | 8.4-46.8 | 1.00 | yes | n/a | - |
| 15 | beverage **on** countertop | 14.6-46.8 | beverage **on** countertop | 0-46.8 | 0.69 | yes | n/a | - |
| 16 | spoon **in** bowl | 27-46.8 | spoon **in** bowl | 25-46.8 | 0.91 | yes | n/a | - |

**Written by V7 but not in the human labels (11):** adult standing on floor (0-46.8); glass on countertop (0-46.8); adult touching drawer (20-24.1); box on countertop (24.1-46.8); adult holding cover (30.5-37); beverage on countertop (20-29, 37-46.8); bag on countertop (45.3-46.8); adult touching spoon (22-25); adult closing drawer (24.1-26); bag in box (26-38.4); adult touching cover (29-30.5)

# 181a2c5e-5b2c-4436-ba8d-26c7d7db4bb8 (ego4d, 316.0 s)

*No change map saved for this video (scores-only video: its harness_log.json was not kept).*

*No trajectory saved for this video (scores-only video).*

## Human labels against what V7 wrote

**Human relations: 14. Right: strict 7 of 14, lenient n/a. V7 wrote 33 relations.**

| # | Human relation | Human time (s) | V7's relation | V7 time (s) | tIoU | Strict | Lenient | Why not right |
|---|---|---|---|---|---|---|---|---|
| 1 | adult **holding** mop | 0-11.8 | adult **holding** mop | 0-13 | 0.91 | yes | n/a | - |
| 2 | adult **walking on** floor | 2-9.2, 14.2-19, 23.4-29.2 | (adult **standing on** floor) | 0-32.1 | 0.55 | no | n/a | words (exact words needed): predicate 'walking on' vs 'standing on' |
| 3 | adult **standing on** mat | 10.8-13.6 | (adult **standing on** floor) | 0-32.1 | 0.09 | no | n/a | words (exact words needed): object 'mat' vs 'floor' |
| 4 | adult **holding** plate | 20.6-30, 46-49.2 | adult **holding** plate | 20.5-29.3 | 0.69 | yes | n/a | - |
| 5 | adult **holding** spoon | 23.4-25.6, 50.2-98, 108.4-246.8, 264-276.4, 281.6-296.6, 308.4-316 | adult **holding** spoon | 23-25, 54.1-241.4, 260.8-296.4, 306.5-316 | 0.87 | yes | n/a | - |
| 6 | adult **sitting on** chair | 30.8-316 | (nothing close) | | | no | n/a | nothing close: no relation with a close subject and object or predicate |
| 7 | adult **holding** cellphone | 40.4-44.6 | adult **holding** cellphone | 41.3-43.9 | 0.62 | yes | n/a | - |
| 8 | adult **holding** bottle | 252-263 | adult **holding** bottle | 251.9-262.9 | 0.98 | yes | n/a | - |
| 9 | adult **pouring** bottle | 256.4-259.4 | (adult **holding** bottle) | 251.9-262.9 | 0.27 | no | n/a | words (exact words needed): predicate 'pouring' vs 'holding' |
| 10 | adult **holding** glass | 98.4-103.2, 247-251.6, 277-281.2, 298.8-304.2 | (adult **holding** glass) | 240.3-251.9, 299.7-303.1 | 0.31 | no | n/a | time: overlap 0.31, needs 0.5 (words accepted) |
| 11 | simmering **on** plate | 46-316 | (nothing close) | | | no | n/a | nothing close: no relation with a close subject and object or predicate |
| 12 | cellphone **on** mat | 0-316 | cellphone **on** mat | 27.1-316 | 0.91 | yes | n/a | - |
| 13 | cellphone **on** mat | 0-316 | (cellphone **on** mat) | 27.1-316 | 0.91 | no | n/a | used up: that relation already counts for row 12 |
| 14 | plate **on** mat | 29.8-316 | plate **on** mat | 29.3-316 | 1.00 | yes | n/a | - |

**Written by V7 but not in the human labels (26):** adult standing on floor (0-32.1); mop on floor (0-3.7, 6.3-13); basket on floor (0-27.1); chair on floor (0-37.1); adult cleaning floor (0-3.7); microwave on countertop (17-23); plate in microwave (20.5-21.5); adult picking plate (20.5-23); mat on table (25-316); mat on table (27.1-316); cover on table (25-316); spoon in plate (23-54.1, 241.4-260.8, 296.4-306.5); glass on mat (27.1-240.3, 251.9-299.7, 303.1-316); adult looking at cellphone (29.3-240.3, 250.1-252.9, 262.9-316); adult eating plate (54.1-73.7, 157.9-178.9, 262.9-268.8, 306.5-315.4); adult carrying mop (3.7-6.3); table on floor (13-27.1); adult opening microwave (19-20.5); adult touching cellphone (39.3-41.3, 43.9-54.1); bottle on table (240.3-251.9, 260.8-315.4); adult holding glass (240.3-251.9, 299.7-303.1); adult drinking from glass (240.3-250.1, 299.7-303.1); adult opening bottle (252.9-256.5); adult pouring into glass (255.4-259.7); adult closing bottle (258.7-260.8); adult touching bottle (281-299.7)

# Totals over these 20 videos

- Human relations: 224; right with **strict** words: 71 (31.7%).
- Right with **lenient** words (the 16 videos with the judge file, 177 human relations): 69 (39.0%).
- Relations written by V7: 359.

**Why the other human relations were not right** (lenient for the 16 videos with the judge file, exact words for the other 4):

| Reason | Human relations |
|---|---|
| words: the judge did not accept one of the three words | 32 |
| time: words accepted, overlap below 0.5 | 73 |
| used up: words and time fine, but that relation already counted for another row | 4 |
| nothing close written | 22 |
