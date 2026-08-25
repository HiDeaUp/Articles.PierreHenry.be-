#!/usr/bin/env python3
"""Validate article wording and image markup before Hugo builds."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTICLE_DIR = ROOT / "content" / "blog"

BANNED_PATTERNS = {
    "Firstly": r"\bfirstly\b",
    "Endless": r"\bendless\b",
    "Steadily": r"\bsteadily\b",
    "Secondly": r"\bsecondly\b",
    "Lastly": r"\blastly\b",
    "Shape": r"\bshape\b",
    "Sharp": r"\bsharp\b",
    "One must consider": r"\bone must consider\b",
    "forefront": r"\bforefront\b",
    "Unleash": r"\bunleash\b",
    "Effortless": r"\beffortless\b",
    "Embrace": r"\bembrace\b",
    "Embark": r"\bembark\b",
    "Delve": r"\bdelve\b",
    "Streamline": r"\bstreamline\b",
    "Seamless": r"\bseamless(?:ly)?\b",
    "Unveil": r"\bunveil\b",
    "Unmask": r"\bunmask\b",
    "Game-changer": r"\bgame[ -]changer\b",
    "Evolving": r"\bevolving\b",
    "Transformative experience": r"\btransformative experience\b",
    "Let's Dive": r"\blet[’']s dive(?: in)?\b",
    "Cutting-edge technology": r"\bcutting[ -]edge technology\b",
    "Digital Age": r"\bdigital age\b",
    "Fast-paced": r"\bfast[ -]paced\b",
    "Unlock": r"\bunlock\b",
    "Supercharge": r"\bsupercharge\b",
    "Indulge": r"\bindulge\b",
}

FENCE_RE = re.compile(r"^\s*(```|~~~)")
RAW_IMAGE_RE = re.compile(r"!\[[^]]*\]\([^)]*\)|<img\b", re.IGNORECASE)
FIGURE_RE = re.compile(r"\{\{<\s*figure\b([^>]*)>\}\}")


def scan_lines(text: str):
    """Yield prose lines while preserving line numbers."""
    in_fence = False
    frontmatter = False
    frontmatter_closed = False

    for line_number, line in enumerate(text.splitlines(), start=1):
        if line_number == 1 and line.strip() == "+++":
            frontmatter = True
            continue

        if frontmatter and line.strip() == "+++":
            frontmatter = False
            frontmatter_closed = True
            continue

        if frontmatter:
            if line.lstrip().startswith("original_title"):
                continue
            yield line_number, line
            continue

        if frontmatter_closed and FENCE_RE.match(line):
            in_fence = not in_fence
            continue

        if not in_fence:
            yield line_number, re.sub(r"`[^`]*`", "", line)


def validate_article(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    issues: list[str] = []

    if not re.search(r"(?m)^draft\s*=\s*false\s*$", text):
        issues.append(f"{path}: frontmatter must contain draft = false")

    for line_number, line in scan_lines(text):
        if "—" in line:
            issues.append(f"{path}:{line_number}: em dash found")

        if RAW_IMAGE_RE.search(line):
            issues.append(
                f"{path}:{line_number}: use the figure shortcode for article images"
            )

        for label, pattern in BANNED_PATTERNS.items():
            if re.search(pattern, line, re.IGNORECASE):
                issues.append(f"{path}:{line_number}: discouraged wording: {label}")

    for match in FIGURE_RE.finditer(text):
        attributes = match.group(1)
        line_number = text.count("\n", 0, match.start()) + 1
        for attribute in ("src", "alt", "title", "caption"):
            if not re.search(rf'\b{attribute}="[^"]+"', attributes):
                issues.append(
                    f"{path}:{line_number}: figure shortcode needs {attribute}"
                )

    return issues


def main() -> int:
    paths = sorted(path for path in ARTICLE_DIR.glob("*.md") if not path.name.startswith("_"))
    issues = [issue for path in paths for issue in validate_article(path)]

    if issues:
        print("\n".join(issues))
        return 1

    print(f"Checked {len(paths)} article files: style rules passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
