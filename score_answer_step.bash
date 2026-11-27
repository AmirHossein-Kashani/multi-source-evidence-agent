#!/bin/bash
# Replay of the answer step on the stored hold-out runs, and its scores (docs/HOLDOUT_PLAN.md 12).
#
#   module load StdEnv/2023 python/3.11.5 arrow/17.0.0 && source .venv/bin/activate
#   bash score_answer_step.bash dev|test <out folder> [<outcome_match.json>]
#
# Login node: no model call (the judgements of the model, when given, come from the file that
# the job stage `outcomematch` wrote). Sources: v4_<slice> (second reader) -> iter, single;
# v2_<slice> (first reader) -> iter_reader1, single_reader1. Written to <out folder>:
# the four replayed result files with their settings, scores.md (new rule against the first
# rule; new rule against PaperQA2 on the publications of the run) and equal_list.md (equal list
# length against PaperQA2). The development slice has PaperQA2 answers for the v2 runs only.
set -eu
SLICE="${1:?dev or test}"; O="${2:?output folder}"; JUDGED="${3:-}"
H=results/holdout
case "$SLICE" in
  dev)  D=dataset/ADR_DataSet_2019
        KB="--questions $D/holdout_questions.jsonl --old-clinvar $D/clinicalVariants.tsv --old-rel $D/relationships.tsv"
        RKB="--kb-clinvar $D/clinicalVariants.tsv --kb-rel $D/relationships.tsv" ;;
  test) KB=""; RKB="" ;;
  *) echo "unknown slice $SLICE"; exit 1 ;;
esac
PAIRS="iter:v4_$SLICE/iter:second single:v4_$SLICE/single:second iter_reader1:v2_$SLICE/iter:first single_reader1:v2_$SLICE/single:first"
mkdir -p "$O"
for pair in $PAIRS; do
  IFS=: read -r name src label <<< "$pair"
  python replay_answer_step.py --results "$H/$src.jsonl" --out "$O/$name.jsonl" $RKB --fetch \
    ${JUDGED:+--judged "$JUDGED"} 2>&1 | grep "^\[replay\]"
done
MATCH="words"; [ -z "$JUDGED" ] || MATCH="model ($JUDGED)"
{
  echo "# Answer step, second candidate rule: $SLICE slice (docs/HOLDOUT_PLAN.md section 12)"; echo
  echo "Replay on stored runs (replay_answer_step.py), outcome match: $MATCH."
  echo "\`*_new\` = AMG_CANDIDATE_RULE=question, \`*_old\` = the stored answer (the K most confident candidates)."
  for pair in $PAIRS; do
    IFS=: read -r name src label <<< "$pair"; c=${name%%_*}; run=${src%%/*}
    echo; echo "## \`$c\`, $label reader ($run): new rule against the first rule"; echo
    python eval_temporal_holdout.py ${c}_new="$O/$name.jsonl" ${c}_old="$H/$src.jsonl" $KB --ci 5000 --ci-ref ${c}_old
    if [ -f "$H/$run/paperqa_eq_$c.jsonl" ]; then
      echo; echo "## \`$c\`, $label reader ($run): new rule against PaperQA2 on the publications of the run"; echo
      python eval_temporal_holdout.py ${c}_new="$O/$name.jsonl" paperqa_eq_$c="$H/$run/paperqa_eq_$c.jsonl" \
        paperqa_ret_$c="$H/$run/paperqa_ret_$c.jsonl" $KB --ci 5000 --ci-ref ${c}_new
    fi
  done
} > "$O/scores.md" 2>/dev/null
{
  echo "# Equal list length against PaperQA2, $SLICE slice (docs/HOLDOUT_PLAN.md section 12); outcome match: $MATCH"
  for pair in $PAIRS; do
    IFS=: read -r name src label <<< "$pair"; c=${name%%_*}; run=${src%%/*}
    [ -f "$H/$run/paperqa_eq_$c.jsonl" ] || continue
    for s in eq ret; do
      echo; echo "## \`$c\`, $label reader ($run), PaperQA2 on the $s corpus: new rule (answer order), then the m most confident new ledger genes of the stored run"
      python eval_ledger_ranking.py ${c}_new="$O/$name.jsonl" --paperqa "$H/$run/paperqa_${s}_$c.jsonl" --answer-order --ci 5000 $KB 2>/dev/null | sed -n '/### R4/,$p'
      python eval_ledger_ranking.py ${c}_old="$H/$src.jsonl" --paperqa "$H/$run/paperqa_${s}_$c.jsonl" --ci 5000 $KB 2>/dev/null | sed -n '/### R4/,$p' | grep "^| ${c}_old" || true
    done
  done
} > "$O/equal_list.md"
echo "scores: $O/scores.md  $O/equal_list.md"
grep -E "^## |main measure|confirmed share" "$O/scores.md" | cut -c1-200
