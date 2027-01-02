# Stage 1: agy/gemini-4-hydrogen-low

Code efa3e1a1. Tuning videos only. F1 at tIoU 0.5; each dataset is scored with its own word lists. The range in brackets is a 95% range over videos; if it includes 0, the difference may be chance.

## vidor (15 videos)

| method | words | F1 | vs base | precision | recall | short-action F1 | vs base | short recall | images sent per video |
|---|---|---|---|---|---|---|---|---|---|
| base | strict | **19.5** | - | 29.8 | 14.5 | **11.0** | - | 7.4 | 18 |
| double_check | strict | **20.6** | +1.1 [-1.1, +3.0] | 31.7 | 15.3 | **10.8** | -0.2 [-1.7, +0.5] | 7.4 | 23 |
| change_map | strict | **17.9** | -1.6 [-9.1, +3.8] | 27.5 | 13.3 | **20.7** | +9.7 [+0.0, +23.0] | 18.5 | 18 |
| base | lenient | **24.9** | - | 38.0 | 18.5 | **11.8** | - | 7.4 | 18 |
| double_check | lenient | **26.0** | +1.2 [-1.1, +3.0] | 40.0 | 19.3 | **11.6** | -0.2 [-1.6, +0.5] | 7.4 | 23 |
| change_map | lenient | **27.1** | +2.2 [-3.6, +6.7] | 41.7 | 20.1 | **25.3** | +13.6 [+0.0, +22.6] | 22.2 | 18 |

Short actions (1-4 s): 27 true ones.

**If the model had read the same frames perfectly** (ceiling of frame choice + notebook): base 88.9 (short 63.4); double_check 88.9 (short 63.4); change_map 84.4 (short 61.3)

| Why true relations were missed | base | double_check | change_map |
|---|---|---|---|
| right | 36 (14%) | 38 (15%) | 33 (13%) |
| no frame fell inside it (frame choice) | 7 (3%) | 7 (3%) | 21 (8%) |
| a frame fell inside it, but the person or thing was never registered (model) | 21 (8%) | 21 (8%) | 29 (12%) |
| the pair was reported at that time, but with another relation word (model / word list) | 76 (31%) | 76 (31%) | 60 (24%) |
| a frame fell inside it, both things were registered, never reported (model) | 36 (14%) | 36 (14%) | 49 (20%) |
| right once the same words under different IDs are joined (the model changed the ID) | 0 (0%) | 0 (0%) | 1 (0%) |
| right words, but tIoU under 0.5 (times) | 72 (29%) | 70 (28%) | 51 (20%) |
| right words and times, but that prediction already paid for another true relation | 1 (0%) | 1 (0%) | 5 (2%) |

| Short actions only | base | double_check | change_map |
|---|---|---|---|
| right | 2 (7%) | 2 (7%) | 5 (19%) |
| no frame fell inside it (frame choice) | 2 (7%) | 2 (7%) | 4 (15%) |
| a frame fell inside it, but the person or thing was never registered (model) | 1 (4%) | 1 (4%) | 0 (0%) |
| the pair was reported at that time, but with another relation word (model / word list) | 14 (52%) | 14 (52%) | 11 (41%) |
| a frame fell inside it, both things were registered, never reported (model) | 1 (4%) | 1 (4%) | 0 (0%) |
| right once the same words under different IDs are joined (the model changed the ID) | 0 (0%) | 0 (0%) | 0 (0%) |
| right words, but tIoU under 0.5 (times) | 7 (26%) | 7 (26%) | 7 (26%) |
| right words and times, but that prediction already paid for another true relation | 0 (0%) | 0 (0%) | 0 (0%) |

| Why predictions did not count | base | double_check | change_map |
|---|---|---|---|
| right | 36 (30%) | 38 (32%) | 33 (28%) |
| right words, wrong times | 41 (34%) | 37 (31%) | 32 (27%) |
| right words and times, but the true relation was already matched | 5 (4%) | 6 (5%) | 5 (4%) |
| these words are never true in this video (invented, or not labelled) | 39 (32%) | 39 (32%) | 50 (42%) |

Double-check: of the marks it put in doubt ("?") that the labels can judge, 23 were really wrong and 9 were right.
Model replies: base: 0 unreadable, 0 frames skipped, 0 words not in the list; double_check: 0 unreadable, 0 frames skipped, 0 words not in the list; change_map: 0 unreadable, 0 frames skipped, 0 words not in the list

## vidvrd (10 videos)

| method | words | F1 | vs base | precision | recall | images sent per video |
|---|---|---|---|---|---|---|
| base | strict | **19.0** | - | 23.2 | 16.1 | 14 |
| double_check | strict | **20.0** | +1.0 [+0.0, +3.3] | 24.4 | 16.9 | 17 |
| change_map | strict | **14.9** | -4.1 [-9.5, +2.5] | 17.9 | 12.7 | 14 |
| base | lenient | **44.0** | - | 53.7 | 37.3 | 14 |
| double_check | lenient | **46.0** | +2.0 [+0.0, +6.6] | 56.1 | 39.0 | 17 |
| change_map | lenient | **38.6** | -5.4 [-15.6, +2.2] | 46.4 | 33.1 | 14 |

Scored only inside the labelled 30-frame windows, so lengths are cut off and short actions are not reported here.

**If the model had read the same frames perfectly** (ceiling of frame choice + notebook): base 94.9; double_check 94.9; change_map 89.4

| Why true relations were missed | base | double_check | change_map |
|---|---|---|---|
| right | 19 (16%) | 20 (17%) | 15 (13%) |
| no frame fell inside it (frame choice) | 2 (2%) | 2 (2%) | 8 (7%) |
| a frame fell inside it, but the person or thing was never registered (model) | 0 (0%) | 0 (0%) | 0 (0%) |
| the pair was reported at that time, but with another relation word (model / word list) | 72 (61%) | 72 (61%) | 76 (64%) |
| a frame fell inside it, both things were registered, never reported (model) | 3 (3%) | 3 (3%) | 3 (3%) |
| right once the same words under different IDs are joined (the model changed the ID) | 0 (0%) | 0 (0%) | 0 (0%) |
| right words, but tIoU under 0.5 (times) | 16 (14%) | 15 (13%) | 11 (9%) |
| right words and times, but that prediction already paid for another true relation | 6 (5%) | 6 (5%) | 5 (4%) |

| Why predictions did not count | base | double_check | change_map |
|---|---|---|---|
| right | 19 (23%) | 20 (24%) | 15 (18%) |
| right words, wrong times | 8 (10%) | 7 (9%) | 4 (5%) |
| right words and times, but the true relation was already matched | 0 (0%) | 0 (0%) | 0 (0%) |
| these words are never true in this video (invented, or not labelled) | 55 (67%) | 55 (67%) | 65 (77%) |

Double-check: of the marks it put in doubt ("?") that the labels can judge, 2 were really wrong and 3 were right.
Model replies: base: 0 unreadable, 0 frames skipped, 0 words not in the list; double_check: 0 unreadable, 0 frames skipped, 0 words not in the list; change_map: 0 unreadable, 0 frames skipped, 0 words not in the list

## pvsg (15 videos)

| method | words | F1 | vs base | precision | recall | short-action F1 | vs base | short recall | images sent per video |
|---|---|---|---|---|---|---|---|---|---|
| base | strict | **16.8** | - | 12.9 | 23.9 | **17.7** | - | 25.8 | 47 |
| double_check | strict | **17.5** | +0.7 [+0.1, +1.9] | 13.6 | 24.5 | **19.2** | +1.5 [+0.3, +3.2] | 25.8 | 80 |
| change_map | strict | **13.8** | -3.0 [-6.4, +0.1] | 10.9 | 18.9 | **7.1** | -10.5 [-16.9, -3.9] | 9.7 | 47 |
| base | lenient | **26.9** | - | 20.7 | 38.4 | **17.7** | - | 25.8 | 47 |
| double_check | lenient | **27.8** | +0.9 [-1.1, +2.6] | 21.6 | 39.0 | **19.2** | +1.5 [-2.3, +3.8] | 25.8 | 80 |
| change_map | lenient | **26.2** | -0.7 [-4.7, +2.6] | 20.7 | 35.8 | **9.5** | -8.1 [-18.8, +0.7] | 12.9 | 47 |

Short actions (1-4 s): 31 true ones.

**If the model had read the same frames perfectly** (ceiling of frame choice + notebook): base 89.7 (short 60.9); double_check 89.7 (short 60.9); change_map 89.0 (short 59.6)

| Why true relations were missed | base | double_check | change_map |
|---|---|---|---|
| right | 38 (24%) | 39 (25%) | 30 (19%) |
| no frame fell inside it (frame choice) | 6 (4%) | 6 (4%) | 8 (5%) |
| a frame fell inside it, but the person or thing was never registered (model) | 46 (29%) | 46 (29%) | 50 (31%) |
| the pair was reported at that time, but with another relation word (model / word list) | 28 (18%) | 30 (19%) | 21 (13%) |
| a frame fell inside it, both things were registered, never reported (model) | 15 (9%) | 15 (9%) | 19 (12%) |
| right once the same words under different IDs are joined (the model changed the ID) | 4 (3%) | 4 (3%) | 4 (3%) |
| right words, but tIoU under 0.5 (times) | 22 (14%) | 19 (12%) | 27 (17%) |
| right words and times, but that prediction already paid for another true relation | 0 (0%) | 0 (0%) | 0 (0%) |

| Short actions only | base | double_check | change_map |
|---|---|---|---|
| right | 8 (26%) | 8 (26%) | 3 (10%) |
| no frame fell inside it (frame choice) | 4 (13%) | 4 (13%) | 7 (23%) |
| a frame fell inside it, but the person or thing was never registered (model) | 3 (10%) | 3 (10%) | 1 (3%) |
| the pair was reported at that time, but with another relation word (model / word list) | 4 (13%) | 6 (19%) | 4 (13%) |
| a frame fell inside it, both things were registered, never reported (model) | 4 (13%) | 4 (13%) | 4 (13%) |
| right once the same words under different IDs are joined (the model changed the ID) | 0 (0%) | 0 (0%) | 0 (0%) |
| right words, but tIoU under 0.5 (times) | 8 (26%) | 6 (19%) | 12 (39%) |
| right words and times, but that prediction already paid for another true relation | 0 (0%) | 0 (0%) | 0 (0%) |

| Why predictions did not count | base | double_check | change_map |
|---|---|---|---|
| right | 38 (13%) | 39 (14%) | 30 (11%) |
| right words, wrong times | 40 (14%) | 35 (12%) | 41 (15%) |
| right words and times, but the true relation was already matched | 2 (1%) | 2 (1%) | 1 (0%) |
| these words are never true in this video (invented, or not labelled) | 214 (73%) | 211 (74%) | 204 (74%) |

Double-check: of the marks it put in doubt ("?") that the labels can judge, 22 were really wrong and 28 were right.
Model replies: base: 0 unreadable, 16 frames skipped, 0 words not in the list; double_check: 0 unreadable, 16 frames skipped, 0 words not in the list; change_map: 0 unreadable, 16 frames skipped, 0 words not in the list
