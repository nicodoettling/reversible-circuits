# Coordinator claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Bounded any-history search is equivalent to inversion of a specified sampler map | Proved | Supported finite-choice ranks, tagged negligible abort, exact hard-budget noise | formalization.md; sampler-encoding-results.json | Theory audit and root rank/tape component checks | Keep formalization; hardness separate |
| Full compact generator is exact in completed draws | Proved implementation identity; finite validation | Declared alphabet/K; ideal uniform draws | routing/core.py; root audit-results.json | Scalar enumeration of six small models and334 fibers | Keep exact target; Python seeds only experimental |
| All40 distinct clean main instances n4..8 yielded accepted certificates | Empirical, exactly checked per instance | Named seeds, adaptive budgets and full-table implementation | routing JSONL; root-n8.jsonl | Root scalar replay of every successful record | Reject finite hardness claims; preserve failed budgets |
| All32 distinct noisy main instances n4/n5 yielded accepted certificates | Empirical, exactly checked per instance | Exactlyt marks, at most3-fault endpoint search, fixed/adaptive routing budgets | noise JSONL and summary.json | Root scalar replay plus distance check | Retain17 nonoriginal accepted endpoints |
| Pair-only NCT process preserves a tractable cancellation class | Proved | Positive-control NCT alphabet; only exact length2 updates | theory/proof.md | Coordinator ANF and confluence reconstruction; root finite components | Use scoped asymptotic refutation |
| Pair-only any-history search has <=h² pair-only certificates | Proved | Palindrome source; T>=h² | Corrected label-changing pair refresh proof; check_pair_variant.py |2624 reachable finite states independently checked | Refute pair-only variant |
| Full K preserves that same class | Refuted | Includes positive-probability length3 updates | Opposed-CNOT braid example | Exact bit-level checks and direct algebra | Do not transfer pair-only theorem |
| Nearest freely cancelling repair is polynomial and gives bounded witness | Proved | Involutive alphabet; T>=h² | noise/proofs.md; theory/proof.md; exact checks | Independent DP derivation and brute checks | Use any-witness decoder |
| Noise sufficiently near half makes inversion easy | Proved | Exact conditions q,b,t,T in noise theorem | noise/proofs.md Sections1-3 | Coordinator plus theory derivation | Exclude constant and growing near-half slack |
| Frozen full-K clean or low-noise candidate asymptotically broken | Unresolved | Would require a polynomial-in-n successful algorithm | Finite attacks only; no success theorem | Full-table and growing-noise limitations explicit | No asymptotic refutation or security recommendation |
| Previous encoder attack pass validates this assumption | Unsupported | Different public object and relation | Prior scope audit and this exact definition | No reduction supplied | Reject transfer |

The audit lasted1201 seconds of wall time across analytic work, implementation,
computation and verification. It did not certify security and did not run
twenty minutes of continuous CPU time. All worker findings, including negative
controls, errors, incomplete methods and distinctions between variants, remain
available in their owned reports.
