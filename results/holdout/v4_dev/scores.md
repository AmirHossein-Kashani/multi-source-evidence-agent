## Temporal hold-out: 22 questions, 45 gold items (cut-off 2019-12-31)

| system | questions | items named | in fields | in ledger | ledger candidate | questions with a named item | gold paper retrieved | gold paper read | genes/answer | beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | 22 | 16/45 (36%) | 16/45 (36%) | 19/45 (42%) | 18/45 (40%) | 10/22 | 21/45 (47%) | 21/45 (47%) | 8.9 | 127 | 33 (26%) |
| single | 22 | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 9/45 (20%) | 8/22 | 15/45 (33%) | 10/45 (22%) | 8.6 | 124 | 21 (17%) |
| iter_v1reader_3rounds | 22 | 15/45 (33%) | 15/45 (33%) | 16/45 (36%) | 15/45 (33%) | 9/22 | 20/45 (44%) | 20/45 (44%) | 8.1 | 110 | 36 (33%) |
| single_v1reader_3rounds | 22 | 10/45 (22%) | 10/45 (22%) | 13/45 (29%) | 12/45 (27%) | 9/22 | 19/45 (42%) | 16/45 (36%) | 8.2 | 111 | 36 (32%) |

## Item recall (named), cluster bootstrap over questions, B=5000; paired difference to `iter`

| system | recall | 95% interval | difference to reference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|
| iter | 0.36 | [0.15, 0.64] | (reference) | | |
| single | 0.20 | [0.08, 0.41] | -0.16 | [-0.41, +0.05] | 0.190 |
| iter_v1reader_3rounds | 0.33 | [0.14, 0.60] | -0.02 | [-0.14, +0.11] | 0.796 |
| single_v1reader_3rounds | 0.22 | [0.09, 0.42] | -0.13 | [-0.37, +0.06] | 0.249 |

## Paired differences to `iter` (cluster bootstrap over questions, B=5000)

| system | measure | system | reference | difference | 95% interval | p (two-sided) |
|---|---|---|---|---|---|---|
| single | named, item recall (main measure) | 0.20 | 0.36 | -0.16 | [-0.39, +0.05] | 0.193 |
| single | named, per-question recall | 0.34 | 0.41 | -0.07 | [-0.27, +0.14] | 0.603 |
| single | in ledger, item recall | 0.20 | 0.42 | -0.22 | [-0.49, +0.00] | 0.068 |
| single | ledger candidate, item recall | 0.20 | 0.40 | -0.20 | [-0.46, +0.01] | 0.088 |
| single | gold paper retrieved | 0.33 | 0.47 | -0.13 | [-0.35, +0.03] | 0.201 |
| iter_v1reader_3rounds | named, item recall (main measure) | 0.33 | 0.36 | -0.02 | [-0.14, +0.11] | 0.839 |
| iter_v1reader_3rounds | named, per-question recall | 0.38 | 0.41 | -0.03 | [-0.17, +0.10] | 0.701 |
| iter_v1reader_3rounds | in ledger, item recall | 0.36 | 0.42 | -0.07 | [-0.18, +0.03] | 0.234 |
| iter_v1reader_3rounds | ledger candidate, item recall | 0.33 | 0.40 | -0.07 | [-0.16, +0.00] | 0.082 |
| iter_v1reader_3rounds | gold paper retrieved | 0.44 | 0.47 | -0.02 | [-0.09, +0.00] | 0.708 |
| single_v1reader_3rounds | named, item recall (main measure) | 0.22 | 0.36 | -0.13 | [-0.37, +0.06] | 0.256 |
| single_v1reader_3rounds | named, per-question recall | 0.33 | 0.41 | -0.08 | [-0.27, +0.10] | 0.390 |
| single_v1reader_3rounds | in ledger, item recall | 0.29 | 0.42 | -0.13 | [-0.37, +0.09] | 0.270 |
| single_v1reader_3rounds | ledger candidate, item recall | 0.27 | 0.40 | -0.13 | [-0.38, +0.09] | 0.270 |
| single_v1reader_3rounds | gold paper retrieved | 0.42 | 0.47 | -0.04 | [-0.29, +0.21] | 0.806 |

## Cost per question (mean; min-max)

| system | questions | publications read | reading calls | search queries issued | distinct search queries | read publications from the new lane |
|---|---|---|---|---|---|---|
| iter | 22 | 32.8 (14-36) | 181.3 (58-253) | 32.0 (31-32) | 26.2 (23-30) | 61% |
| single | 22 | 32.8 (14-36) | 184.9 (75-252) | 33.6 (27-44) | 25.7 (22-30) | 66% |
| iter_v1reader_3rounds | 22 | 42.3 (17-48) | 217.3 (50-331) | 37.5 (32-38) | 30.8 (19-34) | 59% |
| single_v1reader_3rounds | 22 | 42.3 (17-48) | 226.9 (89-318) | 37.0 (25-45) | 30.3 (19-34) | 65% |

`single` minus `iter`, per question (22 questions): publications +0.0 (equal in 22), distinct queries -0.5 (equal in 14), reading calls +3.5 (total 4067 against 3989)

## Correct genes in the ledger against publications read (ledger; ledger candidates in brackets)

| publications read (up to) | iter | single | iter_v1reader_3rounds | single_v1reader_3rounds |
|---|---|---|---|---|
| 12 | 9 (9) | 7 (7) | 5 (5) | 8 (7) |
| 24 | 15 (13) | 7 (7) | 13 (13) | 9 (8) |
| 36 | 19 (18) | 9 (9) | 15 (15) | 13 (12) |
| 48 | 19 (18) | 9 (9) | 16 (15) | 13 (12) |

Gold items: 45. A question that read fewer publications keeps its last state in the later rows.

## `iter` by step (state after the step; a stopped question keeps its last state)

| step | questions that reached it | publications read (mean) | queries (mean) | correct genes in ledger | as ledger candidates |
|---|---|---|---|---|---|
| base | 22 | 12.0 | 20.0 | 9 | 9 |
| round1 | 22 | 23.3 | 26.0 | 15 | 13 |
| round2 | 22 | 32.8 | 32.0 | 19 | 18 |

## `iter_v1reader_3rounds` by step (state after the step; a stopped question keeps its last state)

| step | questions that reached it | publications read (mean) | queries (mean) | correct genes in ledger | as ledger candidates |
|---|---|---|---|---|---|
| base | 22 | 12.0 | 20.0 | 5 | 5 |
| round1 | 22 | 23.6 | 26.0 | 13 | 13 |
| round2 | 22 | 34.1 | 32.0 | 15 | 15 |
| round3 | 20 | 42.3 | 37.5 | 16 | 15 |

## Source of the publications that support a found gold gene (ledger)

| system | gold genes in ledger | first pass only | targeted rounds only | both | round provenance of the supporting papers |
|---|---|---|---|---|---|
| iter | 19 | 7 | 9 | 3 | followup 2, hypothesised 2, path:A 9 |
| single | 9 | 9 | 0 | 0 | - |
| iter_v1reader_3rounds | 16 | 2 | 8 | 6 | followup 5, hypothesised 3, path:A 8 |
| single_v1reader_3rounds | 13 | 13 | 0 | 0 | - |

## Fixed candidate rule for other K (model text + risk_genes + K most confident ledger candidates)

| system | K | items named | questions with a named item | genes beyond old tables | confirmed by 2026 tables |
|---|---|---|---|---|---|
| iter | 5 | 15/45 (33%) | 10 | 97 | 28 (29%) |
| iter | 10 | 16/45 (36%) | 10 | 127 | 33 (26%) |
| iter | 15 | 17/45 (38%) | 11 | 142 | 39 (27%) |
| iter | 20 | 17/45 (38%) | 11 | 149 | 41 (28%) |
| single | 5 | 9/45 (20%) | 8 | 92 | 21 (23%) |
| single | 10 | 9/45 (20%) | 8 | 124 | 21 (17%) |
| single | 15 | 9/45 (20%) | 8 | 143 | 24 (17%) |
| single | 20 | 9/45 (20%) | 8 | 154 | 25 (16%) |
| iter_v1reader_3rounds | 5 | 13/45 (29%) | 9 | 86 | 29 (34%) |
| iter_v1reader_3rounds | 10 | 15/45 (33%) | 9 | 110 | 36 (33%) |
| iter_v1reader_3rounds | 15 | 15/45 (33%) | 9 | 120 | 41 (34%) |
| iter_v1reader_3rounds | 20 | 15/45 (33%) | 9 | 120 | 41 (34%) |
| single_v1reader_3rounds | 5 | 6/45 (13%) | 6 | 82 | 21 (26%) |
| single_v1reader_3rounds | 10 | 10/45 (22%) | 9 | 111 | 36 (32%) |
| single_v1reader_3rounds | 15 | 12/45 (27%) | 9 | 126 | 43 (34%) |
| single_v1reader_3rounds | 20 | 12/45 (27%) | 9 | 133 | 49 (37%) |

## Per item (N = named, F = in fields, L = in ledger, C = ledger candidate, r = gold paper retrieved, R = gold paper read)

| drug | adverse reaction | gold | iter | single | iter_v1reader_3rounds | single_v1reader_3rounds |
|---|---|---|---|---|---|---|
| allopurinol | severe cutaneous adverse reactions | PSORS1C2 | - | - | - | - |
| aspirin | peptic ulcer disease | EYA1 | - | NFLCrR | L | NFLCrR |
| clozapine | leukopenia | TRAC | NFLCrR | - | NFLCrR | NFLCrR |
| clozapine | neutropenia | TRAT1 | LCrR | r | NFLCrR | LCrR |
| clozapine | neutropenia | ELAVL2 | LCrR | r | NFLCrR | NFLCrR |
| cyclophosphamide | graft vs host disease | GSTT1 | - | - | - | - |
| dexmedetomidine | heart rate | GABRA2 | NFLCrR | NFLCrR | NFLCrR | NFLCrR |
| digoxin | shortened qt interval | NOS1AP | NFLCrR | NFLCrR | - | r |
| efavirenz | hypersensitivity | HLA-C | NFLCrR | NFLCrR | NFLCrR | NFLCrR |
| enalapril | cough | PCGF3 | NFLCrR | NFLCrR | NFLCrR | NFLCrR |
| enalapril | cough | PNPT1 | NFLCrR | NFLCrR | NFLCrR | NFLCrR |
| ethanol | alcohol abuse | CADM2 | - | - | - | - |
| ethanol | alcohol abuse | DPP6 | - | - | - | - |
| ethanol | alcohol abuse | MED19/TMX2 | - | - | - | - |
| ethanol | alcohol abuse | SLC39A8 | - | - | - | - |
| ethanol | alcohol abuse | THSD7B | - | - | - | - |
| ethanol | alcohol abuse | PDE4B | - | - | - | - |
| ethanol | alcohol abuse | GCKR | - | - | - | - |
| ethanol | alcohol abuse | FUT2 | - | - | - | - |
| ethanol | alcohol abuse | SLC4A8 | - | - | - | - |
| ethanol | alcohol abuse | ARID4A | - | - | - | - |
| ethanol | alcohol abuse | TNRC6A | - | - | - | - |
| infliximab | liver injury | HLA-DQB1 | NFLCrR | - | rR | - |
| infliximab | liver injury | HLA-DPB1 | NFLCrR | - | NFLCrR | - |
| infliximab | liver injury | HLA-B | NFLCrR | - | NFLCrR | - |
| infliximab | liver injury | HLA-C | NFLCrR | - | NFLCrR | - |
| isoniazid | liver injury | HLA-B | NFLCrR | - | NFLCrR | L |
| isoniazid | liver injury | ASTN2 | LrR | - | rR | - |
| mercaptopurine | hepatotoxicity | COMT | - | NFLC | - | - |
| mercaptopurine | infectious disease | SLC22A1 | - | - | - | - |
| mercaptopurine | leukopenia | CYP2A7 | - | - | - | - |
| methadone | pruritus | NECTIN4 | - | - | - | - |
| pegaspargase | hypersensitivity | HLA-DQA1 | NFLCrR | r | NFLCrR | r |
| pegaspargase | hypersensitivity | HLA-DQB1 | NFLCrR | r | NFLCrR | r |
| pegaspargase | hypersensitivity | HLA-DRB1 | NFLCrR | r | NFLCrR | NFLCrR |
| sorafenib | dermatologic toxicity | MAP2K6 | rR | rR | rR | rR |
| sorafenib | diarrhea | WWOX | - | - | - | rR |
| sorafenib | diarrhea | MAP2K6 | - | - | - | rR |
| sorafenib | diarrhea | CDH13 | - | - | - | rR |
| sorafenib | hypertension | PRKCE | rR | rR | rR | rR |
| sorafenib | hypertension | ADAMTS18 | NFLCrR | NFLCrR | rR | rR |
| tamoxifen | dizziness | SLCO1A2 | NFLCrR | NFLCrR | NFLCrR | NFLCrR |
| vincristine | peripheral neuropathy | NDRG1 | - | - | - | LC |
| vincristine | peripheral neuropathy | GARS1 | - | - | - | - |
| vincristine | peripheral neuropathy | FGD4 | - | - | - | NFLC |
