# Full-dataset EDA (TA notes + FAQ)

rows: 542947

## TA note 2 - Arabic in the Franco column
- docs with Arabic letters: 89838 (16.55%); Arabic-script words: 6945352

## TA note 3 / FAQ Q1 - Latin in the Egyptian column
- docs with Latin words: 179175 (33.00%); Latin words: 1813547; Latin chars = 0.773% of Egyptian chars
- docs with URL/e-mail: Egyptian 31015 (5.71%), Franco 27854

## TA note 4 - emoji
- docs with emoji: Franco 5979 (1.10%), Egyptian 6077 (1.12%)

## TA note 5 / FAQ Q5 - digits in the Egyptian column
- Western digits 7887394, Arabic-Indic 860869, Persian 58
- docs with Western digits 66.60%, with Arabic-Indic 11.83%, mixed 1.49%
- Franco docs with a standalone number 75.87%; of all docs, number in Franco but no digit at all in Egyptian: 4696 (0.86%)

## FAQ Q6 - punctuation in the Egyptian column (test uses the Arabic form)
- `,` 139301 vs `،` 10981979   (Franco `,`: 10363681)
- `?` 4802 vs `؟` 645560   (Franco `?`: 619565)
- `;` 9397 vs `؛` 218718   (Franco `;`: 197672)
- `%` 157937 vs `٪` 20236   (Franco `%`: 171608)

## FAQ Q7 - quotes (test: same symbol in both columns)
- Egyptian: `"` 1970634, `'` 46173, `«` 1003, `»` 3489, `“` 3573, `”` 4223, `‘` 305, `’` 2071
- Franco:   `"` 1866945, `'` 7241907, `«` 407, `»` 2752, `“` 5938, `”` 6199, `‘` 619, `’` 122639

## FAQ Q3 - diacritics / tatweel (kept in the test)
- docs with diacritics 83.28% (0.233% of chars); tatweel 13.74% (0.017% of chars)

## Invisible / unusual characters in the Egyptian column (count in CER, a model rarely produces them)
- invisible: docs 0.04%, chars 697  (Franco docs: 94)
- nbsp: docs 0.01%, chars 444  (Franco docs: 45)
- presentation_forms: docs 0.03%, chars 2278  (Franco docs: 100)
- persian_letters: docs 0.71%, chars 14178  (Franco docs: 858)
- Egyptian changed by NFKC: 0.60% of docs (11123 chars of length change); by NFC: 0.00%
- docs with \r: 0, tab: 27, table pipes: 15951

## Layout: spaces / newlines (FAQ Q4, Q9, Q12)
- same number of \n in both columns: 69.17%; same blank-line count: 75.22%; identical line layout (empty/non-empty per line): 68.96%
- multiple spaces: Egyptian 0.04%, Franco 0.34%; leading/trailing whitespace: Egyptian 0.00%, Franco 0.42%

## Franco spelling variation
- uppercase 76.14%, elongation (3+ repeats) 19.07%, `el-` hyphen style 26.11%

## Dialect
- docs that look mostly MSA (rough marker count): 59622 (10.98%)

## Lengths / alignment noise (FAQ Q13: extra sentences in the Arabic column)
- Egyptian/Franco char-length ratio percentiles: p0.5=0.74, p1=0.75, p5=0.77, p25=0.80, p50=0.83, p75=0.88, p95=1.02, p99=1.21, p99.5=1.31
- docs with ratio > 1.2: 1.08%; < 0.6: 0.08%

## Duplicates (leakage risk for the dev split)
- rows whose Egyptian text occurs more than once: 63 (0.01%)
- rows whose Franco (lower-cased) occurs more than once: 37
