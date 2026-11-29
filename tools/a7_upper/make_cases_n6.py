#!/usr/bin/env python3
"""The 1728 cases for "65 points in the 6 x 6 x 6 grid" (written by the lab's guide).

A set of exactly 65 points leaves D = 72 - 65 = 7 points missing against two per axis-parallel line. In each
direction the deficits of the six planes add up to 7, so either some plane is full (deficit 0), or all six are
positive and then they are 2,1,1,1,1,1 in some order. That gives 6 + 6 options per direction and 12^3 cases.
A line of the output is the tail of the encoder's arguments: CASE SUB PROFILES (see encode_card_levels.py).

Usage: make_cases_n6.py OUT_WITH_A_FULL_PLANE.txt OUT_NO_FULL_PLANE.txt
"""
import sys
from itertools import product
n = 6
balanced = [tuple(2 if i == w else 1 for i in range(n)) for w in range(n)]
options = [('full', v) for v in range(n)] + [('profile', b) for b in balanced]
some_full, none_full = [], []
for combo in product(options, repeat=3):
    case = ','.join(str(o[1]) if o[0] == 'full' else 'x' for o in combo)
    prof = ';'.join(f"{a}:" + ','.join(map(str, o[1])) for a, o in enumerate(combo) if o[0] == 'profile')
    (none_full if case == 'x,x,x' else some_full).append(f"{case} none {prof if prof else 'none'}")
assert len(some_full) == 12 ** 3 - 6 ** 3 and len(none_full) == 6 ** 3
open(sys.argv[1], 'w').write('\n'.join(some_full) + '\n')
open(sys.argv[2], 'w').write('\n'.join(none_full) + '\n')
print(len(some_full), "cases with a full plane in some direction;", len(none_full), "cases with none")
