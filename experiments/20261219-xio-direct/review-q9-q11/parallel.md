# Q23 audit and routing by a short list of affine residuals

2026-12-20. **Keep, proved here at internal scope, restricted.**
I checked [Q23](../parallel-graph.md), SHA-256
`203545f16526d8ad80d4affb3c7ab5a0edecf1b2ed0525199201fd726ad73b95`.
No blocking error found. Sections 2-6 remove **both** early
predictions for a subclass of Section 4, including unrestricted
depth with **constant** normalized threshold mass in just **one**
orientation. Only a linear fraction of the independent updates need
this bound; even that condition can be localized by a short header.
I do not obtain the whole growing-mass case.

The target throughout is [December B](../plan.md), not uniform words
in a fiber. Positive NCT words, original wires, rightmost acts first.
All tests and choices below are deterministic on the complete known
table with fixed public tie conventions. No primitive or new postulate
is used.

## 1. Audit

P7 below is publisher/charts-v1.md, uncommitted in
campaign/xio-pairing-free-20261219 at base
1172f728be6dc00b0588a6f7540a22a2a9962d60 in the directory in the
December plan. I rechecked SHA-256
`cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77`
and Sections 3-6. Neither its chart hypothesis nor a publication
assumption is needed.

* **Q23:38-80.** The tag uses disjoint low positions on the two
  charts, outside the common m-1 positions. The smaller side has
  <=floor(3n/5) constraints eventually, also at the ends. For an
  off-prefix vector, completion coordinates range uniformly over
  strings with nonzero suffix, by the invertible suffix action and
  shear of the prefix coefficients. The numerator at line 75 counts
  exactly the favorable strings. For an in-prefix vector there is
  just the fixed support check. Count once per shape, not per tag
  value. Add these counts before fixing either chart. In P7's
  tuple recursion, if U is the current row span and H annihilates
  the differences, precisely (U+H) minus U raises dim(U intersect H).
  Count H minus U on constrained rows. The pair law for the dyadic
  objective uses the unfilled biases to uniformize one record; the
  differences use no biases. Thus all three conditional expectations
  are available. Here d(l-b-1)>n+Omega(n), so Z can still be zero
  with V<=4 V0. More than 2^d records in one true block and tag
  would extend an independent tuple on both sides, since the union
  of the two forbidden affine spans covers at most 2 times 2^(d-1)
  records at the last extension.
* **Lines 84-125.** Complete the smaller-side forms and predicted
  forms to a basis once per shape, subtracting the specified chart
  biases. The other side is complete before evaluating the predictor.
  Enumeration is bijective even on mistakes. Substitution can multiply
  the two lengths, as charged. The filter uses the chart labels of
  the proposed pair, not tests of actual membership in G. Apply
  exactly that same filter on the symmetric-difference list. A lost
  pair can be absent from the predicted affine fiber; do **not**
  impose the predictor again on its correction.
* **Lines 127-140.** At a transition retain both low-slot tests
  (<M-2), the fixed tag, and the requested input patterns and bit
  masks, including each pile bit as needed. Only corrected parities
  see the occupancy guarantee. The singleton check is on x labels
  since G is single-valued; the extra restrictions separate any
  point of a difference of size <=K+1. Deduplicate before testing
  rank by smaller distinct proposals, with the pile bits read by
  their associated parities. At an endpoint, on fixing an original
  slot and the external address there is exactly one true pair.
  Read its label bits by parity **before** testing retention: the
  endpoint sort compares even records that will not be retained,
  using retained-first order. Do not delete these labels at lookup.
  The three external bits temporarily used in P7's rank counter
  specialize these same endpoint comparisons at eight patterns.
* **P7 costs.** The XOR conversion via a common double swap and
  two conjugates back to a cycle is linear, on all five states.
  Fixed K costs only poly(n) above a parity. The endpoint insertions
  use O(M^2) rank cases, O(M) triples each, O(M^2) controlled
  comparison copies per triple, with the last two slots as reserves.
  In a sweep, before departure a kept record at k-j' is <=M-c'-6;
  after arrival its M-v'+l' is >=M-c'+5 at a subsequent event,
  by the respective dyadic discrepancies. Thus neither the boundary
  parity swap nor the wrong half-rotation touches it, including in
  one pile. Destination offset restores l' beyond the 0,1 correction.
  The address-specific offsets cost poly(n) N/M, and the exceptions
  and final even correction cost poly(n) N/sqrt(M). This gives
  exactly the three [PS](pooled-slices.md) Section 5 terms, with
  the advertised slack for padding.
* **Lines 146-190.** Use affine representatives for the majority
  inputs from the earlier **true** columns and impose a basis of
  all affine identities. In fact for each fixed source point the
  equalities determine exactly one candidate: the independent
  linear parts of the input and appended columns are coordinates
  on the affine hull. The forward uniqueness estimate alone
  suffices, even if the resulting table is not injective. For a
  closure in reverse, interchange the sides of this argument.
  Twice (22.3) bounds the pair error; no formula unfolding is
  needed. The cost uses w+l0 once per parallel majority, with
  polynomial overhead, not n times in the logarithm.

## 2. A substitute for both predictors

Write records as (x,y) with x the source in whichever orientation
has the complete closure, and y its image. Both marginals of the true
graph are uniform. Use fixed rational 0<rho<=1/8, 0<lambda<=1 and
an integer C>=1. Put

    gamma=1/(2C),     tau=lambda gamma^2/64,    t=floor(tau n),
    delta=tau gamma^2/32,          chi=min(rho,delta),
    E=2^(n-ceil(rho n)).

Take a semantic G0 test of length <=2^(delta n) on pairs with
<=2^(n-floor(rho n)/2) pair errors. It may be the parallel test of
Q23 Section 4. Use no p(x), q(y) or early-depth criterion.

Here is a sufficient condition on the **records**. Have at least
lambda n families of signed affine checks of the form

    (-1)^(a x + b y + c),                                           (R1)

with binary operations in the exponent. Within each family a
nonnegative weighted sum of its signs of total weight <=C is >=1
on G off <=E records. Signs may be reversed using c. Require that
choosing one sign from each family gives independent b masks.
There is **no** independence condition on a. The families and
weights need not be supplied. Section 5 gives the direct criterion
on long threshold closures.

**Claim.** There is an unconditional bounded poly(N,s) deterministic
compiler as in Q23 with eventual public length
2^floor((1-chi/200)n). Instead of a short prediction, use t affine
equations with a list of allowed joint discrepancies. Their row
masks will be independent on **both** sides, and the list will
save a linear number of bits on every routing shape.

## 3. Constructing the equations

Start all graph weights at one. Use the Q22 retirement rule before
each round with m0=8 C E: until no violation remains, retire one
point of weight greater than the current active total divided by
m0. Normalize to p. Among all signs (R1) having both a and b
outside their respective previous spans take a best one on p,
declining on correlation less than gamma. Here correlation means
the mean of the sign, i.e. agreement of the equation with zero
minus disagreement. Multiply the active weights of disagreements
by 1+theta, theta=gamma/2. Stop after t equations.

While running, d0 retirements leave active total at most
N (1+theta)^t exp(-d0/m0); before or just at half removed it
is >=N/2. Hence at most m0(t+1)+1 retire, so half cannot be
removed eventually. In particular

    max p <= min(1/m0, 2^(t+1)/N).                                  (R2)

The first cap controls the exception sets. Each family supplies
a sign of p-mean >=3/(4C)>=gamma: the mean of the weighted sum
is at least 1-(C+1)/(8C). Take one such sign in each family just
for this proof. Discard masks b already in the previous span;
at most t are discarded by independence. Write s0>=lambda n-t
for the remaining count.

Suppose all remaining a are in the previous a span. Then the
vectors (a_i x+c_i)_i take at most 2^t values. On uniform records
(b_i y)_i is uniform on s0 bits. For each fixed pattern the chance
that the mean of the s0 signs against it is >=gamma/2 is at most
exp(-s0 gamma^2/8). This is the elementary fair-sign exponential
bound: the generating function of one sign is cosh z<=exp(z^2/2),
then take z=gamma/2. Union over the patterns; **no** independence
of x and y is needed. By (R2) the event has p-mass at most

    2^(2t+1) exp(-s0 gamma^2/8) = exp(-Omega(n)).

Indeed s0>=lambda n/2. But its p-mass must be >=gamma/2 because
the p-expectation of the mean sign is >=gamma and the mean is
at most one. This contradiction proves an admissible choice
exists at every step. The construction only enumerates <=2N^2
affine signs per round. Integer-scaled weights have O_C(n) bits.

Write H(x,y) for the t-bit affine vector so obtained, and put

    L={z: weight(z)<=(1/2-gamma/4)t}.

The final total is at most N [1+theta(1-gamma)/2]^t, since every
chosen sign meets the correlation threshold. For an active point
the final weight is (1+theta)^weight(H). The natural log gap is

    log(1+theta(1-gamma)/2) - (1/2-gamma/4) log(1+theta)
       <= -theta gamma/4 + theta^2/4 = -gamma^2/16.

Thus <=N exp(-t gamma^2/16) active records miss L. Also
|L|<=2^t exp(-t gamma^2/8) by the fair-sign bound. Eventually
these are at most N 2^(-2 delta n) and 2^(t-4 delta n),
respectively. Charge retired records separately. This is a joint
list: there is no assertion of an accurate coordinate prediction.

## 4. Parity and pricing

Use the Q23 charts at chi, replacing the k-spaces in the extra
objective by the two t-spaces of H. The expectation bound is
still o(1) since tau<=1/256. On every shape the equations H=z
together with the e specified bits have rank e+t. Indeed a
dependence projected to the less specified side has zero H
coefficients by disjointness and row independence there;
the original two chart sets are separately independent.

For each fixed z in L extend to a full affine coordinate system
and enumerate the 2^(2n-e-t) free assignments, inverting once
per shape at compile time. Each label is affine in external bits
and constants. Different assignments and different z cannot
duplicate a pair. Evaluate G0 and each usual filter. This is
exactly the parity on

    G1=G0 intersect {H in L}.

There are <=2^(n-4 delta n) proposals and each costs
poly(n) 2^(delta n). The actual symmetric-difference list of G1
with G has size at most

    2^(n-floor(rho n)/2) + N 2^(-2 delta n) + m0(t+1)+1.

Correct each parity once from this list, as in Section 1. This
cost and the proposal cost fit poly(n) 2^(n-chi floor(n/3)).
Use Q23's corrected isolation and P7 routing at chi, including
the inverse endpoint sort even when no inverse threshold closure
is available. The final length and comparison follow with the
same verification, finite conventions, padded source fallback
outside the class, and zero complete-word gap on passing pairs.
All acceptance and price checks can be made on the actual tables.

## 5. Application to the unrolled threshold graph

Take a full ideal Q22 closure in one orientation, in any number of
steps. Choose a basis of affine identities on pairs and then
independent appended bits of the closure, ordered by layer. Count
an identity as a unit-mass family. Count an appended bit f when
its own (22.2) mass is <=C in its prescribed earlier space. In
the signed margin inequality (22.2), absorb coefficient signs into
the constant bits. Each summand is now (R1), since f and each earlier g have affine representatives
on pairs. The y masks of any selections are independent together
with those of the identities. Indeed the identity masks are
independent on y (no nontrivial relation on x alone), and each
new mask is its basis pivot modulo earlier masks and identities.
This is triangular independence, even for an arbitrary subset of
the appended bits. Therefore a total of lambda n counted bits
and identities suffices. They may occur **last** and depend on all
the earlier bits. The reader need not compute them sequentially.

For constant C throughout take lambda=1. The unrolled verifier is
polynomial in n by Q23, so the price condition is automatic.
For mixed masses it suffices to take the Q23 full-closure bound
w+l0<=chi n/65536 for all updates, with the same E, using C on
the counted subset. More generally the actual G0 price suffices.
There is no need to identify the counted subset at compilation.
For example a sequence updating every target once by an XOR with
the indicator of an arbitrary affine system on all the other
current wires has C<=3 by the indicator expansion. Previously
updated wires are output coordinates, the rest are input
coordinates. One can use n successive updates and omit a wire
per system to supply a borrowed bit for polynomial NCT synthesis
after affine elimination. No common set of frozen controls or
prescribed cheap inverse coordinate is required. This is not a
lower bound on what Q23's original tests might accept.

## 6. Localization and limits

One can even use different families in different cells of a fixed
table-computable header on pairs, width <=floor(chi n/8), total
whole-product price <=2^(delta n). For example take a subset of
coordinate bits; the compiler can try all such subsets of the
2n positions. Let N_u be the number of true records of a given
header value. Ignore cells smaller than N 2^(-chi n/2); together
these cost at most N 2^(-3 chi n/8) repairs. On each remaining
cell require Section 2's families only there, with at most E
exceptions per family there. Apply Section 3 independently to
that cell. The lower bound on active total is now N_u/2, still
larger than m0(t+1)+1 eventually. The counting probability in
Section 3 gains at most N/N_u<=2^(chi n/2), harmless in the
displayed exponential bound. The active miss bounds sum as
before. Retirements cost <=2^(chi n/8)(m0(t+1)+1) altogether.

Add all the cells' t-space objectives to the chart choice:
the extra factor <=2^(chi n/8) preserves the o(1) expectation.
For each cell enumerate as in Section 4 and additionally test
the header on the proposed pair, so there is no double counting.
These two tests are parallel, not substitutions into one another.
The same factor on the proposal cost still fits the stated price;
all new repair terms save more than chi n/3 in the exponent.
Thus a counting family can, for example, use a different affine
system at each header value, without paying its global expansion
as threshold mass. The graph verifier must still fit its own price.

**Example with growing terms in every update.** Take C=3,
lambda=1 and q=floor(chi n/2^17). Designate q wires and update
each of the n targets exactly once in order. At step i toggle the
target by the XOR of (i) an arbitrary quadratic on the other
currently available designated wires and (ii) an indicator of
simultaneous affine conditions on current nontarget wires. Leave
one spare out of (ii). The quadratic can include a growing number
of disjoint products. Its implementation is a polynomial list of
ordinary letters, and (ii) uses the borrowed-bit construction above.
All targets may change. In the graph equation for step i, each
current control is an original input or an earlier final output.
The sign of (i) has a parity-sign expansion of mass <=2^q by
expanding one indicator per input assignment. Multiplying by the
sign of (ii) gives mass <=3 times 2^q. Thus w=q+2 fits the full
unrolled bound eventually. For the header take the input **and**
output bits of the designated wires, 2q bits in total. In a cell,
(i) is constant at every step, so the n families from the step
equations now have mass <=3. Every selection has triangular y
masks, with diagonal ones. This supplies all hypotheses without
a bound on early depth. Neither wire designation nor order must
be supplied to the compiler: try coordinate headers and the full
Q22 admission rule as above. This example only upper-bounds mass;
it need not require large mass in every alternative presentation.

**Remaining qualification.** The method does not deduce constant
gamma from arbitrary growing W in Q23. Plugging in gamma=1/(2W)
would give a saving proportional to lambda/W^4, not a fixed
positive exponent. A concrete sufficient next step is a priced
header or other disjoint public filters producing the local
families above for the long growing-mass rules. Nothing here
requires security testing, a hidden input or an added assumption.
