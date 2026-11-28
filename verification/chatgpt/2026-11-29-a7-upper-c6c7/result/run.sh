#!/bin/bash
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
for program in c5 completion_test positive5 nearfull_counts; do
  echo "COMMAND g++ -O3 -std=c++17 -Wall -Wextra $program.cpp -o \$bin/$program"
  g++ -O3 -std=c++17 -Wall -Wextra "$program.cpp" -o "$bin/$program"
done
run_c5(){
  echo "COMMAND /usr/bin/time -p \$bin/c5 $*"
  status=0
  /usr/bin/time -p "$bin/c5" "$@" > "$bin/output" 2>&1 || status=$?
  cat "$bin/output"; echo "exit=$status"
}
run_c5 4 28 0 -1 0
[[ $status == 2 ]]
python check_witness.py 4 28 "$bin/output" "$bin/witness4.txt"
run_c5 4 29 0 -1 0
[[ $status == 0 ]]
grep -qx 'EXHAUSTED range=0:64 cnodes=940 forcedbad=216 capbad=1192 leaves=496 gnodes=1944 directbad=0 leafcases=64' "$bin/output"
echo 'COMMAND /usr/bin/time -p $bin/positive5'
/usr/bin/time -p "$bin/positive5" > "$bin/output" 2>&1
cat "$bin/output"
python check_witness.py 5 40 "$bin/output" "$bin/witness5.txt"
for n in 4 5; do
  echo "COMMAND /usr/bin/time -p \$bin/completion_test $n \$bin/witness$n.txt"
  /usr/bin/time -p "$bin/completion_test" "$n" "$bin/witness$n.txt"
done
echo 'COMMAND /usr/bin/time -p $bin/nearfull_counts'
/usr/bin/time -p "$bin/nearfull_counts"
run_c5 7 93 0 -1 0
[[ $status == 0 ]]
grep -qx 'EXHAUSTED range=0:9261 cnodes=119691 forcedbad=4926 capbad=552 leaves=960 gnodes=0 directbad=0 leafcases=253' "$bin/output"
run_c5 7 93 0 -1 1
[[ $status == 0 ]]
grep -qx 'EXHAUSTED range=0:9261 cnodes=317743 forcedbad=0 capbad=0 leaves=146124 gnodes=0 directbad=146124 leafcases=957' "$bin/output"
run_c5 7 92 0 -1 0
[[ $status == 0 ]]
grep -qx 'EXHAUSTED range=0:343 cnodes=223443 forcedbad=132256 capbad=1958010 leaves=158120 gnodes=3856020 directbad=0 leafcases=343' "$bin/output"
