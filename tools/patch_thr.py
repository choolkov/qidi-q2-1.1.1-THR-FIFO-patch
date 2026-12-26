#!/usr/bin/env python3
"""Build and verify the LIS2DW FIFO fix for QIDI Q2 toolhead firmware V1.0.5.

Never reads or writes the printer. Stock QD_Q2_THR is bundled in this repo
(GPL-3.0, see NOTICE.md); --download fetches the official Q2_V1.1.1.zip instead.
"""
import argparse
import hashlib
import json
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAN = json.loads((ROOT / "patches/q2-thr-lis2dw-fifo-v1.json").read_text())
SRC = MAN["stock_source"]
THR = MAN["thr"]


def load_stock(args):
    if args.download:
        with tempfile.TemporaryDirectory() as td:
            dest = Path(td) / SRC["archive"]
            print(f"downloading {SRC['url']}")
            urllib.request.urlretrieve(SRC["url"], dest)
            with zipfile.ZipFile(dest) as z:
                return z.read(SRC["member"])
    return (ROOT / SRC["member"]).read_bytes()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="download official Q2_V1.1.1.zip from QIDI GitHub")
    ap.add_argument("--dry-run", action="store_true", help="verify without writing output")
    args = ap.parse_args()

    data = bytearray(load_stock(args))
    if len(data) != SRC["size"]:
        raise SystemExit(f"stock size mismatch: {len(data)} != {SRC['size']}")
    got = hashlib.sha256(data).hexdigest()
    if got != SRC["stock_sha256"]:
        raise SystemExit(f"stock sha256 mismatch: {got} != {SRC['stock_sha256']}")
    print(f"stock OK: {SRC['member']}, {len(data)} bytes, {got}")

    for p in THR["patches"]:
        off = int(p["offset"], 16)
        before = bytes.fromhex(p["before"])
        after = bytes.fromhex(p["after"])
        if data[off:off + 2] != before:
            raise SystemExit(f"unexpected bytes at {p['address']}: {data[off:off+2].hex()} != {p['before']}")
        data[off:off + 2] = after

    out = bytes(data)
    digest = hashlib.sha256(out).hexdigest()
    if digest != THR["patched_sha256"]:
        raise SystemExit(f"patched sha256 mismatch: {digest} != {THR['patched_sha256']}")
    print(f"patched OK: {len(out)} bytes, {digest}")
    for p in THR["patches"]:
        print(f"  {p['address']}: {p['before']} -> {p['after']} : {p['description']}")
    if not args.dry_run:
        target = ROOT / MAN["outputs"]["thr"]
        target.write_bytes(out)
        print(f"written: {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
