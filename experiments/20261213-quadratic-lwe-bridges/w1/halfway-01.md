# W1 role halfway, independent phase complete

13 Dec 2026 UTC 20:48. This is the role handoff from independent work to nonauthor review, before the campaign midpoint. The coordinator retains allocation control. Session 01a2711a-1440-7223-a331-8aba61c3844d, base 4b5cb79bf83783255d84557a24dc89490fa559d1. No workers launched, no Git writes, no external assumptions.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| L1, all-turn law | proved by author, provisional | C1 at L=rp | [G,C,W,Z](proof-law-01.md) | direct literal data DP in J002,J003 by author, nonauthor pending | keep |
| L1, strict sampler | proved by author, provisional | fresh fair bits, quadratic lengths for negligible TV | [S](proof-law-01.md), [code](c1_law_v1.py) | J002,J003, nonauthor pending | retain finite cap caveat |
| E1, exact sampler | proved by author, provisional | same bits, expected time only | [E](proof-law-01.md), [code](c1_exact_v1.py) | J002,J003, nonauthor pending | optional control |
| V1, projections | proved by author, provisional | every residue has an unused slot | [V](proof-law-01.md) | nonauthor pending | use at midpoint |
| V1, concatenation | refuted as general sampler | r≥2, polynomial L | [R](proof-law-01.md), [evidence](evidence-01.md) | J003, nonauthor pending | reject this route |
| Security or resource gap from the above alone | unresolved | separate coordinator proofs needed | no claim | none | do not infer |

Primary source, code and result bindings are in [inputs](inputs-01.txt), [proof](proof-law-01.md), [evidence](evidence-01.md), and the coordinator's job ledger. Any changed statement or code version reopens dependent claims. Limited default cap k produced fixed fallback at both small production examples on both seeds. The adjustable cap, valid constrained tapes and exact expected-time variants gave nontrivial identities.

## New assignment

Exact message from the coordinator, sent after J003 follows.

> J003 passed 20:43:14–43 UTC, base 4b5cb79bf83783255d84557a24dc89490fa559d1. Same wrapper --timeout 180 --memory-gib 2 -- /usr/bin/python3 -B experiments/20261213-quadratic-lwe-bridges/w1/check_two_v1.py results-two-01.json. SHA 8e49dfade6d2cd761227c20f164f111177db3acf6f20000fb8edd9a39df8e519. Once work is complete, review F2Q primary freeze, proof and code in w2 including attacks, state counterexamples and exact quantified outcomes. Bind hashes, disclose correlated exposure, preserve complete report and prompts. Do not edit w2.

Scope is informed, same-lineage review. I previously read Dec 12 F2 and its reviews under the pins above, the Dec 13 mission and W2's current primary statement. No new blind claim. Next read W2's exact proof and code, reconstruct the full information and conditioning arguments, seek fresh counterexamples and preserve an independent report here.
