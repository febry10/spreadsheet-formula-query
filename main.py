"""One Spreadsheet Formula That Saves an Hour.

Writes a single Google Sheets formula guide to /output/entry.txt.
Deterministic, stdlib only, no network.
"""

import os

ENTRY = """ONE FORMULA THAT REPLACES A PIVOT TABLE (Google Sheets)

=QUERY(A1:B6,"select A, sum(B) where A is not null group by A order by sum(B) desc label A 'Category', sum(B) 'Total'",1)

Paste it in D1.

EXAMPLE - input in A1:B6:
Category | Amount
Food | 12
Food | 8
Transport | 5
Food | 20
Transport | 15

Result:
Category | Total
Food | 40
Transport | 20

WHEN TO USE: any time you would build a pivot table or drag SUMIF down hundreds of rows just to total one column by category - this one formula returns the whole ranked summary and updates itself as rows are added.

CHECKLIST
- Wrong range: the formula must cover every row - widen A1:B6, or use A:B for the whole column.
- Text in Amount ("12" typed as text) is silently skipped by sum() - retype it as a number, or wrap it with VALUE().
- Blank Category rows vanish (where A is not null) - fill them in or delete them.
- #VALUE! or parse error: use straight quotes " and commas, not curly quotes or semicolons.
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from the intended text"


if __name__ == "__main__":
    main()
