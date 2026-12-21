# Biased motions in different diagrams: a common dual and a gain test

21 December 2026 on 146675c with the direct drafts.
[Q170](../biased-tangent.md), [history-rewrite closure](
history-rewrite.md), [separate phase sweep](phase-sweep.md),
[contract](../plan.md). **Unconditional polynomial motion
search and new quantitative sufficient condition. No uniform
lower bound proved.** This addresses the case where a single
diagram has no certified improving direction.

The change is to **cancel derivatives across alternatives**.
One does not evaluate the sum or product of their programs
as the next amplitude. Only a single selected diagram is
stored. Even the constant coefficients can be different
functions on failed words. This is relevant when enough
directions are available across different choices of storage
but not enough fit together.

## 1. Mixed witness rule

Keep the positive-price Q170 search: T=max(1,s(n)) slots of
positive n-bit NOT/CNOT/Toffoli and blanks, distinct wires,
rightmost gate first, N=2^n, arbitrary fixed polynomial s.
Use the common permutation table P, never the spelling.
Write A for the current amplitude, M=||A||^2>0 over all
words in counting measure, z(w) for the normalized signed
price and theta=2/K of Q170 Section 2. A genuine w has
Q_w=P and z(w)=1. First use the actual word exit (R4).

Take m a polynomial power of two in N,s (i.e. a power of
two of polynomial size), and m polynomial motions
Y_j(t) of degree <=d, each evaluated at width <=D.
It is sufficient that at every genuine w

    Y_j(0,w)=A(w) for every j,        sum_j Y'_j(0,w)=0.       (M1)

Choose j uniformly, independently draw t on the unit
circle with angular density 1-2 lambda cos(phi) against
uniform, 0<lambda<=1/(4md), and use just Y_j(t).
For any floor f>0 the average of log max(f,|Y_j(t,w)|)
is >=log max(f,|A(w)|) on every genuine w.

If |A(w)|<=f this is immediate. Otherwise the proof-only
polynomial

    p(t)=product_j Y_j(t,w)

has degree <=md and p'(0)=0 by (M1). Apply Q170
Section 1 with floor f^m. The sum of the individual
clipped logs dominates the clipped log of the product.
Divide by m. The same proof allows order k provided
the sum of the order-k log coefficients vanishes.
In particular there is no need to test (170.1) on
each alternative separately. The **mass** bound is
the arithmetic average of the individual (170.4)
values, with no cross terms between different charts.
All m proposals must be fixed before the choice.

One can also use nonuniform probabilities p_j with
lambda<=min_j p_j/(4d) on the support. In (M1)
use the weighted derivative sum. In the proof of
(170.3), if any root has modulus <=1/2 its constant
term contributes at least min p_j times log 2,
while all oscillations cost at most lambda d.
Otherwise the same rootwise bound after subtracting
the weighted first log coefficient applies. Uniform
dyadic selection is sufficient below.

## 2. Exact joint optimization for linear motions

Let F be a polynomial-dimensional space of functions
on whole words with computable rational complex Gram
matrix, containing A. Let I subset F vanish on all
genuine histories. Use e.g. the conservation and
product rules of history rewrite Section 6, including
A(1-z) and A z in the respective spaces. Each proposed
storage chart S_j subset F is linear: its elements are
realizable by changing one matrix in a fixed product,
or by mixing fixed parallel banks within the width
budget. Then any linear pencil in S_j can be evaluated
with that same width. Use the same chronological order
for inner products between charts. Different blockings
can be temporarily expanded as in history rewrite.
Do not presume a Gram contraction for unrelated trees.

For j=1,...,m let

    c_j = min { ||B||^2 : B in S_j, A-B in I }.

Drop infeasible alternatives, and pad a nonempty menu
to a power of two by repetitions. This can change the
weights; use the actual padded list. Let B_j minimize
the corresponding problem. If A is in each S_j then
c_j<=M. Fresh charts not containing A are also allowed.
Take linear motions Y_j(t)=B_j+t G_j with G_j in S_j
and sum G_j in I. They satisfy (M1). Use lambda=1/(4m).

**Exact optimum of the average mass:**

    H_min = (1-lambda^2) mean_j c_j + lambda^2 Cmix,

    Cmix = min mean_j ||U_j||^2
           over U_j in S_j, A-mean_j U_j in I.                (M2)

Indeed the objective for a linear pencil is

    (1-lambda^2)||B_j||^2 + ||G_j-lambda B_j||^2.

Putting G_j=lambda(B_j-U_j) decouples the two
minimizations exactly. In particular U_j need **not**
represent A individually on the genuine set. The
minimizers, the predicates for a proposed gamma and
the motions all follow by one constrained Gram solve
per minimization, even with dependent columns. There
is no line search and no unbounded analytic curve.
Taking U_j=B_j gives Cmix<=mean c_j. For c_j<=M a
sufficient gain is

    Cmix <= (1-rho) M     ==>    gamma=lambda^2 rho.          (M3)

Here rho may be inverse polynomial. This is a joint
linear test, distinct from checking the individual
chart prices and keeping the best one.

### A single dual certificate

Let E be the annihilator of I in F's algebraic dual.
Use complex linear functionals and denote by ||q||_S
the dual of the counting norm restricted to S.
Then

    Cmix = sup_(q in E) |q(A)|^2 / mean_j ||q||_(S_j)^2.      (M4)

Omit 0/0. For the upper bound on the ratio, use
q(A)=mean q(U_j) and Cauchy-Schwarz. For equality
the minimum-norm tuple in (M2) is orthogonal to the
kernel of the averaging map to F/I. Thus the
functional V -> mean <U_j,V_j> factors through that
map, and its extension to F/I supplies q with
q(A)=Cmix and ||q||_(S_j)=||U_j|| by testing one
component at a time. This proves equality and
constructs the maximizing q by linear equations
if Cmix>0. The zero case is immediate.

In particular if every S_j contains A and Cmix>
(1-rho)M, normalize to q(A)=M. Let h_j represent
the restriction of q to S_j in the counting inner
product. Then

    mean_j ||h_j-A||^2 = M^2/Cmix-M < rho M/(1-rho),
    ||q||_F > sqrt(M)/theta.                                (M5)

The second bound uses q(A)=q(A z) and the failed
(R4). The **same** q looks like the ordinary small
amplitude on every chart up to the displayed total
error, yet has a much larger global norm. Separate
failed (R13) tests allowed a different q per chart.
At unclipped conservation closure the q here must
simultaneously have all the record flows as well.
The moment and closure constraints concern the
original words, not just the slots where each
alternative happens to be adjustable.

**How to add charts.** Compute the above q and
its restrictions to candidate banks by Gram solves.
For example try a one-site variable tensor at every
time, with different available forward and backward
trajectory channels, separately augmented within D.
Add one with largest ||q||_(S_new)^2, resolving (M2)
on the enlarged menu. Only include a new bank after
checking the true layout cap; a direct sum over
the entire menu is not charged to any one chart.
Alternative precise selection: test (M2) on every
one-bank augmentation and keep the best Cmix. For
selection with fixed denominator one may begin with
copies of the original chart and replace one copy
at a time. When the added spaces contain that
original chart, this last change cannot increase
Cmix by (M4). A new maximizing q can appear after
each change, so the first rule need not resolve all
the failures of (M5).

## 3. Sufficient gain without a small representative

Suppose A belongs to every proposed S_j. Use B_j=A
and try G_j=r D_j with sum D_j in I. The exact best
gain on the real line through any tuple with
F0=sum D_j is

    (M-H)/M = lambda^2 (Re <A,F0>)^2
                  / (m M sum_j ||D_j||^2),                   (M6)

at r=lambda Re <A,F0>/sum_j ||D_j||^2 when the
denominator is nonzero. Taking the best tuple is
itself a projection in the direct sum of the **function
norms**, not in a norm of tensor coefficients. Use
the kernel of sum D_j modulo I and project the tuple
(A,...,A) onto it. Alternatively use (M2). Neither
method requires any fixed conditioning of the
chosen site tensors.

In particular it suffices to realize a correction F0
vanishing on genuine histories with

    Re <A,F0> >= b M,     sum_j ||D_j|| <= R sqrt(M)           (M7)

for inverse-polynomial b and polynomial R. The guaranteed
gamma is lambda^2 b^2/(m R^2). This allows polynomially
large total component norms, not just an error smaller
than the desired slope. Two explicit targets at any
miss of (R4) are:

* F0=A(1-z), b=1-theta by Cauchy-Schwarz.
* F0=A times the indicator that one record x misses,
  b>=3 mu/4 for a suitable x by (R1). Try all x.

For either, the minimum sum of **squared** component
norms with sum fixed to F0 is a linear least-squares
test. It suffices that a polynomial-price decomposition
exist in the tried spaces; no such decomposition is
needed as input. For general F0 the full projection
may use cancellation between history equations not
visible on individual records. This is a different
obligation from bounding ranks at each cut of
F0. A single rank obstruction at a saturated bond
does not rule out (M7).

**Separation check.** On two four-letter sites take
the protected set to be the four equal pairs and
A=1, M=16. Let h_1 test equality in the first two
letters and h_2 equality in the last two. Use
S_j=span(1,h_j), I=span(1-h_1-h_2). Each S_j has
a width-three parallel layout: the constant and
two singleton equality terms. Keeping the genuine
values in one chart forces the constant function,
and S_j intersect I=0. At this common A the usual
minimal rank-one product's simultaneous first
derivatives are also of zero gain: a(x)+b(y)
vanishing at x=y has sum zero over all pairs.
Yet U_j=2 h_j is feasible in (M2), of mean squared
norm 8. With m=2 and lambda=1/8 this guarantees
gamma>=1/128. The mean (h_1+h_2) is the identity
matrix of rank four, too large for the chosen width.
This tests the two optimizations, not all possible
charts or an endpoint family.

## 4. General simultaneous motions and changing bases

One can use the same common cancellation for **all**
site variations as in Q170. Take polynomially many
base diagrams B_j of width <=D with B_j-A in I.
They need not share gauges, groupings, pivot cuts
or dormant channels. Assume mean ||B_j||^2<=M;
if a substantially cheaper B_j is present, just
use the deterministic update first. For simplicity
omit zero bases (a certified zero already gives a
zero move in the quotient). Use Q170's prefix
normalization on each, retaining any explicitly
bounded dormant channels only if the unchanged-run
norm bound <=2 has been checked on them. This is
a Gram contraction over each run and a positive
semidefinite test. In the normalization the final
outside scalar is in [||B_j||,2||B_j||); the
normalized whole product has norm <=1. Treat a
blocked product as a product of length <=T.

Let G_j(D_j) be its unscaled first derivative as
in Q170 Section 3. On the direct sum of all site
coordinates project the gradient of

    mean_j Re <B_j,G_j(D_j)> / M

onto the linear space sum_j G_j(D_j) in I, using
the **sum** of squared Euclidean site norms for
the gradient. Thus every block has norm <=1 on
the unit ball. As in Q170 a projected norm >=2 beta
supplies by dyadic rescaling a joint slope >=beta,
0<beta<=1. If all the charts are copies of one
same normalized product this sum has no new
first-order span. The point is to include genuinely
different representations.

Take lambda=1/(4mT), x=lambda beta/(128T),
r=x/(2T), move all sites of the selected chart by
r t D_j, and take gamma=lambda beta r. To check,
its k-th coefficient for k>=1 has norm at most
4 ||B_j|| x^k: a fixed set of k insertions uses
at most k+1 unchanged runs, then sum over <=T^k
choices. The diagonal price beyond the constant
is <=(64/3)||B_j||^2 x^2; the absolute cross price
above the first-order term is <=(128/3) lambda
||B_j||^2 x^3. Their sum averages to <=32 M x^2.
This is <=lambda beta r M, while the first-order
price saves >=2 lambda beta r M. Apply Section 1.
These rates retain polynomial dependence on m,T
and 1/beta. The more favorable (M6) applies to
linear changes without any higher terms.

One way to find **new bases**: at each cut solve
the fresh representation problem (R13), retaining
also ties. A large family can consist entirely of
equal-cost changes. Include invertible gauges,
exact trial refits of Q169 passing all ranks,
and any other trial of the stated width whose
difference from A is certified. Ties need not
improve individually. Use independent subsets
of each tangent space via the joint Gram solve;
no common high-width representation is stored.

## 5. Using a folded correction at polynomial relative price

There is a useful stronger step when some independent
space remains at the bonds. Let F0 be an arbitrary
correction certified to vanish on the genuine words,
with b=Re <A,F0>/M>0. Form any of the one-sided folds
of [phase sweep](phase-sweep.md) on **F0 itself**.
Call the result V, with H=E||V||^2 from (F5).
Charge the direct sum of A's actually used dimensions
and V's new dimensions. Where this fits, take

    A' = A - r V,       r=Re <A,F0>/H.

No outer biased phase is necessary. For each fixed
genuine w apply the rightmost integration of (F4)
to A(w)-r V(w), carrying the untouched constant
through each integration. The eventual center is
A(w)-r F0(w)=A(w). Thus the clipped witness bound
holds. Orthogonality gives E V=F0, and H>0 since
b>0. The expected new mass is

    M - (Re <A,F0>)^2 / H.

In particular **H/M may be polynomially large**,
not necessarily below one. This can be used on
the single-record miss correction of Section 3,
with initial boundary zero on the right answer
and one otherwise in its backward automaton.
It is a permission for the steps where the sum
fits, not an assertion that unused dimensions
reappear after a move.

For joint cancellations one can also replace the
linear U_j or a whole uncompressed pencil by a
folded version **after** conditioning on the outer
biased phase. Require the one-sided support proof
for every phase and the evaluated width bound.
Integrating the inner phases gives at least the
clipped log of the uncompressed pencil; now use
(M1). For a fixed fold with only a variable site,
replace its storage norm in the price by the
quadratic form E_inner ||fold(.)||^2 from (F6).
For example, with folded B_j and U_j in the very
same linear layout, (M2) with that norm holds
unchanged; its quotient constraints concern the
**unfolded** functions. A zero direction of the
folded seminorm has zero unfolded function because
the mean is the unfolded function. Choose independent
image columns modulo zero directions. The first
stage price mean c_j in (M2) now pays for folding
the starting diagrams. It cannot be omitted merely
because the old A had small rank.

## 6. Finite version, checks and limit

Use the stopping rule of [phase sweep Section 7](
phase-sweep.md) with B=T ceil(log2 l) for l letters
including blank, J=ceil(128(B+1)/gamma), floor
2^(-16(B+1)) on squared entries, and the same
overflow and error bounds there. Choose the menu
index exactly with fair bits. Draw the biased phase
by the Q170 Section 4 bisection on

    t - lambda sin(2 pi t)/pi.

Its derivative is at least 1/2. With the polynomial
bit caps on the fixed candidate data the evaluated
matrix products, including any inner folds, have
polynomial log Lipschitz bounds on the unit disks
by telescoping. Thus the same absolute error r0
can be met for the whole selected trial with
bounded fair bits and rational interval arithmetic,
then a fresh gauge reset. For a common menu use
the maximum bound over it; guard constants and
intermediate matrices before the final reset.
All estimates condition on the past, **not**
on the selected index. In particular switching
charts does not require each chart's mass or
log expectation to satisfy the stopping tests.
With the expected price passing, the same stopped
mass and clipped-log argument gives probability
>1/2 of either a verified response or a failed
optimization per attempt eventually. No loss of
permutation correctness on bad tapes is allowed.

The Q170 calculation itself checks out: an inner
root with r^k<=1/2 pays log(2)/k versus at most
d lambda/k total loss. Otherwise the formal log
identity cancels all exterior terms and leaves
the stated sinh bound. The coefficient argument
uses the run bounds on unchanged consecutive
sites, not a product of T separate normalization
factors. In (170.7) its single-curve sup norm
bound should **not** be imported unchanged to
mixed curves: an individual choice can have up
to m times the mean price. The overflow version
above avoids needing that bound.

**First gap.** At saturated storage, (M5) can
still leave directions with small restrictions to
every tried chart, or (M7) can demand an expensive
decomposition. The gain for the simultaneous site
changes also has no proved uniform lower bound.
The motion searches apply to all promised tables
but do not yet imply general discovery. The
conditional same-wire transfer, exact padding
and fallback remain those of signed powers,
eventual length 2^floor((1-eta/400)n) at fixed
rational 0<eta<=1/32. A uniform inverse-polynomial
success probability would suffice by repetition
and table-only coupling for the full comparison
given equivalent spellings even at unequal lengths
and polynomially many fresh calls. No assumption
of such probability or any new premise is used.
