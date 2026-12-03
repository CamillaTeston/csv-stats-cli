#!/usr/bin/env python3
import csv, statistics, sys

if __name__ == "__main__":
    vals = sorted(float(r[sys.argv[2]]) for r in csv.DictReader(open(sys.argv[1])) if r.get(sys.argv[2]))
    p95 = vals[int(0.95 * (len(vals) - 1))]
    print(f"n={len(vals)} min={vals[0]:.3f} mean={statistics.mean(vals):.3f} p95={p95:.3f} max={vals[-1]:.3f}")
