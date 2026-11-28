#!/usr/bin/env bash
# The formula with the plane lemma (encode_card_planes.py) for n = 7 and each K given: make the CNF, solve it with a
# DRAT proof, check the proof with drat-trim (built from its author's source in tools/drat-trim).
# One line per K in runs2/proofs.log.
set -u
cd "$(dirname "$(readlink -f "$0")")"
mkdir -p runs2
for K in "$@"; do
  cnf=runs2/c_7_$K.cnf; proof=runs2/k$K.drat
  python3 encode_card_planes.py 7 "$K" "$cnf" >runs2/k$K.encode.log 2>&1
  s=$(date +%s); res=$(cadical -q "$cnf" "$proof" 2>/dev/null | grep '^s ' | head -1); st=$(( $(date +%s) - s ))
  s=$(date +%s); tools/drat-trim/drat-trim "$cnf" "$proof" >runs2/k$K.drat-trim.log 2>&1
  echo "$(date -u +%FT%TZ) n=7 K=$K (plane lemma): ${res:-no answer} in $st s; drat-trim: $(tr '\r' '\n' <runs2/k$K.drat-trim.log | grep -E '^s ' | tail -1) in $(( $(date +%s) - s )) s; cnf sha256 $(sha256sum "$cnf" | cut -c1-64); proof $(stat -c %s "$proof") bytes sha256 $(sha256sum "$proof" | cut -c1-64)" >>runs2/proofs.log
done
