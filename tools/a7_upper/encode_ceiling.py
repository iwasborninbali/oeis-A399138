#!/usr/bin/env python3
"""Independent encoding, written from the definition only (not from the claimant's code).

Question: is there a 98-point subset of the n x n x n grid (n = 7) with no three collinear points?
Counting: every point lies on exactly 3 axis-parallel lines; there are 3 n^2 such lines; a line holds
at most 2 chosen points. So |S| = (sum over axis lines of |S ∩ line|) / 3 <= 2 n^2, and |S| = 2 n^2
forces exactly 2 points on every axis-parallel line.
CNF: variable per grid point; for every collinear triple a clause forbidding all three; for every
axis-parallel line "at least two" (for each point of the line: some OTHER point of the line is chosen).
Usage: encode.py N OUT.cnf
"""
import sys
from itertools import combinations
from math import gcd

n = int(sys.argv[1])
pts = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
idx = {p: i + 1 for i, p in enumerate(pts)}

# maximal lines of the grid: a primitive direction (first nonzero coordinate positive) and a start
# point whose predecessor lies outside the grid
dirs = []
r = range(-(n - 1), n)
for dx in r:
    for dy in r:
        for dz in r:
            if (dx, dy, dz) == (0, 0, 0) or gcd(gcd(abs(dx), abs(dy)), abs(dz)) != 1:
                continue
            first = next(c for c in (dx, dy, dz) if c != 0)
            if first > 0:
                dirs.append((dx, dy, dz))
inside = lambda p: all(0 <= c < n for c in p)
lines = []
for d in dirs:
    for p in pts:
        prev = (p[0] - d[0], p[1] - d[1], p[2] - d[2])
        if inside(prev):
            continue
        line, q = [], p
        while inside(q):
            line.append(q)
            q = (q[0] + d[0], q[1] + d[1], q[2] + d[2])
        if len(line) >= 3:
            lines.append((d, line))
axis = [l for d, l in lines if sorted(map(abs, d)) == [0, 0, 1]]
assert len(axis) == 3 * n * n and all(len(l) == n for l in axis)

clauses = set()
triples = 0
for d, l in lines:
    for a, b, c in combinations(l, 3):
        clauses.add(tuple(sorted((-idx[a], -idx[b], -idx[c]))))
        triples += 1
for l in axis:
    for p in l:
        clauses.add(tuple(sorted(idx[q] for q in l if q != p)))
with open(sys.argv[2], 'w') as f:
    f.write(f"p cnf {len(pts)} {len(clauses)}\n")
    for c in sorted(clauses):
        f.write(' '.join(map(str, c)) + ' 0\n')
print(f"n={n}: {len(pts)} points, {len(lines)} lines with >= 3 points, {triples} collinear triples, "
      f"{len(axis)} axis lines, {len(clauses)} clauses")
