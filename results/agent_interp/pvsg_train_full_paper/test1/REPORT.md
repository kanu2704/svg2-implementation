# Test 1: relation funnel (matching level `paper`, tIoU >= 0.5)

F1 method: {'triplets': 3280, 'frames': 338}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 3618 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 22% [20%-24%] | 0% [0%-0%] | 4% [3%-5%] | 7% [6%-8%] | 26% [24%-28%] | 32% [30%-35%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 22% [20%-24%] | 0% [0%-0%] | 4% [3%-5%] | 7% [6%-8%] | 26% [24%-28%] | 32% [30%-35%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 573 | 12% [9%-16%] | 28% [23%-34%] | 0% [0%-1%] | 6% [3%-9%] | 6% [4%-8%] | 26% [21%-32%] | 22% [18%-27%] |
| ReAct | epic_kitchen | 589 | 27% [21%-32%] | 21% [18%-25%] | 0% [0%-0%] | 6% [4%-9%] | 6% [4%-9%] | 24% [21%-29%] | 15% [11%-19%] |
| ReAct | vidor | 2456 | 4% [4%-6%] | 20% [18%-23%] | 0% [0%-0%] | 3% [2%-4%] | 7% [6%-8%] | 26% [24%-29%] | 39% [36%-41%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 2104 | 15% [13%-18%] | 20% [18%-22%] | 0% [0%-0%] | 4% [3%-6%] | 9% [7%-10%] | 30% [27%-32%] | 22% [19%-24%] |
| ReAct | spatial | 1514 | 1% [1%-2%] | 24% [21%-28%] | 0% [0%-1%] | 3% [2%-5%] | 4% [3%-5%] | 21% [17%-24%] | 47% [43%-51%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 1590 | 0% [0%-0%] | 20% [17%-23%] | 0% [0%-1%] | 3% [2%-4%] | 5% [3%-6%] | 20% [17%-23%] | 52% [49%-56%] |
| ReAct | medium (10-50%) | 919 | 0% [0%-1%] | 20% [17%-23%] | 0% [0%-0%] | 3% [2%-5%] | 8% [6%-10%] | 40% [36%-44%] | 29% [25%-32%] |
| ReAct | short (<10% of video) | 1109 | 30% [26%-34%] | 26% [23%-29%] | 0% [0%-0%] | 6% [4%-8%] | 9% [7%-10%] | 24% [20%-27%] | 6% [5%-8%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 705 | 19% [15%-23%] | 26% [22%-30%] | 0% [0%-0%] | 4% [3%-6%] | 8% [6%-11%] | 26% [22%-29%] | 17% [13%-20%] |
| ReAct | middle third | 2143 | 4% [3%-5%] | 20% [18%-23%] | 0% [0%-0%] | 3% [2%-4%] | 6% [5%-7%] | 25% [22%-28%] | 42% [39%-45%] |
| ReAct | start third | 770 | 15% [12%-19%] | 23% [19%-26%] | 0% [0%-0%] | 5% [4%-7%] | 8% [6%-10%] | 30% [26%-34%] | 19% [16%-22%] |
