Current statuses are in the final reconciliation appended below. Historical
provisional entries are retained verbatim.

# Claim ledger — first substantive checkpoint

claim | status | assumptions | evidence/artifact | independent check | action
--- | --- | --- | --- | --- | ---
F1 padded completion | refuted (author; review pending) | F full transvections, every polynomial admitted even m>=2d+6 | r1 proof/code/results-v1 | coordinator full read; r3 review active | preserve rejection
F2 nonlocal pair refresh | unresolved | exact pair primitive, explicit finite polynomial schedule | r1 frozen candidate_v2/proof-v2/results-v2 | exact tiny kernels; r2/r3 review active | keep security open
K1 finite hidden bank | proved (author; review pending) | generated star library, d>=3,m3,t iid seeds | r2 proof/report/results-v1 | coordinator full read; r3 review active | reject claimed repeated security, retain exact TV1/(2t)
K1 balanced exception | proved (author; review pending) | exactly balanced bank, exact within-family refresh | r2 proof-v1 section7 | r3 checking | retain positive minority result
Even-return ratio | proved (author; review pending) | symmetric finite group walk, even length | coordinator return-ratio-lemma-v1 |81 cyclic finite cases plus GL2/GL3; r3 reading proof | no mixing assumption
Tiny references | proved, exact finite | d2,d3,m<=12 | r3 raw and coordinator independent-results-v1 | every endpoint matches separate row arithmetic | reference only

Full statements/dependencies are in claims.json. All author statuses await the
named exact-version review; nothing here certifies F2 security. R3 completed
proof-blind report before accessing any current candidate, then was explicitly
released. Its immutable exposure manifest and freeze are in its role directory.
Same-model reviews remain correlated. R3 noted that a general invariant-variance
necessary condition should average over pk; the concrete K1 theorem is uniform
in pk and unaffected. A separate clarification is being written.

All prior negative results remain in immutable intake and its regression
registry. No restart upgraded a claim. All six substantive bounded jobs so far
completed exit0; exact commands and complete outputs are saved per-role.


# Final scoped reconciliation — 2026-11-14

The following current ledger supersedes the provisional statuses above without
erasing them. Full statements, proofs, assumptions, checks and dependency edges
are in claims.json and reconciliation-v1.md. ACCEPTED applies only to the exact
scoped statement; the F2 convergence implication retains an unproved premise.

claim | status | assumptions | evidence/dependency | independent check | action
--- | --- | --- | --- | --- | ---
| GL-FACTOR | proved / ACCEPTED | d>=2; full GL transvection library; rightmost-first products | local proof / evidence in claims.json | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| F1-VALID | proved / ACCEPTED | d>=2; m=0,2 or even m>=2d+6 | GL-FACTOR | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| EVEN-RETURN | proved / ACCEPTED | finite group G; distinct uniformly weighted symbols; even length | local proof / evidence in claims.json | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| F1-ATTACK | proved / ACCEPTED | even m>=2d+6; m polynomial in d; exact or strict F1 | F1-VALID, EVEN-RETURN | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| F1-SECURITY | refuted / REJECTED | see exact statement/dependencies | F1-ATTACK | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| PAIR-EXACT | proved / ACCEPTED | d>=2; full fixed GL library; ideal fair-bit randomness | local proof / evidence in claims.json | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| F2-KERNEL | proved / ACCEPTED | exact uncapped randomness; fixed full GL library; no cyclic wrap | PAIR-EXACT | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| F2-CROSSING | proved / ACCEPTED | explicit d3 length6 witness with even padding to admitted lengths | PAIR-EXACT, F2-KERNEL | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| F2-STRICT | proved / ACCEPTED | fresh independent fair bits; d>=2; admitted m; polynomial m for negligibility | F1-VALID, PAIR-EXACT, F2-KERNEL | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| GAP-F2 | unresolved / OPEN | see exact statement/dependencies | F2-KERNEL | coordinator replay and/or exact-version r3 review; details in claims.json | keep OPEN |
| F2-CONDITIONAL | conditional / ACCEPTED | GAP-F2 is an unproved premise; exact d,m regime as in GAP-F2; polynomial q,m | F2-KERNEL, F2-STRICT | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| F2-SECURITY | unresolved / OPEN | see exact statement/dependencies | F2-KERNEL | coordinator replay and/or exact-version r3 review; details in claims.json | keep OPEN |
| K-LIBRARY | proved / ACCEPTED | d>=2; a!=0; b(a)=1; same declared public-key marginal | local proof / evidence in claims.json | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| K-TRIPLES | proved / ACCEPTED | d>=3; m=3 | K-LIBRARY | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| K1-LAW | proved / ACCEPTED | t>=1 iid uniform seeds; uniform independent bank index per call; exact expected-time refresh; same pk marginal | K-TRIPLES | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| K1-SECURITY | refuted / REJECTED | see exact statement/dependencies | K1-LAW | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| K-BALANCED | proved / ACCEPTED | even bank size with exactly half in each family; exact refresh; d>=3,m=3 | K-TRIPLES | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| K-CALIBRATION | proved / ACCEPTED | same pk marginal; exact conditional means; full-setup conditional independence | local proof / evidence in claims.json | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| TINY-REFERENCE | proved / ACCEPTED | finite enumerated cases only | local proof / evidence in claims.json | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |
| F2-DIAGNOSTICS | empirical / ACCEPTED | declared seeded diagnostic source and six predeclared observables | local proof / evidence in claims.json | coordinator replay and/or exact-version r3 review; details in claims.json | retain scoped result |

All same-model reviews are correlated. F2 security is unresolved. Preserve the
balanced K exception, averaged-pk correction, F1 rejection and original adverse
F2 diagnostics. No restart or checkpoint caused a status upgrade; exact-version
review and decisive verification justify the limited new dispositions.
