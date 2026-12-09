import json
from collections import Counter

from . import config


class Vocab:
    def __init__(self, itos):
        self.itos = list(itos)
        self.stoi = {t: i for i, t in enumerate(self.itos)}

    def __len__(self):
        return len(self.itos)

    @classmethod
    def build_chars(cls, texts, min_count=1):
        c = Counter()
        for t in texts:
            c.update(t)
        return cls(config.SPECIALS + sorted(ch for ch, n in c.items() if n >= min_count))

    @classmethod
    def build_words(cls, texts, min_count=config.WORD_MIN_COUNT, max_size=config.MAX_WORD_VOCAB):
        c = Counter()
        for t in texts:
            c.update(t.split())
        words = [w for w, n in c.most_common(max_size) if n >= min_count]
        return cls(config.SPECIALS + words)

    def encode(self, text, add_eos=False):
        ids = [self.stoi.get(ch, config.UNK) for ch in text]
        return ids + [config.EOS] if add_eos else ids

    def decode(self, ids):
        out = []
        for i in ids:
            if i == config.EOS:
                break
            if i >= len(config.SPECIALS):
                out.append(self.itos[i])
        return "".join(out)


def char_word_ids(text, word_vocab):
    """For each character of `text`, the id of the word it belongs to (UNK if rare, PAD for spaces)."""
    ids = []
    for w_i, w in enumerate(text.split(" ")):
        if w_i:
            ids.append(config.PAD)
        wid = word_vocab.stoi.get(w, config.UNK)
        ids.extend([wid] * len(w))
    return ids


def save_vocabs(path, src, tgt, word):
    path.write_text(json.dumps({"src": src.itos, "tgt": tgt.itos, "word": word.itos},
                               ensure_ascii=False), encoding="utf-8")


def load_vocabs(path):
    d = json.loads(path.read_text(encoding="utf-8"))
    return Vocab(d["src"]), Vocab(d["tgt"]), Vocab(d["word"])
