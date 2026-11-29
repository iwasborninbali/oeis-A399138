#!/usr/bin/env python3
"""Control at n = 6 itself (written by the lab's guide): the encoder must accept a real 64-point set.

The small-grid controls test the clauses at n = 3 and 4. This one guards against an error that would only show at
n = 6 and make every formula unsatisfiable for a wrong reason. With the 64-point configuration of
witnesses/a399138.txt fixed by unit clauses on the 216 point variables:
 a. the formula for K = 64 with the configuration's own deficit profiles in all three directions (PROFILES) and, where
    it has full planes, each "plane v is full" token, must be satisfiable;
 b. the same formula with a wrong profile (two entries of one direction changed by +1 and -1) must be unsatisfiable;
 c. the formula for K = 65 with the configuration fixed must be unsatisfiable (it has only 64 points).
Also for the two 40-point configurations at n = 5 (K = 40 and 41) and the 28-point one at n = 4.
"""
import os, re, subprocess, sys, tempfile
from itertools import product
here = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(here, 'encode_card_levels.py')
tmp = tempfile.mkdtemp()

def blocks(path):
    out, cur = [], None
    for line in open(path):
        m = re.match(r'^n = (\d+), (\d+) points', line)
        if m: cur = [int(m.group(1)), []]; out.append(cur); continue
        if cur is not None: cur[1] += [tuple(map(int, t)) for t in re.findall(r'\((\d+),\s*(\d+),\s*(\d+)\)', line)]
    return out
def sat(n, K, S, case, prof):
    cnf = os.path.join(tmp, 'f.cnf')
    subprocess.run([sys.executable, ENC, str(n), str(K), cnf, '3', case, 'none', prof], check=True, stdout=subprocess.DEVNULL)
    lines = open(cnf).read().split('\n')
    nv = int(lines[0].split()[2]); body = [l for l in lines[1:] if l]
    idx = lambda p: p[0] * n * n + p[1] * n + p[2] + 1
    chosen = {idx(p) for p in S}
    body += [(str(v) if v in chosen else str(-v)) + ' 0' for v in range(1, n ** 3 + 1)]
    g = os.path.join(tmp, 'g.cnf'); open(g, 'w').write(f"p cnf {nv} {len(body)}\n" + '\n'.join(body) + '\n')
    r = subprocess.run(['cadical', '-q', g], capture_output=True, text=True).stdout
    assert ('s SATISFIABLE' in r) != ('s UNSATISFIABLE' in r), r[:200]
    return 's SATISFIABLE' in r

path = os.path.join(here, '..', '..', 'witnesses', 'a399138.txt')
for n, S in blocks(path):
    if n not in (4, 5, 6): continue
    K = len(S)
    prof = [[2 * n - sum(1 for p in S if p[a] == v) for v in range(n)] for a in range(3)]
    spec = ';'.join(f"{a}:" + ','.join(map(str, prof[a])) for a in range(3))
    assert sat(n, K, S, 'x,x,x', spec), (n, 'own profiles')
    fulls = [[str(v) for v in range(n) if prof[a][v] == 0] + ['x'] for a in range(3)]
    ncase = 0
    for combo in product(*fulls):
        assert sat(n, K, S, ','.join(combo), spec), (n, combo); ncase += 1
    wrong = 0
    for a in range(3):
        for i, j in product(range(n), repeat=2):
            if i == j or prof[a][j] == 0: continue
            w = [list(r) for r in prof]; w[a][i] += 1; w[a][j] -= 1
            assert not sat(n, K, S, 'x,x,x', ';'.join(f"{b}:" + ','.join(map(str, w[b])) for b in range(3))), (n, a, i, j); wrong += 1
    assert not sat(n, K + 1, S, 'none', 'none'), (n, 'K + 1')
    print(f"n = {n}: the {K}-point configuration, deficits {prof}: accepted with its own profiles and with each of the "
          f"{ncase} choices of full-plane tokens true of it; rejected with each of {wrong} wrong profiles; rejected at K = {K + 1}", flush=True)
print("CONTROL PASSED")
