# Scalar-free tag checkpoint

21 December 2026 on 146675c with the experiment delta.
Temporary constructive branch. Only the issuer identity and
the ordinary DDH comparison on common features are in scope.
No tests or assessment of a premise. The separate change of
feature generation is outside this calculation.

Use M addresses, d public features, r output slots. Transpose
the question so H is M by d. Given an extra common feature
U=sum_i Y_i, the erased fit

    B'_t = b_U - sum_(i!=t) B_i

differs from B_t by a vector whose H image is the negative
of the **aggregate** error S. The other coefficients are
unchanged. This feature can also include a genuine helper's
answer provided its known coefficient and error participate
in the sum. Enforce exact output by carrying the correction
matrix F=Y-H B, not by opening any error test at t.

The useful direction is to change the **right** factor of
a block representation F=X Q, with X a block diagonal
dictionary (one rectangular matrix per address block).
One global DDH matrix W with two rows suffices regardless
of the number of blocks. Plaintext C=H V-X R is independent
of W. Programming a hidden combination of W to e_t changes
V and R by a common rank-one translation, leaving C fixed.
Only the aggregate X delta=H lambda is needed; no individual
block has to lie in the H space. This part completely avoids
the unknown scalar in the question.

Issue still to resolve: a compact X available in both
experiments. An ordinary sparse description of the errors
can depend on the missing trajectory. Small local ranks
alone do not supply identical factors. See
[the detailed calculation](scalar-free-tags.md).

**Update on the partial-coefficients question.**
[Difference-only](difference-only.md) eliminates the
need to include individual error columns. Select in
the common affine coset using Y; the exact target in
the coupling is then an approximate table. For X=H
the coset is the full H space, so selection is now
the utility problem. A pivot projection, common flags
for partial fits and a deterministic logarithmic-loss
algorithm for incidence dictionaries are provided.
No general utility or price guarantee obtained.
