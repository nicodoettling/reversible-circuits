# Q123. Omit recovered output coordinates before counting

20 December 2026. **Author proof of a restricted unconditional
compiler.** [December B](plan.md), [quadratic sweeps](
review-q9-q11/from-source.md), [multiplier layout, Q121 Section 5](
universal-graph.md). This refines the omission method in
[Q23 Sections 2-3](parallel-graph.md). Q23 already omits
a block on the less specified side and allows sparse errors.
Here we use exact readers, permit an exponent approaching the
entire omitted dimension, select layouts with two multipliers
and give extraction rules for sweeps and repeated targets.
There is no assumed predictor. The first application handles
every single quadratic sweep with two sufficiently shallow
ends, even if its middle has arbitrary dependencies and neither
end reveals the hidden order by degree.
The method is different from finding a full sequence of frames
or a cheap reader for the entire forward and inverse functions.

## 1. Statement

Use the positive n-wire NOT/CNOT/Toffoli convention, distinct
wires, rightmost acts first, N=2^n, any fixed polynomial source
bound s. Let x,y=P(x) denote the two sides. Fix an integer
D>=2, rationals 0<lambda<gamma<1/2, and set

    u=floor(gamma n),     b=floor(lambda n/32),     m=n-b,
    t=floor((gamma-lambda)n/(4 D log2(n+2))).

For exact integer implementation one can round the logarithm
**up** in both this definition and the depth promise below.
Use this ceiling convention throughout. Assume the graph of
P in 2n formal bits is precisely the common zero set of some
binary equations of degree <=D. Neither equations nor generator
coordinates are provided. There is also this assumption about
both orientations, stated first on x.

On the N records, start with the space S_0 spanned by the
constant one and x coordinates. Let Y be the span of 1 and
the y coordinates. Write B_D(S) for the span of products of
at most D elements of S, including the empty product. Set

    S_(j+1) = S_j + (Y intersect B_D(S_j)),       j<t.           (123.1)

Require dim(Y intersect S_t)>=u+1 in both orientations (swap
x,y for the second). Constants are counted in all these
dimensions. No dimension lower bound on Y modulo S_0.

**Conclusion.** Deterministic bounded poly(N,s) compilation,
original n wires, exact same permutation, eventual common
length 2^floor((1-lambda/100)n), identical complete words
for every pair of descriptions of a qualifying endpoint,
including unequal lengths. Hence zero gap for any number of
fresh calls and any tests given both input descriptions.
Outside the qualifying class only correctness and length.
These are table tests implemented by the compiler, not
promises that it relies on for correctness.

**Gate class.** An example for D=2 is any single pass in
some unknown affine input and output coordinates, updating
distinct targets in order,

    y_i = x_i + Q_i(y_1,...,y_(i-1),x_(i+1),...,x_n),           (123.2)

where Q_i is any quadratic including constants and affine
terms. Legal positive circuits realize these updates with
O(n^3) gates by one target addition per monomial. Untouched
wires can use Q_i=0. Suppose the first u updates use at most
t layers: within any one layer the newly computed values in
the first u depend only on original inputs and earlier layers.
Also require the corresponding property for the last u
updates **read backwards** on y. The middle n-2u updates can
have arbitrary depth, arbitrary dense interactions inside
each of the two argument sets and across them, and no
constraint on how often a control occurs. For example take
gamma=1/4, lambda=1/8; layers of order log n targets at the
ends can suffice, with a fully sequential middle half.
The fraction gamma may instead be any small fixed constant.

The n equations (123.2) determine y from x successively,
hence cut out exactly the graph. External affine changes on
either side preserve that property and the degree bound.
All the first u hidden output bits belong to Y and are
affine-independent modulo constants by bijectivity. By
induction on the layers they belong to S_t. The analogous
claim in reverse uses the elementary fact that the same
quadratic on the unchanged wires undoes a target addition.
Even gate promises on different descriptions of the two ends
suffice if their endpoint is the same. The degree of an
individual early output in x need not stay small. A layer
bound of order n/log n is being used, not O(log n).

## 2. What the compiler recovers

Obtain the linear space of degree <=D squarefree polynomials
on 2n variables vanishing on all records. Test that its basis
rejects every off-graph pair by a scan of N^2 pairs. This
succeeds under the graph hypothesis. There are only O_D(n^D)
basis polynomials, and a conjunction of their zero tests gives
an **exact** membership predicate. Linear elimination and the
test are polynomial in N,s for fixed D.

Compute (123.1) by elimination on evaluation tables, keeping
coefficients of new basis vectors in the products of the
previous basis. There are <=2n+1 basis vectors at every stage,
since S_j is contained in the span of the two sides and 1.
Retain u output masks linearly independent modulo constants,
in each direction. All choices, including ties, use only
the table. An affine output mask's known constant can be
subtracted so that the mask itself is linear.

Here and below the **price** is the number of literal gates
for a whole-product control on a local register of >=3 wires,
with the remaining bits used as selectors. Use the conditional
triple and five-cycle rules of [Q109](weak-reversible.md) and
the linear-price XOR there. For one layer each new basis
vector is an XOR of O_D(n^D) terms, each an AND of <=D old
basis vectors. A balanced AND of constant arity and the final
XOR cost at most C_D n^D times the previous maximal price, for
a fixed C_D. Carry old vectors through as needed. The ordinary
affine input substitution, the final linear combination
and conversion overheads cost only poly(n). Therefore **one**
of the recovered output coordinates at any affine substitution
into its input has price

    poly(n)(C_D n^D)^t <= 2^((gamma-lambda)n)                    (123.3)

eventually. The product bound counts *all* repetitions rather
than sharing a previously computed wire. Expressions for the
reader can be stored before expansion with polynomial work.
The affine substitution need not be injective: the expressions
are built from selectors by whole-product rules, not queries
of a reversible word on a promised injection.

Another sufficient alternative on either side is having u
independent masks of binary degree <=p with
sum_(i<=p) binom(n,i) <= 2^((gamma-lambda)n)/poly(n),
with enough polynomial slack. For example p/n<=1/2 and
H_2(p/n)<gamma-lambda by a fixed margin suffice. Find this
space directly by checking high-degree coefficients by linear
equations and use the explicit monomials instead. The proof
below just needs (123.3).

## 3. Layout compatible with both sets of masks

Choose A(x),B(y) by independent nonzero multipliers in the
binary field of order N, in one fixed basis. Each full chart
has m main and b low bits. Use all the discrepancy and
extended-tag collision tests from Q121 Section 5, with
rho=(n+1)^(-1) in those bounds, l=b+ceil(b/2), M=2^b.
Here there are **no** bank or score tests. Also require

* the first floor(m/2) rows of B to span a space disjoint
  except at zero from the u forward masks of y;
* the last floor(m/2) main rows of A to have the corresponding
  disjointness with the u reverse masks of x.

These are disjointness of **spans** of linear functions on
the formal n-bit arguments, not disjointness of supports.
For any fixed nonzero row combination of a chart, varying
its multiplier makes the resulting row uniform nonzero.
Indeed the action on a nonzero binary functional is free by
surjectivity of multiplication by a nonzero field element;
there are N-1 choices on both sides. For either disjointness
condition the failure probability is at most

    (2^floor(m/2)-1)(2^u-1)/(N-1) = 2^(-Omega(n)).

The other tests fail with probability O(rho^2) by Q121
Section 5, using only b=Theta(n), b<n/2 and the same
coordinate counts there. Thus the first passing pair is
found by enumerating the (N-1)^2 choices. In particular
one does not choose a different, potentially inconsistent
chart on each side of a transition.

## 4. Paying only for the remaining coordinates

An endpoint address consists of all m main bits on its
own side. At transition j, the address h has length z=m-1
and consists of B[1..j],A[j+2..m], for 0<=j<m. At an end
put z=m. The shorter side has at most floor(m/2) prescribed
bits, including zero at an end. Use fixed ties.

To compute a literal parity as in Q118 (118.2) consider
formal independent arguments (x,y). In the case that the
shorter side is y, the following are independent linear
coordinates on the 2n-bit ambient space:

    h,    the u recovered masks on y.

Indeed the y contribution to h is a prefix disjoint from
these masks by Section 3, and all x bits are in the other
argument. Complete the coordinates **separately on each
side** by elimination, obtaining 2n-z-u free bits. Enumerate
all their settings in the printed parity. For each setting:

1. All x coordinates are now affine functions of the variable
   external address h, independent of the still missing masks.
2. Recover the u masks from these x by Section 2. With the
   prescribed and enumerated remaining y coordinates, this gives
   each y bit by a fixed affine combination.
3. Check all graph equations and the requested literal tests
   on x,y,A,B. This is a polynomial number of selectors, sums
   and bounded-degree products above the recovered bits, with
   a balanced conjunction. It costs poly(n) copies of (123.3)
   by the whole-product rules. Do not expand a degree D
   equation after substitution into a dense polynomial in h.

XOR all the accepted bits. Every matching record has exactly
one enumeration and its masks are recovered correctly. The
membership test removes every other candidate; the u masks
alone do **not** certify membership. If x is shorter simply
reverse the construction using the other u masks. The same
programs specialize when the printer pins extra bits in the
endpoint counting routine. The resulting exact literal
parity costs at most

    B0 <= poly(n) 2^(n+b+1-u) 2^((gamma-lambda)n)
       <= poly(n) 2^(n+b-lambda n).

In particular, the u-bit saving is not consumed by a separate
enumeration of output bits in the graph test. The omitted
coordinates switch sides between positions, but the counted
records and the ranking order are unchanged.

Apply Q121 Section 5 to these **exact** parity queries, with
the same appended 2b raw tag bits, deletion, endpoint sort,
sweep, charge for colliding blocks and sparse even repair.
With the two reserve slots and counting controls included,
the total literal length is at most

    poly(n) (N/sqrt(M) + (M^5+M 2^(l+2b)) B0).

Since M 2^(l+2b)<=M^5, the two exponent savings are at least
lambda n/64-O(1) and lambda n-6b before polynomial factors.
This fits the announced length with slack. Verify by the table
and pad as in Q109 Section 4 with the new length, including
the maximum with s(n)+6 for n>=2, the finite enumeration
prefix and the zero- and one-wire conventions. Failures
outside the claim use the verified padded original. No
random choices or spelling-specific decisions enter a
successful word.

**Remaining gap.** The source need not be a single pass in
any known basis, and the proof does not give the degree-D
graph description or either short partial reader for general
polynomial-size sources. Even for a single arbitrary sweep
the layer bound is not automatic. The generic Q121 solver
is still missing.

## 5. Repeated targets and eliminated signals

Here is an extension with no intermediate names supplied.
Keep the mask test (123.1) with its **fixed** D. In the
graph test alone allow degree <=r+2, where r=floor(delta n)
for any fixed sufficiently small rational delta>0 with

    2 H_2(delta/2) < lambda/4,

H_2 the binary entropy. For example take gamma=1/4,
lambda=1/8, D=2 and delta=1/500. The following explicit
source class qualifies.

* In a hidden affine input and output basis, use successive
  single-target updates. Each adds an arbitrary quadratic on
  the other *current* bits. Arbitrary affine changes at the
  two ends are allowed.
* If wire i is updated t_i times, require only
  sum_i max(0,t_i-1)<=r. In particular allow one wire to
  be updated r+1 times or the extra updates to be scattered.
* Take u distinct once-updated targets at the start and
  u other once-updated targets at the end, with the two
  directional depth bounds of Section 1. Inside the middle
  no such depth bound is imposed. There is no restriction
  on using those end targets as controls. More generally
  it suffices to pass the same two mask tests as before.

Write the equations on formal input and output coordinates
of this description. A wire with t_i>0 uses t_i-1 hidden
variables, one per output value of a nonfinal update of that
wire. Each such value is defined by a degree <=2 expression
in x, y and earlier hidden variables. Here a current bit
already at its final value is represented by its coordinate
in y. Each last update gives a check against the final bit,
also of degree <=2; include checks for untouched wires.
For any proposed pair, the hidden equations uniquely define
all hidden values in time order. Satisfying the remaining
checks is equivalent to membership: by induction through the
updates the represented current values agree with the actual
ones, including when a last update first introduces a y bit.
Substitute the hidden definitions in reverse order into
each check. After Boolean square reduction, a substitution
for one variable increases the degree by at most one, since
each monomial uses that variable at most once. The result
has degree <=r+2. Affine relabelings preserve this bound.

The compiler computes **all** degree <=r+2 vanishing equations
as a space by linear elimination on evaluation tables. It
needs only O(n) actual equations to cut out the same graph.
For each still undetected off-graph point a uniform binary
combination of a basis rejects it with probability 1/2.
Fix the coefficients in turn to reject at least half the
remaining points, by conditional expectation: the value
of a partially fixed combination is either forced or an
unbiased bit. Scan the pairs to compute the two costs exactly.
Repeat at most 2n+1 times, checking the result on the whole
table as before. If some off-graph point is not detectable
the eligibility test fails. Even the full monomial vector
and the 2^(2n)-point table have polynomial size in N.

In the printed predicate, for each selected equation take
the literal XOR of its monomial tests. Each test is an AND
of O(n) recovered or affine coordinates, of logarithmic
depth above them. Thus the *only* extra exponential factor
in the bound on B0 is at most

    sum_(i<=r+2) binom(2n,i) <= 2^(lambda n/4)

eventually by the entropy bound. The printed total still
saves 3 lambda n/4 - 6b before polynomial factors in the
predicate term, so the announced length and comparison
are unchanged. This allowance concerns whole quadratic
target updates, not a count of individual Toffolis.

The same elimination also applies locally if a longer
computation splits into intervals at which the wire values
are all affine in the two endpoint lists. In each interval
use at most r additional named values defined successively
by degree <=2 expressions in earlier such values and affine
endpoint coordinates. Require that the checks force the
claimed outgoing frame given the incoming one on every
proposed pair. Eliminating the additional values separately
leaves degree <=r+2 for each check; induction across the
intervals forces the final graph. The observable graph test
then succeeds without a bound on the number of such intervals.
The two mask tests are still required. This is the local
elimination principle of [Q44 Section 7](visible-rank.md),
with a different provision for the case of high visible rank.

## 6. When the sweep is deep

Here are two alternatives arising from the two internal reviews.
They have different hypotheses from Sections 1 and 5.

**A small dictionary of coordinates.** Allow arbitrary order,
arbitrary independent input and output wire permutations and
affine offsets, and arbitrary quadratic target functions in
(123.2). More generally assume only that each of the two
hidden bases of linear forms lies in a supplied or table-derived
dictionary of O(n) candidate masks on its own side. Try any
fixed poly(N) such dictionaries. No matching between the
input and output bases is specified. Under this condition
there is an exact deterministic zero-gap compiler with
O(n^3) gates before padding and no shallow ends requirement.

Indeed use states (I,J) of subsets of the input and output
dictionaries with |I|+|J|=n, keeping a state precisely when
its mixed labels form a bijective table of the N records.
There are 2^O(n) states even with different dictionaries.
Name the wires in each state by a fixed order of the labels.
For an edge remove one input label and insert one output label.
For each fixed setting of the common n-1 labels the new bit
is the old one plus some bit Q of the common setting, by
bijectivity at both ends. Test by the squarefree expansion
that Q is quadratic or less. Print by wire swaps to line up
the labels, then one NOT, CNOT or Toffoli per monomial as
needed. The test is also sufficient. With a fixed polynomial
term budget one can instead allow higher degree up to n-2
when each mixed-control toggle has a spare bit, using the
polynomial spare-bit construction in [Q24 Section 1](
orbit-copies.md). The stated O(n^3) count is for quadratics.

Search by increasing |J| for a path from any all-input state
to any all-output state with fixed ties. The hidden sweep
supplies a path since its intermediate labels are just the
already updated outputs and the remaining inputs. Constant
offsets may be suppressed: they change the new bit by a
constant and substitute affine shifts in Q. This preserves
quadratic degree. For a higher-degree term budget use the
actual offset choices as part of the dictionary if necessary.
Implement the starting basis and inverse ending basis by
affine gates. This gives the full P on the same wires with
no intermediate odd-permutation assumption. The work is
polynomial in N and the path uses n changes. Use Section 4
verification, padding and failure conventions. This handles
all quadratic sweeps in ordinary coordinates even when none
of the hidden orders or wire permutations is known. Listing
all n-bit masks would not satisfy the dictionary bound.

**A partial triangular reader.** In arbitrary affine bases
consider an actual quadratic sweep. Take the linear span of
1,x and already chosen output masks. Greedily find an
independent output mask (independence among output masks,
modulo constants) which is quadratic in this span, using
elimination and fixed ties as in (123.1). On a sweep the
process cannot stall: the first true y_i outside the span
of the chosen output masks and 1 is quadratic in the available
signals. Constants in its affine name can be adjusted. So
we can always obtain u independent masks z_1,...,z_u with

    z_j = Q'_j(x,z_1,...,z_(j-1)).

This in itself does not give a short enough printed program.
Here is a test with no layer restriction. Enumerate subsets
of at least ceil(2 lambda n) indices (take 2 lambda<gamma)
on which none of the chosen Q'_j contains the product of
two distinct variables indexed by the subset. One can test
for alternative representations of those same z_j with
the disallowed terms removed by ordinary linear elimination.
If such a subset exists, guess all values outside it at cost
<=2^(u-2 lambda n) terms. For each guess and input x the
equations of the unguessed variables are a unit triangular
linear system with coefficients depending on x. Its inverse
is the sum of powers 0,...,u-1 of its strictly lower part
in characteristic two, truncated at the actual system size.
Parallel squaring and balanced sums using bounded fan-in
gates take depth O(log^2 n). Compute the missing values and
check every guessed equation at the same depth. Exactly one
guess is consistent by the original triangular system.
XOR the accepted proposals. Whole-product expansion of the
depth costs 2^O(log^2 n) per guess, within (123.3). This
works separately in each orientation. A dense set of
quadratic interactions need not pass the subset test;
the greedy progress proof asserts no such sparsity.

These variants are constructive. Neither shows that an
arbitrary short word admits a sweep, or gives every sweep
in hidden affine bases one of the proposed readers.
