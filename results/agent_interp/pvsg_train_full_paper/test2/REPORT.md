# Test 2: prediction funnel (level `paper`, tIoU >= 0.5)

## All
| run | group | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | all | 7198 | 18% [17%-20%] | 22% [20%-23%] | 13% [12%-14%] | 1% [1%-2%] | 32% [30%-35%] | 14% [12%-15%] |

## By source
| run | source | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 1032 | 15% [13%-18%] | 25% [21%-30%] | 9% [7%-10%] | 0% [0%-1%] | 33% [27%-39%] | 18% [13%-22%] |
| ReAct | epic_kitchen | 1267 | 9% [6%-12%] | 14% [11%-16%] | 7% [5%-8%] | 0% [0%-0%] | 50% [45%-56%] | 20% [16%-25%] |
| ReAct | vidor | 4899 | 21% [19%-23%] | 23% [21%-24%] | 15% [14%-17%] | 2% [1%-2%] | 28% [25%-30%] | 11% [10%-13%] |

## By relation type
| run | rel_type | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | action | 2525 | 20% [18%-22%] | 31% [28%-33%] | 21% [19%-23%] | 1% [0%-1%] | 18% [16%-20%] | 9% [8%-11%] |
| ReAct | spatial | 4673 | 17% [15%-19%] | 17% [15%-19%] | 8% [7%-10%] | 1% [1%-2%] | 40% [37%-43%] | 16% [14%-18%] |

Exported 75 rows to label_unlabelled.csv (fill `verdict` with true / false / unsure).