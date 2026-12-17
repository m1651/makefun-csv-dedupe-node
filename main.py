"""Entry for the make.fun "Fastest CSV Dedupe Sprint in Node" contest.

Writes one short Node program (main.mjs) to /output/entry.txt. The Node
program reads a CSV from /input/<id>.in and writes the deduplicated CSV to
/output/<id>.out: header once unchanged, exact duplicate data rows removed
keeping the first occurrence in original order, rows compared as whole
lines, a single trailing empty line ignored, every output line ending in a
newline. One read, one Set pass compacting rows in place, one join: O(n).
"""

import os

NODE_PROGRAM = """\
// CSV dedupe: header once, first copy of each row kept.
import {readFileSync, writeFileSync, readdirSync} from 'node:fs';
const input = process.argv[2] ?? '/input/' + readdirSync('/input').find(f => f.endsWith('.in'));
const output = process.argv[3] ?? input.replace('/input/','/output/').replace(/\\.in$/, '.out');
let text = readFileSync(input, 'utf8');
if (text.includes('\\r')) text = text.replaceAll('\\r\\n','\\n');
const lines = text.split('\\n');
if (lines.at(-1) === '') lines.pop();
if (lines.length > 1 && lines.at(-1) === '') lines.pop(); // drop one trailing empty line
const seen = new Set();
let w = lines.length ? 1 : 0; // write index; header stays put
for (let i = 1; i < lines.length; i++) {
  const row = lines[i], n = seen.size;
  seen.add(row); // size grows only if new: one lookup, not has+add
  if (seen.size !== n) lines[w++] = row; // compact in place
}
lines.length = w;
writeFileSync(output, w ? lines.join('\\n') + '\\n' : '');
"""


def main() -> None:
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(NODE_PROGRAM)


if __name__ == "__main__":
    main()
