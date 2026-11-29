#!/usr/bin/env python3
"""Check of the witness file from the definition (written by the lab's guide, 29 Nov 2026; shares no code with
check_table.py or the programs that found the configurations).

For every block "n = N, M points ...:" of witnesses/a399138.txt: reads every triple (x,y,z) that follows, and requires
M distinct points with coordinates in 0..N-1 and no three of them collinear. Collinearity is tested by lines, not by
triples: for every pair p < q the primitive direction and the first grid point of the line through them identify the
line; a line that collects three points is a failure. A second, plain test (the cross product of every triple) runs
for n <= 7 and must agree.

Usage: check_witnesses_guide.py [FILE]
"""
import sys, re, os
from math import gcd
from itertools import combinations
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'witnesses', 'a399138.txt')
blocks, cur = [], None
for line in open(path):
    m = re.match(r'^n = (\d+), (\d+) points', line)
    if m:
        cur = [int(m.group(1)), int(m.group(2)), []]; blocks.append(cur); continue
    if cur is not None:
        cur[2] += [tuple(map(int, t)) for t in re.findall(r'\((\d+),\s*(\d+),\s*(\d+)\)', line)]
assert blocks, "no blocks found"

def line_key(p, q):
    d = [q[i] - p[i] for i in range(3)]
    g = gcd(gcd(abs(d[0]), abs(d[1])), abs(d[2]))
    d = [x // g for x in d]
    if d < [0, 0, 0]: d = [-x for x in d]            # one sign per direction
    k = min((p[i] // d[i] if d[i] > 0 else (p[i] - n + 1) // d[i]) for i in range(3) if d[i] != 0)
    start = tuple(p[i] - k * d[i] for i in range(3))  # the first grid point of the line in direction -d
    while all(0 <= start[i] - d[i] < n for i in range(3)): start = tuple(start[i] - d[i] for i in range(3))
    return tuple(d), start

sizes = []
for n, m, pts in blocks:
    assert len(pts) == m == len(set(pts)), (n, m, len(pts), len(set(pts)))
    assert all(0 <= c < n for p in pts for c in p), n
    on = {}
    for p, q in combinations(sorted(pts), 2):
        on.setdefault(line_key(p, q), set()).update((p, q))
    worst = max(len(s) for s in on.values()) if on else 1
    assert worst <= 2, (n, "three collinear points")
    if n <= 7:
        for a, b, c in combinations(pts, 3):
            u = [b[i] - a[i] for i in range(3)]; v = [c[i] - a[i] for i in range(3)]
            assert (u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0]) != (0, 0, 0), (n, a, b, c)
    sizes.append((n, m))
    print(f"n = {n}: {m} distinct points in range, no three collinear ({len(on)} lines through pairs, none with a third point)")
print("sizes:", ', '.join(str(m) for _, m in sizes))
print("WITNESSES PASS")
