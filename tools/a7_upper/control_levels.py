#!/usr/bin/env python3
"""Control of encode_card_levels.py against references on small grids (written by the lab's guide).

What the n = 7 runs rely on, and what is tested here on n = 3 and n = 4:
 A. Without a case, the models of the formula (projected to the point variables) are exactly the admissible sets
    with at least K points. Reference: brute force (n = 3), the plain encoder encode_card.py (n = 4).
 B. Soundness of the cases: every admissible set S of exactly K points is a model of every case that is true of
    it (token v: the plane a = v holds 2n points of S; token "-": no plane of direction a is full).
 C. Soundness of the sub-cases, where clause (5) is active (D = n): when S has no full plane in direction 0, S is
    a model of the sub-case that names, in the planes x = 0, 1, 2, the z-line that really has fewer than two points.
 D. No case has a model outside the reference.
"""
import subprocess, sys, os, tempfile
from itertools import combinations, product
here = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(here, 'encode_card_levels.py')
PLAIN = os.path.join(here, 'encode_card.py')
tmp = tempfile.mkdtemp()

def formula(enc, *args):
    cnf = os.path.join(tmp, 'f.cnf')
    subprocess.run([sys.executable, enc, *map(str, args[:2]), cnf, *map(str, args[2:])], check=True, stdout=subprocess.DEVNULL)
    lines = open(cnf).read().split('\n')
    return int(lines[0].split()[2]), [l for l in lines[1:] if l]
def solve(nv, body):
    cnf = os.path.join(tmp, 'g.cnf')
    open(cnf, 'w').write(f"p cnf {nv} {len(body)}\n" + '\n'.join(body) + '\n')
    r = subprocess.run(['cadical', '-q', cnf], capture_output=True, text=True).stdout
    if 's SATISFIABLE' not in r:
        assert 's UNSATISFIABLE' in r, r[:200]
        return None
    return [int(t) for l in r.split('\n') if l.startswith('v ') for t in l[2:].split()]
def models(n, nv, body, cap=200000):
    body = list(body); found = set(); N = n ** 3
    while True:
        m = solve(nv, body)
        if m is None: return found
        s = frozenset(v - 1 for v in m if 0 < v <= N)
        assert s not in found
        found.add(s); assert len(found) <= cap
        body.append(' '.join(str(-(p + 1)) if p in s else str(p + 1) for p in range(N)) + ' 0')
def holds(n, nv, body, S):
    return solve(nv, body + [(str(p + 1) if p in S else str(-(p + 1))) + ' 0' for p in range(n ** 3)]) is not None

def brute(n, K):
    pts = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]; N = len(pts)
    def col(a, b, c):
        u = [b[i] - a[i] for i in range(3)]; v = [c[i] - a[i] for i in range(3)]
        return u[1]*v[2] - u[2]*v[1] == 0 and u[2]*v[0] - u[0]*v[2] == 0 and u[0]*v[1] - u[1]*v[0] == 0
    third = {(i, j): [k for k in range(N) if k != i and k != j and col(pts[i], pts[j], pts[k])] for i in range(N) for j in range(i + 1, N)}
    out = []
    def rec(start, chosen, banned):
        if len(chosen) + (N - start) < K: return
        if len(chosen) >= K: out.append(frozenset(chosen))
        for p in range(start, N):
            if p in banned: continue
            nb = set(banned)
            for q in chosen: nb.update(third[(q, p)])
            rec(p + 1, chosen + [p], nb)
    rec(0, [], set())
    return set(out)

def check(n, K, J, ref, label):
    pts = [(x, y, z) for x in range(n) for y in range(n) for z in range(n)]
    D = 2 * n * n - K
    nv, body = formula(ENC, n, K, J)
    m0 = models(n, nv, body)
    assert m0 == ref, (label, len(m0), len(ref))
    exact = [S for S in ref if len(S) == K]
    count = lambda S, a, v: sum(1 for p in S if pts[p][a] == v)
    toks = [str(v) for v in range(n)] + ['-']
    nB = nC = nD = 0; dash = 0; union = set()
    cache = {}
    for case in product(toks, repeat=3):
        cache[case] = formula(ENC, n, K, J, ','.join(case))
        got = models(n, *cache[case])                                           # D
        assert got <= ref, (label, case)
        union |= got; nD += 1
    for S in exact:
        true_tokens = []
        for a in range(3):
            fulls = [str(v) for v in range(n) if count(S, a, v) == 2 * n]
            true_tokens.append(fulls if fulls else ['-'])
        for case in product(*true_tokens):                                      # B
            assert holds(n, *cache[case], S), (label, case, sorted(S)); nB += 1
        if D == n and true_tokens[0] == ['-']:                                  # C
            dash += 1
            sub = []
            for x in range(min(3, n)):
                low = [y for y in range(n) if sum(1 for p in S if pts[p][0] == x and pts[p][1] == y) < 2]
                assert len(low) == 1, (label, 'not exactly one low z-line in plane x =', x)
                sub.append(f'2:{x}:{low[0]}')
            for case in product(['-'], true_tokens[1], true_tokens[2]):
                nvs, bs = formula(ENC, n, K, J, ','.join(case), ','.join(sub))
                assert holds(n, nvs, bs, S), (label, case, sub); nC += 1
    assert set(exact) <= union
    print(f"{label}: reference {len(ref)} sets ({len(exact)} of exactly {K} points); A models without a case equal; "
          f"B {nB} true cases hold; C {nC} true sub-cases hold ({dash} sets with no full plane in direction 0); "
          f"D {nD} cases have no model outside the reference", flush=True)

for K in (16, 15, 14):
    check(3, K, 2, brute(3, K), f"n=3 K={K} J=2")
check(3, 15, 3, brute(3, 15), "n=3 K=15 J=3")
nv, body = formula(PLAIN, 4, 28)
ref4 = models(4, nv, body)
assert all(len(S) == 28 for S in ref4)
print(f"n=4: the plain encoder has {len(ref4)} models at K=28, all of 28 points", flush=True)
check(4, 28, 2, ref4, "n=4 K=28 J=2")
print("CONTROL PASSED")
