"""C1, step b3: which local order of the wide candidate list puts the gold publications among the first N?"""
import json, os, re, sys, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cands import questions, abstracts, OUT
A = abstracts(); QS = questions()
MED = json.load(open(os.path.join(OUT, 'medcpt_scores.json'))) if os.path.exists(os.path.join(OUT, 'medcpt_scores.json')) else {}
GEN = re.compile(r'polymorphism|genotyp|pharmacogen|variant|allele|\bSNPs?\b|genetic|genom|\bHLA\b|\bgenes?\b', re.I)
VAR = re.compile(r'\brs\d{3,}|\*\d{1,2}\b|HLA-[A-Z]+\d*', re.I)
STAT = re.compile(r'odds ratio|\bOR\s*[=:(]|hazard ratio|p\s*[<=]\s*0?\.\d|95%\s*CI|genome-wide', re.I)
def words(s): return {w for w in re.findall(r'[a-z]{5,}', s.lower())}
def lex(q, p):
    a = A.get(p) or {'title': '', 'abstract': ''}
    t, ab = a['title'], a['abstract']; low_t, low = t.lower(), (t + ' ' + ab).lower()
    drug = q['drug'].lower(); ow = words(q['outcome'])
    f = [drug in low_t, bool(ow & words(t)), bool(GEN.search(t)), bool(VAR.search(t + ' ' + ab)), bool(STAT.search(ab)), (drug in low) and bool(ow & words(ab))]
    return sum(f)
def bm25_scores(q, ids):
    query = re.findall(r'[a-z0-9]{3,}', f"{q['drug']} {q['outcome']} polymorphism genotype variant allele pharmacogenetic association risk".lower())
    docs = {p: re.findall(r'[a-z0-9]{3,}', ((A.get(p) or {}).get('title', '') + ' ' + (A.get(p) or {}).get('abstract', '')).lower()) for p in ids}
    N = len(docs) or 1; avg = sum(len(d) for d in docs.values()) / N or 1
    df = collections.Counter(w for d in docs.values() for w in set(d))
    out = {}
    for p, d in docs.items():
        tf = collections.Counter(d); s = 0.0
        for w in query:
            if tf[w]: s += math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5)) * tf[w] * 2.5 / (tf[w] + 1.5 * (0.25 + 0.75 * len(d) / avg))
        out[p] = s
    return out
def orders(q):
    ids = q['A'] + q['B']; pos = {p: i for i, p in enumerate(ids)}          # A then B, each newest first (stable)
    inA = set(q['A'])
    o = {'A then B, by date (no ranking)': list(ids)}
    o['word score, ties by date'] = sorted(ids, key=lambda p: (-lex(q, p), pos[p]))
    o['A first; inside A and B by word score'] = sorted(ids, key=lambda p: (p not in inA, -lex(q, p), pos[p]))
    b = bm25_scores(q, ids); o['BM25'] = sorted(ids, key=lambda p: (-b[p], pos[p]))
    m = MED.get(f"{q['slice']}:{q['id']}")
    if m:
        o['MedCPT cross-encoder'] = sorted(ids, key=lambda p: (-m.get(p, -99), pos[p]))
        o['A first; inside A and B by MedCPT'] = sorted(ids, key=lambda p: (p not in inA, -m.get(p, -99), pos[p]))
        o['word score, ties by MedCPT'] = sorted(ids, key=lambda p: (-lex(q, p), -m.get(p, -99), pos[p]))
    return o
NS = (12, 24, 36, 60)
res = collections.defaultdict(lambda: collections.Counter()); tot = collections.Counter()
for q in QS:
    o = orders(q)
    for g, ps in q['gold']:
        tot[q['slice']] += 1; tot['all'] += 1
        for key in (q['slice'], 'all'):
            res[('in the run: lane hits (first 30 by PubMed relevance + judged B)', 'run')][key] += bool(set(ps) & set(q['lane_run']))
            res[('in the run: read', 'run')][key] += bool(set(ps) & set(q['read_run']))
            res[('ceiling: in the full list', 'all')][key] += bool(set(ps) & set(q['A'] + q['B']))
            for name, lst in o.items():
                for n in NS:
                    res[(name, n)][key] += bool(set(ps) & set(lst[:n]))
print('gold items whose publication is among the first N of the list; items:', dict(tot))
names = []
for (name, n) in res:
    if name not in names: names.append(name)
for name in names:
    for n in [k[1] for k in res if k[0] == name]:
        r = res[(name, n)]
        print(f"  {name:62s} N={str(n):4s} 2016 {r['2016']:3d}  2019 {r['2019']:3d}  2022 {r['2022']:3d}  all {r['all']:3d}")
import statistics
print('candidates per question: median', statistics.median(len(q['A']) + len(q['B']) for q in QS), 'max', max(len(q['A']) + len(q['B']) for q in QS), '| with an abstract record:', sum(p in A for q in QS for p in q['A'] + q['B']), 'of', sum(len(q['A']) + len(q['B']) for q in QS))
