# Count and probability audit: checkpoint

This is a bounded editorial equivalence check of
`papers/transposition_identity_samplers/sections/rank_recursive_sampler.tex`.
The target is uniform on the fixed-length endpoint fiber; multiplication is
`(ab)(x)=a(b(x))`. No sampler implementation or asymptotic claim is changed.

The source section and relevant project instructions have been read. The
stable-sort map preserves endpoints and gives the counting identity directly.
The final-star recurrence uses `q tau_i`, and the token condition must be
`q(g^{-1}(r))=r`. These are consistent with the declared convention.

The approximate old-long weight has a necessary factor `r`, because the
parity-uniform endpoint probabilities are `2/(r-1)!` and `2/r!`. The one-rank
TV argument must compare weights on the same `(k,h)` space, before the common
integer rescaling used in RR.15, and then apply identical conditional kernels.

Pending: inspect the proposed replacement; independently check the finite
convolution version of the star count, exact conditional probabilities and
small endpoint fibers; record the normalization and retention arguments.
The external star-factorization and spectral theorems remain inherited
dependencies, not newly certified literature results.
