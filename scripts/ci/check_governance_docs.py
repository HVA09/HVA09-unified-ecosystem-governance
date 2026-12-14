#!/usr/bin/env python3
"""Validate maintained governance Markdown using only Python stdlib."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
REQUIRED_FILES = (
    "README.md",
    "docs/UNIFIED_SCOPE_3_WORKSTREAMS_2026-12-05.md",
    "docs/UNIFIED_ECOSYSTEM_MASTER_PLAN.md",
    "docs/TASK_REGISTER.md",
    "docs/DECISION_REGISTER.md",
    "docs/SOURCE_DOCUMENT_CATALOG.md",
    "archive/README.md",
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)]+)\)")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
HTML_ID_RE = re.compile(r"""(?:id|name)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)

def maintained_markdown_files(root: Path = ROOT) -> list[Path]:
    return sorted(path for path in root.rglob("*.md")
        if ".git" not in path.parts and "source-snapshots" not in path.parts
        and not any(part.startswith(".") for part in path.relative_to(root).parts))

def without_code(text: str) -> str:
    lines, active, char, length = [], False, "", 0
    for line in text.splitlines():
        match = re.match(r"^\s*(\x60{3,}|~{3,})", line)
        if match:
            token = match.group(1)
            if not active:
                active, char, length = True, token[0], len(token)
            elif token[0] == char and len(token) >= length:
                active = False
            continue
        if not active:
            lines.append(line)
    return "\n".join(lines)

def slug_heading(heading: str) -> str:
    tick = chr(96)
    heading = re.sub(tick + r"([^" + tick + r"]*)" + tick, r"\1", heading)
    heading = re.sub(r"<[^>]+>", "", heading).strip().lower()
    heading = re.sub(r"[^\w\- ]", "", heading, flags=re.UNICODE)
    return re.sub(r"\s+", "-", heading)

def anchors_for(path: Path) -> set[str]:
    text = without_code(path.read_text(encoding="utf-8"))
    anchors = set(HTML_ID_RE.findall(text))
    counts: dict[str, int] = {}
    for line in text.splitlines():
        match = HEADING_RE.match(line)
        if match:
            slug = slug_heading(match.group(2))
            count = counts.get(slug, 0)
            anchors.add(slug if count == 0 else f"{slug}-{count}")
            counts[slug] = count + 1
    return anchors

def check_required_files(root: Path = ROOT) -> list[str]:
    return [f"Missing required governance file: {name}" for name in REQUIRED_FILES
            if not (root / name).is_file()]

def check_internal_links(root: Path = ROOT) -> list[str]:
    errors = []
    for source in maintained_markdown_files(root):
        text = without_code(source.read_text(encoding="utf-8"))
        for line_number, line in enumerate(text.splitlines(), 1):
            for match in LINK_RE.finditer(line):
                raw = match.group(1).strip()
                if raw.startswith("<") and raw.endswith(">"):
                    raw = raw[1:-1]
                destination = raw.split(maxsplit=1)[0].strip()
                if not destination:
                    continue
                parsed = urlsplit(destination)
                if parsed.scheme or parsed.netloc:
                    continue
                target = source if not parsed.path else (source.parent / unquote(parsed.path)).resolve()
                try:
                    target.relative_to(root.resolve())
                except ValueError:
                    errors.append(f"{source.relative_to(root)}:{line_number}: link escapes repository: {destination}")
                    continue
                if target.is_dir():
                    index_file = next((p for p in (target / "README.md", target / "index.md") if p.is_file()), None)
                    if index_file is None and not parsed.fragment:
                        continue
                    target = index_file or target
                if not target.is_file():
                    errors.append(f"{source.relative_to(root)}:{line_number}: missing target: {destination}")
                    continue
                fragment = unquote(parsed.fragment)
                if fragment and target.suffix.lower() == ".md" and fragment not in anchors_for(target):
                    errors.append(f"{source.relative_to(root)}:{line_number}: {destination} has missing anchor #{fragment}")
    return errors

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--required-files", action="store_true")
    parser.add_argument("--internal-links", action="store_true")
    args = parser.parse_args(argv)
    if not args.required_files and not args.internal_links:
        parser.error("select at least one check")
    errors = []
    if args.required_files:
        errors.extend(check_required_files())
    if args.internal_links:
        errors.extend(check_internal_links())
    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        print(f"{len(errors)} documentation error(s) found.", file=sys.stderr)
        return 1
    print("Documentation checks passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
