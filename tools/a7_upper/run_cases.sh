#!/usr/bin/env bash
# A list of cases for K points on the N x N x N grid (N = 7 unless given), each with a DRAT proof checked by drat-trim.
# Usage: run_cases.sh K CASEFILE WORKERS     (CASEFILE: one case per line: the encoder's last argument(s), blank-separated)
# Environment: ENC (encoder, default encode_card_planes.py), ARG4 (its fourth argument: DIRS or J, default 3), LIMIT (s), TAG (log folder suffix), N (grid size, default 7)
# One line per case in runs3/K/cases.log. CNF and proof files are removed after the check (the CNF is rebuilt by the
# encoder; its SHA-256 is in the log).
cd "$(dirname "$(readlink -f "$0")")"
K=$1; CASES=$2; W=${3:-3}; ENC=${ENC:-encode_card_planes.py}; LIMIT=${LIMIT:-20000}; ARG4=${ARG4:-3}; N=${N:-7}
dir=runs3/$K${TAG:+-$TAG}; mkdir -p "$dir"; : >>"$dir/cases.log"
one() {
  c=$1; K=$2; dir=$3; ENC=$4; LIMIT=$5; ARG4=$6; N=$7; tag=${c//[,:; ]/_}
  grep -q "^case $c " "$dir/cases.log" && return 0
  cnf=$dir/c_$tag.cnf; proof=$dir/c_$tag.drat
  python3 "$ENC" "$N" "$K" "$cnf" "$ARG4" $c >/dev/null || { echo "case $c ENCODER FAILED" >>"$dir/cases.log"; return 0; }
  s=$(date +%s.%N); res=$(cadical -q -t "$LIMIT" "$cnf" "$proof" 2>/dev/null | grep '^s ' | head -1); e=$(date +%s.%N)
  v="-"; vt=0
  if [ "$res" = "s UNSATISFIABLE" ]; then
    s2=$(date +%s); v=$(tools/drat-trim/drat-trim "$cnf" "$proof" -t 100000 2>&1 | tr '\r' '\n' | grep -E '^s ' | tail -1); vt=$(( $(date +%s) - s2 ))
  elif [ "$res" = "s SATISFIABLE" ]; then
    cadical -q "$cnf" >"$dir/model_$tag.txt" 2>/dev/null
  fi
  printf 'case %s : %s in %.1f s ; drat-trim: %s in %s s ; cnf sha256 %s ; proof %s bytes\n' "$c" "${res:-no answer in $LIMIT s}" "$(echo "$e - $s" | bc)" "${v:-no verdict}" "$vt" "$(sha256sum "$cnf" | cut -c1-64)" "$(stat -c %s "$proof" 2>/dev/null || echo 0)" >>"$dir/cases.log"
  rm -f "$cnf" "$proof"
}
export -f one
start=$(date +%s)
xargs -a "$CASES" -P "$W" -I{} bash -c 'one "$@"' _ {} "$K" "$dir" "$ENC" "$LIMIT" "$ARG4" "$N"
n=$(wc -l <"$CASES"); u=$(grep -c ': s UNSATISFIABLE in .* drat-trim: s VERIFIED' "$dir/cases.log"); sat=$(grep -c ': s SATISFIABLE' "$dir/cases.log"); other=$(( $(grep -c '^case ' "$dir/cases.log") - u - sat ))
sum="n=$N K=$K ($ENC, $(basename "$CASES")): $n cases, $u UNSATISFIABLE with VERIFIED proof, $sat SATISFIABLE, $other other; wall $(( $(date +%s) - start )) s; slowest solver time $(sed -n 's/.* : s [A-Z]* in \([0-9.]*\) s ;.*/\1/p' "$dir/cases.log" | sort -g | tail -1) s"
echo "$(date -u +%FT%TZ) $sum" >>runs3/summary.log
