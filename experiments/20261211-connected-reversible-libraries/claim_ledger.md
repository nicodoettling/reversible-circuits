# Claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| All <=3-wire reversible gates generate A_(2^n) for n>=4 | proved using named source | No ancillas; contains NCT; literal full-permutation equality | proof.md section 1; Shende et al., Theorem 12 | Source statement and even spectator multiplicity checked | Meets generation requirement |
| Every three-bit gate uses at most eight NCT gates | proved by complete finite enumeration | Ordinary 12-generator three-bit NCT library | check.py; results.json | BFS visits all 40320 permutations; full shortest-distance histogram retained | Constant cost, not uniform-law transfer |
| Full three-wire pair heat bath has no isolated states | proved | Include I; n>=1,m>=2; gates may be noninvolutions | proof.md section 2 | Two separate correlated analytic audits; exhaustive checks on NCT+I pair subsets n=3,4,5 | Removes earlier frozen-state obstruction |
| The enriched universal graph is connected or has O(1) components at growing lengths | unresolved | Fixed-length contiguous O(1)/O(log n) updates; m=poly(N) allowed | No such proof here | Explicitly distinguished from absence of isolated vertices | First target: idle creation or constant-core reduction |
| Any inverse-closed alphabet containing I has connected identity fibers for m<=2b | proved | Windows through b, b>=2 | proof.md section 3 | Half-word inverse replacement followed by exact cancellation and idle transport | Short-length result only |
| Bounded nonincreasing complete reductions imply fixed-length connectivity | conditional implication proved | Need the stated reduction theorem; pad shorter right sides inside existing slots | proof.md section 4 | Length and product accounting | Universal premise missing |
| Common-control Fredkin gates have connected identity fibers | proved | One fixed common control; all data-wire swap pairs | proof.md section 5; prior vertex-sweep proof | Faithful S_(n-1) identification; exact all-input three-NCT decomposition | Restricted benchmark only |
| NOT_1 plus adjacent SWAPs have connected identity fibers with b=4 | proved using named source | Coxeter B_n generators; even m | proof.md section 5; Reading, Theorem 10-4.1 | Algebra worker plus coordinator; square storage preserves length | Restricted benchmark only |
| Either restricted benchmark meets full A_(2^n) target | refuted | Same physical n wires and full bit-string domain | Generated groups S_(n-1), B_n | Group orders and explicit actions | Do not present as satisfying user clarification |
| A polynomial simulation or complete presentation transfers fixed-length connectivity | refuted as an inference | Literal target law and physical window constraint must be respected | Earlier frozen example; proof.md section 4 | Length increase and image-weight issues identified | Require an actual no-growth theorem |

All new analytic audits are correlated internal reviews. Workers did not
execute tools; coordinator transcribed their reports and ran the exact checks.
No external theorem of universal local connectivity is claimed, and no
general impossibility for the enlarged alphabet is claimed.
