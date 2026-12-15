# Claim ledger

All `proved` entries mean elementary coordinator arguments at the stated
scope; none is a secure general local-iO construction or external certification.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Recovery hardness does not supply origin indistinguishability or correctness | proved logical distinction | Exact games in current manuscript | report sections 1, 6; existing crypto sections | Three conceptual roles agree; coordinator source inspection | Keep separate games |
| Public clean cyclic-rank program is invertible | proved, inherited | Public inverse instructions; zero faults | Existing history section efficient-invertibility lemma | Coordinator read algebraic definition | Reject public clean transcript for origin hiding |
| Existing compact two-gate attack covers T <= (m-4)/4 | proved, inherited scoped result | Existing planted model | 20261204-compact-assumption-audit/report.md | Scope traced; no rerun of historical Monte Carlo | Do not generalize to all polynomial T |
| Terminal odd-count attack leaks at tested sizes | empirical | Historical terminal-noise schedule | 20261205-public-rewrite-code-attack/report.md | Report and manuscript scopes reconciled | Retain; growing-n premise unresolved |
| Universal short verifiable overlap implies NP=coNP | proved, inherited implication | Broad canonical all-state lift coverage | Existing local-hiding proof; current hiding section | Coordinator reconstruction; conceptual workers | Reject broad statistical target under NP != coNP |
| Common-root resampling erases provenance exactly | proved | Same literal root; supplied reversible polynomial histories; fresh root-only generation | report section 2 | Two worker analyses; 81 scalar checked paths | Keep restricted construction |
| Explicit point-transposition words have efficient semantic canonicalization | proved | Literal named endpoints; runtime poly(m,log N) | report section 3; check.py | Coordinator cycle proof; 48,064 words | Control, not compact nonlinear claim |
| Full-group adjacent sweep gives exact uniform fixed-product law | proved | Efficient direct group operations and uniform masks | report section 3 | Coordinator mask bijection; 36 finite factorizations | Keep linear/affine control |
| Read-once group-valued programs share masking orbit if equivalent | proved | Fixed variable order; full group-output equality | roles/alternatives/report.md | Coordinator all-zero/single-one derivation | Restricted extension only |
| Repeated-variable masking can leak branch equality perfectly | refuted proposal | Plain masked group elements with repeated input | report section 3; check.py | 12 exact cases and algebraic invariant | Reject as general BP obfuscation |
| Neighbor-output hiding extends along polynomial certified paths | conditional | Uniform edge hiding; same auxiliary data; bounded intermediate encodings | report section 4 | Independent conceptual follow-up; triangle inequality | Keep narrower experiment |
| O(log lambda)-wire block equality is polynomially verifiable | proved | Polynomial encoded block length; explicit active-wire set | report section 4 | Direct exhaustive-evaluation complexity | Does not imply efficient replacement sampling |
| Naive support-capped pair-table compiler hides sources | refuted | Exact kernel in report section 4; k=ceil(c log lambda); polynomial T | report section 4; roles/attacks/followup.md | Coordinator factorial bound; small frozen example | Require support-changing redesign |
| Enriched compact compiler achieves neighbor hiding | unresolved | No complete secure scheduler instantiated | report section 4 | Existing and new attacks specify tests | Research template, not accepted assumption |
| Established iO followed by source-independent efficient postprocessing preserves hiding | conditional | External iO theorem with complete assumptions and semantics | report section 5 | Primary abstracts checked; elementary postprocessing reduction | Alternative foundation, no local-path theorem |
| ZK hides a private rewrite witness | conditional | Appropriate ZK system and nonrevealing joint public statement | report section 6 | GMW author source; NP relation checked | Certification layer only |
| General public-circuit iO from existing noisy-code or recovery assumption | unresolved | Missing complete-output simulation/correctness reduction | report sections 1, 5--7 | No implication established in manuscript or this audit | Do not claim |

Negative findings retained: public transcript inversion; branch equality;
support-cap slowdown; active-wire sampling-versus-verification gap; potential
length/ancilla leakage; lack of a local path for cryptographic iO compilers.
