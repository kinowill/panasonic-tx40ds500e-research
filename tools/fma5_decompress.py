#!/usr/bin/env python3
"""Decode the Panasonic fma5 zlib-block image.

fma5 layout (TX-40DS500E, firmware 3.040):
  base 0x3880000 in PEAKS.bin
  magic 0x0D500000
  54 528 big-endian offsets relative to base
  each offset points to an independent zlib stream
  each stream expands to exactly 4 096 bytes

The output is a UFS2 big-endian image (223 346 688 bytes).
"""

import argparse
import hashlib
import struct
import sys
import zlib

BASE = 0x3880000
BLOCKS = 54528
BLOCK_SIZE = 4096
MAGIC = 0x0D500000


def main():
    ap = argparse.ArgumentParser(description="Decode fma5 from PEAKS.bin")
    ap.add_argument("peaks", help="PEAKS.bin extracted from SDDL.SEC")
    ap.add_argument("output", help="output UFS2 image")
    ap.add_argument("--base", type=lambda x: int(x, 0), default=BASE)
    args = ap.parse_args()

    data = open(args.peaks, "rb").read()
    if len(data) < args.base + 4:
        raise SystemExit("PEAKS.bin too short")
    magic = struct.unpack_from(">I", data, args.base)[0]
    if magic != MAGIC:
        raise SystemExit(f"unexpected magic 0x{magic:08X} at 0x{args.base:X}")

    offsets = list(struct.unpack_from(f">{BLOCKS}I", data, args.base + 4))
    if offsets != sorted(offsets):
        raise SystemExit("offset table is not monotonic")

    h = hashlib.sha256()
    total = 0
    bad = []
    with open(args.output, "wb") as out:
        for i, off in enumerate(offsets):
            start = args.base + off
            end = args.base + offsets[i + 1] if i + 1 < BLOCKS else len(data)
            chunk = data[start:end]
            try:
                block = zlib.decompress(chunk)
            except Exception as exc:
                bad.append((i, hex(start), len(chunk), str(exc)))
                continue
            if len(block) != BLOCK_SIZE:
                bad.append((i, hex(start), len(chunk), f"decoded {len(block)}"))
                continue
            out.write(block)
            h.update(block)
            total += len(block)
            if i % 5000 == 0:
                print(f"{i}/{BLOCKS} {total} bytes", flush=True)

    print("blocks:", BLOCKS)
    print("decoded bytes:", total)
    print("sha256:", h.hexdigest().upper())
    print("errors:", len(bad))
    for item in bad[:10]:
        print(" ", item)
    if bad or total != BLOCKS * BLOCK_SIZE:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
