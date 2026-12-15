# Claim ledger

Date: 2026-12-13. “Proved” denotes the written argument and scoped internal
audit, not external or formal certification.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Exact heat bath is reversible for uniform identity words | proved | Finite fixed alphabet; exact conditional draws | proof.md, Model | Symmetric edge probabilities | Retain |
| NCT/Toffoli short disjoint-path fibers are exactly shuffles | proved | Positive ordinary single-target gates; selectors/data disjoint; no closed path | proof.md §1 | Two analytic role reviews; complete NCT fibers of size 2,3,6 | Use |
| At m=qdr_d, at least (qd)! Toffoli/NCT components | proved | d>b, q=floor(n/(d+1)); fixed length, contiguous nonwrapping windows | proof.md §1 | Coordinator reconstruction; second analytic module audit | Promote scoped lower bound |
| Total count is exp(Theta_b(n log n)) at explicit linear lengths | proved | d=b+1 fixed; n grows; foregoing lower bound | proof.md §1 | Alphabet-size upper bound O(n^3)^m | Answer compact question |
| Explicit shuffle component size m!/(L_d!)^q | proved | Pair moves or their embedding in larger windows | proof.md §1 | Projection identifies module; adjacent commutations | Retain exact family count |
| At compact m=O(n log²n), superpolynomially many isolated states | proved | d=floor(log_2 n)>b; common fixed selector | proof.md §1 | GL order bound and literal-target injectivity | Retain distinct strengthening |
| n=7,b=5,m=126 has >=720 isolated words | proved | NCT/Toffoli, optionally I | proof.md; results.json | All 720 product orders; full controlled fibers through three, analytic proof through five | Use finite example |
| A_a(n) has >=binom(n,(a-1)(b+1))+1 components at template multiples | proved | Fixed a>=3,b>=2; n at least active support; I included | proof.md §2 | A3 second review; general-arity review; arity 3..6 cone checks | Use scoped lower bound |
| Each constructed A_a component has 2^(m-1) words | proved | Linear boundary; pair/gauge moves available | proof.md §2 | Complete 2048-state A3 component; analytic gauge classification | Retain |
| Same rigidity proof works for a=2 | refuted | Proposed 0^a/1^a gate | roles/general_gates/report.md | Gate is complemented SWAP | Do not generalize |
| Full-group alphabet has exactly one component | proved | Every group element including I is a primitive; pair moves | proof.md §3 | 216 full S3 identity words normalized; analytic argument for all G | Separate model |
| Arbitrary compact all-wire library has a universal component count | unresolved | Library unspecified | proof.md §3 | Monoid/group distinction | Do not claim |
| New bounds hold at every individual sufficiently large length | unresolved | Would need additional length argument | proof.md boundaries | Padding may enable new moves | Do not infer |
| Broad fixed-length connectivity follows from complete rewrite rules | refuted as an inference | Source rules may change length and size | Feng--Li §III-A source check | AA=empty, two-to-one and growing rule 5 | Keep models distinct |

The initial A3 worker withheld judgment before receiving the proof because
overlapping-update closure was not yet supplied. That minority concern is
retained in its checkpoint and resolved by the full gauge argument, rather
than discarded. All workers lacked filesystem/execution tools; analytic
reviews are separate reconstructions of supplied text, not independently
executed experiments. The coordinator performed source inspection and tests.
