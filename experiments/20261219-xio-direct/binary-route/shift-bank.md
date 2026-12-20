# A predictor from proper faces of the actual question table

20 December 2026. [Checkpoint](shift-bank-checkpoint.md),
[Q119](../finite-questions.md), [December B](../plan.md).
**Unconditional construction with a coverage condition.** Not a proof
that all polynomial NCT spellings meet it. The bank below uses
Boolean derivatives, not a low-rank decomposition of a sign matrix.
It can cover tables with very little projection energy simultaneously
in every layout of a predeclared polynomial bank (Section 5).

## 1. One response directly from its table

Use the Q118-119 positive n-wire NOT/CNOT/Toffoli convention, rightmost
acts first, distinct wires, N=2^n, any fixed polynomial source bound.
For a fixed position and finite question take the known bit table f
on k=floor(n/2) variables, H=2^k. Fix an integer D>=1, rational
0<alpha<=1/(8D), and set

    p=floor(2 alpha k),    K=2^p,    w=k-Dp.

Work at sufficiently large n. Use any tried invertible affine chart
on u, written (z_1,...,z_D,v), with p bits per z and w bits in v.
The identity chart suffices for the first result; one can try any
poly(N) uniformly constructible family. For an anchor a=(a_1,...,a_D)
and S a subset of [D], let z[S] set the blocks indexed by S to
their anchor values, keeping the others as in z. Compute

    G_(a,z)(v) = XOR_{S subset [D]} f(z[S],v).                   (S1)

For each fixed a,z, predict this known w-bit-addressed table by
an inexpensive bit g_(a,z), chosen with the better polarity. Here
are three actual deterministic options. Try all and take best score.

* Try every binary affine function of v, at most 2^(w+1) choices.
* Try the polynomial of degree <=floor(beta w) agreeing with the
  table at all supports of size <=floor(beta w), for any fixed
  0<beta<1/2 with H_2(beta)<1-4 alpha. Evaluate coefficients by
  triangularity. This is exact whenever the degree test passes.
* Even a **rational** low-degree relation suffices on a subset.
  Solve for all pairs (A,B) of that degree with A(v) G_(a,z)(v)
  =B(v) for every v, over F2. At every v where some A(v)=1,
  the value is forced. Retain w+1 pairs covering these positions:
  a uniform binary combination of a basis covers half the remaining
  positions in expectation; fix coefficients greedily, then repeat.
  Use the first pair with A(v)=1 and output B(v), choosing a common
  default polarity maximizing agreement on the uncovered positions.
  Its signed score is at least the covered fraction.

For every a propose the following whole response, with choices
fixed by the table alone:

    g_(a,z)(v) XOR [ XOR_{nonempty S subset [D]} f(z[S],v) ].     (S2)

The bracket is supplied by **one subtable per nonempty S**, not
one lookup per z. Its cost by linear-price equality XORs is
poly(n) sum_{S nonempty} H/K^|S| <= poly(n) H/K. The first term
uses a gated XOR over K^D possible z. Each residual polynomial
has <=2^(w H_2(beta)) monomials; the first-pair selection above
adds only poly(n) copies via balanced Boolean tests. Therefore
the whole literal price including substitutions is at most

    poly(n) [ H/K + K^D 2^((1-4 alpha)w) ] <= 2^floor((1-alpha)k)

eventually, since w>=3k/4. The response is a conditional triple
in Q119's direct procedure option, via the Q109 whole-product
rules. Every affine variable, substituted constant and Boolean
test is charged; there is no clean register. Every candidate
search, comparison, and anchor trial uses bounded poly(N) work.

Its signed score is **exactly** the mean over z of the selected
residual scores because the nonempty terms cancel against (S1).
Thus even one anchor with adequate residual scores suffices.
Choice of the best response uses only its own question, never
the Q118 line, reference, or training weights.

## 2. A sufficient condition allowing dense, arbitrary errors

Suppose in a tried chart f has signed agreement >=tau>0 with

    [ XOR_j h_j(z without block j,v) ] XOR c(z) XOR M(z) dot v.   (S3)

Every function h_j,c,M here is completely arbitrary and **not
given**. In particular there need not be common choice labels,
subcircuits or degree bounds on these functions. The score of the
bank is at least tau^(2^D). For exact agreement the last two terms
can instead be an arbitrary function of z selecting a degree
<=floor(beta w) polynomial of v, giving score one.

Indeed the cube sum of every omitted-block term is zero by pairing
corners. The remaining model has an affine cube sum for each a,z,
included in the search. Write e(z,v) in {+1,-1} for the sign of
agreement with the model. Averaged over a,z,v, the score from
these particular affine choices is

    E product_{S subset [D]} e(z[S],v) >= (E e)^(2^D).            (S4)

To see this introduce one independent copied block at a time.
Condition on all other blocks, their copies already introduced,
and v. The two products for the old and copied block are then
identically distributed and independent, so each new expectation
dominates the square of the old one. This uses no noise law.
The optimized per-z predictions and best anchor can only improve
the score. The exact degree version follows by interpolation at
each a,z rather than by a noisy polynomial computation.

A sufficient **circuit witness** for (S3) is a final XOR of any
number of arbitrary Boolean subcircuits, each missing at least
one whole block of its inputs, plus an arbitrary z-dependent
affine action on v. Sharing and internal depth are immaterial.
One can check missing blocks just on the final signals' input
dependencies, grouping the signals in the proof by a missed block.
For an NCT target wire, its initial value and the controls or
control products added by the successive updates are precisely
such XOR summands if their dependencies meet this test. No such
signal description is sought in constructing the response.

**Q119 application.** Fix C>=1, tau=(n+1)^(-C). If at every
position at least a tau fraction of its own questions satisfy
(S3) at this tau, use Q119 at c=C(1+2^D)+1 and the alpha above.
Expected score is >=tau^(1+2^D)>=(n+1)^(-c), with the parameters
of those very questions. Equivalently just verify the actual
average with this bank and any others. Q119 Sections 1-2 give
exact same-wire synthesis of identical words on all passing
endpoints, eventual length 2^floor((1-alpha/10^6)n), including
verification and finite exceptions there. This is a condition
on the *graph questions*, not a claim that the original output
wire condition by itself passes every question.

## 3. No known layout needed for a cube statistic

There is a small explicit choice of chart bank capturing ordinary
random shifts instead of axis-aligned ones. Write

    C_D(f) = E_{x,t_1,...,t_D} (-1)^(
                   XOR_{S subset [D]} f(x + sum_{j in S} t_j))

for independent uniform k-bit vectors. It is enough here to set
the correction in (S2) to zero. The best chart and anchor get
score >=C_D(f)-O_D(2^(-p)+2^(Dp-k)). This is also a finite
check (time H^O(D)). In particular if a fraction eta of the
(D-1)-tuples of directions give an absolute uniform bias >=tau
for their iterated difference, then C_D(f)>=eta tau^2:
averaging over x and the last shift squares that bias.

Identify k-bit vectors with a binary field of size H, using
Q115's deterministic choice. Fix a p-dimensional binary subspace
with ordered basis, and enumerate D independent nonzero scalar
multipliers to embed this basis D times. Keep all embeddings in
direct sum, completing to a basis with fixed ties and using the
associated coordinates. For any nonzero tuple of coefficients,
the probability of a dependency before conditioning is <=1/(H-1)
by fixing all multipliers except one with nonzero coefficient.
Thus rejection has probability <=2^(Dp)/(H-1).

For fixed x and any retained chart, independent uniform anchors
make the D shifts independent uniform elements of the respective
subspaces. Equivalently draw a fresh p-bit coefficient in each
embedding. Before conditioning, apart from probability <=D/K
of some zero coefficient the shifts are independent uniform
nonzero field elements. Conditioning on retention and replacing
nonzero shifts by unrestricted ones changes the expected sign by
at most twice the sum of the rejection, zero-coefficient and
D/H probabilities. The best retained choices do at least as well
as this average. There are only H^D multiplier tuples. This
argument does not assume independent shifts for every x at once.

## 4. A sparse-direction alternative

There can be as few as K useful individual shifts out of H.
Suppose on K distinct t we have table-constructed predictors g_t
of f(x)+f(x+t) with signed agreement >=tau and literal bit prices
<=H^(1-4 alpha) under the needed substitutions. One can try the
same three constructions from Section 1 on k bits and scan all
t. No promise on the arrangement of the useful t is necessary.

Hash the K chosen shifts to p bits by a binary linear map L.
The expected number of colliding unordered pairs for uniform L
is <K/2. Fix its rows greedily halving the surviving pair count.
The number of occupied labels is >K/2, so L has full row rank.
Keep one shift t_j per occupied label j. Try every offset a of
p bits. At x take j=Lx+a; if occupied output

    g_(t_j)(x) + f(x+t_j).

All the latter lookups concern a **single fiber** Lx'=a.
Complete L to coordinates (L,B). The address there is Bx+B t_j.
It is important not to substitute the K-entry choice into each
of the H/K equality indicators. The following treats even an
arbitrary nonlinear choice of representatives.

For each x, averaging a selects each occupied j with probability
1/K. On empty labels use either shared constant and take the
better of the two trials. Thus the average signed agreement with
f is >=tau/2. The correction calls cost poly(n) K H^(1-4 alpha).

On the full n-bit input (x,unused) first apply the affine change
to (j,Bx), then the shear adding B t_j to the second register,
using zero offset at unused labels. Use mixed controls for each
of K labels. Toggle one unused suffix bit according to the H/K
entry table of f at the resulting B coordinate on the fixed fiber.
There is a spare wire for every controlled flip. The whole word
costs poly(n)(K+H/K). On Q118's affine injections of
(x,unused), read this final bit and XOR the original suffix bit,
then gate by occupancy. Thus no initialized bit is assumed.
Q108 at eta=alpha/8 costs at most poly(n) N^(alpha/8)(K+H/K)
including the whole-word probe. The suffix XOR uses an affine
literal. This price plus the correction calls fits H^(1-alpha),
since N^(alpha/8)<=O(1) H^(alpha/4) and alpha<=1/8.
The resulting response as a whole ignores the suffix; this
is a direct conditional-triple procedure as permitted in Q119.

## 5. High rank and what the source promise buys

The following separation is **for scalar response tables**.
It is not a claim about their frequency in the questions of
one P. For any fixed bank of <=H^A balanced layouts chosen
independently of f, and any fixed alpha as above, some f have
all three properties:

1. A polynomial-size Boolean circuit (also realizable on the
   given n wires by toggling a suffix bit by f and XORing off
   its old value).
2. Exact prediction by Section 1 without knowing that circuit.
3. In every bank layout, even transposed, every real orthogonal projection
   of rank <=H^(1/2-2 alpha) captures at most H^(1-alpha)
   squared Frobenius energy, below (119.1) for any inverse
   polynomial tau eventually.

To prove it take any fixed omitted-block sum as in (S3) admitting
a polynomial-size reversible toggle on these wires (zero suffices)
and XOR a uniform binary polynomial of degree at most
2t-1 on the k row bits, where t is a fixed integer with
alpha t>A+2. The signs on any <=2t distinct rows of the truth
table are independent and unbiased: isolate each point in that
set by a product of distinguishing literals, one per other point.
The fixed summand leaves this law unchanged. The new polynomial
has polynomially many monomials, and each restricted residual
in (S1) has degree <=2t-1. Thus interpolation in Section 1 works.
Each new monomial is a controlled flip of constant control count
with spare wires available.

In any fixed layout let Y be the matrix of signs and F=Y Y^T.
The expansion of trace(F^t) counts signed closed walks of length
2t on the complete bipartite graph. A nonzero expectation requires
each edge visited an even number of times, by the independence
just proved. At most t distinct edges and hence at most t+1
vertices occur. There are O_t(1) equality patterns on walk
positions, each with <=(2 sqrt(H))^(t+1) labelings. Consequently

    E trace(F^t) <= O_t(H^((t+1)/2)).

The probability of a largest eigenvalue greater than H^(.5+alpha)
is at most O_t(H^(.5-alpha t)) by the trace bound. Sum over
the layouts; the total is <1 eventually. At any remaining choice
the Frobenius energy of Pi Y is bounded by the rank of Pi times
this largest eigenvalue. This proves all three assertions.

There is also a deterministic construction of an example for
an enumerable fixed bank if desired: minimize the expected sum
of traces by fixing polynomial coefficients in order. Each walk
product is the sign of a linear form plus a fixed bit; its
conditional expectation is zero or a known sign. Enumerating
all walks takes H^O(t) work. The original expected sum is below
H^((.5+alpha)t) eventually, so that threshold works for all
the layouts simultaneously. No sampling or spectral approximation
is needed by the predictor. This does not exclude adapting layouts
to the particular table.

**Remaining issue.** A short spelling of P gives a small circuit
for one record's contribution before the row sum. Applying the
missing-input-block argument to that circuit alone does not
give (S3) for its parity on u. In fact the indicator assigning
an individual record to u tests *every* row bit. What must be
controlled is the mixed difference of the aggregate, or agreement
with a cheap function of its residual variables. The tests above
supply actual predictors for such questions, including some
where high rank is intrinsic to all the tried fixed layouts,
but I do not have a proof of adequate average coverage for every
polynomial NCT source.
