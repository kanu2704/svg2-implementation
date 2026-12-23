# Test 3: object funnel

Rows are object kinds (no --gt_file: instances unknown).

## All
| run | group | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | all | 1454 | 8% [7%-10%] | 7% [6%-8%] | 0% [0%-0%] | 85% [83%-87%] |

## Thing vs stuff
| run | kind | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | stuff | 225 | 4% [2%-6%] | 17% [12%-22%] | 0% [0%-0%] | 79% [74%-84%] |
| ReAct | thing | 1229 | 9% [8%-11%] | 5% [4%-6%] | 0% [0%-0%] | 86% [84%-88%] |

## In a human relation or not
| run | in_relation | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | in a relation | 1454 | 8% [7%-10%] | 7% [6%-8%] | 0% [0%-0%] | 85% [83%-87%] |

## By source
| run | source | labels | O1 never mentioned | O2 mentioned, lost | O3 found, name only lenient | O4 found, name fine |
|---|---|---|---|---|---|---|
| ReAct | vidor | 1454 | 8% [7%-10%] | 7% [6%-8%] | 0% [0%-0%] | 85% [83%-87%] |

## Most missed labels (O1 + O2)
| run | label missed / seen (most missed first) |
|---|---|
| ReAct | child 24/138, wall 16/35, cabinet 10/22, others 10/14, mat 9/16, floor 8/95, sofa 8/45, chair 7/60, ground 7/31, window 7/8, door 6/9, tree 6/15, bottle 5/11, table 5/66, basket 4/9 |

Exported 30 rows to label_objects.csv.