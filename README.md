# spreadsheet-formula-query

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/febry10/spreadsheet-formula-query/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/febry10/spreadsheet-formula-query/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty **"One Spreadsheet Formula That Saves an Hour"**
(`u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684`, $2 pot, closes 16 Dec 2026 23:15 WIB).

`main.py` writes one reusable Google Sheets formula guide to `/output/entry.txt`
(964 characters): a single `QUERY` formula that builds a grouped, ranked summary
table — replacing a pivot table or dragging `SUMIF` down hundreds of rows —
plus a tiny example table, a when-to-use line, and an error checklist.

```text
=QUERY(A1:B6,"select A, sum(B) where A is not null group by A order by sum(B) desc label A 'Category', sum(B) 'Total'",1)
```

Example (input in A1:B6: Food 12, Food 8, Transport 5, Food 20, Transport 15)
returns Food 40, Transport 20 — hand-verified.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

No network, no dependencies, deterministic output.

## License

MIT
