import random

import torch
from torch.utils.data import DataLoader, Dataset

from . import config
from .vocab import char_word_ids


def pad_seqs(seqs, pad=config.PAD):
    L = max(len(s) for s in seqs)
    return torch.tensor([s + [pad] * (L - len(s)) for s in seqs], dtype=torch.long)


class PairDataset(Dataset):
    def __init__(self, src_texts, tgt_texts, src_vocab, tgt_vocab, word_vocab=None):
        self.src, self.tgt = list(src_texts), list(tgt_texts)
        self.sv, self.tv, self.wv = src_vocab, tgt_vocab, word_vocab
        self.lengths = [len(s) for s in self.src]

    def __len__(self):
        return len(self.src)

    def __getitem__(self, i):
        s = self.sv.encode(self.src[i])
        t = [config.SOS] + self.tv.encode(self.tgt[i]) + [config.EOS]
        w = char_word_ids(self.src[i], self.wv) if self.wv is not None else [config.PAD] * len(s)
        return s, t, w


def collate(batch):
    s, t, w = zip(*batch)
    src_len = torch.tensor([len(x) for x in s])
    t = list(t)
    return dict(src=pad_seqs(list(s)), src_len=src_len, words=pad_seqs(list(w)),
                tgt_in=pad_seqs([x[:-1] for x in t]), tgt_out=pad_seqs([x[1:] for x in t]))


def make_batches(lengths, batch_size, shuffle, seed):
    """Length-bucketed batches: shuffle, sort inside big chunks, split, shuffle batches."""
    rng = random.Random(seed)
    idx = list(range(len(lengths)))
    if shuffle:
        rng.shuffle(idx)
    chunk = batch_size * 50
    batches = []
    for i in range(0, len(idx), chunk):
        c = sorted(idx[i:i + chunk], key=lambda j: lengths[j])
        batches += [c[k:k + batch_size] for k in range(0, len(c), batch_size)]
    if shuffle:
        rng.shuffle(batches)
    return batches


def make_loader(ds, batch_size, shuffle, seed, num_workers=0):
    return DataLoader(ds, batch_sampler=make_batches(ds.lengths, batch_size, shuffle, seed),
                      collate_fn=collate, num_workers=num_workers)
