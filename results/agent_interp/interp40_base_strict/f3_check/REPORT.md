# F3 check: why the answer step drops described relations (level `strict`)

Relations described by a reply with both objects in the final graph: **247**. Dropped (F3): **33** = **13.4%** (the overall drop rate). Kept = the final graph has some relation between the two (F4, F5 or right).

For each fact: how many relations have it, and how many of those were dropped. A drop rate well above the overall rate (and with enough relations) points to a cause.

## reversed_in_final

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 247 | 33 | 13.4% | 100% |

## support

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 1 | 59 | 25 | 42.4% | 76% |
| 2-3 | 94 | 7 | 7.4% | 21% |
| 4+ | 94 | 1 | 1.1% | 3% |

## tools

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| overview only | 10 | 1 | 10.0% | 3% |
| skim/focus | 237 | 32 | 13.5% | 97% |

## reply_time

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| given | 242 | 32 | 13.2% | 97% |
| none / [0,0] | 5 | 1 | 20.0% | 3% |

## pred_in_vocab

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 8 | 2 | 25.0% | 6% |
| yes | 239 | 31 | 13.0% | 94% |

## last_seen

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| earlier step | 98 | 15 | 15.3% | 45% |
| last tool step | 149 | 18 | 12.1% | 55% |

## history

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 100-199 | 140 | 20 | 14.3% | 61% |
| 200+ | 40 | 11 | 27.5% | 33% |
| 50-99 | 59 | 2 | 3.4% | 6% |
| <50 | 8 | 0 | 0.0% | 0% |

## rel_type

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| action | 158 | 30 | 19.0% | 91% |
| spatial | 89 | 3 | 3.4% | 9% |

## source

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| ego4d | 64 | 10 | 15.6% | 30% |
| epic_kitchen | 62 | 21 | 33.9% | 64% |
| vidor | 121 | 2 | 1.7% | 6% |

## Reading it

- 0 of the 33 dropped relations are in the final graph the other way round (object -> subject): they were not dropped, only reversed.
- Example cases are in cases.csv (column reply_triplets: what the replies said; final_between: what the final graph has between the two objects).
