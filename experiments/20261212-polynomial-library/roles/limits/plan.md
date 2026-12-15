# Small-library necessary conditions

Date: 2026-12-12. Worker role: limits.

Target: uniform on literal, ordered, fixed-length identity words over a
finite inverse-closed alphabet A of distinct elements generating G, with
I in A. Products act rightmost first. Edges replace a contiguous k-slot
block by any equal-length block of equal G-product, 2 <= k <= b. Laziness
and positive choices of window probabilities do not affect components.

Obligation: determine what uniformly bounded component count would force
on the group defined by all short relations, with a witness-length bound
relevant to m polynomial in N. Separate presentation information from
fixed-length connectivity. Also correct the transposition alphabet count.

Method: self-contained group-presentation and Schreier-generator proofs.
No numerical experiment, external theorem lookup, or sampler mutation.
Failure mode: short-presentation equality need not give a derivation that
fits the prescribed number of slots.
