# Test 2: prediction funnel (level `strict`, tIoU >= 0.5)

## All
| run | group | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | all | 1138 | 11% [8%-14%] | 9% [7%-11%] | 17% [14%-20%] | 1% [0%-2%] | 47% [41%-53%] | 16% [11%-21%] |

## By source
| run | source | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 313 | 8% [5%-13%] | 10% [6%-14%] | 14% [10%-20%] | 0% [0%-1%] | 53% [43%-60%] | 15% [9%-20%] |
| ReAct | epic_kitchen | 389 | 9% [6%-13%] | 8% [5%-11%] | 12% [8%-15%] | 0% [0%-0%] | 47% [35%-58%] | 24% [15%-35%] |
| ReAct | vidor | 436 | 14% [9%-18%] | 10% [7%-13%] | 23% [18%-29%] | 3% [1%-6%] | 43% [32%-52%] | 8% [5%-13%] |

## By relation type
| run | rel_type | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | action | 437 | 17% [13%-22%] | 16% [12%-20%] | 33% [28%-38%] | 1% [0%-2%] | 24% [18%-30%] | 9% [5%-13%] |
| ReAct | spatial | 701 | 6% [4%-10%] | 5% [3%-7%] | 6% [4%-9%] | 1% [0%-3%] | 61% [53%-68%] | 20% [13%-28%] |

Exported 75 rows to label_unlabelled.csv (fill `verdict` with true / false / unsure).