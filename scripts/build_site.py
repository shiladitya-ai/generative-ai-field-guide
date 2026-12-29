#!/usr/bin/env python3
"""Stage MkDocs sources and build the documentation site.

MkDocs forbids docs_dir='.', and the guide lives at the repo root, so this
script copies content into _site_src/ (docs/ contents at the root, README.md
as index.md, GLOSSARY.md, assets/, examples/, labs/), rewrites the few
relative links that change depth, generates mkdocs.site.yml from mkdocs.yml
with nav paths adjusted, and runs `mkdocs build`.

Usage: pip install mkdocs-material && python3 scripts/build_site.py
Output: site/ (deploy that directory to GitHub Pages).
"""
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_site_src"

ROOT_TARGETS = ("GLOSSARY.md", "assets/", "labs/", "examples/", "README.md",
                "CHANGELOG.md", "ROADMAP.md", "CONTRIBUTING.md", "data/")

def rewrite(text: str, from_readme: bool, docs_tree: bool = True) -> str:
    if from_readme:
        text = text.replace("](docs/README.md)", "](overview.md)")
        text = text.replace("](docs/", "](")
        return text
    if not docs_tree:
        text = text.replace("](../../docs/", "](../../")
        text = text.replace("](../docs/", "](../")
        text = text.replace("](labs/", "](../labs/")
        text = text.replace("](examples/", "](../examples/")
        return text
    text = text.replace("](../docs/", "](../")
    text = text.replace("](../../docs/", "](../../")
    text = text.replace("](README.md)", "](overview.md)")
    text = text.replace("](labs/", "](../labs/")
    text = text.replace("](examples/", "](../examples/")
    # docs/ contents move up one level in staging, so links to repo-root
    # targets lose one ../ (../../GLOSSARY.md -> ../GLOSSARY.md, etc.)
    for target in ROOT_TARGETS:
        text = text.replace("](../../../" + target, "](\x01" + target)
        text = text.replace("](../../" + target, "](\x00" + target)
        text = text.replace("](../" + target, "](" + target)
        text = text.replace("](\x00" + target, "](../" + target)
        text = text.replace("](\x01" + target, "](../../" + target)
    return text

def copy_md(src: pathlib.Path, dst: pathlib.Path, from_readme=False, docs_tree=True):
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(rewrite(src.read_text(encoding="utf-8"), from_readme, docs_tree), encoding="utf-8")

def main():
    if SRC.exists():
        shutil.rmtree(SRC)
    SRC.mkdir()
    copy_md(ROOT / "README.md", SRC / "index.md", from_readme=True)
    copy_md(ROOT / "GLOSSARY.md", SRC / "GLOSSARY.md")
    for md in (ROOT / "docs").rglob("*.md"):
        rel = md.relative_to(ROOT / "docs")
        if rel.as_posix() == "README.md":
            rel = pathlib.Path("overview.md")
        copy_md(md, SRC / rel)
    for tree in ("assets", "examples", "labs", "data", "templates"):
        for f in (ROOT / tree).rglob("*"):
            if f.is_file():
                dst = SRC / tree / f.relative_to(ROOT / tree)
                dst.parent.mkdir(parents=True, exist_ok=True)
                if f.suffix == ".md":
                    copy_md(f, dst, docs_tree=False)
                else:
                    shutil.copy2(f, dst)
    for extra in ("CHANGELOG.md", "ROADMAP.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md"):
        if (ROOT / extra).exists():
            copy_md(ROOT / extra, SRC / extra)
    if (ROOT / "CITATION.cff").exists():
        shutil.copy2(ROOT / "CITATION.cff", SRC / "CITATION.cff")
    cfg = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    cfg = cfg.replace("docs_dir: .", "docs_dir: _site_src")
    cfg = cfg.replace("- Home: README.md", "- Home: index.md")
    cfg = re.sub(r"(: )docs/", r"\1", cfg)
    cfg = cfg.replace("- Overview & Learning Paths: README.md", "- Overview & Learning Paths: overview.md")
    (ROOT / "mkdocs.site.yml").write_text(cfg, encoding="utf-8")
    print("staged", SRC)
    result = subprocess.run([sys.executable, "-m", "mkdocs", "build", "-f", "mkdocs.site.yml"], cwd=ROOT)
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
