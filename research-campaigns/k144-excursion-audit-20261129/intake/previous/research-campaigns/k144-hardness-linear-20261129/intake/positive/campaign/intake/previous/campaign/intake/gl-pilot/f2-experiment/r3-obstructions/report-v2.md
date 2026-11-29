# r3 obstruction final report v2

2026-11-14. This complete immutable version adds the authoritative update below, then retains all of report-v1 verbatim. The primary hyperplane proof and worst-start addendum are unchanged at their original reviewed hashes. Verdict remains: **promote the scoped worst-case obstruction; reject GAP-F2 and any uniform inverse-polynomial worst-case gap for this exact kernel; leave actual-F1 forgetting unresolved.**

## Authoritative update after the first report freeze

R2 replaced its preferred sufficient target TE-F1 by the initial slow-spectrum target ST-F1 in full proof-v2.md, SHA256 f86974aa18f6665ed9fb2ee6c0c4540b7450650d687906d12b75f0c1a4eedb3c. I read the full new front, verified its retained v1 suffix byte-for-byte, and froze r2-cross-review-v2.md, SHA25635a4134d58813a673fd954194fb202d7cc9cdf088b5462e733018ea4fc5a7b36. That review retains the new reduction without repair and includes the complete v1 referee report.

Let g0=f0-1 be the centered actual F1 density and let P_slow project onto the CLOSED kernel spectral interval[1-2/m²,1], including all centered eigenvalue-one components. The new proved reduction is

    TV(mu_F1 K^T,pi)
      <= (1/2) sqrt{ ||P_slow g0||² + exp[-(4-4 ln2)d²] }.

Its explicit sufficient target ST-F1 is ||P_slow g0||²<=exp(-2d), for d>=3 throughout admitted lengths. That target is unresolved. No estimate of the spectral overlap is established. TE-F1 remains a valid alternative sufficient condition, but a newly retained exact three-state fixture shows why terminal Rayleigh thresholds may be unnecessarily strong once a very small slow component dominates the remaining error. The fixture was checked algebraically by this role; any coordinator computation is separately recorded evidence.

The initial hyperplane-mass result does not prove ST-F1. The exact centered-indicator coefficient is

    [mu0(A)-pi(A)]²/[pi(A)(1-pi(A))],

which may be large even when mu0(A) is tiny. Nor is the indicator automatically an eigenvector. These limitations reinforce the same main distinction: my stationary hyperplane trap gives worst-case slow mixing, but cannot be transferred to actual F1 without further analysis.

The strongest r3 conclusions remain unchanged: gap<1/8192 at d32,m128 versus the disproved1/4096 premise; exponential worst-case gap upper bound at m4d; some deterministic start has TV>499/1000 after the exact frozen T=2^32 steps at d128,m512. Reviews from r1, r4 and released r5 found no defect; all are correlated same-model checks. The positive d2 gap1/m boundary remains intact.

## Current owned artifact inventory

The role has ten immutable artifacts: task-v1.md; checkpoint-v1.md; hyperplane-obstruction-proof-v1.md; worst-start-addendum-v1.md; r2-cross-review-v1.md; report-v1.md; bindings-v1.sha256; r2-cross-review-v2.md; report-v2.md; bindings-v2.sha256. The v2 binding manifest hashes the preceding nine files. Older inventories in retained report-v1 refer to that earlier freeze. No original artifact was overwritten. Only this role directory was edited; no mathematical job was launched by r3.

The main obstruction and addendum passed exact-version review before the strongest-claim deadline. The current deliverable is complete for coordinator synthesis; actual-F1 convergence and general d>=3 irreducibility remain open rather than silently deferred as solved.

---

# Complete immutable report v1 retained below

# r3 obstruction final report v1

2026-11-14. Verdict: **promote the reviewed hyperplane obstruction in its stated scope; reject GAP-F2 and uniform polynomial worst-case mixing for the frozen exact kernel. Keep actual-F1 convergence unresolved.** This is a bounded role deliverable, not a general sampling impossibility or security verdict. Coordinator synthesis remains responsible for final acceptance gates.

## Strongest result

For every d>=2 and positive even m, let K be the frozen exact uncapped GL_d(F_2) transvection kernel and pi its counting-uniform ordered identity-word stationary law. Products act rightmost first. K half-holds; otherwise it selects uniform i<j, performs the prescribed descending Hurwitz transport, refreshes the complete same-product pair fiber uniformly, then undoes transport in ascending order. There is no wraparound.

Fix a hyperplane U in F_2^d, define A_U to be words all of whose transvection image vectors lie in U, and set n=2^(d-1)-1. The immutable full proof establishes

    0 < pi(A_U) <= n/(2^d-1) < 1/2,
    Phi(A_U) = Q_K(A_U,A_U^c)/pi(A_U)
              <= |H_U|^(2/m)/n,
    gap(K) <= 2 |H_U|^(2/m)/n,

where H_U={g:(g-I)V subset U} has order2^(d-1)|GL_(d-1)(F_2)|<2^(d(d-1)). Gap means the full-uniform Poincare gap, zero if reducible.

At m=4d,

    gap(K) < 2^(3-d/2).

The admitted instance d32,m128 therefore has gap<1/8192<1/4096=1/(dm). This is an exact counterexample to the universal sufficient GAP-F2 inequality. The infinite m4d family also refutes every uniform inverse-polynomial worst-case gap in d,m for this K. Irreducibility is a separate question and is not refuted.

The separate worst-start addendum uses the same flow bound to prove

    ||pi(.|A_U) K^t-pi||_TV >= 1-pi(A_U)-t Phi(A_U)
                              > 1/2-t Phi(A_U).

By convexity some deterministic initial word has at least that distance. At d128,m512, the actual frozen time is T=d²m²=2^32. Since Phi<2^-62, some start has TV>1/2-2^-30>499/1000. Thus this schedule fails as a worst-case guarantee. The addendum does not supply an efficient bad-start sampler or identify a concrete deterministic word.

## Why the cut is slow

A selected rank-two pair product fixes the two-dimensional span of its image vectors across every complete same-product refresh. The exact nonlocal move conjugates all interior factors by b'b, where b is the old right endpoint and b' the new one. When endpoints remain in U, this conjugation preserves U. Therefore rank-two refreshes never leave A_U.

An exit requires equal image labels or equal covector labels in the selected pair. The restricted alphabet has n² symbols and iid exceptional-pair fraction

    beta = 1/n+2(2^(d-2)-1)^2/n^3 <=2/n.

The selected pair is not assumed independent under a bridge. Deterministic transport is a bijection of A_U and moves the selected labels unchanged into adjacency. Exact adjacent completion counting, even-step Cauchy-Schwarz and log-convex return moments charge bridge conditioning by at most |H_U|^(2/m). Half laziness gives the displayed flow bound. The small cut mass cancels in the indicator Rayleigh quotient; it need not be macroscopically large.

No literature input, unproved group classification, base-walk mixing estimate, canonical-path congestion argument, or asymptotic inference from small spectra is used. The only retained intake property is exact uniform reversibility, whose projection proof was read in full. The needed transport and rank identities are reproved in the role artifact.

## Review and exact evidence

The primary proof is hyperplane-obstruction-proof-v1.md, SHA256
`d3076913006bd28c9edf69582e952096cd57807a32c3268df780d75f65c06577`.
The addendum is worst-start-addendum-v1.md, SHA256
`349eab5ef8d550c2a801b219be1baecbc840fb3e357f2b31fc6457a19032ba94`.

I read the complete frozen reports:

- r1-connectivity/hyperplane-referee-v1.md reconstructs all primary steps and retains the exact theorem without repair.
- r5-blind/referee-report-v1.md, written after its blind freeze and explicit release, recommends accepting both exact hashes after coordinator gates. Its preserved independent-reconstruction-v1.md precedes finite-data exposure.
- r4-finite/review-v1.md aligns the proof with its exact checker and finds no defect.

All these contexts use the same model lineage. They provide correlated repeated review, not external or statistically independent certification.

R4's coordinator-reserved job checked all restricted ordered pairs and their complete refresh options at d3 and d4: the exact exceptional fractions are11/27 and67/343; all168 and7560 rank-two refresh options remain in U. At admitted d3,m12 it computed exact restricted/full return counts and cut flow. Its exact conditional lazy exit is1888812668/27459150509, and all collision/return inequalities pass. The small d3 Rayleigh quotient does not refute1/36; this finite observation is retained. The d32 contradiction is proved symbolically, with a separate exact integer comparison, not by enumerating GL32.

Full raw evidence and command/hash/Python metadata are in ../r4-finite/raw-v1.json, with ../r4-finite/check_v1.py and the coordinator reservation receipt. No mathematical computation was launched by r3. No new dependency was installed.

## Negative findings and remaining actual-start question

A low-mass stationary trap need not obstruct the actual F1 initialization. R2's exact-version proof establishes, for the union B of all proper image-span cuts at m4d and d>=3,

    mu_F1(B) < 2^(4-d-floor(d/2)).

I independently checked the full proof and retained it in r2-cross-review-v1.md. It conditions on the independent final conjugation, then on the entire iid prefix, uses fresh independent doubled-padding images with a deterministic lower bound on their number, and takes a union over all hyperplanes. This is only an INITIAL mass bound; it does not establish later-time convergence or eliminate all slow-mode projections.

The same reviewed r2 artifact proves an initial squared-density bound <2^(4d²), independent of m in its exponent, and the following narrower conditional route: if the actual terminal density f_T satisfies

    E_K(f_T,f_T) >= (2/m²) Var_pi(f_T),

then its TV distance is <(1/2)exp[-(2-2 ln2)d²] at frozen T. The terminal inequality itself remains unresolved for d>=3. Its proof uses the explicit terminal spectral weights and Jensen; it correctly rejects the false shortcut of squaring a one-vector Rayleigh bound.

The positive boundary case must also remain: GL2 has exact gap1/m at every even m>=2, by the reviewed ternary Fourier proof. R4 checks gap1/10 at the admitted d2,m10 instance. This is compatible with the hyperplane obstruction, whose bound is weak at d2. Odd feasible words for d>=3 are outside the even proof and outside frozen Sample. m0 is a singleton and excluded from the nonzero-variance cut; m2 is an exact half-refresh control.

The strongest unclosed scientific question is now actual-F1 forgetting at frozen T, or a different sampler/kernel. The disproved universal gap premise must not be reused as if open or merely unsupported. This role does not propose or authorize another campaign.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Check | Action |
| --- | --- | --- | --- | --- | --- |
| Hyperplane stationary-flow upper bound | proved, exact-version reviewed | exact uncapped K, even m>=2 | full proof v1 | r1/r4/r5, exact small counts | promote scoped lemma |
| Universal GAP-F2 gamma>=1/(dm) | refuted | original admitted regime | d32,m128 exact contradiction | multiple exact reviews, integer check | retire sufficient premise |
| Uniform inverse-polynomial worst-case gap | refuted | polynomial in d,m | exponential m4d bound | r1/r5 reconstruction | retain obstruction |
| Frozen T mixes from every start | refuted | exact K | worst-start addendum d128,m512 | r5 and coordinator arithmetic | retain adverse-start conclusion |
| General d>=3 irreducibility | unresolved | full fiber | no connectivity proof here | no claim from small data | separate obligation |
| Actual F1 fails at frozen T | unresolved | actual F1 initialization | cut alone insufficient | r2 initial-mass lemma | do not infer failure |
| Actual terminal-energy suffices | conditional, reviewed | explicit TE-F1 premise | r2 proof v1 | r3 full review | retain narrower target |
| GL2 gap1/m | proved boundary theorem, reviewed | d2, even m>=2 | r2/r4 Fourier proof | r3 and finite d2m10 | retain positive exception |

## Operational record and changed files

All role artifacts were written by temporary-file plus atomic rename. Strongest proof froze before the20:53:36 halfway deadline, ahead of the21:00:36 strongest-claims cutoff. No mathematical script, descendant, separate CLI/model session, package install, configuration change, network mutation, Git staging/commit, or edit outside this role directory was performed by r3.

Owned changed files: task-v1.md; checkpoint-v1.md; hyperplane-obstruction-proof-v1.md; worst-start-addendum-v1.md; r2-cross-review-v1.md; report-v1.md; bindings-v1.sha256. The binding file hashes the other six immutable artifacts. Other workers' files are evidence reads only. Coordinator handles the complete shared-worktree changed-file inventory.
