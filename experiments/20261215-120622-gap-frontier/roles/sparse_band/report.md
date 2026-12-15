# Sparse-band role report

Verdict: **promote the cap limitation and its two connected-count lemmas; inconclusive on enlarging the slow band.** The accepted slow regime remains unchanged.

**Proved, with correlated internal audit:** let A_K cap every support component at 2K gates. For the half-lazy adjacent pair heat bath, put R=m-4N-2K. If A_K is nonempty and R>sqrt(2)N, then

    Q(A_K,A_K^c)/pi(A_K)
       >= N(R²-2N²) / [8(K+1)² m(m-1) binom(N,2)].

The actual K345 escape is at least one twelfth of this bound. A convenient corollary is

    m>=8N, K<=m/8
      => pair escape >= N/[320(K+1)² binom(N,2)],
         K345 escape >= N/[3840(K+1)² binom(N,2)].

This rules out exponentially small conditional escape for the old K≈N/sqrt(m) trap throughout every superlinear sequence. More broadly it excludes every K<=(1/2-epsilon)m, for fixed epsilon>0, at superlinear length. Relevant caps not covered have 2K within O(N) of the whole length. This is a theorem about the named cap, not full mixing and not every support-profile cut.

The proof uses the potential sum of squared component sizes. It selects a removable square from a component with at least four gates per vertex, then refreshes to an edge joining two old components. The donor can be one of the merged components or a third component. An exact connected-count moment representation bounds safe deletion below, and a positive recurrence bounds weighted fragmentation above. Reversibility cancels internal weighted flows. The full proof, parameter exceptions and imported dependency are in proof.md.

Two reusable lemmas are new within this role:

- For connected counts C(v,ell), even ell>=2v and g=ell/2-v+1, the ratio C(v,ell)/C(v,ell-2) is at most d_v² ell(ell-1)/[(2g)(2g-1)]. Thus connected components with ell>=4v have a removable square at a specified adjacent pair with probability at least 1/(4d_v).
- If deleting a specified square splits its support into sizes a,b, then E[a b 1_split]<=v(v-1)/[ell(ell-1)]. The weight a b is essential for the drift estimate.

Both follow from the previously audited DYZ exact recurrence. No connected Hurwitz-transitivity classification is needed. The reviewer independently checked the moment normalization, recurrence coefficients, component-conditioned probabilities, reverse selection, and flow cancellation. See ../dense_alternatives/sparse-cap-audit.md. The coordinator also read the proof and reopened the primary DYZ source. Review remains internal and correlated.

The original doubled-edge switching cannot itself extend past m=N because its reference class is empty. Independently, A_K is nonempty exactly when m/2<=K floor(N/2); the old cap is therefore empty past order N^(4/3). These geometric limitations are retained but are weaker than the new polynomial escape theorem. The old frozen-core portal remains a separate limitation; no invalid embedding is reused.

## Exact validation

Commands, from repository root:

    python3 -B experiments/20261215-120622-gap-frontier/roles/sparse_band/check.py
    python3 -B experiments/20261215-120622-gap-frontier/roles/sparse_band/portal_check.py

Environment: commit ae4bfc43122cb495b03c754588730fa61727cf97, Python 3.14.4, standard library only. All checks are deterministic exact integer/rational calculations; seed is not applicable. Results record this metadata and runtimes.

| Candidate / diagnostic | Claimed target | Identity valid | Crosses support components | Exact evidence | Verdict |
| --- | --- | --- | --- | --- | --- |
| Safe-square coalescence flow | Stationary conditional flow of the original uniform bridge pair/K345 chains | Yes | Yes, selected merges | Moment and fragmentation inequalities; twelve exact profile-flow cases | Promote proof |
| Literal portal/reverse validation | Uniform law on each declared labeled profile fiber | Yes | Yes; direct and third donors | All 66 words per fiber for N4/5/6,m12, every adjacent square refresh | Keep validation |
| Cap-boundary size measurements | Uniform global bridge conditioned on A_K | Yes by exact assembly | Not a sampler | N16..64, m/N from 1/2 to 4, K4/6/8/12 | Diagnostic only |

check.py computes connected counts independently from the symmetric-group character sum, checks both analytic count inequalities for v<=17 and half-length<=24, and validates raw/capped counts by literal enumeration at S3,m4 and S4,m4,6. It also retains ten narrower intermediate flow checks and twelve final combined-donor flow checks. portal_check.py checks the literal selected and reverse transition definitions, their exact averaged flow, identity preservation, actual third-donor moves, triple-fiber cardinalities, and the 1/12 comparison.

Finite cap measurements put substantial mass near the cap in superlinear examples. They motivate the obstruction but supply no asymptotic inference; the theorem is analytic.

## Scope and remaining work

No extension beyond m<=epsilon N was established. The new result says that reusing or enlarging a cap to any fixed fraction of a superlinear word cannot supply the desired exponential bottleneck. A new slow cut would need additional chronological/internal information, or a cap within O(N) gates of the full length whose stationary mass and boundary would require a separate proof.

Odd m is infeasible; m=0 and N=2 have singleton feasible fibers; m=2 lies outside these claims and has no K345 window. Near-minimal connected components cannot safely lose a square, and the genus restriction in the moment-ratio lemma is explicit. Bounds use the explicit parameters N,m, not log_2 N.

Owned artifacts: plan.md, checkpoint.md, proof.md, report.md, check.py, results.jsonl, portal_check.py, portal-results.jsonl. No shared source, manuscript, map, skill, commit, or configuration was edited by this role.
