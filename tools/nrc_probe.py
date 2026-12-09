#!/usr/bin/env python3
"""Read-only NRC probe for Panasonic VIERA TVs.

Only GET ddd.xml and X_GetAppList. No key, no app launch, no write.
"""

import argparse
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

URN = "urn:panasonic-com:service:p00NetworkControl:1"


def fetch(url, timeout=8):
    req = urllib.request.Request(url, headers={"User-Agent": "tx40ds500e-research/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read(2_000_000)


def soap(host, action, params="", port=55000, timeout=8):
    body = (
        '<?xml version="1.0" encoding="utf-8"?>'
        '<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/" '
        's:encodingStyle="http://schemas.xmlsoap.org/soap/encoding/">'
        "<s:Body>"
        f'<u:{action} xmlns:u="{URN}">{params}</u:{action}>'
        "</s:Body></s:Envelope>"
    ).encode("utf-8")
    req = urllib.request.Request(
        f"http://{host}:{port}/nrc/control_0",
        data=body,
        method="POST",
        headers={
            "Content-Type": 'text/xml; charset="utf-8"',
            "SOAPACTION": f'"{URN}#{action}"',
            "User-Agent": "tx40ds500e-research/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "replace")


def text_of(xml_text):
    try:
        root = ET.fromstring(xml_text)
        return [el.text.strip() for el in root.iter() if el.text and el.text.strip()]
    except ET.ParseError:
        return re.findall(r">([^<>]+)<", xml_text)


def main():
    ap = argparse.ArgumentParser(description="Read-only Panasonic NRC probe")
    ap.add_argument("host", help="TV IPv4 address or hostname")
    ap.add_argument("--port", type=int, default=55000)
    args = ap.parse_args()

    ddd_url = f"http://{args.host}:{args.port}/nrc/ddd.xml"
    print("target:", ddd_url)
    try:
        status, body = fetch(ddd_url, timeout=8)
        print("ddd.xml:", status, len(body), "bytes")
        xml = body.decode("utf-8", "replace")
        root = ET.fromstring(xml)
        for tag in ("friendlyName", "modelName", "modelNumber", "X_VERSION"):
            for el in root.iter():
                if el.tag.split("}")[-1] == tag and el.text:
                    print(f"{tag}: {el.text.strip()}")
                    break
        if "X_GetEncryptSessionId" in xml:
            print("encryption: X_GetEncryptSessionId present")
        else:
            print("encryption: X_GetEncryptSessionId absent")
    except Exception as exc:
        print("ddd.xml error:", type(exc).__name__, exc)
        return 2

    try:
        resp = soap(args.host, "X_GetAppList", "", port=args.port)
        vals = text_of(resp)
        print("X_GetAppList values:", len(vals))
        for val in vals:
            print(" ", val)
    except Exception as exc:
        print("X_GetAppList error:", type(exc).__name__, exc)
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
