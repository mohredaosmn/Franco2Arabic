# Error analysis: final ensemble

LSTM + Transformer + BiLSTM-CTC on 150 test-like development documents (not the hidden test).

CER 0.0377, WER 0.1017, exact match 0.0000. Median document CER 0.0222; 8 documents are above 0.10.

## Missing characters

| character | count |
|---|---:|
| ا | 731 |
| space | 403 |
| ي | 299 |
| ل | 269 |
| ت | 162 |
| و | 157 |
| ن | 146 |
| ه | 145 |
| ة | 116 |
| م | 114 |
| أ | 90 |
| ر | 88 |

## Extra characters

| character | count |
|---|---:|
| ا | 440 |
| ي | 180 |
| space | 128 |
| ب | 120 |
| و | 115 |
| ل | 98 |
| ت | 82 |
| ة | 53 |
| ن | 52 |
| د | 51 |
| م | 48 |
| ع | 46 |

## Replaced characters

| reference | output | count |
|---|---|---:|
| ا | أ | 124 |
| ا | إ | 115 |
| ي | ا | 47 |
| ى | ي | 47 |
| ا | ة | 46 |
| و | ي | 39 |
| ا | ي | 37 |
| ث | ت | 37 |
| ل | space | 33 |
| أ | ا | 31 |
| ص | س | 30 |
| ة | ه | 29 |
