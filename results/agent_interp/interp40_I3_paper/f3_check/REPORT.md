# F3 check: why the answer step drops described relations (level `paper`)

Relations described by a reply with both objects in the final graph: **326**. Dropped (F3): **19** = **5.8%** (the overall drop rate). Kept = the final graph has some relation between the two (F4, F5 or right).

For each fact: how many relations have it, and how many of those were dropped. A drop rate well above the overall rate (and with enough relations) points to a cause.

## reversed_in_final

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 319 | 12 | 3.8% | 63% |
| yes | 7 | 7 | 100.0% | 37% |

## support

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 1 | 79 | 14 | 17.7% | 74% |
| 2-3 | 99 | 5 | 5.1% | 26% |
| 4+ | 148 | 0 | 0.0% | 0% |

## tools

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| overview only | 16 | 10 | 62.5% | 53% |
| skim/focus | 310 | 9 | 2.9% | 47% |

## reply_time

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| given | 318 | 12 | 3.8% | 63% |
| none / [0,0] | 8 | 7 | 87.5% | 37% |

## pred_in_vocab

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 8 | 5 | 62.5% | 26% |
| yes | 318 | 14 | 4.4% | 74% |

## last_seen

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| earlier step | 152 | 17 | 11.2% | 89% |
| last tool step | 174 | 2 | 1.1% | 11% |

## history

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 100-199 | 179 | 8 | 4.5% | 42% |
| 200+ | 61 | 6 | 9.8% | 32% |
| 50-99 | 80 | 4 | 5.0% | 21% |
| <50 | 6 | 1 | 16.7% | 5% |

## rel_type

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| action | 200 | 9 | 4.5% | 47% |
| spatial | 126 | 10 | 7.9% | 53% |

## source

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| ego4d | 96 | 6 | 6.2% | 32% |
| epic_kitchen | 78 | 5 | 6.4% | 26% |
| vidor | 152 | 8 | 5.3% | 42% |

## Reading it

- 7 of the 19 dropped relations are in the final graph the other way round (object -> subject): they were not dropped, only reversed.
- Example cases are in cases.csv (column reply_triplets: what the replies said; final_between: what the final graph has between the two objects).
