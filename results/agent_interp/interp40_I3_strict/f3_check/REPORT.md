# F3 check: why the answer step drops described relations (level `strict`)

Relations described by a reply with both objects in the final graph: **267**. Dropped (F3): **18** = **6.7%** (the overall drop rate). Kept = the final graph has some relation between the two (F4, F5 or right).

For each fact: how many relations have it, and how many of those were dropped. A drop rate well above the overall rate (and with enough relations) points to a cause.

## reversed_in_final

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 266 | 17 | 6.4% | 94% |
| yes | 1 | 1 | 100.0% | 6% |

## support

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 1 | 79 | 14 | 17.7% | 78% |
| 2-3 | 82 | 3 | 3.7% | 17% |
| 4+ | 106 | 1 | 0.9% | 6% |

## tools

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| overview only | 7 | 2 | 28.6% | 11% |
| skim/focus | 260 | 16 | 6.2% | 89% |

## reply_time

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| given | 264 | 16 | 6.1% | 89% |
| none / [0,0] | 3 | 2 | 66.7% | 11% |

## pred_in_vocab

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 4 | 1 | 25.0% | 6% |
| yes | 263 | 17 | 6.5% | 94% |

## last_seen

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| earlier step | 132 | 13 | 9.8% | 72% |
| last tool step | 135 | 5 | 3.7% | 28% |

## history

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 100-199 | 155 | 11 | 7.1% | 61% |
| 200+ | 45 | 6 | 13.3% | 33% |
| 50-99 | 62 | 1 | 1.6% | 6% |
| <50 | 5 | 0 | 0.0% | 0% |

## rel_type

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| action | 179 | 16 | 8.9% | 89% |
| spatial | 88 | 2 | 2.3% | 11% |

## source

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| ego4d | 77 | 8 | 10.4% | 44% |
| epic_kitchen | 70 | 9 | 12.9% | 50% |
| vidor | 120 | 1 | 0.8% | 6% |

## Reading it

- 1 of the 18 dropped relations are in the final graph the other way round (object -> subject): they were not dropped, only reversed.
- Example cases are in cases.csv (column reply_triplets: what the replies said; final_between: what the final graph has between the two objects).
