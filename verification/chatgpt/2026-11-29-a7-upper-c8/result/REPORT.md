# Independent C8 recount for OEIS A399138

Starting reference: 4e2120d78cb11b98775715429a25a407b9774a7c. Delivery parent: 906d95f7710744c3a66f1183edd82b40774f87ba (main advanced during the computation; only the changed filenames, not the contents of the new code or logs, were inspected). Follow-up to the reviewed C1-C7 results. The only reused algorithm/source is the reviewed planar generator `planar.cpp` (identical SHA-256 to the earlier delivery). The new `c8.cpp` is my own near-full-plane CSP and exact completion search. The lab's independent SAT formulation, run and proof were not consulted. The target is exactly K=91 points in {0,...,6}^3, with no three distinct collinear. Any larger valid set has a valid 91-subset.

**C8: proved.** All 35 canonical cases are exhausted, hence a(7) <= 90. Together with the already verified 73-point witness: 73 <= a(7) <= 90. C9 is not done. No witness of size 91 was found. There is no incomplete C8 case or running computation. The proof is complete exhaustive computation, not an unchecked solver result.

## Lemma 1: occupancy and deficit

An axis-parallel plane in the n-cube contains n disjoint parallel grid rows; each row can contain at most two chosen points. Hence plane occupancy <=2n. For K chosen points, the n deficits relative to 2n in any coordinate direction sum to d=2n^2-K. At least n-floor(d/2) planes have deficit <=1, because every other plane contributes >=2. If d<n, at least one plane is full. If d=n and no plane is full, all n deficits must equal one, so all planes in this direction have exactly 2n-1 points. These are the only parameter regimes supported by the main program (2n^2-n <= K <= 2n^2, 3<=n<=7). At n=7,K=91, d=7 and at least four planes in every direction have 13 or 14 points.

## Lemma 2: exhaustive canonical cases

For each axis independently, choose any one full plane if one exists, otherwise the no-full sentinel n. A reflection in that coordinate maps a full plane of index j to n-1-j, so the chosen anchor can be represented by min(j,n-1-j). Coordinate permutations sort the three representatives. Reflections and axis permutations are bijections of the cube preserving size and collinearity; no further symmetry is assumed. The resulting sorted triples are enumerated in lexicographic order. A valid set, if any, has a transformed representative in at least one such case. Cases need not be disjoint; overlap cannot invalidate exhaustion. An anchor imposes occupancy exactly 2n only on that plane, while the sentinel imposes occupancy exactly 2n-1 on ALL n planes of that axis. In C8 there are four anchor types (0,1,2,3) and one sentinel (7), giving binomial(7,3)=35 cases: 20 with three full anchors, 10 with two, four with one, and one with none. Equivalently, before reflections and coordinate permutations there are 8^3=512 anchor/sentinel choices. For d<n sentinel is omitted.

## Lemma 3: planar domains and compatibility

A planar pattern is a bit mask r*n+c. The reviewed generator visits each row exactly once, enumerating every 0-, 1-, or 2-point choice allowed by the running deficit. With deficit limit one, only one or two points per row occur. For each pair of planar points the ban table contains precisely all distinct third points whose 2-by-2 determinant vanishes. Existing bans exclude any new point collinear with an old pair; the second added point also checks the pairs involving the first and each old point. The generator updates bans for all newly formed pairs, so induction gives every valid pattern exactly once. Pattern counts are 132 and 15532 for deficit 0 and 1 at n=7. `test.cpp` independently enumerates every row choice using direct determinants against the previously chosen points (no shared ban table or recursion), and compares the *sets* of masks, including absence of duplicates. It agrees at n=3,4,7.

Each search state has required points S, excluded points E, per-plane integer occupancy intervals [lo,hi], and a domain of feasible near-full patterns whenever the plane is required to have at least 2n-1 points. All valid completions must contain S, avoid E, satisfy the intervals, and restrict to a domain member on each active plane. New domains contain all patterns with the required occupancy; subsequent filtering enforces intervals and membership of S and E. Every pair of perpendicular active planes intersects in a grid line. A candidate pattern can survive only if its occupied-line mask occurs in some candidate in the other plane's domain. A line has at most two points, so at n=7 there are only 29 possible masks. `Pattern.line` encodes these masks in a common numeric order; local axes are the remaining global coordinate axes in increasing order, `crossidx` selects the line with the other plane's coordinate fixed, and bits run along the common free global axis in increasing order. `sup` is the union of supported line masks. Filtering by supports is necessary for any valid cube. The intersection of all remaining patterns forces points into S; points on a plane absent from every remaining pattern enter E. These operations only impose necessary conditions; stale supports during a pass can only delay pruning, and passes repeat to a fixed point. An empty active domain rejects the branch. An inactive plane has an empty vector, but a filtered active domain becoming empty returns false immediately rather than being reactivated.

## Lemma 4: geometry and interval propagation

`prepare8` enumerates all unordered triples of distinct grid points by the three exact integer cross-product minors. For each collinear triple it records all six ordered-pair third-point entries. `bans8` unions these third-point sets for every pair of required points. If S already contains a third point, no valid extension exists; otherwise every such third point enters E. S and E intersecting is also impossible. The remaining candidate set A=G minus (S union E) contains every undecided point of any valid completion.

`bounds` first checks |S|+|A|>=K. For each axis direction its lines partition the cube; a line with s required and a available points can contribute at most s+min(2-s,a), and s>2 is impossible. A directional sum below K rejects. For each plane i, its upper occupancy is at most the number of unexcluded points, and at most the sum of min(2, number of unexcluded points) over either of its two parallel-row partitions. Thus taking the minimum with its prior hi is safe. Its lower occupancy is max(prior lo, number of required points). If lower exceeds upper, reject. Call these updated bounds L_i and H_i. The planes in each axis partition the cube. Therefore sum L_i <= K <= sum H_i, and for each plane i:

    L_i' = max(L_i, K - sum_{j != i} H_j)
    H_i' = min(H_i, K - sum_{j != i} L_j).

These inequalities follow by isolating the i-th term in the exact cardinality equation. Updating them simultaneously using old valid bounds is safe. All bounds are monotonically tightened; S and E only grow; active domains only shrink after activation. Hence propagation terminates. A newly inferred lo>=2n-1 activates a complete near-full domain. If some constraints are weaker than the exact cube (e.g. no geometric triples enforced for unassigned points), this cannot create false negatives. The search uses exact cardinality K, not an at-least inequality.

## Lemma 5: exhaustive branching and completion

After propagation, if |S|=K, S itself is triple-free by the geometric check and is a witness. Otherwise choose a nonsingleton active domain of smallest cardinality. If its size is <=8, enumerate every remaining pattern, fixing the domain to that singleton. Otherwise choose a planar cell whose membership splits the domain most evenly and branch on inclusion/exclusion of the corresponding cube point. Distinct patterns differ at some cell, so both domain subsets are proper. These choices cover every valid completion; heuristic tie-breaking has no effect on completeness.

If all active domains are singleton and more than 45 points remain undecided, the program may choose an axis with fewer than the guaranteed number of planes already constrained to be near-full. Choose an as-yet unconstrained plane with hi>=2n-1 and split into occupancy >=2n-1 (activate a domain) or <=2n-2 (tighten hi). These branches cover all integer occupancies. If no such choice is made, exact point completion is invoked instead. The threshold 45 is only a heuristic. There is no rejection based on the near-full count alone beyond the sound cardinality bounds. All branches strictly reduce a finite set of possibilities (domain sizes, undecided points, or occupancy intervals).

`finish8` is invoked only after all active patterns are fixed. Their full membership and nonmembership have already been imposed on S and E. The entry invariant is S triple-free and E containing every third point banned by pairs of S. It checks the same admissible occupancy bounds (including all selected low/near/full intervals) at every recursion. If |S|=K, bounds also enforce every plane interval, so this is a valid witness. Otherwise choose an undecided p, branch on including p and excluding it. Inclusion adds every third point of pairs (p,q) with q in S to E; the old bans stay in E. Since p was undecided, it cannot form a triple with an old pair, so the enlarged S is triple-free. Exclusion merely adds p to E. Every valid completion belongs to exactly one branch and the number of undecided points strictly decreases. This is a finite exact decision procedure, even if some new near-full domains are not activated in completion: triple-freeness and the occupancy intervals already enforce the required property. In fact C8 never reaches this routine; both small negative controls and independent residual tests exercise it.

## Runs and calibration

| n | K | Result |
|---|---:|---|
| 3 | 15 | SAT, witness checked |
| 3 | 16 | SAT, witness checked |
| 3 | 17 | EXHAUSTED (4 cases) |
| 4 | 28 | SAT, witness checked |
| 4 | 29 | EXHAUSTED (4 cases) |

The individual classified controls at n=3,K=15 have SAT cases 0,2,5 and exhausted cases 1,3,4,6,7,8,9, including all no-full branches. Case 2 and case 5 are positives involving a no-full axis. The n=4,K=28 classified development replay also tested all ten cases, with SAT at case 0 only. `check_witness.py` independently checks coordinates, distinctness, count and every triple with a cross product. `test.cpp` tests 320 residual instances each for `finish8` and `search8` at each of n=3,4, against exhaustive subset enumeration with independent geometric and interval checks, including validation of actual emitted witnesses: 281 yes/39 no at n=3, 285 yes/35 no at n=4. In all, 640 comparisons per routine (1280 decisions) passed. This does not substitute for the exhaustion proof above.

| No-full axes | Cases | cnodes | geom | cap | arc | activations | near_splits |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 20 | 13604 | 146 | 2490 | 6002 | 13428 | 2620 |
| 1 | 10 | 4715 | 623 | 374 | 2580 | 149 | 0 |
| 2 | 4 | 1326 | 0 | 4 | 827 | 60 | 0 |
| 3 | 1 | 6535 | 0 | 1 | 4754 | 21 | 0 |
| Total | 35 | 26180 | 769 | 2869 | 14163 | 13658 | 2620 |

All rows have leaves=0 and gnodes=0. Initial runs exhausted individual cases in four workers; the all-no-full case took 13.23 wall s. `development.log` retains those outputs and small-grid development logs. `run.log` is the clean calibrated sequential replay with cumulative counters: all 35 C8 cases exhausted in 15.06 wall seconds (14.96 user, 0.07 system). The branch counters count search visits/rejections/activations, not disjoint configurations. The complete result is 35/35 canonical cases, not a statistical estimate.

## Reproduction and resumability

Run `sha256sum -c MANIFEST.sha256`, then `bash run.sh`. Exact C8-only command: `g++ -O3 -std=c++17 -Wall -Wextra c8.cpp -o c8; /usr/bin/time -p ./c8 7 91 0 -1`. Each `DONE i` certifies that the half-open outer interval [i,i+1) was exhausted; `EXHAUSTED range=0:35` is the full run. To resume any interrupted run, start at the first uncompleted case with `./c8 7 91 BEGIN END` (END=-1 means through 35; END otherwise exclusive). Or `BEGIN_CASE=BEGIN END_CASE=END bash run.sh` rebuilds and calibrates first. A partially searched case must be rerun in full; no interior recursion checkpoint is claimed. Exit 0 means exhausted, 2 means witness found, 3 means invalid invocation. The complete case ledger is in the logs; no checkpoint is needed now.

Environment: g++ Debian 14.2.0-19 (14.2.0), C++17, Python 3.13.5, preinstalled GNU time (reports version UNKNOWN), Bash, five visible logical CPUs with cgroup quota four (400000/100000) and 4 GiB memory limit (4294967296 bytes). Each search process is single-threaded. No installs, no third-party code or data, no hosted CI, no OEIS edits. MANIFEST.sha256 covers each payload file except itself; the manifest is separately hashed for readback. The lab's prescribed source review and replay remain required before recording the result as an independent check.
