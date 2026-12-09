#!/usr/bin/env python3
"""Regenerate evidence/manifest.csv from the repository contents.

Run from anywhere:
  python evidence/make_manifest.py
"""

import csv
import hashlib
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCLUDE_DIRS = {".git", "__pycache__", "venv", ".venv", ".pytest_cache", ".mypy_cache"}
EXCLUDE_FILES = {"manifest.csv"}


def main():
    rows = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        for name in files:
            if name in EXCLUDE_FILES:
                continue
            path = os.path.join(base, name)
            rel = os.path.relpath(path, ROOT).replace("\\", "/")
            digest = hashlib.sha256(open(path, "rb").read()).hexdigest().upper()
            rows.append((rel, os.path.getsize(path), digest))

    rows.sort()
    out = os.path.join(ROOT, "evidence", "manifest.csv")
    with open(out, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["relative_path", "size_bytes", "sha256"])
        writer.writerows(rows)
    print("wrote", out, "rows", len(rows))


if __name__ == "__main__":
    main()
