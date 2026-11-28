#!/bin/bash
# Rebuild, calibrate, then exhaust a requested half-open range (default all).
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C
bin=$(mktemp -d)
trap 'rm -rf "$bin"' EXIT
python --version
g++ --version | head -1
/usr/bin/time --version | head -1
nproc
cat /sys/fs/cgroup/cpu.max /sys/fs/cgroup/memory.max
for prog in c8 test; do
  echo "COMMAND g++ -O3 -std=c++17 -Wall -Wextra $prog.cpp -o \$bin/$prog"
  g++ -O3 -std=c++17 -Wall -Wextra "$prog.cpp" -o "$bin/$prog"
done
for pair in '3 15 2' '3 16 2' '3 17 0' '4 28 2' '4 29 0'; do
  set -- $pair
  echo "COMMAND /usr/bin/time -p \$bin/c8 $1 $2 0 -1"
  status=0
  /usr/bin/time -p "$bin/c8" "$1" "$2" 0 -1 > "$bin/control" 2>&1 || status=$?
  cat "$bin/control"; echo "exit=$status"
  [[ $status == "$3" ]]
  if [[ $status == 2 ]]; then python check_witness.py "$bin/control"; fi
done
for n in 3 4 7; do
  echo "COMMAND /usr/bin/time -p \$bin/test $n"
  /usr/bin/time -p "$bin/test" "$n"
done
# All ten classified n=3 K=15 cases, including no-full cases.
for i in $(seq 0 9); do
  echo "COMMAND \$bin/c8 3 15 $i $((i+1))"
  status=0; "$bin/c8" 3 15 "$i" "$((i+1))" > "$bin/control" || status=$?
  cat "$bin/control"; echo "exit=$status"
  case $i in 0|2|5) [[ $status == 2 ]]; python check_witness.py "$bin/control";; *) [[ $status == 0 ]];; esac
done
# The half-open range is passed via environment (not overwritten by set --).
begin=${BEGIN_CASE:-0}; end=${END_CASE:--1}
echo "COMMAND /usr/bin/time -p \$bin/c8 7 91 $begin $end"
status=0; /usr/bin/time -p "$bin/c8" 7 91 "$begin" "$end" || status=$?
echo "exit=$status"
[[ $status == 0 ]]
