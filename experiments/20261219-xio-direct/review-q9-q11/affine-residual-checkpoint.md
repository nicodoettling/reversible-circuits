# Q93 checkpoint: factor the transformed table in square blocks

20 December 2026. [Q93](../affine-residual.md), [December B](../plan.md).
Internal constructive proof only. No obstruction found in (93.2),
the whole-product price or the Q32 substitution. In the proof fix
one optimal W for every enlargement. Each new a_i+v_i lies in W
outside the old U, even though no such choice is an algorithm input.
An exception charge e inserted into r also enters G(r+e).

**New table-only alternative.** Write b=ceil(h/2) and m<=b a
positive integer. Pick m independent column directions; on those
bits transform each row to its multilinear coefficients, leaving
b-m other bits untransformed. At each of the 2^m coefficients
divide the rows into groups of K=2^(b-m). Factor each K by K
matrix independently. A rank-r component costs O(poly(h) r I 2^m)
in total. If the rest has D nonzero (row,coefficient) fibers,
each an arbitrary K-bit string, it adds only O(poly(h) K D).
No support or decomposition need be known. Inversion costs one
monomial test for each coefficient block, not another 2^m copies.

For example each row may include a sum of unrelated functions
each missing a constant fraction of the column bits. Sample m
coordinate directions without replacement. A random coefficient
is zero for one summand as soon as it contains a missing variable.
With m a sufficiently small fixed fraction of b, the average
surviving fraction is exponentially small, and all choices of
the direction subset can be tried. This decouples the row
library size from the global rank cost. Next: constants, more
general directions and nested choices, and the same-wire price.
