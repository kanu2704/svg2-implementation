# Test 2: prediction funnel (level `strict`, tIoU >= 0.5)

## All
| run | group | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | all | 916 | 11% [9%-13%] | 9% [7%-11%] | 14% [11%-17%] | 2% [1%-3%] | 47% [40%-53%] | 18% [12%-24%] |

## By source
| run | source | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 255 | 8% [5%-12%] | 10% [8%-13%] | 12% [9%-16%] | 0% [0%-1%] | 42% [31%-53%] | 27% [14%-40%] |
| ReAct | epic_kitchen | 273 | 8% [5%-12%] | 5% [4%-7%] | 9% [6%-12%] | 0% [0%-0%] | 64% [57%-71%] | 13% [8%-19%] |
| ReAct | vidor | 388 | 14% [10%-17%] | 10% [7%-14%] | 19% [14%-25%] | 4% [2%-7%] | 38% [30%-45%] | 14% [6%-23%] |

## By relation type
| run | rel_type | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | action | 304 | 17% [12%-22%] | 17% [13%-22%] | 28% [23%-33%] | 1% [0%-3%] | 24% [18%-30%] | 13% [8%-18%] |
| ReAct | spatial | 612 | 8% [5%-11%] | 5% [3%-6%] | 8% [5%-11%] | 2% [1%-4%] | 58% [49%-67%] | 20% [12%-28%] |

Exported 75 rows to label_unlabelled.csv (fill `verdict` with true / false / unsure).