# Test 4 compare: ReAct -> ReAct+I3

**I3**: Same windows, 4 vs 8 vs 16 frames per skim
Hypothesis: Ctrl wins by looking closer, not by its schedule
Decision rule: If recall rises with frames and F1 falls: raise frame density for skims.

| metric | ReAct | ReAct+I3 | paired change [95% CI] | videos | CI excludes 0 |
|---|---|---|---|---|---|
| rel_recall | 21% | 25% | 4% [1% to 7%] | 40 | yes |
| rel_precision | 11% | 11% | 0% [-1% to 2%] | 40 | no |
| obj_recall | 72% | 69% | -3% [-6% to -0%] | 40 | yes |
| obj_precision | 58% | 58% | 0% [-3% to 3%] | 40 | no |
| answered_rate | 100% | 100% | 0% [0% to 0%] | 40 | no |
| steps | 3.7 | 3.8 | 0.1 [-0.1 to 0.4] | 40 | no |



## Relation funnel before -> after
| stage | ReAct | ReAct+I3 | change |
|---|---|---|---|
| F0 not looked at | 14% | 6% | -8 pts |
| F1 not noticed | 35% | 38% | +4 pts |
| F2 object missing | 1% | 1% | +0 pts |
| F3 not written | 7% | 4% | -3 pts |
| F4 word wrong | 12% | 14% | +2 pts |
| F5 time wrong | 12% | 14% | +3 pts |
| right | 20% | 23% | +2 pts |

**Verdict on rel_recall: WORSE** (rule: gain >= 5% and CI above 0)
