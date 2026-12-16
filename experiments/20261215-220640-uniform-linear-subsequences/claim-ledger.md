# Claim ledger

The target with a fixed host is uniform on the successful increasing sets of positions. All products act rightmost first. [Section 23](../../papers/transposition_identity_samplers/sections/uniform_positions.tex) contains the proofs. These are single-session author results with separate exact enumerations, pending independent review.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| The exact procedure samples all valid sets equally for every fixed host and reports an empty fiber correctly | proved | fair bits, N>=2, complete weights and exact fallback | Theorem 23.1, UP.11–13 | direct evaluation of every position set in 1982 small tests | promote |
| Expected bit cost is exp(O((N log N)^(2/3))) or exp(O(sqrt(N) log N)) | proved | m positive even Theta(N), uniform identity host of length N^2 m or N^3 m respectively | UP.2 and UP.14–15 | proof reconstruction of moments, factorial fallback and block bounds | promote in stated average case |
| A uniform short-word source gives a polynomial overhead conversion on typical hosts | proved | independent exact draws, same host during trials, cap N and N^2 trials | Theorem 23.2, UP.5–10 | 2022112 complete path weights, exact incoming sums | promote |
| Capping at one always preserves exact uniformity | refuted | weighted arbitrary-order proposal | example.json and results.jsonl | full conditional law with seven witnesses | reject |
| Exact short identity sampling in exp(O(sqrt(N/log N))) expected bit time | proved | m positive even Theta(N), full-support recurrence, rare large tables charged in expectation | Section 23.2, UP.4 and Proposition 22.6 | 84899 child counts in support.json | promote |
| Uniform position choice averaged over hosts gives word TV O((log N)^4 m^2/(sqrt(N) M)) | proved | same linear regime and schedules, conditional on existence | Lemma 23.3, two-mask moment | zero/one overlap identities and disjoint relabeling audit | promote |
| Full pipeline at linear length takes polynomial time | unresolved | would need a further decoder or sampling idea | Sections 23.2–4 | repeated runs have no asymptotic force | keep open |
