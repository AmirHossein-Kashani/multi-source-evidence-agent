## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | 33 | 20/68 (29%) | 20/68 (29%) | 28/68 (41%) | 24/68 (35%) | 12/33 | 27/68 (40%) | 24/68 (35%) | 8.2 | 164 | 42 (26%) |
| single | 33 | 19/68 (28%) | 19/68 (28%) | 28/68 (41%) | 26/68 (38%) | 13/33 | 27/68 (40%) | 27/68 (40%) | 8.3 | 169 | 34 (20%) |
| iter_old | 33 | 17/68 (25%) | 17/68 (25%) | 21/68 (31%) | 18/68 (26%) | 11/33 | 24/68 (35%) | 22/68 (32%) | 6.4 | 100 | 32 (32%) |
| single_old | 33 | 28/68 (41%) | 28/68 (41%) | 33/68 (49%) | 31/68 (46%) | 13/33 | 40/68 (59%) | 37/68 (54%) | 7.9 | 142 | 41 (29%) |
| plainrag | 33 | 3/68 (4%) | 3/68 (4%) | 0/68 (0%) | 0/68 (0%) | 2/33 | 21/68 (31%) | 0/68 (0%) | 3.7 | 19 | 6 (32%) |
| paths@10 | 33 | 3/68 (4%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 3/33 | 0/68 (0%) | 0/68 (0%) | 9.2 | 272 | 14 (5%) |
| paths@50 | 33 | 10/68 (15%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 9/33 | 0/68 (0%) | 0/68 (0%) | 30.4 | 914 | 25 (3%) |
| pgxmine | 33 | 13/68 (19%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 10/33 | 0/68 (0%) | 0/68 (0%) | 60.7 | 1444 | 31 (2%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter | 0.29 | [0.14, 0.50] | (reference) | | |
| single | 0.28 | [0.15, 0.45] | -0.01 | [-0.13, +0.10] | 0.902 |
| iter_old | 0.25 | [0.11, 0.44] | -0.04 | [-0.23, +0.10] | 0.751 |
| single_old | 0.41 | [0.20, 0.58] | +0.12 | [-0.21, +0.38] | 0.554 |
| plainrag | 0.04 | [0.00, 0.13] | -0.25 | [-0.44, -0.10] | 0.000 |
| paths@10 | 0.04 | [0.00, 0.11] | -0.25 | [-0.45, -0.09] | 0.001 |
| paths@50 | 0.15 | [0.06, 0.27] | -0.15 | [-0.32, +0.02] | 0.103 |
| pgxmine | 0.19 | [0.09, 0.32] | -0.10 | [-0.28, +0.07] | 0.257 |

## Paired differences to `iter` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single | named, item recall (main measure) | 0.28 | 0.29 | -0.01 | [-0.13, +0.10] | 0.908 |
| single | named, per-question recall | 0.31 | 0.31 | -0.00 | [-0.16, +0.15] | 0.994 |
| single | in ledger, item recall | 0.41 | 0.41 | +0.00 | [-0.09, +0.09] | 1.000 |
| single | ledger candidate, item recall | 0.38 | 0.35 | +0.03 | [-0.06, +0.12] | 0.594 |
| single | gold paper retrieved | 0.40 | 0.40 | +0.00 | [-0.08, +0.09] | 1.000 |
| iter_old | named, item recall (main measure) | 0.25 | 0.29 | -0.04 | [-0.23, +0.09] | 0.728 |
| iter_old | named, per-question recall | 0.27 | 0.31 | -0.04 | [-0.16, +0.08] | 0.566 |
| iter_old | in ledger, item recall | 0.31 | 0.41 | -0.10 | [-0.27, +0.01] | 0.163 |
| iter_old | ledger candidate, item recall | 0.26 | 0.35 | -0.09 | [-0.26, +0.02] | 0.279 |
| iter_old | gold paper retrieved | 0.35 | 0.40 | -0.04 | [-0.11, +0.00] | 0.088 |
| single_old | named, item recall (main measure) | 0.41 | 0.29 | +0.12 | [-0.21, +0.39] | 0.523 |
| single_old | named, per-question recall | 0.33 | 0.31 | +0.02 | [-0.17, +0.22] | 0.807 |
| single_old | in ledger, item recall | 0.49 | 0.41 | +0.07 | [-0.27, +0.39] | 0.804 |
| single_old | ledger candidate, item recall | 0.46 | 0.35 | +0.10 | [-0.25, +0.42] | 0.675 |
| single_old | gold paper retrieved | 0.59 | 0.40 | +0.19 | [-0.06, +0.48] | 0.394 |
| plainrag | named, item recall (main measure) | 0.04 | 0.29 | -0.25 | [-0.45, -0.10] | 0.000 |
| plainrag | named, per-question recall | 0.06 | 0.31 | -0.25 | [-0.39, -0.12] | 0.000 |
| plainrag | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.21] | 0.000 |
| plainrag | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.58, -0.16] | 0.000 |
| plainrag | gold paper retrieved | 0.31 | 0.40 | -0.09 | [-0.26, +0.05] | 0.314 |
| paths@10 | named, item recall (main measure) | 0.04 | 0.29 | -0.25 | [-0.46, -0.08] | 0.002 |
| paths@10 | named, per-question recall | 0.07 | 0.31 | -0.24 | [-0.42, -0.06] | 0.014 |
| paths@10 | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.21] | 0.000 |
| paths@10 | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.58, -0.16] | 0.000 |
| paths@10 | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.65, -0.19] | 0.000 |
| paths@50 | named, item recall (main measure) | 0.15 | 0.29 | -0.15 | [-0.33, +0.02] | 0.104 |
| paths@50 | named, per-question recall | 0.22 | 0.31 | -0.09 | [-0.29, +0.12] | 0.434 |
| paths@50 | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.22] | 0.000 |
| paths@50 | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.58, -0.17] | 0.000 |
| paths@50 | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.64, -0.20] | 0.000 |
| pgxmine | named, item recall (main measure) | 0.19 | 0.29 | -0.10 | [-0.29, +0.06] | 0.250 |
| pgxmine | named, per-question recall | 0.22 | 0.31 | -0.09 | [-0.26, +0.07] | 0.255 |
| pgxmine | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.22] | 0.000 |
| pgxmine | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.58, -0.17] | 0.000 |
| pgxmine | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.64, -0.20] | 0.000 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| iter | 33 | 33.9 (23-36) | 173.8 (102-312) | 31.9 (30-32) | 25.8 (22-29) | 47% |
| single | 33 | 33.9 (23-36) | 192.7 (117-294) | 32.3 (26-38) | 25.6 (22-29) | 56% |
| iter_old | 33 | 33.4 (18-36) | 169.2 (77-277) | 31.8 (26-32) | 25.6 (22-28) | 46% |
| single_old | 33 | 33.4 (18-36) | 185.4 (99-273) | 32.8 (27-43) | 25.2 (22-28) | 55% |
| plainrag | 33 | 0.0 (0-0) | 0.0 (0-0) | 20.0 (20-20) | 15.6 (12-18) | 0% |

`single` minus `iter`, per question (33 questions): publications +0.0 (equal in 33), distinct queries -0.2 (equal in 27), reading calls +18.9 (total 6360 against 5736)

## Correct genes in the ledger against publications read (ledger; ledger candidates in brackets)

| publications read (up to) | iter | single | iter_old | single_old | plainrag |
|---|---|---|---|---|---|
| 12 | 18 (16) | 19 (16) | 11 (9) | 13 (9) | 0 (0) |
| 24 | 23 (20) | 28 (26) | 18 (17) | 33 (31) | 0 (0) |
| 36 | 28 (24) | 28 (26) | 21 (18) | 33 (31) | 0 (0) |

Gold items: 68. A question that read fewer publications keeps its last state in the later rows.

## `iter` by step (state after the step; a stopped question keeps its last state)

| step | questions that reached it | publications read (mean) | queries (mean) | correct genes in ledger | as ledger candidates |
|---|---|---|---|---|---|
| base | 33 | 12.0 | 19.9 | 18 | 16 |
| round1 | 33 | 23.6 | 25.9 | 23 | 20 |
| round2 | 33 | 33.9 | 31.9 | 28 | 24 |

## `iter_old` by step (state after the step; a stopped question keeps its last state)

| step | questions that reached it | publications read (mean) | queries (mean) | correct genes in ledger | as ledger candidates |
|---|---|---|---|---|---|
| base | 33 | 12.0 | 19.9 | 11 | 9 |
| round1 | 33 | 23.8 | 25.9 | 18 | 17 |
| round2 | 32 | 33.4 | 31.8 | 21 | 18 |

## Source of the publications that support a found gold gene (ledger)

| system | gold genes in ledger | first pass only | targeted rounds only | both | round provenance of the supporting papers |
|---|---|---|---|---|---|
| iter | 27 | 15 | 4 | 8 | followup 8, hypothesised 1, path:A 3 |
| single | 28 | 28 | 0 | 0 | - |
| iter_old | 21 | 10 | 5 | 6 | curated 1, followup 8, path:A 3 |
| single_old | 33 | 33 | 0 | 0 | - |

## Fixed candidate rule for other K (model text + risk_genes + K most confident ledger candidates)

| system | K | items named | questions with a named item | genes beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|
| iter | 5 | 18/68 (26%) | 12 | 116 | 34 (29%) |
| iter | 10 | 20/68 (29%) | 12 | 164 | 42 (26%) |
| iter | 15 | 23/68 (34%) | 13 | 188 | 48 (26%) |
| iter | 20 | 24/68 (35%) | 13 | 196 | 52 (27%) |
| single | 5 | 15/68 (22%) | 12 | 128 | 27 (21%) |
| single | 10 | 19/68 (28%) | 13 | 169 | 34 (20%) |
| single | 15 | 24/68 (35%) | 14 | 193 | 42 (22%) |
| single | 20 | 26/68 (38%) | 14 | 207 | 46 (22%) |
| iter_old | 5 | 14/68 (21%) | 10 | 84 | 26 (31%) |
| iter_old | 10 | 17/68 (25%) | 11 | 100 | 32 (32%) |
| iter_old | 15 | 18/68 (26%) | 11 | 111 | 34 (31%) |
| iter_old | 20 | 18/68 (26%) | 11 | 112 | 34 (30%) |
| single_old | 5 | 21/68 (31%) | 12 | 112 | 31 (28%) |
| single_old | 10 | 28/68 (41%) | 13 | 142 | 41 (29%) |
| single_old | 15 | 31/68 (46%) | 13 | 152 | 45 (30%) |
| single_old | 20 | 31/68 (46%) | 13 | 157 | 45 (29%) |

## Per item (N = named, F = in fields, L = in ledger, C = ledger candidate, r = gold paper retrieved, R = gold paper read)

| drug | adverse reaction | gold | iter | single | iter_old | single_old | plainrag | paths@10 | paths@50 | pgxmine |
|---|---|---|---|---|---|---|---|---|---|---|
| allopurinol | severe cutaneous adverse reactions | CCHCR1 | - | NFLCrR | - | NFLCrR | - | - | - | N |
| apixaban | intracranial hemorrhage | APOE | - | - | - | - | - | - | N | - |
| asparaginase | hypersensitivity | ATL2 | - | - | - | - | r | - | - | - |
| asparaginase | thrombosis | IL16 | L | - | L | L | - | - | - | - |
| asparaginase | venous thromboembolism | F5 | - | - | - | - | - | - | N | - |
| azathioprine | leukopenia | RRM1 | - | - | - | - | - | - | N | - |
| bevacizumab | hypertension | KCNAB1 | LrR | LrR | NFLCrR | NFLCrR | r | - | - | - |
| bortezomib | peripheral neuropathy | CBS | NFLCrR | L | L | LrR | - | - | - | - |
| carbamazepine | hypersensitivity | HLA-DQA1 | r | - | - | r | - | N | N | N |
| cisplatin | nephrotoxicity | TRPA1 | - | - | - | - | - | - | - | - |
| cisplatin | ototoxicity | CERS6 | - | - | - | - | - | - | - | - |
| cisplatin | ototoxicity | TLR4 | - | NFLC | - | NFLC | - | - | - | - |
| clopidogrel | hemorrhage | MIR6076 | - | - | - | - | - | - | - | - |
| clozapine | dry mouth | TACR1 | NFLCrR | NFLCrR | NFLCrR | NFLCrR | NFr | - | - | - |
| clozapine | dry mouth | ERBB4 | NFLCrR | NFLCrR | NFLCrR | NFLCrR | NFr | - | - | - |
| dexmedetomidine | bradycardia | CACNB2 | NFLCrR | NFLCrR | NFLCrR | NFLCrR | - | - | - | - |
| dexmedetomidine | bradycardia | CACNA2D2 | LCrR | LCrR | NFLCrR | NFLCrR | - | - | - | - |
| dexmedetomidine | bradycardia | UGT2B10 | NFLCrR | LCrR | LCrR | LCrR | - | - | - | N |
| dexmedetomidine | bradycardia | ADRA2B | LCrR | NFLCrR | NFLCrR | NFLCrR | - | - | - | - |
| dexmedetomidine | bradycardia | NR1I2 | LCrR | LCrR | NFLCrR | NFLCrR | - | - | - | - |
| escitalopram | long QT syndrome | KCNH2 | - | NFLCrR | - | NFLCrR | - | N | N | - |
| imatinib | hypersensitivity | CXCL14 | NFLCrR | NFLCrR | NFLCrR | NFLCrR | r | - | - | - |
| imatinib | hypersensitivity | CCL5 | rR | rR | rR | rR | r | - | - | - |
| imatinib | myelosuppression | NR1I2 | NFLCrR | - | NFLCrR | - | - | N | N | N |
| imatinib | myelosuppression | MAPK1 | r | NFLCrR | r | r | r | - | - | - |
| imatinib | myelosuppression | SHC1 | r | NFLCrR | r | r | r | - | N | - |
| irinotecan | neutropenia | HLA-DQB3 | NFLCrR | NFLCrR | rR | rR | r | - | - | - |
| irinotecan | neutropenia | HLA-B | NFLCrR | NFLCrR | rR | rR | r | - | N | N |
| irinotecan | neutropenia | ALOX5 | NFLCrR | NFLCrR | rR | rR | r | - | - | - |
| irinotecan | neutropenia | NR3C1 | NFLCrR | LCrR | rR | rR | r | - | - | - |
| irinotecan | neutropenia | VKORC1 | NFLCrR | LCrR | rR | rR | r | - | - | N |
| irinotecan | thrombocytopenia | CES1 | NFLCrR | NFLCrR | NFLCrR | NFLCrR | NFr | - | - | N |
| lenalidomide | myelosuppression | NCF4 | NFLCrR | NFLCrR | NFLCrR | NFLCrR | r | - | - | - |
| lenalidomide | myelosuppression | GSTP1 | NFLCrR | NFLCrR | NFLCrR | NFLCrR | r | - | N | - |
| methamphetamine | psychosis | DRD4 | - | - | L | - | - | - | - | - |
| morphine | nausea | IL6 | - | - | - | - | - | - | - | - |
| morphine | nausea | IL6R | - | - | - | - | - | - | - | N |
| morphine | nausea | BDNF | - | - | - | - | - | - | - | N |
| morphine | nausea | IL2 | - | - | - | - | - | - | - | - |
| paclitaxel | anemia | CYP2E1 | NFLCrR | - | NFLCrR | - | - | - | - | N |
| paclitaxel | peripheral neuropathy | CYP17A1 | L | - | - | - | - | - | - | - |
| paclitaxel | peripheral neuropathy | CYP2E1 | - | - | - | - | - | - | - | N |
| paclitaxel | peripheral neuropathy | CYP2D6 | LC | LC | NFLC | NFLC | - | - | - | N |
| penicillin g | hypersensitivity | HLA-DPB1 | - | - | - | - | - | - | - | - |
| regorafenib | erythema multiforme | IL12RB2 | NFLCrR | NFLCrR | NFLCrR | NFLCrR | r | - | - | - |
| regorafenib | erythema multiforme | RORC | NFLCrR | LCrR | NFLCrR | NFLCrR | r | - | - | - |
| rivaroxaban | hemorrhage | SUSD3 | L | NFLCrR | - | NFLCrR | r | - | - | - |
| sulfasalazine | severe cutaneous adverse reactions | HLA-A | NFLC | - | NFLC | - | r | - | N | - |
| sunitinib | cardiotoxicity | CYP4F2 | - | rR | - | - | - | - | - | - |
| ticagrelor | dyspnea | ABCB1 | NFLCrR | NFLCrR | - | - | r | - | - | N |
| valproic acid | hepatotoxicity | ACOT1 | - | - | - | - | - | - | - | - |
| valproic acid | hepatotoxicity | GABPA | - | - | - | - | - | - | - | - |
| valproic acid | hepatotoxicity | NQO1 | - | - | - | - | - | - | - | - |
| valproic acid | hepatotoxicity | PPARA | - | - | - | - | - | - | - | - |
| varenicline | sleep disorders | ICAM5 | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | ACTN1 | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | PAPPA | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | NRG3 | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | LRRTM3 | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | ARHGAP5 | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | METTL8 | - | - | - | rR | - | - | - | - |
| vincristine | neurotoxicity | NFIB | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | MCM3AP | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | SPDYA | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | PDE4D | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | FBN2 | - | - | - | NFLCrR | - | - | - | - |
| vincristine | neurotoxicity | VTI1A | - | - | - | LCrR | - | - | - | - |
| vincristine | neurotoxicity | ZFAND3 | - | - | - | LCrR | - | - | - | - |
