#!/usr/bin/env python3
"""Control of encode_card_planes.py on n = 3, K = 16 against brute force (written by the lab's guide).

1. Brute force: all 16-point subsets of the 3 x 3 x 3 grid with no three collinear points.
2. The plane lemma on them: every solution has a full plane (6 points) in each direction.
3. The encoder: for the formula without a case, and for each of the 27 cases FULL = i,j,k, all models are
   enumerated (projected to the 27 point variables, by blocking clauses) and compared with brute force:
   without a case the models must be exactly the brute-force solutions; with a case exactly those solutions
   in which the planes x = i, y = j, z = k are full.
"""
import subprocess, sys, os, tempfile
from itertools import combinations
n, K = 3, 16
here = os.path.dirname(os.path.abspath(__file__))
pts = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
def col(a, b, c):
    u = [b[i] - a[i] for i in range(3)]; v = [c[i] - a[i] for i in range(3)]
    return u[1]*v[2] - u[2]*v[1] == 0 and u[2]*v[0] - u[0]*v[2] == 0 and u[0]*v[1] - u[1]*v[0] == 0
bad = {}
for i, j, k in combinations(range(27), 3):
    if col(pts[i], pts[j], pts[k]):
        bad.setdefault((i, j), []).append(k)
sols = []
def rec(start, chosen, banned):
    if len(chosen) + (27 - start) < K: return
    if len(chosen) == K:
        sols.append(frozenset(chosen)); return
    for p in range(start, 27):
        if p in banned: continue
        nb = set(banned)
        for q in chosen:
            a, b = min(p, q), max(p, q)
            for k in range(27):
                if k != a and k != b and col(pts[a], pts[b], pts[k]): nb.add(k)
        rec(p + 1, chosen + [p], nb)
rec(0, [], set())
brute = set(sols)
print(f"brute force: {len(brute)} sets of {K} points with no three collinear")
def full_planes(s):
    return [[v for v in range(n) if sum(1 for p in s if pts[p][a] == v) == 2 * n] for a in range(3)]
assert all(all(len(fp) >= 1 for fp in full_planes(s)) for s in brute), "lemma fails on a brute-force solution"
print("plane lemma holds on every one of them (a full plane in each direction)")

def models(case):
    with tempfile.TemporaryDirectory() as d:
        cnf = os.path.join(d, 'f.cnf')
        args = [sys.executable, os.path.join(here, 'encode_card_planes.py'), str(n), str(K), cnf, '3'] + ([','.join(map(str, case))] if case else [])
        subprocess.run(args, check=True, stdout=subprocess.DEVNULL)
        lines = open(cnf).read().split('\n')
        head = lines[0].split(); nv, nc = int(head[2]), int(head[3]); body = [l for l in lines[1:] if l]
        found = set()
        while True:
            open(cnf, 'w').write(f"p cnf {nv} {len(body)}\n" + '\n'.join(body) + '\n')
            r = subprocess.run(['cadical', '-q', cnf], capture_output=True, text=True).stdout
            if 's SATISFIABLE' not in r:
                assert 's UNSATISFIABLE' in r; break
            lits = [int(t) for l in r.split('\n') if l.startswith('v ') for t in l[2:].split()]
            m = frozenset(v - 1 for v in lits if 0 < v <= 27)
            assert m not in found
            found.add(m)
            body.append(' '.join(str(-(p + 1)) if p in m else str(p + 1) for p in range(27)) + ' 0')
        return found
m0 = models(None)
print(f"encoder without a case: {len(m0)} models on the point variables; equal to brute force: {m0 == brute}")
assert m0 == brute
total = 0
for i in range(n):
    for j in range(n):
        for k in range(n):
            want = {s for s in brute if i in full_planes(s)[0] and j in full_planes(s)[1] and k in full_planes(s)[2]}
            got = models((i, j, k)); total += len(got)
            assert got == want, (i, j, k, len(got), len(want))
print(f"encoder with each of the 27 cases: models equal to the brute-force solutions with those planes full (sum over cases {total})")
print("CONTROL PASSED")
