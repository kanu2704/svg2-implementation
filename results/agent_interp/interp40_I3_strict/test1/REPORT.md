# Test 1: relation funnel (matching level `strict`, tIoU >= 0.5)

F1 method: {'triplets': 459, 'frames': 29}. 'words' means the reply_triplets log was missing and F1 used word matching (weaker: see README).
Frame times estimated (not logged) for 0 of 488 relations.

## All videos
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 488 | 6% [3%-9%] | 38% [32%-45%] | 1% [0%-2%] | 4% [2%-6%] | 14% [10%-18%] | 14% [11%-18%] | 23% [17%-28%] |

## Only videos whose final answer has relations
| run | group | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | all | 488 | 6% [3%-9%] | 38% [32%-45%] | 1% [0%-2%] | 4% [2%-6%] | 14% [10%-18%] | 14% [11%-18%] | 23% [17%-28%] |

## By source
| run | source | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 142 | 7% [3%-10%] | 37% [22%-51%] | 1% [0%-3%] | 6% [2%-9%] | 13% [8%-19%] | 18% [11%-28%] | 17% [9%-28%] |
| ReAct | epic_kitchen | 142 | 11% [3%-17%] | 40% [31%-50%] | 0% [0%-0%] | 6% [2%-11%] | 12% [5%-19%] | 11% [7%-16%] | 20% [12%-29%] |
| ReAct | vidor | 204 | 2% [0%-4%] | 38% [29%-46%] | 1% [0%-4%] | 0% [0%-1%] | 16% [10%-24%] | 14% [8%-19%] | 28% [21%-35%] |

## By rel_type
| run | rel_type | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | action | 295 | 8% [5%-13%] | 31% [24%-37%] | 0% [0%-1%] | 5% [3%-8%] | 18% [12%-24%] | 16% [12%-21%] | 21% [16%-27%] |
| ReAct | spatial | 193 | 2% [0%-5%] | 50% [40%-58%] | 2% [0%-5%] | 1% [0%-2%] | 9% [4%-15%] | 11% [6%-18%] | 24% [15%-35%] |

## By length
| run | length | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | long (>50%) | 187 | 0% [0%-0%] | 42% [32%-51%] | 2% [0%-5%] | 1% [0%-3%] | 8% [3%-14%] | 14% [8%-21%] | 33% [23%-44%] |
| ReAct | medium (10-50%) | 99 | 1% [0%-4%] | 39% [27%-52%] | 1% [0%-3%] | 0% [0%-0%] | 18% [10%-27%] | 11% [5%-18%] | 29% [19%-39%] |
| ReAct | short (<10% of video) | 202 | 14% [8%-20%] | 35% [28%-41%] | 0% [0%-0%] | 8% [4%-12%] | 18% [11%-26%] | 16% [10%-23%] | 9% [6%-13%] |

## By position
| run | position | relations | F0 not looked at | F1 not noticed | F2 object missing | F3 not written | F4 word wrong | F5 time wrong | right |
|---|---|---|---|---|---|---|---|---|---|
| ReAct | end third | 91 | 12% [3%-22%] | 40% [30%-49%] | 0% [0%-0%] | 8% [3%-13%] | 18% [8%-29%] | 11% [5%-19%] | 12% [6%-19%] |
| ReAct | middle third | 275 | 1% [0%-3%] | 37% [29%-46%] | 2% [0%-4%] | 2% [0%-4%] | 13% [8%-18%] | 16% [11%-22%] | 29% [21%-37%] |
| ReAct | start third | 122 | 11% [5%-18%] | 39% [27%-52%] | 0% [0%-0%] | 5% [1%-10%] | 15% [6%-26%] | 13% [7%-22%] | 16% [8%-27%] |
