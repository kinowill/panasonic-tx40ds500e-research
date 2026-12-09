#!/usr/bin/env python3
"""Verify the SDDL.SEC firmware signature.

The public key is the 256-byte sig_key from the TV's fma5:
  128-byte modulus + 128-byte exponent (big-endian).
The signature is the last 128 bytes of SDDL.SEC.
Scheme: RSA-1024, PKCS#1 v1.5, SHA-1.

This script never prints the key. It prints a SHA-256 fingerprint.
"""

import argparse
import hashlib
import json
import sys


def main():
    ap = argparse.ArgumentParser(description="Verify SDDL.SEC RSA signature")
    ap.add_argument("sddl", help="SDDL.SEC file")
    ap.add_argument("sig_key", help="256-byte sig_key from fma5")
    ap.add_argument("--json", help="write a JSON result")
    args = ap.parse_args()

    sddl = open(args.sddl, "rb").read()
    key = open(args.sig_key, "rb").read()
    if len(key) != 256:
        raise SystemExit(f"sig_key must be 256 bytes, got {len(key)}")
    if len(sddl) <= 128:
        raise SystemExit("SDDL.SEC too short")

    n = int.from_bytes(key[:128], "big")
    e = int.from_bytes(key[128:], "big")
    if n.bit_length() != 1024:
        raise SystemExit(f"unexpected modulus size: {n.bit_length()}")
    if e != 0x11:
        print(f"warning: unexpected exponent {e}, continuing", file=sys.stderr)

    body = sddl[:-128]
    signature = sddl[-128:]
    sha1 = hashlib.sha1(body).digest()
    digest_info = bytes.fromhex("3021300906052b0e03021a05000414") + sha1
    expected = b"\x00\x01" + b"\xff" * (128 - 3 - len(digest_info)) + b"\x00" + digest_info

    em = pow(int.from_bytes(signature, "big"), e, n).to_bytes(128, "big")
    ok = em == expected

    result = {
        "modulus_bits": n.bit_length(),
        "exponent": e,
        "signature_len": len(signature),
        "signed_bytes": len(body),
        "hash": "SHA-1",
        "hash_value": sha1.hex().upper(),
        "pkcs1_v15_sha1_verified": ok,
        "modulus_sha256": hashlib.sha256(key[:128]).hexdigest().upper(),
        "signature_sha256": hashlib.sha256(signature).hexdigest().upper(),
    }
    print(json.dumps(result, indent=2))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(result, fh, indent=2)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
