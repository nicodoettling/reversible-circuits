# Coordinator claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Canonical translation descriptions encode ordinary decisional LPN exactly | Proved reduction; hardness conditional | Standard LPN in declared regime | roles/lpn/report.md; report.md; check.py | Coordinator bidirectional encoding and exact distribution checks | Retain concrete baseline |
| Uniform-GL public CNOT encoder is full-rank LPN | Proved equivalence | Canonical efficient decomposition and uniform completion | roles/lpn/report.md; report.md | Coordinator conditional-completion/rank proof | Do not transfer to random NCT ensemble |
| Applying public invertible V after noisy LPN preserves its hardness | Proved equivalence | V sampled independently of s,e; public efficient inverse | report.md | Apply V and V^-1 in reductions | Supported nonlinear wrapper, not new hardness |
| Public random n^3 NCT encoder with k=floor(n/4), eta=1/16 has hard noisy membership | Conjectured; unresolved | Complete ensemble and interface in plan/report | report.md, Section 1 | Three-role audit exposes necessary attacks; no reduction or security test | Keep as unvalidated concrete candidate |
| Candidate real and null laws are statistically far for every U | Proved | Stated code size and output noise; delta=1/64 | report.md; roles/lpn/report.md | Coordinator ball-union bound and binomial tail | Establish computational content, not computational hardness |
| Syndrome He is LPN-equivalent and realizable as hidden faults in public identity loops | Proved reductions | Full-rank H; nonzero columns for physical realization; endpoint interface | roles/lpn/report.md | Coordinator coset-lift and conjugated-NOT proof | Retain; literal faulty list would reveal e |
| Constant gate-replacement noise repairs prior short-time equality leak | Refuted | Identical uniform replacement channel in both worlds | roles/noise/report.md; check.py | Exact factor (1-rho)^2 times original bias | Reject repair |
| Bernoulli noisy any-tape inversion is hard | Refuted | Every replacement mask permitted | roles/noise/report.md | Construct all-replacement preimage | Change task or impose hard budget |
| Bounded any-history inversion can be hard at t>=m/2 | Refuted | Palindrome seeds, lazy padding | roles/noise/report.md; check.py | Mirror first half; 729 cases | Necessary budget t<m/2, not sufficient hardness |
| All identity words form a good-distance code | Refuted | At least two involutions, even m>=2 | roles/noise/report.md | Distance exactly two; exponential nearby lists | Require specified subcode/message semantics |
| Product-preserving moves preserve independent fault laws | Refuted | Noise tied to physical positions | roles/lpn/report.md; roles/noise/report.md | DD versus X_b X_b; exact fault-transport enumeration | Track transformed joint noise |
| t transposition replacements move <=4t points | Proved | Clean identity word; explicit transposition model | roles/noise/report.md | Prefix-conjugated error product | Endpoint attack only with appropriate null; no NCT transfer |
| Walsh duality sends B to B^-T | Proved | Binary invertible linear circuit | roles/fourier/report.md; check.py | Character sum and exact NOT/CNOT/Toffoli checks | Retain; not full-NCT closure |
| Shallow public padded butterfly encoders resist LPN tests | Refuted for 2^d=O(log n) | Disjoint two-wire linear layers; constant noise | roles/fourier/report.md | Explicit dual checks and parity bias | Reject stated shallow ensembles |
| Our mixing theorem or FFT yields the nonlinear hardness conjecture | Unresolved; no implication established | Different models and parameters | All reports | Coordinator target/input-size audit | No security transfer |

No cryptographic assumption is promoted to a proved theorem. Exact reductions
remain conditional on the named standard LPN assumption when used for security.
Search/decision equivalence is not assumed for the new nonlinear ensemble.
