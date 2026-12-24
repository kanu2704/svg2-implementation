# F3 check: why the answer step drops described relations (level `strict`)

Relations described by a reply with both objects in the final graph: **1938**. Dropped (F3): **208** = **10.7%** (the overall drop rate). Kept = the final graph has some relation between the two (F4, F5 or right).

For each fact: how many relations have it, and how many of those were dropped. A drop rate well above the overall rate (and with enough relations) points to a cause.

## reversed_in_final

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 1928 | 198 | 10.3% | 95% |
| yes | 10 | 10 | 100.0% | 5% |

## support

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 1 | 392 | 125 | 31.9% | 60% |
| 2-3 | 608 | 69 | 11.3% | 33% |
| 4+ | 938 | 14 | 1.5% | 7% |

## tools

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| overview only | 128 | 23 | 18.0% | 11% |
| skim/focus | 1810 | 185 | 10.2% | 89% |

## reply_time

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| given | 1893 | 193 | 10.2% | 93% |
| none / [0,0] | 45 | 15 | 33.3% | 7% |

## pred_in_vocab

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| no | 29 | 14 | 48.3% | 7% |
| yes | 1909 | 194 | 10.2% | 93% |

## last_seen

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| earlier step | 808 | 141 | 17.5% | 68% |
| last tool step | 1130 | 67 | 5.9% | 32% |

## history

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| 100-199 | 1007 | 125 | 12.4% | 60% |
| 200+ | 106 | 31 | 29.2% | 15% |
| 50-99 | 776 | 51 | 6.6% | 25% |
| <50 | 49 | 1 | 2.0% | 0% |

## rel_type

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| action | 1130 | 158 | 14.0% | 76% |
| spatial | 808 | 50 | 6.2% | 24% |

## source

| value | relations | dropped | drop rate | share of all drops |
|---|---|---|---|---|
| ego4d | 262 | 41 | 15.6% | 20% |
| epic_kitchen | 251 | 74 | 29.5% | 36% |
| vidor | 1425 | 93 | 6.5% | 45% |

## Reading it

- 10 of the 208 dropped relations are in the final graph the other way round (object -> subject): they were not dropped, only reversed.
- Example cases are in cases.csv (column reply_triplets: what the replies said; final_between: what the final graph has between the two objects).
