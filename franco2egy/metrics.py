"""CER / WER / exact match (corpus level). Both sides are passed through norm_arabic
(NFKC + whitespace collapse) first; no diacritic/letter folding is applied."""
from rapidfuzz.distance import Levenshtein

from .data import norm_arabic


def evaluate(refs, hyps):
    refs = [norm_arabic(r) for r in refs]
    hyps = [norm_arabic(h) for h in hyps]
    ce = sum(Levenshtein.distance(r, h) for r, h in zip(refs, hyps))
    cn = sum(len(r) for r in refs)
    we = sum(Levenshtein.distance(r.split(), h.split()) for r, h in zip(refs, hyps))
    wn = sum(len(r.split()) for r in refs)
    em = sum(r == h for r, h in zip(refs, hyps))
    n = max(len(refs), 1)
    return {"CER": ce / max(cn, 1), "WER": we / max(wn, 1), "exact_match": em / n,
            "n_examples": len(refs), "char_edits": ce, "ref_chars": cn,
            "word_edits": we, "ref_words": wn}


def row_cer(ref, hyp):
    ref, hyp = norm_arabic(ref), norm_arabic(hyp)
    return Levenshtein.distance(ref, hyp) / max(len(ref), 1)
