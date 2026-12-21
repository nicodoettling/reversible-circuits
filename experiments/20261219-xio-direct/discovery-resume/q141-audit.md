# Q141 implementation and margin audit

21 December 2026, 146675c with the experiment delta.
[Q141](../prefix-laws.md), SHA-256
204f74d5e70dab6313b597b0e6460167ce335dd96112d8252f12f2b27f057bfa.
**Keep the transfer. No blocking error found.** Single-reader
independent audit of the stated calculation, not unrestricted
coverage. Dependencies: [Q134](../component-probes.md) for a
conditional triple on an injective affine query; [Q32](../fixed-subcubes.md)
Sections 2-4 for charts, literal sweep, repair and padding.

## Pricing

Use the [December B](../plan.md) model, arbitrary fixed polynomial
source bound, positive distinct-wire n-bit NOT/CNOT/Toffoli,
rightmost gate first. Row-image matrices multiply in chronological
order. In particular with a fixed prefix U the remaining inverse
questions use the transpose of the **entire** product, hence the
transpose of the suffix followed by U transpose. Both orientations
are linear, and the same sign must be used for both. With a
common-table positive-probability DAG (drop zero edges), suffix
expectations and conditional maximization give at least the best
expected utility under the current weights. A convex witness is
not needed by the algorithm. Its existence gives the lower bound
gamma uniformly over those weights. Denominators of products over
paths divide the product over all edges; take reduced rationals
or use common denominators. A normalized signed expansion still
needs the stated *efficient public description*, not just an
absolute mass bound on an unrepresented list.

For gamma=2^(-floor((1/4-eta)n)), T=ceil(64(n+1)/gamma^2),
lambda=gamma/2, a nonpositive total has weight at least
(1-lambda^2)^(T/2)>=exp(-T gamma^2/4). The upper bound on the
entire mass divided by this is <=2nN exp(-16(n+1))<1. Hence
there is no tie, and exact dyadic updates use O(T n) bits per
coordinate up to fixed additive terms. Failure of the pricing
test certifies that these experiments did not have the claimed
convex margin; it says nothing about alternative experiments.

## Literal implementation and exponent

* The largest prime powers <=2B+4 are pairwise coprime. The
  valuation of the central binomial counts at most one carry per
  relevant prime power by the factorial identity. Thus K is at
  least 2^(2B+4)/(2B+5)>2^(B+1). The centered representative of
  the CRT sum is unambiguous. Zero is rejected, the negative
  representative is in the upper half, and H<K sum p gives
  sufficiently many translates. K has O(n log(n+2)) bits,
  not that many *values*. No enumeration of K residues is used.
* The extra swap for an even modulus is disjoint from all four
  reserved labels in the commutator. Its order divides that
  modulus, so it never changes the distinguished point action.
  Conjugating (0 a b) by the total rotation gives (u a b);
  with (v c e) it commutes for u!=v and the commutator is
  (v a c) for u=v, taking ABA^(-1)B^(-1). The action is
  identity elsewhere, including on the swap labels. Any triple
  is an affine conjugate since two distinct nonzero differences
  are independent over F2. Both constant powers and powers
  conditional on a bit use O(p) triples. In particular p=2 and
  the empty literal word cause no initialized-label exception.
* Sum the one-hot constants for the residue choices, allowing
  enough high bits for K sum p. Balanced carry-save reduction
  and composition of the two-output carry truth tables have
  binary AND/NOT depth O(log n) above polynomially many residue
  tests. Thus commutators duplicate at most poly(n) times. Each
  residue test uses O(T poly(n)) single-bit calls, **not T to
  a power**. A long parity in the subsequent record scan uses
  the common even double swap followed by conversion once.
* At an interior transition with a supplied bits on the longer
  side there are c=n-b-1-a other context bits. For each fixed
  completion index, XOR those c bits into the n-a missing
  positions. Together with the a bits this is injective, and
  each fixed context sees a bijection from indices to completions.
  The inverse chart preserves both properties. At each end the
  fixed slot and pinned bits likewise leave an injection. The
  tag and rejection predicates are applied to the full records
  after substitution, not to the putative unshifted completion.
  Thus Q134 applies to the actual query; the b+1 (or more)
  local bits eventually supply every needed label.
* For fixed 0<eta<=1/16, b=floor(eta n/16) and h=floor((n-b-1)/2),
  even allowing L<=N^(eta/2), the label exponent from (141.3)
  is at most

      1/2+eta/32 + 1/2-2 eta + eta/2 + o(1)
           = 1-47 eta/32 + o(1) < 1-eta.

  Using the weaker 1-eta in Q32, the two repetition exponents
  are <=1-11 eta/16 and 1-27 eta/32+o(1), respectively.
  The N/sqrt(2^b) term gives 1-eta/32+o(1). This leaves strict
  slack to 1-eta/64. z=floor(n/3) meets the chart constraints.
  The bootstrap is deterministic and uses neither a solver
  for the supplied bit functions nor another spelling of P.
  Identical full words follow on passing tables only, with
  unequal lengths and repeated calls allowed; fallback preserves
  exactness, not comparison. Use the Q32 finite conventions.

## Conditional laws

In (141.4) sum only for i>=1 unassigned and S later.
For (141.5), the subtraction uses consistency at time j-1,
not a multiplication of conditional means for that prefix.
At depth l=0 along a depth d0 expansion one still needs one
further gate marginal, hence r=d0+1 is right. Even if a selected
gate is deterministic the two signs are valid contributions
and may cancel. Counting them both gives the displayed W by
the binomial sum identity. For t<=(n+2)^D and l=d0<=c n/log2(n+2),

    log2 W <= log2(l+1) + l (1+log2(max(1,t)))
           <= c D n + o(n).

For c D < 1/4-eta the mass cap holds eventually. Duplicating
only the correction calls costs poly(n,s) to the power O(d0+1),
polynomial in N. Depth t-1 reaches all relevant corrections
but is not an allowed size claim at arbitrary t. For t=0 take
identity. The odd-parity family is consistent: until full depth
the prefix projection kills each centered term. The approximate
projection method only generates candidates; an additive
feasibility tolerance does not control ratios at tiny masses.
The actual DAG test is required.

Python 3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_prefix_laws.py

The [script](../check_prefix_laws.py), SHA-256
603ca30831f4b0d34f31e42b2fba04ea44598fce0f1cc2a69a4d61dce1a2c355,
reproduced [the data](../prefix-laws-results.json) byte for byte,
including 8,177 CRT cases, 480 noncommuting subproblems and
minimum signed surplus 64 on the particular 48-question example.
These are not checks of public generation for arbitrary P.
The first missing step is the public margin, not sign extraction.
