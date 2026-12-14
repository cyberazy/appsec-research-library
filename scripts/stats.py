#!/usr/bin/env python3
"""Reproduce the corpus statistics shown in README.md from data/entries.csv."""
import csv
from collections import Counter
from pathlib import Path

CSV = Path(__file__).resolve().parent.parent / "data" / "entries.csv"


def main() -> None:
    with CSV.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    print(f"entries: {len(rows)}")
    print(f"annotated: {sum(r['annotated'] == 'yes' for r in rows)}")
    print(f"distinct authors: {len({r['author'] for r in rows})}")
    for col in ("theme", "category", "type"):
        print(f"\nby {col}:")
        for key, n in Counter(r[col] for r in rows).most_common():
            print(f"  {key:<32} {n}")
    print("\nby year:")
    for year, n in sorted(Counter(r["date"][:4] for r in rows).items()):
        print(f"  {year}  {n}")


if __name__ == "__main__":
    main()
