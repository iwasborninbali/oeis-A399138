#!/usr/bin/env python3
"""CNF for: "the n x n x n grid has a K-point subset with no three collinear points", with the plane lemma.

Same formula as encode_card.py, plus clauses that every K-point solution satisfies (the plane lemma):
 (3) a coordinate plane holds at most 2n chosen points (n parallel lines, two each). With D = 2 n^2 - K, the
     deficits of the n planes of one direction add up to at most D, so at least n - D of them are full
     (exactly 2n points), and in a full plane every line of either in-plane direction holds exactly two.
     Auxiliary f_P for a plane P with f_P -> u2_L for each of the 2n axis lines L in P, and for each direction
     "at most D of the n planes are not full" (one clause per (D+1)-subset of the planes).
 Soundness: from a K-point solution set u1, u2 and f to the truth of their meaning; the lemma makes (3) hold.

Written by the lab's guide from the definition (A399138). If the formula is unsatisfiable, a(n) <= K - 1.

Variables: one per grid point (1 .. n^3), then auxiliaries.
Clauses:
 (1) for every collinear triple of grid points: not all three chosen;
 (2) size: for each of the three axis directions, the n^2 lines of that direction partition the grid and
     each holds at most 2 chosen points (by (1)). For a line L two auxiliaries: u1_L ("at least one chosen
     point on L") and u2_L ("at least two"), with u1_L -> (some point of L), u2_L -> for every point p of L
     (some other point of L), u2_L -> u1_L. Then |S| >= #true(u1) + #true(u2) over the lines of one
     direction. The formula demands that at most D = 2 n^2 - K of these 2 n^2 auxiliaries are false
     (sequential counter of Sinz), separately for each direction listed in DIRS.
Soundness of "UNSAT => no K-point set": from an admissible S with |S| >= K choose a K-subset (still
admissible), set u1_L, u2_L to the truth of their meaning; then in every direction exactly K auxiliaries
are true, all clauses hold. So a K-point admissible set gives a model.

Usage: encode_card_planes.py N K OUT.cnf [DIRS [FULL]]
  DIRS: how many axis directions get the counter (1..3, default 3)
  FULL: "i,j,k": a case of the lemma's disjunction: adds the unit clauses f_(x=i), f_(y=j), f_(z=k).
        The formula without FULL contains, when D = n - 1, the clause (f_(a=0) or ... or f_(a=n-1)) for each
        direction a, so it is unsatisfiable exactly when all n^3 cases are (pure logic, no geometry).
"""
import sys
from itertools import combinations
from math import gcd

n, K, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
ndirs = int(sys.argv[4]) if len(sys.argv) > 4 else 3
full = tuple(int(v) for v in sys.argv[5].split(',')) if len(sys.argv) > 5 else None
pts = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
idx = {p: i + 1 for i, p in enumerate(pts)}
nvars = len(pts)
clauses = []

def new():
    global nvars
    nvars += 1
    return nvars

inside = lambda p: all(0 <= c < n for c in p)
dirs = []
r = range(-(n - 1), n)
for dx in r:
    for dy in r:
        for dz in r:
            if (dx, dy, dz) == (0, 0, 0) or gcd(gcd(abs(dx), abs(dy)), abs(dz)) != 1:
                continue
            if next(c for c in (dx, dy, dz) if c != 0) > 0:
                dirs.append((dx, dy, dz))
triples = set()
nlines = 0
for d in dirs:
    for p in pts:
        if inside((p[0] - d[0], p[1] - d[1], p[2] - d[2])):
            continue
        line, q = [], p
        while inside(q):
            line.append(idx[q])
            q = (q[0] + d[0], q[1] + d[1], q[2] + d[2])
        if len(line) >= 3:
            nlines += 1
            for t in combinations(line, 3):
                triples.add(t)
for a, b, c in sorted(triples):
    clauses.append((-a, -b, -c))

U2 = {}
D = 2 * n * n - K
assert D >= 0
for axis in range(ndirs):
    others = [i for i in range(3) if i != axis]
    lits = []
    for a in range(n):
        for b in range(n):
            line = []
            for c in range(n):
                p = [0, 0, 0]
                p[others[0]], p[others[1]], p[axis] = a, b, c
                line.append(idx[tuple(p)])
            u1, u2 = new(), new()
            U2[(axis, a, b)] = u2
            clauses.append((-u1, *line))
            for p in line:
                clauses.append((-u2, *[q for q in line if q != p]))
            clauses.append((-u2, u1))
            lits += [u1, u2]
    # at most D of the literals in lits are false: sequential counter over y_i = not lits[i]
    m = len(lits)
    if D == 0:
        for l in lits:
            clauses.append((l,))
        continue
    s = [[new() for _ in range(D)] for _ in range(m)]
    y = [-l for l in lits]
    clauses.append((-y[0], s[0][0]))
    for j in range(1, D):
        clauses.append((-s[0][j],))
    for i in range(1, m):
        clauses.append((-y[i], s[i][0]))
        clauses.append((-s[i - 1][0], s[i][0]))
        for j in range(1, D):
            clauses.append((-y[i], -s[i - 1][j - 1], s[i][j]))
            clauses.append((-s[i - 1][j], s[i][j]))
        clauses.append((-y[i], -s[i - 1][D - 1]))
# (3) the plane lemma
if ndirs == 3 and D < n:
    from itertools import combinations as comb
    for axis in range(3):
        fvars = []
        for v in range(n):
            fv = new(); fvars.append(fv)
            for b in range(3):
                if b == axis: continue
                c = 3 - axis - b
                for w in range(n):              # the line of direction b in the plane axis = v at coordinate c = w
                    key = [0, 0, 0]; key[axis], key[c] = v, w
                    clauses.append((-fv, U2[(b, key[[i for i in range(3) if i != b][0]], key[[i for i in range(3) if i != b][1]])]))
        for sub in comb(fvars, D + 1):
            clauses.append(tuple(sub))
        if full is not None:
            clauses.append((fvars[full[axis]],))
with open(out, 'w') as f:
    f.write(f"p cnf {nvars} {len(clauses)}\n")
    for c in clauses:
        f.write(' '.join(map(str, c)) + ' 0\n')
print(f"n={n} K={K}: {len(pts)} points, {nlines} lines with >= 3 points, {len(triples)} collinear triples, "
      f"deficit {D}, counters on {ndirs} direction(s), {nvars} variables, {len(clauses)} clauses")
