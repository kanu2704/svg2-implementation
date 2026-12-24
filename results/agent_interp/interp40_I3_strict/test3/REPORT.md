# Test 3: object funnel

Rows are object kinds (no --gt_file: instances unknown).

## All
| run | group | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | all | 649 | 5% [3%-7%] | 4% [3%-6%] | 21% [17%-24%] | 70% [66%-74%] |

## Thing vs stuff
| run | kind | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | stuff | 91 | 7% [2%-11%] | 12% [5%-20%] | 33% [26%-41%] | 48% [40%-58%] |
| ReAct | thing | 558 | 5% [3%-6%] | 3% [2%-5%] | 19% [15%-23%] | 73% [69%-78%] |

## In a human relation or not
| run | in_relation | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | in a relation | 322 | 2% [1%-4%] | 3% [1%-6%] | 8% [5%-10%] | 86% [81%-91%] |
| ReAct | in no relation | 327 | 7% [5%-11%] | 6% [3%-8%] | 33% [27%-40%] | 54% [46%-61%] |

## By source
| run | source | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | ego4d | 172 | 3% [1%-7%] | 3% [0%-5%] | 16% [11%-24%] | 77% [66%-86%] |
| ReAct | epic_kitchen | 289 | 6% [3%-8%] | 3% [2%-5%] | 26% [20%-33%] | 66% [59%-71%] |
| ReAct | vidor | 188 | 5% [3%-8%] | 8% [4%-13%] | 17% [13%-21%] | 70% [63%-77%] |

## Most missed labels (O1 + O2)
| run | label missed / seen (most missed first) |
|---|---|
| ReAct | others 9/18, door 6/11, simmering 6/6, wall 5/33, window 5/7, chair 3/20, floor 3/32, light 3/3, sky 3/3, water 3/6, faucet 2/12, fence 2/3, ceiling 1/3, cellphone 1/7, cookie 1/1 |

Exported 59 rows to label_objects.csv.