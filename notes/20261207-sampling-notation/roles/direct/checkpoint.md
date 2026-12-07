# Direct-sampler notation revision: checkpoint

Scope: `sections/rank_recursive_sampler.tex`; only proposed files in this role
directory will be edited. The target remains the uniform prescribed-endpoint
transposition-word law. Products act rightmost first.

The full source section has been read. The revision replaces formal sums
`C_r`, `J_r` and permutation coefficients with explicit integer counts
`a_{r,L}(g)` and `b_{r,k}(q)`. Equation RR.5 will follow by counting the
stable-sort bijection. The star formula RR.6 will use a finite convolution
of nonnegative rational numbers. The old and star alphabet sizes will be
`d_old` and `d_star`, distinct from the count functions.

The main proof-flow improvements are an explicit inverse sorting schedule,
a token-bridge completion recurrence, fully stated sampling steps, and a
fixed-rank dynamic-programming base case. Endpoint counts will be normalized
as probabilities when used in the pointwise estimates. Existing equation
tags, theorem labels, asymptotic scope, and exceptions will be preserved.

Pending checks: compare all tags/labels, confirm the scalar recurrence is the
same coefficient formula, check exact branch normalization and base cases,
and identify any unresolved original proof step without strengthening it.
