# Claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| Earlier Toffoli obstruction excludes every polynomial-size universal alphabet | refuted as an inference | Different alphabets have different fibers | proof.md section 1 | All roles kept scopes separate | Correct the proposed conclusion |
| A transposition-only universal set needs N-1 choices | proved | Generation of S_N | proof.md section 2 | Connected support graph argument | Keep |
| Any universal subset of B_N needs at least ceil((N-1)/2) choices | proved | Each gate has point-transposition length<=2 | proof.md section 2 | Coordinator edge-count proof | Rule out sparse subset repair |
| The short-relation kernel bounds component count at controlled lengths | proved | Inverse-closed S with I, b>=2, diameter D | proof.md section 3; roles/limits/report.md | Coordinator reconstructed Schreier/telescoping argument | Keep necessary condition |
| A_N admits presentation length O(log N) | proved literature input | N>=5; literal length convention | GKKL Quantitative Theorem A, Corollary 3.23 | Source reviewed by roles and coordinator | Keep scoped |
| O(n) distinct gates can have H_2=A_N | proved deduction | Previous presentation input | proof.md section 4 | Two separate prefix/Tietze arguments; coordinator checked deduplication | Keep algebraic candidate |
| H_2=A_N proves fixed-m connectivity | unresolved implication at this candidate | No length-control theorem supplied | proof.md section 5 | Missing idle capacity identified by every role | Do not claim |
| Prefix alphabet has poly(n) NCT implementations | conditional | Base presentation generators have poly(n) implementations | Prefix concatenation | Orbit-coordinate conjugator caveat checked in source | Keep condition explicit |
| Practical constant-component alphabet satisfying all user requirements | unresolved | Polynomial choices/cost, universality, constant/log windows | No complete construction or impossibility proof | All role reports agree | Preserve as exact target |

Review is correlated internal analytic audit, not formal or external
certification. No new numerical experiment, mixing theorem, or sampler
implementation was claimed.
