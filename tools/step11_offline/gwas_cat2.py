"""Does the GWAS Catalog hold the gold genes of the gold publications? API v2, public identifiers only."""
import json, os, time, urllib.request, collections
OUT = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(OUT, 'gold_anatomy_rows.json')))
CACHE = os.path.join(OUT, 'gwas_cat_v2.json')
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def get(url):
    err = ''
    for k in range(3):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'python-urllib', 'Accept': 'application/json'}), timeout=60).read())
        except Exception as e:
            err = str(e); time.sleep(1 + 2 * k)
    return {'_error': err}
for p in sorted({p for r in rows for p in r[6]}):
    if p in cache and not cache[p].get('error'): continue
    genes, traits, n, page, err = set(), set(), 0, 0, ''
    while True:
        j = get(f'https://www.ebi.ac.uk/gwas/rest/api/v2/associations?pubmed_id={p}&size=200&page={page}')
        if '_error' in j: err = j['_error']; break
        a = (j.get('_embedded') or {}).get('associations') or []
        for x in a:
            n += 1
            genes |= {str(g).upper() for g in x.get('mapped_genes') or []}
            traits |= set(x.get('reported_trait') or [])
        pg = j.get('page') or {}
        if not a or page + 1 >= int(pg.get('totalPages', 1) or 1): break
        page += 1; time.sleep(0.2)
    cache[p] = {'n': n, 'genes': sorted(genes), 'traits': sorted(traits)[:5], 'error': err}
    json.dump(cache, open(CACHE, 'w')); time.sleep(0.2)
c = collections.Counter()
def split(gs):
    out = set()
    for g in gs:
        for t in g.replace(' - ', ',').replace(';', ',').split(','):
            if t.strip(): out.add(t.strip().upper())
    return out
for sl, drug, outc, g, cls, gwas, ps in rows:
    incat = any(cache[p]['n'] for p in ps); ingene = any(g.upper() in split(cache[p]['genes']) for p in ps)
    reach = 'out of reach by text' if (cls.startswith('no PMC') or cls.startswith('PMC full text exists')) else 'readable'
    for key in (sl, 'all'):
        c[(key, 'items')] += 1; c[(key, 'publication in the catalog')] += incat; c[(key, 'gene in the catalog for it')] += ingene
        c[(key, reach)] += 1; c[(key, reach + ', gene in the catalog')] += ingene
        c[(key, 'GWAS-type publication')] += bool(gwas); c[(key, 'GWAS-type, gene in the catalog')] += bool(gwas) and ingene
for sl in ('2016', '2019', '2022', 'all'):
    print(sl, {k: c[(sl, k)] for k in ('items', 'GWAS-type publication', 'publication in the catalog', 'gene in the catalog for it', 'out of reach by text', 'out of reach by text, gene in the catalog', 'readable', 'readable, gene in the catalog')})
print('publications in the catalog:', sum(bool(v['n']) for v in cache.values()), 'of', len(cache), '| errors', sum(bool(v['error']) for v in cache.values()))
for p, v in sorted(cache.items()):
    if v['n']: print('  ', p, v['n'], 'rows |', v['traits'][:2], '|', len(v['genes']), 'genes')
