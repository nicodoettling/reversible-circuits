# Mass-role checkpoint

Status: analytic work in progress, 2026-12-11.

Target: uniform literal length-m identity words over the distinct full
at-most-three-wire permutation alphabet A_3(n), including one identity.
Products act rightmost first. The inherited heat bath uses contiguous
windows of length at most a fixed b, with every same-product replacement
available; its lazy probabilities do not affect components.

Proved counting step: d=|A_3(n)|=1+n+21 binom(n,2)+40253 binom(n,3).
For even m, inverse palindromes give |Omega_m| >= d^(m/2). The explicit
previous family of binom(n,2b+2) disjoint rigid components, each with
2^(m-1) words, therefore has stationary mass at most

    (1/2) binom(n,2b+2) (4/d)^(m/2).

Consequently this particular bad family is exponentially rare; its
existence alone does not disprove a giant component within a Spin sector.

Second step under review: the canonical lifted walk on 2.A_(2^n) is
symmetric, aperiodic and generating, so its two central return
probabilities converge to equality. This makes the two Spin sectors
asymptotically balanced. A generic diameter-based bound should give an
explicit polynomial-in-N sufficient length, using the previous
borrowed-wire controlled-NOT construction to synthesize point 3-cycles.

No numerical experiment has been run or is needed for these identities.
No claim of a giant component or mixing within a component has been made.
