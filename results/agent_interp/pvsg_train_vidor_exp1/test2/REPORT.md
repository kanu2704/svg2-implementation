# Test 2: prediction funnel (level `strict`, tIoU >= 0.5)

## All
| run | group | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | all | 4899 | 12% [11%-13%] | 9% [8%-10%] | 18% [17%-20%] | 3% [2%-3%] | 41% [38%-44%] | 17% [14%-19%] |

## By source
| run | source | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | vidor | 4899 | 12% [11%-13%] | 9% [8%-10%] | 18% [17%-20%] | 3% [2%-3%] | 41% [38%-44%] | 17% [14%-19%] |

## By relation type
| run | rel_type | predicted | correct | wrong time | wrong word | reversed | unlabelled, supported | unlabelled, unsupported |
|---|---|---|---|---|---|---|---|---|
| ReAct | action | 1884 | 12% [10%-13%] | 14% [12%-16%] | 27% [25%-30%] | 3% [2%-4%] | 31% [27%-34%] | 14% [12%-17%] |
| ReAct | spatial | 3015 | 12% [11%-14%] | 7% [6%-8%] | 13% [11%-15%] | 3% [2%-4%] | 47% [44%-50%] | 18% [16%-21%] |

Exported 75 rows to label_unlabelled.csv (fill `verdict` with true / false / unsure).