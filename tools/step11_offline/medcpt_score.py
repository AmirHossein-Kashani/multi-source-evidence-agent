"""C1, step b2: MedCPT cross-encoder score of every candidate abstract of every question."""
import json, os, sys, time, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cands import questions, abstracts, OUT
from transformers import AutoTokenizer, AutoModelForSequenceClassification
tok = AutoTokenizer.from_pretrained("ncbi/MedCPT-Cross-Encoder"); model = AutoModelForSequenceClassification.from_pretrained("ncbi/MedCPT-Cross-Encoder").eval()
dev = 'cuda' if torch.cuda.is_available() else 'cpu'; model.to(dev)
torch.set_num_threads(int(os.environ.get('SLURM_CPUS_PER_TASK', '4')))
A = abstracts(); out = {}; t0 = time.time(); n = 0
for q in questions():
    query = f"{q['drug']} {q['outcome']} pharmacogenetics genetic variants"
    ids = [p for p in q['A'] + q['B'] if p in A]
    scores = {}
    for i in range(0, len(ids), 32):
        b = ids[i:i+32]
        enc = tok([[query, (A[p]['title'] + ' ' + A[p]['abstract'])[:4000]] for p in b], truncation=True, padding=True, max_length=512, return_tensors='pt').to(dev)
        with torch.no_grad():
            s = model(**enc).logits.squeeze(-1).tolist()
        for p, v in zip(b, s if isinstance(s, list) else [s]): scores[p] = float(v)
    out[f"{q['slice']}:{q['id']}"] = scores; n += len(ids)
    print(q['slice'], q['id'], len(ids), f'{time.time()-t0:.0f}s', flush=True)
    json.dump(out, open(os.path.join(OUT, 'medcpt_scores.json'), 'w'))
print('pairs', n, 'done', flush=True)
