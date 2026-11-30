# The whole list of new genes: results/holdout/v9_wide_2016/disc.jsonl

19 questions, 56 gold items. New gene = a gene of the ledger that the old tables do not hold for the drug. Gene space: the vocabulary of the scorer (--same-space).

## By tier

| part of the list | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| tier 1: the list of the answer | 82 | 4.3 | 47 | 57% [35%, 76%] | 14/56 (25%) |
| tier 2: other candidates on the outcome of the question | 25 | 1.3 | 8 | 32% [0%, 62%] | 3/56 (5%) |
| tier 3: every other new gene of the ledger | 252 | 13.3 | 56 | 22% [15%, 30%] | 8/56 (14%) |
| all | 359 | 18.9 | 111 | 31% [21%, 42%] | 25/56 (45%) |

## By depth (the first k genes of the full order per question)

| depth k | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| first 5 | 92 | 4.8 | 39 | 42% [28%, 57%] | 14/56 (25%) |
| first 10 | 178 | 9.4 | 63 | 35% [24%, 48%] | 17/56 (30%) |
| first 20 | 288 | 15.2 | 101 | 35% [25%, 47%] | 20/56 (36%) |
| first 30 | 338 | 17.8 | 109 | 32% [23%, 44%] | 23/56 (41%) |
| first 50 | 359 | 18.9 | 111 | 31% [21%, 42%] | 25/56 (45%) |
| first 100 | 359 | 18.9 | 111 | 31% [21%, 42%] | 25/56 (45%) |
| all | 359 | 18.9 | 111 | 31% [21%, 42%] | 25/56 (45%) |

## Ranks in bands (does the order carry the correct genes to the front?)

| ranks | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| 1 to 5 | 92 | 4.8 | 39 | 42% [28%, 57%] | 14/56 (25%) |
| 6 to 10 | 86 | 4.5 | 24 | 28% [15%, 42%] | 3/56 (5%) |
| 11 to 20 | 110 | 5.8 | 38 | 35% [18%, 52%] | 3/56 (5%) |
| 21 to 30 | 50 | 2.6 | 8 | 16% [0%, 34%] | 3/56 (5%) |
| 31 to 50 | 21 | 1.1 | 2 | 10% [0%, 29%] | 2/56 (4%) |
| 51 to 100 | 0 | 0.0 | 0 | - | 0/56 (0%) |
| after 100 | 0 | 0.0 | 0 | - | 0/56 (0%) |

## Control without reading, `read`: new genes named in the publications of the question, most publications first

| depth k | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| first 5 | 95 | 5.0 | 27 | 28% [19%, 39%] | 9/56 (16%) |
| first 10 | 190 | 10.0 | 46 | 24% [16%, 33%] | 14/56 (25%) |
| first 20 | 378 | 19.9 | 90 | 24% [18%, 31%] | 19/56 (34%) |
| first 30 | 539 | 28.4 | 112 | 21% [15%, 28%] | 23/56 (41%) |
| first 50 | 744 | 39.2 | 128 | 17% [12%, 23%] | 23/56 (41%) |
| first 100 | 969 | 51.0 | 133 | 14% [10%, 18%] | 23/56 (41%) |
| all | 1082 | 56.9 | 138 | 13% [9%, 17%] | 24/56 (43%) |

Genes of our full list that this control holds too: 334 of 359.

## Control without reading, `retrieved`: new genes named in the publications of the question, most publications first

| depth k | new genes | per question | confirmed by today's tables | confirmed share (95% interval) | gold items among them |
|---|---|---|---|---|---|
| first 5 | 95 | 5.0 | 27 | 28% [19%, 39%] | 10/56 (18%) |
| first 10 | 190 | 10.0 | 47 | 25% [18%, 32%] | 16/56 (29%) |
| first 20 | 380 | 20.0 | 73 | 19% [14%, 24%] | 20/56 (36%) |
| first 30 | 564 | 29.7 | 101 | 18% [13%, 23%] | 22/56 (39%) |
| first 50 | 871 | 45.8 | 141 | 16% [11%, 21%] | 26/56 (46%) |
| first 100 | 1277 | 67.2 | 158 | 12% [9%, 16%] | 26/56 (46%) |
| all | 1492 | 78.5 | 166 | 11% [8%, 14%] | 27/56 (48%) |

Genes of our full list that this control holds too: 334 of 359.

## PaperQA2 answers, and our list at the same length per question

| system | new genes | confirmed | confirmed share | gold items | our first m genes: confirmed share | gold items | our list at the depth that gives PaperQA2's gold items |
|---|---|---|---|---|---|---|---|
| ret_disc_date | 60 | 40 | 67% | 9/56 | 58% (60 genes) | 10/56 | depth 2: 38 genes, 53% confirmed |
| eq_disc_date | 39 | 25 | 64% | 8/56 | 67% (39 genes) | 8/56 | depth 2: 38 genes, 53% confirmed |
| ret_disc_date_k110 | 45 | 34 | 76% | 11/56 | 64% (45 genes) | 13/56 | depth 2: 38 genes, 53% confirmed |
| ret_disc_known_k110 | 77 | 45 | 58% | 16/56 | 49% (77 genes) | 15/56 | depth 8: 145 genes, 35% confirmed |
| eq_disc_known_k110 | 56 | 32 | 57% | 9/56 | 59% (56 genes) | 9/56 | depth 2: 38 genes, 53% confirmed |

(full list written to results/holdout/v9_wide_2016/full_list.jsonl)
