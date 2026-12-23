# Test 2: prediction funnel (level `strict`, tIoU >= 0.5)

## All
| run | group | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | all | 7198 | 10% [9%-11%] | 9% [8%-10%] | 15% [14%-17%] | 2% [1%-2%] | 43% [41%-45%] | 21% [19%-23%] |

## By source
| run | source | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 1032 | 9% [7%-11%] | 9% [7%-11%] | 11% [9%-13%] | 0% [0%-1%] | 44% [38%-50%] | 27% [22%-32%] |
| ReAct | epic_kitchen | 1267 | 6% [4%-7%] | 7% [5%-8%] | 7% [5%-9%] | 0% [0%-0%] | 51% [45%-57%] | 30% [24%-35%] |
| ReAct | vidor | 4899 | 12% [11%-13%] | 9% [8%-10%] | 18% [17%-20%] | 3% [2%-3%] | 41% [38%-44%] | 17% [14%-19%] |

## By relation type
| run | rel_type | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | action | 2525 | 13% [12%-15%] | 15% [13%-17%] | 26% [24%-28%] | 2% [1%-3%] | 28% [25%-31%] | 15% [13%-18%] |
| ReAct | spatial | 4673 | 9% [8%-10%] | 5% [5%-6%] | 10% [8%-11%] | 2% [1%-2%] | 51% [48%-54%] | 23% [21%-26%] |

Exported 75 rows to label_unlabelled.csv (fill `verdict` with true / false / unsure).