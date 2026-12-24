# F3 check: why the answer step drops described relations (level `paper`)

Relations described by a reply with both objects in the final graph: **294**. Dropped (F3): **18** = **6.1%** (the overall drop rate). Kept = the final graph has some relation between the two (F4, F5 or right).

For each fact: how many relations have it, and how many of those were dropped. A drop rate well above the overall rate (and with enough relations) points to a cause.

## reversed_in_final

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 293 | 17 | 5.8% | 94% |
| yes | 1 | 1 | 100.0% | 6% |

## support

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 1 | 69 | 12 | 17.4% | 67% |
| 2-3 | 93 | 5 | 5.4% | 28% |
| 4+ | 132 | 1 | 0.8% | 6% |

## tools

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| overview only | 9 | 0 | 0.0% | 0% |
| skim/focus | 285 | 18 | 6.3% | 100% |

## reply_time

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| given | 290 | 18 | 6.2% | 100% |
| none / [0,0] | 4 | 0 | 0.0% | 0% |

## pred_in_vocab

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 7 | 2 | 28.6% | 11% |
| yes | 287 | 16 | 5.6% | 89% |

## last_seen

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| earlier step | 115 | 8 | 7.0% | 44% |
| last tool step | 179 | 10 | 5.6% | 56% |

## history

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 100-199 | 173 | 13 | 7.5% | 72% |
| 200+ | 43 | 5 | 11.6% | 28% |
| 50-99 | 70 | 0 | 0.0% | 0% |
| <50 | 8 | 0 | 0.0% | 0% |

## rel_type

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| action | 176 | 16 | 9.1% | 89% |
| spatial | 118 | 2 | 1.7% | 11% |

## source

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| ego4d | 76 | 5 | 6.6% | 28% |
| epic_kitchen | 74 | 12 | 16.2% | 67% |
| vidor | 144 | 1 | 0.7% | 6% |

## Reading it

- 1 of the 18 dropped relations are in the final graph the other way round (object -> subject): they were not dropped, only reversed.
- Example cases are in cases.csv (column reply_triplets: what the replies said; final_between: what the final graph has between the two objects).
