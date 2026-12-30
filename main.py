"""Count CSV fields per line by the brief's scanner.

A double-quote toggles the in-quotes flag wherever it stands, except a
doubled double-quote inside quotes, which is one literal quote and keeps
the flag on. A comma counts as a field boundary only while the flag is
off. Lines end at LF and nowhere else.

Working on raw bytes is exact here: the only bytes that mean anything are
LF (0x0A), comma (0x2C) and double-quote (0x22), and none of those byte
values can occur inside a multi-byte UTF-8 sequence, so every other
character -- BOM, NUL, vertical tab, U+2028, wide commas, emoji -- is
inert payload, exactly as the brief requires.

Per line, splitting at the double-quotes gives pieces that alternate
outside/inside quotes: piece 0 is outside, piece 1 inside, and so on.
A doubled quote inside quotes adds two split points with an empty piece
between them, which flips the alternation twice and so leaves every
later piece on the same side the scanner would put it; a doubled quote
outside quotes opens and immediately closes, the same net effect. So the
field count is one plus the commas in the even-indexed pieces. All the
scanning is done by bytes.split / bytes.count in C, which keeps even a
1,000,000-byte line with 69,999 quotes and 69,999 commas far inside the
time caps, and the per-line loop lives in a function, not at top level.
"""

import os


def field_counts(data):
    """Yield the field count of every LF-terminated line in data."""
    lines = data.split(b"\n")
    # Every line ends with an LF, the last one too, and no line follows
    # it, so the piece after the final LF is not a line. Dropping only
    # that one piece keeps a trailing empty line (file ends in two LFs)
    # and leading/interior empty lines intact.
    if lines and lines[-1] == b"":
        lines.pop()
    comma = b","
    quote = b'"'
    for line in lines:
        if quote not in line:
            yield line.count(comma) + 1
        else:
            # Even-indexed pieces sit outside quotes; only their commas
            # are field boundaries. An explicit index loop avoids building
            # the sliced piece list on a line with tens of thousands of
            # quotes.
            pieces = line.split(quote)
            fields = 1
            for index in range(0, len(pieces), 2):
                fields += pieces[index].count(comma)
            yield fields


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    for name in sorted(os.listdir(input_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = "".join("%d\n" % count for count in field_counts(data))
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "wb") as handle:
            handle.write(answer.encode("ascii"))


if __name__ == "__main__":
    main()
