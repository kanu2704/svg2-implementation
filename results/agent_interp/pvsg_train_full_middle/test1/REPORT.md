# Test 1: relation funnel (matching level `middle`, tIoU >= 0.5)

F1 method: {'triplets': 3280, 'frames': 338}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 3618 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 40% [37%-43%] | 1% [0%-1%] | 4% [3%-5%] | 7% [6%-9%] | 16% [14%-18%] | 22% [20%-24%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 40% [37%-43%] | 1% [0%-1%] | 4% [3%-5%] | 7% [6%-9%] | 16% [14%-18%] | 22% [20%-24%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 573 | 12% [9%-16%] | 44% [38%-51%] | 1% [0%-2%] | 6% [4%-7%] | 5% [3%-8%] | 16% [12%-19%] | 16% [13%-21%] |
| ReAct | epic_kitchen | 589 | 27% [21%-32%] | 38% [34%-43%] | 0% [0%-1%] | 9% [7%-12%] | 4% [2%-6%] | 11% [9%-14%] | 11% [8%-14%] |
| ReAct | vidor | 2456 | 4% [4%-6%] | 40% [36%-44%] | 1% [1%-1%] | 3% [2%-4%] | 9% [7%-10%] | 17% [15%-20%] | 26% [23%-29%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 2104 | 15% [13%-18%] | 36% [33%-39%] | 0% [0%-0%] | 6% [5%-7%] | 10% [9%-12%] | 18% [15%-20%] | 16% [14%-18%] |
| ReAct | spatial | 1514 | 1% [1%-2%] | 47% [43%-51%] | 2% [1%-3%] | 2% [1%-3%] | 4% [2%-5%] | 14% [11%-16%] | 31% [27%-34%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 1590 | 0% [0%-0%] | 42% [38%-46%] | 2% [1%-2%] | 2% [1%-3%] | 4% [3%-6%] | 15% [12%-18%] | 35% [32%-39%] |
| ReAct | medium (10-50%) | 919 | 0% [0%-1%] | 39% [34%-43%] | 0% [0%-1%] | 3% [2%-4%] | 12% [9%-14%] | 26% [22%-30%] | 21% [17%-24%] |
| ReAct | short (<10% of video) | 1109 | 30% [26%-34%] | 39% [36%-43%] | 0% [0%-1%] | 8% [7%-10%] | 8% [6%-11%] | 10% [8%-12%] | 4% [2%-5%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 705 | 19% [15%-23%] | 42% [37%-46%] | 0% [0%-1%] | 5% [4%-7%] | 9% [7%-11%] | 13% [10%-16%] | 11% [9%-15%] |
| ReAct | middle third | 2143 | 4% [3%-5%] | 40% [37%-43%] | 1% [1%-2%] | 3% [2%-4%] | 6% [5%-8%] | 17% [15%-19%] | 29% [26%-32%] |
| ReAct | start third | 770 | 15% [12%-19%] | 40% [35%-45%] | 0% [0%-1%] | 6% [5%-8%] | 9% [6%-11%] | 16% [13%-20%] | 13% [11%-16%] |
