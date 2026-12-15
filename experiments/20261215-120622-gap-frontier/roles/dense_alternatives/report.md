# Tensorized comparison improves the established dense gap

Date: 2026-12-15. **Worker verdict: promote the quantitative comparison after coordinator audit; keep the N^3 threshold question unresolved.**

For the global uniform transposition identity fiber, the new argument gives, at the existing even-length threshold m>=C N^4 log N,

    gap(P2), gap(K345) >= c/(m^4 d^3),
    Phi(P2), Phi(K345) >= c/(m^3 d^3),    d=binom(N,2).

This improves the previous gap denominator m^5 d^4 by a factor m d, and the previous conductance denominator m^3 d^4 by a factor d. It does not lower the sufficient length threshold or change the sparse slow band. The worst-case mixing bound becomes C m^4 d^3 [m log d+log(1/epsilon)]. All statements are polynomial in explicit N,m, not log_2 N wires.

## What changes

The accepted instruction law is bounded by a constant times product measure and supported on G1 x G2, the event that both halves synchronize. A conditional Efron--Stein inequality reduces the variance to individual instruction replacements while retaining synchronization only in the unchanged half. That replacement admits a legal O(m)-move physical splice route. Thus Cauchy--Schwarz is applied separately to each coordinate route, saving the factor m lost by telescoping the entire O(m^2) schedule at once.

For second-half replacements, the connector crosses the physical seam using two full-word cyclic rotations, each implemented in O(m) inverse-Hurwitz steps. A full core rotation by h positions is unnecessary.

The comparison is first made directly to the exact triple heat bath, so the intermediate triple-fiber factor d disappears. The pre-existing all-endpoint length-three pair gap transfers this result to the original pair chain with an absolute constant; the triple branch transfers it to K345. The exact local comparison is stated and justified in proof.md, with its source dependency explicit.

## Evidence and dependencies

Full proof: [proof.md](proof.md). The inherited inputs are the prescribed-word marked-forest synchronization theorem, stationary one-square preparation and RS.5 encoding domination, common-instruction nonexpansiveness, endpoint smoothing, and the all-endpoint length-three correlation bound. The latter source is experiments/20261015-adjacent-gap-proof/proof.md, Sections 1--3. Its transposition-endpoint arrowhead proof was read; its minimal endpoint cases have a finite completeness argument and newly reproduced rational certificates.

Command:

    python3 -B experiments/20261215-120622-gap-frontier/roles/dense_alternatives/check.py

All assertions passed in 22.7 seconds. Python version, starting commit, script hash, parameters and raw results are in [results.json](results.json). Standard library only; deterministic exhaustive checks plus seeds 1901, 2909, 3911 for finite route falsification.

- Every identity word in S3,m4,m6 and S4,m4,m6 passed the literal cyclic-rotation and square-transport checks. N=2, m=0,2 and odd identity length were retained as boundaries.
- Exact rational positive-semidefinite certificates passed for transposition endpoints at N=3,...,8 and for the complete minimal endpoint types (4), (3,2), and (2,2,2). Finite data supplement the all-N completeness argument.
- 1,500 one-coordinate neighbor routes at S3 and S4 passed exact identity, endpoint, triple-product and O(m)-length checks over three seeds.
- The complete S3, core-length-four calculation covered 14,348,907 joint instruction tuples, of which 10,097,379 have the opposite half synchronizing. All five main splice point probabilities satisfy the claimed bound H d^(-L)=1/27. This checks the important shared-coordinate density calculation rather than assuming independent full strings.

No production sampler was changed. These are proof-falsification checks, not asymptotic empirical mixing evidence. Worker review is internal; coordinator/independent audit is still required before shared integration.

## Negative findings and first remaining obligation

Average-word synchronization alone cannot replace the pointwise preparation success bound: a tiny stationary exceptional set may still contain worst-case traps. No bounded-density local transport out of such a set was established. Likewise, a unique fixed root alone does not ensure the common root needed to keep connectors within distance two under one instruction replacement.

The first remaining threshold target is still a uniform prescribed-word O(N^3 log N) synchronization theorem, or a separately proved preparation/transport mechanism that supplies the same encoding interface with polynomial density. This role does not duplicate or assume the reset-excursion worker's proposed improvement.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| Tensorized instruction comparison for P2 and K345 | Global uniform fixed-length identity words | Inherited legal preparation plus checked splice/seam formulas | Inherited square refresh and global encoding routes | Exhaustive tiny seams; rational local certificates; complete S3 shared-coordinate density; finite seeded routes | promote quantitative proof after audit; threshold unchanged |

## File manifest

Only this role directory was edited: plan.md, checkpoint.md, proof.md, check.py, results.json, report.md. No shared source, manuscript, map, HANDOFF, skill, package, commit or push was changed.

## Subsequent reset audit

The coordinator requested an independent audit of the reset-excursion worker. See [reset-audit.md](reset-audit.md): the distance-two O(N^3) coalescence proof passes. A simple geodesic middle-deck argument lifts it to b-independent one-drop probability, so the general-star extension is unnecessary for combining with the old b^2 bound. The resulting radius phases give O(N^(7/2) log N) all-root synchronization, compatible with the improved gap above. Independent literal-DM.3 kernel checks passed at N=3,...,8; artifacts are audit_reset.py and audit_reset_results.json. These three files extend the owned-file manifest; no other role or shared file was edited.

## Subsequent sparse-cap audit

The coordinator also requested the sparse-cap audit. [sparse-cap-audit.md](sparse-cap-audit.md) accepts the bounded-moment ratio, weighted fragmentation inequality, and final any-donor escape theorem, conditional on the explicitly audited exact DYZ recurrence. The final version uses R=m-4N-2K and covers K<=m/8 at m>=8N, improving the initial third-donor scope. The audit preserves the limitation: this rules out a particular cap bottleneck in superlinear regimes; it is not global fast mixing or a new slow band. This additional audit file is confined to the owned role directory.

## Final manuscript audit

[manuscript-audit.md](manuscript-audit.md) records the final read-only audit of both integrated sections. The promoted dense length, gap, conductance, and sparse-cap constants match the accepted proofs; no mathematical blocker was found. One introductory wording correction was sent to the coordinator. Higher-distance exploration is stopped, with its remaining gap recorded explicitly. This additional file extends the owned manifest; no shared file was edited.
