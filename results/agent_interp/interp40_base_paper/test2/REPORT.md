# Test 2: prediction funnel (level `paper`, tIoU >= 0.5)

## All
| run | group | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | all | 916 | 16% [13%-20%] | 21% [18%-25%] | 11% [8%-15%] | 2% [0%-3%] | 38% [31%-45%] | 12% [8%-16%] |

## By source
| run | source | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | ego4d | 255 | 13% [10%-19%] | 29% [22%-35%] | 6% [2%-10%] | 1% [0%-2%] | 35% [23%-49%] | 16% [8%-24%] |
| ReAct | epic_kitchen | 273 | 12% [7%-18%] | 15% [10%-19%] | 8% [4%-12%] | 0% [0%-0%] | 56% [47%-65%] | 8% [4%-14%] |
| ReAct | vidor | 388 | 21% [15%-26%] | 21% [16%-26%] | 17% [12%-22%] | 3% [0%-6%] | 27% [20%-33%] | 11% [5%-18%] |

## By relation type
| run | rel_type | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | action | 304 | 24% [18%-31%] | 32% [26%-38%] | 19% [13%-25%] | 1% [0%-2%] | 15% [10%-21%] | 10% [5%-14%] |
| ReAct | spatial | 612 | 12% [8%-17%] | 16% [11%-22%] | 8% [5%-10%] | 2% [1%-4%] | 49% [39%-59%] | 13% [8%-18%] |

Exported 75 rows to label_unlabelled.csv (fill `verdict` with true / false / unsure).