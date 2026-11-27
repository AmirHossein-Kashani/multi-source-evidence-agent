## Ledger ranking of new genes: 22 questions, 45 gold items (cluster bootstrap over questions, B=5000)

### R1. Confirmed share: ledger candidates against the other new ledger genes

| system | new genes in the ledger | confirmed | candidates confirmed | others confirmed | difference | 95% interval | p |
|---|---|---|---|---|---|---|---|
| iter | 482 | 54 (11%) | 41/112 (37%) | 13/370 (4%) | +0.33 | [+0.16, +0.52] | 0.000 |
| single | 516 | 69 (13%) | 50/126 (40%) | 19/390 (5%) | +0.35 | [+0.17, +0.50] | 0.000 |

### R2, R3. Area under the ROC curve (confirmed against unconfirmed new ledger genes)

| system | confidence (R2) | 95% interval | supporting publications (R3) | 95% interval | R2 - R3 | 95% interval | p |
|---|---|---|---|---|---|---|---|
| iter | 0.76 | [0.70, 0.84] | 0.69 | [0.62, 0.75] | +0.08 | [+0.02, +0.17] | 0.008 |
| single | 0.80 | [0.73, 0.86] | 0.73 | [0.64, 0.80] | +0.07 | [+0.01, +0.16] | 0.021 |

### V1. Confirmed share among the k most confident new ledger genes per question: `iter` minus `single`

| k | iter | single | difference | 95% interval | p |
|---|---|---|---|---|---|
| 3 | 17/66 (26%) | 11/65 (17%) | +0.09 | [+0.02, +0.16] | 0.030 |
| 1 | 7/22 (32%) | 5/22 (23%) | +0.09 | [-0.14, +0.32] | 0.576 |
| 5 | 25/109 (23%) | 16/106 (15%) | +0.08 | [+0.00, +0.15] | 0.042 |
