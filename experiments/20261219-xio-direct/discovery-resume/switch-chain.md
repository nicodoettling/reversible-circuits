# Switch prefix representations without a permanent routing bank

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](switch-chain-checkpoint.md), [history
rewrite](history-rewrite.md), [Q169](../history-frames.md),
[Q171](../mixed-tangent.md), [Q175](../log-price.md).
**Unconditional deterministic search and optimization.
No guarantee that the available charts always give gain.**
This is not a log tilt. A switch may change the values,
zeros and intermediate spaces of the head everywhere
except on the genuine words. Width need not increase at
any cut, even between two different representations.

## 1. Objects that can be switched

Use the positive-price round of [signed powers](signed-powers.md)
for the [December B](../plan.md) model: N=2^n, any fixed
polynomial bound s, positive distinct-wire n-bit NCT
with internal blanks, rightmost gate first in function
notation. Group the max(1,s(n)) chronological slots into
l consecutive sites with polynomial alphabets. Take A
of counting mass M>1/4 at a non-exit of Q175, stored at
width D=poly(N,s). P is the supplied permutation, w a
word and Q_w its endpoint. The signed exit and thresholds
are unchanged. Everything below is planned from public
data. Products of programs for **planning** can be wider
than D by fixed polynomial factors.

Let I be a polynomial-dimensional rational complex linear
space of functions zero on every genuine word Q_w=P,
e.g. the certified identities of history rewrite. All
functions used here have explicit polynomial matrix
products in the same order. Only membership as functions
on all words is used. There is no assumption that I is
the whole vanishing ideal or is closed under multiplication.

At each layer t choose a polynomial list of charts. One
chart is a row of functions

    h_v(w)=(h_v1,...,h_vd),   1<=d=d_v<=D.

These are **claims about a prefix on genuine words**,
not the stored prefix and not necessarily functions
of the first t letters. Use just 1 at layer 0 and A
at layer l. Discard dependent columns modulo I in an
interior chart; if this leaves no columns drop that
chart. Handle A in I by the exact replacement zero,
with the usual low stop. A constant 1 in I is
impossible under the promise. Test the original chain
also without removing any columns if desired, but the
positive-definite argument below uses independent
columns at the targets of the transitions. Deleting
columns modulo I can invalidate outgoing arcs since
I need not be an ideal. Test all arcs **after**
deletion. Section 4 can retain the original list.

An arc u->v from t-1 to t is feasible when there
exist matrices B(a) of dimensions d_u by d_v for the
letters a at site t with

    h_u(w) B(w_t) - h_v(w) in I columnwise.                    (S1)

Stack the B(a) vertically to obtain B. By forming the
joint Gram of the functions h_uj [w_t=a], h_vj and
the basis of I and using its kernel, (S1) is exactly

    C B = F                                                     (S2)

in quotient coordinates, with the **same** C for
all columns. Test range inclusion to generate arcs.
Take independent equations by row reduction, so C
has full row rank; F has full column rank on a
feasible arc because the h_vj are independent modulo I.
All this is ordinary rational linear algebra. One
can also take larger certified spaces separately per
arc, provided the indicated independence holds there.

For **any** complete path and any feasible matrices
return

    X(w) = B_1(w_1) ... B_l(w_l).                              (S3)

On a genuine word the partial products equal the
selected h_v(w) exactly by induction. Hence X=A
there. On other words the equalities need not hold
at even one layer. In particular one must **not**
price X by the norm of the last claimed h_v=A.
The output uses just d_v physical coordinates at
that cut. It contains neither a chart index nor
any automaton for the proof of (S1).

## 2. Optimal transfers for an entire prescribed path

Let G be the actual prefix Gram on one layer: sum
of row-adjoint times row over every assignment of
the prefix. Start with G=[1]. For stacked B the
following Gram is

    B* W B,       W=Id_(alphabet) tensor G.

For G positive definite and an arc (S2), use

    B_G = W^(-1) C* (C W^(-1) C*)^(-1) F,
    T_e(G) = F* (C W^(-1) C*)^(-1) F.                          (S4)

These are rational when the data are rational.
Indeed C B_G=F and B_G* W Z=0 whenever C Z=0,
so any competing Gram is T_e(G)+Z* W Z, Z=B-B_G.
In particular there is one least Gram in positive
semidefinite order, **simultaneously for all output
directions**. It is positive definite since F has
full column rank. T_e is order preserving: increasing
G increases every candidate Gram and taking these
least elements preserves the inequality. It is also
homogeneous of degree one for positive scalars.

Inducting from [1], (S4) at every step gives a
Gram dominated by that of **every** feasible sequence
on the same path. The final scalar is thus the
global minimum of ||X||^2 for this sequence of charts,
not just a stationary point. The proof does not fit
one site of a fixed old program at a time; even
multiple adjacent switches can be needed to realize
the first saving.

### Polynomial precision without a bit-growth assumption

A chain of exact inversions need not be used. Choose
0<xi<=1/4 inverse polynomial. From the finite arc
list obtain polynomial integer p>=1 such that

    2^(-p) I <= T_e(I) <= 2^p I

on every feasible arc, using traces of T_e(I) and
its inverse, for example. All input sizes are capped;
Grams of explicit matrix products use polynomial bit
length by common denominators per site, and minors
bound a single solve. Along *any* path of length t the
optimal G_t has eigenvalues in [2^(-pt),2^(pt)] by
monotonicity and homogeneity.

Propagate an upper bound U, initially [1]. Store the
exact feasible B_U from (S4). For the next U round
T_e(U) **up in matrix order** to within

    0 <= U_new - T_e(U) <= a 2^(-p l) I,
    a=xi/(4 l).

Round conjugate pairs consistently on a dyadic mesh
of step h<=a 2^(-pl)/(8D), then add 2D h I.
The norm of the rounding error is <=2D h by the
Frobenius bound. Since U dominates the ideal Gram,
this is an increase by at most a factor 1+a. The
actual Gram of the emitted prefix is <=U at every
step: use the **same** B_U in both quadratic forms.
The upper bound is at most (1+a)^t times the
optimal G_t by order and homogeneity. At the end
this is <=1+xi. The grid and magnitude bounds are
polynomial in bits. Each B_U is computed anew from
rounded data and fixed constraints, preserving
(S1) exactly. No inverse of the previous B_U enters
the next solve. This gives a polynomial-time relative
approximation with exact witness equality.

## 3. Exponentially many switch sequences

Supply at each interior vertex one or polynomially
many rational positive definite reference matrices
P_v of its dimension, treating different choices as
separate vertices. Keep [1] at both endpoints. For
each arc price the least number lambda_e such that

    T_e(P_u) <= lambda_e P_v.                                 (S5)

It is positive. Use an upper rational approximation
within a factor 1+a: bound above and below by powers
of two using the same trace and inverse estimates
as before, and bisect by rational semidefinite tests.
Such tests can pivot on positive diagonal entries,
rejecting negative ones and checking that a zero
diagonal has zero row. Dimensions and precisions
are polynomial. Compute the least product of upper
prices by an ordinary layered minimum recursion and
keep predecessors. There is no real logarithm in
this comparison.

For the selected path use the **exact** B_(P_u)
from (S4) on each edge. If its incoming Gram is
<=c P_u, its outgoing Gram is <=c lambda_e P_v by
(S5). Therefore

    ||X||^2 <= (1+xi) min_paths product_e lambda_e.             (S6)

There is a single charge for the final mass, no
factor for the number of paths. One can try Section 2
on the selected path as well, measuring both actual
outputs. This is a sufficient test, not a way of
minimizing all path masses exactly. With reference
matrices equal to optimal incoming Grams of a
particular chain its exact bound on that chain
telescopes to the true optimum (use [1] at the end).
For a concrete menu include Id, actual old prefix
Grams at old vertices after dropping exact dependencies,
and rounded Grams reached on any polynomially many
proposed chains. The new recursion can splice portions
of different such proposals.

## 4. A combined solve and automatic extraction of new charts

There is a different way to exploit the list. It can
find charts not on the original graph. Do **not**
require a reference metric, full rank modulo I, or
even independence of the proposals in this section.

Keep all source-reachable vertices, using just the
common initial 1 and terminal A. At each internal
layer concatenate their entire rows into H_t, without
quotienting. Use the same linear system

    H_(t-1)(w) B_t(w_t) - H_t(w) in I columnwise.              (S7)

Here H_0=1,H_l=A. Allow polynomial temporary dimensions.
One can add vertices larger than D to this calculation.
They must have feasible incoming edges. Do not select
such a vertex for permanent use by Section 3.

Each old path has a literal extension to (S7) with
**identical scalar output on every word**. For the
columns of each vertex use just one predecessor's
rows and its feasible matrices, zero elsewhere.
At the vertices of the chosen path always use its
predecessor and matrices. The other columns cannot
affect the terminal output, by induction backwards.
No inference that a product of an identity in I by
another letter remains in I is needed. This is one
reason to keep even redundant chart coordinates.

### A regularized least-Gram recursion

In (S2) keep full row rank for C but allow arbitrary
F. At G positive definite, (S4) is still the least
Gram, now only semidefinite. With no equations take
B_G=0. Fix a comparator bound R=2^p>=2 on the squared
operator norm of each stacked transition of a competitor
in (S7). For any polynomial-bit 0<zeta<1 the following
gives squared mass at most

    inf_(bounded competitors X) ||X||^2 + zeta.               (S8)

Start U_0=[1]. At each step take the exact B_U from
(S4) and round T_e(U) to a positive definite U_new
with

    0 < U_new - T_e(U) <= tau I,
    tau=zeta/(2 l R^l).

Use the upper mesh construction of Section 2 with
a 2^(-pl) replaced by tau and D by the largest
temporary dimension. For a fixed competitor let
G_t be its prefix Gram. Then

    actual emitted Gram <= U_t <= G_t + e_t I,
    e_0=0,  e_t=R e_(t-1)+tau.

Indeed plug the competitor's next transition into
the form with U_(t-1), then use minimality for this
positive definite weight. This does not require the
competitor's own Gram to be invertible. It proves
(S8). The upper bound ||U_t||<=R^t+1 from any
one such competitor and the fixed mesh give
polynomial bit lengths. Include a known feasible
extension in the choice of p, taking the Frobenius
norm squared to bound the operator norm squared.
Use any fixed polynomial-bit enlargement if desired.
This proof does not claim that all unconstrained
optima satisfy the chosen cap.

### A cheap temporary answer always exists

Include in this solve the old prefix rows of A.
Also include a second path formed by all prefix
rows of the product computing A z, with z the
normalized signed price of (R4), using the same
grouping. These are functions on the original
letters. At the final step use the column computing
A z, with target A. The needed terminal identity
A(z-1) is in I by explicit terminal record
differences. Earlier steps along both paths are
exact on every word. Include the two extensions
in the bound R. At a missed (R4), the combined
solution therefore has

    ||X||^2 < theta^2 M + zeta,                                (S9)

where theta=2/2^floor((1-3 eta)n/2) for the fixed
0<eta<=1/32 of signed powers. This uses the
polynomial price circuit only in planning. The
solution need not be A z. One can try (R4) on it
**immediately**, even if it is too wide to retain.

Other useful input rows are prefix coordinates
multiplied by public record states or by their
backwards readings from P(x). At a cut the latter
equal the former on genuine words. For the forward
version take a tensor product with the deterministic
transition. For any proposed substitutions on
either side of a transition include the differences
of forward and backward features times the affected
prefix coordinates and letter indicators in I.
They are explicit vanishing functions. Alternatively
use any polynomial list of public projections to
fewer columns and require (S1) for admission.
Projected columns are **not** automatically
intertwiners.

### Which directions need to be retained?

For the solution matrices B_t compute a basis V_t
of the span of actual columns obtained by all
suffixes after t, recursively backwards. Start with
V_l=[1]. Take as columns of V_(t-1) a maximal
independent subset of

    B_t(a) V_t,     over all a.

Use V_0=[1] when X is not identically zero. If
the output is identically zero take the zero
program directly. Express

    B_t(a) V_t = V_(t-1) D_t(a).

The new intermediate claims are H_t V_t, with
the same boundary claims. They satisfy (S1):
multiply (S7) by the **constant** matrix V_t.
The new product of D_t is exactly X, including
on false words. The basis columns can be selected
from actual suffixes, so the bit lengths are bounded
by ordinary products of polynomially many rational
matrices before any solve. There is no need to store
a list of suffixes of exponential length.

If these column counts are <=D, this is a permanent
solution of the prescribed width. They need not be
the minimal ranks: for storage of X alone, quotient
further by the nullspace of its actual prefix rows
at each cut, i.e. drop dependent columns of the
matrix of prefix evaluations using their Gram.
Explicitly, express a full prefix row as its
selected coordinates times a constant matrix K_t.
Use at site t the previous K_(t-1) times D_t(a)
restricted to the selected next coordinates.
Induction preserves every actual prefix, giving
the exact ranks of X. These final reductions need
not preserve the intermediate claims modulo I.
They do preserve the literal output, which suffices.

A concrete test for (S9) is zeta=1/64, theta<=1/4,
M>1/4: then ||X||^2<M/8. If its ranks fit, the
gain is permanent. If not, try the individually
narrow H_t V_t as additional vertices in (S1),
also taking lists of <=D columns from the wider
ones with **fresh feasibility tests**. Or price
a further Q172 projection of X; this last option
has its own costs. Merely dropping columns of V_t
because they have small numerical weight is not
a proof of witness preservation.

## 5. Narrowing by refitting, with an additive cost

The solution of (S7) need **not** have small ranks.
One can still use its computed Grams to price a
different product. This is a backward algorithm with
a budget for the **sum**, not the product, of the
costs of narrowing the representation. It can change
every cut of (S9) without making any approximate
equality on a genuine history.

Use the rounded upper matrices U_t from Section 4,
the minimizing transfers B_t at those upper matrices,
and write

    W_t=Id tensor U_(t-1),
    U_t=B_t* W_t B_t + Delta_t,    Delta_t >= 0.

Start V_l=[1], K_l=[1]. At step t the intended row
is H_t V_t with <=D coordinates. K_t is the sum of
suffix column times its adjoint for the already
chosen right-hand transfers from t to the end.
Choose stacked X_t with

    C_t X_t = F_t V_t,     X_t(a)=V_(t-1) D_t(a),              (S10)

where V_(t-1) has <=D independent columns, V_0=[1],
and C_t,F_t are the matrices of (S7). Update

    K_(t-1) = sum_a D_t(a) K_t D_t(a)*.

Charge the nonnegative quantity

    e_t = tr K_t (X_t-B_t V_t)* W_t (X_t-B_t V_t).             (S11)

If completed, retain **only** the D_t. They satisfy
(S1) for the new claims and

    ||product_t D_t||^2 <= U_l + sum_t e_t.                    (S12)

In fact set P_t=tr K_t V_t* U_t V_t. Then

    P_(t-1)=P_t + e_t - tr K_t V_t* Delta_t V_t.

This follows by substituting the K recursion, using
X_t(a)=V_(t-1) D_t(a) and the orthogonality in (S4)
since X_t-B_t V_t belongs columnwise to ker C_t.
The first potential P_l is U_l; the last P_0 is
the actual scalar mass. This proves (S12) even
when the subspace choices depend on **all** earlier
backward decisions. The proof of (S8) bounds U_l
itself, so in the numeric example above U_l<M/8.
Even sum e_t<=M/2 leaves a new mass below 5 M/8.

**Fitting a proposed predecessor space.** For any
full column rank V=V_(t-1) put J=Id tensor V.
Check the feasibility of C_t J D=F_t V_t.
If feasible, minimize the Gram using (S4) with
weight J* W_t J and independent equation rows,
allowing target dependencies. This minimizes (S11)
for that space even with the actual K_t. Try old
vertex coordinate spaces, candidate spans generated
below, and their subspaces or extensions up to D.
Keep the least charge among the feasible choices
in the prescribed menu. At t=1 nothing needs to be
narrowed. A failed stage or a bit-cap stop does not
give a motion. The combination of earlier choices
may cause a later failure. Never infer all steps
are feasible from one successful fit.

### A generated space and an explicit loss estimate

Here is a polynomial choice of V that does not
enumerate physical row subsets. Suppress t, write
Z=B_t V_t, W=W_t, K=K_t, U=U_(t-1), C=C_t.
Let Pi project onto the column space of V in
the U inner product and P=Id tensor Pi. The
energy omitted before enforcing the equations is

    d(V)=tr K Z* W (I-P) Z.

Let L=(C W^(-1) C*)^(-1/2) C W^(-1/2), and
P0=W^(1/2) P W^(-1/2), an orthogonal projector.
Then L L*=I. If (S10) is feasible and all
**positive** eigenvalues of L P0 L* are >=alpha>0,
the fit above has

    e_t <= d(V)/alpha.                                         (S13)

To prove this put R=L W^(1/2) Z. The unrestricted
least-norm array W^(1/2) Z equals L* R. Feasibility
means R is supported on the image of L P0 L*.
The least-norm array in the restricted space is
P0 L* (L P0 L*)^+ R, using the inverse on that
image. On an eigenspace lambda>0 the extra squared
cost in the K form is (1/lambda-1) times the
squared norm of the corresponding rows of R K^(1/2).
The omitted energy is 1-lambda times the same
weight. Sum, proving (S13). If there are no
equations the unrestricted Z is zero. No square
root or numerical inverse on an unknown support
is needed by the algorithm: use (S10)-(S11).

For specificity one can get

    d(V) <= (D+1) sum_(i>D) lambda_i,                           (S14)

where the lambda_i in decreasing order are now
the eigenvalues of

    U^(1/2) [sum_a Z(a) K Z(a)*] U^(1/2).

Decompose K into a sum of positive rational
multiples of rational column outer products by
Hermitian elimination. This makes the middle
covariance a sum of weighted physical column
outer products x_i x_i*. In Euclidean coordinates
use y_i=U^(1/2) x_i times the square root of the
weight. Select D columns with probabilities
proportional to their squared D-dimensional
volume (Gram determinant), or take their full
span when its dimension is <=D. In physical
coordinates retain the corresponding x_i.

Here is a deterministic implementation and proof.
The sum of the r-column weights is the elementary
symmetric function E_r of the covariance eigenvalues:
expand det(I+z Y*Y) by principal minors, with
Y the matrix of y_i. The expected omitted energy
at r=D equals (D+1) E_(D+1)/E_D, because the
volume of a selected set times the squared
residual of one more column is the enlarged
squared volume. Also E_(D+1)<=E_D sum_(i>D) lambda_i
by tagging at least one tail index in every product.
To implement by conditional means choose a first
column of a volume-weighted set in uniform random
order. Conditional on it, the remaining r-1
columns have the same volume law on the projected
residuals. Try each first column of positive
completion weight, computing the conditional
mean by the same ratio with r-1; take one with
least conditional mean. Repeat. All projections
use the original U metric and the selected
physical columns. Weighted Gram principal minors
and their sums are rational: move square root
weights to one side by the determinant identity
det(I+AB)=det(I+BA), or use the characteristic
polynomial of the weighted residual covariance
times U. Polynomially many small determinant
evaluations and interpolation suffice. Recompute
from the original columns at each step. An empty
span when Z is zero may be enlarged by one
arbitrary coordinate without increasing d(V).

Thus (S13)-(S14) give a sufficient test in terms
of **suffix-weighted omitted energies and the
cost of restoring the linear equations**, not
exact rank of the full product. In particular
small omitted energy without feasibility is not
sufficient. Use fixed polynomial bit caps on the
successive proposals V_t,K_t and exact solves;
the guaranteed rule charges accepted quantities
only, with a refusal on excess. The separate
approximation guarantee (S8) does not depend on
these postprocessing caps.

## 6. A saturated example and the limit

Here is a test of the switching mechanism on an
abstract set of promised histories, not a claim
that this describes general endpoint tables.
Let l>=2, with one bit x_t per site, plus free
bits a,b in the first and last letters respectively.
Protect all words with even parity of the x_t.
Write

    L=(1,(-1)^a/2),  R=(1,(-1)^b/2)^tr,  A=L R.

The old program ignores all x_t and has exact rank
two across every cut since both endpoint families
span dimension two. Set D=2. Changing any one
proper block while fixing everything else cannot
alter A if all protected values are preserved:
choose an outside x_t to make parity even, without
changing either computation. Even a sum of such
variations vanishing on the protected words has
zero inner product with A. For each fixed a,b
the mean over even parity of each variation equals
its unconditional mean, since it ignores at least
one bit. Hence there is no first-order saving
from those variations with joint cancellation.

Let J exchange the two coordinates. Use interior
claims L J^(x_1+...+x_t), and actual transitions
L J^x_1, J^x_t, J^x_l R at the first, interior
and last sites, respectively. Include the explicit
terminal difference in I. The new program agrees
on even parity; on odd parity it gives
((-1)^a+(-1)^b)/2. The old mean square is 17/16,
the new one (17/16+1/2)/2=25/32, a mass ratio
25/34. The cap was saturated throughout and there
was no local scalar rescaling of the old head
to obtain the new zeros by positive tilts.

For actual search choose public polynomial menus
and bit caps. Verify the final rational mass. For
example accept a deterministic replacement when
||X||^2<=(1-2 gamma)M, 0<gamma<=1/4. Use the reset
of Q175 with error also <=gamma/32 in counting norm.
As M>1/4 this gives a ratio <=1-gamma, hence
log price <=-gamma even with c>=1. The clipped
log at each genuine word loses at most 1/(32J)
with Q175's reset tolerance. Always keep the
original exit, verification and exact fallback.
No new register or symbol is printed.

**First gap.** There is no proof that an inexpensive
chain of narrow claims can always be generated, or
that the observable ranks of the combined answer
in (S9) fit D or admit an affordable further motion.
The temporary mass bound alone does not close
unrestricted discovery or comparison B.
