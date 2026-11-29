# r4 finite-model report v1

Verdict: **keep** the exact regression suite. It found no counterexample to
r3's hyperplane bound or r2's GL2 theorem. The independently written r3 proof
provides the asymptotic obstruction; finite agreement alone does not.

## Model and provenance

This is the GL_d(F_2) pilot with all unique transvection labels I+uc and
rightmost-first products, uniform ordered length-m identity words, and exact
uncapped K: half hold, otherwise uniform i<j, descending right Hurwitz transport,
complete same-product pair refresh, increasing inverse transport, no wrap.
It does not concern the historical S_N local {3,4,5} chain or strict capped K.

I read the project context, sampler skill and experiment reference, proof-audit
skill and both references, current campaign mission/recovery/claims/tasks,
immutable prior campaign report/reconciliation/regression registry, full frozen
F2 proof/code/checker and cross-review. Intake sources were not changed.

Coordinator job `r4-exact-01` ran the immutable `check_v1.py` under the current
sealed run and required bounded helper, with60s/1GiB limits. It completed
exit0 in0.2783849062398076s. No mathematical job was launched by this worker.
Python3.12.3, standard library only; deterministic exhaustive checks, no random
seed. Full command, code/input hashes and start commit
`6fc9b76a3d3cdb40c509180b44fba9d38500670a` are in `raw-v1.json`.

## Named claim checks

| Claim | Exact evidence | Status and limitation |
| --- | --- | --- |
| Rank-two pair refresh cannot leave fixed image hyperplane | d3:48 input pairs,168 complete refresh options; d4:1932 input pairs,7560 refresh options, all remain | proved finite facts; dimension-independent proof reviewed separately |
| Restricted iid exceptional-pair count n³+2nk² | d3:33/81=11/27; d4:469/2401=67/343 | proved finite counts |
| Bridge collision and moment bounds | exact d3 restricted/full endpoint DP on24/168 states through admitted m12 | inequalities all pass |
| d32,m128 upper-gap arithmetic | exact squared inequality144115188075855872<4611686014132420609 | proves numerical bound implication; does not enumerate kernel |
| GL2 Fourier translation and eigenvalue formula | all9 elementary pairs,1350 basis/position/refresh cases,19683 characters at admitted m10 | exact gap1/10, conditional only on independently justified coordinate/Fourier identification |
| F1 GL2,m10 warm law |160 nonzero Fourier coefficients, each squared1/4 | chi-square40, initial Dirichlet12, initial Rayleigh3/10 |

For d3,m12 the exact restricted return count is11768207361 and the full return
count is43789136707953. Thus

    pi(A_U) = 3922735787 / 14596378902651,
    Q(A_U,A_U^c)/pi(A_U) = 1888812668 / 27459150509,
    P(exceptional selected pair | A_U) = 1598193171 / 3922735787,
    p10(I)/p12(I) = 3923562483 / 3922735787.

The indicator's exact Rayleigh quotient is
984636620651969556531/14310587506496564090492. This small case does not refute
the d3,m12 bound1/36; it tests the mechanism and constants. The d32,m128
contradiction is obtained from the reviewed general proof, not extrapolation.

At GL2,m10 the smallest nonzero interval count is9 among45 position pairs,
giving lazy gap9/90=1/10. Warm Fourier support interval counts and multiplicities
are16:20,24:40,28:40,32:60. Its smallest supported gap is8/45, so the proposed
actual-start Rayleigh lower bound2/m² survives this case. Passing this one
case says nothing about its truth at growing d.

## Proof review, retained limitations and next obligation

`review-v1.md` records a line-by-line audit of the exact r3 proof and alignment
of the exact finite calculation. No proof gap was found. In particular, return
moment ratios have the correct direction, cyclic rotation is only a counting
bijection, and no sequential marginal probabilities are multiplied.
The hyperplane cut can have tiny stationary mass; its slow worst-case escape
does not establish that the actual F1 start is unforgotten at T=d²m².
A separate elementary observation in `review-v1.md` bounds the initialization's
probability of deficient image span by2^(6-d) at m4d. That new lemma is pending
fresh review and is not a claim of fast mixing.

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
| --- | --- | --- | --- | --- | --- |
| frozen exact F2 K | uniform GL identity fiber | retained proved input; GL2 transport cases checked | retained prior explicit witness; not retested here | hyperplane-flow and GL2 spectrum regressions above | keep functionality; GAP-F2 obstruction belongs to reviewed r3 theorem; actual-start convergence unresolved |

All negative scope information is retained: no GL3 full spectrum was computed,
no dimension32 group was enumerated, no Monte Carlo or security conclusion was
made, and no inverse-polynomial growing-d gap follows from GL2. The exact
small cases are admitted thresholds (d2,m10 and d3,m12), unlike prior tiny
below-threshold kernel checks. m0 is excluded from the nonzero-variance cut;
m2 is a separate exact control; odd GL lengths are outside this even proof.

Changed files owned by this worker: task-v1.md, plan-v1.md, check_v1.py,
checkpoint-v1.md, raw-v1.json (published by coordinator-run script), review-v1.md,
report-v1.md, bindings-v1.sha256. No protected source, other role directory,
intake file, configuration or Git index was edited by this worker.
