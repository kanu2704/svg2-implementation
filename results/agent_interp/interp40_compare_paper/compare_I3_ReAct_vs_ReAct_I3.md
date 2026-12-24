# Test 4 compare: ReAct -> ReAct+I3

**I3**: Same windows, 4 vs 8 vs 16 frames per skim
Hypothesis: Ctrl wins by looking closer, not by its schedule
Decision rule: If recall rises with frames and F1 falls: raise frame density for skims.

| metric | ReAct | ReAct+I3 | paired change [95% CI] | videos | CI excludes 0 |
|---|---|---|---|---|---|
| rel_recall | 28% | 37% | 8% [5% to 13%] | 40 | yes |
| rel_precision | 16% | 17% | 2% [-0% to 4%] | 40 | no |
| obj_recall | 84% | 82% | -2% [-5% to 1%] | 40 | no |
| obj_precision | 68% | 69% | 2% [-2% to 5%] | 40 | no |
| answered_rate | 100% | 100% | 0% [0% to 0%] | 40 | no |
| steps | 3.7 | 3.8 | 0.1 [-0.1 to 0.4] | 40 | no |



## Relation funnel before -> after
| stage | ReAct | ReAct+I3 | change |
|---|---|---|---|
| F0 not looked at | 14% | 6% | -8 pts |
| F1 not noticed | 25% | 27% | +2 pts |
| F2 object missing | 1% | 0% | -0 pts |
| F3 not written | 4% | 4% | +0 pts |
| F4 word wrong | 7% | 5% | -2 pts |
| F5 time wrong | 22% | 26% | +5 pts |
| right | 28% | 32% | +4 pts |

**Verdict on rel_recall: KEEP / act on it** (rule: gain >= 5% and CI above 0)
