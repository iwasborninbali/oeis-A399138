# Independent recount of a(7), OEIS A399138

Base: ae9138c7bc54a3a89855f4e3f45db94a7dff32ac. The only repository inputs used were TASK.md, the definition in README.md, and the two positive-control coordinate files. No repository program, original encoder, or Withers package was used or inspected. No SAT solver, external proof checker, symmetry assumption, or floating-point arithmetic is used in the proof.

## Results

| Claim | Target K | Status | Full-layer selections | Search nodes | Wall seconds |
|---|---:|---|---:|---:|---:|
| C1 | 98 | proved | 1 | 1 | 0.15 |
| C2 | 97 | proved | 343 | 343 | 0.15 |
| C3 | 96 | proved | 9261 | 9261 | 0.24 |
| C4 | 95 | proved | 42875 | 43099 | 0.44 |

Each run returned EXHAUSTED; the 73-point control passed. Consequently 73 <= a(7) <= 94. No optional lower upper bound was attempted.

## Line counts

| n | Maximal lines with >=3 grid points | Unordered collinear triples | Length histogram (length: count) |
|---|---:|---:|---|
| 3 | 49 | 49 | 3:49 |
| 4 | 148 | 376 | 3:72,4:76 |
| 5 | 625 | 1858 | 3:432,4:84,5:109 |
| 7 | 4429 | 16427 | 3:3264,4:732,5:132,6:108,7:193 |

recount.py enumerates all unordered grid-point pairs. Divide their difference by the gcd of its coordinates, then extend backwards to the first in-grid point and forwards until leaving the grid. Lexicographic pair order fixes the sign. Primitive steps enumerate every integer point on that line; the first point and direction uniquely identify the maximal grid line. Each unordered collinear triple belongs to exactly one line, so sum binomial(length,3). The checker also independently tests each chosen triple by the three 2-by-2 minors of its difference vectors, bounds, distinctness, count, and every maximal line's occupancy.

## Proof of upper bounds: exhaustive full-plane relaxation

Let S be a valid subset of [0,n-1]^3 of size >= 2*n*n-d. In every axis-parallel plane each of its n parallel rows has at most two points; hence every plane has at most 2*n points. For each of the three coordinate directions the n plane deficits (2*n minus occupancy) are nonnegative integers with total <= d. At most d planes in that direction are nonfull. Thus at least n-d planes in each direction contain exactly 2*n points. Select any n-d of those full planes for each direction. All such selections are covered by the three nested loops over bit masks with popcount n-d, with no symmetry reduction. For n=7, d=0,1,2,3 these give binomial(7,d)^3 cases.

A full plane must be a planar no-three-collinear configuration of exactly 2*n points. Each row then has exactly two. planar.cpp exhaustively builds the patterns in row order, using an integer bit mask for planar coordinates. For a selected pair a,b, ban[a][b] is precisely the set of third distinct planar points with zero determinant. In rec the invariant is that chosen is triple-free and blocked is the union of all pair bans for chosen. An added point must not be blocked. For two additions, the second is also checked against every pair of the first addition and an old point; future blocked includes all newly formed pair bans. This is necessary and sufficient for preservation of triple-freeness. All row choices of size zero, one or two allowed by the deficit are considered exactly once; in the full-plane run D=0 excludes the first two alternatives. The generator visits 53,246 nodes and yields 132 full patterns at n=7. No patterns are quotiented by reflections or rotations.

For a fixed selection of full planes, assign one of the 132 patterns to each chosen plane. Every two perpendicular selected planes intersect in a grid line; both must prescribe identical membership at every point of that line (rowmask). The two pattern axes are the remaining global coordinate axes in increasing order. prepare precomputes the exact relation of equality of those line masks. Parallel planes have no compatibility constraint. This deliberately RELAXES the cube problem: other triples and the partially filled planes are ignored. Any valid cube induces a solution of this relaxation. A solution of the relaxation need not give a cube, but infeasibility proves the desired upper bound.

Each selected plane starts with all patterns in its domain. In dfs, for each directed perpendicular pair i,j, form the union of patterns at j compatible with at least one currently permitted pattern at i; intersect with j's domain. This deletes no member of a globally compatible assignment. Repeat to a fixed point or until a domain empties. Empty means the current branch is impossible. If all domains are singleton and nonempty at the fixed point, return true (compatible assignment). Otherwise choose a domain of minimum size >1 and enumerate every remaining pattern in it, recursively fixing it. The domains shrink, so this is finite and exhaustive. Every selection returned false. C1-C3 fail by propagation alone in every case; C4 required some branching. The table gives the complete number of cases and visited dfs nodes. The code and deterministic replay log are the exhaustive-search certificate; no DRAT/LRAT is applicable. No external solver result is relied upon.

If a set had more than K points it would have a valid K-subset; the full-plane argument in fact already covers size >= K. This proves each claim independently at its own threshold.

## Calibration and reproducibility

From this result directory in a checkout of the base repository with these files added, run `bash run.sh > replay.log 2>&1`. The script lists exact commands and runs all small controls before the four n=7 claims, in order. `run.log` is the recorded calibrated replay, with elapsed/user/system times. Compilation uses g++ -O3 -std=c++17; no dependencies beyond the standard library and Python standard library. The shared planar generator is compiled into both the exact small-grid search and the full-plane relaxation. The exact small-grid search enumerates all nonnegative plane-deficit profiles totaling 2*n*n-K and all corresponding planar patterns, and blocks every third point collinear with any pair in distinct already assigned planes. A triple either lies within one plane or occupies three distinct planes; two points in one plane force the entire line into that plane. Thus the exact search rejects precisely invalid choices, and enumerates all size-K cubes (larger sets have K-subsets). Reordering layers by domain size is just search order. The full-plane relaxation itself is not a decision procedure for the small negative controls; it was deliberately strengthened to the exact layer assembly for them.

| n | K | Result | Exact profiles visited | Exact search nodes |
|---|---:|---|---:|---:|
| 3 | 16 | SAT, generated witness, verified | 3 | 71 |
| 3 | 17 | EXHAUSTED | 3 | 21 |
| 4 | 28 | SAT, generated witness, verified | 12 | 14506 |
| 4 | 29 | EXHAUSTED | 20 | 15300 |
| 5 | 40 | supplied witness verified | - | - |
| 7 | 73 | supplied witness verified | - | - |

The n=5 and n=7 controls were not rediscovered: their coordinates came from the base archive and were checked against the exact definition and all maximal-line constraints, including the cardinality threshold. The generated n=3 and n=4 witnesses are included. The n=7 positive control checked 62,196 triples, zero collinear, max occupancy 2. Preliminary development runs preceded calibration; after calibration the final code replayed C1 through C4 in order. Development outputs are recorded in exploration.log; only the calibrated replay is used for the status table.

Environment: Python 3.13.5, g++ Debian 14.2.0-19 (14.2.0), GNU time and Bash preinstalled, no successful installation of any dependency. nproc=5 visible logical processors, cgroup cpu.max=400000 100000 (4 CPU quota), memory.max=4294967296 bytes (4 GiB). Search single-threaded. A preliminary pip attempt to install python-sat failed (no available distribution); it was abandoned in favor of exhaustive combinatorics. No third-party source or data is included. No checkpoint is necessary; all four searches completed. No OEIS submission or change is made.

MANIFEST.sha256 covers every payload file except itself (a file cannot in general include its own cryptographic digest). The manifest itself is checked separately on readback. The proof can be regenerated by the exact commands in run.sh; no binary artifact is needed.
