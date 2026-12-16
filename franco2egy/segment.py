"""Cut long documents into short sentence/clause pairs.

Training rows are whole documents (median ~2000 chars). Both sides keep the same punctuation, so we
  1) split both sides into sentences (. ! ? ؟ … and newlines),
  2) align the units with a length-based dynamic program (Gale & Church 1993 style; keep a
     high-confidence same-position prefix when unit counts differ),
  3) re-split over-long pairs at clause punctuation (, ، ; ؛ :) and align again.
Uses ONLY the provided training pairs. Also provides the inference-time splitter that keeps the
original separators (so newlines/spacing of the input survive in the output)."""
import math
import re
from collections import Counter

from . import config
from .data import norm_arabic, norm_franco

L1 = re.compile(r"(?<=[.!?\u061F\u2026])\s+|\s*\n\s*")      # sentence boundaries
L2 = re.compile(r"(?<=[,\u060C;\u061B:])\s+")                # clause boundaries

# (src units, tgt units) -> prior probability of each alignment bead
_BEADS = [((1, 1), 0.89), ((1, 0), 0.0099), ((0, 1), 0.0099),
          ((2, 1), 0.089), ((1, 2), 0.089), ((2, 2), 0.011)]
_BEADS = [(b, -math.log(p)) for b, p in _BEADS]
_EQUAL_COUNT_RATIO_BOUNDS = (0.6, 1.6)
_EQUAL_COUNT_MAX_IMPLAUSIBLE_FRACTION = 0.1


def split_units(text, pattern):
    """Return (units, separators); len(separators) == len(units) - 1."""
    units, seps, last = [], [], 0
    for m in pattern.finditer(text):
        units.append(text[last:m.start()])
        seps.append(m.group())
        last = m.end()
    units.append(text[last:])
    return units, seps


def _cost(l1, l2, c, prior_cost):
    if l1 == 0 or l2 == 0:
        return prior_cost + 3.0
    delta = (l2 - l1 * c) / math.sqrt(l1 * c * 6.8)
    p = math.erfc(abs(delta) / math.sqrt(2))
    return prior_cost - math.log(max(p, 1e-9))


def _align(a, b):
    n, m = len(a), len(b)
    la, lb = [0], [0]
    for x in a:
        la.append(la[-1] + len(x))
    for x in b:
        lb.append(lb[-1] + len(x))
    c = max(lb[-1], 1) / max(la[-1], 1)
    INF = float("inf")
    band = abs(n - m) + 8
    dp = [[INF] * (m + 1) for _ in range(n + 1)]
    bp = [[None] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0
    for i in range(n + 1):
        for j in range(max(0, i - band), min(m, i + band) + 1):
            if i == 0 and j == 0:
                continue
            best, arg = INF, None
            for (di, dj), pc in _BEADS:
                pi, pj = i - di, j - dj
                if pi < 0 or pj < 0 or dp[pi][pj] == INF:
                    continue
                cst = dp[pi][pj] + _cost(la[i] - la[pi], lb[j] - lb[pj], c, pc)
                if cst < best:
                    best, arg = cst, (pi, pj)
            dp[i][j], bp[i][j] = best, arg
    beads, i, j = [], n, m
    while (i, j) != (0, 0):
        pi, pj = bp[i][j]
        beads.append((pi, i, pj, j))
        i, j = pi, pj
    return beads[::-1], c


def _aligned_pairs(a, b, stats, tag, filter_low_confidence=False):
    a = [x for x in a if x.strip()]
    b = [x for x in b if x.strip()]
    if not a or not b:
        return []
    if len(a) == len(b):
        c = max(sum(map(len, b)), 1) / max(sum(map(len, a)), 1)
        ratios = []
        for source, target in zip(a, b):
            lf, le = len(norm_franco(source)), len(norm_arabic(target))
            if lf >= 2 and le >= 2:
                ratios.append(le / (lf * c))
        implausible = sum(
            not _EQUAL_COUNT_RATIO_BOUNDS[0] <= ratio <= _EQUAL_COUNT_RATIO_BOUNDS[1]
            for ratio in ratios
        )
        if (filter_low_confidence and ratios
                and implausible / len(ratios) > _EQUAL_COUNT_MAX_IMPLAUSIBLE_FRACTION):
            stats[tag + "dropped_low_confidence_equal_count"] += 1
            stats[tag + "dropped_low_confidence_equal_count_units"] += len(a)
            return []
        stats[tag + "equal_unit_count"] += 1
        beads = [(k, k + 1, k, k + 1) for k in range(len(a))]
    else:
        c = max(sum(map(len, b)), 1) / max(sum(map(len, a)), 1)
        common = min(len(a), len(b))
        prefix_lengths = [
            (len(norm_franco(a[k])), len(norm_arabic(b[k])))
            for k in range(common)
        ]
        plausible_prefix_pairs = sum(
            lf >= 2 and le >= 2 and 0.4 <= le / (lf * c) <= 2.5
            for lf, le in prefix_lengths
        )
        if plausible_prefix_pairs >= math.ceil(common * 0.9):
            stats[tag + "prefix_aligned"] += 1
            stats[tag + "dropped_insert_delete"] += abs(len(a) - len(b))
            beads = [(k, k + 1, k, k + 1) for k in range(common)]
        else:
            stats[tag + "dp_aligned"] += 1
            beads, c = _align(a, b)
    out = []
    for i0, i1, j0, j1 in beads:
        if i1 == i0 or j1 == j0:
            stats[tag + "dropped_insert_delete"] += 1
            continue
        sf, se = " ".join(a[i0:i1]), " ".join(b[j0:j1])
        lf, le = len(norm_franco(sf)), len(norm_arabic(se))
        if lf < 2 or le < 2 or not (0.4 <= le / (lf * c) <= 2.5):
            stats[tag + "dropped_length_ratio"] += 1
            continue
        out.append((sf, se))
    return out


def segment_pair(franco, egyptian, max_src=config.MAX_TRAIN_SRC_CHARS,
                 max_tgt=config.MAX_TRAIN_TGT_CHARS, stats=None, filter_low_confidence=False):
    """Return a list of aligned (franco_segment, egyptian_segment) pairs (raw, un-normalised)."""
    stats = stats if stats is not None else Counter()
    stats["documents"] += 1
    fu, _ = split_units(franco, L1)
    eu, _ = split_units(egyptian, L1)
    out = []
    for sf, se in _aligned_pairs(fu, eu, stats, "L1_", filter_low_confidence):
        if len(norm_franco(sf)) <= max_src and len(norm_arabic(se)) <= max_tgt:
            out.append((sf, se))
            continue
        f2, _ = split_units(sf, L2)
        e2, _ = split_units(se, L2)
        for sf2, se2 in _aligned_pairs(f2, e2, stats, "L2_", filter_low_confidence):
            if len(norm_franco(sf2)) <= max_src and len(norm_arabic(se2)) <= max_tgt:
                out.append((sf2, se2))
            else:
                stats["dropped_too_long"] += 1
    stats["pairs_kept"] += len(out)
    return out


# ------------------------------------------------------------------ inference side
def _pieces(u, max_chars, level=0):
    if len(u) <= max_chars:
        return [("t", u)]
    if level == 0:
        parts, seps = split_units(u, L2)
        if len(parts) > 1:
            out = []
            for i, p in enumerate(parts):
                out += _pieces(p, max_chars, 1)
                if i < len(seps):
                    out.append(("s", seps[i]))
            return out
    words = u.split(" ")
    if level <= 1 and len(words) > 1:
        out, cur = [], ""
        for w in words:
            if cur and len(cur) + 1 + len(w) > max_chars:
                out += [("t", cur), ("s", " ")]
                cur = w
            else:
                cur = w if not cur else cur + " " + w
        out.append(("t", cur))
        res = []
        for k, t in out:
            res += _pieces(t, max_chars, 2) if (k == "t" and len(t) > max_chars) else [(k, t)]
        return res
    out = []
    for i in range(0, len(u), max_chars):
        if i:
            out.append(("s", ""))
        out.append(("t", u[i:i + max_chars]))
    return out


def plan(text, max_chars=config.MAX_TRAIN_SRC_CHARS):
    """Split a document into items [('t', piece_to_translate) | ('s', original_separator)]."""
    items = []
    units, seps = split_units(text, L1)
    for i, u in enumerate(units):
        items += _pieces(u, max_chars)
        if i < len(seps):
            items.append(("s", seps[i]))
    return items
