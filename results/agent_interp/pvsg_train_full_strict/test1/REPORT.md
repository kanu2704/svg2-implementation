# Test 1: relation funnel (matching level `strict`, tIoU >= 0.5)

F1 method: {'triplets': 3280, 'frames': 338}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 3618 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 44% [41%-47%] | 1% [1%-1%] | 4% [3%-5%] | 12% [11%-14%] | 12% [10%-13%] | 18% [16%-19%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 3618 | 9% [8%-11%] | 44% [41%-47%] | 1% [1%-1%] | 4% [3%-5%] | 12% [11%-14%] | 12% [10%-13%] | 18% [16%-19%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 573 | 12% [9%-16%] | 48% [41%-55%] | 1% [0%-2%] | 5% [4%-7%] | 9% [6%-12%] | 12% [8%-15%] | 13% [10%-17%] |
| ReAct | epic_kitchen | 589 | 27% [21%-32%] | 38% [34%-44%] | 0% [0%-1%] | 9% [7%-12%] | 6% [4%-8%] | 10% [7%-12%] | 10% [7%-13%] |
| ReAct | vidor | 2456 | 4% [4%-6%] | 44% [40%-48%] | 1% [1%-2%] | 3% [2%-4%] | 14% [12%-17%] | 12% [11%-14%] | 20% [18%-23%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 2104 | 15% [13%-18%] | 39% [36%-42%] | 0% [0%-1%] | 6% [5%-7%] | 15% [13%-17%] | 13% [11%-15%] | 12% [10%-14%] |
| ReAct | spatial | 1514 | 1% [1%-2%] | 50% [46%-55%] | 2% [1%-3%] | 2% [1%-3%] | 9% [7%-11%] | 10% [8%-13%] | 25% [22%-28%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 1590 | 0% [0%-0%] | 46% [42%-50%] | 2% [1%-2%] | 2% [1%-3%] | 9% [7%-11%] | 12% [10%-14%] | 29% [25%-32%] |
| ReAct | medium (10-50%) | 919 | 0% [0%-1%] | 44% [39%-49%] | 0% [0%-1%] | 3% [1%-4%] | 19% [15%-22%] | 19% [16%-22%] | 16% [13%-19%] |
| ReAct | short (<10% of video) | 1109 | 30% [26%-34%] | 41% [38%-45%] | 0% [0%-1%] | 9% [7%-11%] | 11% [9%-14%] | 6% [4%-8%] | 3% [2%-4%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 705 | 19% [15%-23%] | 44% [39%-48%] | 0% [0%-1%] | 5% [4%-7%] | 13% [10%-16%] | 10% [7%-12%] | 9% [7%-12%] |
| ReAct | middle third | 2143 | 4% [3%-5%] | 44% [41%-48%] | 1% [1%-2%] | 3% [2%-4%] | 11% [9%-13%] | 13% [11%-15%] | 23% [20%-26%] |
| ReAct | start third | 770 | 15% [12%-19%] | 43% [38%-47%] | 0% [0%-1%] | 6% [5%-8%] | 14% [11%-17%] | 11% [9%-14%] | 10% [7%-12%] |
