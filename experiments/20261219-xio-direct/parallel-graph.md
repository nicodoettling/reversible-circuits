# Q23. Parallel graph verification after a partial prediction

20 December 2026. **Author result, unconditional, restricted.**
Use the [December B](plan.md) model and [Q22](threshold-layers.md)
notation. A long sequence of threshold updates need not be unfolded
into one formula. Only linearly many independent coordinates, not
all of them, need a short direct formula in each direction. The
remaining rules can be checked in parallel against proposed labels.
The proof also permits independently constructed approximate graph
tests that make sparse errors on the **pair** space.

## 1. Sufficient semantic conditions

Fix rational 0<rho<=1/8, k=floor(rho n), N=2^n. Use the actual graph
G={(x,P(x))}. Suppose a fixed deterministic poly(N,s) procedure
on the table produces the following finite data or reports failure:

* A whole-product A5 test on 2n bits defining a set G0 differing
  from G on at most 2^(n-k/2) **pairs**, of length <=2^(k/16).
  This is a count, not a fraction of the N^2 possible pairs.
* Two rank-k binary linear maps A,B on n bits, and whole-product
  predictors p(x),q(y) for B y and A x respectively on G. Allow
  up to 2^(n-k/2) erroneous records in each direction. Total length
  for the predictor bits on each side <=2^(k/16).

Input wires to tests are the indicated variables; they are not
extra wires in the emitted NCT word. All success conditions can
be checked on the table by enumeration. No alignment of A and B
is required. They need not describe a common quotient.

**Claim.** On passing inputs the exact same-wire deterministic
conclusions of Q22 hold with its exponent rho/200. All other
inputs retain correctness and length only. In Section 4 we obtain
these data from a more general threshold closure than Q22.

## 2. Rank margins in the routing charts

Use the combinatorial routing of [PS](review-q9-q11/pooled-slices.md)
Section 5 with h=floor(n/3), chi=rho, b=floor(chi h/16), M=2^b,
m=n-b, tag width l=b+ceil(b/2), tuple parameter d=ceil(200/chi).
Use P7, publisher/charts-v1.md on the uncommitted
campaign/xio-pairing-free-20261219 base 1172f72 pinned in PS.
At each transition the common address and fixed tag specify e_x
bits of the input chart and e_y bits of the output chart with
e=e_x+e_y=m-1+l>=n. At the two ends these are (n,0) and (0,n).
Within each chart these are distinct specified coordinates.

For every block shape choose the side with fewer specified bits,
breaking ties in favor of y. Require that its specified linear
forms be independent of the corresponding k-space (row space of
B on y, A on x). The smaller number is at most 3n/5 eventually.
Under independent uniform affine charts, the expected number of
violations, counting each offending nonzero vector in the k-space,
is at most

    (m+2) (2^k-1) (2^floor(3n/5)-1)/(2^n-1) = o(1).

Add that nonnegative integral count to P7 Section 4's objective
V/(4 V0)+Z. Its initial expectation is still <1 eventually,
since E V<=V0 and E Z=o(1) at these parameters. The old dyadic
deviation and tuple conclusions therefore survive, with zero new
violations, by deterministic conditional expectations.

For clarity the extra conditional expectations can be computed
without enumerating bases. At a prefix of p independent rows of
one chart, if a tested vector is already spanned, check its unique
coordinates for support within the specified index set. Otherwise
its coordinates in an ordered uniform completion are uniform on
all strings with nonzero suffix of length n-p. Indeed an arbitrary
invertible change of remaining basis and a shear by the fixed
prefix preserve the completion law, and act transitively on these
strings. If j of the specified positions are in the prefix and
t remain, the probability of membership is

    2^j (2^t-1) / (2^p (2^(n-p)-1)).

No off-span case occurs at p=n. Bias bits do not affect these tests.
All vector enumerations cost poly(N), and all counts have polynomial
bit lengths in n for fixed parameters. Use the original P7
conditional expectations for the other two summands.

## 3. Parity first, then isolation

Consider a shape with fewer y labels. Use the table

    G1 = G0 intersect {(x,y): B y = p(x)}.

Its symmetric difference with G has size at most 2*2^(n-k/2):
any extra point was already extra in G0, and a lost true point
was missing from G0 or was a prediction error. For fewer x labels
use A x=q(y) instead. Compute both actual difference lists at the
compiler. In particular a point rejected by G0 is not counted as
an extra point merely because the predictor errs.

For fixed external address variables and tag constants, enumerate
all choices of the other n-e_x input chart bits. This makes x
affine in the address, so compute p(x). Combine the specified e_y
output forms with B. By Section 2 they are independent. Complete
them to a basis once. Enumerate the n-e_y-k remaining coordinates,
allowing for the known output chart biases. Thus each proposed y
is affine in the address and the predicted bits. This works even
when p is wrong and proposes every pair meeting the affine conditions
and prediction **exactly once**. Test G0 on each proposed pair and
the required P7 filter on those labels. At transitions include
both slot tests for retention, the tag, input patterns and desired
label or pile bit. At the ends, for a given original slot, read
the unique true pair **before** testing retention: the sorting
procedure also compares unretained records. The number of
proposals is

    2^(2n-e-k) <= 2^(n-k).

The same argument interchanges input and output on the other shapes.
A computed Boolean variable replaces one instruction by a constant
number of copies of its whole-product program (the fixed five-state
control rule of Q7 Section 4). Linear combinations and the fixed
filters cost polynomial factors. Each candidate therefore costs
<=poly(n) 2^(k/8) including the possibly multiplicative prices
of the graph test and the predictor.

Calculate each requested **parity** on G1 by linear-cost XOR. For
each record in the difference list test the specified bits against
the address and apply the same filter to the constant record.
XOR these correction bits into the parity *once per parity query*,
not once per proposed pair. This yields exactly the parity on G,
with total length at most

    poly(n)(2^(n-7k/8)+2^(n-k/2)) <= poly(n) 2^(n-rho h).

Do not apply a constant-occupancy bound to G0 or G1. Only after
parity correction use P7 Section 3: projections onto a constant
number of coordinates and the bit parities propose all isolated
records of the true occupancy-bounded list, from which the desired
rank is tested. To see the isolation step explicitly, each true
record has at most K-1 others to separate, K=2^d. A choice of at
most K-1 coordinates of x isolates it, since G is a permutation.
Even a nonisolating odd cell may generate a spurious bitwise XOR;
require all parities after further restrictions to patterns on
at most K input coordinates to equal the singleton's indicators.
Indeed, if these checks pass but the two sets differ, one point
in their symmetric difference of size <=K+1 could be isolated by
<=K coordinates, a contradiction. Deduplicate proposals before
ranking. The cost is polynomial in n for fixed K.
The resulting bound is the B_lab needed by Q22 Section 3.
Apply its routing, verification, exact padding and finite rules.

## 4. An actual class with up to n dependent updates

Use Q22 with this relaxation:

* In **one** direction all coordinates belong to its ideal closure
  after any number of layers, using w+l0<=rho n/65536, with
  l0=ceil(log2(n+2)). The closure stabilizes after at most n strict
  increases, since it starts with dimension n+1 and has dimension
  at most 2n+1.
* In each direction by a depth D satisfying (22.1), at least k
  independent output masks are predictable: the functions x ->
  b P(x), for b in a k-dimensional row space, already belong to
  the ideal closure. This counts masks even if a function happens
  to be affine in the inputs. The two early constructions and the
  full closure may have different admissible parameters.

These properties are sufficient; the compiler uses the actual
admission rule rather than checking ideal membership. Run Q22 to
stabilization for the first condition, and independently for both
early families. Try allowed parameters deterministically. At an
early family find k independent output masks by testing span on the
table and extending a basis in fixed order. The composed predictor
bound of Q22 gives length <=2^(k/16) for all k bits eventually and
at most 2^(n-k/2) joint errors. This supplies A,B and the two
predictors even if they are unrelated.

For the long computation, read every retained column on (x,y) as
its actual affine expression in **both** variables. Enforce all
affine identities of G using a basis of the relations of its
constant, x and y columns by ordinary elimination. Include the
following tests in parallel: each appended basis bit must equal
its selected majority evaluated on the earlier affine expressions,
without formula composition. Use their conjunction for G0.
At true points at most the number in (22.3) fail: each individual
retained test is applied to its true operands. The union charge
uses only the at most n new bits, regardless of the depth.

For every fixed x at most one y can pass. Indeed all appended
basis values are determined successively from x by these equalities;
once determined they fix all y by the enforced affine relations
and full span. This is also why one must impose the affine identities
when the coordinate columns on G are dependent. Consequently at
most one extra pair can be created per lost true pair, and twice
(22.3) fits the bound in Section 1. The single-layer majority
cost of Q22 applies to each separate test. The additional affine
tests and the balanced AND of all tests cost only poly(n).
Thus the price is <=2^(k/16) eventually **without** an n-fold depth
expansion. This proves an unconditional construction at the stated
scope. It needs no syntactic layers at the input.

For instance in the triangular example of Q22 one may take k
unchanged control bits and then n-k successive singleton updates,
each depending on any earlier input and output bits by a signed
threshold as there. Affine changes of coordinates are still
allowed. The k control masks are present already at the start
on both sides and the rest close in at most n steps. More generally
two unrelated banks of early threshold predictions are allowed;
only the graph verifier needs to go to completion. The qualification
is a **sufficient** condition, not a separation from Q22 by a lower
bound on its least possible depth.

**Open.** No proof that all short NCT words admit the verifier
and the two early predictions. Internal gate values need not be
coordinate functions in V. Neither successful estimation of some
bits nor a one-sided many-to-one predicate by itself entails the
sparse graph error bound.
