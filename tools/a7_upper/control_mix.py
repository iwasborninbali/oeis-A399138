#!/usr/bin/env python3
"""Control of the mixed cases used for 65 points at n = 6 (written by the lab's guide), on small grids.

A case says for each direction either "the plane number v is full" (CASE token v) or gives the deficit profile of a
direction without a full plane (PROFILES; CASE token x). Tested for n = 3 with K = 15 (D = n: the only such profile is
1,1,1) and for n = 4 with K = 27 (D = n + 1, as for 65 points at n = 6: the profiles are the orders of 2,1,1,1):
 L. the lemma: in every admissible set of exactly K points each direction has a full plane or one of those profiles;
 A. every admissible set of exactly K points is a model of every mixed case that is true of it;
 D. no mixed case has a model (on the point variables) that is not an admissible set of at least K points.
References: brute force (n = 3); all models of the plain encoder encode_card.py (n = 4).
"""
import subprocess, sys, os, tempfile
from itertools import product, permutations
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
        if len(chosen) >= K: out.append(frozenset(chosen))
        for p in range(start, N):
            if p in banned: continue
            nb = set(banned)
            for q in chosen: nb.update(third[(q, p)])
            rec(p + 1, chosen + [p], nb)
    rec(0, [], set())
    return set(out)

def check(n, K, J, atleast, how, full_d=True):
    D = 2 * n * n - K
    exact = [S for S in atleast if len(S) == K]
    coord = lambda p: (p // (n * n), p // n % n, p % n)
    prof = lambda S, a: tuple(2 * n - sum(1 for p in S if coord(p)[a] == v) for v in range(n))
    balanced = set(permutations([D - n + 1] + [1] * (n - 1)))
    def options(S, a):
        pr = prof(S, a)
        fulls = [('tok', v) for v in range(n) if pr[v] == 0]
        if fulls: return fulls
        assert pr in balanced, (n, K, pr)                                    # L
        return [('bal', pr)]
    def spec(combo):
        case = ','.join(str(o[1]) if o[0] == 'tok' else 'x' for o in combo)
        pr = ';'.join(f"{a}:" + ','.join(map(str, o[1])) for a, o in enumerate(combo) if o[0] == 'bal')
        return case, pr if pr else 'none'
    cache = {}
    def get(combo):
        if combo not in cache:
            case, pr = spec(combo)
            cache[combo] = formula(ENC, n, K, J, case, 'none', pr)
        return cache[combo]
    nA = 0; kinds = [0, 0, 0, 0]
    for S in exact:
        for combo in product(*(options(S, a) for a in range(3))):
            assert holds(n, *get(combo), S), (n, K, spec(combo), sorted(S)); nA += 1
        kinds[sum(1 for a in range(3) if options(S, a)[0][0] == 'bal')] += 1
    nD = 0
    opts = [('tok', v) for v in range(n)] + [('bal', b) for b in sorted(balanced)]
    if full_d:
        for combo in product(opts, repeat=3):
            assert models(n, *get(combo)) <= atleast, (n, K, spec(combo)); nD += 1
    print(f"n={n} K={K} J={J}: {len(atleast)} admissible sets of at least {K} points, {len(exact)} of exactly {K} ({how}); "
          f"L holds; sets by number of directions without a full plane (0,1,2,3): {kinds}; A {nA} true cases hold; "
          f"D {nD} cases have no model outside the reference", flush=True)

check(3, 15, 3, brute(3, 15), 'brute force')
nv, body = formula(PLAIN, 4, 27)
ref = models(4, nv, body)
print(f"n=4: the plain encoder has {len(ref)} models at K=27", flush=True)
check(4, 27, 3, ref, 'all models of encode_card.py')
print("CONTROL PASSED")
