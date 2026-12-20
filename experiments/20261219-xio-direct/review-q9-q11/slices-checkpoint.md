# Q67 checkpoint: a lift for arbitrary inverse-power success

20 December 2026. **Provisional; internal constructive proof.**
[Q67](../random-slices.md), [December B](../plan.md), N=2^n,
rightmost-first positive NCT. No algorithm for the initial task
is assumed to exist. The original Q67 joint sampler checks out:
switch a preallocated draw, use its F to sample the ambient
space by uniform extension of the direction, and regenerate all
contexts *before* selecting successful lists. Do not retain frame
tapes or condition a comparison on success. The Q32 input bound
charges each accepted flat once per requested bit, not per point.

Different approach from the relative-variance improvement. Lift
the known table to one larger NCT word on (x,j,t), evaluating
the j-th output bit after translating (x,j) by G(t). Here j
is a padded bit index, t has a small linear number of bits, and
every nonconstant linear combination of G has exponentially
small correlation with every affine sign of t, via bilinear
forms. Thus the pullback of **any** indicator on (x,j) has
exponentially small nonconstant Fourier coefficients.

Randomly restrict this pullback by successive affine hyperplanes,
stopping at a linear dimension. A coefficient can grow by more
than a tiny amount only if two large coefficients pair, including
the constant coefficient. Parseval bounds their count. When
there are exponentially many possible normals at each step,
linearly many such collisions cost exp(-Omega(n^2)). Thus the
mean of any fixed indicator on the projected flat is accurate
to exponentially small error, even after retaining a family
of inverse-power probability. Need this for each fixed Q32
space, not simultaneously over all possible indicators.

For routing use a random original x-space S. Condition only the
pure x direction of the larger flat to be inside S, preserving
the tag projection rank law. Pinning the tags then costs one
small exponential factor, below the saving. Next check the exact
two-way sampling, the concentration within that conditional law,
and how to charge only the successes actually used.
