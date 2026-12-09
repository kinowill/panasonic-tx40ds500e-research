#!/usr/bin/env python3
"""Inventory certificates and key files without printing secrets.

Requires: cryptography (for X.509 / DER / PEM public keys).
Raw key blobs are reported by size and SHA-256 only.
"""

import argparse
import hashlib
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

try:
    from cryptography import x509
    from cryptography.hazmat.primitives.serialization import load_der_public_key, load_pem_public_key
except Exception as exc:
    print("cryptography is required:", exc)
    raise SystemExit(2)


def describe_cert(data):
    try:
        cert = x509.load_pem_x509_certificate(data)
    except Exception:
        try:
            cert = x509.load_der_x509_certificate(data)
        except Exception:
            return None
    return {
        "subject": cert.subject.rfc4514_string(),
        "issuer": cert.issuer.rfc4514_string(),
        "not_before": cert.not_valid_before_utc.isoformat(),
        "not_after": cert.not_valid_after_utc.isoformat(),
        "key_type": type(cert.public_key()).__name__,
        "key_bits": getattr(cert.public_key(), "key_size", None),
        "sig_alg": cert.signature_algorithm_oid.dotted_string,
    }


def describe_pubkey(data):
    for loader in (load_pem_public_key, load_der_public_key):
        try:
            key = loader(data)
            return {
                "key_type": type(key).__name__,
                "key_bits": getattr(key, "key_size", None),
            }
        except Exception:
            continue
    return None


def main():
    ap = argparse.ArgumentParser(description="Certificate/key inventory")
    ap.add_argument("directory", help="directory containing cert/key files")
    ap.add_argument("--json", help="write JSON")
    args = ap.parse_args()

    rows = []
    for name in sorted(os.listdir(args.directory)):
        path = os.path.join(args.directory, name)
        if not os.path.isfile(path):
            continue
        data = open(path, "rb").read()
        row = {
            "file": name,
            "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest().upper(),
        }
        cert = describe_cert(data)
        if cert:
            row.update(cert)
        else:
            pub = describe_pubkey(data)
            if pub:
                row.update(pub)
            else:
                row["kind"] = "raw/opaque"
        rows.append(row)
        print(name, row)

    if args.json:
        import json
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(rows, fh, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
