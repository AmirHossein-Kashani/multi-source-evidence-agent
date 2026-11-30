"""Shared: the wide candidate sets of every question (lane A and lane B, full hit lists)."""
import json, os
OUT = os.path.dirname(os.path.abspath(__file__))
REPO = '/scratch/kashi77/AMG-RAG-copy2'
G = "(polymorphism OR polymorphisms OR genotype OR pharmacogenetic OR pharmacogenetics OR pharmacogenomic OR pharmacogenomics OR variant OR variants OR allele OR SNP OR genetic)"
S = "(toxicity OR adverse OR safety)"
SL = [('2016', 'results/holdout/v7_2016/disc.jsonl', '2017/01/01'), ('2019', 'results/holdout/v6_dev/disc.jsonl', '2020/01/01'), ('2022', 'results/holdout/v6_test/disc.jsonl', '2023/01/01')]
def questions():
    sets = json.load(open(os.path.join(OUT, 'wide_sets.json')))
    out = []
    for sl, f, after in SL:
        Q = {json.loads(l)['id']: json.loads(l) for l in open(f'{REPO}/dataset/ADR_DataSet_{sl}/holdout_questions.jsonl')}
        for l in open(f'{REPO}/{f}'):
            r = json.loads(l); q = Q[r['id']]; d = r['discovery']
            A = sets[f'({d["drug"]} {d["outcome"]} {G}) AND ("{after}"[dp] : "3000"[dp])']['ids']
            B = sets[f'({d["drug"]} {G} {S}) AND ("{after}"[dp] : "3000"[dp])']['ids']
            lane_run = []
            for e in r['evidence_log']:
                if e.get('source') == 'PubMed' and e.get('stage') == 'discovery':
                    lane_run.append(((e.get('ref') or '').replace('PMID:', '').split('/')[0], e.get('qrank', 0)))
            out.append({'slice': sl, 'id': r['id'], 'drug': d['drug'], 'outcome': d['outcome'], 'question': r['question'],
                        'A': A, 'B': [p for p in B if p not in set(A)],
                        'gold': [(g, sorted(map(str, it['pmids']))) for it in q['bench_gold'] for g in it['genes']],
                        'read_run': [str(p) for p in r.get('read_pmids') or []],
                        'lane_run': [p for p, _ in sorted(set(lane_run), key=lambda x: x[1])]})
    return out
def abstracts():
    a = {}
    for l in open(os.path.join(OUT, 'wide_abs.jsonl')):
        r = json.loads(l); a[r['pmid']] = r
    return a
