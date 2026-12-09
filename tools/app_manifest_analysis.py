#!/usr/bin/env python3
"""Parse Panasonic app Info.plist manifests into a CSV matrix.

Input: an extracted fma5 `local/application` directory.
Output: CSV with product_id, title, module, priority, flags, boot_url.
"""

import argparse
import collections
import csv
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

KEYS = [
    "title",
    "module",
    "priority",
    "removable",
    "restricted",
    "lockable",
    "ignore_app",
    "latest_check",
    "boot_url",
    "arg",
]


def parse_plist(path):
    values = {}
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if "=" not in line:
                continue
            key, val = line.split("=", 1)
            values.setdefault(key.strip(), val.strip())
    return values


def main():
    ap = argparse.ArgumentParser(description="Parse app manifests")
    ap.add_argument("application_dir", help="path to fma5/local/application")
    ap.add_argument("output_csv", help="CSV output path")
    args = ap.parse_args()

    rows = []
    for product_id in sorted(os.listdir(args.application_dir)):
        path = os.path.join(args.application_dir, product_id, "Info.plist")
        if not os.path.isfile(path):
            continue
        values = parse_plist(path)
        row = {"product_id": product_id}
        for key in KEYS:
            row[key] = values.get(key, "")
        rows.append(row)

    with open(args.output_csv, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["product_id"] + KEYS)
        writer.writeheader()
        writer.writerows(rows)

    print("manifests:", len(rows))
    for key in ("module", "removable", "restricted", "lockable", "ignore_app"):
        counts = collections.Counter(row[key] or "(absent)" for row in rows)
        print(key, dict(counts))
    print("wrote", args.output_csv)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
