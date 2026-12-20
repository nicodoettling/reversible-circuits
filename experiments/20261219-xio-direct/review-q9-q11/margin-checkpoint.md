# Q51-Q52 audit checkpoint

20 December 2026. **Keep, no blocking issue found.** [December
B](../plan.md), rightmost first. Internal proof reading only; no
experiments or premise assessments.

* [Q51](../erased-translation.md) 46-86: given the chosen set and
  its part bit the full U is determined. The anchor removal is
  uniform by an invertible binary map at ordinary W. In the
  programmed comparison W uses both supplied x,y and independently
  drawn c,c'; the two anchor readings agree. Use the same x,y on the
  other part, with fresh publisher coins. Empty and one-element parts
  need no subchallenge. The two gap and error sums are valid.
* Q51 111-163,324-346: color only distinct coordinates. Fixed
  coloring and U leave independent active label positions across
  the selected parts. Array fillers are sampled per use, and other
  groups are regenerated conditional on the active positions from
  both arrays. The event fixing the lookup truth bits costs one
  factor 2^(2^r) per assignment; the event can be checked in the
  comparison itself. No cross-group independence claim is needed.
* Q51 165-320,348-379: the affine basis should include its constant
  coordinate; the simultaneous-equalities version uses only the
  positive row span and linear images preserving its prescribed
  zeros. The contraction bound p^(-1) per projection applies also
  to repeated public rows. In the clipped update, the squared-step
  charge is 1/(4(r+1)); clipping preserves the decrease. The
  degree-r coefficient cancels by the equal opposite weighted
  counts, with the two parity cases handled separately. No inference
  on iteratively reducing the degree follows.
* [Q52](../tuple-margin.md) 50-109: the off-diagonal test has
  Frobenius norm 1/sqrt(2). The projection for a negative direction
  is rational and has norm 1. Positive pivots and back substitution
  have the stated minor bounds; zero diagonals require the indicated
  off-diagonal check. Rounding adds at most
  2DB/(128D(B+1)) + (128D(B+1))^(-2) < 1/8 for D>=1. Factor
  rounding preserves the 7/16 margin. Empty lists bypass division.
* Q52 111-178: four-wise signs, second moment 3(B+3)^2, and
  conditional centered-square minimization give error <=3/49.
  The (9/8)^T growth is smaller than 2^(T/2)/M at the chosen T.
  The expansion above the dyadic lookups is polynomial in log M;
  no multiplication of the two lookup lengths occurs.
* Q52 189-304: the progress bound scales as tau^2; the fourth-
  moment Cauchy bound for a single tail is sqrt(48*4)/H < 16/H.
  The normalization for weights gives the displayed exp(-T nu^2/2)
  bound versus exp(-T nu^2/4) for a failed address. For an explicit
  bit model take a fixed power-of-two lower bound between tau/2
  and tau (or require polynomial bit length of the supplied tau).
  Then nu and every weight have the required lengths. The price
  sums in (32.1) use the chosen maps and all cosets, not the
  cardinality of the search bank. These proofs do not give
  unrestricted B.
