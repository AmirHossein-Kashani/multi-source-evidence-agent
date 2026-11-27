## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | 33 | 17/68 (25%) | 17/68 (25%) | 21/68 (31%) | 18/68 (26%) | 11/33 | 24/68 (35%) | 22/68 (32%) | 6.4 | 100 | 32 (32%) |
| single | 33 | 28/68 (41%) | 28/68 (41%) | 33/68 (49%) | 31/68 (46%) | 13/33 | 40/68 (59%) | 37/68 (54%) | 7.9 | 142 | 41 (29%) |
| plainrag | 33 | 3/68 (4%) | 3/68 (4%) | 0/68 (0%) | 0/68 (0%) | 2/33 | 21/68 (31%) | 0/68 (0%) | 3.7 | 19 | 6 (32%) |
| iter_nodate | 33 | 18/68 (26%) | 18/68 (26%) | 23/68 (34%) | 19/68 (28%) | 11/33 | 22/68 (32%) | 22/68 (32%) | 6.4 | 91 | 33 (36%) |
| paperqa | 33 | 19/68 (28%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 2.8 | 38 | 22 (58%) |
| tables2022 | 33 | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 0/33 | 0/68 (0%) | 0/68 (0%) | 3.6 | 3 | 0 (0%) |
| llm | 33 | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 0/33 | 0/68 (0%) | 0/68 (0%) | 1.7 | 29 | 0 (0%) |
| paths@10 | 33 | 3/68 (4%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 3/33 | 0/68 (0%) | 0/68 (0%) | 9.2 | 272 | 14 (5%) |
| paths@50 | 33 | 10/68 (15%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 9/33 | 0/68 (0%) | 0/68 (0%) | 30.4 | 914 | 25 (3%) |
| pgxmine | 33 | 13/68 (19%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 10/33 | 0/68 (0%) | 0/68 (0%) | 60.7 | 1444 | 31 (2%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter | 0.25 | [0.11, 0.43] | (reference) | | |
| single | 0.41 | [0.21, 0.58] | +0.16 | [-0.05, +0.38] | 0.298 |
| plainrag | 0.04 | [0.00, 0.13] | -0.21 | [-0.38, -0.08] | 0.000 |
| iter_nodate | 0.26 | [0.12, 0.46] | +0.01 | [-0.08, +0.11] | 0.886 |
| paperqa | 0.28 | [0.14, 0.47] | +0.03 | [-0.20, +0.25] | 0.870 |
| tables2022 | 0.00 | [0.00, 0.00] | -0.25 | [-0.44, -0.11] | 0.000 |
| llm | 0.00 | [0.00, 0.00] | -0.25 | [-0.43, -0.11] | 0.000 |
| paths@10 | 0.04 | [0.00, 0.11] | -0.21 | [-0.40, -0.06] | 0.004 |
| paths@50 | 0.15 | [0.06, 0.27] | -0.10 | [-0.29, +0.06] | 0.276 |
| pgxmine | 0.19 | [0.09, 0.32] | -0.06 | [-0.25, +0.11] | 0.553 |

## Paired differences to `iter` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single | named, item recall (main measure) | 0.41 | 0.25 | +0.16 | [-0.05, +0.38] | 0.305 |
| single | named, per-question recall | 0.33 | 0.27 | +0.06 | [-0.08, +0.21] | 0.431 |
| single | in ledger, item recall | 0.49 | 0.31 | +0.18 | [-0.07, +0.43] | 0.421 |
| single | ledger candidate, item recall | 0.46 | 0.26 | +0.19 | [-0.05, +0.45] | 0.305 |
| single | gold paper retrieved | 0.59 | 0.35 | +0.24 | [-0.02, +0.51] | 0.116 |
| plainrag | named, item recall (main measure) | 0.04 | 0.25 | -0.21 | [-0.37, -0.08] | 0.000 |
| plainrag | named, per-question recall | 0.06 | 0.27 | -0.21 | [-0.35, -0.09] | 0.000 |
| plainrag | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.53, -0.15] | 0.000 |
| plainrag | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.12] | 0.000 |
| plainrag | gold paper retrieved | 0.31 | 0.35 | -0.04 | [-0.21, +0.10] | 0.711 |
| iter_nodate | named, item recall (main measure) | 0.26 | 0.25 | +0.01 | [-0.08, +0.11] | 0.892 |
| iter_nodate | named, per-question recall | 0.29 | 0.27 | +0.02 | [-0.07, +0.11] | 0.802 |
| iter_nodate | in ledger, item recall | 0.34 | 0.31 | +0.03 | [-0.08, +0.14] | 0.662 |
| iter_nodate | ledger candidate, item recall | 0.28 | 0.26 | +0.01 | [-0.08, +0.11] | 0.892 |
| iter_nodate | gold paper retrieved | 0.32 | 0.35 | -0.03 | [-0.12, +0.03] | 0.580 |
| paperqa | named, item recall (main measure) | 0.28 | 0.25 | +0.03 | [-0.20, +0.26] | 0.858 |
| paperqa | named, per-question recall | 0.27 | 0.27 | +0.00 | [-0.20, +0.20] | 0.992 |
| paperqa | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.53, -0.15] | 0.000 |
| paperqa | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.11] | 0.000 |
| paperqa | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.59, -0.15] | 0.000 |
| tables2022 | named, item recall (main measure) | 0.00 | 0.25 | -0.25 | [-0.44, -0.11] | 0.000 |
| tables2022 | named, per-question recall | 0.00 | 0.27 | -0.27 | [-0.42, -0.14] | 0.000 |
| tables2022 | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.53, -0.15] | 0.000 |
| tables2022 | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.48, -0.11] | 0.000 |
| tables2022 | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.60, -0.15] | 0.000 |
| llm | named, item recall (main measure) | 0.00 | 0.25 | -0.25 | [-0.44, -0.11] | 0.000 |
| llm | named, per-question recall | 0.00 | 0.27 | -0.27 | [-0.41, -0.13] | 0.000 |
| llm | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.53, -0.15] | 0.000 |
| llm | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.48, -0.11] | 0.000 |
| llm | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.59, -0.15] | 0.000 |
| paths@10 | named, item recall (main measure) | 0.04 | 0.25 | -0.21 | [-0.39, -0.06] | 0.004 |
| paths@10 | named, per-question recall | 0.07 | 0.27 | -0.20 | [-0.37, -0.02] | 0.028 |
| paths@10 | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.53, -0.15] | 0.000 |
| paths@10 | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.11] | 0.000 |
| paths@10 | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.59, -0.15] | 0.000 |
| paths@50 | named, item recall (main measure) | 0.15 | 0.25 | -0.10 | [-0.29, +0.06] | 0.275 |
| paths@50 | named, per-question recall | 0.22 | 0.27 | -0.05 | [-0.25, +0.15] | 0.663 |
| paths@50 | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.52, -0.14] | 0.000 |
| paths@50 | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.11] | 0.000 |
| paths@50 | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.58, -0.15] | 0.000 |
| pgxmine | named, item recall (main measure) | 0.19 | 0.25 | -0.06 | [-0.25, +0.11] | 0.555 |
| pgxmine | named, per-question recall | 0.22 | 0.27 | -0.06 | [-0.23, +0.12] | 0.534 |
| pgxmine | in ledger, item recall | 0.00 | 0.31 | -0.31 | [-0.52, -0.15] | 0.000 |
| pgxmine | ledger candidate, item recall | 0.00 | 0.26 | -0.26 | [-0.47, -0.11] | 0.000 |
| pgxmine | gold paper retrieved | 0.00 | 0.35 | -0.35 | [-0.59, -0.15] | 0.000 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| iter | 33 | 33.4 (18-36) | 169.2 (77-277) | 31.8 (26-32) | 25.6 (22-28) | 46% |
| single | 33 | 33.4 (18-36) | 185.4 (99-273) | 32.8 (27-43) | 25.2 (22-28) | 55% |
| plainrag | 33 | 0.0 (0-0) | 0.0 (0-0) | 20.0 (20-20) | 15.6 (12-18) | 0% |
| iter_nodate | 33 | 33.3 (15-36) | 157.6 (70-263) | 31.6 (26-32) | 25.1 (18-28) | 0% |

`single` minus `iter`, per question (33 questions): publications +0.0 (equal in 33), distinct queries -0.4 (equal in 22), reading calls +16.2 (total 6118 against 5582)

## Correct genes in the ledger against publications read (ledger; ledger candidates in brackets)

| publications read (up to) | iter | single | plainrag | iter_nodate |
|---|---|---|---|---|
| 12 | 11 (9) | 13 (9) | 0 (0) | 13 (8) |
| 24 | 18 (17) | 33 (31) | 0 (0) | 21 (17) |
| 36 | 21 (18) | 33 (31) | 0 (0) | 23 (19) |

Gold items: 68. A question that read fewer publications keeps its last state in the later rows.

## `iter` by step (state after the step; a stopped question keeps its last state)

| step | questions that reached it | publications read (mean) | queries (mean) | correct genes in ledger | as ledger candidates |
|---|---|---|---|---|---|
| base | 33 | 12.0 | 19.9 | 11 | 9 |
| round1 | 33 | 23.8 | 25.9 | 18 | 17 |
| round2 | 32 | 33.4 | 31.8 | 21 | 18 |

## `iter_nodate` by step (state after the step; a stopped question keeps its last state)

| step | questions that reached it | publications read (mean) | queries (mean) | correct genes in ledger | as ledger candidates |
|---|---|---|---|---|---|
| base | 33 | 12.0 | 20.0 | 13 | 8 |
| round1 | 33 | 23.7 | 26.0 | 21 | 17 |
| round2 | 31 | 33.3 | 31.6 | 23 | 19 |

## Source of the publications that support a found gold gene (ledger)

| system | gold genes in ledger | first pass only | targeted rounds only | both | round provenance of the supporting papers |
|---|---|---|---|---|---|
| iter | 21 | 10 | 5 | 6 | curated 1, followup 8, path:A 3 |
| single | 33 | 33 | 0 | 0 | - |
| iter_nodate | 23 | 16 | 5 | 2 | followup 4, path:A 3, path:C 1 |

## Fixed candidate rule for other K (model text + risk_genes + K most confident ledger candidates)

| system | K | items named | questions with a named item | genes beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|
| iter | 5 | 14/68 (21%) | 10 | 84 | 26 (31%) |
| iter | 10 | 17/68 (25%) | 11 | 100 | 32 (32%) |
| iter | 15 | 18/68 (26%) | 11 | 111 | 34 (31%) |
| iter | 20 | 18/68 (26%) | 11 | 112 | 34 (30%) |
| single | 5 | 21/68 (31%) | 12 | 112 | 31 (28%) |
| single | 10 | 28/68 (41%) | 13 | 142 | 41 (29%) |
| single | 15 | 31/68 (46%) | 13 | 152 | 45 (30%) |
| single | 20 | 31/68 (46%) | 13 | 157 | 45 (29%) |
| iter_nodate | 5 | 17/68 (25%) | 11 | 81 | 28 (35%) |
| iter_nodate | 10 | 18/68 (26%) | 11 | 91 | 33 (36%) |
| iter_nodate | 15 | 19/68 (28%) | 11 | 97 | 36 (37%) |
| iter_nodate | 20 | 19/68 (28%) | 11 | 97 | 36 (37%) |

## Per item (N = named, F = in fields, L = in ledger, C = ledger candidate, r = gold paper retrieved, R = gold paper read)

| drug | adverse reaction | gold | iter | single | plainrag | iter_nodate | paperqa | tables2022 | llm | paths@10 | paths@50 | pgxmine |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| allopurinol | severe cutaneous adverse reactions | CCHCR1 | - | NFLCrR | - | - | - | - | - | - | - | N |
| apixaban | intracranial hemorrhage | APOE | - | - | - | - | - | - | - | - | N | - |
| asparaginase | hypersensitivity | ATL2 | - | - | r | - | - | - | - | - | - | - |
| asparaginase | thrombosis | IL16 | L | L | - | - | N | - | - | - | - | - |
| asparaginase | venous thromboembolism | F5 | - | - | - | - | - | - | - | - | N | - |
| azathioprine | leukopenia | RRM1 | - | - | - | - | - | - | - | - | N | - |
| bevacizumab | hypertension | KCNAB1 | NFLCrR | NFLCrR | r | NFLCrR | - | - | - | - | - | - |
| bortezomib | peripheral neuropathy | CBS | L | LrR | - | L | - | - | - | - | - | - |
| carbamazepine | hypersensitivity | HLA-DQA1 | - | r | - | - | - | - | - | N | N | N |
| cisplatin | nephrotoxicity | TRPA1 | - | - | - | - | - | - | - | - | - | - |
| cisplatin | ototoxicity | CERS6 | - | - | - | - | - | - | - | - | - | - |
| cisplatin | ototoxicity | TLR4 | - | NFLC | - | - | N | - | - | - | - | - |
| clopidogrel | hemorrhage | MIR6076 | - | - | - | - | - | - | - | - | - | - |
| clozapine | dry mouth | TACR1 | NFLCrR | NFLCrR | NFr | NFLCrR | N | - | - | - | - | - |
| clozapine | dry mouth | ERBB4 | NFLCrR | NFLCrR | NFr | NFLCrR | N | - | - | - | - | - |
| dexmedetomidine | bradycardia | CACNB2 | NFLCrR | NFLCrR | - | NFLCrR | - | - | - | - | - | - |
| dexmedetomidine | bradycardia | CACNA2D2 | NFLCrR | NFLCrR | - | NFLCrR | - | - | - | - | - | - |
| dexmedetomidine | bradycardia | UGT2B10 | LCrR | LCrR | - | LCrR | - | - | - | - | - | N |
| dexmedetomidine | bradycardia | ADRA2B | NFLCrR | NFLCrR | - | NFLCrR | - | - | - | - | - | - |
| dexmedetomidine | bradycardia | NR1I2 | NFLCrR | NFLCrR | - | NFLCrR | - | - | - | - | - | - |
| escitalopram | long QT syndrome | KCNH2 | - | NFLCrR | - | L | N | - | - | N | N | - |
| imatinib | hypersensitivity | CXCL14 | NFLCrR | NFLCrR | r | NFLCrR | N | - | - | - | - | - |
| imatinib | hypersensitivity | CCL5 | rR | rR | r | rR | - | - | - | - | - | - |
| imatinib | myelosuppression | NR1I2 | NFLCrR | - | - | NFLCrR | - | - | - | N | N | N |
| imatinib | myelosuppression | MAPK1 | r | r | r | NFLCrR | N | - | - | - | - | - |
| imatinib | myelosuppression | SHC1 | r | r | r | NFLCrR | N | - | - | - | N | - |
| irinotecan | neutropenia | HLA-DQB3 | rR | rR | r | rR | N | - | - | - | - | - |
| irinotecan | neutropenia | HLA-B | rR | rR | r | rR | N | - | - | - | N | N |
| irinotecan | neutropenia | ALOX5 | rR | rR | r | rR | N | - | - | - | - | - |
| irinotecan | neutropenia | NR3C1 | rR | rR | r | rR | N | - | - | - | - | - |
| irinotecan | neutropenia | VKORC1 | rR | rR | r | rR | N | - | - | - | - | N |
| irinotecan | thrombocytopenia | CES1 | NFLCrR | NFLCrR | NFr | NFLC | - | - | - | - | - | N |
| lenalidomide | myelosuppression | NCF4 | NFLCrR | NFLCrR | r | - | - | - | - | - | - | - |
| lenalidomide | myelosuppression | GSTP1 | NFLCrR | NFLCrR | r | - | - | - | - | - | N | - |
| methamphetamine | psychosis | DRD4 | L | - | - | L | - | - | - | - | - | - |
| morphine | nausea | IL6 | - | - | - | - | - | - | - | - | - | - |
| morphine | nausea | IL6R | - | - | - | - | - | - | - | - | - | N |
| morphine | nausea | BDNF | - | - | - | - | - | - | - | - | - | N |
| morphine | nausea | IL2 | - | - | - | - | - | - | - | - | - | - |
| paclitaxel | anemia | CYP2E1 | NFLCrR | - | - | NFLCrR | - | - | - | - | - | N |
| paclitaxel | peripheral neuropathy | CYP17A1 | - | - | - | - | - | - | - | - | - | - |
| paclitaxel | peripheral neuropathy | CYP2E1 | - | - | - | - | - | - | - | - | - | N |
| paclitaxel | peripheral neuropathy | CYP2D6 | NFLC | NFLC | - | NFLC | - | - | - | - | - | N |
| penicillin g | hypersensitivity | HLA-DPB1 | - | - | - | - | - | - | - | - | - | - |
| regorafenib | erythema multiforme | IL12RB2 | NFLCrR | NFLCrR | r | NFLCrR | N | - | - | - | - | - |
| regorafenib | erythema multiforme | RORC | NFLCrR | NFLCrR | r | NFLCrR | N | - | - | - | - | - |
| rivaroxaban | hemorrhage | SUSD3 | - | NFLCrR | r | L | N | - | - | - | - | - |
| sulfasalazine | severe cutaneous adverse reactions | HLA-A | NFLC | - | r | NFLC | - | - | - | - | N | - |
| sunitinib | cardiotoxicity | CYP4F2 | - | - | - | - | - | - | - | - | - | - |
| ticagrelor | dyspnea | ABCB1 | - | - | r | NFLCrR | - | - | - | - | - | N |
| valproic acid | hepatotoxicity | ACOT1 | - | - | - | - | - | - | - | - | - | - |
| valproic acid | hepatotoxicity | GABPA | - | - | - | - | - | - | - | - | - | - |
| valproic acid | hepatotoxicity | NQO1 | - | - | - | - | N | - | - | - | - | - |
| valproic acid | hepatotoxicity | PPARA | - | - | - | - | - | - | - | - | - | - |
| varenicline | sleep disorders | ICAM5 | - | - | - | - | N | - | - | - | - | - |
| vincristine | neurotoxicity | ACTN1 | - | NFLCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | PAPPA | - | NFLCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | NRG3 | - | NFLCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | LRRTM3 | - | NFLCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | ARHGAP5 | - | NFLCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | METTL8 | - | rR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | NFIB | - | NFLCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | MCM3AP | - | NFLCrR | - | - | N | - | - | - | - | - |
| vincristine | neurotoxicity | SPDYA | - | NFLCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | PDE4D | - | NFLCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | FBN2 | - | NFLCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | VTI1A | - | LCrR | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | ZFAND3 | - | LCrR | - | - | - | - | - | - | - | - |
