#!/usr/bin/env python3
"""Validate the Generative AI Field Guide repository. Standard library only.

Checks:
  1. Required files exist (README, GLOSSARY, LICENSE, CONTRIBUTING,
     docs/01-10).
  2. Every glossary entry uses an allowed category tag, has a non-empty
     definition and an *Example:* section, is not a duplicate term, sits
     under its letter heading, and entries are alphabetical within each
     letter section.
  3. Every relative Markdown link in the repo resolves to a real path
     (external URLs, mailto:, and pure #anchors are skipped; links inside
     fenced code blocks and inline code spans are ignored).
  4. Every examples/*.py (and scripts/*.py) compiles.

Prints a grouped report and exits nonzero if any check fails.
Alphabetical-order violations are warnings (reported, not fatal) unless
--strict is passed, so minor ordering slips in a community glossary do
not block unrelated contributions. Run from anywhere: paths are resolved
relative to this script's repository root.

Usage:
    python3 scripts/validate_repo.py [--strict]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent

ALLOWED_CATEGORIES = {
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
}

REQUIRED_FILES = [
    "README.md",
    "GLOSSARY.md",
    "LICENSE",
    "CONTRIBUTING.md",
] + [f"docs/{n:02d}-" for n in range(1, 11)]  # prefix match, see below

ENTRY_RE = re.compile(
    r"^\*\*(?P<heading>[^*]+)\*\*\s+`(?P<category>[a-z0-9-]+)`\s+—\s+(?P<body>.+)$"
)
LETTER_HEADING_RE = re.compile(r"^##\s+([A-Z])\s*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\((?P<target>[^)\s]+)(?:\s+\"[^\"]*\")?\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.notes: list[str] = []

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def note(self, message: str) -> None:
        self.notes.append(message)


def check_required_files(report: Report) -> None:
    for required in REQUIRED_FILES:
        if required.endswith("-"):  # numbered doc: any docs/NN-*.md
            if not list(REPO_ROOT.glob(required + "*.md")):
                report.error(f"missing required doc matching {required}*.md")
        elif not (REPO_ROOT / required).is_file():
            report.error(f"missing required file: {required}")
    report.note(f"required files checked: {len(REQUIRED_FILES)}")


def strip_fenced_code(text: str) -> str:
    kept, in_fence = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            kept.append(line)
    return "\n".join(kept)


def sort_key(term: str) -> str:
    """Dictionary order: case-insensitive, ignoring spaces/punctuation,
    so 'OpenAI-Compatible API' sorts before 'Open-Source Model'."""
    return re.sub(r"[^a-z0-9]", "", term.casefold())


def check_glossary(report: Report) -> None:
    path = REPO_ROOT / "GLOSSARY.md"
    if not path.is_file():
        return  # already reported by check_required_files
    text = strip_fenced_code(path.read_text(encoding="utf-8"))

    section: str | None = None
    previous_term: str | None = None
    seen_terms: dict[str, str] = {}
    count = 0

    # Card format: normalize cards into legacy entry blocks first.
    card_re = re.compile(
        r"^### (?P<heading>[^\n]+)\n\n`(?P<category>[a-z0-9-]+)`\n\n"
        r"> (?P<definition>(?:(?!\n\n---|\n### ).)+?)\n\n\*\*Example:\*\* (?P<example>(?:(?!\n\n---|\n### ).)+?)"
        r"(?:\n\n\*\*See also:\*\* (?P<refs>.+?))?(?=\n\n---|\n\n## |\Z)",
        re.M | re.S,
    )
    def _card_to_block(m: re.Match) -> str:
        refs = f" See also {m.group('refs')}" if m.group("refs") else ""
        return (f"**{m.group('heading').strip()}** `{m.group('category')}` — "
                f"{' '.join(m.group('definition').split())} "
                f"*Example:* {' '.join(m.group('example').split())}{refs}")
    # Preserve letter headings: process section by section.
    normalized = []
    for chunk in re.split(r"(?m)(?=^## [A-Z]$)", text):
        normalized.append(card_re.sub(_card_to_block, chunk))
    text = "\n\n".join(normalized)

    for block in re.split(r"\n\s*\n", text):
        block = " ".join(line.strip() for line in block.splitlines()).strip()
        heading = LETTER_HEADING_RE.match(block)
        if heading:
            section = heading.group(1)
            previous_term = None
            continue
        if not block.startswith("**"):
            continue
        match = ENTRY_RE.match(block)
        if match is None:
            if re.match(r"^\*\*[^*]+\*\*\s+`", block):
                report.error(f"glossary: unparseable entry: {block[:100]}...")
            continue

        count += 1
        heading_text = match.group("heading").strip()
        term = re.sub(r"\s*\([^()]*\)\s*$", "", heading_text).strip()
        category = match.group("category")
        body = match.group("body")

        if category not in ALLOWED_CATEGORIES:
            report.error(
                f"glossary: {term!r} uses unknown category {category!r} "
                f"(allowed: {', '.join(sorted(ALLOWED_CATEGORIES))})"
            )
        definition, marker, example = body.partition("*Example:*")
        if not marker or not example.strip():
            report.error(f"glossary: {term!r} has no *Example:* section")
        if not definition.strip():
            report.error(f"glossary: {term!r} has an empty definition")

        key = term.casefold()
        if key in seen_terms:
            report.error(f"glossary: duplicate term {term!r}")
        seen_terms[key] = term

        if section is None:
            report.error(f"glossary: {term!r} appears before any letter heading")
        elif term[:1].upper() != section:
            report.error(
                f"glossary: {term!r} is under '## {section}' "
                f"but starts with {term[:1].upper()!r}"
            )
        if previous_term is not None and sort_key(term) < sort_key(previous_term):
            report.warn(
                f"glossary: {term!r} is out of alphabetical order "
                f"(follows {previous_term!r} in section {section})"
            )
        previous_term = term

    if count == 0:
        report.error("glossary: no entries parsed from GLOSSARY.md")
    report.note(f"glossary entries checked: {count}")


def check_links(report: Report) -> None:
    checked = 0
    for md_path in sorted(REPO_ROOT.rglob("*.md")):
        if ".git" in md_path.parts:
            continue
        text = INLINE_CODE_RE.sub("", strip_fenced_code(
            md_path.read_text(encoding="utf-8")
        ))
        for match in LINK_RE.finditer(text):
            target = match.group("target").strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = unquote(target.split("#", 1)[0])
            if not path_part:
                continue
            checked += 1
            if not (md_path.parent / path_part).exists():
                rel = md_path.relative_to(REPO_ROOT)
                report.error(f"broken link in {rel}: ({target})")
    report.note(f"relative Markdown links checked: {checked}")


def check_python_compiles(report: Report) -> None:
    checked = 0
    for py_path in sorted(
        list((REPO_ROOT / "examples").glob("*.py"))
        + list((REPO_ROOT / "scripts").glob("*.py"))
    ):
        checked += 1
        try:
            compile(py_path.read_text(encoding="utf-8"), str(py_path), "exec")
        except SyntaxError as exc:
            rel = py_path.relative_to(REPO_ROOT)
            report.error(f"{rel} does not compile: {exc}")
    report.note(f"Python files compile-checked: {checked}")


def main(argv: list[str] | None = None) -> int:
    strict = "--strict" in (argv if argv is not None else sys.argv[1:])
    report = Report()
    check_required_files(report)
    check_glossary(report)
    check_links(report)
    check_python_compiles(report)

    for note in report.notes:
        print(f"  ok: {note}")
    if report.warnings:
        print(f"\n{len(report.warnings)} warning(s):")
        for warning in report.warnings:
            print(f"  ! {warning}")
        if strict:
            report.errors.extend(report.warnings)
    if report.errors:
        print(f"\nFAILED with {len(report.errors)} problem(s):")
        for error in report.errors:
            print(f"  - {error}")
        return 1
    print("\nAll repository checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
