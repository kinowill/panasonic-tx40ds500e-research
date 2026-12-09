#!/usr/bin/env python3
"""Regenerate evidence/manifest.csv from the Git index.

Using the index (not the working tree) makes hashes independent of
Windows CRLF checkout settings. Stage files before running:

  git add .
  python evidence/make_manifest.py
  git add evidence/manifest.csv
"""

import csv
import hashlib
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCLUDE = {"evidence/manifest.csv"}


def git(*args):
    return subprocess.check_output(["git", "-C", ROOT, *args])


def main():
    try:
        names = git("ls-files", "-z").split(b"\x00")
    except Exception as exc:
        print("git ls-files failed:", exc, file=sys.stderr)
        return 2

    rows = []
    for raw in names:
        if not raw:
            continue
        rel = raw.decode("utf-8", "replace").replace("\\", "/")
        if rel in EXCLUDE:
            continue
        try:
            data = git("show", ":" + rel)
        except subprocess.CalledProcessError:
            print("skip (not in index):", rel, file=sys.stderr)
            continue
        rows.append((rel, len(data), hashlib.sha256(data).hexdigest().upper()))

    rows.sort()
    out = os.path.join(ROOT, "evidence", "manifest.csv")
    with open(out, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["relative_path", "size_bytes", "sha256"])
        writer.writerows(rows)
    print("wrote", out, "rows", len(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
