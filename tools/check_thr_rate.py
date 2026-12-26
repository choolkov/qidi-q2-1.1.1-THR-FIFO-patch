#!/usr/bin/env python3
"""Read-only LIS2DW accelerometer rate check on a QIDI Q2 (run on the printer).

Expects Moonraker on 127.0.0.1:7125. Safe: does not flash or modify config;
writes and removes /tmp/lis2dw-wrrate.csv only.
"""
import argparse
import json
import os
import time
import urllib.request

CSV = "/tmp/lis2dw-wrrate.csv"


def post(base, script):
    req = urllib.request.Request(base + "/printer/gcode/script",
                                 data=json.dumps({"script": script}).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return r.status


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1:7125")
    ap.add_argument("--seconds", type=float, default=3.0)
    args = ap.parse_args()
    base = "http://" + args.host
    if os.path.exists(CSV):
        os.remove(CSV)
    post(base, "ACCELEROMETER_MEASURE CHIP=lis2dw")
    time.sleep(args.seconds)
    post(base, "ACCELEROMETER_MEASURE CHIP=lis2dw NAME=wrrate")
    for _ in range(30):
        if os.path.exists(CSV) and os.path.getsize(CSV) > 100:
            break
        time.sleep(0.5)
    if not os.path.exists(CSV):
        raise SystemExit("FAIL: /tmp/lis2dw-wrrate.csv not written by Klipper")
    t = []
    with open(CSV) as fh:
        for line in fh:
            p = line.split(",")
            if p and p[0][:1].isdigit():
                try:
                    t.append(float(p[0]))
                except ValueError:
                    pass
    os.remove(CSV)
    if len(t) < 50:
        raise SystemExit(f"FAIL: only {len(t)} samples")
    dt = [b - a for a, b in zip(t, t[1:])]
    span = t[-1] - t[0]
    rate = round((len(t) - 1) / span)
    gaps = sum(1 for d in dt if d > 0.002)
    print(f"samples={len(t)}  span={span:.2f}s  rate={rate}/s  "
          f"median_dt={sorted(dt)[len(dt)//2]*1000:.3f}ms  max_gap={max(dt)*1000:.3f}ms  gaps>2ms={gaps}")
    print("expected: ~391/s (stock), ~1596/s (patched)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
