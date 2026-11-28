#!/usr/bin/env bash
# Like run_k.sh with a proof, but with its own file names, so that it can run beside the run without a proof;
# then the proof is checked with drat-trim at once.
set -u
cd "$(dirname "$(readlink -f "$0")")"
K=$1; LIMIT=$2
cnf=runs/p_7_$K.cnf; proof=runs/k$K.drat
python3 encode_card.py 7 "$K" "$cnf" >runs/k$K.encode-proof.log 2>&1
s=$(date +%s); cadical -t "$LIMIT" "$cnf" "$proof" >runs/k$K.solver-proof.log 2>&1; code=$?; e=$(date +%s)
case $code in 10) res=SATISFIABLE ;; 20) res=UNSATISFIABLE ;; *) res="NO ANSWER (exit $code)" ;; esac
line="$(date -u +%FT%TZ) n=7 K=$K: $res after $((e - s)) s (with proof); cnf sha256 $(sha256sum "$cnf" | cut -c1-16)"
if [ $code = 20 ]; then
  s=$(date +%s); tools/drat-trim/drat-trim "$cnf" "$proof" >runs/k$K.drat-trim.log 2>&1
  line="$line; drat-trim: $(tr '\r' '\n' <runs/k$K.drat-trim.log | grep -E '^s ' | tail -1) in $(( $(date +%s) - s )) s; proof $(stat -c %s "$proof") bytes sha256 $(sha256sum "$proof" | cut -c1-16)"
fi
echo "$line" >>runs/proofs.log
