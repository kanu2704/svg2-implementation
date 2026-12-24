# Test 1: relation funnel (matching level `middle`, tIoU >= 0.5)

F1 method: {'triplets': 3280, 'frames': 338}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 3618 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 32% [29%-34%] | 1% [1%-1%] | 6% [5%-7%] | 8% [7%-10%] | 19% [17%-21%] | 25% [23%-27%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 32% [29%-34%] | 1% [1%-1%] | 6% [5%-7%] | 8% [7%-10%] | 19% [17%-21%] | 25% [23%-27%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 573 | 12% [9%-16%] | 36% [31%-42%] | 1% [0%-3%] | 7% [5%-9%] | 6% [4%-8%] | 19% [16%-23%] | 18% [14%-22%] |
| ReAct | epic_kitchen | 589 | 27% [21%-32%] | 30% [25%-35%] | 0% [0%-1%] | 13% [10%-16%] | 5% [3%-7%] | 13% [10%-17%] | 12% [9%-16%] |
| ReAct | vidor | 2456 | 4% [4%-6%] | 31% [28%-34%] | 1% [1%-2%] | 4% [3%-5%] | 10% [8%-11%] | 20% [18%-23%] | 29% [27%-32%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 2104 | 15% [13%-18%] | 26% [24%-29%] | 0% [0%-0%] | 7% [6%-9%] | 12% [10%-14%] | 21% [19%-23%] | 18% [16%-20%] |
| ReAct | spatial | 1514 | 1% [1%-2%] | 39% [36%-43%] | 2% [1%-3%] | 3% [2%-4%] | 4% [2%-5%] | 16% [13%-19%] | 34% [31%-38%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 1590 | 0% [0%-0%] | 34% [31%-38%] | 2% [1%-3%] | 3% [2%-4%] | 5% [4%-6%] | 17% [14%-20%] | 39% [36%-43%] |
| ReAct | medium (10-50%) | 919 | 0% [0%-1%] | 28% [24%-31%] | 0% [0%-1%] | 4% [3%-6%] | 13% [10%-15%] | 31% [27%-34%] | 24% [21%-28%] |
| ReAct | short (<10% of video) | 1109 | 30% [26%-34%] | 32% [29%-35%] | 0% [0%-1%] | 11% [9%-13%] | 10% [8%-12%] | 13% [10%-15%] | 5% [3%-6%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 705 | 19% [15%-23%] | 33% [29%-37%] | 0% [0%-1%] | 7% [5%-9%] | 11% [8%-14%] | 17% [14%-20%] | 13% [10%-16%] |
| ReAct | middle third | 2143 | 4% [3%-5%] | 32% [30%-35%] | 1% [1%-2%] | 4% [3%-5%] | 7% [6%-9%] | 19% [17%-22%] | 32% [29%-35%] |
| ReAct | start third | 770 | 15% [12%-19%] | 29% [25%-33%] | 1% [0%-1%] | 9% [7%-11%] | 9% [7%-11%] | 21% [18%-25%] | 16% [13%-19%] |
