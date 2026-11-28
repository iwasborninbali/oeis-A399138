#!/usr/bin/env python3
"""Independent maximal-line and witness enumeration from integer geometry."""
from itertools import product, combinations
from math import gcd, comb
from collections import Counter
from pathlib import Path
import sys

def cross_zero(a,b,c):
    u=tuple(y-x for x,y in zip(a,b)); v=tuple(y-x for x,y in zip(a,c))
    return all(u[i]*v[j]==u[j]*v[i] for i,j in combinations(range(3),2))

def lines(n):
    pts=list(product(range(n),repeat=3)); seen=set()
    inside=lambda p: all(0<=x<n for x in p)
    for a,b in combinations(pts,2):
        d=tuple(y-x for x,y in zip(a,b)); g=gcd(*d); d=tuple(x//g for x in d)
        start=a
        while inside(tuple(x-y for x,y in zip(start,d))):
            start=tuple(x-y for x,y in zip(start,d))
        key=(start,d)
        if key in seen: continue
        seen.add(key); p=start; line=[]
        while inside(p):
            line.append(p); p=tuple(x+y for x,y in zip(p,d))
        if len(line)>=3: yield tuple(line)

def check(n,path,k):
    pts=[tuple(map(int,s.split())) for s in Path(path).read_text().splitlines() if s.strip() and not s.lstrip().startswith('#')]
    assert len(pts)==len(set(pts)) and len(pts)>=k
    assert all(len(p)==3 and all(0<=x<n for x in p) for p in pts)
    bad=sum(cross_zero(*t) for t in combinations(pts,3)); assert bad==0
    chosen=set(pts); maximum=max(len(chosen.intersection(l)) for l in lines(n)); assert maximum<=2
    print(f'witness n={n} size={len(pts)} target={k} triples_checked={comb(len(pts),3)} bad={bad} maximum_line_occupancy={maximum}')

if __name__=='__main__':
    if len(sys.argv)>1: check(int(sys.argv[1]),sys.argv[2],int(sys.argv[3]))
    else:
        for n in (3,4,5,7):
            c=Counter(map(len,lines(n)));print(f'n={n} lines={sum(c.values())} triples={sum(comb(k,3)*v for k,v in c.items())} histogram={dict(sorted(c.items()))}')
