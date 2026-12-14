"""Average the weights of checkpoints that share one architecture and vocabulary
(e.g. two fine-tuning runs started from the same checkpoint). Usage:
  python scripts/08_average_checkpoints.py --out checkpoints/lstm_avg.pt checkpoints/a.pt checkpoints/b.pt
"""
import argparse

import torch

ap = argparse.ArgumentParser()
ap.add_argument("ckpts", nargs="+")
ap.add_argument("--out", required=True)
a = ap.parse_args()

states = [torch.load(p, map_location="cpu", weights_only=False) for p in a.ckpts]
base = states[0]
for p, s in zip(a.ckpts[1:], states[1:]):
    if s["cfg"] != base["cfg"] or s["tgt_vocab"] != base["tgt_vocab"] or s["src_vocab"] != base["src_vocab"]:
        raise SystemExit(f"{p}: different architecture or vocabulary; cannot average")
avg = {}
for k, v in base["model_state"].items():
    if v.is_floating_point():
        avg[k] = sum(s["model_state"][k].float() for s in states) / len(states)
        avg[k] = avg[k].to(v.dtype)
    else:
        avg[k] = v
out = {k: v for k, v in base.items() if k in ("cfg", "src_vocab", "tgt_vocab", "word_vocab")}
out["model_state"] = avg
out["extra"] = dict(name="average", averaged=a.ckpts)
torch.save(out, a.out)
print("saved", a.out, "from", len(states), "checkpoints")
