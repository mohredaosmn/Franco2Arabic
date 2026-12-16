"""Two-model ensemble by n-best rescoring.
The LSTM's beam search proposes up to `beam` candidates per piece; the Transformer scores each candidate
with one teacher-forced pass (no slow autoregressive decoding); the candidate with the best
lam * LSTM + (1 - lam) * Transformer length-normalised log-prob wins.
lam = 1 is the LSTM beam alone; lam = 0 lets the Transformer choose among the LSTM's candidates."""
import torch

from . import config
from .data import norm_franco
from .postprocess import to_test_format
from .segment import plan
from .torch_data import pad_seqs
from .vocab import char_word_ids


def _lp(L, alpha):
    return ((5 + L) / 6) ** alpha


def free_mps(dev, i, every=10):
    """Apple GPUs: buffers cached for every new tensor shape pile up until out-of-memory; release them."""
    if dev.type == "mps" and i % every == 0:
        torch.mps.empty_cache()


def split_docs(texts, max_chars=config.MAX_TRAIN_SRC_CHARS):
    """Same piece split as infer.transliterate."""
    plans = [plan(t, max_chars) for t in texts]
    pieces, slots = [], []
    for di, items in enumerate(plans):
        for ii, (kind, t) in enumerate(items):
            if kind == "t":
                n = norm_franco(t)
                if n:
                    pieces.append(n)
                    slots.append((di, ii))
    return plans, pieces, slots


@torch.no_grad()
def lstm_nbest(bundle, pieces, beam=8, alpha=0.6, batch_size=128):
    """Per piece: list of (candidate text, LSTM normalised log-prob), best first."""
    model, sv, tv, wv, dev = bundle["model"], bundle["sv"], bundle["tv"], bundle["wv"], bundle["device"]
    order = sorted(range(len(pieces)), key=lambda j: len(pieces[j]))
    cands = [None] * len(pieces)
    for s in range(0, len(order), batch_size):
        free_mps(dev, s // batch_size)
        ids = order[s:s + batch_size]
        batch = [pieces[j] for j in ids]
        src = pad_seqs([sv.encode(c) for c in batch]).to(dev)
        words = pad_seqs([char_word_ids(c, wv) for c in batch]).to(dev)
        lens = torch.tensor([len(c) for c in batch])
        outs = model.beam_decode(src, lens, words, beam=beam, alpha=alpha, nbest=True)
        for j, nb in zip(ids, outs):
            seen, lst = set(), []
            for sc, seq in nb:
                t = tv.decode(seq)
                if t not in seen:
                    seen.add(t)
                    lst.append((t, sc))
            cands[j] = lst
        if (s // batch_size) % 50 == 0:
            print(f"  lstm n-best {s + len(ids)}/{len(pieces)} pieces", flush=True)
    return cands


@torch.no_grad()
def tr_scores(bundle, pieces, cands, alpha=0.6, batch_size=256):
    """Transformer length-normalised log-prob of every candidate; same nesting as cands."""
    model, sv, tv, wv, dev = bundle["model"], bundle["sv"], bundle["tv"], bundle["wv"], bundle["device"]
    flat = [(pi, ci) for pi, lst in enumerate(cands) for ci in range(len(lst))]
    flat.sort(key=lambda x: len(pieces[x[0]]) + len(cands[x[0]][x[1]][0]))
    out = [[0.0] * len(lst) for lst in cands]
    for s in range(0, len(flat), batch_size):
        free_mps(dev, s // batch_size)
        chunk = flat[s:s + batch_size]
        srcs = [pieces[pi] for pi, _ in chunk]
        tgts = [tv.encode(cands[pi][ci][0]) for pi, ci in chunk]
        src = pad_seqs([sv.encode(c) for c in srcs]).to(dev)
        words = pad_seqs([char_word_ids(c, wv) for c in srcs]).to(dev)
        tin = pad_seqs([[config.SOS] + t for t in tgts]).to(dev)
        tout = pad_seqs([t + [config.EOS] for t in tgts]).to(dev)
        lens = torch.tensor([len(c) for c in srcs])
        with torch.autocast(dev.type, enabled=dev.type == "cuda"):
            logits = model(src, lens, tin, words)
        logp = torch.log_softmax(logits.float(), -1).gather(-1, tout.unsqueeze(-1)).squeeze(-1)
        tot = (logp * (tout != config.PAD)).sum(1).tolist()
        for (pi, ci), lp_, t in zip(chunk, tot, tgts):
            out[pi][ci] = lp_ / _lp(len(t) + 1, alpha)
        if (s // batch_size) % 200 == 0:
            print(f"  transformer scoring {s + len(chunk)}/{len(flat)} candidates", flush=True)
    return out


def combine(plans, slots, cands, tscores, lam, test_format=True):
    """Pick the best candidate per piece and re-join the documents."""
    outs = [[t if k == "s" else "" for k, t in items] for items in plans]
    for (di, ii), lst, ts in zip(slots, cands, tscores):
        best = max(range(len(lst)), key=lambda c: lam * lst[c][1] + (1 - lam) * ts[c])
        t = lst[best][0]
        outs[di][ii] = to_test_format(t) if test_format else t
    return ["".join(o).strip() for o in outs]
