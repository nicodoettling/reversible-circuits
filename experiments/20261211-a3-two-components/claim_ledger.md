# Claim ledger: the two-component conjecture

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Swap-000/111 is a fully dependent three-wire involution | proved | Full literal A_3 alphabet | proof.md section 2; eight-entry truth table | Exact Boolean dependencies; analytic audits | Use |
| An output of r arity-three gates has at most 2r+1 input dependencies | proved | No initialized wires; ordinary coordinate dependence | proof.md section 3 | Structural backward-cone argument | Use |
| A fully dependent gate path has a rigid ordered support sequence in every equal-length factorization | proved | Distinct path wires except specified overlaps; arbitrary competing A_3 gates and ambient wires | proof.md section 3 | Three correlated analytic audits; full pair enumeration on five and six wires | Use |
| Its complete k-gate factorization fiber is exactly 2^(k-1) NOT-gauge variants | proved | Same path hypotheses | proof.md exact fiber lemma | Support-intersection cancellation; eight complete finite fibers | Use |
| Cyclic-pattern identity words retain supports and full dependence after all b-window updates | proved | L=b+1; windows <=b; nonwrap circuit positions | proof.md section 4 | Boundary k=L-1 and period seams audited | Use |
| Each constructed communicating component has exactly 2^(m-1) words | proved | m is a positive multiple of M_b; b>=2 | proof.md section 4 | Free gauge action and pair reachability; one complete 2048-state component | Use; components are not isolated states |
| Spin is the only component invariant / exactly two components suffice | refuted | Every fixed b>=2; n>6b; stated common lengths | proof.md theorem | At least binom(n,2b+2)+1 positive components | Reject |
| Any uniform constant component bound holds at fixed b | refuted | Literal labeled words; n grows; m multiples of M_b | proof.md section 5 | Distinct invariant support unions | Reject |
| Counterexamples occur with m=O_b(n^2) and with m=Theta_b(N) | proved | b fixed; choose repeated-template lengths; N=2^n | proof.md section 1 | Round desired length up to a multiple of fixed M_b | Use; not every integer length claimed |
| n=13,b=2,m=288 has at least 1718 components | proved with finite exact inputs | Canonical Spin theorem; cycle order 12; earlier negative length 224 | results.json; prior proof and results fingerprints | Order and component counts recomputed; prior bound inspected | Use as concrete example |
| The whole five-wire pair component of (AB)^6 has 2048 states | proved by exhaustive finite enumeration | A,B stated explicitly; full <=3-wire alphabet | check.py; results.json | Every relevant pair endpoint exhaustively factored; BFS visits all neighbors | Finite certificate, not asymptotic inference |
| Polynomial-in-N length is established for arbitrary b=c log n | unresolved | Requires an order bound for the growing cyclic template | proof.md growing-window limitation | Fixed-b finiteness does not imply it | Do not extrapolate |
| The earlier no-isolated-states and Spin-invariance theorems remain true | proved, inherited | Their original hypotheses | Previous experiment proofs; new gauge components are consistent | No contradiction | Preserve |
| A bounded presentation alone proves fixed-length sector connectivity | refuted as an inference | Intermediate growth forbidden here | Explicit rigid components; proof.md boundary discussion | Local full fibers are accounted for | Require a different move model for such a route |

Analytic reviews are correlated and tools were unavailable to workers. The
coordinator reconstructed the proof and ran every recorded exact check.
No positive no-growth proof was obtained or discarded. The presentation
route supplied no theorem applicable to this fixed-length conjecture.
