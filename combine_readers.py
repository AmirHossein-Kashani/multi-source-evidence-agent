"""Two independent readers and levels of agreement (docs/IDEAS_FROM_LITERATURE.md, candidate C2).

    python combine_readers.py --ours results/holdout/v7_2016/disc.jsonl \
        --second results/holdout/v7_2016/paperqa_eq_disc_date.jsonl \
        --out results/holdout/v8_agree_2016/tiered.jsonl [--mode tiered|agree] [--k 20]

The first reader is our pipeline (reading records, ledger, candidate list). The second reader
is an independent reading of the same publications, here the answer of PaperQA2's fixed
pipeline. The two make different errors, so a gene that both name is more often right.

  level 1   genes of our list that the answer of the second reader names too
  level 2   the other genes of our list
  (a gene that only the second reader names is not listed)

--mode tiered (default): level 1 first, then level 2, each in the order of our list.
--mode agree:            level 1 only.

No model call and no table: a gene of our list counts as named by the second reader when its
symbol stands as a whole token in the text of that answer (candidate_rule.gene_pattern), so
no vocabulary of the scorer and no later table enters the list. The text of our model stays as
it was stored; only the sentence with the list is written again, as in replay_answer_step.py.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import candidate_rule                                   # noqa: E402

FALLBACK = "Unable to generate a reliable answer for this question."
SENTENCE_1 = (" Candidate genes that the curated tables do not hold for this drug and that two "
              "independent readings of the publications name (they need verification): ")
SENTENCE_2 = " Candidate genes that one reading names: "


def second_text(row: dict) -> str:
    parts = [str(row.get("generated_answer") or "")]
    for key in ("risk_genes", "candidate_genes"):
        parts += [str(g) for g in row.get(key) or []]
    return " ".join(parts).upper().replace("∗", "*")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ours", required=True)
    ap.add_argument("--second", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode", choices=["tiered", "agree"], default="tiered")
    ap.add_argument("--k", type=int, default=0, help="cut the list to K genes (0 = no cut)")
    args = ap.parse_args()

    second = {}
    for line in open(args.second, encoding="utf-8"):
        if line.strip():
            r = json.loads(line)
            second[r["id"]] = r
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    n = n1 = n2 = missing = 0
    with open(args.out, "w", encoding="utf-8") as f:
        for line in open(args.ours, encoding="utf-8"):
            if not line.strip():
                continue
            r = json.loads(line)
            ours = [str(g) for g in r.get("candidate_genes") or []]
            other = second.get(r["id"])
            missing += other is None
            text2 = second_text(other) if other else ""
            lvl1 = [g for g in ours if candidate_rule.gene_pattern(g).search(text2)]
            lvl2 = [g for g in ours if g not in lvl1]
            top = lvl1 + (lvl2 if args.mode == "tiered" else [])
            if args.k > 0:
                top = top[:args.k]
            text = r.get("answer_model", r.get("generated_answer", "")) or ""
            answer = text
            if top and text.strip() and text != FALLBACK:
                a = [g for g in top if g in lvl1]
                b = [g for g in top if g not in lvl1]
                answer = text.rstrip()
                if a:
                    answer += SENTENCE_1 + ", ".join(a) + "."
                if b:
                    answer += SENTENCE_2 + ", ".join(b) + "."
            n += 1
            n1 += len(lvl1)
            n2 += len(lvl2)
            f.write(json.dumps(dict(
                r, candidate_genes=top, generated_answer=answer, answer_model=text,
                agreement_trace={"mode": args.mode, "level1": lvl1, "level2": lvl2,
                                 "second": os.path.relpath(os.path.abspath(args.second), HERE)},
                combined_from=os.path.relpath(os.path.abspath(args.ours), HERE)),
                ensure_ascii=False) + "\n")
    print(f"[combine] {n} questions | level 1: {n1} genes | level 2: {n2} genes | mode {args.mode}"
          + (f" | no answer of the second reader for {missing} questions" if missing else "")
          + f" | -> {args.out}")


if __name__ == "__main__":
    main()
