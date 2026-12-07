# Claim ledger: counting notation and proof exposition

Date: 2026-12-07. Baseline commit: `2d2f9d3`.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| The rank decomposition counts the same endpoint words | proved, equivalent reformulation | Fixed old/star position pattern; rightmost-first composition | Revised RR.3–RR.5 and stable-sort proof | Separate dynamic counts and 48,035 literal sorting checks | Replace formal sums by integer cardinalities |
| The finite rational-polynomial formula gives the same star counts | proved using the existing enumeration input | Féray Theorem 1.2 and support decomposition | Revised RR.6–RR.8 | 1,368 exact endpoint-count comparisons, including zero/odd lengths | Keep scalar polynomials; remove coefficient extraction on permutations |
| Tracked-label sampling gives a uniform conditional star word | proved by completion counts | Positive completion count; reverse action order for displayed words | RR.14 and explicit selection probabilities | 126 count checks and 2,292 exact word-probability checks | State action order and positivity explicitly |
| The two branch normalizations retain the common factor r!/2 | proved, unchanged numerical weights | Endpoint parity and the same two count approximations | RR.9–RR.17 | 3,375 exact aggregate-weight comparisons | Explain each marginal sum and normalized selection probability |
| Constant-rank base cases are exact | proved by dynamic programming | Rank at most four, feasible endpoint | Last-gate recurrence over at most 24 states | Exact reference counts cover all these ranks | Replace the compressed parity shortcut with ordinary self-reduction |
| The retained-length and total-error bounds are unchanged | proved at inherited scope | RR.21 and the original spectral inputs | RR.18–RR.26; expanded ceiling and Bernstein calculations | Coordinator checked each inequality, including the denominator 12Nr and the error triangle inequality | Add the intermediate arguments; do not strengthen the theorem |
| The spectral estimates concern real stochastic matrices | proved at inherited scope | Existing gap and character-ratio inputs | Rank proof, explicit W_v in conductance proof, parity restriction in quadratic proof | Global role review; primary theorem statements rechecked | Define matrix entries/eigenvectors and separate the sign eigenvalue |
| The covariance argument is unchanged by choosing coordinates | proved, equivalent linear algebra | Conditional source inner product and descriptor independence | Revised hiding proof and global role report | Trace, rank and Cauchy–Schwarz argument checked | Replace unexplained tensor notation with a real matrix |
| The current manuscript needs formal sums of transpositions | refuted as an exposition requirement | The present proofs and algorithms only | All main/supplement inputs searched and reviewed | No group-element sum or permutation coefficient remains | Remove group-algebra preliminaries |

This revision does not add a mixing theorem, improve an error exponent, or
validate a cryptographic assumption. The direct rewrite and count checker
were completed by the coordinator. The global role supplies an independent
presentation review; the other role checkpoints are partial records and
are not cited as completed independent proof audits.
