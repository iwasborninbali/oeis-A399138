#!/usr/bin/env python3
"""The guide's control of the agent's program c8 (fourth delivery), case by case, on small grids.

c8 splits the question "is there an admissible set of exactly K points" into cases (c0, c1, c2), one type per
direction: a number v means "the plane number v of that direction holds 2n points", the type n means "every plane
of that direction holds exactly 2n - 1 points". Here every case is decided independently of c8: from the list of
all admissible K-point sets (brute force for n = 3; all models of the plain SAT encoder for n = 4, K = 28), and
compared with c8's answer for that case alone (exit 2 = a set found, exit 0 = exhausted).
Usage: check_c8_cases.py PATH_TO_c8 PATH_TO_encode_card.py
"""
import subprocess, sys, os, tempfile
from itertools import combinations
c8, plain = sys.argv[1], sys.argv[2]

def brute(n, K):
    pts = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]; N = len(pts)
    def col(a, b, c):
        u = [b[i] - a[i] for i in range(3)]; v = [c[i] - a[i] for i in range(3)]
        return u[1]*v[2] - u[2]*v[1] == 0 and u[2]*v[0] - u[0]*v[2] == 0 and u[0]*v[1] - u[1]*v[0] == 0
    third = {(i, j): [k for k in range(N) if k != i and k != j and col(pts[i], pts[j], pts[k])] for i in range(N) for j in range(i + 1, N)}
    out = []
    def rec(start, chosen, banned):
        if len(chosen) + (N - start) < K: return
        if len(chosen) == K:
            out.append(frozenset(chosen)); return
        for p in range(start, N):
            if p in banned: continue
            nb = set(banned)
            for q in chosen: nb.update(third[(q, p)])
            rec(p + 1, chosen + [p], nb)
    rec(0, [], set())
    return out
def sat_models(n, K):
    d = tempfile.mkdtemp(); cnf = os.path.join(d, 'f.cnf')
    subprocess.run([sys.executable, plain, str(n), str(K), cnf], check=True, stdout=subprocess.DEVNULL)
    lines = open(cnf).read().split('\n'); nv = int(lines[0].split()[2]); body = [l for l in lines[1:] if l]
    found = []
    while True:
        open(cnf, 'w').write(f"p cnf {nv} {len(body)}\n" + '\n'.join(body) + '\n')
        r = subprocess.run(['cadical', '-q', cnf], capture_output=True, text=True).stdout
        if 's SATISFIABLE' not in r:
            assert 's UNSATISFIABLE' in r; return found
        lits = [int(t) for l in r.split('\n') if l.startswith('v ') for t in l[2:].split()]
        s = frozenset(v - 1 for v in lits if 0 < v <= n ** 3); assert len(s) == K
        found.append(s)
        body.append(' '.join(str(-(p + 1)) if p in s else str(p + 1) for p in range(n ** 3)) + ' 0')

def check(n, K, sols, how):
    D = 2 * n * n - K
    types = list(range((n - 1) // 2 + 1)) + ([n] if D == n else [])
    cases = [(i, j, k) for i in types for j in types for k in types if i <= j <= k]
    count = lambda S, a, v: sum(1 for p in S if (p // (n * n), p // n % n, p % n)[a] == v)
    def fits(S, c):
        for d in range(3):
            if c[d] == n:
                if any(count(S, d, v) != 2 * n - 1 for v in range(n)): return False
            elif count(S, d, c[d]) != 2 * n: return False
        return True
    agree = 0; line = []
    for k, c in enumerate(cases):
        want = any(fits(S, c) for S in sols)
        r = subprocess.run([c8, str(n), str(K), str(k), str(k + 1)], capture_output=True, text=True)
        assert r.returncode in (0, 2), (n, K, k, r.returncode)
        assert f"types={c[0]},{c[1]},{c[2]}" in r.stdout, (c, r.stdout[:300])
        got = r.returncode == 2
        assert got == want, (n, K, c, 'c8 says', got, 'reference says', want)
        agree += 1; line.append(f"{c[0]}{c[1]}{c[2]}:{'set' if want else 'none'}")
    print(f"n={n} K={K}: {len(sols)} admissible sets of exactly {K} points ({how}); {agree} of {len(cases)} cases agree with c8: {' '.join(line)}", flush=True)

check(3, 16, brute(3, 16), 'brute force')
check(3, 15, brute(3, 15), 'brute force')
check(4, 28, sat_models(4, 28), 'all models of encode_card.py')
print("CONTROL PASSED")
