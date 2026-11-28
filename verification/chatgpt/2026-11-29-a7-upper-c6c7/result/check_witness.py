#!/usr/bin/env python3
"""Check a WITNESS line using exact integer cross products, save coordinates."""
from itertools import combinations
from math import comb
from pathlib import Path
import sys
n,k=map(int,sys.argv[1:3])
line=next(l for l in Path(sys.argv[3]).read_text().splitlines() if l.startswith('WITNESS '))
pts=[tuple(map(int,t.split(','))) for t in line.split()[1:]]
assert len(pts)==len(set(pts))==k
assert all(len(p)==3 and all(0<=v<n for v in p) for p in pts)
for a,b,c in combinations(pts,3):
    x,y,z=(b[i]-a[i] for i in range(3)); u,v,w=(c[i]-a[i] for i in range(3))
    assert (y*w-z*v,z*u-x*w,x*v-y*u)!=(0,0,0)
Path(sys.argv[4]).write_text(''.join(' '.join(map(str,p))+'\n' for p in pts))
print(f'Independent witness check: n={n} K={k}, {comb(k,3)} triples, zero collinear')
