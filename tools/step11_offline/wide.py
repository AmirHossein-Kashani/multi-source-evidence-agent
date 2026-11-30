"""C1, step a: the full hit sets of the lane queries (stable sort) and the gold publications in them."""
import json, os, sys, time, urllib.request, urllib.parse, collections
import xml.etree.ElementTree as ET
OUT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(OUT, 'wide_sets.json')
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
G = "(polymorphism OR polymorphisms OR genotype OR pharmacogenetic OR pharmacogenetics OR pharmacogenomic OR pharmacogenomics OR variant OR variants OR allele OR SNP OR genetic)"
S = "(toxicity OR adverse OR safety)"
def es(term, n=2000):
    if term in cache: return cache[term]
    p = {"db": "pubmed", "term": term, "retmode": "xml", "retmax": n, "sort": "pub_date"}
    for k in range(4):
        try:
            root = ET.fromstring(urllib.request.urlopen(urllib.request.Request("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", data=urllib.parse.urlencode(p).encode(), headers={'User-Agent': 'python-urllib'}), timeout=60).read())
            cache[term] = {'ids': [e.text for e in root.findall(".//Id")], 'count': int(root.findtext(".//Count") or 0)}
            json.dump(cache, open(CACHE, 'w')); time.sleep(0.5)
            return cache[term]
        except Exception as e:
            time.sleep(2 + 2 * k)
    return {'ids': [], 'count': -1}
SL = [('2016', 'results/holdout/v7_2016/disc.jsonl', '2017/01/01'), ('2019', 'results/holdout/v6_dev/disc.jsonl', '2020/01/01'), ('2022', 'results/holdout/v6_test/disc.jsonl', '2023/01/01')]
rows = []
for sl, f, after in SL:
    Q = {json.loads(l)['id']: json.loads(l) for l in open(f'dataset/ADR_DataSet_{sl}/holdout_questions.jsonl')}
    c = collections.Counter(); sizesA, sizesB = [], []
    for l in open(f):
        r = json.loads(l); q = Q[r['id']]; d = r['discovery']
        ta = f'({d["drug"]} {d["outcome"]} {G}) AND ("{after}"[dp] : "3000"[dp])'
        tb = f'({d["drug"]} {G} {S}) AND ("{after}"[dp] : "3000"[dp])'
        A, B = es(ta), es(tb)
        sizesA.append(A['count']); sizesB.append(B['count'])
        log = {}
        for e in r['evidence_log']:
            if e.get('source') == 'PubMed':
                p = (e.get('ref') or '').replace('PMID:', '').split('/')[0]
                log.setdefault(p, set()).add('A' if e.get('via') == 'discovery:A' else 'B' if e.get('via') == 'discovery:B' else 'anchored')
        read = set(map(str, r.get('read_pmids') or []))
        for it in q['bench_gold']:
            ps = set(map(str, it['pmids']))
            for g in it['genes']:
                inA, inB = bool(ps & set(A['ids'])), bool(ps & set(B['ids']))
                run_lane = any(log.get(p, set()) & {'A', 'B'} for p in ps); run_any = any(p in log for p in ps); run_read = bool(ps & read)
                c['items'] += 1; c['in full A'] += inA; c['in full B'] += inB; c['in full A or B'] += inA or inB
                c['run: lane'] += run_lane; c['run: any search'] += run_any; c['run: read'] += run_read
                c['full A or B or run'] += inA or inB or run_any
                rows.append((sl, r['id'], d['drug'], d['outcome'], g, sorted(ps), inA, inB, run_lane, run_any, run_read, A['count'], B['count']))
    import statistics
    print(f"== slice {sl}: " + ", ".join(f"{k} {c[k]}" for k in ('items', 'run: lane', 'run: any search', 'run: read', 'in full A', 'in full B', 'in full A or B', 'full A or B or run')))
    print(f"   hits per question: A median {statistics.median(sizesA)}, max {max(sizesA)}, >100: {sum(x > 100 for x in sizesA)}, >300: {sum(x > 300 for x in sizesA)} | B median {statistics.median(sizesB)}, max {max(sizesB)}, >300: {sum(x > 300 for x in sizesB)}, >2000: {sum(x > 2000 for x in sizesB)}")
json.dump(rows, open(os.path.join(OUT, 'wide_rows.json'), 'w'))
miss = [r for r in rows if not (r[6] or r[7] or r[9])]
print('items whose gold publication is in no set:', len(miss))
import itertools
for k, grp in itertools.groupby(sorted(miss, key=lambda r: (r[0], r[2], r[3])), key=lambda r: (r[0], r[2], r[3])):
    grp = list(grp); print('  ', k, len(grp), 'items', grp[0][5])
