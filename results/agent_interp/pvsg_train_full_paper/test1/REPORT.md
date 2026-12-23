# Test 1: relation funnel (matching level `paper`, tIoU >= 0.5)

F1 method: {'triplets': 3280, 'frames': 338}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 3618 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 31% [28%-34%] | 0% [0%-0%] | 3% [2%-4%] | 6% [5%-7%] | 22% [20%-24%] | 29% [26%-31%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 31% [28%-34%] | 0% [0%-0%] | 3% [2%-4%] | 6% [5%-7%] | 22% [20%-24%] | 29% [26%-31%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 573 | 12% [9%-16%] | 36% [30%-43%] | 0% [0%-1%] | 4% [2%-6%] | 5% [3%-7%] | 22% [17%-27%] | 21% [17%-26%] |
| ReAct | epic_kitchen | 589 | 27% [21%-32%] | 30% [26%-35%] | 0% [0%-0%] | 5% [3%-8%] | 5% [3%-7%] | 19% [16%-23%] | 13% [10%-17%] |
| ReAct | vidor | 2456 | 4% [4%-6%] | 30% [27%-34%] | 0% [0%-0%] | 2% [2%-3%] | 6% [5%-8%] | 22% [20%-25%] | 34% [31%-37%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 2104 | 15% [13%-18%] | 30% [27%-33%] | 0% [0%-0%] | 4% [3%-5%] | 8% [6%-9%] | 25% [22%-27%] | 19% [17%-21%] |
| ReAct | spatial | 1514 | 1% [1%-2%] | 33% [29%-37%] | 0% [0%-1%] | 2% [1%-3%] | 4% [3%-5%] | 18% [15%-21%] | 42% [38%-46%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 1590 | 0% [0%-0%] | 28% [24%-33%] | 0% [0%-1%] | 2% [1%-3%] | 4% [3%-5%] | 18% [15%-21%] | 48% [44%-52%] |
| ReAct | medium (10-50%) | 919 | 0% [0%-1%] | 32% [27%-37%] | 0% [0%-0%] | 2% [1%-3%] | 7% [6%-10%] | 33% [29%-37%] | 25% [21%-28%] |
| ReAct | short (<10% of video) | 1109 | 30% [26%-34%] | 34% [31%-38%] | 0% [0%-0%] | 5% [4%-7%] | 7% [6%-9%] | 18% [16%-22%] | 5% [3%-6%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 705 | 19% [15%-23%] | 35% [31%-39%] | 0% [0%-0%] | 4% [2%-5%] | 7% [5%-10%] | 20% [17%-24%] | 14% [11%-18%] |
| ReAct | middle third | 2143 | 4% [3%-5%] | 29% [25%-32%] | 0% [0%-0%] | 2% [2%-3%] | 5% [4%-6%] | 22% [19%-25%] | 38% [35%-41%] |
| ReAct | start third | 770 | 15% [12%-19%] | 34% [30%-39%] | 0% [0%-0%] | 4% [3%-6%] | 7% [5%-9%] | 23% [19%-27%] | 16% [13%-19%] |
