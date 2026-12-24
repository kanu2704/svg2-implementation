# F3 check: why the answer step drops described relations (level `paper`)

Relations described by a reply with both objects in the final graph: **2488**. Dropped (F3): **140** = **5.6%** (the overall drop rate). Kept = the final graph has some relation between the two (F4, F5 or right).

For each fact: how many relations have it, and how many of those were dropped. A drop rate well above the overall rate (and with enough relations) points to a cause.

## reversed_in_final

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 2471 | 123 | 5.0% | 88% |
| yes | 17 | 17 | 100.0% | 12% |

## support

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 1 | 391 | 81 | 20.7% | 58% |
| 2-3 | 641 | 45 | 7.0% | 32% |
| 4+ | 1456 | 14 | 1.0% | 10% |

## tools

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| overview only | 154 | 30 | 19.5% | 21% |
| skim/focus | 2334 | 110 | 4.7% | 79% |

## reply_time

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| given | 2430 | 120 | 4.9% | 86% |
| none / [0,0] | 58 | 20 | 34.5% | 14% |

## pred_in_vocab

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 41 | 17 | 41.5% | 12% |
| yes | 2447 | 123 | 5.0% | 88% |

## last_seen

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| earlier step | 975 | 98 | 10.1% | 70% |
| last tool step | 1513 | 42 | 2.8% | 30% |

## history

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 100-199 | 1295 | 90 | 6.9% | 64% |
| 200+ | 131 | 14 | 10.7% | 10% |
| 50-99 | 998 | 35 | 3.5% | 25% |
| <50 | 64 | 1 | 1.6% | 1% |

## rel_type

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| action | 1361 | 92 | 6.8% | 66% |
| spatial | 1127 | 48 | 4.3% | 34% |

## source

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| ego4d | 343 | 32 | 9.3% | 23% |
| epic_kitchen | 306 | 35 | 11.4% | 25% |
| vidor | 1839 | 73 | 4.0% | 52% |

## Reading it

- 17 of the 140 dropped relations are in the final graph the other way round (object -> subject): they were not dropped, only reversed.
- Example cases are in cases.csv (column reply_triplets: what the replies said; final_between: what the final graph has between the two objects).
