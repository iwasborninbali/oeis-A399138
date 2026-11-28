#!/usr/bin/env bash
# For each K given: make the CNF, solve it with a DRAT proof if none is there yet, and check the proof with
# drat-trim (built from its author's source in tools/drat-trim). One line per K in runs/proofs.log.
set -u
cd "$(dirname "$(readlink -f "$0")")"
for K in "$@"; do
  cnf=runs/c_7_$K.cnf; proof=runs/k$K.drat
  [ -f "$cnf" ] || python3 encode_card.py 7 "$K" "$cnf" >runs/k$K.encode.log 2>&1
  if [ ! -f "$proof" ]; then
    s=$(date +%s); cadical -q "$cnf" "$proof" >runs/k$K.solver-proof.log 2>&1; code=$?; solve="solver exit $code in $(( $(date +%s) - s )) s"
  else solve="proof from the earlier run"; fi
  s=$(date +%s); tools/drat-trim/drat-trim "$cnf" "$proof" >runs/k$K.drat-trim.log 2>&1; rc=$?
  verdict=$(tr '\r' '\n' <runs/k$K.drat-trim.log | grep -E '^s ' | tail -1)
  echo "$(date -u +%FT%TZ) n=7 K=$K: $solve; drat-trim: ${verdict:-no verdict} (exit $rc, $(( $(date +%s) - s )) s); cnf sha256 $(sha256sum "$cnf" | cut -c1-16); proof $(stat -c %s "$proof") bytes sha256 $(sha256sum "$proof" | cut -c1-16)" >>runs/proofs.log
done
