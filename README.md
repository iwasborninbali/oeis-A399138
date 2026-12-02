# OEIS A399138: no three collinear points in a cube

<!-- oeis-status:begin -->
**OEIS status** (lab registry, 2 Dec 2026):

- [A399138](https://oeis.org/A399138), no three collinear in the n X n X n grid: a(1..6): **approved** (2026-11-29: a(6) <= 64 with checked DRAT proofs (1728 cases); the guide's witness check; certificate complete: the gap of 13 Nov is closed). Certificate: complete.
- [A399138](https://oeis.org/A399138), delete our false comment on layer profiles; witness file n = 1..11 (a(9) >= 116, a(10) >= 138, a(11) >= 164): **approved** (2026-11-28: approved: the live entry (revision #43 of 18 Nov 2026) has the witness file and no layer-profile comment; no open draft (seen 28 Nov 2026)). Certificate: complete.
- [A399138](https://oeis.org/A399138), upper bound for a(7): a(7) <= 97 reported by Edd Withers (25 Nov 2026); a(7) <= 90 by our own runs: **approved** (2026-11-28: approved: the live entry (revision #47 of Sat Nov 28 16:06 EST 2026) has the link title '...; computer-assisted proof that a(7) <= 90'; no editor's note). Certificate: complete.
- [A399138](https://oeis.org/A399138), link to Edd Withers's package for a(7) <= 97, under his name (credit for the first bound below 98): **proposed** (2026-12-02: another contributor, Zihan Zhuang, edited the pending draft (edits #50 to #55, Wed Dec 02 13:54 to 14:02 EST 2026) and proposed it again: a comment line 'a(7) >= 74, as witnessed by a 74-point configuration with no three collinear points, invariant under swapping the first two coordinates' under his name and a link to github.com/Solidarity31/AI4M (commit 33910dfb, grid7-74); our line for Edd Withers is unchanged in the draft; the guide fetched witness74.txt (sha256 e4f6d02f...) as data and checked it with the lab's own checker tools/check_witnesses_guide.py: 74 distinct points in the 7 X 7 X 7 grid, no three collinear, invariant under the swap (10 points with x = y, 32 pairs): so 74 <= a(7) <= 90; his code was not run). Certificate: complete.

Rules and the full registry: [athanor-oeis](https://github.com/iwasborninbali/athanor-oeis/blob/main/REGISTRY.md).
<!-- oeis-status:end -->

[A399138](https://oeis.org/A399138): a(n) is the greatest number of points in an n × n × n grid with no three collinear in Euclidean space. Aleksei Kudriashov introduced the sequence in August 2026.

| n | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| a(n) | 1 | 8 | 16 | 28 | 40 | 64 |

The witnesses also give a(7) ≥ 73, a(8) ≥ 94, a(9) ≥ 116, a(10) ≥ 138 and a(11) ≥ 164. These are lower bounds, not exact values. Eric W. Weisstein updated the OEIS bounds for 7 and 8; Pontus von Brömssen contributed the entry's connected-set observation. The asymptotic lower bound is due to A. Por and D. R. Wood.

## Upper bound for a(7)

73 <= a(7) <= 90. The elementary bound is 2 n^2 = 98. **Edd Withers** showed in November 2026 that no 98-point set exists
(a(7) <= 97): a 98-point set would need exactly two points on every axis-parallel line, and the resulting SAT instance is
unsatisfiable ([his package, pinned to its commit](https://github.com/eddwithers/VeritasX/tree/0619155eb4a168f8634c083fa56d8b0069e8018c/known-knowns/no-three-collinear-cube-a399138/2026-11-20-anonymous-bacd0335-581ba695), prepared with AI assistance; first sent as
[pull request 1207](https://github.com/elder-plinius/V3R1T4S/pull/1207)). He agreed to be named here and in the OEIS entry (e-mail of 28 Nov 2026). We checked that with our own encoder
and proof, and extended it in three steps (29 Nov 2026):

- With a size constraint in place of "exactly two", sets of 97, 96 and 95 points are impossible as well, each with a DRAT
  proof accepted by drat-trim (`tools/a7_upper/encode_card.py`).
- A set of 98 - D points must have at least 7 - D coordinate planes with 14 points in each direction (a plane holds at
  most 14, and the seven planes of one direction share the D missing points). With this added to the formula, sets of
  94 and 93 points are impossible (one proof each), and so are sets of 92 points (343 cases, one per choice of a full
  plane in each direction, 343 proofs); `tools/a7_upper/encode_card_planes.py`.
- For 91 points no full plane is guaranteed, but a direction without one has exactly 13 points in each of its seven
  planes. With the planes of 14 and of at least 13 points counted in the formula, 91 points are impossible: 511 cases
  with a full plane somewhere and 343 sub-cases of the case without any, 854 proofs;
  `tools/a7_upper/encode_card_levels.py`.

A ChatGPT agent confirmed every case independently with its own programs and without a SAT solver: an exhaustive search
over the 132 fourteen-point planar solutions placed on the full planes, with an exact completion search for 92 points,
and for 91 points a search that also uses the 15532 thirteen-point planar solutions
(`verification/chatgpt/2026-11-29-a7-upper*/`). Details, hashes and what is not covered: [CERTIFICATE.md](CERTIFICATE.md).

```sh
python3 tools/a7_upper/encode_card_planes.py 7 93 c_7_93.cnf    # "a 93-point set exists", with the plane lemma
cadical c_7_93.cnf k93.drat                                     # s UNSATISFIABLE (about 3 minutes on one core)
drat-trim c_7_93.cnf k93.drat                                   # s VERIFIED
python3 tools/a7_upper/encode_card_planes.py 7 92 c.cnf 3 3,0,6 # one of the 343 cases for 92 points: under a second
python3 tools/a7_upper/encode_card_levels.py 7 91 c.cnf 2 3,-,0 # one of the 511 + 343 cases for 91 points: seconds
```

## Correction to a comment in the entry

The entry's comment "Every optimum found has the same layer profile along all three axes ... at n = 5 this profile is
infeasible (two outer layers cannot both carry 2n points at any total)" is wrong on both counts:
`witnesses/A399138_n5_40_nonuniform_cube.txt` is a 40-point optimum for n = 5 with layer profiles (8,8,7,9,8), (9,8,7,9,7)
and (8,8,8,8,8) along the three axes, and two parallel outer layers can trivially both carry 10 points (two planar
10-point configurations in opposite faces have no three collinear points). The research note's best total with both outer
layers full at n = 5 is 39 (a restricted computational optimum).

## Method and checks

`witnesses/a399138.txt` contains coordinates for n = 1…11; `witnesses/A399138_n5_40_nonuniform_cube.txt` is the nonuniform n = 5 optimum. The SAT upper-bound computation for n = 5 and 6 splits the infeasibility questions for 41 and 65 points into cases, using symmetry reduction. The recorded status logs and manifests are in `logs/`; `tools/check_hier.py` and the independently written `tools/audit_coverage_indep.py` check the recorded coverage. **They do not independently establish the truth of the UNSAT lines.** The paper states that DRAT certificates for the cases that were split were not stored because they ran to tens of gigabytes. Thus a full independent proof replay requires regenerating those proofs; the present repository does not contain all exact-value proof certificates. The symmetry and encoding require separate checks. See [verification protocol](docs/VERIFICATION.md) and [paper](docs/paper.tex).

Since 29 Nov 2026 the upper bounds a(3) <= 16, a(4) <= 28, a(5) <= 40 and a(6) <= 64 also have DRAT proofs accepted by
drat-trim, from a separately written program (`tools/a7_upper/`): one formula each for n = 3 and 4; for n = 5 the 715
cases given by the number of missing points in each of the five planes of one direction; for n = 6 the 1728 cases that
say, for each of the three directions, which plane holds 12 points or, when none does, which plane misses two points
(`logs/small-upper-2026-11-29/`). The proofs themselves are not kept (3.4 GB and 14.7 GB); the logs hold the hash of
every formula, and `tools/a7_upper/check_cases_n6.py` rebuilds the n = 6 formulas and compares. The witnesses were
checked again from the definition (`tools/check_witnesses_guide.py`). See the first three sections of
[CERTIFICATE.md](CERTIFICATE.md).

```sh
python3 -B check_table.py
python3 -B tools/verify_witness_lines.py 6 witnesses/sat_witness_n6_64.txt 64
python3 -B tools/check_hier.py logs/no3_3d/proof_n5 5 2 logs/no3_3d/proof_n5/toplevel_256.txt logs/no3_3d/proof_n5/subcases_560.txt
python3 -B tools/check_hier.py logs/no3_3d/proof_n6 6 2 logs/no3_3d/proof_n6/toplevel_484.txt logs/no3_3d/proof_n6/subcases_748.txt
python3 -B tools/audit_coverage_indep.py 5
python3 -B tools/audit_coverage_indep.py 6
```

## Archive and licence

Aleksei Kudriashov (ORCID 0009-0006-8885-5338), Athanor lab, with AI assistance. The paper is archived at [Zenodo 10.5281/zenodo.22019279](https://doi.org/10.5281/zenodo.22019279); the original working material is in [saturation](https://github.com/iwasborninbali/saturation). Code: MIT; data and text: CC BY 4.0; see [LICENSE.md](LICENSE.md).

[Verification certificate](CERTIFICATE.md) and [prior-art record](PRIOR-ART.md).
