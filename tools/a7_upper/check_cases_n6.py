#!/usr/bin/env python3
"""Audit of the case logs for "no 65 points in the 6 x 6 x 6 grid" (written by the lab's guide).

 1. Builds the 12^3 = 1728 cases anew (per direction: one of six planes full, or one of the six orders of the
    deficits 2,1,1,1,1,1) and requires for every case a log line "s UNSATISFIABLE ... drat-trim: s VERIFIED" with
    the SHA-256 of its CNF. For the cases in OVERLAP (processed by two runs at once, sharing file names) only the
    line of the separate rerun counts.
 2. With --rehash W: encodes every case again with encode_card_levels.py (W processes) and compares the SHA-256
    of the CNF with the logged one, so that every log line is tied to the formula of the encoder in this folder.
It does not check any proof: that was drat-trim's work when the log line was written.

Usage: check_cases_n6.py LOGDIR [--rehash W]
"""
import sys, os, re, hashlib, subprocess, tempfile
from itertools import product
from multiprocessing import Pool
here = os.path.dirname(os.path.abspath(__file__))
logdir = sys.argv[1]
n, K, J = 6, 65, 3
balanced = [tuple(2 if i == w else 1 for i in range(n)) for w in range(n)]
options = [('full', v) for v in range(n)] + [('profile', b) for b in balanced]
cases = []
for combo in product(options, repeat=3):
    case = ','.join(str(o[1]) if o[0] == 'full' else 'x' for o in combo)
    prof = ';'.join(f"{a}:" + ','.join(map(str, o[1])) for a, o in enumerate(combo) if o[0] == 'profile')
    cases.append((case, 'none', prof if prof else 'none'))
assert len(set(cases)) == 12 ** 3

LINE = re.compile(r'^case (\S+) (\S+) (\S+) : (.*)$')
GOOD = re.compile(r'^s UNSATISFIABLE in [\d.]+ s ; drat-trim: s VERIFIED in \d+ s ; cnf sha256 ([0-9a-f]{64}) ; proof (\d+) bytes$')
def read(name):
    rows = {}
    for l in open(os.path.join(logdir, name)):
        m = LINE.match(l.rstrip('\n'))
        assert m, l
        rows.setdefault(m.group(1, 2, 3), []).append(m.group(4))
    return rows
full, bal, rerun = read('cases-n6-65-full.log'), read('cases-n6-65-balanced.log'), read('cases-n6-65-balanced-rerun.log')
overlap = [tuple(l.split()) for l in open(os.path.join(logdir, 'cases-n6-65-overlap-rerun.txt')) if l.strip()]
assert set(rerun) == set(overlap) and all(len(v) == 1 for v in rerun.values())
assert {c for c, v in bal.items() if len(v) > 1} == set(overlap), "cases logged twice must be exactly the rerun ones"
assert all(len(v) == 1 for v in full.values())
assert not (set(full) | set(bal)) - set(cases), "a logged case that is not one of the 1728"

sha = {}; solver = check = proof = 0.0; damaged = 0
for c in cases:
    src = rerun if c in rerun else (bal if c[0] == 'x,x,x' else full)
    assert c in src, ("no log line", c)
    m = GOOD.match(src[c][0])
    assert m, ("not UNSATISFIABLE with a VERIFIED proof", c, src[c][0])
    sha[c] = m.group(1); proof += int(m.group(2))
    t = re.match(r'^s UNSATISFIABLE in ([\d.]+) s ; drat-trim: s VERIFIED in (\d+) s', src[c][0])
    solver += float(t.group(1)); check += int(t.group(2))
damaged = sum(1 for c in overlap for row in bal[c] if not GOOD.match(row))
print(f"{len(cases)} cases: {sum(1 for c in cases if c[0] != 'x,x,x')} with a full plane in some direction, "
      f"{sum(1 for c in cases if c[0] == 'x,x,x')} with none; every one has a line UNSATISFIABLE with drat-trim's VERIFIED "
      f"and a CNF hash ({len(overlap)} of them from the rerun; the {sum(len(bal[c]) for c in overlap)} lines of the overlapping runs, {damaged} of them damaged, are not counted)")
print(f"counted lines: solver {solver:.0f} s, proof checking {check:.0f} s, proofs {int(proof)} bytes")

def rehash(c):
    with tempfile.TemporaryDirectory() as tmp:
        cnf = os.path.join(tmp, 'c.cnf')
        subprocess.run([sys.executable, os.path.join(here, 'encode_card_levels.py'), str(n), str(K), cnf, str(J), *c],
                       check=True, stdout=subprocess.DEVNULL)
        return c, hashlib.sha256(open(cnf, 'rb').read()).hexdigest()
if '--rehash' in sys.argv:
    W = int(sys.argv[sys.argv.index('--rehash') + 1])
    with Pool(W) as pool:
        bad = [c for c, h in pool.imap_unordered(rehash, cases, chunksize=8) if h != sha[c]]
    assert not bad, bad[:5]
    print(f"rehash: all {len(cases)} CNFs encoded again; every SHA-256 equals the logged one")
print("AUDIT PASSED")
