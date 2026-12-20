# Binary route checkpoint, 2026-12-19

Base 55749c98b892df5026e5db3920b08ad8f8d033fa plus the uncommitted
[Q9](../common-affine.md). Target: [December B](../plan.md), specifically
Section 5 Step 2 of Q9, with the supplied representations. Proof only.

**Proved at author scope, restricted.** Group rows into squares of
side Q = 2^floor(m/2). Publish parities of the actual bits along
parallel lines for each of 2D-1 directions, where D is a fixed power of
two. Through any particular row the lines have disjoint other points.
Subtracting their known affine parts gives line parities of exceptions.
Their majority, added to the row's affine term, works for loads < D.
Majority here is the degree-D elementary symmetric polynomial over F2.
Expand in the public parity bits and H, then add a uniform null vector
of this public evaluation map to the supplied expansion coefficients.
The entire law is identical for equal tables whenever the majority
residuals agree. Group all H terms before multiplying by parity bits:
the large (bucket, line, column) lookups do not incur the rank factor.

Q9's actual height O_d(k^d) allows D=64, hence in particular load 32,
with exponent slack. Arbitrary capped inputs admit sparse residuals:
one row sees fewer than 2D Q other rows in its line tests, each with
at most s marks. Printing this residual gives correctness and saves
an exponent, but is not a general comparison. **Unresolved:** protect
changes in the residual at larger loads. Next: give the exact change
formula and complete length and probability accounting.
