# Reset-excursion final role report

Verdict: **promote the independently audited distance-two theorem and its N^(7/2) synchronization consequence**. Keep the optional general-star proof as supporting exploration. Reject the two local-collapse shortcuts by explicit counterexamples. The N^3 threshold remains unresolved.

## Proven advance

For N>=3, every prescribed reference word of length 2N^2 gives common-instruction coalescence probability at least 1/(8448N) from every same-parity deck at distance two. Hence the distance-two hitting time has a uniform O(N^3) mean and exponential tail, even when the prescribed gates change arbitrarily.

The new invariant is an odd middle deck. After a reset q=r eta at D=2, choose z=eta. Both adjacent distances stay exactly one. Its relative transposition R has a symmetric, doubly stochastic kernel K_a under every prescribed gate a and therefore stays exactly uniform without conditioning on discrepancy survival. A moved fallback outside R, when the current reference gate overlaps R once, produces a three-cycle. Three-mark virtual certificates turn the backward copying identity into a reset success probability at least 1/(256N) in N^2 gates. At D=2 active triples cannot pile up at one long encounter, making the charging rigorous.

The independent dense_preparation audit supplied the clean extension to every distance: choose a geodesic middle deck at distance two from the reference and distance b-2 from the target. Its coalescence forces a target decrease by two through nonexpansion. Combining this b-independent progress with the existing b^2/N^2 forest bound, dyadic radius phases cost

    O(min{N^4/r,N^3 r} log N).

Summing gives O(N^(7/2) log N) genuine all-root synchronization. The existing one-square preparation and hybrid encoding then apply. The coordinator owns manuscript integration and any separately improved comparison exponents.

The main accepted argument is in proof.md. Independent audit: ../dense_alternatives/reset-audit.md, with a separate literal-DM.3 checker. Review remains correlated internal model-assisted review, not independent human certification.

## Exact validation

All checks use Python 3.14.4, no nonstandard dependencies, baseline commit ae4bfc43122cb495b03c754588730fa61727cf97.

* `python3 verify_reset_middle.py`: exhaustively checks every odd-neighbor transition row and column for N=3,...,8, the exact kernel formulas, and every distance-two cut/birth identity. Raw output: reset_middle_checks.json.
* `python3 verify_star.py`: checks the optional general-reset star invariant over all even nonzero permutations in S3,...,S6, all geodesic R, reference gates, ordinary orientations/reset auxiliary transpositions and fallback labels. Raw output: star_checks.json. This extension is unnecessary for the accepted threshold.
* `python3 search_local_collapse.py`: finite counterexample search, seeds 7823, 104729 and 982451653. The successful explicit certificate is in local_collapse_search.json.
* `python3 verify_local_collapse_obstruction.py`: exact exhaustive S5 verification of both shortcut counterexamples; randomized prefix discovery uses seed 104729 and the resulting certificate is reduced to four instructions. Raw output: local_collapse_obstruction_checks.json.
* `python3 -B verify_fixed_root_existence.py`: deterministic exhaustive enumeration of all 729 ordered instruction pairs in S3 and all 9,216 in S4, counting even fixed roots using the literal instruction map. It reproduces fixed_root_existence_checks.json exactly, including respectively 72 and 1,248 pairs with no even fixed root. No random seed is used. This reproduction ran under the same Python version and baseline commit stated above.

The script paths above are relative to this role directory. Algebra and invariant proofs establish the asymptotic statements; finite enumeration is a falsification check.

## Negative findings retained

There is a six-instruction closed-reference composition H in S5 that maps identity and every one of its 35 distance-two even neighbors to identity, but leaves three distance-four inputs nontrivial. Thus local radius-two collapse does not imply full synchronization.

There is also an explicit four-instruction prefix G such that H after G has no even fixed root. In fact identity and (0 4 3) form a two-cycle. Thus local collapse or unique-root preparation cannot simply replace a fully synchronizing half in the existing hybrid proof. All literal instructions and verification details are in shortcut_obstructions.md and local_collapse_obstruction_checks.json.

A weaker positive fact survives: collapsing the radius-two ball about a fixed reference implies uniqueness of that same-parity fixed root by geodesic lifting. This gives unique-root preparation in O(N^3 log N), but the prefix counterexample shows precisely why that alone does not complete the comparison.

## First unresolved improvement

A sufficient next lemma is uniform b-sensitive progress:

    For every deterministic reference word of C N^2 gates and every
    entrance discrepancy of positive even distance b,
    P(distance falls by at least two) >= c min{b/N,1}.

This is unproved. The current proof gives only a constant multiple of max{b^2/N^2,1/N}; its weakest radius is b of order sqrt(N). The b/N lemma would remove the polynomial sqrt(N) loss, but the present phase argument would yield O(N^3 log^2 N), not automatically O(N^3 log N). A further scheduling or entropy argument would be needed to remove that logarithm.

Single-middle-deck triple counting cannot extract the missing b: repeated births can accumulate in the same marked cycle and be erased at one long encounter. Multiple short resets create fresh uniform edges, and their frequency is of order b/N^2 in the fixed-gate example, but a general prescribed-word renewal/marking argument has not been established. Symmetry of each odd-neighbor K_a, including a uniform star-graph spectral-gap lower bound 2/N^2, is a useful exact ingredient rather than a solution to that survivor/ensemble correlation problem.

## Scope and boundaries

The target remains the full global uniform fixed-length identity fiber and the existing lazy exact same-product pair/{3,4,5} comparison. This worker changes no sampler kernel. Products act rightmost first. N=2 has no distinct same-parity distance-two deck. The D2 proof works at N=3, including immediate contraction at reset. Odd identity lengths remain empty; m=0 and the N=2 even fibers are singletons; m=2 lies outside the dense theorem. No sparse-regime improvement was investigated by this role.

All artifacts are confined to experiments/20261215-120622-gap-frontier/roles/reset_excursions/. No shared source, manuscript, handoff, skill, commit or push was changed by this worker.
