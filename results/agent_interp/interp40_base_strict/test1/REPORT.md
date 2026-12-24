# Test 1: relation funnel (matching level `strict`, tIoU >= 0.5)

F1 method: {'triplets': 419, 'frames': 69}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 488 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 488 | 14% [10%-19%] | 35% [28%-41%] | 1% [0%-2%] | 7% [4%-10%] | 12% [8%-16%] | 12% [8%-16%] | 20% [16%-26%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 488 | 14% [10%-19%] | 35% [28%-41%] | 1% [0%-2%] | 7% [4%-10%] | 12% [8%-16%] | 12% [8%-16%] | 20% [16%-26%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 142 | 10% [4%-14%] | 45% [29%-58%] | 0% [0%-0%] | 7% [2%-12%] | 10% [6%-15%] | 12% [7%-18%] | 16% [10%-25%] |
| ReAct | epic_kitchen | 142 | 30% [22%-36%] | 26% [18%-34%] | 1% [0%-2%] | 15% [9%-21%] | 11% [3%-19%] | 6% [2%-11%] | 13% [6%-19%] |
| ReAct | vidor | 204 | 6% [3%-9%] | 33% [26%-41%] | 1% [0%-3%] | 1% [0%-3%] | 14% [9%-21%] | 16% [10%-23%] | 28% [21%-35%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 295 | 21% [16%-26%] | 25% [19%-32%] | 0% [0%-0%] | 10% [6%-15%] | 15% [9%-20%] | 14% [9%-20%] | 14% [10%-19%] |
| ReAct | spatial | 193 | 4% [1%-7%] | 49% [39%-58%] | 2% [0%-4%] | 2% [0%-4%] | 7% [3%-12%] | 8% [4%-12%] | 30% [19%-40%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 187 | 0% [0%-0%] | 43% [33%-53%] | 1% [0%-4%] | 1% [0%-3%] | 9% [5%-14%] | 14% [9%-21%] | 32% [22%-43%] |
| ReAct | medium (10-50%) | 99 | 1% [0%-4%] | 37% [25%-49%] | 0% [0%-0%] | 4% [1%-8%] | 17% [9%-26%] | 12% [7%-20%] | 28% [18%-38%] |
| ReAct | short (<10% of video) | 202 | 34% [26%-40%] | 26% [19%-32%] | 0% [0%-2%] | 13% [9%-18%] | 12% [6%-20%] | 9% [5%-14%] | 5% [2%-10%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 91 | 29% [18%-38%] | 27% [18%-37%] | 0% [0%-0%] | 12% [6%-18%] | 14% [6%-24%] | 5% [1%-12%] | 12% [4%-22%] |
| ReAct | middle third | 275 | 5% [3%-8%] | 37% [30%-45%] | 1% [0%-2%] | 5% [2%-8%] | 11% [7%-15%] | 15% [10%-21%] | 27% [19%-34%] |
| ReAct | start third | 122 | 24% [15%-32%] | 34% [21%-50%] | 1% [0%-3%] | 7% [2%-13%] | 13% [6%-21%] | 9% [3%-17%] | 11% [5%-18%] |
