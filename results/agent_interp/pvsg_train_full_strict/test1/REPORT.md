# Test 1: relation funnel (matching level `strict`, tIoU >= 0.5)

F1 method: {'triplets': 3280, 'frames': 338}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 3618 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 36% [34%-39%] | 1% [1%-1%] | 6% [5%-7%] | 14% [12%-16%] | 14% [12%-16%] | 20% [18%-22%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 36% [34%-39%] | 1% [1%-1%] | 6% [5%-7%] | 14% [12%-16%] | 14% [12%-16%] | 20% [18%-22%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 573 | 12% [9%-16%] | 41% [35%-47%] | 1% [0%-3%] | 7% [5%-10%] | 9% [7%-12%] | 14% [11%-18%] | 15% [11%-18%] |
| ReAct | epic_kitchen | 589 | 27% [21%-32%] | 30% [26%-36%] | 0% [0%-1%] | 13% [10%-16%] | 7% [5%-10%] | 11% [9%-14%] | 12% [8%-15%] |
| ReAct | vidor | 2456 | 4% [4%-6%] | 36% [33%-39%] | 1% [1%-2%] | 4% [3%-5%] | 17% [14%-19%] | 15% [13%-17%] | 23% [21%-25%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 2104 | 15% [13%-18%] | 31% [28%-34%] | 0% [0%-1%] | 8% [6%-9%] | 17% [15%-20%] | 15% [13%-17%] | 14% [12%-16%] |
| ReAct | spatial | 1514 | 1% [1%-2%] | 43% [40%-47%] | 2% [1%-3%] | 3% [2%-4%] | 10% [8%-12%] | 13% [10%-15%] | 28% [24%-31%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 1590 | 0% [0%-0%] | 40% [36%-43%] | 2% [1%-3%] | 3% [2%-4%] | 11% [9%-13%] | 13% [11%-16%] | 32% [28%-35%] |
| ReAct | medium (10-50%) | 919 | 0% [0%-1%] | 33% [29%-37%] | 1% [0%-1%] | 4% [2%-6%] | 21% [18%-24%] | 23% [20%-26%] | 18% [15%-22%] |
| ReAct | short (<10% of video) | 1109 | 30% [26%-34%] | 34% [31%-37%] | 0% [0%-1%] | 11% [9%-13%] | 13% [11%-16%] | 8% [6%-10%] | 4% [3%-5%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 705 | 19% [15%-23%] | 35% [31%-40%] | 0% [0%-1%] | 7% [5%-9%] | 15% [12%-19%] | 12% [9%-15%] | 11% [8%-14%] |
| ReAct | middle third | 2143 | 4% [3%-5%] | 38% [35%-41%] | 1% [1%-2%] | 4% [3%-5%] | 13% [11%-15%] | 14% [12%-17%] | 26% [23%-28%] |
| ReAct | start third | 770 | 15% [12%-19%] | 33% [29%-37%] | 1% [0%-1%] | 9% [7%-11%] | 16% [13%-19%] | 15% [12%-18%] | 12% [9%-15%] |
