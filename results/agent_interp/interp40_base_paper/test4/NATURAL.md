# Test 4 natural data (no new runs)

| run | videos | mean tool steps | answered after <= 3 tool steps | answer step failed | no relations in answer | focus windows > 4 s (silently clipped) | tool calls |
|---|---|---|---|---|---|---|---|
| ReAct | 40 | 3.7 | 22 | 0 | 0 | 0/2 | {'overview': 40, 'skim': 105, 'focus': 2} |

Steps vs recall is confounded (the agent decides how long to look): use I8 for the causal answer.
