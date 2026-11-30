#!/bin/bash
# Benchmarks and baselines (docs/PLAN.md section 6, extended): one GPU job per stage.
#
#   sbatch --export=ALL,BENCH_STAGE=pgxcorpus  --time=02:00:00 run_bench_alliance.bash
#       digest-chain extraction on PGxCorpus (874 sentences) + dictionary baseline + scores
#   sbatch --export=ALL,BENCH_STAGE=masked     --time=04:30:00 run_bench_alliance.bash
#       masked-association recovery (E1): LLM-only, phase 13 and phase 15 on the masked
#       tables written by make_masked_recovery.py
#   sbatch --export=ALL,BENCH_STAGE=pgxqa15    --time=06:00:00 run_bench_alliance.bash
#       PGxQA subsets with the phase-15 configuration (lighter budget: 1 round, 4 queries,
#       4 new papers per round)
#   sbatch --export=ALL,BENCH_STAGE=pgxqa_base --time=04:00:00 run_bench_alliance.bash
#       PGxQA subsets with baseline A (no retrieval) and baseline B (original AMG-RAG:
#       PubMed + Wikipedia through the graph)
#   sbatch --export=ALL,BENCH_STAGE=pgxqa_ablate --gres=gpu:h100:1 --time=01:00:00 run_bench_alliance.bash
#       the ablation ladder below phase 15 on the same items: the ClinPGx tables alone
#       (phase-3 setup), the tables plus the base PubMed retrieval with raw article text
#       (no digest, ledger or cards), and phase 13 (digest + ledger + cards, no discovery
#       loop) at the phase-15 run's total budget (8 queries, 8 papers). ~5 h on a MIG slice;
#       run as a chain of 1-hour full-GPU jobs (--dependency=afterany:<previous>), every
#       condition resumes.
#   sbatch --export=ALL,BENCH_STAGE=holdout,OLLAMA_NUM_PARALLEL=3,OLLAMA_CONTEXT_LENGTH=32768 \
#          --gres=gpu:h100:1 --time=06:00:00 run_bench_alliance.bash
#       temporal hold-out (make_temporal_holdout.py): the tables cut back to 2022-12-31 and
#       questions about associations ClinPGx curated from later papers. Five conditions on the
#       old tables: LLM-only, tables only, plain RAG, the no-rounds pipeline and the full
#       pipeline, the last two at the same reading limit (36 publications per question).
#       Budgets are larger than in the other stages (4 results per query, 8 publications per
#       retrieval stage handed to the reading stage). Three runner processes share one server
#       (hence the parallel slots and the full GPU) and one NCBI allowance (1 request/s each).
#       Every condition resumes: resubmit the same command if the time limit is hit.
#   sbatch --export=ALL,BENCH_STAGE=holdout2,H2_SET=dev,H2_OUT=results/holdout/v2_dev,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768 \
#          --gres=gpu:h100:1 --time=03:00:00 run_bench_alliance.bash
#       second hold-out design (docs/HOLDOUT_PLAN.md; switches are described at the stage):
#       iterative pipeline, single pass at the iterative run's per-question budget, plain RAG,
#       (H2_CONDS adds iter_nodate: iterative without the date lane). Three runner processes,
#       each on its own part of the questions, with parallel reading calls.
#       The folder H2_OUT receives the results, the settings of every condition and the code
#       state of every job, so a run can be rebuilt later. Every condition resumes.
#
#   sbatch --export=ALL,BENCH_STAGE=readbench,RB_SET=dev,RB_OUT=results/holdout/reading_bench/dev,OLLAMA_NUM_PARALLEL=8,OLLAMA_CONTEXT_LENGTH=32768 \
#          --gres=gpu:h100:1 --time=01:30:00 run_bench_alliance.bash
#       the reading step alone on a reading benchmark (docs/HOLDOUT_PLAN.md section 11;
#       make_reading_bench.py): the readers of RB_READERS one after the other on the same
#       (question, publication) pairs. Scoring: eval_reading_bench.py. Every reader resumes.
#
#   sbatch --export=ALL,BENCH_STAGE=outcomematch,OM_OUT=results/holdout/v5_answer_dev/outcome_match.json,OM_FILES=results/holdout/v4_dev/iter.jsonl+results/holdout/v4_dev/single.jsonl,OLLAMA_NUM_PARALLEL=4 \
#          --time=00:20:00 --cpus-per-task=4 --mem=16G run_bench_alliance.bash
#       the one model step of the second candidate rule on stored runs (docs/HOLDOUT_PLAN.md
#       12.6; judge_outcome_match.py): for the supporting publications of the ledger
#       candidates, whether the study measured the outcome of the question. No search and no
#       reading; a MIG slice is enough (the stage sets a context of 4096 tokens per slot, so
#       four slots fit on it). replay_answer_step.py --judged reads the file.
#
# Every stage serves qwen2.5:14b locally on the MIG slice exactly as the phase scripts do.
# run_genmedgpt.py is resume-safe, so a stage that hits the time limit can be resubmitted.

#SBATCH --job-name=amg-bench
#SBATCH --account=def-ester_gpu
#SBATCH --gres=gpu:nvidia_h100_80gb_hbm3_2g.20gb:1
#SBATCH --time=04:00:00
#SBATCH --mem=32G
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mail-type=END
#SBATCH --mail-type=FAIL
#SBATCH --output=amg_bench_%j.out

set -u
STAGE="${BENCH_STAGE:?set BENCH_STAGE to pgxcorpus | masked | pgxqa15 | pgxqa_base | pgxqa_ablate | holdout | holdout2 | readbench | outcomematch}"

module load StdEnv/2023
module load python/3.11.5
module load arrow/17.0.0
cd "$SLURM_SUBMIT_DIR" || exit 1
source .venv/bin/activate

export AMG_MODELS_DIR="${AMG_MODELS_DIR:-$(dirname "$SLURM_SUBMIT_DIR")/AMG-RAG-models}"
export HF_HOME="$AMG_MODELS_DIR/hf_cache"
export HF_HUB_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

if [ "$STAGE" != "pgxcorpus" ] && [ "$STAGE" != "outcomematch" ]; then
  if ! curl -sf --max-time 20 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/einfo.fcgi" >/dev/null; then
    echo "INTERNET CHECK: NCBI NOT reachable -- stage $STAGE needs PubMed; aborting."; exit 1
  fi
  echo "INTERNET CHECK: NCBI reachable."
fi

export OLLAMA_PORT=$(( 11000 + (SLURM_JOB_ID % 4000) ))
export OLLAMA_HOME="$AMG_MODELS_DIR/ollama"
export OLLAMA_MODELS="$OLLAMA_HOME/models"
export OLLAMA_HOST="127.0.0.1:${OLLAMA_PORT}"
export OLLAMA_KEEP_ALIVE=-1
# The server gives every parallel slot the full context length. On a 20 GB slice four slots of
# 16384 tokens do not fit: five layers of the model go to the CPU and one call takes minutes
# (job 28777659). The judgement prompts are short, so that stage runs four slots of 4096.
[ "$STAGE" != "outcomematch" ] || export OLLAMA_CONTEXT_LENGTH="${OLLAMA_CONTEXT_LENGTH:-4096}"
export OLLAMA_CONTEXT_LENGTH="${OLLAMA_CONTEXT_LENGTH:-16384}"
export OLLAMA_NOPRUNE=1
export PATH="$SLURM_SUBMIT_DIR/bin:$PATH"
export LD_LIBRARY_PATH="$SLURM_SUBMIT_DIR/lib/ollama:${LD_LIBRARY_PATH:-}"
export LLM_MODEL="${LLM_MODEL:-qwen2.5:14b}"
command -v ollama >/dev/null || { echo "ERROR: ollama binary missing; run setup_ollama.bash first."; exit 1; }
ollama serve > "ollama_${SLURM_JOB_ID}.log" 2>&1 &
OLLAMA_PID=$!
trap 'kill $OLLAMA_PID 2>/dev/null || true' EXIT
for i in $(seq 1 90); do curl -sf "http://$OLLAMA_HOST/api/tags" >/dev/null && break; sleep 2; done
ollama run "$LLM_MODEL" "ready" >/dev/null 2>&1 || true
export LLM_BASE_URL="http://127.0.0.1:${OLLAMA_PORT}/v1"
export LLM_EXTRA_HEADERS=""
export UNPAYWALL_EMAIL="${UNPAYWALL_EMAIL:-}"
export AMG_MESH_ONLINE="${AMG_MESH_ONLINE:-1}"

# --- configuration blocks --------------------------------------------------------------
phase13_env() {
  export AMG_ANSWER_STYLE=adr AMG_USE_EXTERNAL=0 AMG_KB_SOURCE=pharmgkb+pubmed_combo
  export AMG_COMBO_MAX_QUERIES=4 AMG_OPEN_PER_PHRASE=2 AMG_PAPER_DIGEST=1 AMG_EVIDENCE_LEDGER=1
  export AMG_CONTRADICTION_LAYER=1 AMG_PUBMED_FULLTEXT=1 AMG_FULLTEXT_MAX_CHARS=3000
  export AMG_DIGEST_MAX_PAPERS=6 AMG_DIGEST_BATCH_CHARS=2400 AMG_DIGEST_MAX_BATCHES=6
  export AMG_PATH_DISCOVERY=0 AMG_SEARCH_ROUNDS=0 AMG_FOLLOWUP_SEARCH=0
}
phase15_env() {
  phase13_env
  export AMG_PATH_DISCOVERY=1 AMG_PATH_MAX_CANDIDATES=10 AMG_SEARCH_ROUNDS=2 AMG_QUERY_BUDGET=6 AMG_FOLLOWUP_SEARCH=1
}
phase15_lite_env() {
  phase15_env
  export AMG_SEARCH_ROUNDS=1 AMG_QUERY_BUDGET=4 AMG_DIGEST_MAX_PAPERS=4
}
baselineA_env() {   # no retrieval at all: the model's own knowledge through the graph
  unset AMG_KB_SOURCE AMG_KB_CLINVAR AMG_KB_REL
  export AMG_ANSWER_STYLE=adr AMG_USE_EXTERNAL=0 AMG_PAPER_DIGEST=0 AMG_EVIDENCE_LEDGER=0
  export AMG_CONTRADICTION_LAYER=0 AMG_PATH_DISCOVERY=0 AMG_SEARCH_ROUNDS=0 AMG_FOLLOWUP_SEARCH=0 AMG_PUBMED_FULLTEXT=0
}
baselineB_env() {   # the original AMG-RAG retrieval: PubMed + Wikipedia through the graph
  baselineA_env
  export AMG_USE_EXTERNAL=1
}
clinpgx_only_env() {   # the curated tables alone through the graph (phase-3 setup): no PubMed, no ledger
  baselineA_env
  export AMG_KB_SOURCE=pharmgkb
}
plain_rag_env() {      # tables + the phase-13 PubMed retrieval, raw article text in the prompt: no digest, ledger or cards
  phase13_env
  export AMG_PAPER_DIGEST=0 AMG_EVIDENCE_LEDGER=0 AMG_CONTRADICTION_LAYER=0
}
reader_env() {     # reader_env <v1|tables|prompt|v2>: the reading step (docs/HOLDOUT_PLAN.md section 11)
  case "$1" in
    v1)     ;;                                              # the reading step of the runs up to 2026-11-21
    tables) export AMG_DIGEST_TABLES=1 ;;                   # v1 + the tables of a PMC article
    prompt) export AMG_DIGEST_PROMPT=v2 ;;                  # one finding per gene, no tables
    v2)     export AMG_DIGEST_TABLES=1 AMG_DIGEST_PROMPT=v2 ;;
    *) echo "unknown reader $1"; exit 1 ;;
  esac
  [ -z "${RB_TABLE_PARTS:-}" ] || export AMG_DIGEST_TABLE_PARTS="$RB_TABLE_PARTS"
}
code_state() {     # code_state <folder>: the code that this job runs (commit, changes, untracked code files)
  mkdir -p "$1"
  git rev-parse HEAD > "$1/commit.txt" 2>/dev/null
  git status --short > "$1/status.txt" 2>/dev/null
  git diff HEAD -- . ':(exclude)dataset' ':(exclude)results' > "$1/tracked_changes.patch" 2>/dev/null
  git ls-files --others --exclude-standard -- '*.py' '*.bash' 'docs/*.md' 'tests/*.py' \
    | tar czf "$1/untracked_code.tgz" -T - 2>/dev/null
}
run_set() {   # run_set <input.jsonl> <output.jsonl>
  export GENMED_INPUT="$1" GENMED_OUTPUT="$2" GENMED_OFFSET=0
  export GENMED_N="$(wc -l < "$1")"
  echo "=== $(date '+%H:%M') running $(basename "$1") -> $(basename "$2")"
  python -u run_genmedgpt.py
}

date
case "$STAGE" in
  pgxcorpus)
    phase13_env    # only the digest chain is used; the KB load is harmless
    python -u eval_pgxcorpus.py --mode llm --out results/pgxcorpus_llm.jsonl --limit "${PGXCORPUS_LIMIT:-0}"
    python -u eval_pgxcorpus.py --mode dict --out results/pgxcorpus_dict.jsonl
    python -u eval_pgxcorpus.py --score results/pgxcorpus_llm.jsonl results/pgxcorpus_dict.jsonl | tee results/pgxcorpus_extraction.md
    ;;
  masked)
    M="$SLURM_SUBMIT_DIR/dataset/ADR_DataSet_masked"
    [ -f "$M/masked_questions.jsonl" ] || { echo "run make_masked_recovery.py first"; exit 1; }
    baselineA_env;  run_set "$M/masked_questions.jsonl" results/maskrec_llmonly.jsonl
    phase13_env;    export AMG_KB_CLINVAR="$M/clinicalVariants.tsv" AMG_KB_REL="$M/relationships.tsv"
                    run_set "$M/masked_questions.jsonl" results/maskrec_phase13.jsonl
    phase15_env;    export AMG_KB_CLINVAR="$M/clinicalVariants.tsv" AMG_KB_REL="$M/relationships.tsv"
                    run_set "$M/masked_questions.jsonl" results/maskrec_phase15.jsonl
    python eval_masked_recovery.py phase15=results/maskrec_phase15.jsonl phase13=results/maskrec_phase13.jsonl llm=results/maskrec_llmonly.jsonl | tee results/masked_recovery.md
    ;;
  pgxqa15)
    phase15_lite_env; run_set dataset/pgxqa_eval.jsonl results/pgxqa_phase15.jsonl
    ;;
  pgxqa_base)
    baselineA_env; run_set dataset/pgxqa_eval.jsonl results/pgxqa_llmonly.jsonl
    baselineB_env; run_set dataset/pgxqa_eval.jsonl results/pgxqa_amgrag.jsonl
    ;;
  pgxqa_ablate)
    clinpgx_only_env; run_set dataset/pgxqa_eval.jsonl results/pgxqa_clinpgx_only.jsonl
    phase13_env; export AMG_COMBO_MAX_QUERIES=8 AMG_DIGEST_MAX_PAPERS=8     # = phase 15 lite's 4 base + 4 round
                 run_set dataset/pgxqa_eval.jsonl results/pgxqa_phase13.jsonl
    plain_rag_env; export AMG_COMBO_MAX_QUERIES=8
                 run_set dataset/pgxqa_eval.jsonl results/pgxqa_plainrag.jsonl
    ;;
  holdout)
    H="$SLURM_SUBMIT_DIR/dataset/ADR_DataSet_2022"
    Q="$H/holdout_questions.jsonl"
    [ -f "$Q" ] || { echo "run make_temporal_holdout.py first"; exit 1; }
    old_tables() { export AMG_KB_CLINVAR="$H/clinicalVariants.tsv" AMG_KB_REL="$H/relationships.tsv"; }
    # Same base retrieval for every condition that searches: 6 model-written queries per stage,
    # 4 results per query, up to 8 publications per stage handed on.
    big_budget() {
      export AMG_COMBO_MAX_QUERIES=6 AMG_OPEN_PER_PHRASE=4 AMG_PUBMED_PER_STAGE=8
      export AMG_ROUND_INTERLEAVE=1 AMG_DIGEST_CONTEXT_CHARS=30000
    }
    export AMG_NCBI_MIN_INTERVAL=1.0      # three processes, one IP: 3 requests/s in total
    L="amg_holdout_${SLURM_JOB_ID}"
    # full pipeline: reads 12 publications from the base retrieval, then 12 per targeted round
    ( phase15_env; big_budget; old_tables
      export AMG_DIGEST_MAX_PAPERS=12 AMG_SEARCH_ROUNDS=2 AMG_QUERY_BUDGET=6
      run_set "$Q" results/holdout_full.jsonl ) > "${L}_full.out" 2>&1 &
    P1=$!
    # no-rounds pipeline at the same reading limit: 36 publications from the base retrieval
    ( phase13_env; big_budget; old_tables
      export AMG_DIGEST_MAX_PAPERS=36
      run_set "$Q" results/holdout_norounds.jsonl ) > "${L}_norounds.out" 2>&1 &
    P2=$!
    # the three light conditions, one after the other
    ( baselineA_env;                          run_set "$Q" results/holdout_llmonly.jsonl
      clinpgx_only_env; old_tables;           run_set "$Q" results/holdout_tables2022.jsonl
      plain_rag_env; big_budget; old_tables;  export AMG_PUBMED_PROMPT_ITEMS=8
                                              run_set "$Q" results/holdout_plainrag.jsonl
    ) > "${L}_light.out" 2>&1 &
    P3=$!
    wait $P1 $P2 $P3      # not a plain `wait`: that would also wait for the Ollama server
    tail -n 3 "${L}"_*.out
    ;;
  holdout2)
    # Second hold-out design (docs/HOLDOUT_PLAN.md): relevance order with two search lanes,
    # parallel reading, higher reading limits, the fixed candidate rule, the ledger trace, and a
    # single-pass control at the per-question budget of the iterative run.
    #   H2_SET=dev|test     slice (tables of 2019 with gold of 2020-2022 | tables of 2022)
    #          update_dev|update_test   the update questions of the same two cut-offs (later
    #                       negative evidence on a known pair; make_update_holdout.py,
    #                       docs/HOLDOUT_PLAN.md 10.4)
    #   H2_OUT=<folder>     experiment folder: <condition>.jsonl, <condition>.settings.env,
    #                       <condition>.jobs, read_budget.json, code_state_<job>/
    #   H2_CONDS            conditions in run order, joined by + (default iter+single+plainrag).
    #                       iter, single (needs the finished iter), plainrag, iter_nodate, seq1,
    #                       disc (single pass with the discovery lane; plan section 13).
    #   H2_SHARDS=S         S runner processes, each with its own contiguous part of the
    #                       questions, each running the condition list in order (default 3).
    #                       Parts are written as <condition>.s<k>.jsonl and joined at the end.
    #   H2_N                first N questions only (0 = all); H2_WORKERS, H2_ROUNDS, H2_K,
    #                       H2_BATCHES, H2_GENES override the defaults below.
    #   H2_SET=custom       H2_DIR=<folder with the two cut tables>, H2_QUESTIONS=<file in it,
    #                       default holdout_questions.jsonl>, H2_CUT=<last day of the tables,
    #                       YYYY-MM-DD> (the question sets of plan section 13)
    case "${H2_SET:-dev}" in
      dev)  H="$SLURM_SUBMIT_DIR/dataset/ADR_DataSet_2019"; AFTER="2020/01/01"; CUT="2019-12-31" ;;
      test) H="$SLURM_SUBMIT_DIR/dataset/ADR_DataSet_2022"; AFTER="2023/01/01"; CUT="2022-12-31" ;;
      update_dev)  H="$SLURM_SUBMIT_DIR/dataset/ADR_DataSet_2019_update"; AFTER="2020/01/01"; CUT="2019-12-31" ;;
      update_test) H="$SLURM_SUBMIT_DIR/dataset/ADR_DataSet_2022_update"; AFTER="2023/01/01"; CUT="2022-12-31" ;;
      custom) H="$SLURM_SUBMIT_DIR/${H2_DIR:?set H2_DIR}"; CUT="${H2_CUT:?set H2_CUT (YYYY-MM-DD)}"
              AFTER="$(date -d "$CUT + 1 day" +%Y/%m/%d)" ;;
      *) echo "unknown H2_SET=${H2_SET}"; exit 1 ;;
    esac
    Q="$H/${H2_QUESTIONS:-holdout_questions.jsonl}"
    OUT="${H2_OUT:?set H2_OUT to the experiment folder}"; mkdir -p "$OUT"
    NQ="${H2_N:-0}"; [ "$NQ" -gt 0 ] || NQ="$(wc -l < "$Q")"
    W="${H2_WORKERS:-6}"; ROUNDS="${H2_ROUNDS:-3}"; K="${H2_K:-10}"
    SHARDS="${H2_SHARDS:-3}"; PER=$(( (NQ + SHARDS - 1) / SHARDS ))
    CONDS="${H2_CONDS:-iter+single+plainrag}"
    old_tables() { export AMG_KB_CLINVAR="$H/clinicalVariants.tsv" AMG_KB_REL="$H/relationships.tsv"; }
    common() {      # search and reading settings shared by every retrieval condition
      export AMG_COMBO_MAX_QUERIES=6 AMG_OPEN_PER_PHRASE=4 AMG_PUBMED_PER_STAGE=8
      export AMG_ROUND_INTERLEAVE=1 AMG_DIGEST_CONTEXT_CHARS=30000
      export AMG_PUBMED_SORT=relevance AMG_PUBMED_AFTER="$AFTER"
      export AMG_LLM_WORKERS="$W" AMG_DIGEST_MAX_BATCHES="${H2_BATCHES:-12}"
      export AMG_DIGEST_MAX_GENES="${H2_GENES:-20}" AMG_LEDGER_CANDIDATES="$K" AMG_TRACE_BLOCK=12
      export AMG_EUROPEPMC=0 AMG_FULLTEXT_CACHE_DIR="$SLURM_SUBMIT_DIR/dataset/fulltext_cache"
      # the runner processes share one IP: 3 NCBI requests per second in total. 0.34 s per
      # process and shard put the sum exactly at the limit and drew some HTTP 429 answers
      # (job 28088782: 18 in 20 minutes, all passed on the first retry); 0.40 keeps a margin.
      export AMG_NCBI_MIN_INTERVAL="$(awk -v s="$SHARDS" 'BEGIN{printf "%.2f", 0.40*s}')"
      reader_env "${H2_READER:-v1}"       # H2_READER=v2: second reading step (section 11 of the plan)
      old_tables
    }
    run_cond() {    # run_cond <name> <shard>: the caller has set the condition's switches
      local name="$1" k="$2"
      { echo "# condition=$name slice=${H2_SET:-dev} questions=$Q first_n=$NQ shards=$SHARDS"
        env | grep -E '^(AMG_|OLLAMA_NUM_PARALLEL|OLLAMA_CONTEXT_LENGTH|LLM_MODEL|H2_|BENCH_STAGE)' \
          | grep -v '^AMG_READ_BUDGET_FILE=' | sort
      } > "$OUT/$name.settings.env"
      echo "$(date '+%F %T') job=$SLURM_JOB_ID shard=$k node=$(hostname) commit=$(git rev-parse --short HEAD 2>/dev/null) ollama=$(ollama --version 2>/dev/null | tail -n 1)" >> "$OUT/$name.jobs"
      export GENMED_INPUT="$Q" GENMED_OUTPUT="$OUT/$name.s$k.jsonl"
      export GENMED_OFFSET=$(( k * PER )) GENMED_N=$(( (k + 1) * PER > NQ ? NQ - k * PER : PER ))
      echo "=== $(date '+%H:%M') $name shard $k -> $GENMED_OUTPUT (questions $GENMED_OFFSET..+$GENMED_N)"
      python -u run_genmedgpt.py
      echo "=== $(date '+%H:%M') $name shard $k ended"
    }
    one() {         # one <condition> <shard>: in a subshell, so no switch leaks into the next
      local k="$2"
      case "$1" in
        iter)        ( phase15_env; common
                       export AMG_DIGEST_MAX_PAPERS=12 AMG_SEARCH_ROUNDS="$ROUNDS" AMG_QUERY_BUDGET=6
                       run_cond iter "$k" ) ;;
        iter_nodate) ( phase15_env; common
                       export AMG_DIGEST_MAX_PAPERS=12 AMG_SEARCH_ROUNDS="$ROUNDS" AMG_QUERY_BUDGET=6
                       export AMG_PUBMED_AFTER=""
                       run_cond iter_nodate "$k" ) ;;
        seq1)        ( phase13_env; common      # speed reference: 12 publications, no parallel calls
                       export AMG_DIGEST_MAX_PAPERS=12 AMG_LLM_WORKERS=1
                       run_cond seq1 "$k" ) ;;
        single)      ( python make_read_budget.py "$OUT/iter.s$k.jsonl" "$Q" "$OUT/read_budget.s$k.json" \
                         --offset $(( k * PER )) --n $(( (k + 1) * PER > NQ ? NQ - k * PER : PER )) || exit 0
                       phase13_env; common
                       export AMG_DIGEST_MAX_PAPERS=12 AMG_READ_BUDGET_FILE="$OUT/read_budget.s$k.json"
                       run_cond single "$k" ) ;;
        plainrag)    ( plain_rag_env; common
                       export AMG_PUBMED_PROMPT_ITEMS=8
                       run_cond plainrag "$k" ) ;;
        llmonly)     ( baselineA_env          # the model alone: no tables, no search (rule F4, plan 13.5)
                       run_cond llmonly "$k" ) ;;
        disc)        # Single pass with the discovery lane (docs/HOLDOUT_PLAN.md section 13): the
                     # lane's publications are read first, then the ones of the gene-anchored
                     # search, H2_READ publications per question in all (default 36). The
                     # answer lists the candidates matched to the question, judged with the
                     # abstract; H2_RULE_AFTER=1 adds the date condition, H2_RULE_MAIN=1 the
                     # main-finding condition, H2_RULE_LEAD=N the leading-finding condition.
                     # H2_LANE=A|AB, H2_LANE_N results per lane query. H2_LANE_READ=N: at
                     # most N of the lane's publications are read before the ones of the
                     # gene-anchored search (0 = all). H2_TITLE_ONLY=1: a publication without
                     # an abstract is read from its title. H2_FINDING_KIND=1: a gene result
                     # with a variant is germline evidence whatever the kind of the publication.
                     # H2_LANE_WIDE=N: the lane takes every hit of its queries (up to N,
                     # stable sort) and orders them locally by a word score (lane_rank.py).
                     ( phase13_env; common
                       export AMG_DIGEST_MAX_PAPERS="${H2_READ:-36}"
                       export AMG_DISCOVERY_LANE="${H2_LANE:-AB}" AMG_DISCOVERY_N="${H2_LANE_N:-30}"
                       export AMG_CANDIDATE_RULE=question AMG_OUTCOME_MATCH=model2
                       [ "${H2_RULE_AFTER:-0}" != "1" ] || export AMG_CANDIDATE_AFTER="$CUT"
                       [ "${H2_RULE_MAIN:-0}" != "1" ] || export AMG_CANDIDATE_MAIN=1
                       [ "${H2_RULE_LEAD:-0}" = "0" ] || export AMG_CANDIDATE_LEAD="$H2_RULE_LEAD"
                       [ "${H2_LANE_READ:-0}" = "0" ] || export AMG_DISCOVERY_READ_MAX="$H2_LANE_READ"
                       [ "${H2_TITLE_ONLY:-0}" != "1" ] || export AMG_DIGEST_TITLE_ONLY=1
                       [ "${H2_FINDING_KIND:-0}" != "1" ] || export AMG_FINDING_KIND=1
                       [ "${H2_LANE_WIDE:-0}" = "0" ] || export AMG_DISCOVERY_WIDE="$H2_LANE_WIDE"
                       run_cond disc "$k" ) ;;
        *) echo "unknown condition $1" ;;
      esac
    }
    # the code that this job runs: commit, uncommitted changes, untracked code files
    code_state "$OUT/code_state_${SLURM_JOB_ID}"
    cp "$Q" "$OUT/questions.jsonl"; cp "$H/holdout_stats.json" "$OUT/questions_stats.json" 2>/dev/null || true
    L="amg_holdout2_${SLURM_JOB_ID}"
    PIDS=""
    for k in $(seq 0 $(( SHARDS - 1 ))); do
      [ $(( k * PER )) -lt "$NQ" ] || continue
      ( for c in ${CONDS//+/ }; do one "$c" "$k"; done ) > "${L}_s$k.out" 2>&1 &
      PIDS="$PIDS $!"
    done
    wait $PIDS            # not a plain `wait`: that would also wait for the Ollama server
    # join the parts of every condition that is complete (and the budget parts)
    python - "$OUT" "$NQ" ${CONDS//+/ } <<'PYEOF'
import glob, json, sys
out, nq, conds = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
for c in conds:
    rows = {}
    for f in sorted(glob.glob(f"{out}/{c}.s*.jsonl")):
        for line in open(f, encoding="utf-8"):
            if line.strip():
                r = json.loads(line); rows[r["id"]] = r
    if len(rows) >= nq:
        with open(f"{out}/{c}.jsonl", "w", encoding="utf-8") as g:
            for i in sorted(rows):
                g.write(json.dumps(rows[i], ensure_ascii=False) + "\n")
        print(f"[join] {c}: {len(rows)} questions -> {out}/{c}.jsonl")
    else:
        print(f"[join] {c}: {len(rows)} of {nq} questions done -- not joined yet")
budget = {}
for f in sorted(glob.glob(f"{out}/read_budget.s*.json")):
    budget.update(json.load(open(f)))
if budget:
    json.dump(budget, open(f"{out}/read_budget.json", "w"), indent=1)
PYEOF
    tail -n 2 "${L}"_s*.out
    ;;
  readbench)
    # The reading step alone on the (question, publication) pairs of a reading benchmark
    # (docs/HOLDOUT_PLAN.md section 11): no search, no ledger, no answer.
    #   RB_SET=dev|test     dataset/reading_bench/<set>.jsonl; the tables of 2019 | 2022 give
    #                       the question terms that rank the text parts, as in the runs
    #   RB_OUT=<folder>     <reader>.jsonl, <reader>.settings.env, <reader>.jobs, code_state_<job>/
    #   RB_READERS          readers in run order, joined by + (default v1+tables+prompt+v2)
    #   RB_TABLE_PARTS, RB_BATCHES, RB_GENES, RB_WORKERS override 6, 12, 20, 8; RB_N = first N questions
    case "${RB_SET:-dev}" in
      dev)  H="$SLURM_SUBMIT_DIR/dataset/ADR_DataSet_2019" ;;
      test) H="$SLURM_SUBMIT_DIR/dataset/ADR_DataSet_2022" ;;
      *) echo "unknown RB_SET=${RB_SET}"; exit 1 ;;
    esac
    PAIRS="$SLURM_SUBMIT_DIR/dataset/reading_bench/${RB_SET:-dev}.jsonl"
    OUT="${RB_OUT:?set RB_OUT to the experiment folder}"; mkdir -p "$OUT"
    code_state "$OUT/code_state_${SLURM_JOB_ID}"
    cp "$PAIRS" "$OUT/pairs.jsonl"
    for r in $(echo "${RB_READERS:-v1+tables+prompt+v2}" | tr '+' ' '); do
      ( phase13_env
        export AMG_KB_CLINVAR="$H/clinicalVariants.tsv" AMG_KB_REL="$H/relationships.tsv"
        export AMG_LLM_WORKERS="${RB_WORKERS:-8}" AMG_DIGEST_MAX_BATCHES="${RB_BATCHES:-12}"
        export AMG_DIGEST_MAX_GENES="${RB_GENES:-20}" AMG_EUROPEPMC=0 AMG_NCBI_MIN_INTERVAL=0.40
        export AMG_FULLTEXT_CACHE_DIR="$SLURM_SUBMIT_DIR/dataset/fulltext_cache"
        reader_env "$r"
        { echo "# reader=$r set=${RB_SET:-dev} pairs=$PAIRS"
          env | grep -E '^(AMG_|OLLAMA_NUM_PARALLEL|OLLAMA_CONTEXT_LENGTH|LLM_MODEL|RB_|BENCH_STAGE)' | sort
        } > "$OUT/$r.settings.env"
        echo "$(date '+%F %T') job=$SLURM_JOB_ID node=$(hostname) commit=$(git rev-parse --short HEAD 2>/dev/null) ollama=$(ollama --version 2>/dev/null | tail -n 1)" >> "$OUT/$r.jobs"
        echo "=== $(date '+%H:%M') reader $r -> $OUT/$r.jsonl"
        python -u run_reading_bench.py --pairs "$PAIRS" --out "$OUT/$r.jsonl" --limit "${RB_N:-0}"
        echo "=== $(date '+%H:%M') reader $r ended" )
    done
    ;;
  outcomematch)
    # The model step of the second candidate rule on stored runs (docs/HOLDOUT_PLAN.md 12.6).
    #   OM_OUT=<file.json>   judgements; a second job with the same file asks only what is missing
    #   OM_FILES             stored result files, joined by +
    #   OM_WORKERS           parallel calls (default 4; set OLLAMA_NUM_PARALLEL to the same number)
    #   OM_N                 first N questions of each file (test)
    OUT="${OM_OUT:?set OM_OUT to the judgement file}"; mkdir -p "$(dirname "$OUT")"
    code_state "$(dirname "$OUT")/code_state_${SLURM_JOB_ID}"
    ( phase13_env
      export AMG_LLM_WORKERS="${OM_WORKERS:-4}" AMG_MESH_ONLINE=0 AMG_CANDIDATE_RULE=question AMG_OUTCOME_MATCH=model
      { echo "# stage=outcomematch files=${OM_FILES:?set OM_FILES}"
        env | grep -E '^(AMG_|OLLAMA_NUM_PARALLEL|OLLAMA_CONTEXT_LENGTH|LLM_MODEL|OM_|BENCH_STAGE)' | sort
      } > "${OUT%.json}.settings.env"
      echo "$(date '+%F %T') job=$SLURM_JOB_ID node=$(hostname) commit=$(git rev-parse --short HEAD 2>/dev/null) ollama=$(ollama --version 2>/dev/null | tail -n 1)" >> "${OUT%.json}.jobs"
      python -u judge_outcome_match.py --out "$OUT" --limit "${OM_N:-0}" $(echo "$OM_FILES" | tr '+' ' ') )
    ;;
  *) echo "unknown BENCH_STAGE=$STAGE"; exit 1 ;;
esac
kill $OLLAMA_PID 2>/dev/null || true
date
