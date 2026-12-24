# Test 2: prediction funnel (level `strict`, tIoU >= 0.5)

## All
| run | group | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | all | 7198 | 10% [9%-11%] | 9% [8%-10%] | 15% [14%-17%] | 2% [1%-2%] | 50% [48%-52%] | 13% [12%-15%] |

## By source
| run | source | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 1032 | 9% [7%-11%] | 9% [7%-11%] | 11% [9%-13%] | 0% [0%-1%] | 54% [48%-59%] | 17% [13%-21%] |
| ReAct | epic_kitchen | 1267 | 6% [4%-7%] | 7% [5%-8%] | 7% [5%-9%] | 0% [0%-0%] | 63% [59%-68%] | 17% [13%-21%] |
| ReAct | vidor | 4899 | 12% [11%-13%] | 9% [8%-10%] | 18% [17%-20%] | 3% [2%-3%] | 46% [43%-49%] | 11% [9%-13%] |

## By relation type
| run | rel_type | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | action | 2525 | 13% [12%-15%] | 15% [13%-17%] | 26% [24%-28%] | 2% [1%-3%] | 32% [29%-35%] | 12% [10%-14%] |
| ReAct | spatial | 4673 | 9% [8%-10%] | 5% [5%-6%] | 10% [8%-11%] | 2% [1%-2%] | 60% [58%-63%] | 14% [12%-16%] |

Exported 75 rows to label_unlabelled.csv (fill `verdict` with true / false / unsure).