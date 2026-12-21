# Q171. Change one layout using a certificate from many

21 December 2026 on 146675c with the direct drafts.
[Q170](biased-tangent.md), [history identities](
discovery-resume/history-rewrite.md), [moving charts](
discovery-resume/moving-diagrams.md), [contract](plan.md).
**Unconditional simultaneous search step, not a guarantee of
general discovery.** The new step does not take a common
refinement or add the new diagrams. That could lose the width
saving at once. It writes one randomly chosen alternative,
which need not satisfy the witness condition by itself.

## 1. Product argument

Use the notation of Q170, Sections 1-4. At any reached amplitude
A, take m polynomial families Y_i(z), degree <=d, of width <=D.
Each has constant coefficient A on all words, but the
representations of this coefficient can be entirely different.
The polynomial parameter is common. Use a power of two for m,
padding by constant families as needed. Suppose just

    sum_i Y_i'(0)(w) = 0        on each genuine word w.          (171.1)

Draw one index I uniformly, then draw Z as in (170.2) with
k=1 and lambda=1/(4 m d), and return **only** Y_I(Z). Then

    E log max(f,|Y_I(Z)(w)|) >= log max(f,|A(w)|)               (171.2)

at every genuine word. For A(w)=0 the floor proves this.
Otherwise apply (170.2) to the formal product of the m scalar
polynomials at w with floor f^m. Its degree is <=m d and its
derivative at zero is A(w)^(m-1) times (171.1). Finally the
product of the m clipped magnitudes is at least the clipped
magnitude of their product. Divide the resulting log inequality
by m. The formal product is **never computed**. No implication
from average first-order cancellation to pointwise cancellation
of an individual update is needed. The same proof works at a
higher harmonic k under vanishing of the sum of the formal
log coefficients of order k at nonzero A(w).

The actual price is just the arithmetic mean of (170.4)
computed separately in each layout. There are no cross
contractions of two different orders. Passing the test
requires only that this average be <=(1-gamma)M. This
distinction is essential even for two different blockings
of the chronological order.

## 2. Radius and gain

Take a polynomial menu of presentations of A as products of
at most T sites, **each** in the normalized prefix gauge of
Q170 with last coefficient divided by the same L. Use d=T
and one independent correction array D_i per presentation.
Use the real linear system of Q170 with the joint constraint

    sum_i G_i(D_i) in I0,                                      (171.3)

where I0 is a specified space of functions vanishing on
genuine words. Examples are the interval and sample equations
of history rewrite, with any of their explicitly priced
multipliers or previously certified closure directions.
Project the gradient of

    sum_i Re <A,G_i(D_i)> / (m M)

onto (171.3) with the direct sum Euclidean norm. Call its
norm b. If b>=2 beta, scale as before so the sum of squared
Frobenius norms over all sites and layouts is <=1 and
the normalized average gain is >=beta. The derivative in
(171.1) includes the common radius r. With

    x=lambda beta/(128 T),    r=x/(2T),    gamma=lambda beta r,

the same estimate 4 sqrt(M) x^j for each degree j>=1
holds **in every individual trial**. Average the cost
bounds of Q170 and use the gain bound on the mean of the
first cross terms. Thus the price passes. In particular
the loss in radius and step count is polynomial even
if just a small fraction of the layouts supply useful
gradients. A failed optimization supplies b<2 beta for
the entire specified sum, not just for each individual
layout.

For bit accounting, the individual coefficient bound gives
||Y_i||<= (1+4x/(1-x)) sqrt(M) on the unit disk for this
radius. Alternatively for general accepted plans use
||Y_i||<=sqrt(2m(d+1)M) by the mean price and the density
lower bound. Replace d+1 by m(d+1) in the size and precision
bounds of Q170 Section 4, including R. The derivative bound
uses d sqrt(2m(d+1)) R. The coupling to the ideal phase is
conditional on the independent index; the estimate (170.7)
holds on averaging, given all previous stages. The stopping
argument therefore still applies. No branch is postselected
after observing its realized size or a purported witness.

## 3. Admissible orders and linear systems

For one explicit implementation, a site is a public group of
slots of product alphabet size polynomial in N,s. The groups
partition the slots. Require that every union of initial groups
of an order consist of at most c disjoint chronological
intervals for a fixed constant c. A sequential blocking works.
Another example interleaves consecutive pieces from two
chronological halves. At a cut the endpoints of the exposed
intervals store the free state indices for the usual
permutation-matrix product computing z(w). At most 2c
indices in [N] suffice, besides the two endpoint indices of
the price contraction. When adding a block, enumerate its
letters jointly and contract all the internal indices of
the newly assembled intervals, using matrix multiplication,
not a separate enumeration of the internal trajectories.
One can also precompute the permutation of each new contiguous
piece of the block, since the block assignment is fixed
in an entry. Thus the exact price and its square have
polynomial-width representations in every allowed order.
This ensures that (R4), extraction by conditioning, and
the final price verification are still possible after
changing orders.

Use a polynomial list of such layouts. The current one
is always available. To admit an alternative, build its
presentation of A as follows. Use exact point evaluations
of A from the current product. Define for functions on the
*original* letters

    Phi(H) = sum_w H(w) product_t X_(t,w_t).

Distinct words have distinct monomials. Each group in
any order can be evaluated on the independent X variables
by summing over that group's alphabet with the appropriate
products of weights. The same applies with some slots fixed
by unit weights. Use the independent evaluation rank test
below on the list of one-letter (here, one **group**)
extensions of the current basis of prefix rows, acting
on the remaining variables. Initially take the empty
prefix. Keep a maximal independent subset of the extended
rows and express all extended rows in it. These are the
next transition coefficients; at the last group take the
actual scalar values. A dependency remains a dependency
when the next group is fixed, so the resulting product
represents A. If the dimension exceeds D, this particular
ordering is omitted. Each retained row is an actual pinned
original, not a deeply nested rational linear combination.
This is the same prefix-basis argument as Q169 but avoids
contracting two incompatible orders.

To find **all** real linear dependencies of a list of u
rational tables (real and imaginary parts as needed), it
suffices to take u independent evaluations of Phi at
independent uniform integers in [0,H), H a power of two.
Until the evaluation span is complete, choose for the proof
a nonzero combination annihilated by the span so far, meaning
its table is nonzero. Its polynomial is then nonzero and
has degree <=T. Conditional on the past the next evaluation
misses it with probability <=T/H by the leading-coefficient
induction of moving charts Section 2. If the current span
is complete no further evaluation is required. Thus failure
on the list costs at most u T/H. This argument also treats
the shorter lists with some variables pinned. For complex
columns use the two real coordinate rows at each evaluation,
with independent tests for separate batches. A real dependency
means an identity in both coordinates.

For (171.3) apply this test to the **union** of derivative
columns from all layouts and the negated certificate list,
then project the solution space to the arrays. Each gradient
entry is computed exactly in its own layout since A is
already represented there. No nonlinear identity of products
of unrelated diagrams is being tested. Each added
certificate must have an explicit polynomial-cost Phi
evaluation. In particular the chronological product for
the old amplitude need not exist: a certificate A(1-z(w))
is evaluated in the *current* allowed order, with the
interval accounting above. All rank tests on a fixed
common blocking may instead use exact Gram matrices.

Choose H>=2^(n^2) T times a public polynomial cap on
the total number of evaluation rows over all restarts
and adaptive tests. Couple to the ideal exact ranks up
to the first missed growth. The probability of any
discrepancy is <=2^(-n^2); do not condition the phase
law on successful future rank tests. All numbers used
in a pinned Phi evaluation have polynomial bit size:
a term uses at most T weights and polynomially many
bounded input factors, the common denominator may use
the product of all input denominators, and there are
at most 2^B words. Each new site solve uses actual
pinned rows. Use a deterministic polynomial cap and
abort that attempt on an invalid layout or bound. In
particular no probabilistic conclusion ever licenses
using a word without direct verification.

## 4. Strict example and scope

Take three ternary sites x,y,z and rank cap one. Protect the
assignments on which

    f=[y=0 and x=0]    equals    g=[y=0 and z<2].

Use A=1 and two layouts, (xy)|z and x|(yz). In the first,
any first variation has form h(x,y)+j(z). Vanishing on
the protected set forces j constant by taking y=1, and
then h constant with opposite sign since every x,y has
some protected z. Thus the variation is identically zero.
In the second the symmetric argument works since every
y,z has some protected x. This argument uses the entire
vanishing space, not a defect of a particular certificate.

Nevertheless the two degree-one families 1-r Z f and
1+r Z g, each in its own layout, satisfy (171.1). With
lambda=1/8 and r=1/32 their mean mass is

    27 - 3 lambda r + (9/2) r^2 < 27.

The sum of derivatives can be certified by the single
identity f-g. Each selected result still has rank one in
the selected blocking. This is a finite strict example
for a partition constraint, not a claim that f=g describes
the endpoint of an arbitrary NCT circuit.

The remaining question is quantitative: can one choose
a polynomial menu and certified variations that give
inverse-polynomial gain at every failed exit, possibly
together with another move? The example does not prove
that. No conclusion that general comparison B has been
achieved follows from the stopping guarantee.

## 5. Exact joint optimization, even in incompatible orders

[Mixed motion](discovery-resume/mixed-motion.md) independently
obtains the product argument after Q170 and supplies a stronger
optimization and dual. In particular the center B_i of the
i-th pencil need not equal A outside the genuine histories.
Here is the extension of (M2) to the unrelated allowable
orders of Section 3, with no Gram assumptions across orders.

Give each layout a rational complex linear family S_i,
with every pencil in S_i implemented as one adjustable
site inside the cap (one can group any fixed short list
of adjacent sites into that site). Require the certified
vanishing space I0 and each S_i to have explicit polynomial
lists with separate Phi evaluations. Require **only within**
each S_i the counting Gram calculation, using its own order.
For example choose the coefficient basis of the adjustable
site. Remove dependent columns within each family. Use the
rank test of Section 3 jointly for all the coefficient
columns, the columns of I0 and A. This supplies every
relation for the following constraints in their actual
function spaces, except for the already charged error:

    B_i in S_i,      B_i-A in I0    for all i;
    U_i in S_i,      mean_i U_i - A in I0.

Drop infeasible center charts before choosing the common
denominator. First minimize mean ||B_i||^2, then separately
minimize mean ||U_i||^2; denote the results by c and C.
Neither objective uses any cross term between charts.
Use the pencils

    Y_i(t) = B_i + t lambda (B_i - U_i),
    lambda = 1/(4m).

Their constant terms equal A on every genuine word and
the sum of derivatives vanishes there, enough for (171.2).
Conversely all feasible pencils with the center and
derivative certificates arise this way. The expected
mass is exactly

    (1-lambda^2)c + lambda^2 C.                                (171.4)

This follows by completing the square in (170.4) for each
pencil. Therefore separate constrained quadratic solves
give the exact optimum among the certified pencils. They
are polynomial rational solves by using a particular
solution and a rational nullspace basis of each constraint
system, then projecting onto the resulting images in the
direct sum Gram form. Zero-cost certificate variables can
be eliminated. Even the dual of mixed motion (M4) only
needs these maps and the **individual** Gram forms; no
uniformly computable Gram on the sum of all families is
required for the optimal price. Its additional claims
about measuring the norm in a larger global space are
separate. Do not apply a global numerical norm calculation
to incompatible layouts without a contraction algorithm.

Here is a useful sufficient test. Assume A belongs to all
S_i, and decompose some F in I0 as sum_i D_i with D_i in
S_i, Re <A,F> >= b M for b>0 and sum_i ||D_i||^2 <= R0 M.
Taking B_i=A and minimizing along the common scalar multiple
of the D_i's gives gain at least lambda^2 b^2/(m R0),
as in (M6). At a failed exit one may try F=A(1-z(w)) or
A times the miss of a single record, by a linear solve
with the same Phi rows. For example when the missing
record has mass at least 3 mu M/4, one can partition
the misses into disjoint pieces and try each restricted
amplitude in a separate S_i. If this succeeds with
polynomially many pieces, R0<=1 and b>=3 mu/4. The
condition is on the **piece with A** in a shared chart,
not on ease of testing the record by itself. A guarantee
of such a decomposition after repeated updates is open.

## 6. Finite checks

Python 3.14.4, standard library and deterministic inputs
from the repository root at 146675c with the drafts:

    python3 -B experiments/20261219-xio-direct/check_mixed_tangent.py

[Output](mixed-tangent-results.json): 22 protected triples;
legal derivative dimensions (0,0,1) and new mean mass
55281/2048 < 27. Three prefix rank examples (1,4,4)
agree between table and weighted evaluations. 2,500
rational identities check the square completion in
(171.4). These examples do not assert success on a
general NCT input.
