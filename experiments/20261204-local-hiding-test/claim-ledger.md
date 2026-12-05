# Strong local-hiding test: claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Broad polynomial support overlap implies NP=coNP | proved implication | Faithful canonical lift; uniform polynomial padding/time; all UNSAT lifts covered; exact valid-word laws | proof.md; roles/theory/report.md | Theory worker independently reconstructed coordinator certificate proof | Reject broad statistical route under NP!=coNP |
| Broad computational M_R is broken by that argument | unresolved | Would need efficient origin classifier, not mere disjointness | proof.md | Checked support-membership vs witness distinction | Keep M_R open |
| Canonical projection-vs-AND pair leaks after 16/256 updates at n5,m16 | empirical | Actual exact K; selected finite pair; frozen trained threshold | canonical-results.json; canonical-replication-results.json | Fresh 1,024 held-out trajectories; scalar endpoint audit | Retain adverse schedule evidence only |
| Canonical pair hides after 1,024 updates | unresolved | No indistinguishability proof or growing dimensions | Same results, 540/1,024 correct | 95% interval includes 50%; attack coverage limited | Do not promote |
| Unpadded six-gate raw pair is frozen at n3,4,5 | proved exact finite fact | Full NCT alphabet and r2..5 windows | roles/invariants/frozen-results.json | Independent count-only convolution of all 84 window fibers | Reject those finite unpadded variants |
| A shared square connects the frozen pair in three moves | proved | Literal identities, same appended square | Frozen path; certificate.py | Scalar checks at n3; identity embeds into larger wire sets | Preserve repair; no padded-M refutation |
| No nontrivial globally invariant additive gate-count weight exists for n>=4 | proved | Abelian target; all r2..5 rules; fixed gate alphabet | roles/invariants/report.md; rank certificate | Coordinator 432 scalar equality checks, rank27, embedding and 2-torsion argument | Close this attack family |
| n3,m6 has 2,540 disconnected endpoint fibers | exact finite enumeration | Complete word/window graph construction | roles/invariants/components-n3-m6.json | Algorithm inspected; compact decisive witness independently rerun; full graph not rerun by root | Retain scoped finite result |
| Elementary n3/n4 pairs retain some m^2 leakage | empirical | Specified finite pairs/schedules and trained attacks | roles/empirical/report.md and raw samples | All endpoints independently checked; train/test code inspected | Retain, no asymptotic extrapolation |
| Initial n3 long-time tail is reproducible | refuted empirical finding | Same attack family, independent fresh seeds | confirm-results.json | 57.81% initial falls to 49.87% | Preserve both runs |
| Schur-cover construction breaks canonical M_R | unresolved | Splitting/compatibility, canonical scope and efficient evaluation missing | roles/theory/report.md | No verified reduction | No promotion |

No worker's promotion is accepted without the independent checks above.
Previous H and its finite attacks are unchanged; these tests concern the new
M_R hypothesis and its statistical sufficient condition.
