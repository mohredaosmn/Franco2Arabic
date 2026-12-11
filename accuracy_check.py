import re

import pandas as pd

df = pd.read_csv("data/processed/train_segments.csv", dtype=str, keep_default_na=False)
src_len = df["src"].str.len().clip(lower=1)
tgt_len = df["tgt"].str.len()
ratio = tgt_len / src_len

arabic = re.compile(r"[\u0600-\u06FF]")
letters = re.compile(r"[A-Za-z\u0600-\u06FF]")
arabic_in_src = df["src"].map(lambda s: bool(arabic.search(s)))
no_arabic_tgt = ~df["tgt"].map(lambda s: bool(arabic.search(s)))
no_letters_tgt = ~df["tgt"].map(lambda s: bool(letters.search(s)))

checks = {
    "ratio < 0.5": ratio < 0.5,
    "ratio > 1.5": ratio > 1.5,
    "source has Arabic script": arabic_in_src,
    "target has no Arabic letters": no_arabic_tgt,
    "target has no letters at all": no_letters_tgt,
}
print("Total segments:", len(df))
for name, mask in checks.items():
    print(f"{name:32s} {int(mask.sum()):7d}  {mask.mean():.4f}")
print("Median ratio:", round(ratio.median(), 3))