#!/usr/bin/env python3
"""Reads a solver's model ("v" lines) and checks from the definition that the chosen grid points number
at least K and contain no three collinear. Usage: solver ... | check_model.py N K"""
import sys
from itertools import combinations
n, K = int(sys.argv[1]), int(sys.argv[2])
lits = [int(t) for l in sys.stdin if l.startswith('v') for t in l.split()[1:]]
pts = [((v - 1) // (n * n), ((v - 1) // n) % n, (v - 1) % n) for v in lits if 0 < v <= n ** 3]
bad = 0
for a, b, c in combinations(pts, 3):
    u = (b[0] - a[0], b[1] - a[1], b[2] - a[2]); w = (c[0] - a[0], c[1] - a[1], c[2] - a[2])
    cr = (u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0])
    if cr == (0, 0, 0):
        bad += 1
print(f"model: {len(pts)} points, collinear triples: {bad}, wanted at least {K}:", "OK" if bad == 0 and len(pts) >= K else "FAIL")
