"""The questions of a hold-out run with the date of the tables in the question
(docs/HOLDOUT_PLAN.md 13.5: PaperQA2 with the date in its question).

    python extbase/make_date_questions.py results/holdout/v6_dev 2019-12-31
        -> results/holdout/v6_dev/questions_date.jsonl

Our system has the date of the tables as a setting (AMG_PUBMED_AFTER, and AMG_CANDIDATE_AFTER
when the list uses the date condition). PaperQA2 gets the same fact as a sentence after the
question; everything else of the question file is unchanged. Use with
EXT_STAGE=paperqa_equal EQ_QUESTIONS=questions_date.jsonl EQ_SUFFIX=_date.
"""
import json
import os
import sys

SENTENCE = (" The curated pharmacogenomic tables hold the associations that were published up to {cut}."
            " Give particular attention to genes that studies published after {cut} report for this drug"
            " and this outcome.")


def main():
    folder, cut = sys.argv[1], sys.argv[2]
    src, out = os.path.join(folder, "questions.jsonl"), os.path.join(folder, "questions_date.jsonl")
    rows = [json.loads(l) for l in open(src, encoding="utf-8") if l.strip()]
    with open(out, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(dict(r, question=r["question"].rstrip() + SENTENCE.format(cut=cut),
                                    question_without_date=r["question"]), ensure_ascii=False) + "\n")
    print(f"[date questions] {len(rows)} questions -> {out}")


if __name__ == "__main__":
    main()
