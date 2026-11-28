#!/usr/bin/env python3
"""Control of the profile clauses (7) of encode_card_levels.py on small grids (written by the lab's guide).

For n = 3 (K = 15, 14: brute force) and n = 4 (K = 28: all models of the plain encoder encode_card.py):
 A. every admissible set of exactly K points is a model of the case given by its own deficit profile in the first
    direction, and of the case given by its profiles in the first two directions, and in all three;
 B. for every profile of the first direction (all compositions of D = 2 n^2 - K into n parts) the models of that case,
    on the point variables, contain every reference set of exactly K points with that profile and nothing but
    admissible sets of at least K points. (A larger admissible set can be a model: the line auxiliaries may be set
    false where they could be true. That does not touch soundness, which is A.)
"""
import subprocess, sys, os, tempfile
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
def models(n, nv, body):
    body = list(body); found = set(); N = n ** 3
    while True:
        m = solve(nv, body)
        if m is None: return found
        s = frozenset(v - 1 for v in m if 0 < v <= N)
        assert s not in found
        found.add(s)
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
        if len(chosen) >= K:
            out.append(frozenset(chosen))
        for p in range(start, N):
            if p in banned: continue
            nb = set(banned)
            for q in chosen: nb.update(third[(q, p)])
            rec(p + 1, chosen + [p], nb)
    rec(0, [], set())
    return set(out)
def comps(total, parts, cap):
    if parts == 1:
        if 0 <= total <= cap: yield (total,)
        return
    for d in range(0, min(total, cap) + 1):
        for rest in comps(total - d, parts - 1, cap): yield (d,) + rest

def check(n, K, J, atleast, how):
    D = 2 * n * n - K
    exact = {S for S in atleast if len(S) == K}
    coord = lambda p: (p // (n * n), p // n % n, p % n)
    prof = lambda S, a: tuple(2 * n - sum(1 for p in S if coord(p)[a] == v) for v in range(n))
    txt = lambda a, ds: f"{a}:" + ','.join(map(str, ds))
    nA = 0
    for S in exact:
        for dirs in ((0,), (0, 1), (0, 1, 2)):
            nv, body = formula(ENC, n, K, J, 'none', 'none', ';'.join(txt(a, prof(S, a)) for a in dirs))
            assert holds(n, nv, body, S), (n, K, dirs, sorted(S)); nA += 1
    nB = 0; covered = set(); larger = 0
    for ds in comps(D, n, 2 * n):
        got = models(n, *formula(ENC, n, K, J, 'none', 'none', txt(0, ds)))
        want = {S for S in exact if prof(S, 0) == ds}
        assert want <= got <= atleast, (n, K, ds, len(got), len(want))
        assert all(len(S) > K for S in got - want), (n, K, ds)
        nB += 1; covered |= want; larger += len(got - want)
    assert covered == exact
    print(f"n={n} K={K} J={J}: {len(atleast)} admissible sets of at least {K} points, {len(exact)} of exactly {K} ({how}); "
          f"A {nA} own-profile cases hold; B {nB} profiles of the first direction: each has all its own sets as models and "
          f"otherwise only larger admissible sets ({larger} such models in all)", flush=True)

check(3, 16, 2, brute(3, 16), 'brute force')
check(3, 15, 3, brute(3, 15), 'brute force')
check(3, 14, 3, brute(3, 14), 'brute force')
nv, body = formula(PLAIN, 4, 28)
ref4 = models(4, nv, body)
check(4, 28, 3, ref4, 'all models of encode_card.py')
print("CONTROL PASSED")
