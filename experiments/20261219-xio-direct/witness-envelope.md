# Q148. A pointwise upper bound across cuts of the description

21 December 2026, 146675c with the experiment delta.
[Contract](plan.md), [transport](frequency-transport.md),
[adaptive projection](discovery-resume/description-projection.md).
**Unconditional algorithm and stopping alternative, author scope.
The good alternative is not proved universal.** No hardness premise.

The additive-width projection keeps an expanding space of tests
and searches for a compact direction correlated with its residual.
Here the tests are forgotten. Instead propagate a *positive weight
on descriptions*, not a signed amplitude. At a cut we deliberately
overpay for the part no longer represented coherently. The overpay
is measured, and the bound is **pointwise before** any numerical
rounding. A small global squared error alone could erase every
correct spelling.

## 1. Statement

Use comparison B on positive n-wire NOT/CNOT/Toffoli words (distinct
wires, rightmost gate first), N=2^n, any fixed polynomial size bound
s. Put T=max(1,s(n)), a=the alphabet size including a blank, and
b=T ceil(log2 a). Represent a possible spelling by T letters in
execution order. Write Q_d for its endpoint matrix (inputs on rows),
P for the requested endpoint. Fix rational 0<eta<=1/16 and
W=2^floor((1/2-eta)n). Fix any public integer width cap D>=2
polynomial in N. Use large n, in particular W>=8. All decisions use
P, n and public parameters only. Use fixed ordering for all ties.

Start with weight mu(d)=1 on every spelling. In at most b+2 rounds
the following algorithm either:

* gives actual T-slot words with rational signed coefficients of
  sum one and total absolute value <=W, whose matrix sum is P; or
* returns a particular round and cut where its measured upper bound
  is expensive. Section 5 gives a quantitative rank witness for
  that cut, **not** an impossibility proof for this endpoint.

One sufficient condition for success is that the product of the
measured mass ratios of the cut operations in each round is at most
W^2/4. The test restarts each round; no constant factor per gate
is granted for free. Width and arithmetic cost are polynomial in
N,s,D. No enumeration of a^T descriptions is used.

On success [Q142](frequency-transport.md) applies since eventually
T<=N^(eta/4). Use its assembly, verification, positive padding and
small-n conventions (common maximum with s(n)+6 for n>=2, canonical
finite startup, n=0 empty, n=1 endpoint parity). Eventual length
2^floor((1-eta/400)n), exact same n wires on every tape. The entire
printed word agrees across equivalent spellings including unequal
lengths, even given both sources and polynomially many fresh calls.
A failing table can use the padded source, preserving correctness
but **not** claiming comparison.

## 2. One filter, or an answer

Let mu be the current nonnegative weight, mass M. In its counting
inner product put

    r_xy(d) = Q_d(x,y) - P(x,y),
    Z = 1 - projection_span{r_xy} 1,      m = sum_d mu(d) Z(d)^2.

Use rational Gram elimination, removing dependent columns on the
support, and keep the resulting expression on *all* d. Hence Z=1
at every true spelling, even off support. Orthogonality gives

    sum mu Z = m,                     sum mu Z Q_d = m P.      (148.1)

If m>=M/W^2, normalize mu Z by m. Its absolute price is at most
sqrt(M/m) by Cauchy-Schwarz. Otherwise the new weight mu Z^2
costs <M/W^2 and leaves the true spellings unchanged. This use of
the source promise does not require the issuer to find even one
true spelling. Unlike restarting a fixed pilot on every round,
the next Gram matrix will use a new weight.

Maintain mu as follows. Attach a hidden label j_i to each letter
d_i. For the extended word let A(d,j) be a scalar matrix product,
one matrix per extended letter, boundary dimensions one. Use

    mu(d) = sum_j A(d,j)^2.

Initially all matrices are the scalar one with a single label.
Sums of squares, inner products, and mixed image moments use
tensor copies with common letters and (for the amplitude) common
hidden labels, summing locally at each step. Matrix entries of
Q_d use width N. Z uses width <=1+N^2 by propagating the entire
image matrix and taking a linear form. Thus multiplying the
amplitude by Z gives width <=R=D(1+N^2).

On the first branch, get actual words by prefix elimination as
in [description projection, Section 3](discovery-resume/description-projection.md).
For clarity use a uniform extension on all letters and labels
(pad by zero matrices to equalize label counts). Preserve the
constant and the features for A^2, A^2 Z^2, A^2 Z and A^2 Z Q_d
by tracking their tensor prefix vectors. After each extension take
an affine dependence among more than the dimension plus one
vectors and move nonnegative weights until a coefficient vanishes.
Repeat. Future extensions are linear on the preserved coordinates.
At the end assign each retained path its probability times A^2 Z,
dividing by the preserved mean of A^2 Z. The same second moments
give the same price and (148.1). Repeated words and zero weights
are harmless. Elimination uses polynomial bit sizes: the prefix
vectors of actual paths have polynomial bit size, minimal dependence
coefficients can be taken as integer minors, and each pivot adds
only a polynomial number of bits to a common denominator.

## 3. Paying for a discarded tail

On the second branch process the T-1 cuts in order. At one cut
write the current amplitude as a matrix X on extended prefixes and
extended suffixes. Its rank is at most R. Split

    X = G + C,      G = projection onto selected columns of X,
    ||G||_F^2 = g,  ||C||_F^2 = e,   g+e=||X||_F^2.

Here the projector is applied on the left. Retain at most D-1
columns, chosen in Section 5. If rank X<=D compress exactly,
with no tail. Otherwise factor the residual C=L H with orthogonal
nonzero columns L_j, j=1,...,t, t=rank C. Choose dyadic powers
lambda_j with 1 <= ||L_j||^2/lambda_j^2 < 4 and put

    U_j = L_j/lambda_j,                  V_j = lambda_j H_j,

where H_j is row j. Let u=1+1/(16T), v=4 ceil(sqrt(T)).
For every extended prefix p and suffix q,

    X(p,q)^2 <= u^2 G(p,q)^2
                  + v^2 sum_j U_j(p)^2 sum_l V_l(q)^2.          (148.2)

Indeed (u^2-1)(v^2-1)>=1 gives the weighted two-term square
inequality, then apply Cauchy-Schwarz to C(p,q). Its total right
side is

    u^2 g + v^2 (sum_j ||U_j||^2) (sum_l ||V_l||^2)
      <= u^2 g + 4 v^2 t e.                                   (148.3)

The last step uses orthogonality: sum ||L_j||^2 ||H_j||^2=e.
Divide the **actual** total on the left of (148.3) by g+e to
define the mass ratio phi. It is >=1. Allow exact retention
with phi=1 when rank fits. Other rational u,v satisfying the
same inequality can be tried and the least cost taken.

Implement the right side of (148.2) with just rank(G)+1 states
at this cut. Mark the adjacent two sites with new hidden labels.
On labels (0,0) pass u G through the retained states. On labels
(j,l), j,l>0, pass v U_j(p) V_l(q) through **one** extra state.
The mixed cases have zero amplitude by disjoint state coordinates.
Thus the tail is paid as a product of two independently summed
squares, not as t retained states. No label persists to a distant
site. Prefix and suffix factors are linear combinations of existing
bond coordinates, so absorb them in just the two adjacent matrices;
no other bond grows. Summing the pointwise inequality over old
labels proves that every description weight is nondecreasing at
this operation. In particular poor approximation at the unknown
true spelling is allowed.

To implement all factorizations, write X=B F at the current bond.
Compute B^tr B and F F^tr by contractions. Eliminate null
directions and use these inner products for rational orthogonal
bases and column projection in bond coordinates. Equivalently,
independent columns of X or C can be found by conditioning a
suffix on successive letters with positive sum of squared residual
norms. Given an orthogonal column basis L of C take
H_j=L_j^tr C / ||L_j||^2. None of these operations require explicit
exponential matrices. After each cut use the stabilization below.

## 4. Precision, mass and termination

After each cut (or just once for T=1) permit a total change of
at most

    zeta = 1 / [64 (b+2) T W^2]

in the sum of absolute changes of the description weights. Abort
a round immediately if the running product of phi exceeds W^2/4,
**before** stabilizing that operation. For a completed round this
gives

    M_next <= (W^2/4)(M/W^2 + T zeta)
            <= M/4 + 1/[256(b+2)].                             (148.4)

Every true spelling retains weight >=1-(b+2)T zeta>1/2,
because Z=1 there, resets only increase weights, and there are
at most (b+2)T stabilizations. Thus M_next<=M/2. With M_initial
<=2^b, b+2 consecutive completed filtering rounds are impossible.
All intermediate squared masses before stabilization are bounded
by 2^(b+2), by the same estimate with a partial product. A zero
amplitude cannot occur. This proves termination and bounds the
sizes needed in the following implementation.

**Stabilization.** There are two separate problems: growth of
the hidden alphabet and bit lengths across successive cuts. The
following handles both; labels are not part of a printed word.

1. Rebase the current rational amplitude in its prefix spaces
   as in [description projection, Section 4.3](discovery-resume/description-projection.md).
   At each layer choose independent extensions of the previous
   prefix basis by extended letters. Exchange an element whenever
   a coordinate of an extension in this basis exceeds 2 in
   magnitude. In a fixed nonsingular minor each exchange more
   than doubles the absolute determinant; nonzero minors of
   actual prefix products have polynomial bit bounds, above
   and below. Hence polynomially many exchanges suffice. The
   resulting internal entries are at most 2 in magnitude. The
   last entries are actual extended-word values bounded by
   2^(b+2). Use the original rational products to perform this
   rebase; do not re-expand rounded bases.
2. For each site and letter flatten each of its matrices over
   the hidden labels into a column of length <=R^2. The sum
   of their outer products determines that letter's entire
   doubled transfer, hence determines all squared sums used
   for mu. Factor the sum as at most R^2 outer products by
   rational symmetric elimination with nonnegative pivots.
   For a positive pivot, use its column divided by its square
   root and continue on the rational Schur complement. A zero
   diagonal has zero row by positivity. Each final column
   is rational times a square root of one positive rational.
   This gives a conceptually exact new amplitude, with hidden
   alphabet padded to R^2 and the same mu. It need not preserve
   the values of the individual old label paths.
3. Before this factorization the alphabet at each site had
   at most H=R^2(R+1)^2 labels: the reset affects two sites,
   with at most R+1 choices at each, and a filter needs no
   new label. Each new component is bounded by the square
   root of its diagonal entry, at most C=H 2^(b+2).
   Round these entries to a fixed dyadic grid of spacing
   2^(-F), by bounded bisection and rational squared
   comparisons including the sign. Use the least F>=1 with

       (a R^2)^T * 2 T * R^(2T) * (C+1)^(2T) * 2^(-F) <= zeta.

   Indeed each path value changes by at most
   T R^(T-1) (C+1)^(T-1) 2^(-F) by telescoping. Both path
   magnitudes are <=R^(T-1)(C+1)^T, proving the absolute
   weight guarantee after summing. The bit precision F is
   polynomial and does not depend on the input precision.

Between stabilizations use rational arithmetic. Bond eliminations
can be computed as Gram or minor formulas on the input factors;
in particular recompute projections from the *original* column
names rather than nesting approximate projectors. All column
names have T letters. Within one cut the matrices and contractions
have polynomial bit length by clearing common denominators per
site. The chosen dyadic powers have polynomial exponents since
nonzero squared norms are rationals of polynomial bit length.
Mass products over one round also have polynomial bit length.
Thus there is no iteration of an uncontrolled bit bound.

## 5. Finding a costly cut

Here is one deterministic selection rule, with an explicit
failure certificate. Take

    theta = 1/(2048 R T^2),
    k = floor((D-1)/(4 ceil(log2(1/theta)))).

If k=0 the rank conclusion below is vacuous; for instance any
fixed positive power of N for D gives k>=1 eventually. At the
current cut choose up to D-1 actual independent columns by
[description projection, (D8)](discovery-resume/description-projection.md).
With C the current residual and e its squared norm, select a
nonzero column c of C with

    ||C^tr c||^2/||c||^2 >= ||C^tr C||_F^2/e.

This is possible by averaging with weights ||c||^2. Condition
on one extended suffix letter at a time, keeping the inequality
for the ratio of sums with positive denominator. Four copies
of the matrix product suffice, pairing prefix letters by row
and suffix letters by column in the expansion of the squared
Gram norm. The left side is the exact decrease of e when adding
this column direction.

If X has a rank-k approximation with squared error at most
theta ||X||_F^2/2, every projected residual has one too by
projecting the approximation. While e>theta ||X||_F^2, the
trace of C C^tr on a space of dimension <=k is at least e/2.
Frobenius Cauchy-Schwarz shows the decrease is >=e/(4k).
After D-1 choices e<=theta ||X||_F^2 unless it reached zero
earlier. By (148.3), t<=R, v^2<=64 T,

    phi <= u^2 + 256 T R theta <= 1+1/(2T).

If every cut in a round satisfies this, their product is
<=exp(1/2)<W^2/4. Thus a failed round identifies a specific
current cut with phi>1+1/(2T) and **no** rank-k approximation
within that squared error. The matrices are those at that
operation, including earlier label choices and stabilizations,
not the initial Gram residual or the truth table of P.
All diagnostics are reproducible by the deterministic rule.

**Remaining question.** Can one pay for the total sequence of
resets for unrestricted short endpoints, possibly by a different
choice of positive representation or filter? Pointwise dominance
is stronger than what is necessary. It is enough to preserve a
single true spelling at each step if it is the same one; changing
the witness without transferring its weight does not justify
(148.4). This reduction neither discards a rare witness on the
basis of a mean-square estimate nor proves the budget adequate.

## 6. Checks

At 146675c plus the experiment delta, standard library, Python
3.14.4, no random choices:

    python3 -B experiments/20261219-xio-direct/check_witness_envelope.py

[Script](check_witness_envelope.py), [output](witness-envelope-results.json).
On the union of binary and signed binary 3-by-3 matrices, there
were 366 rank-three cases. A width-two reset obeyed the pointwise
bound at all 3,294 entries. Retaining just the first component
would have lost weight at 1,632 of them. A separate hidden-label
test checked 2,916 quadratic values after rounding the factors of
a small Gram matrix. The budget inequalities were also checked for
1<=T<=1000. These are local identities, not a check of the full
compiler, a performance estimate or evidence of general coverage.
