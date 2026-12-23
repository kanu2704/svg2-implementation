# Test 1: relation funnel (matching level `strict`, tIoU >= 0.5)

F1 method: {'triplets': 2346, 'frames': 110}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 2456 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 2456 | 4% [4%-6%] | 44% [40%-48%] | 1% [1%-2%] | 3% [2%-4%] | 14% [12%-17%] | 12% [11%-14%] | 20% [18%-23%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 2456 | 4% [4%-6%] | 44% [40%-48%] | 1% [1%-2%] | 3% [2%-4%] | 14% [12%-17%] | 12% [11%-14%] | 20% [18%-23%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | vidor | 2456 | 4% [4%-6%] | 44% [40%-48%] | 1% [1%-2%] | 3% [2%-4%] | 14% [12%-17%] | 12% [11%-14%] | 20% [18%-23%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 1226 | 8% [7%-10%] | 39% [35%-44%] | 0% [0%-1%] | 4% [2%-5%] | 20% [17%-23%] | 15% [12%-18%] | 13% [11%-16%] |
| ReAct | spatial | 1230 | 1% [0%-1%] | 49% [44%-54%] | 2% [1%-3%] | 2% [1%-3%] | 9% [7%-12%] | 10% [7%-12%] | 27% [23%-32%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 1343 | 0% [0%-0%] | 45% [41%-50%] | 2% [1%-3%] | 2% [1%-3%] | 9% [7%-12%] | 11% [9%-14%] | 30% [26%-34%] |
| ReAct | medium (10-50%) | 629 | 0% [0%-1%] | 42% [36%-48%] | 0% [0%-1%] | 3% [1%-4%] | 24% [20%-27%] | 18% [15%-22%] | 13% [9%-16%] |
| ReAct | short (<10% of video) | 484 | 22% [18%-26%] | 45% [40%-51%] | 0% [0%-0%] | 5% [3%-7%] | 17% [13%-21%] | 7% [5%-10%] | 4% [3%-7%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 437 | 11% [7%-14%] | 46% [41%-52%] | 0% [0%-0%] | 3% [2%-6%] | 17% [14%-21%] | 12% [9%-15%] | 10% [7%-14%] |
| ReAct | middle third | 1596 | 2% [1%-3%] | 45% [40%-49%] | 2% [1%-2%] | 3% [2%-3%] | 12% [10%-15%] | 12% [10%-14%] | 26% [22%-28%] |
| ReAct | start third | 423 | 9% [6%-11%] | 41% [35%-47%] | 0% [0%-1%] | 4% [2%-6%] | 20% [15%-25%] | 14% [10%-18%] | 12% [9%-15%] |
