"""C1, step b1: title and abstract of every hit of the wide lane queries (cached)."""
import json, os, time, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
OUT = os.path.dirname(os.path.abspath(__file__))
sets = json.load(open(os.path.join(OUT, 'wide_sets.json')))
STORE = os.path.join(OUT, 'wide_abs.jsonl')
have = set()
if os.path.exists(STORE):
    for l in open(STORE):
        have.add(json.loads(l)['pmid'])
ids = sorted({p for v in sets.values() for p in v['ids']} - have)
print('distinct hits', len({p for v in sets.values() for p in v['ids']}), 'to fetch', len(ids), flush=True)
with open(STORE, 'a') as f:
    for i in range(0, len(ids), 200):
        chunk = ids[i:i+200]; xml = b''
        for k in range(4):
            try:
                xml = urllib.request.urlopen(urllib.request.Request('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi', data=urllib.parse.urlencode({'db': 'pubmed', 'id': ','.join(chunk), 'retmode': 'xml'}).encode(), headers={'User-Agent': 'python-urllib'}), timeout=120).read(); break
            except Exception as e:
                time.sleep(3 + 3 * k)
        try:
            root = ET.fromstring(xml)
        except Exception:
            continue
        for art in root.findall('.//PubmedArticle'):
            pmid = art.findtext('.//MedlineCitation/PMID')
            t = art.find('.//Article/ArticleTitle'); title = ''.join(t.itertext()) if t is not None else ''
            ab = ' '.join(''.join(a.itertext()) for a in art.findall('.//Abstract/AbstractText'))
            f.write(json.dumps({'pmid': pmid, 'title': title, 'abstract': ab, 'pt': [x.text for x in art.findall('.//PublicationType')],
                                'year': art.findtext('.//JournalIssue/PubDate/Year') or (art.findtext('.//JournalIssue/PubDate/MedlineDate') or '')[:4]}) + '\n')
        f.flush(); time.sleep(0.6)
        if (i // 200) % 20 == 0: print('fetched', i + len(chunk), flush=True)
print('done', flush=True)
