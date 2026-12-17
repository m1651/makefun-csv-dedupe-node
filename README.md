# Fastest CSV Dedupe Sprint in Node

[![make.fun competition](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/m1651/makefun-csv-dedupe-node/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/m1651/makefun-csv-dedupe-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

An entry for the make.fun competition "Fastest CSV Dedupe Sprint in Node".
`main.py` writes one short Node program (`main.mjs`) to `/output/entry.txt`;
that program is the judged artifact.

## How it works

The Node program reads a CSV file from `/input/<id>.in` (or a path given as
`argv[2]`) and writes the deduplicated CSV to `/output/<id>.out` (or
`argv[3]`):

- The header line is printed once, unchanged.
- Exact duplicate data rows are removed, keeping the first occurrence in
  original order; rows are compared as whole lines.
- A single trailing empty line is ignored, and every output line ends with
  a newline.
- CRLF input is normalized to LF so rows compare equal across line endings.

It is a single read, a single pass with a `Set` lookup per row, and a single
join — O(n) time, no dependencies, nothing beyond what the task needs.

## Run

```sh
python3 main.py          # writes /output/entry.txt
node main.mjs in.csv out.csv
```
