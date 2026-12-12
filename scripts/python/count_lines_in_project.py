#!/usr/bin/env python3
"""
Count lines in .py, .html, .js, .css files.
- Excludes entire folders listed in EXCLUDE_DIRS
- Excludes specific filenames listed in EXCLUDE_FILES
- Prints results sorted by line count (highest first)
"""

import os
from pathlib import Path

# ──────────────────────────────────────────────
# Configuration – edit these lists as needed
# ──────────────────────────────────────────────
EXCLUDE_DIRS = [
    "migrations",
    "node_modules",
    "__pycache__",
    ".git",
    "venv",
    ".venv",
    "dist",
    "build",
]

EXCLUDE_FILES = [
    # e.g. "secret_config.py", "vendor.js"
]

EXTENSIONS = {".py", ".html", ".js", ".css"}
# ──────────────────────────────────────────────


def count_lines(filepath: str) -> int:
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            return sum(1 for _ in f)
    except Exception:
        return 0


def main():
    results = []

    for root, dirs, files in os.walk("."):
        # Prune excluded directories (modifies dirs in-place)
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]

        for filename in files:
            if filename in EXCLUDE_FILES:
                continue

            if Path(filename).suffix.lower() in EXTENSIONS:
                full_path = os.path.join(root, filename)
                line_count = count_lines(full_path)
                results.append((line_count, full_path))

    # Sort by line count (highest first)
    results.sort(key=lambda x: x[0], reverse=True)

    # Pretty print
    total = 0
    for lines, path in results:
        print(f"{lines:>8}  {path}")
        total += lines

    print("-" * 50)
    print(f"{total:,}".replace(",", ".") + "  total")


if __name__ == "__main__":
    main()
