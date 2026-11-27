## Stance of the reading step against the ClinPGx annotation of the same publication

| system | view | data points (positive / negative) | gene extracted | agreement among extracted | 95% interval | "always positive" | negative recorded as refuted (recall) | 95% interval | negative recorded as supported | refuted records that ClinPGx calls negative (precision) | 95% interval | positive recorded as refuted |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| iter | all | 387 (230 / 157) | 244/387 (63%) | 175/185 (95%) | [0.91, 0.97] | 71% | 47/157 (30%) | [0.15, 0.49] | 6/157 (4%) | 47/51 (92%) | [0.80, 0.98] | 4/230 (2%) |
| iter | toxicity | 257 (154 / 103) | 163/257 (63%) | 122/126 (97%) | [0.93, 0.99] | 66% | 40/103 (39%) | [0.19, 0.61] | 3/103 (3%) | 40/41 (98%) | [0.90, 1.00] | 1/154 (1%) |
| iter | same reaction | 124 (69 / 55) | 81/124 (65%) | 64/65 (98%) | [0.94, 1.00] | 62% | 24/55 (44%) | [0.21, 0.69] | 1/55 (2%) | 24/24 (100%) | [1.00, 1.00] | 0/69 (0%) |
| single | all | 310 (193 / 117) | 191/310 (62%) | 136/145 (94%) | [0.89, 0.97] | 76% | 29/117 (25%) | [0.14, 0.41] | 6/117 (5%) | 29/32 (91%) | [0.73, 1.00] | 3/193 (2%) |
| single | toxicity | 234 (135 / 99) | 131/234 (56%) | 91/94 (97%) | [0.92, 1.00] | 68% | 27/99 (27%) | [0.13, 0.47] | 3/99 (3%) | 27/27 (100%) | [1.00, 1.00] | 0/135 (0%) |
| single | same reaction | 126 (75 / 51) | 88/126 (70%) | 66/67 (99%) | [0.94, 1.00] | 64% | 23/51 (45%) | [0.23, 0.67] | 1/51 (2%) | 23/23 (100%) | [1.00, 1.00] | 0/75 (0%) |

"Extracted" counts a gene that the digest lists on either side; a gene listed on both sides is left out of the agreement. "Always positive" is the agreement of a reader that calls every extracted gene supported.
