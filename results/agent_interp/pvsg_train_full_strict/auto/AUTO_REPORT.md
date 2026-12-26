# Model labelling, checked by control questions

Models (tags): C. A job is trusted if every model gets >= 85% of its controls right and, with two models, they agree on the real questions (kappa >= 0.6).
With two models, only answers on which both agree are kept (the rest: unsure).

| job | model | real answered | controls right | accuracy | yes-controls said yes | no-controls said no | real: cannot_tell | kappa A-B (real) | trusted |
|---|---|---|---|---|---|---|---|---|---|
| T2 | C | 0/75 | 0/0 | - | - | - | 0 | - | no |
| T3v | C | 0/30 | 0/0 | - | - | - | 0 | - | no |
| T3n | C | 0/30 | 0/0 | - | - | - | 0 | - | no |
| T4 | C | 0/249 | 0/0 | - | - | - | 0 | - | no |
| T5 | C | 150/150 | 30/44 | 68% | - | - | 0 | - | no |

T5 controls, C: 37/44 if never_planned and too_coarse count as one ('not looked at closely').

## T2: are the 'unlabelled' predictions true?
| bucket | decided | true |
|---|---|---|
| unlabelled, supported | 0 | 0% |
| unlabelled, unsupported | 0 | 0% |

Precision vs human labels: 10%. If the true unlabelled ones are counted: 10%. (T2 NOT trusted: controls below the bar)

## T4: judge audit (I9)
| judge class | pairs | acceptable | not | unsure | share acceptable |
|---|---|---|---|---|---|
| hypernym/hyponym | 92 | 0 | 0 | 92 | - |
| identical | 3 | 0 | 0 | 3 | - |
| semantic overlap | 100 | 0 | 0 | 100 | - |
| synonym | 54 | 0 | 0 | 54 | - |
Rule: if < 70% of 'semantic overlap' pairs are acceptable, use the middle level instead of lenient. (T4 NOT trusted)

## T5: why relations were missed
| Test 1 stage | reason | cases |
|---|---|---|
| F0 not looked at | label_doubt | 1 |
| F0 not looked at | never_planned | 4 |
| F0 not looked at | other | 2 |
| F0 not looked at | too_coarse | 6 |
| F0 not looked at | wrong_query | 2 |
| F1 not noticed | label_doubt | 7 |
| F1 not noticed | other | 5 |
| F1 not noticed | renamed_or_merged | 22 |
| F1 not noticed | seen_then_ignored | 14 |
| F1 not noticed | too_coarse | 8 |
| F1 not noticed | vlm_wrong | 3 |
| F1 not noticed | wrong_query | 1 |
| F2 object missing | renamed_or_merged | 9 |
| F2 object missing | seen_then_ignored | 1 |
| F3 not written | label_doubt | 1 |
| F3 not written | renamed_or_merged | 2 |
| F3 not written | seen_then_ignored | 11 |
| F3 not written | too_coarse | 1 |
| F4 word wrong | label_doubt | 2 |
| F4 word wrong | other | 6 |
| F4 word wrong | renamed_or_merged | 10 |
| F4 word wrong | seen_then_ignored | 4 |
| F4 word wrong | too_coarse | 2 |
| F4 word wrong | tool_mismatch | 1 |
| F4 word wrong | vlm_wrong | 5 |
| F5 time wrong | other | 5 |
| F5 time wrong | seen_then_ignored | 5 |
| F5 time wrong | too_coarse | 9 |
| F5 time wrong | vlm_wrong | 1 |
(T5 NOT trusted)
