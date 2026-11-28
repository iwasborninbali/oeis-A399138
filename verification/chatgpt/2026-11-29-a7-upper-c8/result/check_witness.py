#!/usr/bin/env python3
"""Verify every WITNESS line in a calibration log, independently of C++."""
from itertools import combinations
from pathlib import Path
import sys
n = k = None
count = 0
for line in Path(sys.argv[1]).read_text().splitlines():
    if line.startswith('n='):
        fields = dict(x.split('=', 1) for x in line.split())
        n, k = int(fields['n']), int(fields['K'])
    if line.startswith('WITNESS '):
        p = [tuple(map(int, v.split(','))) for v in line.split()[1:]]
        assert len(p) == len(set(p)) == k
        assert all(len(q) == 3 and all(0 <= x < n for x in q) for q in p)
        for a,b,c in combinations(p, 3):
            x,y,z = (b[i]-a[i] for i in range(3))
            u,v,w = (c[i]-a[i] for i in range(3))
            assert (y*w-z*v,z*u-x*w,x*v-y*u) != (0,0,0)
        count += 1
        print(f'checked witness n={n} K={k}: {len(p)} distinct points, no collinear triple')
assert count > 0
