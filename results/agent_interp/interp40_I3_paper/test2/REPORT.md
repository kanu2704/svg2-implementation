# Test 2: prediction funnel (level `paper`, tIoU >= 0.5)

## All
| run | group | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | all | 1138 | 17% [14%-21%] | 24% [20%-28%] | 9% [7%-12%] | 1% [0%-3%] | 37% [31%-42%] | 12% [8%-17%] |

## By source
| run | source | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 313 | 14% [10%-22%] | 28% [17%-37%] | 6% [4%-9%] | 1% [0%-2%] | 40% [29%-50%] | 10% [7%-13%] |
| ReAct | epic_kitchen | 389 | 14% [9%-18%] | 22% [17%-27%] | 4% [3%-6%] | 0% [0%-0%] | 40% [30%-49%] | 20% [11%-32%] |
| ReAct | vidor | 436 | 22% [16%-27%] | 21% [17%-26%] | 16% [12%-20%] | 3% [0%-7%] | 32% [23%-40%] | 7% [3%-11%] |

## By relation type
| run | rel_type | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | action | 437 | 26% [21%-32%] | 37% [30%-44%] | 17% [11%-22%] | 1% [0%-2%] | 14% [10%-18%] | 5% [3%-9%] |
| ReAct | spatial | 701 | 11% [8%-16%] | 15% [10%-22%] | 5% [3%-7%] | 2% [0%-4%] | 51% [42%-58%] | 16% [10%-24%] |

Exported 75 rows to label_unlabelled.csv (fill `verdict` with true / false / unsure).