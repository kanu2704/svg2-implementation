# Test 1: relation funnel (matching level `paper`, tIoU >= 0.5)

F1 method: {'triplets': 419, 'frames': 69}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 488 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 488 | 14% [10%-19%] | 25% [19%-30%] | 1% [0%-2%] | 4% [2%-6%] | 7% [4%-10%] | 22% [17%-26%] | 28% [22%-34%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 488 | 14% [10%-19%] | 25% [19%-30%] | 1% [0%-2%] | 4% [2%-6%] | 7% [4%-10%] | 22% [17%-26%] | 28% [22%-34%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 142 | 10% [4%-14%] | 37% [23%-47%] | 0% [0%-0%] | 4% [1%-5%] | 4% [1%-10%] | 25% [19%-31%] | 21% [13%-31%] |
| ReAct | epic_kitchen | 142 | 30% [22%-36%] | 18% [11%-24%] | 1% [0%-2%] | 8% [3%-15%] | 9% [5%-14%] | 15% [10%-21%] | 19% [12%-26%] |
| ReAct | vidor | 204 | 6% [3%-9%] | 22% [14%-30%] | 1% [0%-3%] | 0% [0%-1%] | 8% [4%-13%] | 24% [17%-32%] | 39% [28%-48%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 295 | 21% [16%-26%] | 19% [14%-25%] | 0% [0%-0%] | 5% [2%-9%] | 8% [5%-12%] | 24% [19%-29%] | 22% [16%-27%] |
| ReAct | spatial | 193 | 4% [1%-7%] | 34% [23%-43%] | 2% [0%-4%] | 1% [0%-3%] | 5% [1%-11%] | 18% [10%-26%] | 37% [26%-50%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 187 | 0% [0%-0%] | 28% [19%-38%] | 1% [0%-4%] | 1% [0%-2%] | 5% [2%-11%] | 19% [12%-28%] | 46% [34%-58%] |
| ReAct | medium (10-50%) | 99 | 1% [0%-4%] | 27% [16%-38%] | 0% [0%-0%] | 2% [0%-5%] | 7% [3%-12%] | 26% [18%-37%] | 36% [26%-47%] |
| ReAct | short (<10% of video) | 202 | 34% [26%-40%] | 21% [15%-27%] | 0% [0%-2%] | 7% [3%-12%] | 9% [5%-13%] | 22% [15%-30%] | 7% [3%-12%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 91 | 29% [18%-38%] | 19% [10%-27%] | 0% [0%-0%] | 8% [2%-13%] | 8% [3%-14%] | 21% [12%-31%] | 16% [7%-29%] |
| ReAct | middle third | 275 | 5% [3%-8%] | 25% [18%-32%] | 1% [0%-2%] | 2% [0%-4%] | 6% [3%-10%] | 24% [17%-31%] | 37% [28%-46%] |
| ReAct | start third | 122 | 24% [15%-32%] | 30% [18%-46%] | 1% [0%-3%] | 4% [0%-10%] | 10% [5%-17%] | 16% [9%-26%] | 15% [7%-22%] |
