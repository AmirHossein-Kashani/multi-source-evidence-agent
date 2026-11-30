"""Anatomy of the gold items of the three slices: where the gold gene can be read (no model).
Fetches the PubMed records and the PMC texts of the gold publications (public identifiers only)."""
import json, os, re, sys, time, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
OUT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(OUT, 'gold_pubs.json')
def post(url, data):
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, data=urllib.parse.urlencode(data).encode(), headers={'User-Agent': 'python-urllib'}), timeout=90).read()
        except Exception as e:
            time.sleep(3 + 3 * k)
    return b''
slices = {}
for sl in ('2016', '2019', '2022'):
    slices[sl] = [json.loads(l) for l in open(f'dataset/ADR_DataSet_{sl}/holdout_questions.jsonl')]
pmids = sorted({str(p) for qs in slices.values() for q in qs for it in q['bench_gold'] for p in it['pmids']})
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
todo = [p for p in pmids if p not in cache]
for i in range(0, len(todo), 100):
    xml = post('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi', {'db': 'pubmed', 'id': ','.join(todo[i:i+100]), 'retmode': 'xml'})
    for art in ET.fromstring(xml).findall('.//PubmedArticle'):
        pmid = art.findtext('.//MedlineCitation/PMID')
        t = art.find('.//Article/ArticleTitle'); title = ''.join(t.itertext()) if t is not None else ''
        ab = ' '.join(''.join(a.itertext()) for a in art.findall('.//Abstract/AbstractText'))
        pmc = [x.text for x in art.findall('.//ArticleIdList/ArticleId') if x.get('IdType') == 'pmc']
        cache[pmid] = {'title': title, 'abstract': ab, 'pt': [x.text for x in art.findall('.//PublicationType')], 'pmc': pmc[0] if pmc else '',
                       'year': art.findtext('.//JournalIssue/PubDate/Year') or ''}
    time.sleep(1)
# PMC full text (body + tables as text)
for p, r in cache.items():
    if r.get('pmc') and 'full' not in r:
        xml = post('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi', {'db': 'pmc', 'id': r['pmc'].replace('PMC', ''), 'retmode': 'xml'})
        try:
            root = ET.fromstring(xml)
            body = root.find('.//body')
            r['full'] = ' '.join(body.itertext()) if body is not None else ''
            r['n_tables'] = len(root.findall('.//table-wrap'))
            r['supp'] = len(root.findall('.//supplementary-material'))
        except Exception:
            r['full'] = ''
        time.sleep(0.4)
json.dump(cache, open(CACHE, 'w'))
def has(g, text):
    return bool(re.search(r'(?<![A-Za-z0-9])' + re.escape(g.upper()) + r'(?![A-Za-z0-9])', (text or '').upper()))
import collections
tot = collections.Counter(); rows = []
for sl, qs in slices.items():
    c = collections.Counter()
    for q in qs:
        for it in q['bench_gold']:
            for g in it['genes']:
                recs = [cache.get(str(p)) for p in it['pmids'] if cache.get(str(p))]
                in_abs = any(has(g, r['title'] + ' ' + r['abstract']) for r in recs)
                in_full = any(has(g, r.get('full', '')) for r in recs)
                has_full = any(r.get('full') for r in recs)
                gwas = any(('Genome-Wide Association Study' in r['pt']) or re.search(r'genome-?wide|GWAS', r['title'] + ' ' + r['abstract'], re.I) for r in recs)
                cls = ('gene in title or abstract' if in_abs else 'gene only in the PMC full text' if in_full else
                       'PMC full text exists, gene symbol not in it' if has_full else 'no PMC full text, gene not in the abstract')
                c[cls] += 1; c['all'] += 1; c['GWAS publication'] += bool(gwas)
                c['GWAS: ' + cls] += bool(gwas)
                rows.append((sl, q['bench_drug'], q['bench_outcome'], g, cls, bool(gwas), [str(p) for p in it['pmids']]))
    print(f"== slice {sl}: {c['all']} items, {len({p for q in qs for it in q['bench_gold'] for p in it['pmids']})} gold publications; from GWAS publications: {c['GWAS publication']}")
    for k in ('gene in title or abstract', 'gene only in the PMC full text', 'PMC full text exists, gene symbol not in it', 'no PMC full text, gene not in the abstract'):
        print(f"   {k:48s} {c[k]:3d}   (GWAS {c['GWAS: ' + k]})")
    tot.update(c)
print('== all slices:', tot['all'], 'items; GWAS', tot['GWAS publication'])
for k in ('gene in title or abstract', 'gene only in the PMC full text', 'PMC full text exists, gene symbol not in it', 'no PMC full text, gene not in the abstract'):
    print(f"   {k:48s} {tot[k]:3d}   (GWAS {tot['GWAS: ' + k]})")
json.dump(rows, open(os.path.join(OUT, 'gold_anatomy_rows.json'), 'w'))
