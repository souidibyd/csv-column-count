import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import test from "node:test";

function run(input) {
  return execFileSync(process.execPath, ["index.js"], {
    cwd: new URL("..", import.meta.url),
    input,
    encoding: "utf8",
  });
}

test("counts plain, quoted, escaped, empty, and trailing fields", () => {
  const input = [
    "a,b,c",
    '"a,b",c',
    '"a""b",c,d',
    "",
    "a,",
    ",,",
    '"unterminated,still quoted',
    'a"b,c"d,e',
  ].join("\n") + "\n";

  assert.equal(run(input), "3\n2\n3\n1\n2\n3\n1\n2\n");
});

test("handles CRLF and a final line without a newline", () => {
  assert.equal(run("a,b\r\n\"x,y\",z"), "2\n2\n");
});

test("empty input produces empty output", () => {
  assert.equal(run(""), "");
});

test("a single newline is one empty field", () => {
  assert.equal(run("\n"), "1\n");
});
