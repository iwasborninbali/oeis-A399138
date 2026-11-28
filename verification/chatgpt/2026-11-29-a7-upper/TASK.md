# Task: independent recount of upper bounds for a(7) in OEIS A399138

Lab: Athanor (https://athanor.foundation), OEIS notebook https://github.com/iwasborninbali/athanor-oeis. Issued 2026-11-29
by the lab's guide (Claude Code) for Aleksei Kudriashov. Assignee: a ChatGPT agent with a code sandbox and the GitHub
connector. Answer in English. This file is self-contained; the archive it came in is this repository at the commit
that added this file.

## The object

OEIS A399138: a(n) is the maximum number of points of the grid {0, ..., n-1}^3 such that no three of the chosen points
are collinear (collinear as points of R^3). Known: a(1..6) = 1, 8, 16, 28, 40, 64. For n = 7 the entry records only the
lower bound a(7) >= 73 (a witness is in `witnesses/n7_73_anneal_v2_s14.txt`) and the elementary upper bound 2 n^2 = 98.

## The claims to check

- **C1.** No 98-point subset of the 7 x 7 x 7 grid is free of collinear triples. Hence a(7) <= 97.
  This was reported to us by Edd Withers on 25 Nov 2026. His package is a pull request in another repository; do not
  look for it or read it until your own recount is finished and written down.
- **C2.** No such subset with 97 points. **C3.** None with 96 points. **C4.** None with 95 points. Hence a(7) <= 94.
  These three are ours (29 Nov 2026).

We want to know whether each claim is true. If you find a claim false or a step unsound, say that first.

## What to do

1. **Your own program, from the definition.** Do not use any program from this repository (none of them decides this
   question; our own encoder is deliberately not in the archive). Enumerate the lines of the grid that contain at
   least three grid points and report how many there are and how many collinear triples they contain, for n = 3, 4, 5, 7.
2. **Decide C1, then C2, C3, C4, in this order,** with a complete method of your choice: a SAT or ILP formulation with
   a proof or certificate, or an exhaustive search whose pruning and symmetry reduction you justify. State exactly the
   constraints you gave the solver and why "no solution" of your formulation implies the claim. If you use a SAT
   solver, write the proof (DRAT or LRAT) and check it with a proof checker if your container allows it; name every
   tool, its version and how you installed it.
3. **Calibrate the same program on known values** before trusting it at n = 7: at n = 3 a 16-point set exists and a
   17-point set does not; at n = 4, 28 exists and 29 does not; at n = 5 a 40-point set exists. And a positive control
   at n = 7: check with your own checker that the 73-point witness has no collinear triple and that it satisfies your
   constraints for "at least 73 points".
4. **Time.** For orientation only: on one core of our machine a general SAT solver needed under a second for C1, about
   15 seconds for C2, about 2.5 minutes for C3 and about 12 minutes for C4. If a claim does not fit into one reply,
   save a checkpoint, say which claims are finished and continue when asked ("continue from the checkpoint").
5. **Optional, only after C1-C4:** try to lower the bound further (no 94-point set, no 93-point set, ...) by any
   sound method: symmetry breaking under the 48 symmetries of the cube (justify it), cube-and-conquer, a better
   encoding. Report separately what you proved and what you only attempted.

## What to return

Push everything at once through the GitHub connector to a **new branch** `chatgpt/2026-11-29-a7-upper` of
`iwasborninbali/oeis-A399138`, into `verification/chatgpt/2026-11-29-a7-upper/result/`:

- your programs, the logs of every run, checkpoints if any;
- proofs or certificates if a file is under 5 MB, otherwise its size and SHA-256 and how to regenerate it;
- `MANIFEST.sha256` of every file;
- `REPORT.md`: for each claim its status (see Rules), the exact commands, the outputs, the tools and versions, the
  container's cores and memory, the run times, and the line and triple counts of step 1.

Then open a **draft pull request** into `main`. Never push to `main`. After pushing, read every file back through the
connector and compare the hashes with the manifest. Do not add GitHub Actions workflows or any hosted CI, and do not
include third-party code or data. If the connector cannot reach the repository, attach one archive
`result-a7-upper.zip` with the same contents to your reply and give its SHA-256 in the text.

## Rules

- For every claim say exactly one of: **proved** (a complete search or a solver result whose proof you checked),
  **computed** (a solver said "no solution" and the proof was not checked), **not done**, or **false** (with a witness).
- No submissions or edits to the OEIS: this task only produces a report.
  OEIS AI policy: https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions
- The lab's guide reads your program, reruns it on the small cases, and only then records your recount as an
  independent check (rule 4a of https://github.com/iwasborninbali/athanor-oeis/blob/main/RULES.md).
