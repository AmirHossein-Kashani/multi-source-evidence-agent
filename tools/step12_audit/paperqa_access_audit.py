"""What PaperQA2 gets against what our run gets, per question (no model call)."""
import csv, glob, json, os, re, statistics as st, sys
HERE = '/scratch/kashi77/AMG-RAG-copy2'; sys.path.insert(0, HERE)
E = '/scratch/kashi77/ext_baselines/holdout_equal'
run, slice_dir = sys.argv[1], sys.argv[2]            # v9_wide_2016 dataset/ADR_DataSet_2016
N = f'{HERE}/results/holdout/{run}'
ours = {r['id']: r for r in map(json.loads, open(f'{N}/disc.jsonl'))}
med = lambda xs: (st.median(xs) if xs else 0)
def corpus(scope):
    out = {}
    for qid in ours:
        d = f'{E}/{run}_disc_{scope}/q{qid}'
        fs = glob.glob(d + '/*.txt')
        out[qid] = {os.path.basename(f)[5:-4]: os.path.getsize(f) for f in fs}
    return out
C = {s: corpus(s) for s in ('eq', 'ret')}
rc = [r['read_counts'] for r in ours.values()]
print(f"OURS per question: publications read median {med([x['publications'] for x in rc])}, "
      f"reading parts median {med([x['text_parts'] for x in rc])} (sum {sum(x['text_parts'] for x in rc)}), "
      f"PubMed queries median {med([x['queries'] for x in rc])}")
print(f"OURS: publications with a reading record (digested) median {med([len(r.get('paper_digests', [])) for r in ours.values()])}, "
      f"retrieved median {med([len({e.get('ref') for e in r.get('evidence_log', []) if e.get('source') == 'PubMed'}) for r in ours.values()])}")
dw = [r.get('discovery') or {} for r in ours.values()]
print('OURS discovery stats keys:', sorted(dw[0].keys())[:12], '| hits ranked (wide) median', med([d.get('wide', 0) for d in dw]), 'sum', sum(d.get('wide', 0) for d in dw))
for s in ('eq', 'ret'):
    n = [len(v) for v in C[s].values()]; ch = [sum(v.values()) for v in C[s].values()]
    print(f"PaperQA2 corpus {s}: files per question median {med(n)} (min {min(n)}, max {max(n)}); characters per question median {med(ch):,.0f}")
# our reading: characters that the reader was given = parts * batch chars (upper bound 2400 each)
print(f"OURS: text given to the reader <= parts x 2400 chars: median {med([x['text_parts'] for x in rc]) * 2400:,.0f} per question")
# PaperQA2 contexts
for name in ('paperqa_eq_disc', 'paperqa_ret_disc', 'paperqa_eq_disc_date', 'paperqa_ret_disc_date'):
    f = f'{N}/{name}.jsonl'
    if not os.path.exists(f): continue
    rows = [json.loads(l) for l in open(f)]
    nctx = [len(r.get('references', [])) for r in rows]
    npub = [len({x['ref'].split(' chunk')[0].split(' pages')[0] for x in r.get('references', [])}) for r in rows]
    cited = [len(set(re.findall(r'(unknownauthors\w+|pqac-\w+)', r.get('generated_answer_cited', '')))) for r in rows]
    words = [len(r['generated_answer'].split()) for r in rows]
    files = [r.get('index', {}).get('files', 0) for r in rows]
    secs = [r.get('seconds', 0) for r in rows]
    print(f"{name}: index files median {med(files)} | evidence chunks stored median {med(nctx)} (max {max(nctx)}) | distinct publications in them median {med(npub)} "
          f"| publications cited in the answer median {med(cited)} (max {max(cited)}) | answer words median {med(words)} | seconds median {med(secs)}")
ow = [len((r.get('generated_answer') or '').split()) for r in ours.values()]
print(f"OURS: answer words median {med(ow)}, candidate list median {med([len(r.get('candidate_genes') or []) for r in ours.values()])} genes")
# gold publication: in the corpus? among PaperQA2's evidence?
def key_of(title, year):
    w = re.findall(r"[a-z0-9]+", title.lower())
    return f"unknownauthors{year}{''.join(w[:3])}"
tot = incorp = {}
for s in ('eq', 'ret'):
    for tag in ('', '_date'):
        f = f'{N}/paperqa_{s}_disc{tag}.jsonl'
        if not os.path.exists(f): continue
        rows = {r['id']: r for r in map(json.loads, open(f))}
        items = in_c = in_ev = in_cite = 0
        for qid, r in ours.items():
            man = {}
            mf = f'{E}/{run}_disc_{s}/manifest_q{qid}.csv'
            for m in csv.DictReader(open(mf, encoding='utf-8')):
                pm = re.search(r'PMID_(\d+)', m.get('file_location', '') or '')
                if pm: man[pm.group(1)] = key_of(m.get('title', ''), m.get('year', ''))
            pr = rows.get(qid, {})
            ev = {x['ref'].split(' chunk')[0].split(' pages')[0].lower() for x in pr.get('references', [])}
            cit = pr.get('generated_answer_cited', '').lower()
            for g in r.get('bench_gold', []):
                pm = [str(p) for p in (g.get('pmids') or [])]
                items += 1
                hit = [p for p in pm if p in C[s][qid]]
                in_c += bool(hit)
                in_ev += any(man.get(p, '#') in ev for p in hit)
                in_cite += any(man.get(p, '#') in cit for p in hit)
        print(f"gold items {items} | {s}{tag}: gold publication in the corpus {in_c} | among the stored evidence chunks {in_ev} | cited in the answer {in_cite}")
