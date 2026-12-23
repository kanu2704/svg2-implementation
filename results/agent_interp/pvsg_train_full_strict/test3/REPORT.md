# Test 3: object funnel

Rows are object kinds (no --gt_file: instances unknown).

## All
| run | group | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | all | 4273 | 4% [4%-5%] | 5% [4%-6%] | 17% [16%-18%] | 74% [72%-75%] |

## Thing vs stuff
| run | kind | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | stuff | 746 | 5% [3%-6%] | 12% [9%-15%] | 27% [25%-30%] | 56% [53%-59%] |
| ReAct | thing | 3527 | 4% [4%-5%] | 3% [3%-4%] | 15% [14%-16%] | 77% [76%-79%] |

## In a human relation or not
| run | in_relation | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | in a relation | 2247 | 2% [1%-2%] | 2% [1%-3%] | 8% [7%-9%] | 88% [87%-90%] |
| ReAct | in no relation | 2026 | 7% [6%-8%] | 8% [7%-10%] | 27% [25%-29%] | 57% [55%-60%] |

## By source
| run | source | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | ego4d | 685 | 5% [3%-6%] | 4% [2%-6%] | 18% [15%-21%] | 74% [70%-78%] |
| ReAct | epic_kitchen | 1233 | 4% [3%-6%] | 2% [1%-3%] | 22% [20%-25%] | 71% [69%-74%] |
| ReAct | vidor | 2355 | 4% [4%-5%] | 7% [6%-8%] | 14% [13%-16%] | 75% [73%-77%] |

## Most missed labels (O1 + O2)
| run | label missed / seen (most missed first) |
|---|---|
| ReAct | door 45/91, wall 40/250, window 40/69, sky 29/33, simmering 20/20, ceiling 14/21, tree 14/63, floor 11/224, paper 11/32, faucet 10/56, light 9/24, rock 9/9, fence 8/35, tv 8/17, water 8/33 |

Exported 60 rows to label_objects.csv.