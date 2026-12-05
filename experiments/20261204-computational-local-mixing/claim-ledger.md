# Coordinator claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Public cyclic same-product rank shifts are bijective, preserve semantics, and average to the heat bath under common-multiple offsets | proved | Fixed complete ordered fibers; exact public offset law | report Sections 1–2; decision report | Coordinator algebra, candidate audit, independent audit.py | Promote scoped construction |
| Frozen dyadic offsets differ from the exact heat-bath marginal by at most 2^(-n-40) | proved | Stated b-bit length and independent instructions | report Section 2 | Per-step residue bound and coupling rederived | Promote scoped approximation |
| Fixed public code has d^(m/2) words and negligible null t-neighborhood mass | proved | Invertible encoder, t<=m/16 | report Section 2; audit-results.json | Independent union bound and finite enumeration | Promote |
| Decisional noisy-code assumption implies any-codeword decoding hardness and a sampler OWF | conditional | New uniform classical PPT assumption; tagged bounded sampler | report Section 2; two role reports | Independent witness-verification and tape reconstruction | Promote implication, not hardness |
| Linear replacement gives the full-rank LPN experiment under Bernoulli noise | proved benchmark | Uniform GL encoder over F_2; different noise law | decision report Section 3a | Coordinator transitive-action and conditional-completion argument | Retain analogy; no NCT reduction |
| Frozen n>=4,m=2n²,T=m²,t=floor(m/16) noisy-code instance is secure | conjectured | Exact frozen public program and noise | report Section 1 | No security experiment at growing schedule | Keep open |
| No-noise, fixed-error-count, short-program and commutation/square-only versions are secure | refuted at specified scope | Exact regimes in report | decision report Section 4 | Inverse, volume enumeration, support propagation and multiplicity arguments | Retain exclusions |
| Dense marginal mixing implies security with public R | unresolved implication; unsupported inference | Would need a joint-law computational theorem | report Sections 2–3 | Public side information explicitly retained | Do not use |
| Literal point-transposition history problem with T=m² is hard | refuted | Explicit labels, pair Hurwitz/square moves | search report; point_normalize.py and point-results.json | Coordinator proof reconstruction and complete checker rerun | Exclude literal compactification |
| Robust polynomial-proof search implies H; fixed root equivalent | proved implication | Robust hardness itself conjectured | candidate/search reports | Seed connection and certificate concatenation | Keep companion formulation |
| NCT hidden-point input hiding is secure | unresolved | Separate compiler/source schedule, not frozen here | candidate report Section 3 | Only reduction and attack targets audited | Preserve unpromoted alternative |

Roles agree on the new candidate's status. The candidate worker's extra (t+1)
factor in its loose volume bound is valid but unnecessary; the coordinator uses
the sharper sum bound. Exact common-multiple offsets and dyadic offsets are
distinct laws with a proved negligible marginal difference; the frozen candidate
uses the dyadic law. No old claim is silently replaced by the new conjecture.
