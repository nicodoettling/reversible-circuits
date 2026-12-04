# Coordinator claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| SCP used in the CCMR analysis is false | Proved in cited source; scoped source review | Zhandry Theorem 10 hypotheses; Lemma 6 gate model | ePrint 2026/3120, Theorems 8 and 10; roles/paper/report.md | Coordinator and paper worker read argument and quantifiers; external spectral theorem not independently reproved | Reject split-to-global proof shortcut |
| This paper directly breaks the actual CCMR obfuscator | Refuted as an attribution | None | Source abstract and introduction; roles/paper/report.md | Actual and ideal experiments compared | Do not claim |
| Planted midpoint is p_h, uniform midpoint is p_h squared / p_2h(id) | Proved | iid distinct involution gates, even length | report.md; roles/bridge/report.md; check.py; results.jsonl | Independent derivation and deterministic small-group counts | Retain exact diagnostic; not automatically an efficient test |
| Actual whole-word output equals independently conditional halves | Refuted as a general identification | Cross-midpoint updates permitted | report.md; roles/paper/report.md | Different preserved quantities and experiments checked | Reject proof substitution |
| First/last equality distinguishes for T <= (m-4)/4 with advantage >=53/220 | Proved | Stated half-lazy {2,3,4,5} nonwrapping NCT kernel, n>=4, even m>=6 | report.md; roles/bridge/report.md; check.py; results.jsonl | Bridge worker checked coordinator derivation; direct counts validate q_m formula | Promote scoped short-time attack |
| Cancellation test excludes a quadratic-update regime | Conditional; not promoted | Cited CHH absolute gap, NCT universality and spectral comparison; stated length conditions | roles/bridge/report.md, Section 3 | Coordinator inspected proposal; original external theorem and translation not fully checked | Preserve as pending follow-up; exclude from accepted result |
| Constant T or constant m permits history inversion | Proved | Public local relation with efficiently encodable choices | roles/inversion/report.md; report.md | Coordinator checked branching, graph search and lazy padding | Exclude both regimes |
| Efficient <=T routing to any palindrome breaks history hardness | Proved implication | Constructive path algorithm on typical generator outputs | roles/inversion/report.md | Reverse path and encode choices | Primary search obligation; premise unresolved |
| Stationary seed mass may be superpolynomially small | Proved | NCT; h=floor(sqrt(n)), large n | roles/inversion/report.md; report.md | Coordinator checked disjoint-gate count and asymptotic ratio | Limits stationary random search only |
| General growing polynomial m,T gives bridge hiding or history hardness | Unresolved | Concrete schedules, full descriptions; bit encoding needed for formal OWF | All three role reports and synthesis | No direct general attack or reduction established | Withdraw prior recommendation; retain unvalidated open candidates |
| N log N transposition scale establishes compact-circuit hardness | Refuted as an inference | N=2^n changes input model; gate families differ | Project parameter convention; report.md | Input-size and target comparison | No security transfer |

All three workers produced checkpoints and final reports in their own role
directories. The coordinator retained the conditional stronger attack and the
negative stationary-search finding without upgrading either to a security
conclusion. No manuscript result is added by this audit.
