# Prior art

Aleksei Kudriashov created the entry on 19 Aug 2026 with a(1)..a(6). Eric W. Weisstein updated the n=7 and n=8 lower bounds on 27 Oct 2026; Pontus von Brömssen contributed the connected-set observation. A. Por and D. R. Wood, *No-Three-in-Line-in-3D*, Algorithmica 47 (2007), 481–488, are credited for the asymptotic lower bound. Our work includes the tabulated witnesses, the queued n=9..11 bounds and correction of our false layer-profile comment. The paper `docs/paper.tex` is archived at Zenodo 10.5281/zenodo.22019279. These papers were not independently read in full for this record.

On 13 Nov 2026 WITA the live entry was read with `curl -s "https://oeis.org/search?q=id:A399138&fmt=text"`; response SHA-256 `ca0620373038ee66d057e36ab757950bcc34f56b4125f2f9ea9ad781e2b50761`.

OEIS term, shifted-term and keyword searches were not completed; no broad recent-literature or archive search was performed. This record is limited to the README and live entry and is not an exhaustive priority search; repeat the missing searches before submission.

## Upper bound for a(7) (recorded 29 Nov 2026)

- The entry (read on 28 Nov 2026 UTC, revision #43 of 18 Nov 2026) gives only the elementary bound a(n) <= 2 n^2, that is
  98 for n = 7, and the lower bound a(7) >= 73.
- **Edd Withers** obtained a(7) <= 97 (no 98-point set) with AI assistance: pull request
  https://github.com/elder-plinius/V3R1T4S/pull/1207, opened 20 Nov 2026 (a CNF of 343 variables and 17456 clauses with a
  DRAT proof). He wrote to Aleksei Kudriashov on 25 Nov 2026. This is, as far as we know, the first bound below 98, and it
  is his. We read his package and checked the claim with our own programs (see `CERTIFICATE.md`).
- Ours: no set of 97, 96, 95, 94, 93, 92 or 91 points, hence a(7) <= 90 (29 Nov 2026): by extending his counting idea with a
  size constraint and, from 94 points down, with the count of full and nearly full coordinate planes; and independently by a ChatGPT
  agent's exhaustive search over full coordinate planes.
- Searches on 29 Nov 2026: a web search for "no-three-in-line three-dimensional 7x7x7 grid upper bound a(7) A399138"
  returned the entry's own sources only (MathWorld's page, arXiv:2609.25133, Por and Wood 2007); none states a bound for
  n = 7 below 2 n^2. Withers's package records its own search of 20 Nov 2026 (OEIS, arXiv, MathWorld, two web engines)
  with the same outcome. Not searched by us: MathSciNet, zbMATH, conference proceedings.
