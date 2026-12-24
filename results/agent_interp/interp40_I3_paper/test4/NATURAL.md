# Test 4 natural data (no new runs)

| run | videos | mean tool steps | answered after <= 3 tool steps | answer step failed | no relations in answer | focus windows > 4 s (silently clipped) | tool calls |
|---|---|---|---|---|---|---|---|
| ReAct | 40 | 3.8 | 17 | 0 | 0 | 0/4 | {'overview': 40, 'skim': 109, 'focus': 4} |

Steps vs recall is confounded (the agent decides how long to look): use I8 for the causal answer.
