# CSV Column Count

Counts the CSV fields on each input line. Commas inside double-quoted sections do not separate fields, and a doubled double-quote inside a quoted section is treated as one literal quote. An empty line counts as one empty field.

## Run

Read from standard input and write to standard output:

```sh
node index.js < input.csv > output.txt
```

Or pass input and output file paths:

```sh
node index.js input.csv output.txt
```

## Test

```sh
npm test
```
