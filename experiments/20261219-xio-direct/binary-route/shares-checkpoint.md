# Q76 share compression checkpoint

20 December 2026. Target: [Q76 Section 1](../independent-batches.md),
whole published batch given the original keys, not individual
output privacy. No setup, comparison B.

**Partial.** With Q9's ordinary binary local generator, H at each
address has constant locality and degree d. Encode each input bit
column s across the r slots as t=s+A x+e with fresh x and sparse
e, A common r by k. Q8's ordinary decision comparison directly
simulates all row fields (A,t). For each address, expand H(t+A x)
as a polynomial in the row variables t and A. Its bank costs
only k^O(d) options with k a sufficiently small fixed power of M,
and its honest error is at most locality times the noise rate.
The evaluation is homomorphic in the sense that it needs a row
share and a shared polynomial, not a row-by-address share table.

This alone does **not** simulate the joint release: the polynomial
uses the same x as the masked row fields. The next step is to
isolate what can be published along with those fields using only
ordinary independent comparisons. No comparison conditioned on
private coins is an input.
