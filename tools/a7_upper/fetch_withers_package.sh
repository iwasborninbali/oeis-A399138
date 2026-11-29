#!/bin/sh
# Fetch Edd Withers's package for a(7) <= 97 at its pinned commit and check every file against the
# package's own SHA256SUMS, whose hash is fixed below.
#
# Nothing of the package is kept in this repository: third-party material is linked, not copied
# (it also holds drat-trim's source and saved pages of the OEIS and arXiv). The author allowed a
# copy in his letter of 28 Nov 2026; the lab's rule is the only reason there is none.
#
# The commit is the head of pull request 1207 of elder-plinius/V3R1T4S (one commit, 20 Nov 2026);
# the author's fork (eddwithers/VeritasX, formerly eddwithers/V3R1T4S) holds it too.
#
# Usage: fetch_withers_package.sh OUTDIR      (OUTDIR must not exist or be empty)
set -eu
OUT=${1:?usage: fetch_withers_package.sh OUTDIR}
COMMIT=0619155eb4a168f8634c083fa56d8b0069e8018c
DIR=known-knowns/no-three-collinear-cube-a399138/2026-11-20-anonymous-bacd0335-581ba695
SUMS_SHA256=8678b9a151a2d4cfccee82cbf30aa1d4a520d72f4f7be40301a06ff7c79f1ecf

mkdir -p "$OUT"
[ -z "$(ls -A "$OUT")" ] || { echo "OUTDIR is not empty: $OUT" >&2; exit 2; }

BASE=
for B in https://raw.githubusercontent.com/eddwithers/VeritasX \
         https://raw.githubusercontent.com/elder-plinius/V3R1T4S; do
    if curl -fsSL "$B/$COMMIT/$DIR/SHA256SUMS" -o "$OUT/SHA256SUMS"; then BASE=$B; break; fi
done
[ -n "$BASE" ] || { echo "the commit is reachable in neither repository" >&2; exit 1; }
echo "source: $BASE at commit $COMMIT"

GOT=$(sha256sum "$OUT/SHA256SUMS" | cut -d' ' -f1)
[ "$GOT" = "$SUMS_SHA256" ] || { echo "SHA256SUMS differs: $GOT" >&2; exit 1; }
echo "SHA256SUMS: $GOT (as recorded)"

# Names come from a list whose hash was just checked; refuse anything that leaves OUTDIR anyway.
cut -c67- "$OUT/SHA256SUMS" | while IFS= read -r NAME; do
    case "$NAME" in /*|*..*|"") echo "refused name: $NAME" >&2; exit 1;; esac
    mkdir -p "$OUT/$(dirname "$NAME")"
    curl -fsSL "$BASE/$COMMIT/$DIR/$NAME" -o "$OUT/$NAME"
done
( cd "$OUT" && sha256sum -c SHA256SUMS )
echo "files: $(wc -l < "$OUT/SHA256SUMS"), all as listed"
