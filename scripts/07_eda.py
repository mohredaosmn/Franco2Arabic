"""EDA of the full dataset, organised around the TA notes and the course FAQ.

Streams dataset.csv in chunks (low RAM), runs regex detectors per document, and writes
results/eda_full.md + results/eda_full.json. Each detector = one "special case cluster" (TA note 6):
how often it occurs, so we can decide keep / convert by rule / drop.

    python scripts/07_eda.py                 # full file
    python scripts/07_eda.py --max_rows 20000
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import argparse
import hashlib
import json
import re
import unicodedata
from collections import Counter
from multiprocessing import Pool

import numpy as np
import pandas as pd

from franco2egy import config

AR_LETTER = re.compile(r"[ء-ي]")
AR_WORD = re.compile(r"\S*[ء-ي]\S*")
LATIN = re.compile(r"[A-Za-z]")
LATIN_WORD = re.compile(r"[A-Za-z][A-Za-z'\-]*")
URL = re.compile(r"(?:https?://|www\.)\S+|\S+@\S+\.\S+", re.I)
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍⃣]")
W_DIGIT = re.compile(r"[0-9]")
A_DIGIT = re.compile(r"[٠-٩]")
P_DIGIT = re.compile(r"[۰-۹]")                     # Persian digits
DIAC = re.compile(r"[ً-ْٰ]")
TATWEEL = re.compile("ـ")
INVISIBLE = re.compile(r"[​-‏‪-‮⁦-⁩­﻿]")
NBSP = re.compile("[    ]")
PRESENTATION = re.compile(r"[ﭐ-﷿ﹰ-﻿]")
PERSIAN = re.compile(r"[پچژڤگکیہے]")  # پ چ ژ ڤ گ ک ی ہ ے
ELONG = re.compile(r"([a-z])\1\1", re.I)
STANDALONE_NUM = re.compile(r"(?:^|(?<=[\s(\[\"]))\d+(?:[.,]\d+)*(?=$|[\s.,!?;:)\]\"%-])")
TABLE = re.compile(r"\|.*\|")
MULTISPACE = re.compile(r"  +")

MSA = {"الذي", "التي", "الذين", "هذا", "هذه", "ذلك", "تلك", "سوف", "لقد", "ليس", "ليست", "أيضا", "أيضاً",
       "حيث", "عندما", "يجب", "كيف", "ماذا", "لماذا", "هناك", "الآن", "إنه", "إنها", "لم", "لن", "قد"}
EGY = {"ده", "دي", "دول", "اللي", "مش", "عشان", "علشان", "إيه", "ايه", "كده", "كدا", "بتاع", "بتاعة", "بتاعت",
       "دلوقتي", "فين", "ازاي", "إزاي", "ليه", "عايز", "عايزة", "النهاردة", "بقى", "أوي", "اوي", "برضه", "زي",
       "هيكون", "بيكون", "كمان", "خالص", "حاجة"}
PUNCT_PAIRS = [(",", "،"), ("?", "؟"), (";", "؛"), ("%", "٪")]
QUOTES = "\"'«»“”‘’"


def doc_stats(f, e):
    c = Counter()
    c["docs"] += 1
    c["franco_chars"] += len(f)
    c["egy_chars"] += len(e)
    # ---- TA note 2: Arabic in Franco
    ar_f = AR_LETTER.findall(f)
    if ar_f:
        c["F_has_arabic"] += 1
        c["F_arabic_words"] += len(AR_WORD.findall(f))
        c["F_arabic_chars"] += len(ar_f)
    # ---- TA note 3 / FAQ Q1: Latin in Egyptian
    lat_e = LATIN_WORD.findall(e)
    if lat_e:
        c["E_has_latin"] += 1
        c["E_latin_words"] += len(lat_e)
        c["E_latin_chars"] += sum(map(len, lat_e))
    if URL.search(e):
        c["E_has_url_email"] += 1
    if URL.search(f):
        c["F_has_url_email"] += 1
    # ---- TA note 4: emoji
    if EMOJI.search(f):
        c["F_has_emoji"] += 1
    ee = EMOJI.findall(e)
    if ee:
        c["E_has_emoji"] += 1
        c["E_emoji_chars"] += len(ee)
    # ---- TA note 5 / FAQ Q5: digits
    wd, ad, pd_ = len(W_DIGIT.findall(e)), len(A_DIGIT.findall(e)), len(P_DIGIT.findall(e))
    c["E_western_digits"] += wd
    c["E_arabic_digits"] += ad
    c["E_persian_digits"] += pd_
    if wd:
        c["E_has_western_digits"] += 1
    if ad:
        c["E_has_arabic_digits"] += 1
    if wd and ad:
        c["E_mixed_digit_systems"] += 1
    if A_DIGIT.search(f):
        c["F_has_arabic_digits"] += 1
    nums = STANDALONE_NUM.findall(f)
    if nums:
        c["F_has_standalone_number"] += 1
        if not (wd or ad or pd_):
            c["F_number_but_E_no_digit"] += 1          # numbers written as words (TA note 6 example)
    # ---- FAQ Q6: punctuation
    for a, b in PUNCT_PAIRS:
        c[f"E_ascii_{a}"] += e.count(a)
        c[f"E_arabic_{b}"] += e.count(b)
        c[f"F_ascii_{a}"] += f.count(a)
    # ---- FAQ Q7: quotes
    for q in QUOTES:
        c[f"E_quote_{q}"] += e.count(q)
        c[f"F_quote_{q}"] += f.count(q)
    # ---- FAQ Q3: diacritics / tatweel (kept in the test)
    dc = len(DIAC.findall(e))
    c["E_diacritics"] += dc
    if dc:
        c["E_has_diacritics"] += 1
    tc = len(TATWEEL.findall(e))
    c["E_tatweel"] += tc
    if tc:
        c["E_has_tatweel"] += 1
    # ---- invisible / unusual characters (all count in CER)
    for name, rx in [("invisible", INVISIBLE), ("nbsp", NBSP), ("presentation_forms", PRESENTATION),
                     ("persian_letters", PERSIAN)]:
        k = len(rx.findall(e))
        c[f"E_{name}_chars"] += k
        if k:
            c[f"E_has_{name}"] += 1
        if rx.search(f):
            c[f"F_has_{name}"] += 1
    nfkc_e = unicodedata.normalize("NFKC", e)
    nfc_e = unicodedata.normalize("NFC", e)
    if nfkc_e != e:
        c["E_changed_by_NFKC"] += 1
        c["E_len_change_NFKC"] += abs(len(nfkc_e) - len(e))
    if nfc_e != e:
        c["E_changed_by_NFC"] += 1
    if "\r" in e or "\r" in f:
        c["has_CR"] += 1
    if "\t" in e or "\t" in f:
        c["has_tab"] += 1
    if TABLE.search(f) or TABLE.search(e):
        c["has_table_pipes"] += 1
    # ---- whitespace / layout (FAQ Q4, Q9, Q12: spaces and \n count in CER)
    if MULTISPACE.search(e):
        c["E_has_multispace"] += 1
    if MULTISPACE.search(f):
        c["F_has_multispace"] += 1
    if e != e.strip():
        c["E_leading_trailing_ws"] += 1
    if f != f.strip():
        c["F_leading_trailing_ws"] += 1
    lf, le = f.count("\n"), e.count("\n")
    c["F_newlines"] += lf
    c["E_newlines"] += le
    if lf == le:
        c["same_newline_count"] += 1
    if f.count("\n\n") == e.count("\n\n"):
        c["same_blank_line_count"] += 1
    if [bool(x.strip()) for x in f.split("\n")] == [bool(x.strip()) for x in e.split("\n")]:
        c["same_line_layout"] += 1
    # ---- Franco variation
    if re.search(r"[A-Z]", f):
        c["F_has_uppercase"] += 1
    if ELONG.search(f):
        c["F_has_elongation"] += 1
    if re.search(r"\bel-", f, re.I):
        c["F_has_el_hyphen"] += 1
    # ---- dialect: MSA vs Egyptian markers (rough)
    toks = e.split()
    m = sum(t.strip("،.؟!:؛\"'()") in MSA for t in toks)
    g = sum(t.strip("،.؟!:؛\"'()") in EGY for t in toks)
    if m >= 3 and m > 2 * g:
        c["E_mostly_MSA"] += 1
    ratio = len(e) / max(len(f), 1)
    return c, ratio, len(f), hashlib.md5(e.strip().encode()).hexdigest()[:16], \
        hashlib.md5(f.strip().lower().encode()).hexdigest()[:16]


def chunk_stats(rows):
    tot, ratios, flens, eh, fh = Counter(), [], [], [], []
    for f, e in rows:
        c, r, lf, he, hf = doc_stats(f, e)
        tot.update(c)
        ratios.append(r); flens.append(lf); eh.append(he); fh.append(hf)
    return tot, ratios, flens, eh, fh


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--path", default=str(config.RAW_DATASET))
    ap.add_argument("--max_rows", type=int, default=0)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()

    tot, ratios, flens, ehash, fhash = Counter(), [], [], [], []
    reader = pd.read_csv(a.path, dtype=str, keep_default_na=False, encoding="utf-8-sig",
                         chunksize=2000, nrows=a.max_rows or None)
    with Pool(a.workers) as pool:
        batch = []
        def flush():
            for c, r, fl, eh, fh in pool.map(chunk_stats, batch):
                tot.update(c); ratios.extend(r); flens.extend(fl); ehash.extend(eh); fhash.extend(fh)
            batch.clear()
        for k, ch in enumerate(reader, 1):
            batch.append(list(zip(ch["Franco"], ch["Egyptian"])))
            if len(batch) == a.workers * 2:
                flush()
                print(f"  {k * 2000} rows", flush=True)
        if batch:
            flush()

    N = tot["docs"]
    ratios = np.array(ratios)
    ecount = Counter(ehash)
    fcount = Counter(fhash)
    dup_e_rows = sum(v for v in ecount.values() if v > 1)
    pairs = Counter(zip(fhash, ehash))
    same_e_diff_f = sum(1 for (fh, eh), _ in pairs.items() if ecount[eh] > 1) - sum(1 for v in ecount.values() if v > 1)

    def pct(k):
        return f"{tot[k] / N:.2%}"

    R = dict(rows=N, counts=dict(tot),
             egy_over_franco_len_pct={p: float(np.percentile(ratios, p)) for p in [0.5, 1, 5, 25, 50, 75, 95, 99, 99.5]},
             franco_len_pct={p: float(np.percentile(flens, p)) for p in [1, 50, 99]},
             duplicate_egyptian_rows=dup_e_rows, distinct_franco_variants_sharing_an_egyptian=same_e_diff_f,
             duplicate_franco_rows=sum(v for v in fcount.values() if v > 1))
    md = ["# Full-dataset EDA (TA notes + FAQ)", "", f"rows: {N}", ""]
    md += ["## TA note 2 - Arabic in the Franco column", f"- docs with Arabic letters: {tot['F_has_arabic']} ({pct('F_has_arabic')}); "
           f"Arabic-script words: {tot['F_arabic_words']}", ""]
    md += ["## TA note 3 / FAQ Q1 - Latin in the Egyptian column",
           f"- docs with Latin words: {tot['E_has_latin']} ({pct('E_has_latin')}); Latin words: {tot['E_latin_words']}; "
           f"Latin chars = {tot['E_latin_chars'] / tot['egy_chars']:.3%} of Egyptian chars",
           f"- docs with URL/e-mail: Egyptian {tot['E_has_url_email']} ({pct('E_has_url_email')}), Franco {tot['F_has_url_email']}", ""]
    md += ["## TA note 4 - emoji", f"- docs with emoji: Franco {tot['F_has_emoji']} ({pct('F_has_emoji')}), "
           f"Egyptian {tot['E_has_emoji']} ({pct('E_has_emoji')})", ""]
    md += ["## TA note 5 / FAQ Q5 - digits in the Egyptian column",
           f"- Western digits {tot['E_western_digits']}, Arabic-Indic {tot['E_arabic_digits']}, Persian {tot['E_persian_digits']}",
           f"- docs with Western digits {pct('E_has_western_digits')}, with Arabic-Indic {pct('E_has_arabic_digits')}, mixed {pct('E_mixed_digit_systems')}",
           f"- Franco docs with a standalone number {pct('F_has_standalone_number')}; of all docs, number in Franco but no digit at all in Egyptian: "
           f"{tot['F_number_but_E_no_digit']} ({pct('F_number_but_E_no_digit')})", ""]
    md += ["## FAQ Q6 - punctuation in the Egyptian column (test uses the Arabic form)"]
    for x, y in PUNCT_PAIRS:
        md.append(f"- `{x}` {tot['E_ascii_' + x]} vs `{y}` {tot['E_arabic_' + y]}   (Franco `{x}`: {tot['F_ascii_' + x]})")
    md += ["", "## FAQ Q7 - quotes (test: same symbol in both columns)",
           "- Egyptian: " + ", ".join(f"`{q}` {tot['E_quote_' + q]}" for q in QUOTES),
           "- Franco:   " + ", ".join(f"`{q}` {tot['F_quote_' + q]}" for q in QUOTES), ""]
    md += ["## FAQ Q3 - diacritics / tatweel (kept in the test)",
           f"- docs with diacritics {pct('E_has_diacritics')} ({tot['E_diacritics'] / tot['egy_chars']:.3%} of chars); "
           f"tatweel {pct('E_has_tatweel')} ({tot['E_tatweel'] / tot['egy_chars']:.3%} of chars)", ""]
    md += ["## Invisible / unusual characters in the Egyptian column (count in CER, a model rarely produces them)"]
    for n in ["invisible", "nbsp", "presentation_forms", "persian_letters"]:
        md.append(f"- {n}: docs {pct('E_has_' + n)}, chars {tot['E_' + n + '_chars']}  (Franco docs: {tot['F_has_' + n]})")
    md += [f"- Egyptian changed by NFKC: {pct('E_changed_by_NFKC')} of docs ({tot['E_len_change_NFKC']} chars of length change); "
           f"by NFC: {pct('E_changed_by_NFC')}", f"- docs with \\r: {tot['has_CR']}, tab: {tot['has_tab']}, table pipes: {tot['has_table_pipes']}", ""]
    md += ["## Layout: spaces / newlines (FAQ Q4, Q9, Q12)",
           f"- same number of \\n in both columns: {pct('same_newline_count')}; same blank-line count: {pct('same_blank_line_count')}; "
           f"identical line layout (empty/non-empty per line): {pct('same_line_layout')}",
           f"- multiple spaces: Egyptian {pct('E_has_multispace')}, Franco {pct('F_has_multispace')}; "
           f"leading/trailing whitespace: Egyptian {pct('E_leading_trailing_ws')}, Franco {pct('F_leading_trailing_ws')}", ""]
    md += ["## Franco spelling variation",
           f"- uppercase {pct('F_has_uppercase')}, elongation (3+ repeats) {pct('F_has_elongation')}, `el-` hyphen style {pct('F_has_el_hyphen')}", ""]
    md += ["## Dialect", f"- docs that look mostly MSA (rough marker count): {tot['E_mostly_MSA']} ({pct('E_mostly_MSA')})", ""]
    md += ["## Lengths / alignment noise (FAQ Q13: extra sentences in the Arabic column)",
           "- Egyptian/Franco char-length ratio percentiles: " + ", ".join(
               f"p{k}={v:.2f}" for k, v in R["egy_over_franco_len_pct"].items()),
           f"- docs with ratio > 1.2: {(ratios > 1.2).mean():.2%}; < 0.6: {(ratios < 0.6).mean():.2%}", ""]
    md += ["## Duplicates (leakage risk for the dev split)",
           f"- rows whose Egyptian text occurs more than once: {dup_e_rows} ({dup_e_rows / N:.2%})",
           f"- rows whose Franco (lower-cased) occurs more than once: {R['duplicate_franco_rows']}", ""]
    config.RESULTS_DIR.mkdir(exist_ok=True)
    (config.RESULTS_DIR / "eda_full.md").write_text("\n".join(md), encoding="utf-8")
    (config.RESULTS_DIR / "eda_full.json").write_text(json.dumps(R, indent=1, ensure_ascii=False), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
