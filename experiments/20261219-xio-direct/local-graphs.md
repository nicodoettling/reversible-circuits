# Q2. Deterministic compilation for graphs given by bounded-arity tests on affine forms

19 December 2026. **Author proof, restricted, no cryptographic premise.**
This is a second route, independent of Q1. It extends the product-identity
criterion P7, not a proof of the unrestricted comparison. Parent references
are relative to the prior campaign identified in [plan.md](plan.md).
The P7 file is publisher/charts-v1.md, SHA-256
cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77.

## 1. Statement

Use the positive NCT conventions, fixed polynomial bound s and comparison B
of the plan. Fix any constant integer D >= 1. For a table pi on n wires let
G = {(x,pi(x))}. Impose just the following semantic condition:

> G is the simultaneous accepting set in F_2^(2n) of a collection of
> tests, each applying an arbitrary Boolean predicate to at most D affine
> forms of (x,y).

There is no bound on the number of tests in the hypothesis, no requirement
that a test determine an output bit directly, no triangular ordering, and
no test list is given to the compiler. There are no extra variables
quantified in this hypothesis. Put

    eta = 1/(64 D^2 2^D),       eps = eta/100.

For all sufficiently large n there is one compiler producing
2^floor((1-eps)n) literal gates on every tape. It costs poly(N,s)
time and space at fixed D, uses just the n wires and is exact on every
legal input and tape. On **every pair with the same passing table** the
complete words can be identical including padding, even for unequal input
lengths. The distinguishing gap for any number of fresh calls given both
descriptions is zero. On failing tables this algorithm asserts correctness
and length only.

In particular all P7 graphs qualify even with D=2: include the affine
hull conditions and express h=pq by excluding (h,p)=(1,0),
(h,q)=(1,0) and (p+h,q)=(1,1). Another sufficient condition
is a uniquely defining system of affine-output lookup equations with
bounded numbers of affine inputs, in either or both orientations. For
example, after unknown invertible affine changes of both coordinate
systems, each next output bit may equal an arbitrary function of at most
D-1 affine combinations of input and preceding output bits. Include one
test per equation. This implication does not need the learner to discover
that order. The restriction to bijections remains.

**Finding the system.** Enumerate all ordered D-tuples of affine forms
(pad by zeros). For each tuple use as accepted patterns just its image on
G. Each resulting test holds on G and is at least as restrictive as any
promised test on that tuple. Expand its rejection bit in squarefree binary
monomials; degree is <= D. Retain original tests forming a basis of the
span of rejection polynomials by fixed-order elimination. At most
sum_{j<=D} binom(2n,j) survive, and their simultaneous zero set is unchanged.
Check equality with G on all N^2 points. This is deterministic in poly(N)
time and space, since the tuple count is (2N^2)^D. Use the same choices
on equal tables.

## 2. A small-depth independent batch routine

Here and below small depth is bounded fan-in Boolean depth o(n), with
fixed public wiring. We will apply the routine to polynomially many
subspaces of a binary vector space of dimension <= 2n. They can depend
on the assigned external bits. Each nonempty item has a **positive**
dimension <= D. We need a maximal list whose sum is direct, not a
maximum list. Equivalently, accept a bundle of basis rows only if all of
them add rank. An initially empty or disabled item is ignored.

Let t=ceil(sqrt(n)). During a call maintain an independent list and the
surviving items, those still individually adding their full dimensions
modulo the list. At a round with m>0 survivors, put them in an order.
Take the longest independent prefix up to length t, append it and remove
both the chosen items and all items no longer adding full dimension.
Call the round good if exhausted, t items were chosen, or at least
m/(4t) items were removed, counting choices.

For a uniform order a round is good with probability at least 1/2.
Indeed if m<=4t the first choice suffices. Otherwise expose the first
min(t,m) items. Until m/(4t) removals are reached, fewer than m/(4t)
items are either chosen or in conflict with the current prefix. At each
draw with j earlier successes the denominator m-j exceeds m/2 (there
are fewer than m/(4t) successes on such a history). Thus the conditional
chance of the first conflict before sufficient progress is <= 1/(2t).
Sum over at most t draws. Monotonicity of removals proves the assertion.

We can make every round good deterministically in the compiled circuit.
There are at most 2^O(n) relevant inputs to that round: external bits and
the entire enumeration index of section 3, with preceding round choices
already fixed. Enumerate their states at **compilation**, including
repetitions if desired. Find an order good for at least half the unresolved
states, discard those states and repeat until covered, taking O(n+1)
orders. The order is found by fixing the next item of a common permutation
one at a time to maximize conditional expected coverage. For each state,
delete nonsurvivors from the fixed prefix. The remaining suffix on its
survivors is uniformly ordered, so only the first at most t further
survivors matter. Enumerate those ordered samples without replacement
to compute the probability exactly, taking at most poly(n)^t = 2^o(n)
work per state and candidate. Denominators divide the factorial of the
original polynomial item count. Uniform averaging over the next item
justifies each choice. Use deterministic ties. No state-specific order
table enters the decoder, only the O(n+1) permutations. The decoder
tries all these orders in parallel and takes the first good one for its
state. Empty states are finished. No random coins or unproved parallel
matching result are needed.

Each full batch consumes at least t dimensions; every other unfinished
round reduces m by a factor at most 1-1/(4t). Thus with initial count M0,
ceil(2n/t)+ceil(4t ln(M0+1))+2 rounds suffice. One may use the larger
integer 2 ceil(n/t)+8t ceil(log2(M0+2))+4. A round uses poly(n) gates
and polylog(n) depth: compact survivors by prefix counts, test all
prefix ranks and all possible removal sets in parallel, and select the
first successful order. The total depth is O_D(sqrt(n) polylog(n)).

For completeness the linear algebra here needs no depth-one rank oracle.
For a binary rectangular matrix B use the degree in z of

    det(I + z B^t diag(u^i) B)

as a polynomial over F_2 in z,u, with row indices i=1,2,... . At the
highest possible nonzero degree r=rank B the coefficient sums squared
r-minors over matching choices of r rows and r columns. To avoid
cancellation for different column choices, weight columns also: replace
the matrix after z by diag(v^j) B^t diag(u^i) B. The coefficient is then
the sum of u^(sum i) v^(sum j) over invertible minors. At size r the
row and column choices can be made independently (factor B into a full
column and a full row matrix). The unique minimum-weight basis on each
side, using distinct consecutive weights, survives. Indeed greedy in
weight order maximizes the number selected in every initial segment;
any other basis has a strictly larger sum. At r=0 the constant one
suffices. All larger minors vanish. The expansion follows by principal
minors and determinant multilinearity.

One division-free determinant circuit uses the characteristic polynomial
recurrence on successive trailing blocks. For a block (a,b;c,H) write

    det(xI-block) = det(xI-H) (x-a - sum_{j>=0} b H^j c x^(-j-1)).

This follows by eliminating the lower block over formal Laurent series.
Take just nonnegative powers. The displayed operation is linear in the
child coefficient vector, with a rectangular coefficient matrix computable
from a,b,c,H by parallel matrix powers through the block size. Build all
such matrices at once and multiply by a balanced tree, starting at the
empty polynomial determinant 1. Extract the constant in x and apply the
sign, trivial in characteristic two. Degrees and dimensions stay polynomial:
along a product path add at most polynomially many factors of polynomial
degree. All polynomial products have a fixed number of indeterminates
and use parallel coefficient convolutions. Hence polynomial size and
polylogarithmic depth suffice. Prefix ranks choose ordered bases, and
minors or Cramer's rule on invertible submatrices solve systems; verify
consistency for all rows. This covers singular inputs by flags and fixed
zero defaults. Basis completions can append the standard unit vectors.

## 3. Short lists under partial affine specification

Suppose e>=n coordinates are prescribed, affine on x or on y, linearly
independent in their respective halves. Their values may be external
bits or constants. Assume at most K records fit a given assignment, for
a constant K independent of n. Thus R=2n-e<=n free coordinates remain.
Use elimination to express (x,y) in affine functions of external bits and
the free coordinates. We construct a circuit taking the external bits and
one index of n-floor(4 eta n) bits. Its outputs are a validity bit and a
full record. Across indices it lists exactly the fitting records, once
each. This is a fixed-width computation, not a sequential enumeration
inside the reader.

At a stage, on the current affine fiber express each test on r<=D
independent forms of the remaining free variables and a truth table on
the r values. This uses the rank computation and at most 2^D evaluations
per test including its current offsets. Discard tests accepting the whole
fiber, reject if a test accepts no pattern. Each remaining test is
nonconstant and has r>=1. Run section 2 on their spaces of forms. Set

    g = floor(n/(8D^2)),       p = 2^D.

* If the maximal list has at least g items, take the first g and
  complete their combined independent forms to a basis. For each chosen
  item there are at most 2^r-1 admissible patterns. For each consecutive
  group of p items with total dimension w, their Cartesian product has
  size at most 2^w (1-2^(-D))^p < 2^(w-1). Spend w-1 index bits and
  enumerate the valid tuples in fixed order; mark excess codes invalid.
  The final incomplete group and the complementary basis coordinates use
  their full bit counts. These groups have bounded size for fixed D; their
  alphabet lists can be built by parallel exhaustive tests. Recover all
  coordinates and check all original tests. This branch is terminal.
* If the list has fewer than g items, spend **exactly** its total
  dimension in index bits to specify those form values without compression.
  Substitute in all remaining tests, passing to an affine fiber. Every
  unchosen, previously active item loses at least one rank by maximality,
  and chosen items become constant. Discarded tautologies stay tautologies.
  Thus at most D small stages are needed. Stop when there are no active
  tests; if consistent, all remaining points are records, so there are at
  most K of them. Spend the actual number of remaining free bits to
  specify the point (or reject if it exceeds floor(log2 K), which cannot
  happen on the promised inputs).

Each terminal path requires unused index bits to be zero. Consumed prefix
lengths depend only on earlier decisions and bits, so there are no
duplicate valid encodings. Each record picks one choice at every step.
At a large terminal stage the total consumption, including earlier
stages, is R-floor(g/p), at most n-floor(4 eta n) eventually. If there
is no large stage it is at most D^2 g + floor(log2 K), also within that
budget. A branch rejected before completion needs no more bits. In this
calculation the earlier chunks are **not** padded separately. Determine
offsets by parallel prefix counts and use multiplexers for variable
positions. Work with fixed maximum matrix dimensions, masking unused
entries. The D stages thus still have depth o(n) with bounded fan-in and
polynomial size. The state enumeration of section 2 is noncircular: the
external input and candidate index are fixed throughout, and every new
choice of orders uses only states reached by the earlier choices.

Hardwire each index in turn. The whole-product AND/NOT implementation
from P7 section 3 (balanced commutators and inversion) turns the activity
and record-bit circuits into five-state programs of length 2^o(n) each.
They act as identity on false and the prescribed five-cycle on true on
all states. Thus the sum of lengths for a fixed address format and tag,
including all n-bit outputs, is B <= 2^((1-3 eta)n) for large n.

## 4. In-place routing

Use P7 sections 3-7 with b=floor(eta n/4), M=2^b, m=n-b,
h=b+ceil(eta n/8), and any integer d>8/eta, K=2^d. Here d is a
constant; it replaces 2001 throughout. The hypotheses and counts behind
this parameter change are as follows.

* Ends specify all of one side. Common addresses at a transition with
  fixed tag specify m-1+h=n-1+ceil(eta n/8) coordinates independent on
  their own sides, with the two tag pieces no longer than b. As in P7,
  choose invertible affine charts by conditional expectations for the
  dyadic bucket deviations and ordered (d+1)-tuple collisions. The latter
  have total expectation at most 16m N^(d+1) 2^(-d(m-1+h)) = o(1).
  The former have expectation at most 5(m+1)(b+1)N by the two-point
  calculation. Consequently the tuple count can be zero while total
  squared deviations stay within four times this last bound. A block
  with more than K records would extend a tuple one point at a time
  outside both current affine spans, contradicting zero collisions.
* These are precisely the two list interfaces of section 3 above. P7
  isolates at most K retained points by parities of restrictions on a
  constant number of input coordinates. Parity uses linear list cost:
  convert each accepting cycle to the same involution by a constant-size
  group word, concatenate, and convert the result back. Test the desired
  fixed rank in the tag by shallow comparisons of isolated proposals.
  Hence the controlled tests cost poly(n) B for fixed K.
* P7 sorts original endpoints within each bucket using two reserve slots,
  then sweeps events in tag order, with the switching bit and b slot
  bits as local register. The rank margins in its section 5 depend only
  on the dyadic discrepancy and the two reservations. Summing by
  Cauchy-Schwarz leaves at most poly(n) N/sqrt(M) records to repair.
  All controlled triples and offset corrections work for these sizes
  once m,b>=4; no fresh bit is assumed. The actual residual is even for
  n>=4 since each NCT letter is even. Split it into pairs of swaps
  and implement the resulting triples by P7 section 3.
* The total count from P7 is poly(n)(N/sqrt(M) + M^5 B + M 2^h B).
  The first has exponent 1-eta/8 up to lower-order terms; the last
  two are at most 1-3 eta+5 eta/4 up to lower-order terms. This leaves
  the stated margin for the fixed length and padding. All deterministic
  schedule checks, including testing the initial conditional expectation
  bound and checking the length after expansion, take poly(N,s) work
  at fixed D. This is an asymptotic result with very large constants.

Use the P7 finite exception and overflow rules: for n>=2 choose a public
length at least s(n)+6 and eventually the displayed length, use the
source itself before padding on failing tables, and on exceptional sizes
or overflow on a passing table choose the first spelling through s(n)
agreeing on the whole table. The exhaustive exception occurs only at
finitely many n for fixed parameters. Use the five-gate identity and NOT
pairs, with fixed wires, for every surplus >=6. For n=0 emit nothing;
for n=1 use the shortest equivalent spelling, since parity prevents one
common length there. Every branch on a passing table depends only on
the common endpoint and public sizes.

## 5. Scope

This earns no verdict on arbitrary polynomial-size descriptions. In
particular, local gate equations on the *execution trace* are not local
equations on the graph after removal of all internal wires. No proof of
such an elimination with bounded arity is used. Even the reversible
permutation toggling its last bit by the product of k>D controls (with
one borrowed wire restored) need not pass. On the flat where output
equals input the rejecting locus for this graph consists of the all-one
control slice of codimension k. Any rejecting affine-pattern fiber
through a point of that slice has codimension <=D inside the flat,
so cannot lie in that slice. It contains a genuine graph point. Thus
no conjunction of the proposed tests defines this graph. This example
can be easy for other compilers; it limits only the hypothesis here.

Conversely a k-control toggle for k>=2 qualifies at D=k. Write T for the
target change, require equality of the other bits, T=1 implies each
control x_i=1, and exclude (x_1+T,x_2,...,x_k)=(1,...,1). The latter
test rejects the missing case and rejects no valid point. At k=3 this
strictly goes beyond the P7 graph test. Substitute y=x+T e_target into
any degree-at-most-two graph equation. At T=0 its polynomial in x is
zero outside the all-one control slice. Such a polynomial must be zero
everywhere: fix the other bits, and the sole nonzero function supported
on the all-one triple has degree three. Hence even all quadratic equations
together accept every diagonal point. This separates graph criteria,
not the overall applicability of earlier compilers.
