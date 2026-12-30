# CSV column count — the brief's scanner, byte-exact

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/txwhoyy/csv-column-count-3d3d3f78/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/txwhoyy/csv-column-count-3d3d3f78/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for the make.fun bounty
[First to pass: CSV column count](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78).

For each LF-terminated line of the input file, `main.py` writes how many
CSV fields the line has by the brief's scanner: a double-quote toggles
the in-quotes flag wherever it stands, a doubled double-quote inside
quotes is one literal quote, and only a comma outside quotes starts a
new field — `"a,b" ,c` has two fields, not three. It works on raw
bytes (LF, comma and double-quote can never hide inside a multi-byte
UTF-8 sequence, so a BOM, NUL or U+2028 is inert) and lets
`bytes.split` / `bytes.count` do the scanning in C, so a
1,000,000-byte line with 69,999 quotes and 69,999 commas stays far
inside the time cap. Python 3 standard library
only; reads the sole `.in` file from the input directory and writes the
matching `.out` file, one plain decimal count per line.

New to make.fun? Join with referral code `g586rfkm`:
https://make.fun/?ref=g586rfkm
