[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/souidibyd/csv-column-count/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/souidibyd/csv-column-count/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

# CSV Column Count

Counts the CSV fields on each line of a text file, using the brief's
scanner: a double quote toggles the in-quotes flag wherever it stands,
except that a double quote immediately followed by another double quote
while inside quotes consumes both as one literal quote and leaves the
flag on. A comma separates fields only while the flag is off. Lines end
at LF only, and an empty line counts as one empty field.

## Run

The program takes no arguments. It reads the single file
`/input/<id>.in` and writes one field count per line to
`/output/<id>.out`:

```sh
python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
