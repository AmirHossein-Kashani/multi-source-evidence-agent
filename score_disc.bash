#!/bin/bash
# Scores of a run of condition `disc` (docs/HOLDOUT_PLAN.md section 13).
#
#   module load StdEnv/2023 python/3.11.5 arrow/17.0.0 && source .venv/bin/activate
#   bash score_disc.bash <slice folder> <last day of the tables> <run folder> [name=<other result file> ...]
#   bash score_disc.bash dataset/ADR_DataSet_2019 2019-12-31 results/holdout/v6_dev single=results/holdout/v4_dev/single.jsonl
#
# Login node, no model call: the list conditions are applied to the stored run by replay
# (replay_answer_step.py --judged trace). Written to <run folder>:
#   disc_after.jsonl, disc_main.jsonl, disc_after_main.jsonl   the run with the date condition,
#                                                              the main-finding condition, both
#   scores.md      every variant and every other result file against `disc`
#   funnel.md      where the gold items are found and lost (eval_discovery.py)
set -eu
D="${1:?slice folder}"; CUT="${2:?last day of the tables}"; O="${3:?run folder}"; shift 3
KB="--questions $D/holdout_questions.jsonl --old-clinvar $D/clinicalVariants.tsv --old-rel $D/relationships.tsv"
RKB="--kb-clinvar $D/clinicalVariants.tsv --kb-rel $D/relationships.tsv"
R="--results $O/disc.jsonl $RKB --fetch --judged trace"
python replay_answer_step.py $R --out "$O/disc_after.jsonl" --after "$CUT" 2>&1 | grep "^\[replay\]"
python replay_answer_step.py $R --out "$O/disc_main.jsonl" --main 2>&1 | grep "^\[replay\]"
python replay_answer_step.py $R --out "$O/disc_after_main.jsonl" --after "$CUT" --main 2>&1 | grep "^\[replay\]"
{
  echo "# Condition \`disc\`: $O (docs/HOLDOUT_PLAN.md section 13)"; echo
  echo "\`disc\` = the run as it was made; \`disc_after\`, \`disc_main\`, \`disc_after_main\` = the same run with"
  echo "the date condition ($CUT), the main-finding condition, or both, applied by replay."; echo
  python eval_temporal_holdout.py disc="$O/disc.jsonl" disc_after="$O/disc_after.jsonl" disc_main="$O/disc_main.jsonl" \
    disc_after_main="$O/disc_after_main.jsonl" "$@" $KB --ci 5000 --ci-ref disc --cost
} > "$O/scores.md" 2>/dev/null
{
  echo "# Where the gold items are found and lost: $O"; echo
  python eval_discovery.py disc="$O/disc.jsonl" disc_after_main="$O/disc_after_main.jsonl" "$@" --questions "$D/holdout_questions.jsonl" --items
} > "$O/funnel.md" 2>/dev/null
echo "scores: $O/scores.md  $O/funnel.md"
sed -n '1,14p' "$O/funnel.md"
grep -E "main measure|confirmed share" "$O/scores.md" | cut -c1-220 | head -30
