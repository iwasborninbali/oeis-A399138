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

Witnesses alone establish lower bounds, not exactness. The n=5 and n=6 upper bounds rest on stored SAT solver reports: DRAT traces for split cases are absent; encoding, symmetry and UNSAT results need independent proof. The full written upper-bound argument for n=3 and n=4 was not independently checked here. The claim about two full outer faces and the restricted optimum 39 were not separately replayed. The Guide check is pending.

## Guide's independent check

pending

## Verdict

partial — The evidence and replay leave the gaps above, and the Guide's independent check is pending.

---

# Certificate for the upper bound on a(7) (29 Nov 2026)

## Claim

- No 98-point subset of the 7 x 7 x 7 grid is free of collinear triples; hence a(7) <= 97. First obtained by Edd Withers
  (pull request https://github.com/elder-plinius/V3R1T4S/pull/1207, 20 Nov 2026; reported to us by e-mail on 25 Nov 2026).
- No such subset with 97, 96 or 95 points either; hence **a(7) <= 94**. Ours, 29 Nov 2026.

## Evidence

| What | Repository path | Author and date | Coverage | Result | Independence / shared code or data |
|---|---|---|---|---|---|
| Producer: SAT formulation with a size constraint, solved with a DRAT proof, proof checked | `tools/a7_upper/encode_card.py`, `run_k.sh`, `check_proofs.sh`; logs in `logs/a7-upper-2026-11-29/` | the lab's guide (Claude), 29 Nov 2026 | K = 98, 97, 96, 95 points at n = 7 | UNSATISFIABLE each (CaDiCaL 1.7.3); each proof `s VERIFIED` by drat-trim | Written from the definition; shares nothing with Withers's package or with the agent's program |
| The 98-point case in Withers's own formulation | `tools/a7_upper/encode_ceiling.py` | the lab's guide, 28 Nov 2026 | K = 98 | The guide's CNF and Withers's `ceiling98.cnf` are the same set of 17456 clauses; UNSATISFIABLE by CaDiCaL and by MiniSat; the guide's DRAT proof is accepted by drat-trim against Withers's file | Withers's package was read, none of its code was run |
| Independent check: exhaustive "full planes" search, no SAT solver | `verification/chatgpt/2026-11-29-a7-upper/result/` (`planar.cpp`, `fullplanes.cpp`, `small.cpp`, `recount.py`, `REPORT.md`, logs) | a ChatGPT agent, thread `verify-a399138-a7-upper`, 29 Nov 2026 (task: `verification/chatgpt/2026-11-29-a7-upper/TASK.md`) | The same four claims | EXHAUSTED for d = 0, 1, 2, 3 (1, 343, 9261, 42875 selections of planes) | Own program from the definition; the archive it received did not contain the guide's encoder; a different method |

Why the agent's search proves the claims: a coordinate plane of the cube holds at most 14 points (two per row), so a
set of 98 - d points has at least 7 - d planes with exactly 14 points in each of the three directions; such a plane is one
of the 132 fourteen-point solutions of the planar problem on the 7 x 7 grid; two perpendicular full planes must agree on
their common line. The search tries every choice of 7 - d planes per direction and every assignment of planar solutions,
and finds none compatible. This ignores all other constraints, so it can only err towards "possible": for d = 4 it does find
an assignment and decides nothing.

## Replay

Executed on 28-29 Nov 2026 (UTC 28 Nov) on the lab's server (6 cores, 12 GB, Ubuntu 24.04), one core per run.

- `python3 tools/a7_upper/encode_card.py 7 K runs/c_7_K.cnf` then `cadical runs/c_7_K.cnf runs/kK.drat` and
  `drat-trim runs/c_7_K.cnf runs/kK.drat` (`tools/a7_upper/check_proofs.sh 98 97 96 95`). drat-trim built with gcc from
  https://github.com/marijnheule/drat-trim at commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985 (not copied here).

| K | CNF SHA-256 | solver time | DRAT proof: bytes, SHA-256 | drat-trim |
|---|---|---|---|---|
| 98 | `461c32edf0e3d52d17d3955466d81779e034f524f845611fad30e3ed5ec8a28c` | 0.3 s | 633270, `48ee76a6e28e0df78f9113e8d26bd127d95ec41643fd0577df6b5461b63f7361` | s VERIFIED, 0.4 s |
| 97 | `5a8f046c823a26c14d16c9cd020535e4f3e22fa27e6ba0b2731823e4dc4c882a` | 17 s | 31451468, `8c8679df0f74baf5a248fb3ce81c6a9f326126cc39face0b0cae434d85ece7de` | s VERIFIED, 9 s |
| 96 | `a57c6598e26dabae0a72211051c6b65af4fa26e0af4919c88b779cf5d79fdc13` | 160 s | 150676071, `31cc08215e124008b09db22ca163516a0e112ad7a48253d23cb427d9b9a2fd0e` | s VERIFIED, 90 s |
| 95 | `c287d17b4572b85a821fb934d9151ab8b7f4578a239e66777b270f1e02cadd8c` | 729 s | 408616371, `3a31931088ed1bef49a10b9eea4c39fe0fdf19cc0b3dec8501942b1169917c02` | s VERIFIED, 778 s |

  The proofs are not in the repository (up to 409 MB); the commands above regenerate them. Logs:
  `logs/a7-upper-2026-11-29/` (`results.log`, `proofs.log`, the drat-trim outputs, the solver log for K = 95). The first
  lines of `proofs.log` say "no verdict" because the script's first reading missed a carriage return in drat-trim's output;
  the later lines and the drat-trim logs carry the verdicts.
- Calibration of the same encoder on known values: n = 3: 16 points SATISFIABLE (model checked from the definition by
  `check_model.py`), 17 UNSATISFIABLE; n = 4: 28 SATISFIABLE (checked), 29 UNSATISFIABLE; n = 5: 40 SATISFIABLE (checked).
- Line counts from the definition, by the guide's encoders and by the agent's `recount.py` independently: 49 lines / 49
  triples (n = 3), 148 / 376 (n = 4), 625 / 1858 (n = 5), 4429 / 16427 (n = 7).
- The agent's delivery: `MANIFEST.sha256` recomputed, equal. Its programs were rebuilt here (`g++ -O3 -std=c++17`) and
  rerun: the same small controls (n = 3: 16 found, 17 exhausted; n = 4: 28 found, 29 exhausted), both supplied
  witnesses pass, and d = 0, 1, 2, 3 at n = 7 end in EXHAUSTED with the same numbers of cases and search nodes as in its
  `run.log`. Two controls added by the guide: at n = 2 (where a(2) = 8 = 2 n^2) the relaxation does find an assignment;
  and 132 is the seventh term of OEIS A000755.

## Not covered

- Nothing below 94: the agent's method stops deciding at 94 points; SAT runs for 94 and 93 points were still running
  when this was written.
- The proofs are DRAT proofs checked by drat-trim, a C program that is itself not formally verified.
- The 132 planar solutions were not compared one by one with an outside list, only their number with A000755.

## Guide's independent check

The guide wrote the producer, so the independent check is the agent's recount. The guide read every line of the agent's
programs, found the argument sound (a relaxation: it can only fail to prove), rebuilt and reran them, and added the two
controls above. Both methods give the same answer for all four claims.

## Verdict

complete for the claims of this section: a(7) <= 97 (Withers) and a(7) <= 94 (ours).
