# Claim ledger

Single-coordinator audit, 2026-12-06. Separate implementations/checks below are
not independent human review. Full statements and qualifications: proof.md.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| The public-program any-witness game has a polynomial verifier | proved | Polynomial source witness, total efficient updates and bounded local faults | proof.md Section 1 | Literal replay in check.py/audit.py | Keep formalization |
| Every fixed fault count admits polynomial recovery | proved | Invertible public updates, efficient source recognition/extraction, polynomial alphabet and schedule | proof.md Proposition 1 | Complete <=1 decoder compared with all 768 tiny endpoint minima; two new and four prior boundary certificates replayed | Reject constant-budget hardness |
| Commuting coordinate programs are easy for any fault budget | proved | Palindrome source; coordinate permutations; T>=2 | proof.md Proposition 2 | Three 16-fault examples recovered with 12,11,13 faults and replayed | Reject this subfamily |
| One interleaved fault is equivalent to one terminal edit | refuted | General local cyclic-rank maps | proof.md Proposition 3; results.jsonl | 72/65/72 exact counterexamples over all 256 endpoints for three programs; exhaustive clean-code distances | Preserve distinction |
| The declared growing family's valid endpoint set has negligible uniform mass | proved | Fixed R, palindrome source, n>=4,m=2n^2,T=m^2,t=floor(m/16) | proof.md Proposition 4 | Exact integer/fraction bound checks for n=4,5,6,10,20 in audit-results.json | Keep scoped counting bound |
| Decisional hiding from uniform implies recovery hardness | conditional | Separately postulated joint (R,Y) versus (R,U) indistinguishability and preceding volume bound | proof.md Proposition 4 | Solver-plus-verifier reduction reconstructed | Do not assume decisional security |
| Recovery hardness implies an OWF | conditional | Exact growing any-witness assumption | proof.md Proposition 5 | Fixed-tape tagged-sampler inversion argument; no external security premise used | Keep implication, not OWF security claim |
| A linear specialization is structured sparse syndrome decoding | proved | Binary linear public maps and bit-flip faults, linear source code | proof.md Section 4 | 3376 exact replay/syndrome cases | Keep benchmark; no LPN transfer |
| The <=1 decoder fails on all nine sampled t=2/3 candidates | empirical | Seeds and exact finite backend in plan.md | results.jsonl | All targets replayed, tiny decoder completeness separately checked | Retain negative finding; no security inference |
| Inverse execution can spread a single fault over many gates | empirical | Tested finite NCT programs and planted single faults | results.jsonl | Scalar endpoint evaluation plus nominal program inversion | Diagnostic only |
| Growing-budget NCT recovery is hard | unresolved | Frozen n>=4 compact NCT distribution and public program | proof.md final standalone obligation | No unrestricted growing-budget decoder or hardness reduction supplied | Keep as unvalidated conjecture |
| Faulty outputs compute identity | refuted as a general requirement | Unrestricted gate replacements | Nonidentity endpoint diagnostics in results.jsonl | Scalar evaluation | A future identity-preserving application needs its own law |

Verdict: **keep** the precise growing-budget question; **reject** constant
budgets and commuting-coordinate implementations as cryptographic candidates.
Run classification: obstruction-progress. Mixing project decision: no-decision;
this user-authorized audit does not change the sampler frontier.
