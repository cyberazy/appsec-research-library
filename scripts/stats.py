#!/usr/bin/env python3
"""Reproduce the corpus statistics shown in README.md and researchers/README.md.

Reads data/entries.csv (library entries) and, when present,
data/researchers.csv and data/researcher_techniques.csv (researcher perspective).
"""

import csv
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load(name: str) -> list[dict]:
    path = DATA / name
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def show(title: str, counter: Counter, sort_keys: bool = False) -> None:
    print(f"\n{title}:")
    items = sorted(counter.items()) if sort_keys else counter.most_common()
    for key, n in items:
        print(f"  {key or 'unknown':<32} {n}")


def main() -> None:
    rows = load("entries.csv")
    print("== Library (data/entries.csv) ==")
    print(f"entries: {len(rows)}")
    print(f"annotated: {sum(r['annotated'] == 'yes' for r in rows)}")
    print(f"distinct authors: {len({r['author'] for r in rows})}")
    for col in ("theme", "category", "type"):
        show(f"by {col}", Counter(r[col] for r in rows))
    show("by year", Counter(r["date"][:4] for r in rows), sort_keys=True)

    people = load("researchers.csv")
    items = load("researcher_techniques.csv")
    if not items:
        return
    print("\n== Researcher perspective (data/researcher_techniques.csv) ==")
    print(f"researchers: {len(people)}")
    print(f"items: {len(items)}")
    print(f"items with own-words summary: {sum(bool(r['summary']) for r in items)}")
    print(f"items whose source is also in entries.csv: {sum(r['in_library'] == 'yes' for r in items)}")
    themes = defaultdict(set)
    for r in items:
        themes[r["theme"]].add(r["handle"])
    print("\nby theme (items / researchers):")
    for key, n in Counter(r["theme"] for r in items).most_common():
        print(f"  {key:<32} {n} / {len(themes[key])}")
    for col in ("category", "type"):
        show(f"by {col}", Counter(r[col] for r in items))
    show("by year", Counter(r["date"][:4] for r in items), sort_keys=True)

    lib_authors = {r["author"].lower() for r in rows}
    both = sorted(p["handle"] for p in people if p["handle"].lower() in lib_authors)
    print(f"\nresearchers also cited as library authors: {len(both)}")
    print(
        f"\ncombined distinct sources: {len({r['source_url'] for r in rows} | {r['source_url'] for r in items})}"
    )


if __name__ == "__main__":
    main()
