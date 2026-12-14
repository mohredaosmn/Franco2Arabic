"""Test-set format of the Arabic column (TA notes + course FAQ), applied in three places:
  * training targets   (02_prepare_data.py) so the model learns the right format,
  * model output       (infer.py) as a deterministic guarantee,
  * dev references     (metrics.py, "CER_test_format") so dev CER resembles the hidden test.

Rules (FAQ):
  Q1  Arabic column is Arabic script only: English left in Latin letters (html, pdf, URLs) is removed.
  Q5  every digit is an Arabic-Indic digit: 2026 -> ٢٠٢٦; 1,250,000 -> ١،٢٥٠،٠٠٠; 3.75 -> ٣.٧٥ (dot stays)
  Q6  % -> ٪   ? -> ؟   , -> ،   ; -> ؛
  Q7  quotes ' and " unchanged
  Q8  no letter normalisation (alef/ya/ta marbuta forms kept);  Q3 diacritics and tatweel kept
  TA note 4: emojis removed.
"""
import re

_URL = re.compile(r"(?:https?://|www\.)\S+|\S+@\S+\.\S+", re.IGNORECASE)
# a token that contains at least one Latin letter (plus attached digits/URL-ish punctuation);
# must not end in . : - so sentence punctuation after the token survives
_LATIN_TOKEN = re.compile(r"[A-Za-z0-9_%+\-/.:@#&=]*[A-Za-z](?:[A-Za-z0-9_%+\-/.:@#&=]*[A-Za-z0-9_%+#&=@/])?")
_LATIN_LETTER = re.compile(r"[A-Za-z]")
_ARABIC_LETTER = re.compile(r"[ء-ي]")
_EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿︎️‍⃣]")
_MULTI_SPACE = re.compile(r"[ \t]{2,}")
_SPACE_BEFORE_PUNCT = re.compile(r"[ \t]+([،,.؛;:!؟?)\]])")
_EMPTY_BRACKETS = re.compile(r"\(\s*\)|\[\s*\]|\"\s*\"")
_TO_ARABIC = str.maketrans({",": "،", ";": "؛", "?": "؟", "%": "٪",
                            **{str(i): "٠١٢٣٤٥٦٧٨٩"[i] for i in range(10)}})


def has_latin(s: str) -> bool:
    return bool(_LATIN_LETTER.search(s))


def has_arabic(s: str) -> bool:
    return bool(_ARABIC_LETTER.search(s))


def remove_emoji(s: str) -> str:
    return _EMOJI.sub("", s) if _EMOJI.search(s) else s


def _tidy(s: str) -> str:
    s = _EMPTY_BRACKETS.sub("", s)
    s = _SPACE_BEFORE_PUNCT.sub(r"\1", s)
    s = _MULTI_SPACE.sub(" ", s)
    return "\n".join(line.strip() for line in s.split("\n"))


def strip_latin(s: str) -> str:
    """Remove URLs, e-mails and Latin-letter tokens. Newlines are kept."""
    if not has_latin(s):
        return s
    return _tidy(_LATIN_TOKEN.sub("", _URL.sub("", s)))


def to_test_format(s: str) -> str:
    """Arabic-column format of the hidden test set (see module docstring)."""
    if _EMOJI.search(s):
        s = _tidy(_EMOJI.sub("", s))
    return strip_latin(s).translate(_TO_ARABIC)
