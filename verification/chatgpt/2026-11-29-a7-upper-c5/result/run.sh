#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
bin=$(mktemp -d)
trap 'rm -rf "$bin"' EXIT
export LC_ALL=C
python --version
g++ --version | head -1
/usr/bin/time --version | head -1
nproc
cat /sys/fs/cgroup/cpu.max /sys/fs/cgroup/memory.max
printf '%s\n' 'COMMAND g++ -O3 -std=c++17 -Wall -Wextra c5.cpp -o $bin/c5'
g++ -O3 -std=c++17 -Wall -Wextra c5.cpp -o "$bin/c5"
for spec in '3 16 0 -1 0' '3 17 0 -1 0' '3 16 0 -1 1' '3 17 0 -1 1' '7 95 0 -1 0' '7 94 0 -1 0' '7 94 0 -1 1'; do
  echo "COMMAND /usr/bin/time -p \$bin/c5 $spec"
  set -- $spec
  status=0
  /usr/bin/time -p "$bin/c5" "$@" > "$bin/output" 2>&1 || status=$?
  cat "$bin/output"
  echo "exit=$status"
  if [[ $1 == 3 && $2 == 16 ]]; then
    [[ $status == 2 ]]
    python - "$bin/output" <<'PY'
import sys
from itertools import combinations
from pathlib import Path
w = next(line for line in Path(sys.argv[1]).read_text().splitlines() if line.startswith('WITNESS '))
p = [tuple(map(int,t.split(','))) for t in w.split()[1:]]
assert len(p) == len(set(p)) == 16
assert all(len(a)==3 and all(0<=x<3 for x in a) for a in p)
assert all(any((b[i]-a[i])*(c[j]-a[j]) != (b[j]-a[j])*(c[i]-a[i]) for i,j in combinations(range(3),2)) for a,b,c in combinations(p,3))
print('Independent Python witness check: 16 points, 560 triples, zero collinear.')
PY
  else
    [[ $status == 0 ]]
    grep -q '^EXHAUSTED range=0:' "$bin/output"
  fi
  if [[ $1 == 7 && $2 == 94 && $5 == 1 ]]; then
    grep -q '^EXHAUSTED range=0:42875 cnodes=62723 forcedbad=0 capbad=0 leaves=768 gnodes=0 directbad=768 leafcases=12$' "$bin/output"
  fi
done
