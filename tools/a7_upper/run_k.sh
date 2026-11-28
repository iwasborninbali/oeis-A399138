#!/usr/bin/env bash
# One decision run for n = 7: "does a K-point set with no three collinear exist?"
# Usage: run_k.sh K LIMIT_SECONDS [proof]     Result line goes to runs/results.log.
set -u
cd "$(dirname "$(readlink -f "$0")")"
K=$1; LIMIT=$2; PROOF=${3:-}
cnf=runs/c_7_$K.cnf
python3 encode_card.py 7 "$K" "$cnf" >runs/k$K.encode.log 2>&1
start=$(date +%s)
if [ "$PROOF" = proof ]; then
  cadical -t "$LIMIT" "$cnf" runs/k$K.drat >runs/k$K.solver.log 2>&1
else
  cadical -t "$LIMIT" "$cnf" >runs/k$K.solver.log 2>&1
fi
code=$?
end=$(date +%s)
case $code in 10) res=SATISFIABLE ;; 20) res=UNSATISFIABLE ;; *) res="NO ANSWER (exit $code)" ;; esac
line="$(date -u +%FT%TZ) n=7 K=$K: $res after $((end - start)) s (limit $LIMIT s${PROOF:+, with proof}); cnf sha256 $(sha256sum "$cnf" | cut -c1-16)"
echo "$line" >>runs/results.log
