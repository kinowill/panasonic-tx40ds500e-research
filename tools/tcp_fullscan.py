#!/usr/bin/env python3
"""Authorized read-only TCP connect scan.

Use only on a device you own or are explicitly authorized to test.
"""

import argparse
import asyncio
import json
import sys
import time

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


async def probe(host, port, timeout, sem, results):
    async with sem:
        try:
            fut = asyncio.open_connection(host, port)
            reader, writer = await asyncio.wait_for(fut, timeout=timeout)
            writer.close()
            try:
                await writer.wait_closed()
            except Exception:
                pass
            results.append(port)
            print("OPEN", port, flush=True)
        except Exception:
            pass


async def main_async(host, ports, concurrency, timeout):
    sem = asyncio.Semaphore(concurrency)
    results = []
    tasks = [asyncio.create_task(probe(host, p, timeout, sem, results)) for p in ports]
    await asyncio.gather(*tasks)
    return sorted(results)


def parse_ports(spec):
    if "-" in spec:
        start, end = spec.split("-", 1)
        return range(int(start), int(end) + 1)
    return [int(x) for x in spec.split(",") if x.strip()]


def main():
    ap = argparse.ArgumentParser(description="Read-only TCP scan")
    ap.add_argument("host", help="target IPv4/hostname")
    ap.add_argument("--ports", default="1-65535", help="e.g. 1-1024 or 80,443,55000")
    ap.add_argument("--concurrency", type=int, default=200)
    ap.add_argument("--timeout", type=float, default=0.35)
    ap.add_argument("--json", help="write JSON result")
    args = ap.parse_args()

    ports = list(parse_ports(args.ports))
    t0 = time.time()
    open_ports = asyncio.run(main_async(args.host, ports, args.concurrency, args.timeout))
    elapsed = round(time.time() - t0, 1)
    print("open:", open_ports)
    print("elapsed_s:", elapsed)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump({"host": args.host, "open": open_ports, "elapsed_s": elapsed}, fh, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
