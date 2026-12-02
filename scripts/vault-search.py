#!/usr/bin/env python3
"""
TFN Field Manual Vault — Search Script

Search the publication index (index.csv) by branch, type, family, keyword, or designation.
Results include SHA-256 hashes and MD/EPUB/PDF paths for on-demand download.
"""

import csv
import sys
import argparse
from pathlib import Path


def load_index(index_path: Path) -> list[dict]:
    """Load the index.csv into a list of dicts."""
    with open(index_path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def search(pubs: list[dict], **filters) -> list[dict]:
    """Filter publications by matching filters (substring match on specified fields)."""
    results = pubs
    for field, value in filters.items():
        if value is None:
            continue
        value_lower = value.lower()
        results = [
            p for p in results
            if field in p and value_lower in p[field].lower()
        ]
    return results


def format_pub(p: dict, short: bool = False) -> str:
    """Format a publication record for display."""
    if short:
        return f"{p['id']} | {p['designation']} | {p['pub_type']} | {p['family']} | {p['branch']}"
    lines = [
        f"  ID:      {p['id']}",
        f"  Title:   {p['title']}",
        f"  Type:    {p['pub_type']} | Family: {p['family']} | Branch: {p['branch']}",
        f"  Edition: {p.get('edition_date', 'unknown')} | Status: {p.get('status', 'unknown')}",
        f"  MD:      {p['md_path']}",
        f"  SHA256:  {p['sha256_md'][:16]}...",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Search TFN Field Manual Vault index")
    parser.add_argument("--index", default="./index.csv", help="Path to index.csv")
    parser.add_argument("--branch", help="Filter by branch (army, joint, usmc, navy, af)")
    parser.add_argument("--type", dest="pub_type", help="Filter by pub type (FM, TM, ATP, TC, JP, etc.)")
    parser.add_argument("--family", help="Filter by family (Doctrine & Field Manuals, Technical & Equipment Manuals, etc.)")
    parser.add_argument("--keyword", help="Filter by keyword in title or designation")
    parser.add_argument("--id", help="Filter by publication ID")
    parser.add_argument("--short", action="store_true", help="Short one-line output per result")
    args = parser.parse_args()

    index_path = Path(args.index)
    if not index_path.exists():
        print(f"❌ Index file not found: {index_path}")
        print("   Download: https://files.trex-arms.com/vault/2026-11/index.csv")
        sys.exit(1)

    pubs = load_index(index_path)
    results = search(
        pubs,
        branch=args.branch,
        pub_type=args.pub_type,
        family=args.family,
        id=args.id,
    )
    # Keyword search across title and designation
    if args.keyword:
        kw = args.keyword.lower()
        results = [
            p for p in results
            if kw in p.get('title', '').lower()
            or kw in p.get('designation', '').lower()
            or kw in p.get('id', '').lower()
        ]

    if not results:
        print("No matching publications.")
        sys.exit(0)

    print(f"\nFound {len(results)} publication(s):\n")
    for p in results:
        print(format_pub(p, short=args.short))
    print()

    # Show unique filters available
    if not args.short:
        branches = sorted({p.get("branch", "") for p in pubs if p.get("branch")})
        pub_types = sorted({p.get("pub_type", "") for p in pubs if p.get("pub_type")})
        families = sorted({p.get("family", "") for p in pubs if p.get("family")})
        print("Available filters:")
        print(f"  --branch:   {', '.join(branches)}")
        print(f"  --type:     {', '.join(pub_types[:15])}{'...' if len(pub_types) > 15 else ''}")
        print(f"  --family:   {', '.join(families[:10])}{'...' if len(families) > 10 else ''}")


if __name__ == "__main__":
    main()
