# Test 3: object funnel

Rows are object kinds (no --gt_file: instances unknown).

## All
| run | group | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | all | 649 | 5% [3%-6%] | 4% [3%-6%] | 16% [13%-19%] | 75% [71%-79%] |

## Thing vs stuff
| run | kind | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | stuff | 91 | 3% [0%-7%] | 11% [5%-17%] | 29% [22%-35%] | 57% [49%-66%] |
| ReAct | thing | 558 | 5% [3%-7%] | 3% [2%-5%] | 14% [11%-17%] | 78% [73%-82%] |

## In a human relation or not
| run | in_relation | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | in a relation | 322 | 2% [0%-4%] | 4% [2%-6%] | 8% [5%-12%] | 86% [81%-91%] |
| ReAct | in no relation | 327 | 7% [4%-11%] | 5% [3%-7%] | 24% [20%-29%] | 64% [56%-71%] |

## By source
| run | source | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | ego4d | 172 | 4% [1%-9%] | 4% [2%-7%] | 15% [9%-22%] | 77% [64%-88%] |
| ReAct | epic_kitchen | 289 | 6% [3%-8%] | 2% [1%-5%] | 19% [15%-22%] | 73% [70%-78%] |
| ReAct | vidor | 188 | 4% [1%-7%] | 7% [4%-11%] | 14% [10%-18%] | 75% [69%-81%] |

## Most missed labels (O1 + O2)
| run | label missed / seen (most missed first) |
|---|---|
| ReAct | door 7/11, others 7/18, simmering 6/6, window 6/7, wall 4/33, faucet 3/12, sky 3/3, water 3/6, light 2/3, oven 2/11, bag 1/12, ceiling 1/3, chair 1/20, condiment 1/2, cookie 1/1 |

Exported 58 rows to label_objects.csv.