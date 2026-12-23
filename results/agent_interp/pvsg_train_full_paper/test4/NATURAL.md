# Test 4 natural data (no new runs)

| run | videos | mean tool steps | answered after <= 3 tool steps | answer step failed | no relations in answer | focus windows > 4 s (silently clipped) | tool calls |
|---|---|---|---|---|---|---|---|
| ReAct | 338 | 3.5 | 216 | 0 | 0 | 1/31 | {'overview': 338, 'skim': 809, 'focus': 31} |

Steps vs recall is confounded (the agent decides how long to look): use I8 for the causal answer.
