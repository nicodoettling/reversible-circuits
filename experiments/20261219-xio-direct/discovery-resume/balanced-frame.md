# Nearly lossless read of a projected frame

21 December 2026 on 146675c with direct drafts.
[Q193](../shared-read.md), [Q134](../component-probes.md),
[Q186](../uniform-word.md), [Q191](../word-frame.md),
[checkpoint](frame-banks-checkpoint.md).
**Constructive lemma, not a discovery guarantee.**

## 1. Scope and check of Q193

The shared-preword claim checks out as written. In (193.1)
the two independent coset draws coincide with probability
1/8; off the diagonal, conditioning on the two different
local coordinates and averaging the three columns does give
uniform distinct images. The first draw is uniform even at
fixed columns. Subtracting the zero component and dividing
by seven gives the claimed factor. The same pinned z0 must
be used for the whole test. The additional hardwiring of
O(log n) bits for the counter still gives an injection,
and completion fixes all other bank patterns. In particular
Q134 is applied to **leaves on the output side**, not to
the whole word from the original x. There is only one w.
Clipping in Section 4 is valid. For arbitrary rational fits
the polynomial-bit threshold proviso there matters: exact
least squares on exponentially many columns need not give
a common denominator with poly(n) bits. Below it suffices to
have poly(N)-bit data. There is no need to evaluate such a
denominator in the printed circuit.

**Simpler improvement for an arbitrary classical sign test.**
Write V for that test on the new coordinates, <f,V>=rho.
Pick a uniform nonzero direction v. On a pair y,y+v return
V on both if opposite; if equal, return opposite signs
according to the coordinate dual to v, using one fair global
polarity on ties. The expected sign at y over that coin is
(V(y)-V(y+v))/2, so the mean score over v and the coin is
N rho/(2(N-1)) by balance of f. Pick the best by enumeration.
Extend v to the three-bit bank of Q193. Evaluate V at the
eight settings, making four such pairs per row. The desired
sign is now balanced on that bank. Implement it by the even
permutation procedure of Section 5 with m=8, at unchanged
asymptotic Q193 price, including for its threshold formulas.
A single conditional swap without parity correction would
not justify this claim. This factor applies directly to rho;
the stronger result below applies to projection mass B.

## 2. Result

Let N=2^n, w one common positive n-wire NCT preword, and
f the balanced target sign **after** transport by w. Use
rightmost-first products. Let

    Y = sum_i a_i h_i,    <f,Y> = ||Y||^2 = B,

where there are K<=poly(N) signs h_i on these new coordinates
and the rational coefficients have poly(N) bits. Use uniform
inner products. In particular Y may be the orthogonal projection
onto the span of the h_i. Eliminate dependent columns and solve
the ordinary system of inner products. Integer Gram entries
after multiplication by N have magnitude <=N, so minors cost
O(K log(KN+2)) bits. There is no conditioning requirement.

Take m=2^l for l the least even integer >=4 log2(n+2),
eventually m<N. Deterministic
poly(N) construction gives signed output score at least

    (1-2/m-1/sqrt(m)) B - 2^(-2n).                              (B1)

The word runs w once, then a suffix of cost poly(n)(K+1)
for fan-in-two Boolean tests of depth O(log n), or
2^o(n) (1+sum_i (W_i+1)) for designated output signs of
supplied n-wire words of lengths W_i. Mixtures of these leaves
are allowed with the respective prices. Every reader is literal
on the same n wires with no initializations. The construction
depends on the supplied data; a table-only choice is still
needed. Q186's Walsh list (193.2) with |w|<=L/2 fits.
For example average B>=3p suffices eventually with these prices.

## 3. Balance on short parallel flats

Choose a uniform l-dimensional binary direction D and use all
its parallel flats. A bar denotes average in one such flat.
The following lower bound for a locally balanced read is
the key point:

    2 <f,Y> - 2 E[bar(f) Y] - E[(1+|bar(f)|) Y^2].              (B2)

Indeed within a flat set K0 to the vectors of mean zero
in [-1,1]^m. Then a=(f-bar(f))/(1+|bar(f)|) belongs to K0.
First ignore precision. Let h be the Euclidean projection of
2Y onto K0. For every a in K0,

    <a,2Y-h> <= <h,2Y-h> = ||Y||^2-||Y-h||^2 <= ||Y||^2,

by differentiating squared distance toward a. Multiplying
by 1+|bar(f)| and using bar(h)=0 proves (B2). The projection
uses Y only, **not the target signs on that flat**.

For any fixed y the m-1 other points of its flat are individually
uniform off y, and pairwise uniform distinct off y. This uses
that two distinct nonzero binary vectors are independent. Thus

    E_D bar(f)(y) = (N-m)/(m(N-1)) f(y),
    E_D bar(f)(y)^2 = (N-m)/(m(N-1)).

For the second identity all distinct products in the square,
including those involving y, have mean -1/(N-1) since f is
balanced and f(y)^2=1. Hence averaging (B2) gives at least
(1-2/m-1/sqrt(m)) B by Cauchy. The second-moment bound is
**pointwise before weighting by Y^2**. A small unweighted
set of imbalanced flats alone would not justify this step.

To select D without enumerating all l-tuples, replace
|bar(f)| by (sqrt(m) bar(f)^2+1/sqrt(m))/2. This gives
a rational lower bound with the same average estimate.
Choose independent columns greedily by conditional expectation.
For each trial extension, pass to the quotient by the columns
already chosen, using the flat averages of f there. A future
uniform subspace of the required dimension through a specified
quotient point samples other cosets individually uniformly,
and two different others uniformly without replacement. Thus
compute the first two moments of the final average directly
by summing over at most pairs of cosets, including the fixed
one, with multiplicities 1, t-1, (t-1)(t-2) for the applicable
ordered choices, t the remaining size factor. For example
the square numerator is the fixed square, twice the fixed
value times (t-1) times the mean of the others, (t-1) times
their mean square and (t-1)(t-2) times the distinct-pair
mean. Omit empty terms. This works even though the conditional
coset values are no longer signs. All weights Y,Y^2 are
known on the original points. Some extension preserves the
conditional lower bound, so polynomial enumeration suffices.

## 4. Fold before implementing

There is a period-eight map T to [-2,2] equal to its argument
on [-2,2], equal to 4-y on [2,6], and extended periodically.
For **every** a in [-1,1],

    2a T(y)-T(y)^2 >= 2a y-y^2.

In fact T(y) is no farther from a than y: for 2<=y<=6
the old and new points sum to 4, for y>=6 use boundedness,
and use oddness for negatives. Thus we may project 2T(Y)
instead of 2Y in Section 3, with exactly the same bound,
by applying the inequality to the local a there. Do not
reduce modulo eight by a discontinuous centered remainder.

Round each a_i to the nearest multiple of 2^-b with
b=2n+ceil(log2(K+1))+8. Retain its numerator only modulo
8 times 2^b. After summation with signs, fold by T. The
folded value differs from T(Y) by <=2^(-2n-8) since T is
1-Lipschitz and periodic. The displayed quadratic on [-2,2]
is 6-Lipschitz and the local multiplier is <=2, proving
the slack in (B1). This is why a long common denominator
is harmless even for very poorly conditioned projections.

## 5. Turn the local read into a permutation

Write the new coordinates as A(u,z), using the chosen direction
for the l bits z. Evaluate the folded vector Z on all m
settings of z for each u. Project 2Z as follows:

    h_i = clip(2Z_i+c,[-1,1]),          sum_i h_i=0.

Existence follows by continuity and monotonicity in c.
For any feasible a, the residual 2Z-h paired with a-h
is nonpositive by clipping and the zero means; thus this
is the required projection. Use the first solution by
fixed ties among the breakpoints or the linear intervals
between them. For the latter, enumerate all pairs of
breakpoints bounding a consecutive nonempty interval, find
the free indices at the midpoint and solve the linear
equation there if the number of free indices is positive.
Constant zero intervals include a breakpoint solution.
All coordinates have common denominator dividing 2^b m!.

The probabilities p_i=(1+h_i)/2 sum to m/2. With cumulative
sums s_i (s_0=0), choose the plus positions by

    floor(s_i+theta) - floor(s_(i-1)+theta) = 1.

The indices here run from 1 through m. Exactly half are
chosen. Uniform theta in [0,1) gives expected sign h_i
at every position. Use one theta for all rows, selecting
the best score over the O(N) breakpoints including 0 by
table evaluation. The formula is right continuous. All
breakpoints use only poly(n) bits. The use of f to select
**one number** is legal; there is no per-row fitted advice.

Map the plus positions to last bit zero and the others to
one. Pair the mislabeled positions of the two kinds in
order by their ranks. This gives a list of m^2 possible
transpositions with activation bits d_j. To ensure even
action, let e_j be the prefix XOR of these bits, e_0=0,
and fix a transposition tau preserving the final bit.
At position j do

    tau^(e_j) transposition_j^(d_j) tau^(e_(j-1)).

Each action is even, a product of at most two triples;
interior tau's cancel and the last does not change the
answer. There is room for tau since m>=4. This yields
the score in (B1) without relying on any particular
initial z. Implement A^(-1) once immediately after w.

## 6. Gate budget

For each of the polynomially many z settings, compute
the residues of the rounded weighted sum as in Q193
Section 3. Replace negative contributions by a constant
plus nonnegative weights on Boolean tests; reduce coefficients
modulo 8 times 2^b. The absolute unreduced sum is bounded
by (K+1) times that modulus up to a constant factor.
Thus Q193's small prime-power counters and reconstruction
of the **integer sum** apply with poly(n)-size alphabets:
choose their lcm larger than this bound, reconstruct by
adding the CRT constants and testing the polynomially
many possible quotient intervals. Then take the low b+3
bits and fold. This is a fixed number of polynomially many
parallel additions and comparisons after the residue tests.

All remaining computations above use fan-in-two depth
O(log n) and poly(n) size: enumerate polynomially many
cases, compare by first differing bits, sum by carry-save
triples and final carries, and multiply integers by adding
partial products. In the linear intervals the divisor
is a number between 1 and m; enumerate this value and
multiply the numerator by the precomputed m! divided by
that value. Prefix sums with theta and floors can use
comparisons to all m+1 possible integer boundaries with
cleared denominators. No variable large division is needed.
Unfolding the Boolean logic and the triple commutators
therefore needs only poly(n) copies of the residue programs.

As in Q193 borrow O(log n) more u bits if necessary for
the counter alphabet, hardwiring their settings successively.
For each setting and requested triple use the three specified
targets in the z register at that setting. Extra labels may
use other patterns since the completed operation fixes them.
At a supplied leaf word the evaluation address is a fixed
affine injection of all remaining bits, with this setting
and the leaf's own z value pinned. Q134 applies directly.
No copy of the preword is used in this loop. This proves
the stated bounds, including the use of just n wires.

For a check, Y=0 gives no positive obligation. For Y=f the
projection read must cope with flats entirely of one sign;
on such a flat bar(f)=+1 or -1 and (B2) is nonpositive.
It would be wrong to promise the original score on every
individual flat. The guarantee uses averaging over directions.
