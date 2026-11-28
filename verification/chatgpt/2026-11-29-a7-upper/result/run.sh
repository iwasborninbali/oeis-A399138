#!/bin/bash
set -euxo pipefail
cd "$(dirname "$0")"
bin=$(mktemp -d)
trap 'rm -rf "$bin"' EXIT
python --version
g++ --version | head -1
nproc
cat /sys/fs/cgroup/cpu.max /sys/fs/cgroup/memory.max
/usr/bin/time -p g++ -O3 -std=c++17 small.cpp -o "$bin/small"
/usr/bin/time -p g++ -O3 -std=c++17 fullplanes.cpp -o "$bin/full"
/usr/bin/time -p python recount.py
for pair in '3 16' '3 17' '4 28' '4 29'; do
  set -- $pair
  /usr/bin/time -p "$bin/small" "$1" "$2" "witness-$1-$2.txt"
done
/usr/bin/time -p python recount.py 3 witness-3-16.txt 16
/usr/bin/time -p python recount.py 4 witness-4-28.txt 28
/usr/bin/time -p python recount.py 5 ../../../../witnesses/A399138_n5_40_nonuniform_cube.txt 40
/usr/bin/time -p python recount.py 7 ../../../../witnesses/n7_73_anneal_v2_s14.txt 73
for d in 0 1 2 3; do /usr/bin/time -p "$bin/full" 7 "$d" 3; done
