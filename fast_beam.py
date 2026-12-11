import re
import sys
import time
import types
import unicodedata

import pandas as pd
import torch

from franco2egy.config import EOS, SOS
from franco2egy.infer import load_bundle, transliterate
from franco2egy.metrics import evaluate

BEAM = int(sys.argv[1]) if len(sys.argv) > 1 else 4
ALPHA = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0   # length normalisation
N_DOCS = int(sys.argv[3]) if len(sys.argv) > 3 else 100


def norm(s):
    return re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(s))).strip()


@torch.no_grad()
def beam_decode(self, src, src_len, words=None, max_len=300):
    assert src.size(0) == 1, "beam decoding expects one piece at a time"
    enc, mask, (h0, c0) = self.encode(src, src_len, words)
    cap = min(max_len, int(src.size(1) * 1.6) + 10)
    dev = src.device
    beams = [dict(score=0.0, seq=[], tok=SOS, h=h0, c=c0)]
    finished = []   # (length-normalised score, token list)

    for _ in range(cap):
        candidates = []
        for b in beams:
            tok = torch.tensor([[b["tok"]]], dtype=torch.long, device=dev)
            d, (h, c) = self.dec(self.temb(tok), (b["h"], b["c"]))
            logp = torch.log_softmax(self.out(self.attend(d, enc, mask))[:, -1, :], dim=-1)[0]
            vals, idx = logp.topk(BEAM)
            for v, i in zip(vals.tolist(), idx.tolist()):
                candidates.append((b["score"] + v, b, i, h, c))

        candidates.sort(key=lambda x: x[0], reverse=True)
        beams = []
        for score, parent, i, h, c in candidates:
            if i == EOS:
                n = max(len(parent["seq"]), 1)
                finished.append((score / n ** ALPHA, parent["seq"]))
            else:
                beams.append(dict(score=score, seq=parent["seq"] + [i], tok=i, h=h, c=c))
            if len(beams) == BEAM:
                break
        if not beams or len(finished) >= BEAM:
            break

    for b in beams:   # hypotheses that hit the cap without an end token
        n = max(len(b["seq"]), 1)
        finished.append((b["score"] / n ** ALPHA, b["seq"]))

    best = max(finished, key=lambda x: x[0])[1]
    return [best]


bundle = load_bundle("checkpoints/best_model.pt")
model = bundle["model"]

df = pd.read_csv("results/m2_final_lstm_ngram_dev_doc_predictions.csv",
                 dtype=str, keep_default_na=False, encoding="utf-8-sig")
sub = df.sample(min(N_DOCS, len(df)), random_state=0).reset_index(drop=True)
franco = sub["Franco"].tolist()
refs = [norm(x) for x in sub["Egyptian"]]
saved = [norm(x) for x in sub["pred"]]

# Reproduction check with the original greedy decoder
check = [norm(x) for x in transliterate(bundle, franco[:5], batch_size=1, max_chars=160)]
print("Reproduction check (5 docs):", sum(a == b for a, b in zip(check, saved[:5])), "of 5")

model.greedy_decode = types.MethodType(beam_decode, model)
start = time.time()
beam_out = [norm(x) for x in transliterate(bundle, franco, batch_size=1, max_chars=160)]
print(f"Beam {BEAM} (alpha {ALPHA}) took {time.time() - start:.0f} seconds for {len(franco)} docs")

print(f"\nBEAM = {BEAM}, ALPHA = {ALPHA}, documents = {len(franco)}")
for name, hyps in [("saved", saved), ("beam", beam_out)]:
    r = evaluate(refs, hyps)
    print(f"{name:6s} CER {r['CER']:.4f}  WER {r['WER']:.4f}  accuracy {1 - r['CER']:.4f}")

pd.DataFrame({"ID": sub["ID"], "saved": saved, "beam": beam_out}).to_csv(
    f"beam_compare_b{BEAM}_a{ALPHA}.csv", index=False, encoding="utf-8-sig")
print(f"Wrote beam_compare_b{BEAM}_a{ALPHA}.csv")