# Q197 and Q198: use linear changes of frame between rounds

Role 2, direct drafts on 146675c. [Q197](../price-history.md),
[Q198](../whole-history.md), [price stops](direction-stops.md),
[short source](source-stops.md), [contract](../plan.md).
**Constructive alternative to tracking the maximizing indices.
No general bound on the new losses.** In particular no claim
of a solution of unrestricted B. All estimates are deterministic
statements about the actual price histories. No premise on
their law.

## 1. Checks and the variant

Q197's accumulator controls a vector, not just its evaluation
on one unknown direction. For a fixed incoming selector a
and letter g let its output in round t be u_(t,i-1,a) and
let q_(t,i,a,g) be the next price selected in the update. Write
U_(i-1,a) and Q_(i,a,g) for their time means. Then

    ||P_g U_(i-1,a) - Q_(i,a,g)|| <=
       u + 2 sigma_i,     u=2/sqrt(T)+2/T,                     (9)

where sigma_i hereafter is the time mean of that layer's
slack and P_g denotes the appropriate isometry (L_g in Q198).
Indeed undo rounding in the accumulator itself. The recurrence
in Q197 follows by expanding the squared norm, using the
normalized listed direction with denominator at most twice
the nonzero norm, increment error <=1/T and rounded norm
<=2. The direct bound on the norm of the **sum** gives (9)
even in Q198's nonsymmetric game. One cannot infer an
absolute-value bound on individual Q198 support functions.
The sum of selector losses in (197.5) and (198.5) has the
correct sign by telescoping: it is the loss from passing
from next support to the next selected trajectory.

In Q198 use h=max(1,s(n)) for the fixed polynomial source
bound, chronological positive distinct-wire NCT including
no-op, rightmost gate first in products on the original n
wires. Use N=2^n, row-weighted graph inner products, f=[P],
b=[id], c=(f-d)/2, and the same rival law D as Q198.
One point worth retaining is that the **second** index,
not the row weight or the rival distribution, moves.
The squared norm of c is <=1/2 by disjoint supports in
each row. Its initial payoff on f is exactly 1/2. Pricing
the initial residual by this fixed functional rather than
a norm gives (198.3) by unfolding; positivity, total
terminal mass <=1 and inverse orientation are needed
for the actual signed-difference score. The terminal
price in particular only bounds a positive inner product.
The multiplicative vote argument there is consistent with
strict plurality: a tied rival also has nonpositive total
difference. I use Q198's exact assembly only for a
successful sequence of calls, not for blank runs.

The following useful change leaves Q198's output unchanged.
At interior steps increase the layer mass cap to B>=1
(an integer polynomial in n here), keeping it **one**
on the last step. The proof of (198.3) still applies:
all visiting absolute masses are bounded by incoming
masses, and complete paths have total mass <=1 from
the last layer alone. The projected price game uses
gradient norm bound 2hB instead of 2h. Its minimum
is 1/2-B sum_(i<h) sigma_(t,i)-sigma_(t,h), so on
all-price exit

    B sum_(i<h) sigma_i + sigma_h < 1/64.                       (10)

Use the same additive tolerance 1/256 and exit threshold
1/64 for the **weighted** slack sum as Q198. In Q197
likewise one may increase the interior caps to B>=M,
keeping the last cap M. In (197.2) the weighted sum is
then <65p instead, with |<P_g u,b>|<=sigma_(t,h)
for the symmetric penultimate prices. This change uses
the bounded-price objective, not the least-squares
threshold proportional to the inverse number of nodes.

## 2. A support-free propagation rule

At each cut take any polynomially many public selectors
as in the question. Use their averages U as columns.
Choose **after all prices** any orthogonal projector
Pi_i onto a subspace of their span, for i=1,...,h-2.
Use the known starting vector x_0=U_0=c in Q198,
or the average root price of Q197. It has norm <=1.
Call R_0=1. For i=1,...,h-2 let R_i bound the absolute
coefficient sum needed to express *any unit vector* of
the retained space by U_i. Zero spaces can take R_i=1.
Use R_i>=1. These bounds need not hold on the entire
ambient graph space.

For instance choose a rational independent list W of
retained linear combinations U_i A. With W* denoting
the weighted adjoint and G=W* W, coefficients on the
original list for a unit vector in the space are

    A G^(-1) W* x.

Thus one bound is sum_j sqrt((A G^(-1) A^T)_(j,j)).
Another is sqrt(m trace(A G^(-1) A^T)), with m the
number of rows of A. Round upwards. Conditioning is
on this **selected** list; adding nearly duplicate
columns to the full price family need not affect it.
Compute

    d_i = max_(a,g) ||(I-Pi_i) Q_(i,a,g)||,    1<=i<=h-2.

At i=h-1 use the following different test. Choose for
each response Q_(h-1,a,g) a positive combination of
U_(h-1,j) of sum <=1 within distance d_(h-1) **and**
a positive combination within that same distance of
its negative if negative coefficients are used in
the preceding frame. Only include signs that are
actually used. The latter test can be restrictive;
Section 3 avoids it entirely. In symmetric Q197 take
signed combinations of absolute sum <=1, hence there
is no second test. The tests include the zero choice.

To use the last step this way let R_(h-2)<=4. Along
the true path put

    x_i=Pi_i P_(g_i) x_(i-1),     i<=h-2.

For i=h-1 replace each signed contribution to the mean
response by its chosen combination, multiplied by
the absolute coefficient. Then

    ||x_i-P_(g_i) x_(i-1)|| <= R_(i-1) (u+2 sigma_i+d_i).        (11)

For an orthogonal step this follows by bounding the omitted
part of each transported column using (9) and contraction.
The representation cost is **restarted at every layer**:
the transported vector and the projection each have norm
<=1. One does not multiply the change-of-basis costs.
The same triangle bound holds for the explicitly replaced
last step. Now the terminal inner product is at most
R_(h-2) sigma_h. In Q198 this uses positive combinations,
and in Q197 the absolute bound. Consequently any such
all-price history obeys

    <x_0,f> <= sum_(i<h) R_(i-1)(u+2 sigma_i+d_i)
                        + R_(h-2) sigma_h.                      (12)

The proof transports errors by the **actual letters in
the proof only**. All d_i, R_i, and the left side are
public numbers; no unknown s_i has to select a price
in this test. The condition R_(h-2)<=4 is only for
making the last charge small, not for the inequality.
Take h>=2; h=1 is immediate by enumeration.

## 3. No sign requirement on the penultimate representation

There is a cleaner way to end (11) in the positive game.
**Do not ask to represent the negative of a legal response.**
Instead carry (11) only as far as h-2. At that cut, if
h>=3, for each g and each possible last letter k measure
the response column prices themselves:

    y_a(g,k) = <P_k Q_(h-1,a,g), b>,
    m(g,k) = sup { sum_a c_a y_a(g,k) : c in C }.

Here C contains the coefficients of the projected prefix
x_(h-2) in the chosen frame. For instance let C consist
of A G^(-1) W* x for ||x||<=1, with W,G at h-2.
Then the support is exactly

    m(g,k) = ||W G^(-1) A^T y(g,k)||.

It is zero for an empty space. Use the fixed coefficient
one if h=2. This takes polynomial work and uses no
negative *emissions*. Since y_a<=sigma_h, to get an
upper bound one may instead charge negative coefficients
and negative y separately by

    R_(h-2) [sigma_h + max_a (-y_a)_+].

There is **no** automatic upper bound sigma_h for -y_a.
One can also use a different coefficient map giving the
same representation. Set m=max_(g,k) m(g,k). By (9)
at h-1 applied directly in the indicated scalar direction,

    <x_0,f> <= m + sum_(i<h) R_(i-1)(u+2 sigma_i)
                       + sum_(i<=h-2) R_(i-1) d_i.             (13)

To prove this take the two true last letters. The
contribution of each coefficient in the last scalar
comparison is bounded by the signed measured term
plus its absolute magnitude times (9)'s error. Pull
back through the preceding steps as in (11). The
price y can be negative, but that is an observed
number and was **not** optimized as an allowed negative
vote. In particular (13) does not modify (198.2).

One can improve m while keeping a completely explicit
bound. Put D0=sum_(i<=h-2) R_(i-1)(u+2 sigma_i+d_i).
In Q198 the projected input to this comparison differs
by at most D0 from the result of applying a **common
column permutation** to c. Thus with H=W G^(-1) A^T y
one can also use

    max_V <V c,H> + D0 ||H||,

the maximum over all column permutations. A simpler
bound not needing even a matching algorithm is
D0 ||H|| plus the weighted sum over rows of half the
row ranges of H, since c is half a difference of two
row probabilities. One can take the least of all the
bounds separately for each pair (g,k).

**Scale with T polynomial in n.** For example fix any
positive integer polynomial R in n; take B=16R and
T=(512hR)^2 in Q198. Suppose the post-hoc frames have
R_i<=R. Then the error sum from u and sigma alone is
<1/64 by (9)-(10). Consequently on all-price exit
necessarily

    m + sum_(i<=h-2) R_(i-1) d_i >  1/2 - 1/64.                (14)

This tests the *whole history*, not the stability of
indices or of the maximizing price on s_i. In particular
if m<=1/8 then the public transported-response residuals
alone have weighted sum >1/3. No coverage of an arbitrary
unrelated selector's time sequence is needed. With
T polynomial in N instead, R can itself be polynomial
in N with the same argument. In Q197 take R<=4 or
use (13) and its measured terminal term; set
B>=max(M,16R) and T as above. The initial comparison
is >1-65p, and the weighted slack bound is 65p.
For R<=M the terminal bound in (13) is automatically
<=65p by symmetry. Thus for such R all-price exit
forces sum R_(i-1)d_i > 3/4 eventually, even though
R may be an exponential in n. This case uses the
larger polynomial-in-N time cap.

## 4. A causal family with exact post-hoc interpolation

There is a way to make **all d_i zero**, without any
restriction on the number, order, or motion of supporting
indices. Its remaining price is conditioning. This also
explains why one cannot drop R from (11).

Let D be the physical dimension N or N^2. At every
interior cut allocate D slots. In chronological order
of trials, after the new prices are available, extend
a basis of all prices seen so far, retaining original
vectors by independence tests. A slot assigned a new
basis member returns that member **this trial only**;
at all other times it returns zero. This uses exactly
D selectors, even though it sees D |G| or more current
prices. It has no recursive dependence on the number
of labels created for incoming selectors. As in Q197
insert an accumulator for each slot and outgoing
letter before seeing the prices. Zero is allowed in
both games. Every selected price lies in the permitted
set at its selection time.

After T trials the columns of U are 1/T times all the
retained basis members. Every Q lies in their span.
With these full frames d_i=0. However the coefficient
cost already includes T for these isolated pulses and
need not be <=R. Even allowing larger T does not in
itself help. Use them as an exact span check, or use
the following extra selectors and discard ill-conditioned
directions in the **propagation calculation**, without
deleting the original pricing constraints.

For each slot, at each trial from its creation onward,
also select the current price best aligned with the
original slot vector (or nearest to it). Maintain any
other prescribed polynomial number of selectors, such
as individual coordinates or the accumulator replies
for a fixed extra bank. The selection only requires the
current and past prices. From their means one may take
any computationally available list of combinations W,
test conditioning by Section 2, and use (13).
No claim is made that the isolated pulses are a
well-conditioned basis.

There is a second family that has no isolated-time
penalty. At a given cut and time choose any probabilities
on the current prices z_j, including deterministic ties.
Write C_t x = sum_j p_j z_j <z_j,x>. For each of D
fixed ambient coordinate unit vectors e_l run the
selector giving C_t e_l. In Q197 this is allowed by
symmetry since sum p_j |<z_j,e_l>|<=1. In Q198 use
two selectors for the positive and negative coefficients
and take their **difference only offline**. To avoid
irrational unit coordinates in the graph case, choose
each coordinate scaled by a power of two to norm in
(1/2,1]. These are rational and their bit lengths
are polynomial by Q198. At the end these columns (or
their differences) are exactly C e_l for C=mean C_t.
If all probabilities are positive, the span is again
the full history span: the kernel of C is exactly the
common perpendicular space, by the sum of squares.
Unlike the isolated-time construction, the nonzero
eigenvalues on persistent directions do not have a
mandatory factor 1/T.

For a concrete quantitative example suppose all the C_t
in the latter rule use a fixed k-dimensional space
and C on that space has least eigenvalue >=lambda>0.
Assume their positive supports cover all current price
vectors (uniform works). At each cut, any unit vector x
of that span can be obtained by feeding C an input of
norm <=1/lambda. Expansion in the scaled coordinate
basis costs <=2 sqrt(D)/lambda in coefficient sum,
or twice this for signed offline differences. If the
space has known orthonormal coordinates in advance,
use those instead, with sqrt(k) replacing sqrt(D).
One may also add coordinates selected from guesses of
a public smaller ambient space. The cost of the
**computed** frame, not mere low dimension, is needed.
The Q198 terminal m remains a separate test.

All span, coefficient and projector calculations can
use rational minors of cleared matrices with polynomial
bit lengths. Threshold tests on norms can use squared
comparisons or dyadic upper bounds with total prescribed
inverse-polynomial slack. The test only has to recognize
a successful strict sufficient bound. At no point does
the printed circuit act on the graph coordinates, pay
for a matrix operation, or take an unrevealed input.

**First remaining step.** The above eliminates any
choice of maximizing selector along a hidden trajectory
from the actual criterion. I cannot show a sufficiently
conditioned family with small weighted response residuals
on all inputs. Full rank via the pulses is not such a
proof. For the one-sided Q198 version there is also no
automatic smallness of m on a general signed frame.
The independent prefix construction [source-stops.md](
source-stops.md) avoids this terminal sign issue and
unbounded accumulated depth error, at the price of
the remaining consecutive first-step branches. Neither
alternative currently proves full comparison B.
