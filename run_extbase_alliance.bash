#!/bin/bash
# External published baselines, one GPU job per stage (results/benchmarks.md, section 4).
#
#   sbatch --export=ALL,EXT_STAGE=medrag   --time=06:00:00 run_extbase_alliance.bash
#       MedRAG and i-MedRAG (Xiong et al., 2024) with MedCPT over Textbooks + StatPearls, on
#       the PGxQA items and the masked-recovery questions. First use builds the MedCPT
#       index (~425k chunks) on the GPU and caches it under ext_baselines/medrag_corpus.
#   sbatch --export=ALL,EXT_STAGE=paperqa,OLLAMA_NUM_PARALLEL=4 --gres=gpu:h100:1 --mem=64G --time=04:00:00 run_extbase_alliance.bash
#       PaperQA2 (FutureHouse) agent over the shared PubMed abstract corpus. Its evidence
#       summaries run concurrently (hence the parallel slots); a full GPU because the MIG
#       queue was not moving (8 h pending with no start estimate). The runner resumes, so
#       the stage can also be run as a chain of 1-hour jobs, which backfill sooner:
#       sbatch ... --time=01:00:00 --dependency=afterany:<previous job> run_extbase_alliance.bash
#       Add PAPERQA_AGENT=fake for PaperQA2's fixed pipeline (search -> gather -> answer) in
#       place of its LLM tool-selecting agent; results go to results/*_paperqa_fake.jsonl.
#   sbatch --export=ALL,EXT_STAGE=paperqa_clinpgx,OLLAMA_NUM_PARALLEL=4 --gres=gpu:h100:1 --mem=64G --time=01:00:00 run_extbase_alliance.bash
#       PaperQA2's fixed pipeline given the ClinPGx tables as documents as well (the fairness
#       check of section 4: same curated inputs as phase 15). extbase/build_clinpgx_docs.py
#       places the full tables in the corpus for the PGxQA items and the masked tables for the
#       masked questions; the index sync adds ~5.5k documents the first time (~50 min), so run
#       it as a chain of 1-hour jobs (--dependency=afterany:<previous>); every step resumes.
#       Results: results/*_paperqa_fake_clinpgx.jsonl.
#   sbatch --export=ALL,EXT_STAGE=lightrag --time=08:00:00 run_extbase_alliance.bash
#       LightRAG (document-built graph, no curated KG) over the same corpus: index, then query.
#   sbatch --export=ALL,EXT_STAGE=paperqa_holdout,OLLAMA_NUM_PARALLEL=4 --gres=gpu:h100:1 --mem=64G --time=01:00:00 run_extbase_alliance.bash
#       PaperQA2's fixed pipeline on the temporal hold-out test questions (docs/HOLDOUT_PLAN.md).
#       Its corpus is separate ($EXT/holdout/corpus_pubmed): the abstract of every publication
#       that our test runs retrieved plus term searches for the hold-out drugs and reactions
#       (extbase/build_pubmed_corpus.py --holdout-questions ... --pmids-from ..., then
#       extbase/build_paperqa_manifest.py; both on the login node). No ClinPGx table enters it.
#       Result: results/holdout/v2_test/paperqa_fixed.jsonl (HOLDOUT_OUT overrides the folder).
#       The first job builds the index; chain 1-hour jobs with --dependency=afterany:<previous>.
#   sbatch --export=ALL,EXT_STAGE=paperqa_equal,OLLAMA_NUM_PARALLEL=4 --gres=gpu:h100:1 --mem=64G --time=03:00:00 run_extbase_alliance.bash
#       Reading at equal publications (docs/HOLDOUT_PLAN.md 10.3): PaperQA2's fixed pipeline
#       answers each question from an index of only the publications one of our runs read for
#       it. EQ_RUNS lists <run folder>:<setup>:<scope> triples; scope eq = the publications our
#       run digested, ret = the publications it retrieved (the two sets bracket what it read;
#       default: v2_test then v2_dev, single and iter, both scopes). Corpora:
#       extbase/build_equal_corpus.py --scope digested|retrieved on the login node, one call per
#       triple, into $EXT/holdout_equal/<run>_<setup>_<scope>. Results:
#       results/holdout/<run>/paperqa_<scope>_<setup>.jsonl. The runner resumes; chain a second
#       job if the first one runs out of time.
#
# All stages serve qwen2.5:14b (and nomic-embed-text for embeddings) through the local Ollama
# server, as the phase scripts do; each baseline's own venv lives in /scratch/kashi77/ext_baselines.

#SBATCH --job-name=amg-extbase
#SBATCH --account=def-ester_gpu
#SBATCH --gres=gpu:nvidia_h100_80gb_hbm3_2g.20gb:1
#SBATCH --time=06:00:00
#SBATCH --mem=48G
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mail-type=END
#SBATCH --mail-type=FAIL
#SBATCH --output=amg_extbase_%j.out

set -u
STAGE="${EXT_STAGE:?set EXT_STAGE to medrag | imedrag | paperqa | paperqa_clinpgx | paperqa_holdout | paperqa_equal | lightrag}"
EXT=/scratch/kashi77/ext_baselines
module load StdEnv/2023
module load python/3.11.5
module load arrow/17.0.0
cd "$SLURM_SUBMIT_DIR" || exit 1

export AMG_MODELS_DIR="${AMG_MODELS_DIR:-$(dirname "$SLURM_SUBMIT_DIR")/AMG-RAG-models}"
export HF_HOME="$AMG_MODELS_DIR/hf_cache"
export HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1
export TOKENIZERS_PARALLELISM=false
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

export OLLAMA_PORT=$(( 11000 + (SLURM_JOB_ID % 4000) ))
export OLLAMA_HOME="$AMG_MODELS_DIR/ollama"
export OLLAMA_MODELS="$OLLAMA_HOME/models"
export OLLAMA_HOST="127.0.0.1:${OLLAMA_PORT}"
export OLLAMA_KEEP_ALIVE=-1
# MedRAG packs up to 15k tokens of snippets into one prompt; 24k leaves room for the answer
# (KV cache for qwen2.5:14b at 24k is ~5 GB, fine on the 20 GB slice).
export OLLAMA_CONTEXT_LENGTH="${OLLAMA_CONTEXT_LENGTH:-24576}"
export TIKTOKEN_CACHE_DIR="$AMG_MODELS_DIR/tiktoken_cache"      # pre-cached cl100k_base (no internet needed)
export OLLAMA_NOPRUNE=1
# LightRAG indexes with LIGHTRAG_ASYNC concurrent extraction calls at an 8k context (see the
# runner). Extraction is ~40 s/abstract on a 2g.20gb slice, so this stage runs on a full H100:
#   sbatch --export=ALL,EXT_STAGE=lightrag,LIGHTRAG_ASYNC=8 --gres=gpu:h100:1 --mem=64G --time=10:00:00 run_extbase_alliance.bash
# LLM_TIMEOUT: LightRAG's per-call timeout (default 240 s) is too short for a busy server.
[ "$STAGE" = "lightrag" ] && export OLLAMA_NUM_PARALLEL="${LIGHTRAG_ASYNC:-4}" OLLAMA_CONTEXT_LENGTH=8192 LLM_TIMEOUT="${LLM_TIMEOUT:-900}"
export PATH="$SLURM_SUBMIT_DIR/bin:$PATH"
export LD_LIBRARY_PATH="$SLURM_SUBMIT_DIR/lib/ollama:${LD_LIBRARY_PATH:-}"
export LLM_MODEL="${LLM_MODEL:-qwen2.5:14b}"
command -v ollama >/dev/null || { echo "ERROR: ollama binary missing"; exit 1; }
ollama serve > "ollama_${SLURM_JOB_ID}.log" 2>&1 &
OLLAMA_PID=$!
trap 'kill $OLLAMA_PID 2>/dev/null || true' EXIT
for i in $(seq 1 90); do curl -sf "http://$OLLAMA_HOST/api/tags" >/dev/null && break; sleep 2; done
ollama run "$LLM_MODEL" "ready" >/dev/null 2>&1 || true

# OpenAI-compatible endpoint (MedRAG uses the openai client; LiteLLM/LightRAG use Ollama natively)
export OPENAI_BASE_URL="http://$OLLAMA_HOST/v1" OPENAI_API_BASE="http://$OLLAMA_HOST/v1" OPENAI_API_KEY=ollama
export OLLAMA_API_BASE="http://$OLLAMA_HOST"
PGXQA=dataset/pgxqa_eval.jsonl
MASKED=dataset/ADR_DataSet_masked/masked_questions.jsonl
CORPUS=$EXT/corpus_pubmed

date
case "$STAGE" in
  medrag|imedrag)
    # medrag: builds the MedCPT index on first use (~500k chunks), then one call per question.
    # imedrag: 3 follow-up rounds per question; submit it with --dependency=afterok:<medrag job>
    # so it finds the cached index.
    source .venv/bin/activate          # the project venv already has torch/transformers/sentence-transformers/openai; python-liquid was added
    cp extbase/medrag_faiss_shim.py $EXT/MedRAG/src/faiss.py     # exact flat index in numpy (no faiss wheel here)
    python -u extbase/run_medrag_baseline.py --mode $STAGE --input $PGXQA  --out results/pgxqa_${STAGE}.jsonl
    python -u extbase/run_medrag_baseline.py --mode $STAGE --input $MASKED --out results/maskrec_${STAGE}.jsonl
    ;;
  paperqa)
    source $EXT/venv-paperqa/bin/activate
    python -u extbase/build_clinpgx_docs.py --set none --corpus $CORPUS     # abstracts only (the index sync drops the rest)
    SUF=${PAPERQA_AGENT:+_$PAPERQA_AGENT}        # PAPERQA_AGENT=fake -> results/*_paperqa_fake.jsonl
    python -u extbase/run_paperqa_baseline.py --corpus $CORPUS --input $PGXQA  --out results/pgxqa_paperqa${SUF}.jsonl
    python -u extbase/run_paperqa_baseline.py --corpus $CORPUS --input $MASKED --out results/maskrec_paperqa${SUF}.jsonl
    ;;
  paperqa_clinpgx)
    # PaperQA2 fixed pipeline over the abstracts PLUS the ClinPGx tables as documents: the
    # full tables for the PGxQA items, the masked tables (dataset/ADR_DataSet_masked) for the
    # masked questions, exactly what phase 15 read in each test.
    source $EXT/venv-paperqa/bin/activate
    export PAPERQA_AGENT=fake PAPERQA_TAG=clinpgx
    MAN=$EXT/paperqa_manifest_clinpgx.csv
    python -u extbase/build_clinpgx_docs.py --set full --corpus $CORPUS --manifest $MAN
    python -u extbase/run_paperqa_baseline.py --corpus $CORPUS --manifest $MAN --input $PGXQA  --out results/pgxqa_paperqa_fake_clinpgx.jsonl
    python -u extbase/build_clinpgx_docs.py --set masked --corpus $CORPUS --manifest $MAN
    python -u extbase/run_paperqa_baseline.py --corpus $CORPUS --manifest $MAN --input $MASKED --out results/maskrec_paperqa_fake_clinpgx.jsonl
    ;;
  paperqa_holdout)
    source $EXT/venv-paperqa/bin/activate
    export PAPERQA_AGENT=fake
    HC=$EXT/holdout/corpus_pubmed
    HO="${HOLDOUT_OUT:-results/holdout/v2_test}"
    [ -s "$EXT/holdout/paperqa_manifest.csv" ] || { echo "ERROR: build the hold-out corpus and manifest first"; exit 1; }
    { echo "# condition=paperqa_fixed corpus=$HC files=$(ls "$HC" | wc -l)"
      echo "# paper-qa $(pip show paper-qa 2>/dev/null | awk '/^Version/{print $2}'), agent=fake (search -> gather evidence -> answer), evidence_k=10, answer_max_sources=5, search_count=12, temperature 0, num_ctx 16384, embedding nomic-embed-text"
      env | grep -E '^(PAPERQA_|OLLAMA_NUM_PARALLEL|OLLAMA_CONTEXT_LENGTH|LLM_MODEL|EXT_STAGE)' | sort
    } > "$HO/paperqa_fixed.settings.env"
    echo "$(date '+%F %T') job=$SLURM_JOB_ID node=$(hostname) commit=$(git rev-parse --short HEAD 2>/dev/null)" >> "$HO/paperqa_fixed.jobs"
    python -u extbase/run_paperqa_baseline.py --corpus $HC --input dataset/ADR_DataSet_2022/holdout_questions.jsonl --out "$HO/paperqa_fixed.jsonl"
    ;;
  paperqa_equal)
    source $EXT/venv-paperqa/bin/activate
    export PAPERQA_AGENT=fake PAPERQA_TAG=equal
    for spec in ${EQ_RUNS:-v2_test:single:eq v2_test:single:ret v2_test:iter:eq v2_test:iter:ret v2_dev:single:eq v2_dev:single:ret v2_dev:iter:eq v2_dev:iter:ret}; do
      IFS=: read -r RUN SETUP SCOPE VARIANT BUDGET <<< "$spec"
      # EQ_QUESTIONS=<file in the run folder> EQ_SUFFIX=<tag>: another wording of the questions on
      # the same corpora (plan 13.5: the date of the tables in the question), results in
      # paperqa_<scope>_<setup><tag>.jsonl. A fourth field `date` in a triple does the same for
      # that entry only (questions_date.jsonl, tag _date), so one job holds both wordings.
      QFILE="${EQ_QUESTIONS:-questions.jsonl}"; QTAG="${EQ_SUFFIX:-}"
      [ "${VARIANT:-}" != "date" ] || { QFILE=questions_date.jsonl; QTAG=_date; }
      # Fourth field `known`: the date sentence and the genes of the old tables for the drug
      # (questions_known.jsonl of extbase/make_date_questions.py --known, tag _known).
      [ "${VARIANT:-}" != "known" ] || { QFILE=questions_known.jsonl; QTAG=_known; }
      # Fifth field <K>x<S>: reading budget of this entry (docs/EXPERIMENT_LOG.md step 12):
      # K text chunks get a summary call and the answer may use S of them (defaults 10 and 5);
      # every publication of the question's index can enter, the answer may be longer, one
      # question may take an hour. Tag _k<K>: v9_wide_2016:disc:ret:date:110x36 ->
      # paperqa_ret_disc_date_k110.jsonl. The settings of an entry do not pass to the next one.
      unset PAPERQA_EVIDENCE_K PAPERQA_MAX_SOURCES PAPERQA_SEARCH_COUNT PAPERQA_ANSWER_LENGTH PAPERQA_CONCURRENCY PAPERQA_TIMEOUT
      if [ -n "${BUDGET:-}" ]; then
        export PAPERQA_EVIDENCE_K="${BUDGET%x*}" PAPERQA_MAX_SOURCES="${BUDGET#*x}" PAPERQA_SEARCH_COUNT=100 \
               PAPERQA_ANSWER_LENGTH="about 400 words, but can be longer" PAPERQA_TIMEOUT=3600 \
               PAPERQA_CONCURRENCY="${OLLAMA_NUM_PARALLEL:-4}"
        QTAG="${QTAG}_k${PAPERQA_EVIDENCE_K}"
      fi
      ROOT="$EXT/holdout_equal/${RUN}_${SETUP}_${SCOPE}"; HO="results/holdout/$RUN"; NAME="paperqa_${SCOPE}_${SETUP}${QTAG}"
      [ -s "$ROOT/equal_corpus.json" ] || { echo "ERROR: no corpus for $spec (extbase/build_equal_corpus.py)"; continue; }
      { echo "# condition=$NAME corpus=$ROOT (per question: the publications that $HO/$SETUP.jsonl $( [ "$SCOPE" = eq ] && echo digested || echo retrieved ))"
        echo "# paper-qa $(pip show paper-qa 2>/dev/null | awk '/^Version/{print $2}'), agent=fake (search -> gather evidence -> answer), evidence_k=${PAPERQA_EVIDENCE_K:-10}, answer_max_sources=${PAPERQA_MAX_SOURCES:-5}, search_count=${PAPERQA_SEARCH_COUNT:-12}, answer_length=${PAPERQA_ANSWER_LENGTH:-about 200 words, but can be longer (the default of PaperQA2)}, temperature 0, num_ctx 16384, embedding nomic-embed-text"
        echo "# questions=$HO/$QFILE"
        env | grep -E '^(PAPERQA_|OLLAMA_NUM_PARALLEL|OLLAMA_CONTEXT_LENGTH|LLM_MODEL|EXT_STAGE|EQ_RUNS|EQ_QUESTIONS|EQ_SUFFIX)' | sort
      } > "$HO/$NAME.settings.env"
      echo "$(date '+%F %T') job=$SLURM_JOB_ID node=$(hostname) commit=$(git rev-parse --short HEAD 2>/dev/null)" >> "$HO/$NAME.jobs"
      echo "=== $(date '+%H:%M') $spec"
      [ -s "$HO/$QFILE" ] || { echo "ERROR: no question file $HO/$QFILE for $spec"; continue; }
      python -u extbase/run_paperqa_baseline.py --per-question-root "$ROOT" --input "$HO/$QFILE" --out "$HO/$NAME.jsonl"
    done
    ;;
  lightrag)
    source $EXT/venv-lightrag/bin/activate
    python -u extbase/run_lightrag_baseline.py --corpus $CORPUS --workdir $EXT/lightrag_work --index
    python -u extbase/run_lightrag_baseline.py --corpus $CORPUS --workdir $EXT/lightrag_work --input $PGXQA  --out results/pgxqa_lightrag.jsonl
    python -u extbase/run_lightrag_baseline.py --corpus $CORPUS --workdir $EXT/lightrag_work --input $MASKED --out results/maskrec_lightrag.jsonl
    ;;
  *) echo "unknown EXT_STAGE=$STAGE"; exit 1 ;;
esac
kill $OLLAMA_PID 2>/dev/null || true
date
