#!/usr/bin/env node
import { readFileSync, writeFileSync } from "node:fs";

function countFields(line) {
  let fields = 1;
  let inQuotes = false;

  for (let i = 0; i < line.length; i += 1) {
    const char = line[i];

    if (char === '"') {
      if (inQuotes && line[i + 1] === '"') {
        i += 1;
      } else {
        inQuotes = !inQuotes;
      }
    } else if (char === "," && !inQuotes) {
      fields += 1;
    }
  }

  return fields;
}

function solve(input) {
  if (input === "") return "";

  const normalized = input.replace(/\r\n/g, "\n").replace(/\r/g, "\n");
  const lines = normalized.split("\n");

  if (normalized.endsWith("\n")) lines.pop();

  return `${lines.map(countFields).join("\n")}\n`;
}

const [inputPath, outputPath] = process.argv.slice(2);
const input = inputPath ? readFileSync(inputPath, "utf8") : readFileSync(0, "utf8");
const output = solve(input);

if (outputPath) {
  writeFileSync(outputPath, output, "utf8");
} else {
  process.stdout.write(output);
}
