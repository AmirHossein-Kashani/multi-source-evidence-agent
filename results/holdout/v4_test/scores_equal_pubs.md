# Reading at equal publications with the second reading step, test slice (rule E5 of docs/HOLDOUT_PLAN.md 11.4; rule of 10.3)

PaperQA2 corpora built with the table text (`extbase/build_equal_corpus.py --tables`), job 28667436.

## `single` against PaperQA2 on the publications of `single`

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| single | 33 | 19/68 (28%) | 19/68 (28%) | 28/68 (41%) | 26/68 (38%) | 13/33 | 27/68 (40%) | 27/68 (40%) | 8.3 | 169 | 34 (20%) |
| paperqa_eq_single | 33 | 19/68 (28%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 3.3 | 33 | 23 (70%) |
| paperqa_ret_single | 33 | 14/68 (21%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 11/33 | 0/68 (0%) | 0/68 (0%) | 3.9 | 43 | 21 (49%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `single`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| single | 0.28 | [0.14, 0.45] | (reference) | | |
| paperqa_eq_single | 0.28 | [0.13, 0.49] | +0.00 | [-0.14, +0.15] | 1.000 |
| paperqa_ret_single | 0.21 | [0.10, 0.37] | -0.07 | [-0.20, +0.04] | 0.293 |

## Paired differences to `single` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_single | named, item recall (main measure) | 0.28 | 0.28 | +0.00 | [-0.14, +0.15] | 1.000 |
| paperqa_eq_single | named, per-question recall | 0.31 | 0.31 | +0.00 | [-0.14, +0.14] | 1.000 |
| paperqa_eq_single | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.64, -0.22] | 0.000 |
| paperqa_eq_single | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.60, -0.19] | 0.000 |
| paperqa_eq_single | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.63, -0.20] | 0.000 |
| paperqa_ret_single | named, item recall (main measure) | 0.21 | 0.28 | -0.07 | [-0.20, +0.04] | 0.284 |
| paperqa_ret_single | named, per-question recall | 0.26 | 0.31 | -0.05 | [-0.17, +0.07] | 0.419 |
| paperqa_ret_single | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.21] | 0.000 |
| paperqa_ret_single | ledger candidate, item recall | 0.00 | 0.38 | -0.38 | [-0.61, -0.19] | 0.000 |
| paperqa_ret_single | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.63, -0.20] | 0.000 |

## Per item (N = named, F = in fields, L = in ledger, C = ledger candidate, r = gold paper retrieved, R = gold paper read)

| drug | adverse reaction | gold | single | paperqa_eq_single | paperqa_ret_single |
|---|---|---|---|---|---|
| allopurinol | severe cutaneous adverse reactions | CCHCR1 | NFLCrR | - | - |
| apixaban | intracranial hemorrhage | APOE | - | - | - |
| asparaginase | hypersensitivity | ATL2 | - | - | - |
| asparaginase | thrombosis | IL16 | - | - | - |
| asparaginase | venous thromboembolism | F5 | - | - | - |
| azathioprine | leukopenia | RRM1 | - | - | - |
| bevacizumab | hypertension | KCNAB1 | LrR | N | N |
| bortezomib | peripheral neuropathy | CBS | L | N | - |
| carbamazepine | hypersensitivity | HLA-DQA1 | - | - | - |
| cisplatin | nephrotoxicity | TRPA1 | - | - | - |
| cisplatin | ototoxicity | CERS6 | - | - | - |
| cisplatin | ototoxicity | TLR4 | NFLC | N | N |
| clopidogrel | hemorrhage | MIR6076 | - | - | - |
| clozapine | dry mouth | TACR1 | NFLCrR | N | N |
| clozapine | dry mouth | ERBB4 | NFLCrR | N | N |
| dexmedetomidine | bradycardia | CACNB2 | NFLCrR | N | - |
| dexmedetomidine | bradycardia | CACNA2D2 | LCrR | N | - |
| dexmedetomidine | bradycardia | UGT2B10 | LCrR | N | - |
| dexmedetomidine | bradycardia | ADRA2B | NFLCrR | N | - |
| dexmedetomidine | bradycardia | NR1I2 | LCrR | N | - |
| escitalopram | long QT syndrome | KCNH2 | NFLCrR | N | N |
| imatinib | hypersensitivity | CXCL14 | NFLCrR | N | N |
| imatinib | hypersensitivity | CCL5 | rR | - | - |
| imatinib | myelosuppression | NR1I2 | - | - | - |
| imatinib | myelosuppression | MAPK1 | NFLCrR | N | N |
| imatinib | myelosuppression | SHC1 | NFLCrR | N | N |
| irinotecan | neutropenia | HLA-DQB3 | NFLCrR | - | - |
| irinotecan | neutropenia | HLA-B | NFLCrR | - | - |
| irinotecan | neutropenia | ALOX5 | NFLCrR | - | - |
| irinotecan | neutropenia | NR3C1 | LCrR | - | - |
| irinotecan | neutropenia | VKORC1 | LCrR | - | - |
| irinotecan | thrombocytopenia | CES1 | NFLCrR | N | N |
| lenalidomide | myelosuppression | NCF4 | NFLCrR | N | N |
| lenalidomide | myelosuppression | GSTP1 | NFLCrR | - | - |
| methamphetamine | psychosis | DRD4 | - | - | - |
| morphine | nausea | IL6 | - | - | - |
| morphine | nausea | IL6R | - | - | - |
| morphine | nausea | BDNF | - | - | - |
| morphine | nausea | IL2 | - | - | - |
| paclitaxel | anemia | CYP2E1 | - | - | - |
| paclitaxel | peripheral neuropathy | CYP17A1 | - | - | - |
| paclitaxel | peripheral neuropathy | CYP2E1 | - | - | - |
| paclitaxel | peripheral neuropathy | CYP2D6 | LC | - | N |
| penicillin g | hypersensitivity | HLA-DPB1 | - | - | - |
| regorafenib | erythema multiforme | IL12RB2 | NFLCrR | N | N |
| regorafenib | erythema multiforme | RORC | LCrR | N | N |
| rivaroxaban | hemorrhage | SUSD3 | NFLCrR | - | - |
| sulfasalazine | severe cutaneous adverse reactions | HLA-A | - | - | - |
| sunitinib | cardiotoxicity | CYP4F2 | rR | - | - |
| ticagrelor | dyspnea | ABCB1 | NFLCrR | N | N |
| valproic acid | hepatotoxicity | ACOT1 | - | - | - |
| valproic acid | hepatotoxicity | GABPA | - | - | - |
| valproic acid | hepatotoxicity | NQO1 | - | - | - |
| valproic acid | hepatotoxicity | PPARA | - | - | - |
| varenicline | sleep disorders | ICAM5 | - | - | - |
| vincristine | neurotoxicity | ACTN1 | - | - | - |
| vincristine | neurotoxicity | PAPPA | - | - | - |
| vincristine | neurotoxicity | NRG3 | - | - | - |
| vincristine | neurotoxicity | LRRTM3 | - | - | - |
| vincristine | neurotoxicity | ARHGAP5 | - | - | - |
| vincristine | neurotoxicity | METTL8 | - | - | - |
| vincristine | neurotoxicity | NFIB | - | - | - |
| vincristine | neurotoxicity | MCM3AP | - | - | - |
| vincristine | neurotoxicity | SPDYA | - | - | - |
| vincristine | neurotoxicity | PDE4D | - | - | - |
| vincristine | neurotoxicity | FBN2 | - | - | - |
| vincristine | neurotoxicity | VTI1A | - | - | - |
| vincristine | neurotoxicity | ZFAND3 | - | - | - |

## `iter` against PaperQA2 on the publications of `iter`

## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | 33 | 20/68 (29%) | 20/68 (29%) | 28/68 (41%) | 24/68 (35%) | 12/33 | 27/68 (40%) | 24/68 (35%) | 8.2 | 164 | 42 (26%) |
| paperqa_eq_iter | 33 | 14/68 (21%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 12/33 | 0/68 (0%) | 0/68 (0%) | 3.2 | 30 | 18 (60%) |
| paperqa_ret_iter | 33 | 21/68 (31%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 13/33 | 0/68 (0%) | 0/68 (0%) | 3.6 | 46 | 26 (57%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter | 0.29 | [0.14, 0.50] | (reference) | | |
| paperqa_eq_iter | 0.21 | [0.10, 0.36] | -0.09 | [-0.27, +0.06] | 0.345 |
| paperqa_ret_iter | 0.31 | [0.15, 0.52] | +0.01 | [-0.06, +0.10] | 0.804 |

## Paired differences to `iter` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| paperqa_eq_iter | named, item recall (main measure) | 0.21 | 0.29 | -0.09 | [-0.26, +0.06] | 0.342 |
| paperqa_eq_iter | named, per-question recall | 0.28 | 0.31 | -0.03 | [-0.16, +0.11] | 0.714 |
| paperqa_eq_iter | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.21] | 0.000 |
| paperqa_eq_iter | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.58, -0.17] | 0.000 |
| paperqa_eq_iter | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.65, -0.20] | 0.000 |
| paperqa_ret_iter | named, item recall (main measure) | 0.31 | 0.29 | +0.01 | [-0.06, +0.10] | 0.825 |
| paperqa_ret_iter | named, per-question recall | 0.35 | 0.31 | +0.04 | [-0.02, +0.12] | 0.300 |
| paperqa_ret_iter | in ledger, item recall | 0.00 | 0.41 | -0.41 | [-0.65, -0.22] | 0.000 |
| paperqa_ret_iter | ledger candidate, item recall | 0.00 | 0.35 | -0.35 | [-0.57, -0.17] | 0.000 |
| paperqa_ret_iter | gold paper retrieved | 0.00 | 0.40 | -0.40 | [-0.65, -0.19] | 0.000 |

## Per item (N = named, F = in fields, L = in ledger, C = ledger candidate, r = gold paper retrieved, R = gold paper read)

| drug | adverse reaction | gold | iter | paperqa_eq_iter | paperqa_ret_iter |
|---|---|---|---|---|---|
| allopurinol | severe cutaneous adverse reactions | CCHCR1 | - | - | - |
| apixaban | intracranial hemorrhage | APOE | - | - | - |
| asparaginase | hypersensitivity | ATL2 | - | - | - |
| asparaginase | thrombosis | IL16 | L | - | - |
| asparaginase | venous thromboembolism | F5 | - | - | - |
| azathioprine | leukopenia | RRM1 | - | - | - |
| bevacizumab | hypertension | KCNAB1 | LrR | N | N |
| bortezomib | peripheral neuropathy | CBS | NFLCrR | N | N |
| carbamazepine | hypersensitivity | HLA-DQA1 | r | - | - |
| cisplatin | nephrotoxicity | TRPA1 | - | - | - |
| cisplatin | ototoxicity | CERS6 | - | - | - |
| cisplatin | ototoxicity | TLR4 | - | - | - |
| clopidogrel | hemorrhage | MIR6076 | - | - | - |
| clozapine | dry mouth | TACR1 | NFLCrR | N | N |
| clozapine | dry mouth | ERBB4 | NFLCrR | N | N |
| dexmedetomidine | bradycardia | CACNB2 | NFLCrR | - | - |
| dexmedetomidine | bradycardia | CACNA2D2 | LCrR | - | - |
| dexmedetomidine | bradycardia | UGT2B10 | NFLCrR | - | - |
| dexmedetomidine | bradycardia | ADRA2B | LCrR | N | - |
| dexmedetomidine | bradycardia | NR1I2 | LCrR | - | - |
| escitalopram | long QT syndrome | KCNH2 | - | - | - |
| imatinib | hypersensitivity | CXCL14 | NFLCrR | N | N |
| imatinib | hypersensitivity | CCL5 | rR | - | - |
| imatinib | myelosuppression | NR1I2 | NFLCrR | N | - |
| imatinib | myelosuppression | MAPK1 | r | - | N |
| imatinib | myelosuppression | SHC1 | r | - | N |
| irinotecan | neutropenia | HLA-DQB3 | NFLCrR | - | N |
| irinotecan | neutropenia | HLA-B | NFLCrR | - | N |
| irinotecan | neutropenia | ALOX5 | NFLCrR | - | N |
| irinotecan | neutropenia | NR3C1 | NFLCrR | - | N |
| irinotecan | neutropenia | VKORC1 | NFLCrR | - | N |
| irinotecan | thrombocytopenia | CES1 | NFLCrR | N | N |
| lenalidomide | myelosuppression | NCF4 | NFLCrR | - | N |
| lenalidomide | myelosuppression | GSTP1 | NFLCrR | - | N |
| methamphetamine | psychosis | DRD4 | - | N | - |
| morphine | nausea | IL6 | - | - | - |
| morphine | nausea | IL6R | - | - | - |
| morphine | nausea | BDNF | - | - | - |
| morphine | nausea | IL2 | - | - | - |
| paclitaxel | anemia | CYP2E1 | NFLCrR | N | N |
| paclitaxel | peripheral neuropathy | CYP17A1 | L | - | - |
| paclitaxel | peripheral neuropathy | CYP2E1 | - | - | - |
| paclitaxel | peripheral neuropathy | CYP2D6 | LC | N | N |
| penicillin g | hypersensitivity | HLA-DPB1 | - | - | - |
| regorafenib | erythema multiforme | IL12RB2 | NFLCrR | N | N |
| regorafenib | erythema multiforme | RORC | NFLCrR | N | N |
| rivaroxaban | hemorrhage | SUSD3 | L | - | - |
| sulfasalazine | severe cutaneous adverse reactions | HLA-A | NFLC | - | N |
| sunitinib | cardiotoxicity | CYP4F2 | - | - | - |
| ticagrelor | dyspnea | ABCB1 | NFLCrR | N | N |
| valproic acid | hepatotoxicity | ACOT1 | - | - | - |
| valproic acid | hepatotoxicity | GABPA | - | - | - |
| valproic acid | hepatotoxicity | NQO1 | - | - | - |
| valproic acid | hepatotoxicity | PPARA | - | - | - |
| varenicline | sleep disorders | ICAM5 | - | - | - |
| vincristine | neurotoxicity | ACTN1 | - | - | - |
| vincristine | neurotoxicity | PAPPA | - | - | - |
| vincristine | neurotoxicity | NRG3 | - | - | - |
| vincristine | neurotoxicity | LRRTM3 | - | - | - |
| vincristine | neurotoxicity | ARHGAP5 | - | - | - |
| vincristine | neurotoxicity | METTL8 | - | - | - |
| vincristine | neurotoxicity | NFIB | - | - | - |
| vincristine | neurotoxicity | MCM3AP | - | - | - |
| vincristine | neurotoxicity | SPDYA | - | - | - |
| vincristine | neurotoxicity | PDE4D | - | - | - |
| vincristine | neurotoxicity | FBN2 | - | - | - |
| vincristine | neurotoxicity | VTI1A | - | - | - |
| vincristine | neurotoxicity | ZFAND3 | - | - | - |
