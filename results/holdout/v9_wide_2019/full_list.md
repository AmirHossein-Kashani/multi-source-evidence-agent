# The whole list of new genes: results/holdout/v9_wide_2019/disc.jsonl

22 questions, 45 gold items. New gene = a gene of the ledger that the old tables do not hold for the drug. Gene space: the vocabulary of the scorer (--same-space).

## By tier

| part of the list | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| tier 1: the list of the answer | 76 | 3.5 | 62 | 82% [68%, 92%] | 24/45 (53%) |
| tier 2: other candidates on the outcome of the question | 32 | 1.5 | 6 | 19% [9%, 35%] | 2/45 (4%) |
| tier 3: every other new gene of the ledger | 255 | 11.6 | 38 | 15% [10%, 20%] | 4/45 (9%) |
| all | 363 | 16.5 | 106 | 29% [21%, 37%] | 30/45 (67%) |

## By depth (the first k genes of the full order per question)

| depth k | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| first 5 | 108 | 4.9 | 55 | 51% [41%, 62%] | 25/45 (56%) |
| first 10 | 204 | 9.3 | 79 | 39% [30%, 49%] | 26/45 (58%) |
| first 20 | 301 | 13.7 | 98 | 33% [24%, 43%] | 26/45 (58%) |
| first 30 | 344 | 15.6 | 102 | 30% [22%, 38%] | 29/45 (64%) |
| first 50 | 363 | 16.5 | 106 | 29% [21%, 37%] | 30/45 (67%) |
| first 100 | 363 | 16.5 | 106 | 29% [21%, 37%] | 30/45 (67%) |
| all | 363 | 16.5 | 106 | 29% [21%, 37%] | 30/45 (67%) |

## Ranks in bands (does the order carry the correct genes to the front?)

| ranks | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| 1 to 5 | 108 | 4.9 | 55 | 51% [41%, 62%] | 25/45 (56%) |
| 6 to 10 | 96 | 4.4 | 24 | 25% [14%, 38%] | 1/45 (2%) |
| 11 to 20 | 97 | 4.4 | 19 | 20% [7%, 35%] | 0/45 (0%) |
| 21 to 30 | 43 | 2.0 | 4 | 9% [0%, 38%] | 3/45 (7%) |
| 31 to 50 | 19 | 0.9 | 4 | 21% [0%, 50%] | 1/45 (2%) |
| 51 to 100 | 0 | 0.0 | 0 | - | 0/45 (0%) |
| after 100 | 0 | 0.0 | 0 | - | 0/45 (0%) |

## Control without reading, `read`: new genes named in the publications of the question, most publications first

| depth k | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| first 5 | 110 | 5.0 | 33 | 30% [21%, 40%] | 9/45 (20%) |
| first 10 | 220 | 10.0 | 60 | 27% [20%, 35%] | 16/45 (36%) |
| first 20 | 436 | 19.8 | 93 | 21% [16%, 28%] | 26/45 (58%) |
| first 30 | 632 | 28.7 | 109 | 17% [12%, 23%] | 29/45 (64%) |
| first 50 | 902 | 41.0 | 125 | 14% [10%, 18%] | 32/45 (71%) |
| first 100 | 1157 | 52.6 | 137 | 12% [9%, 15%] | 35/45 (78%) |
| all | 1191 | 54.1 | 139 | 12% [9%, 14%] | 35/45 (78%) |

Genes of our full list that this control holds too: 336 of 363.

## Control without reading, `retrieved`: new genes named in the publications of the question, most publications first

| depth k | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| first 5 | 110 | 5.0 | 24 | 22% [15%, 28%] | 6/45 (13%) |
| first 10 | 220 | 10.0 | 48 | 22% [16%, 29%] | 11/45 (24%) |
| first 20 | 440 | 20.0 | 87 | 20% [14%, 26%] | 25/45 (56%) |
| first 30 | 650 | 29.5 | 101 | 16% [11%, 21%] | 27/45 (60%) |
| first 50 | 1043 | 47.4 | 123 | 12% [8%, 16%] | 29/45 (64%) |
| first 100 | 1622 | 73.7 | 139 | 9% [6%, 11%] | 34/45 (76%) |
| all | 1855 | 84.3 | 147 | 8% [6%, 10%] | 37/45 (82%) |

Genes of our full list that this control holds too: 339 of 363.

## PaperQA2 answers, and our list at the same length per question

| system | new genes | confirmed | confirmed share | gold items | our first m genes: confirmed share | gold items | our list at the depth that gives PaperQA2's gold items |
|---|---|---|---|---|---|---|---|
| ret_disc_date | 50 | 34 | 68% | 13/45 | 72% (50 genes) | 18/45 | depth 2: 44 genes, 57% confirmed |
| eq_disc_date | 48 | 30 | 62% | 12/45 | 73% (48 genes) | 16/45 | depth 2: 44 genes, 57% confirmed |

(full list written to results/holdout/v9_wide_2019/full_list.jsonl)
