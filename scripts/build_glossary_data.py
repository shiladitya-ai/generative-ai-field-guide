#!/usr/bin/env python3
"""Export GLOSSARY.md to machine-readable data/glossary.json and .csv.

The Markdown glossary is the single source of truth; these exports exist so
other tools (search, flashcards, a future docs site, downstream datasets)
can consume the terms without scraping prose. Standard library only.

Entry format parsed (see the template at the top of GLOSSARY.md) — each
term is a quick-view card:

    ### Term (Full Form)

    `category-tag`

    > Definition sentences.

    **Example:** One concrete example.

    **See also:** [Other Term](#other-term)

The parenthetical full form and the "See also" list are optional. The
template example inside the fenced code block is skipped, as is any other
fenced code. Output is deterministic (stable ordering, LF line endings,
trailing newline) so CI can fail when the committed exports go stale.

Usage:
    python3 scripts/build_glossary_data.py [--input GLOSSARY.md]
                                           [--out-dir data]
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# Canonical category order, mirroring the category index in GLOSSARY.md.
CATEGORIES = [
    "foundations",
    "models",
    "hardware",
    "inference",
    "training",
    "rag-context-memory",
    "agents",
    "architecture",
    "evaluation-safety",
    "providers-formats",
]

ENTRY_RE = re.compile(
    r"^\*\*(?P<heading>[^*]+)\*\*\s+`(?P<category>[a-z0-9-]+)`\s+—\s+(?P<body>.+)$"
)
HEADING_RE = re.compile(r"^(?P<term>.*?)\s*\((?P<full_form>[^()]*)\)\s*$")
EXAMPLE_MARKER = "*Example:*"
SEE_ALSO_RE = re.compile(r"\s*See also\s+(?P<refs>.+?)\s*$")
LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]*\)")


def strip_fenced_code(text: str) -> str:
    """Remove ``` fenced blocks (the entry template lives in one)."""
    kept, in_fence = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            kept.append(line)
    return "\n".join(kept)


def plain(text: str) -> str:
    """Flatten inline Markdown to plain text for data consumers."""
    text = LINK_RE.sub(r"\1", text)
    text = text.replace("`", "")
    return re.sub(r"\s+", " ", text).strip()


def parse_glossary(text: str) -> list[dict]:
    """Parse glossary entries, in document order. Raises ValueError on a
    bold-led line that looks like an entry but does not parse, so format
    drift fails loudly instead of silently dropping terms."""
    entries: list[dict] = []
    text = strip_fenced_code(text)
    # Card format: ### Heading, `category`, > definition, **Example:** ...
    card_re = re.compile(
        r"^### (?P<heading>[^\n]+)\n\n`(?P<category>[a-z0-9-]+)`\n\n"
        r"> (?P<definition>(?:(?!\n\n---|\n### ).)+?)\n\n\*\*Example:\*\* (?P<example>(?:(?!\n\n---|\n### ).)+?)"
        r"(?:\n\n\*\*See also:\*\* (?P<refs>.+?))?(?=\n\n---|\n\n## |\Z)",
        re.M | re.S,
    )
    for match in card_re.finditer(text):
        heading = match.group("heading").strip()
        heading_match = HEADING_RE.match(heading)
        if heading_match:
            term = heading_match.group("term").strip()
            full_form = heading_match.group("full_form").strip() or None
        else:
            term, full_form = heading, None
        entries.append({
            "term": term,
            "full_form_or_null": full_form,
            "category": match.group("category"),
            "definition": plain(match.group("definition")),
            "example": plain(match.group("example")),
            "see_also": [plain(r) for r in LINK_RE.findall(match.group("refs") or "")],
        })
    if entries:
        return entries
    # Legacy single-paragraph format (kept for robustness).
    for block in re.split(r"\n\s*\n", text):
        block = " ".join(line.strip() for line in block.splitlines()).strip()
        if not block.startswith("**"):
            continue
        match = ENTRY_RE.match(block)
        if match is None:
            # Bold-led prose that is not an entry (e.g. "**Quick
            # navigation:** ..."). Only entry-shaped lines carry a
            # backticked category tag; anything else is not our business.
            if re.match(r"^\*\*[^*]+\*\*\s+`", block):
                raise ValueError(f"Unparseable glossary entry: {block[:120]}...")
            continue

        heading = match.group("heading").strip()
        heading_match = HEADING_RE.match(heading)
        if heading_match:
            term = heading_match.group("term").strip()
            full_form = heading_match.group("full_form").strip() or None
        else:
            term, full_form = heading, None

        body = match.group("body").strip()
        if EXAMPLE_MARKER not in body:
            raise ValueError(f"Entry {term!r} has no {EXAMPLE_MARKER} section")
        definition, _, rest = body.partition(EXAMPLE_MARKER)

        see_also: list[str] = []
        see_also_match = SEE_ALSO_RE.search(rest)
        if see_also_match:
            see_also = LINK_RE.findall(see_also_match.group("refs"))
            rest = rest[: see_also_match.start()]

        entries.append(
            {
                "term": term,
                "full_form_or_null": full_form,
                "category": match.group("category"),
                "definition": plain(definition),
                "example": plain(rest),
                "see_also": [plain(ref) for ref in see_also],
            }
        )
    return entries


def render_json(entries: list[dict]) -> str:
    return json.dumps(entries, indent=2, ensure_ascii=False) + "\n"


def render_csv(entries: list[dict]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(
        ["term", "full_form_or_null", "category", "definition", "example", "see_also"]
    )
    for entry in entries:
        writer.writerow(
            [
                entry["term"],
                entry["full_form_or_null"] or "",
                entry["category"],
                entry["definition"],
                entry["example"],
                "; ".join(entry["see_also"]),
            ]
        )
    return buffer.getvalue()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--input", type=Path, default=REPO_ROOT / "GLOSSARY.md",
        help="glossary Markdown to parse (default: repo GLOSSARY.md)",
    )
    parser.add_argument(
        "--out-dir", type=Path, default=REPO_ROOT / "data",
        help="directory for glossary.json/.csv (default: repo data/)",
    )
    args = parser.parse_args(argv)

    try:
        entries = parse_glossary(args.input.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if not entries:
        print(f"error: no entries parsed from {args.input}", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "glossary.json").write_text(
        render_json(entries), encoding="utf-8", newline="\n"
    )
    (args.out_dir / "glossary.csv").write_text(
        render_csv(entries), encoding="utf-8", newline="\n"
    )

    counts = Counter(entry["category"] for entry in entries)
    print(f"Parsed {len(entries)} glossary entries from {args.input.name}")
    for category in CATEGORIES:
        if counts[category]:
            print(f"  {category:<20} {counts[category]}")
    for category in sorted(set(counts) - set(CATEGORIES)):
        print(f"  {category:<20} {counts[category]}  (unknown category!)")
    print(f"Wrote {args.out_dir / 'glossary.json'}")
    print(f"Wrote {args.out_dir / 'glossary.csv'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
