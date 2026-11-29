# Verification certificate

## Claim

- a(1) = 1.
- a(2) = 8.
- a(3) = 16.
- a(4) = 28.
- a(5) = 40.
- a(6) = 64.
- Delete the false OEIS comment about layer profiles; see the 40-point n = 5 nonuniform witness.
- `witnesses/a399138.txt`: configurations for n = 1..11.
- a(9) >= 116.
- a(10) >= 138.
- a(11) >= 164.

## Evidence

| What | Repository path | Author and date | Coverage | Result | Independence / shared code or data |
|---|---|---|---|---|---|
| Witness check | `check_table.py`, `witnesses/a399138.txt` | Athanor lab, individual author and exact date not stated | n=1..11 coordinates, ranges and triples | All witnesses pass | Uses the supplied producer coordinates; separate checking code, authorship independence unspecified |
| Witness check | `tools/verify_witness_lines.py`, `witnesses/A399138_n5_40_nonuniform_cube.txt` | Athanor lab, individual author and exact date not stated | Nonuniform n=5 witness | 40 distinct points, 9880 triples, no collinear triple | Separate checking code; uses producer witness |
| Report / coverage checks | `logs/no3_3d/proof_n5/`, `logs/no3_3d/proof_n6/`, `tools/check_hier.py`, `tools/audit_coverage_indep.py`, `docs/paper.tex` | Athanor lab, AI assisted; individual authors and exact dates not stated | n=5 and n=6 SAT upper-bound case coverage | Coverage complete in stored status logs; UNSAT truth is not verified by these scripts | Two separately written coverage checkers use the same SAT logs; neither checks UNSAT proofs |

## Replayed for this repository

Executed on 13 Nov 2026 WITA, locally. Commands use the logged working directory; logs contain the full outputs. Wall times include process startup.

- `python3 -B tools/audit_coverage_indep.py 5` — exit 0, 0.034 s; output: stored case coverage complete (this does not prove UNSAT). [`logs/certificate-2026-11-13/coverage-n5.log`](logs/certificate-2026-11-13/coverage-n5.log) (SHA-256 `e8c4449b9ecc039a5a4a2c213c712d36836975e29e55f28111c9a9db3a8f9458`).
- `python3 -B tools/audit_coverage_indep.py 6` — exit 0, 0.034 s; output: stored case coverage complete (this does not prove UNSAT). [`logs/certificate-2026-11-13/coverage-n6.log`](logs/certificate-2026-11-13/coverage-n6.log) (SHA-256 `d7590cc46af33f99a7f3383f9a4d9fe78e1a0b27293e9720c9fa6ea0a31ec8e1`).
- `python3 -B tools/check_hier.py logs/no3_3d/proof_n5 5 2 logs/no3_3d/proof_n5/toplevel_256.txt logs/no3_3d/proof_n5/subcases_560.txt` — exit 0, 0.034 s; output: stored case coverage complete (this does not prove UNSAT). [`logs/certificate-2026-11-13/hier-n5.log`](logs/certificate-2026-11-13/hier-n5.log) (SHA-256 `535cd4b260b867a3b35f2798243a256a6946df4fa27baf7ab1686e002875499f`).
- `python3 -B tools/check_hier.py logs/no3_3d/proof_n6 6 2 logs/no3_3d/proof_n6/toplevel_484.txt logs/no3_3d/proof_n6/subcases_748.txt` — exit 0, 0.038 s; output: stored case coverage complete (this does not prove UNSAT). [`logs/certificate-2026-11-13/hier-n6.log`](logs/certificate-2026-11-13/hier-n6.log) (SHA-256 `3c9e85ba4cd2c4100e8978c5726b3903ae726193a8360f396fb9828295ce5dc1`).
- `python3 -B tools/verify_witness_lines.py 5 witnesses/A399138_n5_40_nonuniform_cube.txt 40` — exit 0, 0.048 s; output: n=5: 40 points, 9880 triples, 0 collinear. [`logs/certificate-2026-11-13/nonuniform.log`](logs/certificate-2026-11-13/nonuniform.log) (SHA-256 `6fd542ae6ccf889c62229f6f80c1e8a8f83675db059d6f5832e15eab81ce9f9d`).
- `python3 -B /tmp/c7-profile.py` — exit 0, 0.036 s; output: axis 0 layers [8, 8, 7, 9, 8]; axis 1 layers [9, 8, 7, 9, 7]; axis 2 layers [8, 8, 8, 8, 8]; from collections import Counter; from pathlib import Path; p=Path("witnesses/A399138_n5_40_nonuniform_cube.txt"); pts=[tuple(map(int,l.split())) for l in p.read_te [`logs/certificate-2026-11-13/profiles.log`](logs/certificate-2026-11-13/profiles.log) (SHA-256 `5495718e9cef7c0be2d20f472bb11787bf030e7df85ace989c7bf13ace2c0a82`).
- `python3 -B check_table.py` — exit 0, 1.647 s; output: n=1..11: all listed point sets pass triple checks (1, 8, 16, 28, 40, 64, 73, 94, 116, 138, 164). [`logs/certificate-2026-11-13/table.log`](logs/certificate-2026-11-13/table.log) (SHA-256 `b3dc4aba97bec16a01b4f14f372225c30c9def24634f5ea36bae0a72c54c2064`).

Full SAT proof regeneration was not replayed: the split-case proof traces were not retained and were reported to occupy tens of gigabytes; the time to regenerate is not established.

## Not covered

Witnesses alone establish lower bounds, not exactness. The n=5 and n=6 upper bounds rest on stored SAT solver reports: DRAT traces for split cases are absent; encoding, symmetry and UNSAT results need independent proof. The full written upper-bound argument for n=3 and n=4 was not independently checked here. (Since 29 Nov 2026 the upper bounds for n = 3, 4, 5 and 6 have checked proofs from a separately written program: see the next two sections.) The claim about two full outer faces and the restricted optimum 39 (statements of the paper, not of the OEIS entry) were not separately replayed.

## Guide's independent check

29 Nov 2026, the lab's guide (Claude), on the lab's server:

- Lower bounds: `tools/check_witnesses_guide.py`, written from the definition and sharing no code with `check_table.py`
  (a point set fails when some line through two of its points holds a third; for n <= 7 also the cross product of every
  triple). All eleven configurations of `witnesses/a399138.txt` pass, with sizes 1, 8, 16, 28, 40, 64, 73, 94, 116, 138,
  164; so does the file attached to the OEIS entry (`a399138_1.txt`, SHA-256 45aff4bd...: the same eleven plus the
  second 40-point configuration for n = 5). The checker rejects a set with a collinear triple and a point out of range.
  Log: `logs/small-upper-2026-11-29/witnesses-guide.log`.
- The second 40-point configuration for n = 5 (`witnesses/A399138_n5_40_nonuniform_cube.txt`): 40 distinct points, layer
  counts 8,8,7,9,8 along x, 9,8,7,9,7 along y and 8,8,8,8,8 along z, counted by the guide. So an optimal set need not
  have the same number of points in every layer, which is why the old comment was deleted.
- Upper bounds: a(1) <= 1 (one point) and a(2) <= 8 = 2 n^2 are elementary; a(3) <= 16, a(4) <= 28, a(5) <= 40: next
  section; a(6) <= 64: the section after it. Each has DRAT proofs accepted by drat-trim, from programs written
  separately from the computation behind the published values.
- Not checked by the guide: the paper's statements beyond the entry (two full outer faces; the restricted optimum 39).

## Verdict

complete since 29 Nov 2026 for the claims listed above: the lower bounds by witnesses checked with two separately
written programs, the upper bounds for n = 3..6 by the next two sections. (13 Nov 2026: partial, for the gaps named
under "Not covered" as they then stood.)

---

# Certificate for the upper bounds a(3) <= 16, a(4) <= 28, a(5) <= 40 (29 Nov 2026)

## Claim

- No 17-point subset of the 3 x 3 x 3 grid is free of collinear triples; hence a(3) <= 16.
- No 29-point subset of the 4 x 4 x 4 grid; hence a(4) <= 28.
- No 41-point subset of the 5 x 5 x 5 grid; hence a(5) <= 40.

With the witnesses of the first section these are the values a(3) = 16, a(4) = 28, a(5) = 40. For n = 6 see the next
section.

## Evidence

| What | Repository path | Author and date | Coverage | Result | Independence / shared code or data |
|---|---|---|---|---|---|
| The computation behind the published values | `logs/no3_3d/proof_n5/` (256 + 560 cases), `docs/paper.tex` | Athanor lab, AI assisted; date not stated in the repository (the entry dates from 19 Aug 2026) | n = 5, 41 points, cases with symmetry reduction | UNSATISFIABLE reported for every case; no proof traces kept | The producer; its case coverage was audited on 13 Nov 2026 (first section) |
| Independent check with proofs, n = 3 and 4: one formula each, DRAT proof checked | `tools/a7_upper/encode_card.py`, `check_small.sh`; `logs/small-upper-2026-11-29/proofs-n3-n4.log` | the lab's guide (Claude), 29 Nov 2026 | 17 points at n = 3; 29 points at n = 4 | UNSATISFIABLE; both proofs `s VERIFIED` by drat-trim | Written from the definition for the a(7) work; shares nothing with the earlier computation |
| Independent check with proofs, n = 5: 715 cases by the deficit profile of one direction, DRAT proofs checked | `tools/a7_upper/encode_card_levels.py`, `run_cases.sh`, `control_profiles.py`; `logs/small-upper-2026-11-29/` | the lab's guide, 29 Nov 2026 | 41 points at n = 5 | UNSATISFIABLE in every case; all 715 proofs `s VERIFIED` by drat-trim | Shares nothing with the earlier computation: another encoder, another case split, no symmetry reduction |

Why the 715 cases cover everything. Let S be a set of exactly 41 points of the 5 x 5 x 5 grid with no three collinear (a
larger admissible set contains one). A plane x = v holds at most 10 points of S (five parallel lines, two each); call 10
minus that number its deficit d_v. The five planes x = 0..4 partition the grid, so d_0 + ... + d_4 = 50 - 41 = 9: one of
the 715 ways to write 9 as an ordered sum of five non-negative integers. Inside the plane x = v, for either in-plane
direction, the deficit is the number of points missing against two per line, so exactly d_v of the 10 auxiliaries "this
line has at least one point", "this line has at least two points" of its five lines are false. The case formula is the
formula of `encode_card_levels.py` (clauses (1)-(4) as in the a(7) section) plus these "exactly d_v false" conditions
for the five planes (clauses (7) of the encoder). With every auxiliary set to the truth of its meaning, S satisfies the
case formula of its own profile. All 715 case formulas are unsatisfiable, so there is no S.

## Replay

Executed on 29 Nov 2026 WITA (UTC 28 Nov) on the lab's server (6 cores, 12 GB, Ubuntu 24.04), CaDiCaL 1.7.3, drat-trim
built from https://github.com/marijnheule/drat-trim at commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985.

- `tools/a7_upper/check_small.sh 3:17 4:29`: n = 3, K = 17: UNSATISFIABLE in 0.01 s, proof of 970 bytes, `s VERIFIED`;
  n = 4, K = 29: UNSATISFIABLE in 0.24 s, proof of 333015 bytes, `s VERIFIED`. CNF and proof SHA-256 in
  `logs/small-upper-2026-11-29/proofs-n3-n4.log`.
- n = 5, K = 41 as one formula (`single-formula-attempts.log`): the plain formula and the formula with plane levels gave no
  answer in 7200 s each. So by cases:
  `N=5 ARG4=3 ENC=encode_card_levels.py TAG=n5 LIMIT=600 tools/a7_upper/run_cases.sh 41 cases-n5-41-x-profiles.txt 5`
  (the 715 lines `none none 0:d0,d1,d2,d3,d4`). Each case: encode, `cadical` with a proof, `drat-trim`. 714 cases ended
  UNSATISFIABLE with `s VERIFIED` (`cases-n5-41.log`, one line per case with the CNF's SHA-256); the profile 2,1,2,2,2
  ran into the limit of 600 s and was run again with a limit of 7200 s: UNSATISFIABLE in 649 s, proof of 203 MB,
  `s VERIFIED` in 1630 s (`cases-n5-41-rerun.log`, the same CNF hash). In all: solver time 6094 s, proof checking 11454 s,
  proofs 3.36 GB (removed after the check). 513 cases take under a second; 15 take more than a minute, the slowest are the
  profiles with five positive entries (2,1,2,2,2: 649 s; 2,2,2,1,2: 548 s; 1,2,2,2,2: 478 s; 2,2,2,2,1: 453 s).
- Control of the profile conditions (`tools/a7_upper/control_profiles.py`, `control_profiles.log`): for n = 3 with K = 16,
  15, 14 (all admissible sets by brute force: 2, 90, 3208 sets of at least K points) and n = 4 with K = 28 (the 14 models
  of the plain encoder): every set of exactly K points is a model of the case of its own profile, with the profile of
  one, two and three directions given (6 + 264 + 9354 + 42 checks); and for every profile of the first direction (6, 10,
  15 and 35 profiles) the models of the case, on the point variables, are that profile's sets and otherwise only larger
  admissible sets (the auxiliaries may be false where they could be true; such models stand for sets with more than
  K points and do no harm).
- The same encoder finds a 40-point set at n = 5 (model checked from the definition by `check_model.py`), 28 at n = 4,
  16 at n = 3.

## Not covered

- a(6) <= 64 is not part of this section: it has its own, the next one (1728 cases, the same day).
- The proofs are DRAT proofs checked by drat-trim, a C program that is itself not formally verified. The step from the
  715 cases to the claim is the written argument above, not a machine-checked proof.
- No ChatGPT agent recount was made for these three bounds; the second, separately written program is the earlier
  computation, which kept no proofs.

## Guide's independent check

The guide wrote the new programs and ran the controls above. They agree with the earlier computation of the lab on all
three bounds, and unlike it they leave proofs that a separate checker accepted. The guide did not rerun the earlier
computation.

## Verdict

complete for the claims of this section: a(3) <= 16, a(4) <= 28, a(5) <= 40.

---

# Certificate for the upper bound a(6) <= 64 (29 Nov 2026)

## Claim

- No 65-point subset of the 6 x 6 x 6 grid is free of collinear triples; hence a(6) <= 64.

With the 64-point witness of the first section this is the value a(6) = 64.

## Evidence

| What | Repository path | Author and date | Coverage | Result | Independence / shared code or data |
|---|---|---|---|---|---|
| The computation behind the published value | `logs/no3_3d/proof_n6/` (484 + 748 cases), `docs/paper.tex` | Athanor lab, AI assisted; date not stated in the repository (the entry dates from 19 Aug 2026) | n = 6, 65 points, cases with symmetry reduction | UNSATISFIABLE reported for every case; no proof traces kept | The producer; its case coverage was audited on 13 Nov 2026 (first section) |
| Independent check with proofs: 1728 cases, every DRAT proof checked | `tools/a7_upper/encode_card_levels.py`, `make_cases_n6.py`, `run_cases.sh`, `check_cases_n6.py`, `control_mix.py`, `control_n6_witness.py`; `logs/small-upper-2026-11-29/` | the lab's guide (Claude), 29 Nov 2026 | 65 points at n = 6 | UNSATISFIABLE in every case; all 1728 proofs `s VERIFIED` by drat-trim | Shares nothing with the earlier computation: another encoder, another case split, no symmetry reduction |

Why the 1728 cases cover everything. Let S be a set of exactly 65 points of the 6 x 6 x 6 grid with no three collinear (a
larger admissible set contains one). A coordinate plane holds at most 12 points of S (six parallel lines, two each); its
deficit is 12 minus that number. The six planes of one direction partition the grid, so their deficits add up to
72 - 65 = 7. Hence in each direction either some plane is full (deficit 0), or all six deficits are positive, and then
they are 2, 1, 1, 1, 1, 1 in some order. A case names, for each of the three directions, one of these twelve
possibilities: "the plane number v is full" (CASE token v: the unit clause t_((a,v),0) of the encoder) or one of the six
orders (CASE token x with PROFILES: in every plane of that direction, for either in-plane direction, exactly d of the
12 line auxiliaries are false, where d is the plane's deficit; clauses (7) of the encoder). That is 12^3 = 1728 cases.
Set every auxiliary to the truth of its meaning for S: clauses (1)-(4) hold as explained in the a(7) section, in each
direction at least one of the twelve possibilities is true of S, and S with these auxiliaries satisfies what that
possibility adds. So S would be a model of at least one case formula. All 1728 are unsatisfiable, so there is no S.

## Replay

Executed on 29 Nov 2026 WITA (UTC 28 and 29 Nov) on the lab's server (6 cores, 12 GB, Ubuntu 24.04), CaDiCaL 1.7.3,
drat-trim built from https://github.com/marijnheule/drat-trim at commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985. Logs in
`logs/small-upper-2026-11-29/`.

- `tools/a7_upper/make_cases_n6.py A.txt B.txt` writes the two case lists: 1512 cases with a full plane in at least one
  direction, 216 with none. They equal, byte for byte, the lists that were run (`cases-n6-65-with-a-full-plane.txt`,
  SHA-256 511ac5de...; `cases-n6-65-no-full-plane.txt`, SHA-256 acd88ce5...).
- `N=6 ARG4=3 ENC=encode_card_levels.py TAG=n6 LIMIT=3600 tools/a7_upper/run_cases.sh 65 cases-n6-65-with-a-full-plane.txt 2`:
  each case is encoded, solved by `cadical` with a proof, and the proof is checked by `drat-trim`. All 1512 cases
  UNSATISFIABLE with `s VERIFIED` (`cases-n6-65-full.log`, one line per case with the CNF's SHA-256): solver 814 s in
  all, the slowest case 2.3 s; proof checking 916 s; proofs 1.56 GB.
- The 216 cases without a full plane (`TAG=n6-balanced LIMIT=14400`) were run by two invocations at once, one through
  the list from its start (3 processes) and one from its end (2 processes), both writing `cases-n6-65-balanced.log`.
  Where they met, three cases (0:1,1,1,2,1,1;1:1,1,1,1,2,1 with 2:1,1,1,2,1,1, 2:1,1,1,1,2,1 and 2:1,1,1,1,1,2) were
  worked on by both at the same time under the same file names. Their six lines in that log are not counted (three of
  them are visibly damaged: no verdict or no hash, one process having removed the other's files). These three cases
  were run again alone (`cases-n6-65-overlap-rerun.txt`, `cases-n6-65-balanced-rerun.log`): UNSATISFIABLE, `s VERIFIED`,
  the same CNF hashes. Counted lines for the 216 cases: all UNSATISFIABLE with `s VERIFIED`; solver 15702 s in all (46 s
  to 186 s a case, median 70 s); proof checking 20179 s (at most 246 s a case); proofs 13.2 GB.
- In all: 1728 cases, solver 16516 s, proof checking 21095 s, proofs 14.7 GB (removed after the check; a rerun
  regenerates them).
- Audit of the logs: `tools/a7_upper/check_cases_n6.py logs/small-upper-2026-11-29 --rehash 6` builds the 1728 cases
  anew, requires for each a line UNSATISFIABLE with `s VERIFIED` and a CNF hash (for the three overlapping cases only
  the rerun's line), then encodes every case again and compares the SHA-256 of the CNF with the logged one:
  "all 1728 CNFs encoded again; every SHA-256 equals the logged one", `AUDIT PASSED` (`check_cases_n6.log`).
- Control of the mixed cases on small grids (`tools/a7_upper/control_mix.py`, `control_mix.log`): for n = 3 with K = 15
  (all 90 admissible sets of at least 15 points by brute force) and n = 4 with K = 27 (D = n + 1 as here; the 430
  models of the plain encoder `encode_card.py`): in every set of exactly K points each direction has a full plane or a
  profile of the stated kind; every such set is a model of every case that is true of it (112 and 1088 checks); and
  no case (all 64 and all 512) has a model, on the point variables, outside the admissible sets of at least K points.
- Control at n = 6 itself (`tools/a7_upper/control_n6_witness.py`, `control_n6_witness.log`): with the 64-point
  configuration of the witness file fixed on the point variables, the formula for K = 64 is satisfiable with the
  configuration's own profiles (deficits 0,2,2,2,2,0 in each direction) and with each of the 27 choices of full-plane
  tokens true of it, unsatisfiable with each of 60 wrong profiles, and unsatisfiable for K = 65. The same for the
  40-point configuration at n = 5 and the 28-point one at n = 4. So the encoder does not reject a real set at n = 6.
- Measured before the split was chosen: with the profiles of only two directions given, a case without a full plane
  gave no answer in 100 s; with all three it takes one to three minutes.

## Not covered

- The proofs are DRAT proofs checked by drat-trim, a C program that is itself not formally verified. The step from the
  1728 cases to the claim is the written argument above, not a machine-checked proof.
- On the control grids no set lacks a full plane in all three directions (at n = 3, K = 15 at most two directions; at
  n = 4, K = 27 at most one), so `control_mix.py` tests the truth of a case with three profiles on no set. Profile
  clauses in all three directions are tested by `control_profiles.py` (previous section) and by the control at n = 6.
- No ChatGPT agent recount was made for this bound; the second, separately written program is the earlier
  computation, which kept no proofs.
- The proofs are not kept (14.7 GB); the logs hold the hash of every formula, not of every proof.

## Guide's independent check

The guide wrote the encoder, the case lists, the audit and the controls, ran them and read the logs. The result agrees
with the lab's earlier computation (484 + 748 cases with symmetry reduction), which the guide did not rerun; unlike it,
this one leaves proofs that a separate checker accepted. The 64-point witness was checked from the definition by the
guide's `tools/check_witnesses_guide.py`.

## Verdict

complete for the claim of this section: a(6) <= 64.

---

# Certificate for the upper bound on a(7) (29 Nov 2026)

## Claim

- No 98-point subset of the 7 x 7 x 7 grid is free of collinear triples; hence a(7) <= 97. First obtained by Edd Withers,
  with AI assistance (pull request https://github.com/elder-plinius/V3R1T4S/pull/1207, 20 Nov 2026; reported to us by e-mail on
  25 Nov 2026; named with his consent, e-mail of 28 Nov 2026). His package at its pinned commit, which is the pull
  request's head:
  https://github.com/eddwithers/VeritasX/tree/0619155eb4a168f8634c083fa56d8b0069e8018c/known-knowns/no-three-collinear-cube-a399138/2026-11-20-anonymous-bacd0335-581ba695
  (`tools/a7_upper/fetch_withers_package.sh` fetches it and checks its 21 files against its own `SHA256SUMS`, SHA-256
  8678b9a151a2d4cfccee82cbf30aa1d4a520d72f4f7be40301a06ff7c79f1ecf; log of 29 Nov 2026 in
  `logs/a7-upper-2026-11-29/withers-package-fetch.log`).
- No such subset with 97, 96, 95, 94, 93, 92 or 91 points either; hence **a(7) <= 90**. Ours, 29 Nov 2026.

## The plane lemma (used below for 94 points and fewer)

Let S be a set of 98 - D points of the 7 x 7 x 7 grid with no three collinear. A coordinate plane (x = v, y = v or
z = v) is the union of 7 parallel grid lines, each with at most 2 points of S, so it holds at most 14 points; call
14 minus that number its deficit. The 7 planes of one direction partition the grid, so their deficits add up to D.
Hence in each of the three directions at least 7 - D planes have deficit 0 ("full" planes). In a full plane each of
its 14 axis-parallel lines (7 in either in-plane direction) holds exactly 2 points of S, and its points form one of the
132 fourteen-point solutions of the planar no-three-in-line problem on the 7 x 7 grid.

For 91 points (D = 7) the lemma guarantees no full plane, and two more consequences of the same count are used. (a) A
plane with deficit at most j has, in either in-plane direction, at most j "missing" points on its 7 lines counted
against two per line; and the planes of one direction with deficit at least 2 number at most D / 2. (b) If a direction
has no full plane and D = 7, its seven deficits are positive and add up to 7, so each is exactly 1: every plane of that
direction holds exactly 13 points, and inside it, for either in-plane direction, exactly one of the 7 lines holds fewer
than two points. A 13-point plane is one of the 15532 thirteen-point planar solutions.

## Evidence

| What | Repository path | Author and date | Coverage | Result | Independence / shared code or data |
|---|---|---|---|---|---|
| Producer A: SAT formulation with a size constraint, solved with a DRAT proof, proof checked | `tools/a7_upper/encode_card.py`, `run_k.sh`, `check_proofs.sh`; logs in `logs/a7-upper-2026-11-29/` | the lab's guide (Claude), 29 Nov 2026 | K = 98, 97, 96, 95, 94 points at n = 7 | UNSATISFIABLE each (CaDiCaL 1.7.3); each proof `s VERIFIED` by drat-trim | Written from the definition; shares nothing with Withers's package or with the agent's programs; does not use the plane lemma |
| The 98-point case in Withers's own formulation | `tools/a7_upper/encode_ceiling.py` | the lab's guide, 28 Nov 2026 | K = 98 | The guide's CNF and Withers's `ceiling98.cnf` are the same set of 17456 clauses; UNSATISFIABLE by CaDiCaL and by MiniSat; the guide's DRAT proof is accepted by drat-trim against Withers's file | Withers's package was read, none of its code was run |
| Producer B: the same SAT formulation plus the plane lemma as clauses, DRAT proofs checked | `tools/a7_upper/encode_card_planes.py`, `check_planes.sh`, `run_cases.sh`, `control_n3.py`; logs in `logs/a7-upper-2026-11-29/planes/` | the lab's guide, 29 Nov 2026 | K = 95, 94, 93 as one formula each; K = 92 as 343 cases | UNSATISFIABLE each; every proof `s VERIFIED` by drat-trim (3 + 343 proofs) | The guide's own; uses the plane lemma; shares nothing with the agent's programs |
| Producer C: the SAT formulation with plane levels ("plane full", "plane has at least 13 points") and their count per direction, by cases, DRAT proofs checked | `tools/a7_upper/encode_card_levels.py`, `run_cases.sh`, `control_levels.py`; logs in `logs/a7-upper-2026-11-29/levels/` | the lab's guide, 29 Nov 2026 | K = 91 as 511 + 343 cases | UNSATISFIABLE each; every proof `s VERIFIED` by drat-trim (854 proofs) | The guide's own; uses the plane count in the form (a), (b); no symmetry argument; shares nothing with the agent's programs |
| Independent check 1: exhaustive "full planes" search, no SAT solver | `verification/chatgpt/2026-11-29-a7-upper/result/` (`planar.cpp`, `fullplanes.cpp`, `small.cpp`, `recount.py`, `REPORT.md`, logs) | a ChatGPT agent, thread `verify-a399138-a7-upper`, 29 Nov 2026 (task: `verification/chatgpt/2026-11-29-a7-upper/TASK.md`) | K = 98, 97, 96, 95 | EXHAUSTED for D = 0, 1, 2, 3 (1, 343, 9261, 42875 selections of planes) | Own program from the definition; the archive it received did not contain the guide's encoders; a different method; uses the plane lemma |
| Independent check 2: full planes, then the union of the chosen planes tested for collinear triples | `verification/chatgpt/2026-11-29-a7-upper-c5/result/` (`c5.cpp`, `planar.cpp`, `run.sh`, `REPORT.md`, logs) | the same agent and thread, 29 Nov 2026 (pull request 2) | K = 94 | EXHAUSTED: 42875 selections of three planes per direction; 768 compatible assignments of planar solutions; the union of the nine planes contains a collinear triple in all 768 | As above |
| Independent check 3: the same program for fewer full planes, with an exact completion search; test of that search | `verification/chatgpt/2026-11-29-a7-upper-c6c7/result/` (`c5.cpp` unchanged, `completion_test.cpp`, `positive5.cpp`, `check_witness.py`, `run.sh`, `REPORT.md`, logs) | the same agent and thread, 29 Nov 2026 (pull request 3); K = 93 and 92 were first run by the guide with the agent's unchanged program, then rerun by the agent | K = 93, 92 | K = 93: EXHAUSTED, 9261 selections of two planes per direction, 146124 compatible assignments, a collinear triple in every union. K = 92: EXHAUSTED, 343 selections of one plane per direction; partial assignments whose forced points contain a collinear triple or cannot reach 92 points are cut; the 158120 complete assignments that remain are each closed by the exact search for the remaining points (3856020 search nodes) | As above |

Why producer B proves its claims. `encode_card_planes.py` writes the clauses of producer A and adds, for each coordinate
plane P, an auxiliary f_P ("P is full") with f_P -> "each of the 14 axis-parallel lines in P has two points", and for
each direction the statement "at least 7 - D of the 7 planes are full" (one clause per set of D + 1 planes). Given a
set S of K points with no three collinear, setting every auxiliary to the truth of its meaning satisfies all clauses,
by the lemma. So an unsatisfiable formula means no such S. For K = 92 (D = 6) the formula contains for each direction
the clause "f for x = 0, or ..., or f for x = 6"; it is therefore unsatisfiable exactly when each of the 7^3 = 343
formulas with three such auxiliaries set true (one per direction) is, and those are what was solved.

Why producer C proves its claim. `encode_card_levels.py` writes the clauses of producer A and adds, for each plane P,
auxiliaries t0_P ("deficit 0") and t1_P ("deficit at most 1") with t0_P -> t1_P and t_j -> "among the 14 line
auxiliaries of P in one in-plane direction, no j + 1 are false" (both directions); and for each direction "at most D of
its 14 auxiliaries t are false" (a plane contributes min(2, deficit) false ones, at most its deficit). A set of exactly
91 points with no three collinear, with every auxiliary set to the truth of its meaning, satisfies all of this by (a).
Cases: for each direction either t0 is true for the plane number v (7 choices) or t0 is false for all seven planes;
these 8 choices cover every assignment, so 8^3 = 512 cases cover every model. In a case with "no full plane" for a
direction the clauses of (b) are added for that direction: they are true of the model built from a 91-point set,
which is all the argument needs. 511 cases have a full plane somewhere and were solved directly. The remaining case (no
full plane in any direction) contains, by (b), for each of the planes x = 0, 1, 2 the clause "one of the 7 lines of
direction z in this plane has fewer than two points"; the 7^3 = 343 sub-cases name that line in each of the three
planes and cover the case.

Why the agent's search proves its claims. By the lemma a set of 98 - D points has at least 7 - D full planes in each
direction; the search tries every choice of 7 - D planes per direction and every assignment of the 132 planar solutions
to them such that perpendicular planes agree on their common line. For D <= 3 no assignment exists. For D = 4 and 5 every
assignment places three collinear points already inside the chosen planes, which S would contain. For D = 6 each
assignment fixes S on three planes; the program then decides exactly, by include/exclude branching over the remaining
points with the bound "at most two per axis-parallel line", whether 92 points can be reached, and never can.

For 91 points the agent's program `c8.cpp` takes, for each direction, either a full plane as an anchor or the case
"every plane of this direction holds exactly 13 points"; a reflection of the grid brings an anchor to index 0..3 and a
permutation of the axes sorts the three choices, which leaves 35 cases. In a case it keeps required points, excluded
points and an interval for the number of points of every plane; the intervals are tightened from "the seven planes of
a direction hold 91 points together"; a plane that must hold at least 13 points gets the list of the 132 + 15532
planar solutions as its domain, filtered by the required and excluded points and by agreement with perpendicular
planes on common lines; it branches on a pattern, on a single point, or on "this plane holds at least 13 points / at
most 12". Every case ends with all branches refuted.

| Independent check 4: planes with 14 or 13 points, propagation of plane occupancy bounds, exact completion where needed | `verification/chatgpt/2026-11-29-a7-upper-c8/result/` (`c8.cpp`, `test.cpp`, `check_witness.py`, `run.sh`, `REPORT.md`, logs) | the same agent and thread, 29 Nov 2026 (pull request 4) | K = 91 | EXHAUSTED: 35 cases (after reflections and permutations of the axes), 26180 search nodes; no branch reaches the completion search | Own program, a different method. Its branch started from our main at 906d95f, which held producer B but not producer C; its report states that it looked at the changed file names only. Asked without being told the guide's method or partial outcome for 91 points |

## Replay

Executed on 28-29 Nov 2026 (UTC 28 Nov) on the lab's server (6 cores, 12 GB, Ubuntu 24.04).

- Producer A: `python3 tools/a7_upper/encode_card.py 7 K runs/c_7_K.cnf` then `cadical runs/c_7_K.cnf runs/kK.drat` and
  `drat-trim runs/c_7_K.cnf runs/kK.drat` (`tools/a7_upper/check_proofs.sh 98 97 96 95`). drat-trim built with gcc from
  https://github.com/marijnheule/drat-trim at commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985 (not copied here).

| K | CNF SHA-256 | solver time | DRAT proof: bytes, SHA-256 | drat-trim |
|---|---|---|---|---|
| 98 | `461c32edf0e3d52d17d3955466d81779e034f524f845611fad30e3ed5ec8a28c` | 0.3 s | 633270, `48ee76a6e28e0df78f9113e8d26bd127d95ec41643fd0577df6b5461b63f7361` | s VERIFIED, 0.4 s |
| 97 | `5a8f046c823a26c14d16c9cd020535e4f3e22fa27e6ba0b2731823e4dc4c882a` | 17 s | 31451468, `8c8679df0f74baf5a248fb3ce81c6a9f326126cc39face0b0cae434d85ece7de` | s VERIFIED, 9 s |
| 96 | `a57c6598e26dabae0a72211051c6b65af4fa26e0af4919c88b779cf5d79fdc13` | 160 s | 150676071, `31cc08215e124008b09db22ca163516a0e112ad7a48253d23cb427d9b9a2fd0e` | s VERIFIED, 90 s |
| 95 | `c287d17b4572b85a821fb934d9151ab8b7f4578a239e66777b270f1e02cadd8c` | 729 s | 408616371, `3a31931088ed1bef49a10b9eea4c39fe0fdf19cc0b3dec8501942b1169917c02` | s VERIFIED, 778 s |
| 94 | `c7fda30a00b30ddae56b67df4b6ba9ca43dc3a9cab5ffacccfb6663c75312e71` | 5788 s | 1558206759, `20f95ec021b066a5e48d180b35b7d96d428f1b931ab6c6cdb766be9f2615c8d6` | s VERIFIED, 7035 s |

  The proofs are not in the repository (up to 1.6 GB); the commands above regenerate them. Logs:
  `logs/a7-upper-2026-11-29/` (`results.log`, `proofs.log`, the drat-trim outputs, the solver log for K = 95). The first
  lines of `proofs.log` say "no verdict" because the script's first reading missed a carriage return in drat-trim's output;
  the later lines and the drat-trim logs carry the verdicts. K = 94 was run twice: without a proof (`run_k.sh 94 86400`,
  the line "K=94: UNSATISFIABLE after 5768 s" in `results.log`) and with one (`run_k_proof.sh 94 86400`, the last line of
  `proofs.log`; the check alone took almost two hours). A plain run for K = 93 was stopped unfinished.
- Producer B, one formula per K: `tools/a7_upper/check_planes.sh 95 94 93` (encode, `cadical` with a proof, `drat-trim`).

| K | CNF SHA-256 | solver time | DRAT proof: bytes, SHA-256 | drat-trim |
|---|---|---|---|---|
| 95 | `d4e74a088ab62e851772111380bca97e3c44d34a6df6b52b13ae16a7793460a5` | 37 s | 45897085, `02ea14ea2c07814438a24fcd265165e08be6ef73c90752303906f24e63c3a15e` | s VERIFIED, 20 s |
| 94 | `7976c901dea0a0ca68c217a8e3323af1b3f9cbb37ef5e6680474588b7624f856` | 84 s | 90224114, `ecf1fab3019e92ae0b5acd038747bd6907f570288cbddd630cf70764c3ed62c1` | s VERIFIED, 47 s |
| 93 | `746691dd27308f7eb288abd6454f0c1c9dfe30386fa2c9e4b34e008bed2041d6` | 178 s | 133412214, `c2524f927e3de47cfda417b027c9c6e14a1548104e4a7c8171e678b8fc056104` | s VERIFIED, 85 s |

  Logs: `logs/a7-upper-2026-11-29/planes/` (`proofs.log`, the ends of the drat-trim outputs, `solver-times.txt`). The
  single formula for K = 92 gave no answer in 500 s and was stopped.
- Producer B, K = 92 by cases: `ENC=encode_card_planes.py tools/a7_upper/run_cases.sh 92 CASES 2` with CASES the 343
  lines `i,j,k` (0 <= i, j, k <= 6). Each case: encode, `cadical` with a proof, `drat-trim`. Result
  (`planes/cases-92.log`, one line per case with the CNF's SHA-256, and `planes/summary.log`): 343 cases, 343
  UNSATISFIABLE with `s VERIFIED`; solver time 124 s in total, at most 1.2 s per case; proofs 255 MB in total, removed
  after the check.
- Producer C, K = 91: `ENC=encode_card_levels.py ARG4=2 tools/a7_upper/run_cases.sh 91 CASES 2` with the case lists
  `levels/cases-91-with-a-full-plane.txt` (511 lines) and `levels/cases-91-no-full-plane.txt` (343 lines, run with
  `TAG=sub`). Each case: encode, `cadical` with a proof, `drat-trim`. Results, one line per case with the CNF's SHA-256
  (`levels/cases-91-full.log`, `levels/cases-91-sub.log`, `levels/summary.log`): 511 + 343 cases, all UNSATISFIABLE
  with `s VERIFIED`. Solver time 630 s (at most 54.4 s per case) and 2229 s (at most 36.5 s); proofs
  876 MB and 2993 MB, removed after the check. The case with no full plane, as one formula, gave no answer in 200 s.
- Calibration of producer A on known values: n = 3: 16 points SATISFIABLE (model checked from the definition by
  `check_model.py`), 17 UNSATISFIABLE; n = 4: 28 SATISFIABLE (checked), 29 UNSATISFIABLE; n = 5: 40 SATISFIABLE (checked).
- Calibration of producer B: the same five runs with the same answers; and `control_n3.py` (`planes/control_n3.log`):
  brute force finds exactly 2 sets of 16 points with no three collinear in the 3 x 3 x 3 grid; the formula without a case
  has exactly these 2 models on the point variables, and with each of the 27 cases exactly those of the 2 sets in
  which the three named planes are full. The lemma's clauses are active only above 2 n^2 - n points, which known
  solutions reach only at n = 2 and n = 3.
- Calibration of producer C (`control_levels.py`, `levels/control_levels.log`): n = 3 with K = 16, 15, 14 against
  brute force (2, 90 and 3208 sets of at least K points), n = 4 with K = 28 against all 14 models of producer A:
  without a case the models on the point variables are exactly the reference sets; every set of exactly K points is a
  model of every case that is true of it; no case has a model outside the reference; and for the 24 sets of 15 points at
  n = 3 without a full plane in the first direction, the sub-case that names the true deficient lines holds. The
  clauses of (b) are active only when D = n, which among these controls is n = 3 with K = 15 (and n = 4 with K = 28,
  where every solution has full planes in all directions). Also: 16 SATISFIABLE and 17 UNSATISFIABLE at n = 3, 28 and
  29 at n = 4, 40 SATISFIABLE at n = 5 (models checked), and K = 95, 94 at n = 7 UNSATISFIABLE in 38 s and 96 s.
- Line counts from the definition, by the guide's encoders and by the agent's `recount.py` independently: 49 lines / 49
  triples (n = 3), 148 / 376 (n = 4), 625 / 1858 (n = 5), 4429 / 16427 (n = 7); the agent's `c5.cpp` prints 16427 as well.
- The agent's deliveries: each `MANIFEST.sha256` recomputed, equal; no file outside its result folder. Its programs were
  rebuilt here (`g++ -O3 -std=c++17`) and rerun:
  - first delivery: the same small controls (n = 3: 16 found, 17 exhausted; n = 4: 28 found, 29 exhausted), both supplied
    witnesses pass, and D = 0, 1, 2, 3 at n = 7 end in EXHAUSTED with the same numbers of cases and search nodes as in its
    `run.log`. Two controls added by the guide: at n = 2 (where a(2) = 8 = 2 n^2) the relaxation does find an assignment;
    and 132 is the seventh term of OEIS A000755.
  - second and third delivery: `c5 7 94 0 -1 1` ends with `leaves=768 ... directbad=768`; `c5 7 93 0 -1 1` with
    `leaves=146124 ... directbad=146124` (7 s); `c5 7 92 0 -1 0` with `cnodes=223443 forcedbad=132256 capbad=1958010
    leaves=158120 gnodes=3856020` (111 s): the same counters as in the agent's logs. Its script `run.sh` of the third
    delivery was run whole (without its two lines that read container limits): n = 4: 28 found and checked, 29 exhausted;
    n = 5: a 40-point set found and checked; `completion_test` passes for n = 4 and n = 5 (the table of collinear
    triples against a separately written test, 41664 and 317750 triples; 200 small completion problems each against
    plain enumeration). Logs: `logs/a7-upper-2026-11-29/agent-replay/`.
  - fourth delivery: its script `run.sh` was run whole (same two lines removed; `agent-replay/replay-c8.log`): witnesses
    found and checked for n = 3 (15 and 16 points) and n = 4 (28), exhausted for 17 and 29; its `test` passes (its
    planar lists against a second enumerator: 2 + 28, 11 + 204 and 132 + 15532 patterns for n = 3, 4, 7; 320 small
    problems each for n = 3 and n = 4 against plain enumeration, for the completion search and for the full search);
    the 35 cases at n = 7 end with `cnodes=26180 geom=769 cap=2869 arc=14163 leaves=0 gnodes=0 activations=13658
    near_splits=2620`, the counters of its report, in 21 s. Control added by the guide (`check_c8_cases.py`,
    `levels/check_c8_cases.log`): for n = 3 with K = 16 and 15 and for n = 4 with K = 28, every single case of the
    agent's program was decided from the list of all solutions (brute force; all models of producer A) and compared
    with the program's answer for that case alone: 24 of 24 agree (5 cases with a set, 19 without).

## Not covered

- Nothing below 91 points.
- For 93, 92 and 91 points both methods use the plane count (hand arguments, written out above); for 94 points and
  above producer A does not use it.
- For 91 points the agent's program also uses the symmetries of the grid to reduce the cases (a hand argument); the
  guide's 854 cases use no symmetry. The clauses of (b) were controlled on the 3 x 3 x 3 grid only.
- The proofs are DRAT proofs checked by drat-trim, a C program that is itself not formally verified. The step from the
  343 cases to K = 92, and from the 511 + 343 cases to K = 91, is the propositional argument given above, not a
  machine-checked proof.
- The 132 planar solutions were not compared one by one with an outside list, only their number with A000755.
- The agent's exact completion search (used for 92 points only) and its propagation (91 points) were tested on small
  problems, not proved by machine.
- The 15532 thirteen-point planar solutions were not compared with an outside list; the agent's two enumerators agree.

## Guide's independent check

The guide wrote producers A, B and C, so the independent check is the agent's work, and for 93, 92 and 91 points the
roles are symmetric: two programs by different authors, by different methods (CDCL with checked proofs; a search over planar
solutions with exact completion), sharing only the lemma. The guide read every line of the agent's programs (the
collinearity test is the exact cross-product test; the union of the chosen full planes is a subset of any solution of that
case; the pruning rules only discard branches that contain a collinear triple or cannot reach K points; the completion
search branches on include/exclude for every remaining point), rebuilt and reran them with the same counters, and ran the
agent's own test of its completion search. For 91 points the guide read `c8.cpp` and `test.cpp` line by line (the
index of a common line inside two perpendicular planes; the interval rule; the activation of a domain only when a plane
must hold at least 13 points; every branching rule a two-way or all-ways split; the reduction to 35 cases), reran the
delivery, and compared the program case by case with brute force on small grids. All methods give the same answer for
every claim.

## Verdict

complete for the claims of this section: a(7) <= 97 (Withers) and a(7) <= 90 (ours).
