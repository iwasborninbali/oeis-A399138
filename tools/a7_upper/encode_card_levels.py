#!/usr/bin/env python3
"""CNF for: "the n x n x n grid has a subset of at least K points with no three collinear", with plane levels.

Written by the lab's guide from the definition (A399138). If the formula is unsatisfiable, a(n) <= K - 1.

Variables: one per grid point (1 .. n^3), then auxiliaries.
Base clauses (the same as encode_card.py):
 (1) for every collinear triple of grid points: not all three chosen;
 (2) size: for each axis direction, the n^2 lines of that direction partition the grid and each holds at most 2
     chosen points (by (1)). For a line L: u1_L ("at least one chosen point on L") and u2_L ("at least two"), with
     u1_L -> (some point of L), u2_L -> for every point p of L (some other point of L), u2_L -> u1_L. At most
     D = 2 n^2 - K of the 2 n^2 auxiliaries of one direction are false (sequential counter), for each direction.
Plane levels (clauses that every solution satisfies once the auxiliaries are given the truth of their meaning):
 (3) Call the deficit of a coordinate plane P the number 2n - |S and P| >= 0. For each direction b inside P the n
     lines of direction b in P partition P, so the deficit of P equals the number of false auxiliaries among
     the 2n auxiliaries u1_L, u2_L of these lines. For j = 0 .. J-1 an auxiliary t_(P,j) meaning "the deficit of P
     is at most j", with: t_(P,j) -> for every (j+1)-subset of those 2n auxiliaries, not all false (both in-plane
     directions); t_(P,j) -> t_(P,j+1).
 (4) The n planes of one direction partition the grid, so their deficits add up to 2 n^2 - |S| <= D, and the
     number of false t_(P,j) of a plane is min(J, deficit of P) <= deficit of P. Hence: at most D of the n*J
     auxiliaries t of one direction are false (sequential counter), for each direction.
Soundness of "UNSAT => no set of K points": from an admissible S with |S| >= K take a subset of exactly K points
(still admissible) and set every auxiliary to the truth of its meaning for that subset; (1)-(4) hold by the
arguments above. So an admissible set of at least K points gives a model in which the auxiliaries mean what they say.

Cases: CASE = "c0,c1,c2", one token per direction: a number v adds the unit clause t_((a,v),0) ("the plane a = v is
full"), the token "-" adds the unit clauses not t_((a,v),0) for all v ("no plane of direction a is full"), the token
"x" adds nothing (a direction described by PROFILES instead). For each
direction the n+1 tokens cover every truth assignment of the t_((a,v),0), so if every one of the (n+1)^3 cases is
unsatisfiable, no model exists, in particular not the one built from a K-point set above.
 (5) Only in a case with the token "-" for direction a, and only when D = n: in the model built from a set of
     exactly K points the deficits of the n planes of direction a add up to exactly D = n and none is 0, so each
     is exactly 1; then inside each such plane, for each in-plane direction, exactly one line has fewer than two
     points. The clause "some u2 of these n lines is false" is added for every plane of direction a and both
     in-plane directions. (This is true of that model, not of every model of (1)-(4): it removes models that
     stand for larger sets.)

 (6) Sub-cases: SUB = "b:i:j,b:i:j,...": each item adds the unit clause "not u2" for the line of direction b whose
     other two coordinates (in increasing order of axis) are i and j: "this line holds fewer than two points".
     A list of sub-cases covers a case when it runs through all choices of one line from a clause of (5).

 (7) Profiles: PROFILES = "a:d0,d1,...;a:..." gives, for direction a, the deficit of each of its n planes
     (d0 + d1 + ... = D). For a set of exactly K points with these deficits and for each such plane, in either in-plane
     direction, exactly d of the 2n line auxiliaries of the plane are false (the deficit of a plane is the number of
     missing points against two per line). Added as "no d+1 of them false" and "no 2n-d+1 of them true". Every set of
     exactly K points has exactly one profile in direction a, so the profiles with sum D cover all sets.

Usage: encode_card_levels.py N K OUT.cnf J [CASE [SUB [PROFILES]]]     (CASE or SUB may be "none")
"""
import sys
from itertools import combinations
from math import gcd

n, K, out, J = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
arg = lambda i: sys.argv[i] if len(sys.argv) > i and sys.argv[i] not in ('', 'none') else None
case = arg(5).split(',') if arg(5) else None
subcase = [tuple(int(x) for x in item.split(':')) for item in arg(6).split(',')] if arg(6) else []
profiles = {int(item.split(':')[0]): [int(x) for x in item.split(':')[1].split(',')] for item in arg(7).split(';')} if arg(7) else {}
pts = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
idx = {p: i + 1 for i, p in enumerate(pts)}
nvars = len(pts)
clauses = []

def new():
    global nvars
    nvars += 1
    return nvars

def at_most_false(lits, D):
    """at most D of the literals are false (sequential counter of Sinz over y_i = not lits[i])"""
    m = len(lits)
    if D >= m:
        return
    if D == 0:
        for l in lits:
            clauses.append((l,))
        return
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

# (1)
inside = lambda p: all(0 <= c < n for c in p)
triples = set()
r = range(-(n - 1), n)
for dx in r:
    for dy in r:
        for dz in r:
            if (dx, dy, dz) == (0, 0, 0) or gcd(gcd(abs(dx), abs(dy)), abs(dz)) != 1:
                continue
            if next(c for c in (dx, dy, dz) if c != 0) < 0:
                continue
            for p in pts:
                if inside((p[0] - dx, p[1] - dy, p[2] - dz)):
                    continue
                line, q = [], p
                while inside(q):
                    line.append(idx[q])
                    q = (q[0] + dx, q[1] + dy, q[2] + dz)
                for t in combinations(line, 3):
                    triples.add(t)
for a, b, c in sorted(triples):
    clauses.append((-a, -b, -c))

# (2)
D = 2 * n * n - K
assert D >= 0
U = {}                                   # (direction, point of the line with coordinate 0 along it) -> (u1, u2)
for axis in range(3):
    lits = []
    for p in pts:
        if p[axis] != 0:
            continue
        line = []
        for c in range(n):
            q = list(p); q[axis] = c
            line.append(idx[tuple(q)])
        u1, u2 = new(), new()
        U[(axis, p)] = (u1, u2)
        clauses.append((-u1, *line))
        for x in line:
            clauses.append((-u2, *[y for y in line if y != x]))
        clauses.append((-u2, u1))
        lits += [u1, u2]
    at_most_false(lits, D)

# (3), (4)
T = {}
for a in range(3):
    lits = []
    for v in range(n):
        for j in range(J):
            T[(a, v, j)] = new()
        for j in range(J - 1):
            clauses.append((-T[(a, v, j)], T[(a, v, j + 1)]))
        for b in range(3):
            if b == a:
                continue
            c = 3 - a - b
            aux = []
            for w in range(n):               # the line of direction b in the plane a = v with coordinate c = w
                p = [0, 0, 0]; p[a], p[c] = v, w
                aux += list(U[(b, tuple(p))])
            for j in range(J):
                for sub in combinations(aux, j + 1):
                    clauses.append((-T[(a, v, j)], *sub))
        lits += [T[(a, v, j)] for j in range(J)]
    at_most_false(lits, D)
    if case is not None:
        tok = case[a]
        if tok == 'x':                                        # nothing said about this direction by CASE
            pass
        elif tok == '-':
            for v in range(n):
                clauses.append((-T[(a, v, 0)],))
                if D == n:                                    # (5)
                    for b in range(3):
                        if b == a:
                            continue
                        c = 3 - a - b
                        row = []
                        for w in range(n):
                            p = [0, 0, 0]; p[a], p[c] = v, w
                            row.append(-U[(b, tuple(p))][1])
                        clauses.append(tuple(row))
        else:
            clauses.append((T[(a, int(tok), 0)],))

for a, ds in profiles.items():                                   # (7)
    assert len(ds) == n and sum(ds) == D and all(0 <= d <= 2 * n for d in ds), (a, ds, D)
    for v, d in enumerate(ds):
        for b in range(3):
            if b == a:
                continue
            c = 3 - a - b
            aux = []
            for w in range(n):
                p = [0, 0, 0]; p[a], p[c] = v, w
                aux += list(U[(b, tuple(p))])
            if d + 1 <= 2 * n:
                for part in combinations(aux, d + 1):
                    clauses.append(tuple(part))
            if d >= 1:
                for part in combinations(aux, 2 * n - d + 1):
                    clauses.append(tuple(-x for x in part))

for b, i, j in subcase:                                          # (6)
    p = [0, 0, 0]
    o = [x for x in range(3) if x != b]
    p[o[0]], p[o[1]] = i, j
    clauses.append((-U[(b, tuple(p))][1],))

with open(out, 'w') as f:
    f.write(f"p cnf {nvars} {len(clauses)}\n")
    for c in clauses:
        f.write(' '.join(map(str, c)) + ' 0\n')
print(f"n={n} K={K}: {len(triples)} collinear triples, deficit {D}, levels J={J}, case {','.join(case) if case else 'none'}{" sub " + sys.argv[6] if subcase else ""}{" profiles " + sys.argv[7] if profiles else ""}, "
      f"{nvars} variables, {len(clauses)} clauses")
