#!/usr/bin/env bash
# Upper bounds for small n with the plain formula (encode_card.py): "K points exist" solved with a DRAT proof, proof
# checked by drat-trim. Arguments: pairs N:K. One line per pair in runs-small/proofs.log.
set -u
cd "$(dirname "$(readlink -f "$0")")"
mkdir -p runs-small
for pair in "$@"; do
  N=${pair%%:*}; K=${pair##*:}; cnf=runs-small/c_${N}_$K.cnf; proof=runs-small/k_${N}_$K.drat
  python3 encode_card.py "$N" "$K" "$cnf" >/dev/null
  s=$(date +%s.%N); res=$(cadical -q "$cnf" "$proof" 2>/dev/null | grep '^s ' | head -1); e=$(date +%s.%N)
  v=$(tools/drat-trim/drat-trim "$cnf" "$proof" 2>&1 | tr '\r' '\n' | grep -E '^s ' | tail -1)
  printf '%s n=%s K=%s (plain formula): %s in %.2f s; drat-trim: %s; cnf sha256 %s; proof %s bytes sha256 %s\n' "$(date -u +%FT%TZ)" "$N" "$K" "${res:-no answer}" "$(echo "$e - $s" | bc)" "${v:-no verdict}" "$(sha256sum "$cnf" | cut -c1-64)" "$(stat -c %s "$proof")" "$(sha256sum "$proof" | cut -c1-64)" >>runs-small/proofs.log
done
