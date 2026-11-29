# Computational sampler candidates — experiment report

Verdict: **keep F2 as an executable candidate; security inconclusive**. Reject
F1 padded-completion security and K1 iid-bank repeated-call security using the
checked model-specific attacks. Retain the balanced K short-word exact control.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| F1 | fixed full GL transvections, admitted lengths | yes | some conjugation changes, cyclic duplicate persists | GL2/3 factorization; universal even-return bound | reject nontrivial security |
| F2 | same fixed full-library bridges | yes | explicit generated-subgroup crossing | complete pair fibers d<=4, tiny kernels, matched observables,900-call replication | keep candidate; convergence/security unresolved |
| K1 iid bank | same-pk generated transverse-star triple target | yes | within-family refresh preserves selected seed rank | all28 d3 keys, exact q2 TV1/(2t) | reject repeated security |
| Balanced K control | same generated triple target | yes | perfectly balanced families | exact all-query proof, small transcript enumeration | retain short-word exact control |

The full model, games, algorithms, bit costs, missing lemma, negative results,
raw evidence links and review reconciliation are in the
[coordinator report](../../research-campaigns/computational-candidates-20261114/report.md).
All plans/scripts/raw records/receipts and complete author/referee reports are
in the role directories; the coordinator directory contains separate decisive
checks. Python3.12.3, standard library only, declared fixed seeds. All nine jobs
used the current bounded helper and coordinator reservations, with exact
commands/commit hashes in their receipts. No jobs remain active.

Finite connected kernels occur below F2's admitted nontrivial length thresholds
and establish no growing-parameter mixing claim. The original unfavorable seed
is retained beside the predeclared replication. Full-group DP is only a tiny
reference tool. No pure Hurwitz uniformity, GL-to-Sp transfer or setup-to-fixed-
library inference is made.
