#!/usr/bin/env python3
"""Build the site publication list from the verified division file."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "publications.json"

KEEP = (
    "id",
    "title",
    "authors",
    "authors_marked",
    "journal",
    "year",
    "volume",
    "issue",
    "pages",
    "doi",
    "pmid",
    "pubmed_url",
    "division_authors",
    "division_authors_en",
)


def split_doctor(label: str) -> dict[str, str]:
    zh, en = label.split(" ", 1)
    return {"zh": zh, "en": en}


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("usage: python3 scripts/build_publications.py path/to/publications.json")
    source = Path(sys.argv[1])
    data = json.loads(source.read_text(encoding="utf-8"))
    papers = data["papers"]
    if data.get("count") != 382 or len(papers) != 382:
        raise SystemExit(f"expected 382 papers, found count={data.get('count')} len={len(papers)}")
    years = [paper["year"] for paper in papers]
    if years != sorted(years, reverse=True):
        raise SystemExit("papers are not newest first")
    if any("uncertain" in json.dumps(paper, ensure_ascii=False).lower() for paper in papers):
        raise SystemExit("uncertain items must not be included")

    slim = []
    for paper in papers:
        if not paper.get("doi") and not paper.get("pubmed_url"):
            raise SystemExit(f"paper {paper.get('id')} has neither DOI nor PubMed URL")
        slim.append({key: paper[key] for key in KEEP})

    out = {
        "count": 382,
        "doctors": [split_doctor(label) for label in data["division_doctors"]],
        "papers": slim,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
