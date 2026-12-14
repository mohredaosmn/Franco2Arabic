"""Inference: split document into sentence/clause pieces -> batched greedy decoding -> re-join
using the ORIGINAL separators (spaces / newlines are preserved)."""
import os
import torch

from . import config
from .data import norm_franco
from .models import build_model
from .postprocess import to_test_format
from .segment import plan
from .torch_data import pad_seqs
from .vocab import Vocab, char_word_ids


def get_device():
    """cuda (NVIDIA) > mps (Apple Silicon) > cpu. Force one with: export FRANCO_DEVICE=cpu"""
    forced = os.environ.get("FRANCO_DEVICE")
    if forced:
        return torch.device(forced)
    if torch.cuda.is_available():
        return torch.device("cuda")
    if getattr(torch.backends, "mps", None) is not None and torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


def save_checkpoint(path, model, cfg, sv, tv, wv, extra=None):
    torch.save({"cfg": cfg, "model_state": model.state_dict(), "src_vocab": sv.itos,
                "tgt_vocab": tv.itos, "word_vocab": wv.itos, "extra": extra or {}}, path)


def load_bundle(path, device=None):
    device = device or get_device()
    ck = torch.load(path, map_location=device)
    sv, tv, wv = Vocab(ck["src_vocab"]), Vocab(ck["tgt_vocab"]), Vocab(ck["word_vocab"])
    model = build_model(ck["cfg"], len(sv), len(tv), len(wv)).to(device)
    model.load_state_dict(ck["model_state"])
    model.eval()
    return dict(model=model, sv=sv, tv=tv, wv=wv, cfg=ck["cfg"], device=device, extra=ck.get("extra", {}))


@torch.no_grad()
def transliterate(bundle, texts, batch_size=128, max_chars=config.MAX_TRAIN_SRC_CHARS, test_format=True,
                  beam=1, alpha=0.6):
    """test_format: put the output in the hidden-test format (Arabic digits/punctuation, no Latin, no emoji);
    see postprocess.py. beam > 1: beam search (models with beam_decode), else greedy."""
    model, sv, tv, wv, dev = bundle["model"], bundle["sv"], bundle["tv"], bundle["wv"], bundle["device"]
    model.eval()
    plans = [plan(t, max_chars) for t in texts]
    pieces, slots = [], []
    for di, items in enumerate(plans):
        for ii, (kind, t) in enumerate(items):
            if kind == "t":
                n = norm_franco(t)
                if n:
                    pieces.append(n)
                    slots.append((di, ii))
    order = sorted(range(len(pieces)), key=lambda j: len(pieces[j]))
    decoded = [""] * len(pieces)
    for s in range(0, len(order), batch_size):
        ids = order[s:s + batch_size]
        batch = [pieces[j] for j in ids]
        src = pad_seqs([sv.encode(c) for c in batch]).to(dev)
        words = pad_seqs([char_word_ids(c, wv) for c in batch]).to(dev)
        lens = torch.tensor([len(c) for c in batch])
        if beam > 1 and hasattr(model, "beam_decode"):
            outs_b = model.beam_decode(src, lens, words, beam=beam, alpha=alpha)
        else:
            outs_b = model.greedy_decode(src, lens, words)
        for j, out in zip(ids, outs_b):
            decoded[j] = to_test_format(tv.decode(out)) if test_format else tv.decode(out)
    outs = [[t if k == "s" else "" for k, t in items] for items in plans]
    for (di, ii), d in zip(slots, decoded):
        outs[di][ii] = d
    return ["".join(o).strip() for o in outs]          # references never start/end with whitespace
