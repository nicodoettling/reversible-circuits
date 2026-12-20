# Trajectory pass: checkpoint

Q112 Section 8, 20 December 2026. A different rate tradeoff: for a
polynomial-length product of copies of P separated by independent
affine maps, list only the final images, prefix images and suffix
permutations. For any one split, prefix and suffix lists do not use
the separating map. Its randomization makes the suffix image sets of
different prefix guesses disjoint except on few records. Each final
guess therefore gives at most one consistent trajectory, and all its
coordinates can be found in parallel. In particular there is no
q-to-the-length substitution. Along the true trajectory a plurality of
final guesses consistent so far makes at most log2(q) mistakes.

The implementation question is supplying the true prior position to
that predictor cheaply, simultaneously for many addresses. I am
checking a block version using one true prefix anchor per block at a
random step of the product. The prospective guarantee is a fixed
exponent saving for the selector at pointwise probability N^(-kappa),
with errors inverse polynomial in n, not yet in N.
