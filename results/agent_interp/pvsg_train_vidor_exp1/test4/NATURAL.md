# Test 4 natural data (no new runs)

| run | videos | mean tool steps | answered after <= 3 tool steps | answer step failed | no relations in answer | focus windows > 4 s (silently clipped) | tool calls |
|---|---|---|---|---|---|---|---|
| ReAct | 249 | 3.3 | 193 | 0 | 0 | 1/28 | {'overview': 249, 'skim': 537, 'focus': 28} |

Steps vs recall is confounded (the agent decides how long to look): use I8 for the causal answer.
