## Ledger ranking of new genes: 33 questions, 68 gold items (cluster bootstrap over questions, B=5000)

### R1. Confirmed share: ledger candidates against the other new ledger genes

| system | new genes in the ledger | confirmed | candidates confirmed | others confirmed | difference | 95% interval | p |
|---|---|---|---|---|---|---|---|
| iter | 634 | 43 (7%) | 33/108 (31%) | 10/526 (2%) | +0.29 | [+0.11, +0.50] | 0.000 |
| single | 546 | 58 (11%) | 45/151 (30%) | 13/395 (3%) | +0.27 | [+0.09, +0.46] | 0.000 |
| iter_nodate | 636 | 44 (7%) | 33/91 (36%) | 11/545 (2%) | +0.34 | [+0.14, +0.56] | 0.000 |

### R2, R3. Area under the ROC curve (confirmed against unconfirmed new ledger genes)

| system | confidence (R2) | 95% interval | supporting publications (R3) | 95% interval | R2 - R3 | 95% interval | p |
|---|---|---|---|---|---|---|---|
| iter | 0.72 | [0.57, 0.81] | 0.67 | [0.60, 0.73] | +0.04 | [-0.07, +0.12] | 0.454 |
| single | 0.71 | [0.57, 0.80] | 0.61 | [0.54, 0.67] | +0.10 | [-0.01, +0.16] | 0.067 |
| iter_nodate | 0.70 | [0.55, 0.79] | 0.67 | [0.58, 0.74] | +0.03 | [-0.08, +0.11] | 0.579 |

### V1. Confirmed share among the k most confident new ledger genes per question: `iter` minus `single`

| k | iter | single | difference | 95% interval | p |
|---|---|---|---|---|---|
| 3 | 18/97 (19%) | 16/97 (16%) | +0.02 | [-0.05, +0.10] | 0.585 |
| 1 | 6/33 (18%) | 5/33 (15%) | +0.03 | [-0.12, +0.18] | 0.853 |
| 5 | 22/159 (14%) | 24/156 (15%) | -0.02 | [-0.09, +0.05] | 0.696 |

### R4. Equal list length against PaperQA2 (per question the m most confident new ledger genes, m = new genes in the PaperQA2 answer)

| system | genes in the lists | confirmed | gold items among them | confirmed share minus PaperQA2 | 95% interval | p | gold item recall minus PaperQA2 | 95% interval | p |
|---|---|---|---|---|---|---|---|---|---|
| paperqa | 38 | 22 (58%) | 19/68 | (reference) | | | | | |
| iter | 38 | 10 (26%) | 6/68 | -0.32 | [-0.62, -0.09] | 0.003 | -0.19 | [-0.37, -0.07] | 0.001 |
| single | 38 | 12 (32%) | 8/68 | -0.26 | [-0.56, -0.03] | 0.030 | -0.16 | [-0.35, -0.03] | 0.014 |
| iter_nodate | 38 | 13 (34%) | 8/68 | -0.24 | [-0.54, +0.00] | 0.050 | -0.16 | [-0.34, -0.03] | 0.018 |

A setup whose ledger holds fewer than m new genes for a question gives a shorter list there.
