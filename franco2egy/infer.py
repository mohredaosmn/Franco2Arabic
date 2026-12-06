"""Inference: normalisation -> chunking -> batched greedy decoding -> re-joining."""
import torch

from . import config
from .data import norm_franco
from .models import build_model
from .torch_data import pad_seqs
from .vocab import Vocab, char_word_ids


def get_device():
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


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


def chunk_text(text, max_chars=config.CHUNK_CHARS):
    chunks, cur = [], ""
    for w in text.split(" "):
        if cur and len(cur) + 1 + len(w) > max_chars:
            chunks.append(cur)
            cur = w
        else:
            cur = w if not cur else cur + " " + w
    if cur:
        chunks.append(cur)
    return chunks


@torch.no_grad()
def transliterate(bundle, texts, batch_size=128, max_chars=config.CHUNK_CHARS):
    model, sv, tv, wv, dev = bundle["model"], bundle["sv"], bundle["tv"], bundle["wv"], bundle["device"]
    model.eval()
    chunks, owner = [], []
    for i, t in enumerate(texts):
        for c in chunk_text(norm_franco(t), max_chars):
            chunks.append(c)
            owner.append(i)
    order = sorted(range(len(chunks)), key=lambda j: len(chunks[j]))
    decoded = [""] * len(chunks)
    for s in range(0, len(order), batch_size):
        ids = order[s:s + batch_size]
        batch = [chunks[j] for j in ids]
        src = pad_seqs([sv.encode(c) for c in batch]).to(dev)
        words = pad_seqs([char_word_ids(c, wv) for c in batch]).to(dev)
        lens = torch.tensor([len(c) for c in batch])
        for j, out in zip(ids, model.greedy_decode(src, lens, words)):
            decoded[j] = tv.decode(out)
    results = [[] for _ in texts]
    for o, d in zip(owner, decoded):
        results[o].append(d)
    return [" ".join(r) for r in results]
