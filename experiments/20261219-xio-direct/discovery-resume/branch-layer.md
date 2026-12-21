# A whole prefix layer: integrated prices and a different false-branch exit

21 December 2026 at 146675c with the experiment delta.
[Checkpoint](branch-layer-checkpoint.md), [Q150](../branch-capacity.md),
[Q140](../return-path.md). **Unconditional algorithms and sufficient
tests; no unrestricted success bound.** No premise. These are
two different ways of using a large set of moment fits. The first
keeps the short spelling as a witness, the second is prepared
to print a result **even when no such spelling passes through
the selected node**.

## 1. Conventions

[December B](../plan.md), positive n-wire NOT/CNOT/Toffoli words
on distinct wires, rightmost gate first, N=2^n, any fixed
polynomial size bound s. T=max(1,s(n)) integer slots, alphabet
of a letters including blank, descriptions in execution order.
Image matrices have input rows and multiply chronologically.
Fix rational 0<eta<=1/16 and W=2^floor((1/2-eta)n).

Try a cut at any time. Write p for a prefix **description**
and U_p for its matrix, v for a suffix description and V_v
for its matrix. The prescribed suffix endpoint at p is

    Y_p=U_p^tr P,    y_p=vec(Y_p),     q_v=vec(V_v).

Prior slot restrictions are allowed. Assume the remaining
prefix and suffix sets form a product, each with a polynomial
width rational matrix-product membership test. The unrestricted
schedule is the main example. Prefixes and suffixes are still
counted with their multiplicities. Use any polynomial-size
family of rational matrix-product features of polynomial
width and bit length in N,s. All such features may be
selected adaptively from public data with fixed ties.
Examples are a fixed number of simultaneous trajectories,
any one restriction on O(n/log n) letter positions, *all*
such indicators in a linear span, and features supplied by
earlier public fits with bounded precision. No use of an
input spelling is made in any decision.

## 2. Integrate an exponentially branching cut

First use counting measure on suffixes. More generally let
w(v)>=0 be a single suffix pilot with w=1 at every true pair
in the cell. It must not depend on p in the following formulas.
Let

    M=sum_v w(v),  G=sum_v w(v) q_v q_v^tr,   L=range(G).

If M=0 there is no true pair. Otherwise let G^+ denote the
inverse on L, zero on its orthogonal complement. It is rational
by choosing a rational basis of L and orthogonally projecting
to L by Gram elimination. Define

    delta_p=(I-G G^+) y_p,             lambda_p=y_p^tr G^+ y_p,
    z_p(v)=q_v^tr G^+ y_p.

At this pilot Q150's unfloored capacity of the individual
prefix child is

    m_p=0 if delta_p!=0;     m_p=1/lambda_p otherwise.          (1)

In fact in the first case 1+delta_p^tr(q_v-y_p)/||delta_p||^2
is zero on the pilot support. In the second,

    sum_v w z_p q_v=y_p,     sum_v w z_p=1,
    sum_v w z_p^2=lambda_p.

The middle equality follows by summing the entries in one
matrix row. Pair any admissible filter 1+l^tr(q_v-y_p)
with z_p; its inner product is one, forcing squared norm
>=1/lambda_p. Equality holds for z_p/lambda_p, itself
admissible. Nonzero y_p in L gives positive lambda_p.

The reciprocal and the exact zero test in (1) need not have
small matrix products. The following **majorant**, not an
unjustified exact contraction of (1), avoids both. Fit
coefficients of prefix features jointly over all p in

    Z(p,v)=1+B(p)(z_p(v)-lambda_p)
              + C(p)^tr delta_p + D(p)^tr(q_v-y_p).             (2)

B is scalar, C,D have N^2 entries; any of their feature
sets can be empty. Every added term vanishes on a true pair.
For each fixed p the term C^tr delta is a linear residual
on the support because (I-GG^+)q_v=0 there. Thus

    H(p)=sum_v w(v) Z(p,v)^2 >= m_p,
    F=sum_p H(p) >= sum_p m_p >= #true pairs.                 (3)

Use ordinary real least squares for the minimum F. Include
the coordinate entries of U_p among the D features. Then a
root filter 1+<A,U_p V_v-P> is in (2), since it equals
1+<U_p^tr A,V_v-Y_p>. Consequently F is no larger than
the parent unfloored capacity for the **same** w. This
does not assert that F beats every member of an enlarged
child menu. To carry arbitrary other inherited weights,
one may fit just a general linear residual with prefix
controls as D, separately with each such weight including
p-dependent ones, and minimize the totals. At fixed p
each resulting H majorizes the child minimum. Only the
suffix-only pilot uses the formula for G above.

For interpretation take D=0. On every compatible p the
exact excess is

    H(p)-m_p=(M-m_p)(1-B(p)lambda_p)^2.                        (4)

This follows by splitting the constant into z_p/lambda_p
and its orthogonal complement. No condition number is hidden
in (4). On incompatible p the choice B=0 and
C=-delta_p/||delta_p||^2 would give zero. In particular a
**sufficient structural lemma** for exact integration is
that these two scalar inverse tables, extended by zero on
the opposite set, are in the chosen prefix feature spans
(include products of the second with the coordinates of
delta). The coefficients are not required as input. For
example if the two statistics ||delta||^2 and lambda each
take a constant number of values, constant-degree monomials
in them suffice by interpolation, without knowing the
values. Outside such cases the actual fit (2) is still
performed. Forcing a small relative error in lambda alone
is insufficient when M/m_p is large.

**Use of the layer.** Compute F and all partial sums of
H(p) for any specified prefix of p by tensor contraction:
multiply letter matrices with the same letter for every
factor and sum over each free letter locally. Each q or
y coordinate needs width at most N, hence both quadratic
statistics and every product used in a normal equation
have polynomial width. On singular fits solve on an
independent subset. Inputs have polynomial bit length;
clear denominators per layer and use minors for the linear
systems. Sample p exactly in the ideal law H/F by successive
letters proportional to the partial sums. Rational binary
rejection with n^2 attempts per draw costs negligible
failure in N. Zero F prunes the cell. Thus one can jump
across **arbitrarily many** slots, paying the actual F,
not the number of potential child nodes. A deterministic
variant visits all p of probability >=1/J for a polynomial
J by pruning partial sums, at most J nodes per depth.

For example, after a jump use the ordinary Q150 reference
search on suffixes. If its root integer capacity is h_p
and its subsequent rebates on a true description are R_pv,
its contribution to success is

    sum_(true p,v) H(p) R_pv / (F h_p).

Here h_p<=H(p) when the suffix search includes w, and no
division by a zero capacity occurs on true pairs. With
coarser terminal cells the sum is still over descriptions.
This accounts for the changed layer distribution, not the
product of separate, unconditioned good-prefix estimates.
The early exit criterion M times the number of prefixes
<=W^2 F for the least-squares fit is valid if the root
residuals are included: orthogonality yields sum w Z=F,
sum w Z U_p V_v=F P, and Q150 Section 2's signed extraction
applies when F>0. A small F and a large F have different
uses. No general bound forcing either useful case is known.

This common-Gram calculation also handles the Q150 tuple
pilot at an arbitrary prefix. With a fixed tuple x of O(1)
starting points, group prefixes by U_p(x). There are at most
N^O(1) groups, each recognized by the synchronized trajectories.
In a group with value z the suffix pilot is just [V_v(z)=P(x)],
independent of p. Fit the groups separately, including empty
and zero-weight cases. This disjoint sum requires no approximation.

## 3. Use a false prefix directly: a regularized scalar exit

The following search is independent of taking a large rebate.
It allows the suffixes to span the full function space. Try
each orientation and requested bit separately, even using
different cuts or prefixes. Here P denotes the chosen orientation.
Put

    r=2^floor((1/2-2 eta)n),       epsilon=2^(-floor(eta n)).

For the output sign chi(y)=(-1)^(y_j) at coordinate j, define

    f_p=U_p^tr P chi,          b_v=V_v chi.

These are vectors of length N, so f_p(U_p(x)) is exactly the
desired sign at x. Let nu be any normalized public nonnegative
matrix-product law on suffix descriptions independent of p
in the current group, including uniform. It need not agree
with w. Let A have <=r arbitrary sign columns on n bits,
each supplied by a public poly(n,s)-length word with
designated bit, a constant or a Walsh sign (the empty
matrix is allowed). The algorithm may try a
polynomial menu of such A and nu. Compute

    E(p) = min_(c,alpha) [
       || f_p - A c - sum_v nu(v) alpha(v) b_v ||^2/N
                 + (epsilon/r) sum_v nu(v) alpha(v)^2 ].       (5)

The charge on c is zero because those columns will be
printed directly. This tests a different property than
membership in the suffix span. There is **no bound on the
rank of that span** and no requirement to interpolate the
full image matrix or even the same prefix for two bits.

### Fit without enumerating descriptions

Compute K=sum nu(v) b_v b_v^tr with two synchronized copies.
The map alpha -> sum nu alpha b depends only on the projection
of alpha onto the span of the N coordinate functions of b_v
in the nu inner product. Thus take alpha(v)=b_v^tr z. The
prediction is A c+K z, and the penalty is (epsilon/r) z^tr K z.
Solve this positive semidefinite quadratic system by elimination,
setting free coordinates to zero. A minimizer exists since
this is an ordinary squared-distance problem in finite
dimension. Applying the same elimination to all coordinate
right sides gives a linear minimizer in f_p. Consequently

    E(p)=f_p^tr B f_p

for a fixed rational positive semidefinite matrix B. No
square root is needed. This quadratic function of the prefix
permutation has a public polynomial-width representation.

Now optimize a **prefix** rather than just scoring a sampled
one. Take a nonnegative rational prefix law u(p) with cheap
contractions, and a polynomial list of prefix features h_i.
Form the matrix

    sum_p u(p) h_i(p) h_j(p) [E(p)-epsilon].

On an independent basis modulo zero u-norm, a nonpositive
direction gives a nonzero h in their span with

    sum_p u(p) h(p)^2 E(p) <= epsilon sum_p u(p) h(p)^2.       (6)

Find one by symmetric elimination: a nonpositive diagonal
already works; otherwise take a positive pivot, recurse
on the Schur complement and lift by completing the square.
If positive definite, this particular entire feature span
misses (6), not all possible searches. Given h, fix prefix
letters by conditional expectation in that measure, always
keeping positive denominator. This finds an actual p with
E(p)<=epsilon. All these computations are exact contractions
of a fixed number of polynomial-width factors. For example
try u=H of (3), a normalized version where convenient,
and try all prefix matrix coordinates and all the slot
indicators of Section 1 jointly as controls. Uniform u
is also useful: no extension of a prefix needs to have
positive capacity for this test.

### Why false branches can help

At any child with positive m_p, membership y_p in L
implies f_p is in the span of the b_v on that support.
If that span is contained in the chosen column span,
E(p)=0 even if M/m_p is arbitrarily large. More generally
one may subtract **any** A c before asking for signed
interpolation with squared nu price <=r on the remaining
sign vector, or trade price for mean square error as in (5).
For example if the relevant b_v span has dimension l<=r,
choose A itself to be a basis of **actual suffixes**. To
find the basis with no suffix enumeration, compute the
weighted second moment of b_v under the pilot-supported law.
Its range is exactly this span. With current orthogonal
projector J onto selected columns, the sum of w ||(1-J)b_v||^2
is positive until the basis is complete. Fix letters one
at a time keeping that sum positive by contraction. This
works for scalar nonnegative weights without any entrywise
nonnegativity of the intermediate matrices. The basis can
be arbitrarily ill-conditioned. The modular step below is
necessary for this generality.

Here is a precise aggregate consequence for large proxy
populations. In (3) use the fitted H as u, allow h=1,
and consider a set of prefixes of H-mass fraction >=1-epsilon/2
where E(p)<=epsilon/2. Then (6) passes, since E<=1 everywhere
by the zero fit. This needs **no true member** of that set.
In particular, suppose the inverse tables in Section 2 are
exactly representable, F>0, and the pilot-supported suffix
bits have span of dimension <=r. Then H=m_p, so the
procedure returns a prefix yielding the exact sign from
that span, even if nearly all integrated mass consists of
false positives. No search over surviving prefixes and no
relative-capacity threshold are needed. This is only a
sufficient situation, not the general algorithm's input.

One can avoid an exact inversion hypothesis at this step.
For example, with the same small supported sign span, the
unweighted sum over prefixes of H(p) times the squared
distance of f_p to that span, divided by N, is at most
F-sum_p m_p. Indeed on a compatible prefix the distance
is zero and on an incompatible one m_p=0. Thus a relative
excess of at most epsilon times F suffices. **Do not try
to compute** the exponential sum of reciprocals to certify
this condition. Use (6) on the actual H instead, or even
the unpenalized projection error itself, both quadratic
in f_p before multiplication by H. The estimate explains
when the test must succeed despite many false branches.

### Compile a passing fit

At the chosen p put g=sum nu alpha b_v. Then

    ||f_p-Ac-g||^2 <= N epsilon,   sum nu alpha^2<=r,
    ||g||_infinity<=sqrt(r).

Do **not** bound the magnitude of the fitted c_i by the
size of f_p. Use prefix elimination
as in [Q148](../witness-envelope.md) to preserve mass,
sum nu alpha^2 and the N entries of g on polynomially
many actual suffixes. Specifically start from uniform letters
and preserve the membership times weight and the products
with alpha^2 and alpha b_v, retaining actual representatives
with positive probabilities. Divide by the common total
weight. Set a_v equal to the resulting probability times
alpha(v); then g=sum a_v b_v and L=sum |a_v|<=sqrt(r).

For L>0 select m=ceil(1024(n+1)r) suffixes. Under independent
choices with probabilities |a_v|/L their signed observations
at each y have expectation g(y)/L and values +/-1.
The average times L differs from g(y) by >=1/8 with probability
<=2 exp(-m/(128L^2)). Indeed the centered log moment
generating function of a sign has value and derivative zero
at zero and second derivative at most one by tilted variance.
Exponential Markov and both signs give the bound. The sum
over y is <1. Select the list deterministically, each time
minimizing the conditional expected number of failed y.
Every probability is an exact binomial tail on the remaining
positions with one public rational success probability per
y, so all arithmetic is polynomial in N,s. No independence
of different y is needed. For L=0 omit this list.

**Modular rounding.** The resulting approximation has <=r+m
terms including the direct columns. First reduce every
coefficient (including +/-L/m) into [-2,2) modulo four.
All inputs to this linear combination are signs. Therefore
the sum is unchanged **modulo four at every point**. This
uses only rational division on the polynomial-bit fit, not
its synthesis in the reader. Round each reduced coefficient
to the common dyadic mesh 1/Q, with Q the least power of
two >=8(r+m+1). The total perturbation on the circle has
size <=1/8. Decode by the nearer of +1 and -1 **on the
circle of circumference four**, with fixed ties. Those
values have circular distance two. At any point of original
absolute fit error <1/2, the two additional errors cost
at most 1/4 combined, so the decoder is correct. There
are at most 4 epsilon N exceptional points. This includes
exact cancellations and requires no bound on condition
numbers. Clipping large coefficients, or testing the
ordinary sign of the sum after reduction, would not work.

On original input x each path term is just a coordinate
of the **literal concatenation** U_p V_v; a nonconstant
Walsh term is a parity on U_p, obtained by CNOTs into one
selected support wire after U_p. A general direct word is
likewise concatenated to U_p. The constant term needs no
word. Thus each is read on a full affine injection by
[Q134](../component-probes.md) for poly(n,s) 2^o(n) gates.
After a common dyadic scaling, use [Q141](../prefix-laws.md)
Section 3 to reconstruct the signed integer sum, with O(n) bits
for an upper bound on the sum of absolute coefficients.
For each modulus, simply use the power with the specified
coefficient reduced modulo that modulus; do not make that
many literal copies. To make the decoder explicit, let K0
be the product of those coprime prime powers, greater than
twice the integer bound. The Q141 reconstruction value
H0 is congruent to the desired integer modulo K0, and
0<=H0<K0 times the sum of those prime powers. Try all j
from zero through that sum in parallel and keep the unique
H0-jK0 in the centered range. Its low log2(4Q) bits in
two's complement give the desired residue, **not** in
general the low bits of H0. Compare with 0 and 2Q for
the two semicircles. All constants have polynomial bit
length, the number of cases is polynomial in n, and
carry-save addition, balanced carry propagation, comparisons
and selection have Boolean depth O(log n). Thus reconstruction
and comparison cost only poly(n) overhead. The resulting bit
price is <=2^((1/2-2 eta)n+o(n)).

Once every bit in both orientations passes, scan the
true table for exceptions to the approximate forward and
inverse records separately. There are <=4n epsilon N
per direction. Use [Q140 Section 2](../return-path.md)
with Q32 chart parameter eta/2, b0=floor(eta n/32).
Its completion rule gives full affine injections with
<=2^((n+b0)/2+2) copies per test. Correct the parity of
record tests, removing each exceptional proposed record
and adding its correct version, **outside** the completion
loop. Each exceptional address occurred once whenever
its supplied chart bits matched. At pinned endpoint
queries use direct overrides. This is why the proposed
bits need not give a permutation or a common spelling.
The resulting label cost is at most

    2^((1-2 eta)n+b0/2+o(n)) + 2^((1-eta)n+o(n)).

The [Q32](../fixed-subcubes.md) sweep multiplies this by
at most 2^(5b0+o(n)) and adds N 2^(-b0/2+o(n)).
Both fit eventual common length 2^floor((1-eta/400)n)
with slack. Use that same Q142 length for the Section 2
signed exit, verify, pad by lengths two and five with public
maximum with s(n)+6 for n>=2, canonical finite startup,
n=0 empty and n=1 parity convention. All of Section 3
is deterministic table-only with bounded polynomial work,
so successful outputs agree identically even for known
unequal spellings and repeated calls. If using the randomized
search separately, as in Q150 it needs negligible total
failure after bounded repetition. Padded-source fallback
is exact on every tape but has no comparison claim.

**First gap.** There is no proof that an unrestricted short
source forces (6) for the public feature families and cost
above, or enough integrated rebates in (3). In particular
a positive but expensive full-image fit gives no general
bound on the surviving scalar coefficient norm. Being able
to take a different genuine split as a witness on every
bit does not give a public search for such splits.

## 4. Small exact checks

Base 146675c with the experiment delta, standard library
Python 3.14.4, no randomness. Q150 draft SHA-256
f1413279f8f4306c7336044c8ac5b54382eb5d6c1a34d769d488c4c96c17f65d.

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_branch_layer.py

[Script](check_branch_layer.py), [raw counts](branch-layer-results.json).
On two wires with five letters including blank use two
prefix slots, one or two suffix slots, and all 24 targets
(also checking layers with no witness requirement). Compare
direct squared residual projections with (1), solving the
dual separately by orthogonalizing the image columns. At
31 compatible suffix targets four choices of B gave 124
checks of (4); 17 were incompatible. Across 48 layers there
were 300 occurrences of a positive real child capacity
without an actual matching suffix, counting prefix and
target multiplicities. Both sign coordinates on compatible
targets were reconstructed by the dual. This is the
unfloored quantity, not Q150's integer child capacity.
On 1,504 three-term signs with errors up to 23/48 and
coefficients involving powers through 2^800, reduction
then rounding with Q=32 decoded correctly. The tests do
not implement all contractions, the larger search, or
the literal compiler, and do not establish coverage.
