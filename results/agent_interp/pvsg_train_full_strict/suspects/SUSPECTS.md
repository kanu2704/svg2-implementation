# Known suspects (problems seen before; check whether they are still there)

A flagged signal is a symptom, not proof. Confirm with the Test 4 intervention named in the README.

| id | problem | caught by | logging needed |
|---|---|---|---|
| B4 | Focus window silently cut to 4 s | Test 1 F0, Test 4 natural, Test 5 tool_mismatch | requested_window / used_window per step |
| B5 | Pure ReAct answers after very few steps | Test 1 F0, Test 4 natural + I8, Test 5 answered_early | - |
| B6 | Overview has only 4-6 frames for any length | Test 3 O1 by video length, Test 1 F0/F1, I3 | - |
| C7 | Catalog update reads only the first 2000 chars | Test 3 O2 (mentioned, then lost) | catalog_after, catalog_update_input_chars |
| C8 | Second instance of a known kind is merged | Test 3 counting table | --gt_file with instances |
| C9 | One extra catalog call per step (cost) | cost only | model_calls per step |
| D10 | Whole history in one answer prompt | Test 1 F3, Test 2 unsupported, Test 5 answer_step_broke, I4 | answer_log.json, reply_triplets |
| D11 | Answer fails twice -> no graph | Test 4 natural; official score must count it as 0 | answer_log.json |

## ReAct
| id | signal | still showing? |
|---|---|---|
| B4 | 0/31 focus calls cut; 0/338 'not looked at' (F0) relations were inside a window the agent asked for but never got | - |
| B5 | 216/338 videos answered after <= 3 tool steps; F0 share 7% in those vs 13% in the rest | YES |
| B6 | gap between overview frames: median 10.2s, max 92.9s; objects never mentioned: long videos 4%, medium videos 5%, short videos 4% | YES |
| C7 | not an Entity-anchored run | - |
| C8 | n/a: needs --gt_file with object instances (PVSG has them; SVG2 does not) | - |
| C9 | not an Entity-anchored run | - |
| D10 | F3 (not written) share: 4% in videos with shorter history vs 7% with longer history; answer step failed in 0/338 videos | YES |
| D11 | 0/338 videos end with no relations (0 from a failed answer step). They must count as 0 in the official score, not be skipped | - |
