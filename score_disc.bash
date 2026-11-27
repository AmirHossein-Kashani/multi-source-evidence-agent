#!/bin/bash
# Scores of a run of condition `disc` (docs/HOLDOUT_PLAN.md section 13).
#
#   module load StdEnv/2023 python/3.11.5 arrow/17.0.0 && source .venv/bin/activate
#   bash score_disc.bash <slice folder> <last day of the tables> <run folder> [name=<other result file> ...]
#   bash score_disc.bash dataset/ADR_DataSet_2019 2019-12-31 results/holdout/v6_dev single=results/holdout/v4_dev/single.jsonl
#
# Login node, no model call: the list conditions are applied to the stored run by replay
# (replay_answer_step.py --judged trace). Written to <run folder>:
#   disc_plain.jsonl                                           the run with no list condition
#   disc_after.jsonl, disc_main.jsonl, disc_after_main.jsonl   the run with the date condition,
#                                                              the main-finding condition, both
#   disc_lead.jsonl, disc_after_lead.jsonl                     the leading-finding condition
#                                                              (LEAD=3), alone and with the date
#   disc_after_lead_k<K2>.jsonl                                the same at a second list length
#                                                              (K2=<n>; K=<n> sets the list length
#                                                              of all other replays, default 10)
#   scores.md      every variant and every other result file against `disc` (the run as it was made;
#                  REF=<row name> takes another row as the reference of the paired differences)
#   funnel.md      where the gold items are found and lost (eval_discovery.py)
#   equal_list.md  equal list length against PaperQA2 (eval_ledger_ranking.py --answer-order), when
#                  the run folder holds PaperQA2 results on the publications of the run
# PaperQA2 results of the run folder (paperqa_eq_disc.jsonl, paperqa_ret_disc.jsonl and the files
# with the date in the question, paperqa_*_disc_date.jsonl) are added to the tables by themselves.
set -eu
D="${1:?slice folder}"; CUT="${2:?last day of the tables}"; O="${3:?run folder}"; shift 3
LEAD="${LEAD:-3}"          # N of the leading-finding condition (plan 13.6)
REF="${REF:-disc}"         # reference of the paired differences in scores.md (a row name, e.g. disc_after_lead)
K="${K:-10}"               # list length of the replays (the run's own K is in disc.settings.env)
K2="${K2:-}"               # a second list length: disc_after_lead_k<K2> is added (plan 13.7)
KB="--questions $D/holdout_questions.jsonl --old-clinvar $D/clinicalVariants.tsv --old-rel $D/relationships.tsv"
RKB="--kb-clinvar $D/clinicalVariants.tsv --kb-rel $D/relationships.tsv"
R="--results $O/disc.jsonl $RKB --fetch --judged trace --k $K"
replay() { local out="$1"; shift; python replay_answer_step.py $R --out "$O/$out.jsonl" "$@" 2>&1 | grep "^\[replay\] [0-9]"; }
replay disc_plain
replay disc_after --after "$CUT"
replay disc_main --main
replay disc_after_main --after "$CUT" --main
replay disc_lead --lead "$LEAD"
replay disc_after_lead --after "$CUT" --lead "$LEAD"
VARIANTS="disc_plain disc_after disc_main disc_after_main disc_lead disc_after_lead"
if [ -n "$K2" ]; then
  python replay_answer_step.py --results "$O/disc.jsonl" $RKB --fetch --judged trace --k "$K2" --after "$CUT" --lead "$LEAD" \
    --out "$O/disc_after_lead_k$K2.jsonl" 2>&1 | grep "^\[replay\] [0-9]"
  VARIANTS="$VARIANTS disc_after_lead_k$K2"
fi
PQ=""
for f in "$O"/paperqa_eq_disc.jsonl "$O"/paperqa_ret_disc.jsonl "$O"/paperqa_eq_disc_date.jsonl "$O"/paperqa_ret_disc_date.jsonl; do
  [ -s "$f" ] && PQ="$PQ $(basename "${f%.jsonl}")=$f"
done
{
  echo "# Condition \`disc\`: $O (docs/HOLDOUT_PLAN.md section 13)"; echo
  echo "\`disc\` = the run as it was made (its settings: disc.settings.env). The \`disc_*\` rows are the same run with"
  echo "the list made again by replay: \`plain\` = no condition, \`after\` = the date condition ($CUT), \`main\` = the"
  echo "main-finding condition, \`lead\` = the leading-finding condition (main finding or one of the first $LEAD genes"
  echo "of a reading record). \`paperqa_eq_disc\` and \`paperqa_ret_disc\` = PaperQA2 on the publications that the run"
  echo "read and retrieved; \`_date\` = with the date of the tables in its question."; echo
  python eval_temporal_holdout.py disc="$O/disc.jsonl" $(for v in $VARIANTS; do echo "$v=$O/$v.jsonl"; done) \
    $PQ "$@" $KB --ci 5000 --ci-ref "$REF" --cost
} > "$O/scores.md" 2>/dev/null
{
  echo "# Where the gold items are found and lost: $O"; echo
  python eval_discovery.py disc="$O/disc.jsonl" disc_plain="$O/disc_plain.jsonl" disc_lead="$O/disc_lead.jsonl" "$@" \
    --questions "$D/holdout_questions.jsonl" --items
} > "$O/funnel.md" 2>/dev/null
if [ -n "$PQ" ]; then
  {
    echo "# Equal list length against PaperQA2: $O"; echo
    echo "The first m genes of our list against the m genes of PaperQA2, m = the number of genes that PaperQA2"
    echo "names for the question (eval_ledger_ranking.py --answer-order, R4)."
    for pq in $PQ; do
      for v in disc $VARIANTS; do
        echo; echo "## \`$v\` against \`${pq%%=*}\`"
        python eval_ledger_ranking.py "$v=$O/$v.jsonl" --paperqa "${pq#*=}" --answer-order --ci 5000 $KB 2>/dev/null | sed -n '/### R4/,$p'
      done
    done
  } > "$O/equal_list.md"
  echo "scores: $O/scores.md  $O/funnel.md  $O/equal_list.md"
else
  echo "scores: $O/scores.md  $O/funnel.md"
fi
sed -n '1,8p' "$O/funnel.md"
grep -E "main measure|confirmed share" "$O/scores.md" | cut -c1-220 | head -40
