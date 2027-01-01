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
- For the last 4 videos the judge file was not saved (scores-only videos), so only **Strict** can be shown; **Lenient** is marked n/a and the reasons use exact words.

# 0018_3057666738 (vidor, 90.0 s)

![Change map and looks for 0018_3057666738](v7_pilot_maps/0018_3057666738.png){width=100%}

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
