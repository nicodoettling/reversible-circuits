# One-sided phase folding of every bond

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](phase-sweep-checkpoint.md), [Q169](
../history-frames.md), [history rewrites](history-rewrite.md),
[signed price](signed-powers.md), [contract](../plan.md).
**Unconditional algorithm and stopping alternative.**
There is no excess-rank stop at an unprocessed neighbor
of a marked bond. The price is now a **single computable
mass of the whole sweep**. The general bound on that mass
is open. In the randomized version individual witnesses
are protected in expected log, not identically on each
tape. Section 6 also gives a deterministic option.

## 1. Set-up and a canonical sweep on all promised inputs

Use N=2^n, any fixed polynomial length bound s(n) for
positive n-wire NOT/CNOT/Toffoli words (distinct wires,
sorted controls, rightmost gate first). Use T=max(1,s(n))
slots in execution order with blanks and alphabet size l,
B=T ceil(log2 l). All discovery uses the common table P.
Fix rational 0<eta<=1/32, K=2^floor((1-3 eta)n/2),
theta=2/K. Use one positive-price round of signed powers,
with positive mass mu, signed matrix C and z(w) equal to
the sum of C on the graph of the proposed word divided
by mu. We need an actual word with |z|>=theta. Every
genuine w with Q_w=P has z=1. Use (R4), now with
complex amplitudes:

    M=sum_w |A(w)|^2,     sum_w |A(w) z(w)|^2 >= theta^2 M.

For M>0 this yields a word by maximizing the conditional
ratio as before. Use the same nonpositive-price empty
move as in signed powers. Choose a polynomial permanent
width D in N,s. A starts at 1. Temporary tensor sizes
and arithmetic can be larger polynomials.

**Canonical trial.** On an exit miss choose a record
x,P(x) with large miss mass. Exactly as in Q169 Section 5,
under |A|^2/M the signed mean of z is <theta. By (R1)
some x has miss probability >=mu(1-theta)/D0, where
D0<=1, hence >=3 mu/4 for theta<=1/4. Use direct
contractions and try all records. Form

    X(w) = A(w) [Q_w(x)=P(x)].                                 (F1)

Before any folding this retains every genuine value and
has mass <=(1-3 mu/4) M. The matrices are the old ones
tensored with the deterministic transition of the current
letter on one n-bit record. The two boundary states are
x and P(x). An interior bond has coordinates (b,j) for
the current record b and old bond index j. Its **suffix**
column on v is

    R_(b,j)(v) = [V(b)=P(x)] R^old_j(v)

for suffix permutation V. Exactly one b is possible on
every suffix, even one in a failed word. The same is true
of a fixed number of records with joint states. A
right-to-left deterministic device can also be used,
with its answer tested at the left boundary.

## 2. Simultaneous compression and the entry guarantee

Here is the more general rule. Let X be any temporary
matrix product agreeing with A on genuine words. At
each bond t write R_t(v) for its original suffix column
before compression. Partition that bond's indices into
<=D slots. Require:

    On every genuine w, among the indices in each slot
    at most one has a nonzero R_t(v) entry.                     (F2)

In (F1) group by j, or assign each b its own injection
of its j's into the D slots. Before doing this one may
use arbitrary invertible changes of basis within each
label with their exact inverse on the other tensor.
These include independently chosen bases at different
bonds. Shorter lists, zero entries and shared indices
are allowed. For example one common suffix coordinate
can be placed in its own slot without replication into
every label. For a general trial (F2) is proved, not
assumed from observations: a conflict i,j is absent
if the product R_(t,i) R_(t,j) is zero on all words,
or belongs to the certified vanishing space I of
history rewrite Section 6. The functions ignore the
prefix. Use real and imaginary parts over the rationals,
or complex linear combinations of certified differences.
Use any checked coloring, not a purported efficient
minimum coloring. The canonical coloring always exists
for (F1).

For each coordinate i at each bond choose a positive
scale s_ti and an independent uniform circle phase u_ti.
At this bond replace the identity by the matrix

    J_t(i,j) = [slot(i)=slot(j)] s_ti u_ti / (s_tj u_tj).      (F3)

Write Y for the result on inserting **all** the J_t.
The first factor has one entry s_ti u_ti in each row
at its slot, and the second one reciprocal per column.
Absorb the first into the site to the left and the
second into the site to the right. Every bond now has
dimension <=D. This is a joint construction of all
the new site tensors, not a step involving a label
test on an already compressed prefix. No later cut
can require a larger bond. In the absence of (F2)
the width statement alone still holds, but not the
following witness argument.

Fix one genuine w and a floor f>0. For the ideal
independent phases,

    E log max(f, |Y(w)|^2) >= log max(f, |X(w)|^2).            (F4)

To see this, integrate the **rightmost** bond first,
conditioning on everything to its left. Its right
vector is the original R_t(v). For each slot with
an active right index j, hold its phase fixed.
The corresponding diagonal term is unchanged.
Every other term is linear in an independent phase
of an inactive left index. There is no occurrence
of that phase in a denominator of a nonzero term
at this bond. Hence the circular log inequality,
one variable at a time, removes all these other
terms in a lower bound. Explicitly the mean of
log|a+b exp(i t)| is log max(|a|,|b|), by the
power series at ratio <1 and its integrable radial
limit at equality. For the clipped function the
bound follows by taking the larger of the constant
floor and the bound without clipping. It includes
zero and exact cancellation. The remaining scalar
is the one with J_t replaced by the identity. Repeat
to the left. Integrating an arbitrary interior bond
with folded sites still on the right would **not**
have this justification.

The proof does not pick the witness or its labels
in the algorithm. It works for every fixed genuine
history. Using just fair signs in (F3) could cancel
an entry with positive probability. Conditional
on the other cuts there is no general pointwise
diagonal preservation as in a single Q169 move.

## 3. The whole price, not a product of local upper bounds

Put H=E sum_w |Y(w)|^2. The following is an exact
polynomial calculation for rational scales. Let a
pattern p prescribe on each bond either a star,
or an ordered distinct pair (i,j) in the same slot.
Let X_p be the scalar product with identity on stars
and the matrix unit E_ij on pairs. Then

    H = ||X||^2 + sum_(p not all stars) ||X_p||^2
                      product_((t,i,j) in p) (s_ti/s_tj)^2.    (F5)

Each mismatch gives a distinct nonconstant character
u_ti / u_tj at its bond. The diagonal propagates as
one coherent identity. Character orthogonality gives
(F5), even when some X_p have both signs. The same
identity holds for each separate word. Independent
fourth roots already give this **second moment**,
though they are not enough for (F4).

Do not enumerate the patterns. Double the site
matrices with conjugation, sum over the common
letter at each site and insert at each bond

    Id tensor Id + sum_(i!=j, same slot)
             (s_ti/s_tj)^2 E_ij tensor E_ij.                 (F6)

Contract in order. This counts repeated mismatches
and their exact intervening evolution, not a
renormalization after the first one. It also
computes the expected mass restricted to any
polynomial-width mask on the original letters.
There is no independence between the histories
at different cuts being asserted here.

For the particular (F1), a sufficient progress test
is spill H-||X||^2 <=mu M/2, giving H<=(1-mu/4)M.
In general just test H<=(1-gamma)M. Even when
each individual rank is within budget, the
nonconstant terms in (F5) are a real extra price.
For D=1 with all N states folded into a single
slot at each interior cut in the scalar constant
trial, T>=2, the expected mass **per word** is
N^(T-2) at unit scales: the first and last states
are pinned and the T-2 internal letter transitions
have N independent choices in the separated path
sum. For fixed word an ordered mismatch at each
broken bond and the initial state uniquely specify
that path through the other bonds. This checks that
the favorable single-bond estimate need not simply
propagate for free. Conversely a slot with just one
index generates no spill at all. For T=1 enumerate
the letters.

## 4. Sharing a phase and optimizing a frame

For (F1) it is often better to use **one phase per
record state**, not per coordinate. More generally
partition the coordinates at each bond into classes b
of sizes r_b<=D and require that for every genuine
suffix at most one class has a nonzero suffix vector
at this bond. Use the same disjointness tests as
before. Choose arbitrary matrices

    L_b : r_b by D,      R_b : D by r_b,    L_b R_b=Id.

Here R_b denotes a frame matrix, not the suffix
column. Use blocks J_bc=(s_b u_b)/(s_c u_c) L_b R_c,
with independent phases per class per bond. The
same rightmost integration proves (F4). The matrix
in place of E_ij in (F5) is now the **entire**
off-diagonal block L_b R_c embedded at (b,c), and
the second copy in (F6) is conjugated. Contributions
inside a block can cancel before squaring. In the
single-cut case this is Q169 with a larger choice
of frames. For the full sweep the adjacent matrices
and their frame choices need not commute.

**Linear fits.** With all other bonds, positive
scales and the R_b fixed, minimize H over all L_b
at this bond subject to the displayed right-inverse
constraints. This is a polynomial linear least-squares
problem: the folded function of words and phases
is linear in these entries, and all mixed inner
products are computed by (F6) with distinct first
and second factors (or by polarization). Likewise
for R_b with L_b fixed. Feasibility is guaranteed
by the old frame. A minimum is obtained also on
singular Gram data by removing dependent images.
Sweep in both directions within any fixed polynomial
number of fits. This locally minimizes the cost of
**all mismatch patterns at once**, not just the
mass a single pair would have in isolation.

There is a second legal fit: vary one **unfolded
site** of X. Impose X-A in the certified space I
of history rewrite, a linear constraint by taking
the Gram kernel of the joint list. Keep the
backward deterministic layout by allowing changes
only in blocks permitted by that transition and
its final boundary condition. For fixed right
tag and letter there is at most one preceding tag,
so (F2) in the class version still holds on all
suffixes. In particular runs supporting a given
letter need not all retain the same old internal
matrix. The objective remains least squares in
one site, feasible at the old one. For a general
support proof not furnished by that layout,
require a fresh certificate after the fit or
discard it. This is where conserving the true
histories rather than reproducing every diagonal
block is useful. All attempted data can be capped
in bit length after each fit, retaining the old
trial on excess. Verify rational equalities and
costs exactly; no claim about finding a joint
global optimum for the bilinear frame variables.

## 5. Whole-sweep balancing

With the matrices fixed, a global optimization over
the reciprocal scales is possible. Write s_i=exp(x_i)
at each index (or class), with its bond included
in i, and |x_i|<=L for polynomial integer L>=1.
Each term of (F5) has a nonnegative coefficient
and exponent a_p dot x, where a_p has a +2 and
a -2 per mismatch. Thus log H is convex when
H>0. Its gradient is the mean of a_p under the
normalized term masses, and its Hessian their
covariance. Gradient norm <=sqrt(8T) and Hessian
operator norm <=8T. Compute each gradient entry
by weighting the corresponding terms at that
single bond in (F6), dividing by H. Zero H is
already optimal. A zero gradient means balance of
the incoming and outgoing **weighted mismatches**
per class, summed over all positions of the other
mismatches, not merely balance of two factor norms.

For rational inverse-polynomial tolerance e in
(0,1), take a gradient step of length e/(128T)
times the gradient in the negative direction,
then clip to the box. Start at zero and retain
the best exact measured H. To spell out bounded
precision, let d be the number of scales. Keep
x on a dyadic mesh and evaluate at dyadic
positive s_i with

    ||log s-x|| <= e/(1024 T (1+L d)).

Taylor approximation to exp on this box takes
polynomially many terms, since relative error
epsilon needs absolute error at most epsilon
times exp(-L) and the factorial tail after
O(L+log(1/epsilon)+1) terms suffices. Exact
contractions at the rounded scales give gradient
error <=e/(128(1+Ld)). Thus measured log costs
differ by <e/8. Whenever the exact gap at x
is >e/2 the approximate gradient has inner
product with x minus an optimizer >=e/4, using
the diameter <=2L sqrt(d). Its squared norm is
<=8T. Squared distance drops by >=e^2/(512T)
before mesh rounding, by the step formula and
nonexpansive clipping. Choose the mesh so the
Euclidean rounding displacement is at most
e^2/(16384 T (1+Ld)); this loses less than
half that drop. After more than 4096 T L^2 d/e^2
iterations the best measured log cost is within
e of optimum. H comparisons require no logarithms.
This estimate is for the fixed matrices and box;
use the actual rational H to decide whether to move.

## 6. Deterministic special permission

For fixed matrices and scales compute the function

    D(w) = E |Y(w)|^2 - |X(w)|^2 >=0.

This is the sum of squared nonconstant coefficients
at that word. It has a polynomial matrix product
by (F6) without summing the letters. If D belongs
to the certified vanishing space I, then **every**
individual nonconstant coefficient vanishes at
every genuine word. The whole move preserves A there
pointwise. This can also be certified by zero norm
after multiplication by a fixed small set of necessary
record tests. Under this extra test one may choose
fourth roots greedily to minimize conditional expected
mass, with the original upper bound H. For each
fixed phase the local doubled matrix expectation is
obtained by retaining monomials whose exponents on
unfixed phases vanish (all magnitudes <=2). This
rule takes polynomial time. It does **not** justify
using that greedy phase choice based on (F4) alone.

## 7. Bounded tapes and stopping argument

For completeness take 0<gamma<=1/4 inverse polynomial,
J=ceil(128(B+1)/gamma), f=2^(-16(B+1)). At each active
round first extract by (R4), otherwise choose **before**
the new phases any of the tried plans with
H<=(1-gamma)M. On no such plan stop as expensive.
Use fresh phases and continue with the actual Y,
not with the averaged matrix. Stop as numerical
overflow if a resulting mass is above 2^(4B+20)
or if it is zero. Start with M<=2^B.

Here are sufficient finite tolerances. Couple the
ideal Y to the stored output on this step with
absolute counting norm discrepancy <=

    r0 = f/(1024 J (1+2^(4B+20))).

This needs only polynomially many fair bits. At any
step the fixed trial matrices have polynomial bit
length by the caps, including reciprocals. A product
of their dimension bounds and of one plus the
maximum absolute entries, over O(T) sites and
bond factors, has polynomial log. Multiply this
bound by O(T) and 2^B, increasing it as necessary
for sums of same-site entries. The telescoping
product estimate gives a Lipschitz bound in maximum
phase error for the output counting norm. Use this
bound to prescribe binary angles on [0,1) by the
leading bits of independent uniforms, evaluating
exp(2 pi i x) by Taylor to enough bits for error
<=r0/2 in the output. For example compute pi by
16 atan(1/5)-4 atan(1/239), by the tangent
addition formula and alternating series. Use
the rational conjugate for the negative phase,
not a computed inverse of a rounded zero. Apply
the reset of history rewrite Section 7 to error
r0/2, using Hermitian Grams, rounding both parts
and bounding the integer bits by the trial norm
upper bound. Perform the reset before advancing,
so no growing rational chain passes to the next
round. Non-overflow starts have the stated fixed
bound. The trials, including any rejection on a
bit cap, are all fixed before these fresh coins.

The function log max(f,|x|^2) is 2/sqrt(f)
Lipschitz. Thus at any fixed genuine word the
expected clipped log decreases by <=1/J per
step, by (F4). The conditional expected new mass
is <=(1-gamma)M+f/J by Cauchy-Schwarz and the
discrepancy bound. Freeze at every stop. Final
expected mass is <=2^B+f and final expected
clipped log is >=-1. Let F be the event of no
exit through J rounds, including a zero-mass
stop as part of F. Dropping nonnegative masses
at all other halts gives

    E[1_F M_final] <= 2^B exp(-gamma J)+f <=2 f.

On F bound the clipped log above by log f+M_final/f,
and on the complement by log(1+M_final). Concavity
therefore gives

    Pr[F] <= (3+log(1+2^B+f)) / (16(B+1) log 2).

For large n this is <1/4. Overflow above the cap
has probability <=(2^B+f)/2^(4B+20). Hence with
probability >1/2 there is either a priced word or
an explicit expensive round. This is **not** a
bound on the probability of the latter. If a
uniform inverse-polynomial success probability
were established, independent repetition with
polynomial caps and final checks would suffice via
the signed-price transfer. Use verified same-wire
padding and source fallback as there, no comparison
claim for unresolved tables. The conditional target
is still eventual length 2^floor((1-eta/400)n)
and negligible-in-N full-word gap for nonuniform
poly(N) tests given both equivalent inputs even at
unequal lengths and polynomially many fresh calls.

**First gap.** The width issue elsewhere after a
marked move is replaced by the spill in (F5). A
bound making that spill cheap enough, or a further
move in the balanced high-spill case, is missing.
No inference about the necessity of this cost
for other representations is intended.
