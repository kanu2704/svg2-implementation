# Test 1: relation funnel (matching level `paper`, tIoU >= 0.5)

F1 method: {'triplets': 459, 'frames': 29}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 488 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 488 | 6% [3%-9%] | 27% [21%-33%] | 0% [0%-1%] | 4% [2%-6%] | 5% [2%-8%] | 26% [20%-33%] | 32% [26%-38%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 488 | 6% [3%-9%] | 27% [21%-33%] | 0% [0%-1%] | 4% [2%-6%] | 5% [2%-8%] | 26% [20%-33%] | 32% [26%-38%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 142 | 7% [3%-10%] | 25% [13%-39%] | 0% [0%-0%] | 4% [2%-7%] | 4% [1%-9%] | 37% [20%-49%] | 23% [14%-34%] |
| ReAct | epic_kitchen | 142 | 11% [3%-17%] | 35% [27%-44%] | 0% [0%-0%] | 4% [0%-8%] | 4% [1%-8%] | 20% [14%-25%] | 27% [18%-37%] |
| ReAct | vidor | 204 | 2% [0%-4%] | 23% [15%-31%] | 1% [0%-3%] | 4% [1%-7%] | 5% [1%-11%] | 23% [17%-29%] | 42% [35%-50%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 295 | 8% [5%-13%] | 24% [17%-30%] | 0% [0%-0%] | 3% [1%-5%] | 5% [2%-9%] | 29% [24%-35%] | 30% [24%-37%] |
| ReAct | spatial | 193 | 2% [0%-5%] | 32% [22%-41%] | 1% [0%-4%] | 5% [1%-9%] | 4% [0%-8%] | 21% [11%-34%] | 35% [24%-49%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 187 | 0% [0%-0%] | 24% [13%-34%] | 1% [0%-4%] | 5% [1%-10%] | 4% [1%-9%] | 20% [9%-33%] | 46% [33%-59%] |
| ReAct | medium (10-50%) | 99 | 1% [0%-4%] | 32% [20%-45%] | 0% [0%-0%] | 0% [0%-0%] | 2% [0%-5%] | 23% [15%-33%] | 41% [32%-51%] |
| ReAct | short (<10% of video) | 202 | 14% [8%-20%] | 27% [20%-33%] | 0% [0%-0%] | 4% [2%-8%] | 7% [3%-12%] | 33% [25%-42%] | 15% [10%-20%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 91 | 12% [3%-22%] | 26% [17%-37%] | 0% [0%-0%] | 4% [1%-9%] | 4% [1%-9%] | 33% [22%-45%] | 20% [11%-30%] |
| ReAct | middle third | 275 | 1% [0%-3%] | 24% [17%-32%] | 1% [0%-2%] | 4% [1%-8%] | 4% [1%-8%] | 26% [17%-37%] | 40% [31%-48%] |
| ReAct | start third | 122 | 11% [5%-18%] | 34% [23%-46%] | 0% [0%-0%] | 3% [0%-7%] | 6% [1%-14%] | 20% [13%-31%] | 25% [15%-35%] |
