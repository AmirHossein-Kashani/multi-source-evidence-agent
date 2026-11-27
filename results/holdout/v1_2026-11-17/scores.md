## Temporal hold-out: 33 questions, 68 gold items (cut-off 2022-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| full | 33 | 15/68 (22%) | 14/68 (21%) | 25/68 (37%) | 21/68 (31%) | 10/33 | 20/68 (29%) | 18/68 (26%) | 6.4 | 62 | 24 (39%) |
| norounds | 33 | 15/68 (22%) | 14/68 (21%) | 18/68 (26%) | 15/68 (22%) | 8/33 | 16/68 (24%) | 16/68 (24%) | 5.5 | 54 | 25 (46%) |
| plainrag | 33 | 3/68 (4%) | 3/68 (4%) | 0/68 (0%) | 0/68 (0%) | 2/33 | 14/68 (21%) | 0/68 (0%) | 3.6 | 10 | 6 (60%) |
| tables2022 | 33 | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 0/33 | 0/68 (0%) | 0/68 (0%) | 3.6 | 3 | 0 (0%) |
| llm | 33 | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 0/33 | 0/68 (0%) | 0/68 (0%) | 1.7 | 29 | 0 (0%) |
| paths@10 | 33 | 3/68 (4%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 3/33 | 0/68 (0%) | 0/68 (0%) | 9.2 | 272 | 14 (5%) |
| paths@50 | 33 | 10/68 (15%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 9/33 | 0/68 (0%) | 0/68 (0%) | 30.4 | 914 | 25 (3%) |
| pgxmine | 33 | 13/68 (19%) | 0/68 (0%) | 0/68 (0%) | 0/68 (0%) | 10/33 | 0/68 (0%) | 0/68 (0%) | 60.7 | 1444 | 31 (2%) |

## Item recall (named), cluster bootstrap over questions, B=2000; paired difference to `full`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| full | 0.22 | [0.09, 0.41] | (reference) | | |
| norounds | 0.22 | [0.08, 0.34] | +0.00 | [-0.20, +0.17] | 0.974 |
| plainrag | 0.04 | [0.00, 0.13] | -0.18 | [-0.34, -0.06] | 0.000 |
| tables2022 | 0.00 | [0.00, 0.00] | -0.22 | [-0.39, -0.09] | 0.001 |
| llm | 0.00 | [0.00, 0.00] | -0.22 | [-0.41, -0.10] | 0.000 |
| paths@10 | 0.04 | [0.00, 0.11] | -0.18 | [-0.34, -0.05] | 0.006 |
| paths@50 | 0.15 | [0.06, 0.27] | -0.07 | [-0.21, +0.05] | 0.289 |
| pgxmine | 0.19 | [0.09, 0.31] | -0.03 | [-0.22, +0.13] | 0.806 |

## Per item (N = named, F = in fields, L = in ledger, C = ledger candidate, r = gold paper retrieved, R = gold paper read)

| drug | adverse reaction | gold | full | norounds | plainrag | tables2022 | llm | paths@10 | paths@50 | pgxmine |
|---|---|---|---|---|---|---|---|---|---|---|
| allopurinol | severe cutaneous adverse reactions | CCHCR1 | - | - | - | - | - | - | - | N |
| apixaban | intracranial hemorrhage | APOE | - | - | - | - | - | - | N | - |
| asparaginase | hypersensitivity | ATL2 | - | - | - | - | - | - | - | - |
| asparaginase | thrombosis | IL16 | - | - | - | - | - | - | - | - |
| asparaginase | venous thromboembolism | F5 | - | - | - | - | - | - | N | - |
| azathioprine | leukopenia | RRM1 | NFLCrR | rR | r | - | - | - | N | - |
| bevacizumab | hypertension | KCNAB1 | LrR | NLrR | r | - | - | - | - | - |
| bortezomib | peripheral neuropathy | CBS | - | - | - | - | - | - | - | - |
| carbamazepine | hypersensitivity | HLA-DQA1 | - | - | - | - | - | N | N | N |
| cisplatin | nephrotoxicity | TRPA1 | - | - | - | - | - | - | - | - |
| cisplatin | ototoxicity | CERS6 | - | - | - | - | - | - | - | - |
| cisplatin | ototoxicity | TLR4 | - | - | - | - | - | - | - | - |
| clopidogrel | hemorrhage | MIR6076 | - | - | - | - | - | - | - | - |
| clozapine | dry mouth | TACR1 | NFLCrR | NFLCrR | r | - | - | - | - | - |
| clozapine | dry mouth | ERBB4 | NFLCrR | NFLCrR | r | - | - | - | - | - |
| dexmedetomidine | bradycardia | CACNB2 | - | - | - | - | - | - | - | - |
| dexmedetomidine | bradycardia | CACNA2D2 | - | - | - | - | - | - | - | - |
| dexmedetomidine | bradycardia | UGT2B10 | L | L | - | - | - | - | - | N |
| dexmedetomidine | bradycardia | ADRA2B | NFL | NFL | - | - | - | - | - | - |
| dexmedetomidine | bradycardia | NR1I2 | - | - | - | - | - | - | - | - |
| escitalopram | long QT syndrome | KCNH2 | - | - | - | - | - | N | N | - |
| imatinib | hypersensitivity | CXCL14 | r | NFLCrR | - | - | - | - | - | - |
| imatinib | hypersensitivity | CCL5 | r | rR | - | - | - | - | - | - |
| imatinib | myelosuppression | NR1I2 | NFLCrR | - | - | - | - | N | N | N |
| imatinib | myelosuppression | MAPK1 | NFLCrR | NFLCrR | r | - | - | - | - | - |
| imatinib | myelosuppression | SHC1 | NFLCrR | NFLCrR | r | - | - | - | N | - |
| irinotecan | neutropenia | HLA-DQB3 | rR | rR | r | - | - | - | - | - |
| irinotecan | neutropenia | HLA-B | rR | rR | r | - | - | - | N | N |
| irinotecan | neutropenia | ALOX5 | rR | rR | r | - | - | - | - | - |
| irinotecan | neutropenia | NR3C1 | rR | rR | r | - | - | - | - | - |
| irinotecan | neutropenia | VKORC1 | rR | rR | r | - | - | - | - | N |
| irinotecan | thrombocytopenia | CES1 | NFLCrR | NFLCrR | NFr | - | - | - | - | N |
| lenalidomide | myelosuppression | NCF4 | NFLCrR | - | - | - | - | - | - | - |
| lenalidomide | myelosuppression | GSTP1 | NFLCrR | - | - | - | - | - | N | - |
| methamphetamine | psychosis | DRD4 | L | - | - | - | - | - | - | - |
| morphine | nausea | IL6 | - | - | - | - | - | - | - | - |
| morphine | nausea | IL6R | - | - | - | - | - | - | - | N |
| morphine | nausea | BDNF | - | - | - | - | - | - | - | N |
| morphine | nausea | IL2 | - | - | - | - | - | - | - | - |
| paclitaxel | anemia | CYP2E1 | NFLCrR | - | - | - | - | - | - | N |
| paclitaxel | peripheral neuropathy | CYP17A1 | - | - | - | - | - | - | - | - |
| paclitaxel | peripheral neuropathy | CYP2E1 | - | - | - | - | - | - | - | N |
| paclitaxel | peripheral neuropathy | CYP2D6 | LC | - | - | - | - | - | - | N |
| penicillin g | hypersensitivity | HLA-DPB1 | - | - | - | - | - | - | - | - |
| regorafenib | erythema multiforme | IL12RB2 | NFLCrR | NFLCrR | NFr | - | - | - | - | - |
| regorafenib | erythema multiforme | RORC | NLCrR | LCrR | NFr | - | - | - | - | - |
| rivaroxaban | hemorrhage | SUSD3 | NFLC | LC | - | - | - | - | - | - |
| sulfasalazine | severe cutaneous adverse reactions | HLA-A | NFLC | - | - | - | - | - | N | - |
| sunitinib | cardiotoxicity | CYP4F2 | - | - | - | - | - | - | - | - |
| ticagrelor | dyspnea | ABCB1 | - | - | - | - | - | - | - | N |
| valproic acid | hepatotoxicity | ACOT1 | - | - | - | - | - | - | - | - |
| valproic acid | hepatotoxicity | GABPA | - | - | - | - | - | - | - | - |
| valproic acid | hepatotoxicity | NQO1 | - | - | - | - | - | - | - | - |
| valproic acid | hepatotoxicity | PPARA | - | - | - | - | - | - | - | - |
| varenicline | sleep disorders | ICAM5 | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | ACTN1 | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | PAPPA | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | NRG3 | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | LRRTM3 | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | ARHGAP5 | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | METTL8 | LC | NFLC | - | - | - | - | - | - |
| vincristine | neurotoxicity | NFIB | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | MCM3AP | LC | NFLC | - | - | - | - | - | - |
| vincristine | neurotoxicity | SPDYA | LC | NFLC | - | - | - | - | - | - |
| vincristine | neurotoxicity | PDE4D | LC | NFLC | - | - | - | - | - | - |
| vincristine | neurotoxicity | FBN2 | LC | NFLC | - | - | - | - | - | - |
| vincristine | neurotoxicity | VTI1A | - | - | - | - | - | - | - | - |
| vincristine | neurotoxicity | ZFAND3 | LC | NFLC | - | - | - | - | - | - |

## Extra analyses (scratch scripts, 2026-11-18)

```
(a) full: questions 33, publications read mean 33.6 (min 23, max 36), with a relevant paragraph mean 15.9
(a) norounds: questions 33, publications read mean 24.8 (min 16, max 33), with a relevant paragraph mean 11.1
(b) unique PMIDs retrieved over the three retrieval conditions: 1253
    full: retrieved 1293: 2023-2025 302 (23%), 2026 444 (34%), <=2022 547 (42%) | digested 526: 2023-2025 136 (26%), 2026 140 (27%), <=2022 250 (48%)
    norounds: retrieved 818: 2023-2025 193 (24%), 2026 370 (45%), <=2022 255 (31%) | digested 367: 2023-2025 97 (26%), 2026 139 (38%), <=2022 131 (36%)
    plainrag: retrieved 796: 2023-2025 182 (23%), 2026 371 (47%), <=2022 243 (31%)
(c) full - norounds, paired cluster bootstrap
    named      15/68 vs 15/68  diff +0.00 [-0.17, +0.21] p=0.969
    in_ledger  25/68 vs 18/68  diff +0.10 [+0.02, +0.22] p=0.023
    candidate  21/68 vs 15/68  diff +0.09 [+0.01, +0.20] p=0.042
    retrieved  20/68 vs 16/68  diff +0.06 [+0.00, +0.15] p=0.073
(d) named items given the gold paper was retrieved / read
    full      retrieved 20: named 12, in ledger 13 | read 18: named 12, in ledger 13 | named without the gold paper: 3
    norounds  retrieved 16: named 8, in ledger 9 | read 16: named 8, in ledger 9 | named without the gold paper: 7
    plainrag  retrieved 14: named 3, in ledger 0 | read 0: named 0, in ledger 0 | named without the gold paper: 0
    items whose gold paper all three retrieved: 14; named: full 8, norounds 7, plainrag 3
(f) macro recall over questions, and item recall without the vincristine question
    full       macro 0.28 | without vincristine: named 15/55 (27%), in ledger 19/55
    norounds   macro 0.16 | without vincristine: named 9/55 (16%), in ledger 12/55
    plainrag   macro 0.06 | without vincristine: named 3/55 (5%), in ledger 0/55
    tables2022 macro 0.00 | without vincristine: named 0/55 (0%), in ledger 0/55
    llmonly    macro 0.00 | without vincristine: named 0/55 (0%), in ledger 0/55
(e) vincristine question
    full: ledger 63 entries, 8 candidates; gold candidates at ranks [2, 3, 4, 5, 6, 8]
      risk_genes: ['ABCB1', 'ABCC2', 'CEP72'] | candidate_genes: ['ACTG1 (rs1135989)', 'SLC5A7', 'GATA3 (rs3824662)', 'ABCC3 (rs4148416)', 'CAPG (rs3770102)', 'MTNR1B']
      answer: Vincristine-induced neurotoxicity is a significant adverse effect with several potential pharmacogenomic biomarkers. The most consistent findings come from studies on ABCC2 rs11190298 and CEP72 rs922, but these associations need further validation in larger cohorts to establish clinical utility. For ABCB1 variants (rs1045642 and rs2032582), the evidence is conflicting across different populations and studies, making it insufficient for clinical screening at this time. The biological mechanisms underlying these associations likely involve drug transport and metabolism pathways. Implications for
    norounds: ledger 54 entries, 7 candidates; gold candidates at ranks [1, 2, 3, 4, 5, 7]
      risk_genes: ['ABCB1 (rs1045642)', 'ABCB1 (rs2032582)', 'ABCC2 (rs11190298)', 'CEP72'] | candidate_genes: ['FBN2', 'MCM3AP', 'METTL8', 'PDE4D', 'SPDYA', 'TMEM215', 'ZFAND3']
      answer: Vincristine-induced neurotoxicity has several potential pharmacogenomic biomarkers, but the evidence for each varies widely. The ABCB1 gene variants rs1045642 and rs2032582 show moderate confidence levels in predicting toxicity risk, with conflicting reports from different studies regarding their predictive value. ABCC2 (rs11190298) shows nominal associations with lower odds of developing VIPN but lacks significance after Bonferroni correction. CEP72 also has mixed evidence for its role as a predictor of neurotoxicity, with some studies supporting and others refuting the association. The biolo
(g) macro recall (mean over questions of the share of gold items named), paired bootstrap
    full 0.28 vs norounds 0.16: diff +0.12 [-0.03, +0.27] p=0.113
    full 0.28 vs plainrag 0.06: diff +0.22 [+0.09, +0.37] p=0.000
    norounds 0.16 vs plainrag 0.06: diff +0.10 [+0.01, +0.21] p=0.036
    item recall norounds - plainrag: [+0.02, +0.30] p=0.027
    questions with a named item: {'full': 10, 'norounds': 8, 'plainrag': 2, 'tables2022': 0, 'llmonly': 0}
```
