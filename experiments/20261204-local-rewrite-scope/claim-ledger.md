# Coordinator claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Public noisy encoder security is a separate question from local rewrite hiding | Proved scope distinction | Exact published codebook definition | report.md Sections 1-2; decision report | Equivalent encoders give identical codebooks | Correct direction; retain old candidate separately |
| Public iid palindrome seeds share a local component with path length <=h^2 | Proved | Involutive alphabet; positive length-2 and length-3 same-product moves | report.md Section 2; check_paths.py; results.json | Coordinator construction, decision-worker audit, deterministic finite checks | Accept scoped reachability only |
| Random public seeds have a first-position short-time distinguisher | Proved | Exact nonwrapping half-lazy K and iid seed gates | report.md Section 2; decision report | Coordinator probability derivation plus decision-worker audit | Exclude stated short schedules |
| Common-law mixing implies statistical seed hiding | Proved | Same compact kernel and same target | report.md Section 2 | Triangle inequality | Retain conditional application; no compact mixing premise established |
| Slow mixing implies computational hiding | Unresolved implication; unsupported | No such reduction supplied | decision report; efficient-cut obstruction | Coordinator scope check | Do not use |
| Short routing to any palindrome breaks search | Proved | Runtime polynomial; route length <=T | report.md Section 3; search report | Reverse legal route and pad holds | Primary attack target |
| Constant T noisy any-witness search is polynomial for arbitrary t | Proved | Palindrome seed; bounded-width rewrites; hard distance verifier | report.md Section 4; search report Section 4 | Coordinator rederived touched-pair enumeration and untouched-pair optimization | Exclude fixed T |
| t>=m/2 and unrestricted noise-tape preimages are easy | Proved, inherited | Any-witness task | report.md Section 4; prior noisy-circuits-fourier noise report | Mirror/replace-all constructions rechecked | Retain negative findings |
| Useful growing-schedule compact seed hiding or search hardness | Unresolved | Explicit schedules and full-description attackers required | Both final role reports | No new security benchmark or reduction | No security promotion; previous encoder audit does not apply |

The finite path checks do not certify mixing, global irreducibility, or
hardness. All review is internal. Decision hiding and search hardness are
different properties; no equivalence is asserted.
