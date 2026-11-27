## Reading benchmark `dataset/reading_bench/test_not_inspected.jsonl`

397 of 397 pairs have a row from every reader; 314 publications, 845 points.

| reader | points (positive / negative) | right (R1) | positive as supported | negative as refuted | wrong direction | both sides | not listed (glued spelling) | agreement among listed |
|---|---|---|---|---|---|---|---|---|
| v1 | 845 (606 / 239) | 331 (39%) | 277/606 (46%) | 54/239 (23%) | 28 | 112 | 374 (41) | 331/359 (92%) |
| v2 | 845 (606 / 239) | 560 (66%) | 481/606 (79%) | 79/239 (33%) | 73 | 0 | 212 (0) | 560/633 (88%) |

| reader | pairs with a digest | of them full text | reading calls | table parts read | genes listed per pair | listed genes that ClinPGx annotates in the publication | refuted genes listed per pair |
|---|---|---|---|---|---|---|---|
| v1 | 325/397 | 145 | 1807 | 0 | 2.8 | 503/1124 (45%) | 1.4 |
| v2 | 391/397 | 157 | 2053 | 473 | 3.2 | 669/1264 (53%) | 1.0 |

### Difference to `v1` (paired cluster bootstrap over publications, B = 5000)

| reader | measure | reader | reference | difference | 95% interval | p |
|---|---|---|---|---|---|---|
| v2 | right | 0.663 | 0.392 | +0.271 | [+0.219, +0.325] | 0.000 |
| v2 | positive as supported | 0.794 | 0.457 | +0.337 | [+0.280, +0.397] | 0.000 |
| v2 | negative as refuted | 0.331 | 0.226 | +0.105 | [+0.017, +0.199] | 0.020 |
| v2 | agreement among listed | 0.885 | 0.922 | -0.037 | [-0.079, +0.005] | 0.091 |
