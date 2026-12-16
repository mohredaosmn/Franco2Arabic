"""Feature representations + two sequence-to-sequence architectures (character level).

Feature modes (the "input representation" of each Franco character):
  onehot   : fixed one-hot vector of the character (no learned embedding)
  embed    : trainable character embedding
  ngram    : character embedding + hashed char-bigram + char-trigram embeddings (fastText style)
  charword : character embedding concatenated with the embedding of the word containing it
Models:
  lstm        : BiLSTM encoder + LSTM decoder + Luong (general) attention
  transformer : pre-norm Transformer encoder-decoder
  ctc         : Transformer encoder + upsampling + CTC head (non-autoregressive)
  bilstm_ctc  : BiLSTM encoder + upsampling + CTC head (non-autoregressive)
"""
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.nn.utils.rnn import pack_padded_sequence, pad_packed_sequence

from . import config
from .config import EOS, PAD, SOS

FEATURES = ["onehot", "embed", "ngram", "charword"]


class Featurizer(nn.Module):
    def __init__(self, mode, src_V, d=128, word_V=0, word_d=64, n_buckets=65537):
        super().__init__()
        assert mode in FEATURES
        self.mode, self.V, self.B = mode, src_V, n_buckets
        if mode == "onehot":
            self.out_dim = src_V
            return
        self.emb = nn.Embedding(src_V, d, padding_idx=PAD)
        self.out_dim = d
        if mode == "ngram":
            self.bi = nn.Embedding(n_buckets, d)
            self.tri = nn.Embedding(n_buckets, d)
        if mode == "charword":
            self.wemb = nn.Embedding(word_V, word_d, padding_idx=PAD)
            self.out_dim = d + word_d

    def forward(self, src, words=None):
        if self.mode == "onehot":
            return F.one_hot(src, self.V).float()
        x = self.emb(src)
        if self.mode == "ngram":
            prev = F.pad(src[:, :-1], (1, 0), value=PAD)
            nxt = F.pad(src[:, 1:], (0, 1), value=PAD)
            h2 = (prev * self.V + src) % self.B
            h3 = ((prev * self.V + src) * self.V + nxt) % self.B
            x = x + self.bi(h2) + self.tri(h3)
        elif self.mode == "charword":
            x = torch.cat([x, self.wemb(words)], dim=-1)
        return x


def _cut(ids_batch):
    out = []
    for ids in ids_batch:
        r = []
        for i in ids:
            if i == EOS:
                break
            r.append(i)
        out.append(r)
    return out


class LSTMSeq2Seq(nn.Module):
    def __init__(self, feat, tgt_V, hid=256, layers=2, tgt_emb=128, dropout=0.2):
        super().__init__()
        self.feat, self.hid, self.layers = feat, hid, layers
        dp = dropout if layers > 1 else 0.0
        self.drop = nn.Dropout(dropout)
        self.enc = nn.LSTM(feat.out_dim, hid, layers, batch_first=True, bidirectional=True, dropout=dp)
        self.temb = nn.Embedding(tgt_V, tgt_emb, padding_idx=PAD)
        self.dec = nn.LSTM(tgt_emb, hid, layers, batch_first=True, dropout=dp)
        self.att_k = nn.Linear(2 * hid, hid, bias=False)
        self.comb = nn.Linear(3 * hid, hid)
        self.out = nn.Linear(hid, tgt_V)

    def encode(self, src, src_len, words):
        x = self.drop(self.feat(src, words))
        packed = pack_padded_sequence(x, src_len.cpu(), batch_first=True, enforce_sorted=False)
        o, (h, c) = self.enc(packed)
        o, _ = pad_packed_sequence(o, batch_first=True, total_length=src.size(1))

        def fold(s):  # (layers*2,B,H) -> (layers,B,H): sum both directions
            return s.reshape(self.layers, 2, s.size(1), self.hid).sum(1).contiguous()
        return o, src != PAD, (fold(h), fold(c))

    def attend(self, d, enc, mask):
        scores = torch.bmm(d, self.att_k(enc).transpose(1, 2))
        scores = scores.masked_fill(~mask.unsqueeze(1), torch.finfo(scores.dtype).min)
        ctx = torch.bmm(torch.softmax(scores, -1), enc)
        return torch.tanh(self.comb(torch.cat([d, ctx], -1)))

    def forward(self, src, src_len, tgt_in, words=None):
        enc, mask, state = self.encode(src, src_len, words)
        d, _ = self.dec(self.drop(self.temb(tgt_in)), state)
        return self.out(self.drop(self.attend(d, enc, mask)))

    @torch.no_grad()
    def greedy_decode(self, src, src_len, words=None, max_len=300):
        enc, mask, state = self.encode(src, src_len, words)
        B = src.size(0)
        tok = torch.full((B, 1), SOS, dtype=torch.long, device=src.device)
        done = torch.zeros(B, dtype=torch.bool, device=src.device)
        outs = []
        for _ in range(min(max_len, int(src.size(1) * 1.6) + 10)):
            d, state = self.dec(self.temb(tok), state)
            tok = self.out(self.attend(d, enc, mask)).argmax(-1)
            outs.append(tok)
            done |= tok.squeeze(1) == EOS
            if done.all():
                break
        return _cut(torch.cat(outs, 1).tolist())

    @torch.no_grad()
    def beam_decode(self, src, src_len, words=None, beam=4, alpha=0.6, max_len=300, nbest=False):
        """Batched beam search. Finished hypotheses are ranked by log-prob / ((5+len)/6)^alpha.
        nbest=True: per item, the `beam` best finished hypotheses as (normalised score, ids), best first."""
        enc, mask, (h, c) = self.encode(src, src_len, words)
        B, K, dev = src.size(0), beam, src.device
        enc, mask = enc.repeat_interleave(K, 0), mask.repeat_interleave(K, 0)
        h, c = h.repeat_interleave(K, 1), c.repeat_interleave(K, 1)
        tok = torch.full((B * K, 1), SOS, dtype=torch.long, device=dev)
        score = torch.full((B, K), float("-inf"), device=dev)
        score[:, 0] = 0.0
        seqs = [[[] for _ in range(K)] for _ in range(B)]
        fin = [[] for _ in range(B)]
        done = [False] * B
        T = min(max_len, int(src.size(1) * 1.6) + 10)
        for t in range(T):
            d, (h, c) = self.dec(self.temb(tok), (h, c))
            logp = torch.log_softmax(self.out(self.attend(d, enc, mask)).squeeze(1).float(), -1)
            V = logp.size(-1)
            cand = (score.view(-1, 1) + logp).view(B, K * V)
            top, idx = cand.topk(2 * K, -1)
            top, idx = top.tolist(), idx.tolist()
            new_score = torch.full((B, K), float("-inf"), device=dev)
            origin = list(range(B * K))
            new_tok = [EOS] * (B * K)
            new_seqs = [[[] for _ in range(K)] for _ in range(B)]
            for b in range(B):
                if done[b]:
                    continue
                k = 0
                for s, i in zip(top[b], idx[b]):
                    if s == float("-inf"):
                        break
                    o, w = divmod(i, V)
                    if w == EOS:
                        L = len(seqs[b][o]) + 1
                        fin[b].append((s / (((5 + L) / 6) ** alpha), seqs[b][o]))
                        continue
                    new_score[b, k] = s
                    origin[b * K + k] = b * K + o
                    new_tok[b * K + k] = w
                    new_seqs[b][k] = seqs[b][o] + [w]
                    k += 1
                    if k == K:
                        break
                if len(fin[b]) >= K:
                    best_alive = max(top[b]) / (((5 + t + 1) / 6) ** alpha) if alpha > 0 else max(top[b])
                    if max(f[0] for f in fin[b]) >= best_alive:
                        done[b] = True
                        new_score[b] = float("-inf")
            if all(done):
                break
            o = torch.tensor(origin, device=dev)
            h, c = h[:, o], c[:, o]
            score, seqs = new_score, new_seqs
            tok = torch.tensor(new_tok, device=dev).unsqueeze(1)
        out = []
        for b in range(B):
            if not fin[b]:   # nothing finished: best unfinished hypothesis
                L = len(seqs[b][0]) or 1
                fin[b].append((score[b, 0].item() / (((5 + L) / 6) ** alpha), seqs[b][0]))
            ranked = sorted(fin[b], key=lambda f: f[0], reverse=True)
            out.append(ranked[:K] if nbest else ranked[0][1])
        return out


class TransformerSeq2Seq(nn.Module):
    def __init__(self, feat, tgt_V, d_model=256, heads=4, enc_layers=3, dec_layers=3,
                 ff=1024, dropout=0.1, max_pos=512, emb_scale=True):
        super().__init__()
        # emb_scale=True multiplies token embeddings by sqrt(d_model) (~16-20x) while the learned
        # position embeddings stay ~N(0,1): position information is drowned out. Kept only so old
        # checkpoints load unchanged; new runs use emb_scale=False.
        self.feat, self.scale = feat, (d_model ** 0.5 if emb_scale else 1.0)
        self.in_proj = nn.Linear(feat.out_dim, d_model)
        self.pos = nn.Embedding(max_pos, d_model)
        self.temb = nn.Embedding(tgt_V, d_model, padding_idx=PAD)
        self.tpos = nn.Embedding(max_pos, d_model)
        self.drop = nn.Dropout(dropout)
        self.tr = nn.Transformer(d_model, heads, enc_layers, dec_layers, ff, dropout,
                                 batch_first=True, norm_first=True)
        self.out = nn.Linear(d_model, tgt_V)

    def encode(self, src, words):
        pad = src == PAD
        pos = torch.arange(src.size(1), device=src.device)
        x = self.drop(self.in_proj(self.feat(src, words)) * self.scale + self.pos(pos))
        return self.tr.encoder(x, src_key_padding_mask=pad), pad

    def decode(self, tgt_in, mem, pad):
        T = tgt_in.size(1)
        causal = torch.triu(torch.ones(T, T, dtype=torch.bool, device=tgt_in.device), 1)
        pos = torch.arange(T, device=tgt_in.device)
        y = self.drop(self.temb(tgt_in) * self.scale + self.tpos(pos))
        h = self.tr.decoder(y, mem, tgt_mask=causal, tgt_key_padding_mask=(tgt_in == PAD),
                            memory_key_padding_mask=pad)
        return self.out(h)

    def forward(self, src, src_len, tgt_in, words=None):
        mem, pad = self.encode(src, words)
        return self.decode(tgt_in, mem, pad)

    @torch.no_grad()
    def greedy_decode(self, src, src_len, words=None, max_len=300):
        mem, pad = self.encode(src, words)
        B = src.size(0)
        tgt = torch.full((B, 1), SOS, dtype=torch.long, device=src.device)
        done = torch.zeros(B, dtype=torch.bool, device=src.device)
        for _ in range(min(max_len, int(src.size(1) * 1.6) + 10)):
            nxt = self.decode(tgt, mem, pad)[:, -1].argmax(-1, keepdim=True)
            tgt = torch.cat([tgt, nxt], 1)
            done |= nxt.squeeze(1) == EOS
            if done.all():
                break
        return _cut(tgt[:, 1:].tolist())


class CTCModel(nn.Module):
    """Non-autoregressive: Transformer encoder over the Franco characters, each position upsampled to `up`
    slots (one Franco char can give several Arabic chars), more encoder layers on the upsampled sequence,
    then a CTC head over Arabic characters (blank = <pad>). Monotonic alignment, one parallel pass."""

    def __init__(self, feat, tgt_V, d_model=256, heads=4, enc_layers=6, up_layers=3, up=2, ff=1024,
                 dropout=0.1, max_pos=512):
        super().__init__()

        def stack(n):
            layer = nn.TransformerEncoderLayer(d_model, heads, ff, dropout, batch_first=True, norm_first=True)
            return nn.TransformerEncoder(layer, n, enable_nested_tensor=False)

        self.feat, self.up = feat, up
        self.in_proj = nn.Linear(feat.out_dim, d_model)
        self.pos = nn.Embedding(max_pos, d_model)
        self.enc = stack(enc_layers)
        self.norm1 = nn.LayerNorm(d_model)
        self.up_proj = nn.Linear(d_model, d_model * up)
        self.upos = nn.Embedding(max_pos * up, d_model)
        self.enc2 = stack(up_layers)
        self.norm2 = nn.LayerNorm(d_model)
        self.out = nn.Linear(d_model, tgt_V)
        self.drop = nn.Dropout(dropout)

    def logits(self, src, words=None):
        pad = src == PAD
        B, T = src.shape
        x = self.drop(self.in_proj(self.feat(src, words)) + self.pos(torch.arange(T, device=src.device)))
        x = self.up_proj(self.norm1(self.enc(x, src_key_padding_mask=pad))).view(B, T * self.up, -1)
        x = self.drop(x + self.upos(torch.arange(T * self.up, device=src.device)))
        upad = pad.repeat_interleave(self.up, 1)
        return self.out(self.norm2(self.enc2(x, src_key_padding_mask=upad))), upad

    def ctc_loss(self, src, src_len, tgt_out, words=None):
        """Per-sequence CTC loss and target lengths. tgt_out = target ids + EOS, padded (EOS is dropped)."""
        lg, upad = self.logits(src, words)
        lp = torch.log_softmax(lg.float(), -1).transpose(0, 1)          # (T, B, V)
        tlen = (tgt_out != PAD).sum(1) - 1
        tgt = tgt_out.masked_fill(tgt_out == EOS, PAD)
        ilen = (~upad).sum(1)
        loss = F.ctc_loss(lp, tgt, ilen, tlen, blank=PAD, reduction="none", zero_infinity=True)
        return loss, tlen.clamp(min=1).float()

    @torch.no_grad()
    def greedy_decode(self, src, src_len, words=None, max_len=None):
        lg, upad = self.logits(src, words)
        out = []
        for row in lg.argmax(-1).masked_fill(upad, PAD).tolist():
            r, prev = [], PAD
            for i in row:
                if i != prev and i not in (PAD, SOS, EOS):
                    r.append(i)
                prev = i
            out.append(r)
        return out


class BiLSTMCTC(nn.Module):
    """Non-autoregressive BiLSTM: BiLSTM layers over the Franco characters, each position upsampled to `up`
    slots before the last layer, then a CTC head (blank = <pad>). The alignment is monotonic, so it cannot jump
    over or repeat source words the way attention can.
    Every layer is pre-LayerNorm + residual: a plain 4-layer stack stayed on the all-blank CTC plateau
    (CER 0.9 on 128 memorised rows after 600 steps; with norm + residual 0.01 after 100 steps)."""

    def __init__(self, feat, tgt_V, hid=512, layers=4, up=2, dropout=0.2):
        super().__init__()
        self.feat, self.up = feat, up
        self.drop = nn.Dropout(dropout)
        self.in_proj = nn.Linear(feat.out_dim, 2 * hid)
        self.rnns = nn.ModuleList(nn.LSTM(2 * hid, hid, 1, batch_first=True, bidirectional=True)
                                  for _ in range(layers))
        self.norms = nn.ModuleList(nn.LayerNorm(2 * hid) for _ in range(layers))
        self.up_proj = nn.Linear(2 * hid, 2 * hid * up)
        self.norm_out = nn.LayerNorm(2 * hid)
        self.out = nn.Linear(2 * hid, tgt_V)

    def logits(self, src, words=None):
        pad = src == PAD
        B, T = src.shape
        lens = (~pad).sum(1).cpu()
        x = self.drop(self.in_proj(self.feat(src, words)))
        for i, (rnn, norm) in enumerate(zip(self.rnns, self.norms)):
            if i == len(self.rnns) - 1:
                x, lens = self.up_proj(x).reshape(B, T * self.up, -1), lens * self.up
            o, _ = rnn(pack_padded_sequence(norm(x), lens, batch_first=True, enforce_sorted=False))
            x = x + self.drop(pad_packed_sequence(o, batch_first=True, total_length=x.size(1))[0])
        return self.out(self.drop(self.norm_out(x))), pad.repeat_interleave(self.up, 1)

    ctc_loss = CTCModel.ctc_loss
    greedy_decode = CTCModel.greedy_decode


def build_model(cfg, src_V, tgt_V, word_V):
    feat = Featurizer(cfg["features"], src_V, d=cfg.get("emb_dim", 128), word_V=word_V)
    if cfg["model"] == "lstm":
        return LSTMSeq2Seq(feat, tgt_V, hid=cfg.get("hid", 256), layers=cfg.get("layers", 2),
                           dropout=cfg.get("dropout", 0.2))
    if cfg["model"] == "transformer":
        return TransformerSeq2Seq(feat, tgt_V, d_model=cfg.get("d_model", 256),
                                  heads=cfg.get("heads", 4), enc_layers=cfg.get("enc_layers", 3),
                                  dec_layers=cfg.get("dec_layers", 3), ff=cfg.get("ff", 1024),
                                  dropout=cfg.get("dropout", 0.1), emb_scale=cfg.get("emb_scale", True))
    if cfg["model"] == "ctc":
        return CTCModel(feat, tgt_V, d_model=cfg.get("d_model", 256), heads=cfg.get("heads", 4),
                        enc_layers=cfg.get("enc_layers", 6), up_layers=cfg.get("up_layers", 3),
                        up=cfg.get("up", 2), ff=cfg.get("ff", 1024), dropout=cfg.get("dropout", 0.1))
    if cfg["model"] == "bilstm_ctc":
        return BiLSTMCTC(feat, tgt_V, hid=cfg.get("hid", 512), layers=cfg.get("layers", 4),
                         up=cfg.get("up", 2), dropout=cfg.get("dropout", 0.2))
    raise ValueError(cfg["model"])
