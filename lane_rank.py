"""A local order for the hits of the discovery lane (docs/IDEAS_FROM_LITERATURE.md, candidate C1).

PubMed's relevance order is not stable from call to call, and "the first 30" of it is a random
choice from a hit set that is itself stable (docs/HOLDOUT_PLAN.md 13.6). With
AMG_DISCOVERY_WIDE the lane takes every hit of its queries (stable sort by date) and this
module orders them. No model call: six yes/no features of title and abstract, one point each.

  1  the drug is named in the title
  2  a word of the outcome is in the title
  3  a genetics word is in the title
  4  a variant is named in title or abstract (rs number, star allele, HLA allele)
  5  the abstract holds an association statistic (odds ratio, hazard ratio, p value,
     confidence interval, "genome-wide")
  6  the abstract (with the title) names the drug and a word of the outcome

The features and their equal weights were written down before the first count on any slice
and were not changed after it. Ties keep the order of the input (lane A before lane B, newest
first).
"""
import re
from typing import Dict, List

GENETICS = re.compile(r"polymorphism|genotyp|pharmacogen|variant|allele|\bSNPs?\b|genetic|genom|"
                      r"\bHLA\b|\bgenes?\b", re.I)
VARIANT = re.compile(r"\brs\d{3,}|\*\d{1,2}\b|HLA-[A-Z]+\d*", re.I)
STATISTIC = re.compile(r"odds ratio|\bOR\s*[=:(]|hazard ratio|p\s*[<=]\s*0?\.\d|95%\s*CI|genome-wide",
                       re.I)


def _words(text: str) -> set:
    return set(re.findall(r"[a-z]{5,}", str(text or "").lower()))


def word_score(drug: str, outcome: str, title: str, abstract: str) -> int:
    """0 to 6: how much title and abstract look like a genetic study of this drug and outcome."""
    title, abstract = str(title or ""), str(abstract or "")
    drug = str(drug or "").strip().lower()
    out_words = _words(outcome)
    both = (title + " " + abstract).lower()
    return sum((
        bool(drug) and drug in title.lower(),
        bool(out_words & _words(title)),
        bool(GENETICS.search(title)),
        bool(VARIANT.search(title + " " + abstract)),
        bool(STATISTIC.search(abstract)),
        bool(drug) and drug in both and bool(out_words & _words(abstract)),
    ))


def rank_hits(drug: str, outcome: str, hits: List[Dict]) -> List[Dict]:
    """The hits (records with `title` and `abstract`) ordered by word score; equal scores keep
    their input order. Each record gains `lane_score`."""
    scored = []
    for pos, h in enumerate(hits):
        h = dict(h, lane_score=word_score(drug, outcome, h.get("title", ""), h.get("abstract", "")))
        scored.append((-h["lane_score"], pos, h))
    scored.sort(key=lambda x: (x[0], x[1]))
    return [h for _, _, h in scored]
