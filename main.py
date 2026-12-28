"""Count CSV fields per line using the brief's quote scanner.

Reads the single file /input/<id>.in and writes /output/<id>.out with
one field count per input line. Lines end at LF only. A double quote
toggles the in-quotes flag wherever it stands, except that a double
quote immediately followed by another double quote while inside quotes
consumes both as one literal quote and leaves the flag on. A comma
counts as a field boundary only while the flag is off.

Only the ASCII bytes for comma and double quote mean anything, and
UTF-8 multibyte sequences never contain those bytes, so the scan runs
on raw bytes and every other character is inert.
"""

import os

COMMA = b","
QUOTE = b'"'


def count_fields(line):
    """Return the number of fields in one line (without its LF)."""
    if QUOTE not in line:
        return line.count(COMMA) + 1

    fields = 1
    inside = False
    pieces = line.split(QUOTE)
    last = len(pieces) - 1
    i = 0
    while i <= last:
        if not inside:
            fields += pieces[i].count(COMMA)
        if i == last:
            break
        # A double quote stands between pieces[i] and pieces[i + 1].
        if not inside:
            inside = True
            i += 1
        elif pieces[i + 1] == b"" and i + 2 <= last:
            # Doubled quote inside quotes: consume both quotes as one
            # literal quote; the flag stays on, so the piece after the
            # empty piece is still inside quotes.
            i += 2
        else:
            inside = False
            i += 1
    return fields


def main():
    input_dir = "/input"
    output_dir = "/output"
    names = sorted(
        name for name in os.listdir(input_dir) if name.endswith(".in")
    )
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        # The trailing LF ends the last line; no further line follows.
        lines.pop()

    counts = []
    append = counts.append
    for line in lines:
        if QUOTE not in line:
            append(str(line.count(COMMA) + 1))
        else:
            append(str(count_fields(line)))

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
        if counts:
            handle.write(("\n".join(counts) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
