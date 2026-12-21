# Q199: time blocks as extra frame coordinates

Role 2 on 146675c with direct drafts.
[Q199 audit and two-sided arrays](chains-checkpoint.md),
[Q198](../whole-history.md), [signed plurality](signed-history.md),
[earlier frame](history-frames.md), [contract](../plan.md).

**Constructive propagation test and a new all-price alternative.**
With m live selector states and S time blocks, allow a
frame of mS columns. Fit **jointly contracting** transfers
between them, allowing even signed transfers between different
time blocks. No matching of paths of maximizing prices, no
rank condition on the physical price lists, no multiplication
of interpolation costs. I cannot guarantee that the resulting
matrix tests pass for general sources. All calculations are
table-only, with no external premise.

## 1. Parameters and displayed arrays

Use the box version with two-sided arrays from the checkpoint
and the symmetric signed game from its Section 3. Thus
N=2^n, h>=1 a fixed polynomial source bound, chronological
positive distinct-wire NCT letters G with internal no-op.
The true path uses the reverse of the source as in Q198.
Columns are transported forward by L_g on the N^2 entries.
The initial vector in the price frame is the known c of
Q199, paired with f=[P]_w to 1/2. The target b=[id]_w
is nonnegative of l1 norm one. The physical response to
a successful fit is a literal inverse path and a polarity,
**not** any of the matrices below. Products in the printed
n-wire word are rightmost first. Use h>=2; otherwise
enumerate directly.

Choose integer parameters:

* S>=1 blocks, m>=2 a bound on the number of active labels
  at any cut (polynomial in N), one additional dummy label.
* P0>=1 an integer upper bound for total coefficient scale
  **in each block**. Use P0 polynomial in n unless specified.
  Price cap A=16 P0 on every layer. A successful fit gives
  an absolute whole-output contest score >=1/(64A).
* B=S ceil(log2(m+1)), eta=1/(2048 h P0),
  T a multiple of S at least
  1024 h P0 (B+2n+1)/eta, rounded up to the nearest such
  multiple. T is polynomial in n for S,P0 polynomial in n,
  even with m polynomial in N. More generally S and P0 can
  be polynomial in N if 16 P0<=2^floor(n/10^6) in the
  signed plurality transfer.

At cut j=0,...,h-2 the active labels a emit prices u_(t,j,a)
chosen by any deterministic causal rules after seeing trial
t, using public memory only. At the root use just c. Keep
one state per label, **constant in a block**, uniformly
refreshed at every block boundary, including the first.
The dummy emits zero with q=0 and zero increment (no
pricing constraint needed, even at the root). Run the
two-sided arrays for every g; the current reply price is
q_(t,j+1,a,g). Thus there are (m+1)|G| rows per non-root
transition at most, not mS|G|. No new state is allocated
for pairs from previous cuts; a later label can have
any public rule, including selecting among the current
replies to previous labels. Replies are computed from
the pre-trial arrays and the disclosed prices, before
the rules need to act. There is no circular dependence.

Write U_j for the matrix whose column (I,a) is the
time mean of u_(t,j,a) in block I. Use Q_(j+1,g) with
exactly the same column indices for the corresponding
reply means. Drop dummy columns from both. These matrices
can be built after all trials, not supplied to the game.
Let bar_sigma_i denote mean slack. On an all-price history,

    sum_i bar_sigma_i < 1/(64A),
    delta_i = bar_sigma_i + 4 eta + (B+2n+1)/(eta T).

For **every** real coefficient vector y satisfying

    max_I S sum_a |y_(I,a)| <= P0,                               (F1)

one has, simultaneously,

    ||( L_g U_j - Q_(j+1,g) ) y||_infty <= 2 P0 delta_(j+1).     (F2)

To see this, take the positive part of y and in each
block choose the label probabilities S y_+/P0, putting
the leftover on the dummy. Use the same rule for the
negative part separately. Each comparison law on the S
labels has divergence <=B bits, even for deterministic
choices and arbitrary tie-breaking after all prices.
The two applications of (C3), multiplied by P0 and
subtracted, prove (F2). One can also just use the event
bound for all pure block strings and then average, so
(F2) is not an efficient sampling requirement. Changes
of signs and sizes of coefficients in different blocks
are allowed. A crucial factor in (F1) is S: restricting
to an isolated time interval does not automatically
give the same guarantee on an unnormalized sum.

## 2. A joint transfer condition

Give each cut j=0,...,h-2 a matrix C_j with one row per
column of U_j. It maps a Euclidean coefficient ball into
the original coefficient space. Require:

1. C_0 is a single column with entries 1/S on the root
   copies of c. Thus U_0 C_0=c.
2. Every y=C_j a with ||a||_2<=1 satisfies (F1).
3. For each interior transfer i=j+1<=h-2 and letter g
   put X=Q_(i,g) C_j and Y=U_i C_i. For a common error
   tolerance e_i>=0 at this step require a positive
   semidefinite E_(i,g) with each diagonal entry <=e_i^2
   such that in ordinary matrix order

       X X^T <= Y Y^T + E_(i,g).                                (F3)

All matrices act on ordinary coordinates, not Q198's
row-weighted scalar product. A simple choice of shape is
C_j=diag(sqrt(p_j)) where p_j is a distribution over
label-block pairs and p_j(I)<=1/S. This last condition
means uniform block marginal, but not uniform labels.
Then Cauchy gives (F1) with P0=ceil(sqrt(S)). Scaling
by any R>=1 costs at most ceil(R sqrt(S)) in P0.
For more general shapes the next section gives a linear
test. No inversion of the entire history or singular-value
floor is required.

**What (F3) buys.** For every a of norm <=1 there exist
a' of norm <=1 and a physical error z of maximum norm
<=e_i such that X a = Y a' + z. Indeed the support of
X applied to the unit ball at any linear functional l
is ||X^T l||. The right side in (F3) gives an upper
bound sqrt(||Y^T l||^2+||E^(1/2) l||^2), the support
of the image under [Y,E^(1/2)] of one joint unit ball.
This proves containment: otherwise subtracting the
closest point of that compact convex image gives a
separating functional by the first-order inequality
for squared distance. Each row of E^(1/2) has norm
<=e_i by the diagonal condition. This proof includes
singular shapes. Square roots are only for the proof.
Equivalently one can specify a direct norm-contractive
map a -> a' and verify a row-norm error, without (F3)
(the direct test need not have the joint unit-ball
property).

Start a_0=1 and follow the genuine letters **in the
proof** using this containment. Then x_j=U_j C_j a_j
satisfies x_0=c and

    ||L_(g_i) x_(i-1)-x_i||_infty <= 2 P0 delta_i + e_i.

The norms of the successive a_i are at most one.
In particular a change of basis is never charged
once for every preceding cut. At i=h-1 use (F2)
directly. The j=h-2 coefficients have absolute sum
<=P0; the terminal signed price constraint gives
|<L_(g_h) q_(t,h-1,a,g), b>|<=sigma_(t,h) at
each time, also for mixtures. Thus the last pair of
steps costs at most

    2 P0 delta_(h-1) + P0 bar_sigma_h.

Here the time mean follows by (F1), not just an
average coefficient estimate: in each block the
reply's score is bounded by the mean slack of that
same block. Isometry in maximum norm and ||b||_1=1
therefore give the **all-price consequence**

    1/2 <= sum_(i<=h-2) e_i + 2 P0 sum_(i<h) delta_i
                                      + P0 bar_sigma_h,
    sum_(i<=h-2) e_i > 1/2 - 1/64.                              (F4)

Indeed the weighted slack costs <=2P0/(64A),
the eta terms <=1/256 and the entropy terms <=1/512.
This holds for all shapes and tolerances simultaneously,
even ones determined from the complete histories. For
h=2 the sum is empty; for h=3 there is a single tested
change of frame.

In particular a lossless change of state through the
history is possible whenever the reply matrix factors
through the next selector matrix by a contraction in
these metrics. The q's may come in any temporal order.
A block-I reply may be represented by block-J emissions
for J different from I. This is a linear proof about
means, **not** a claim that a process sees the future or
that a hidden path is physically simulated by a kernel.

## 3. Finding shapes is a convex feasibility problem

Here is a polynomial quantitative version of the test; it
also gives a finite alternative without optimizing a game
over unknown trajectories. For each interior shape use a
symmetric matrix W_j=C_j C_j^T and a nonnegative vector p_j.
Impose

    0 <= W_j <= diag(p_j),   sum_a p_j(I,a) <= (P0/(2S))^2       (F5)

with matrix inequalities in positive semidefinite order.
At the root keep C_0 fixed; (F5) is not needed there.
To check (F1), pair C_j a with a sign vector supported
on block I and use the square root of its quadratic
form in W_j. This is <=P0/(2S) by (F5). Equivalently
these inequalities allow a factor two reserve for
numerical errors. In (F3) replace the products by

    Q_(i,g) W_(i-1) Q_(i,g)^T <= U_i W_i U_i^T + E_(i,g).       (F6)

These are linear matrix constraints for *all* layers at
once, even though deciding how each actual coefficient
vector is represented could involve many choices. Use
e_i=1/(8h). Matrices W and E have bounded entries by
their diagonal bounds and positivity. Let d0>=1 bound
the number of frame columns per layer. For clarity,
a solver need only achieve additive error

    tau=1/(10^5 h^2 S^2 (d0+1))

on scalar constraints and lower eigenvalue >=-tau for
each matrix inequality. Such an answer would contradict
(F4) just as an exact one would. Indeed change each
interior W to W+tau I and p to p+2 tau 1. This preserves
the upper comparison with diag(p) and ensures both
positivities. Each block sum stays <=(P0/S)^2 since it
increases by at most (1+2d0) tau, including original
error. The right of (F6) is repaired by changing E to

    E + tau I + tau Q_(i,g) Q_(i,g)^T.

This is positive semidefinite, covers the matrix
tolerance and the changed previous W, and the changed
next W can only help. Its diagonal is <=e_i^2+(2+d0) tau
since price entries are bounded by one. The new e_i
are at most 1/(4h), still sufficient for (F4). The
same reasoning applies with prescribed nonuniform
e_i whose sum and rounding reserve fit the bound.

For an elementary implementation start all free entries
at zero in a box of radius 2+P0^2. For a violated scalar
inequality use its linear normal. For a failed shifted
positivity test on a symmetric matrix M+tau I, take a
rational vector v with v^T (M+tau I) v<0, and use the
linear inequality v^T M v>=0 divided by v^T v. Such a
vector is obtainable by rational symmetric elimination:
use a negative diagonal immediately, handle a zero
diagonal with nonzero cross term by a sufficiently
small opposite signed rational second coordinate, or
eliminate a positive pivot, lifting any negative
direction of the Schur complement by minimizing in
the pivot coordinate. All-zero rows can be dropped.
Ratios of minors bound the bit lengths in this
computation on the current grid.

The free-variable dimension d1 and a common upper bound
D1>=1 on normal lengths are polynomial: for example bound
each matrix coefficient by its Frobenius norm before
taking the normalized quadratic form, then sum the
bounds. A step tau/D1^2 along the inward normal decreases
squared distance to any exact feasible point by at
least tau^2/D1^2. Clip to the box and round inward
coordinatewise on a fixed dyadic mesh <=
tau^2/(64 D1^2 (d1+1)(2+P0^2)); the loss is less than
half the decrease by expansion. Hence more than
2 d1 (2+P0^2)^2 D1^2/tau^2 updates rule out an exact
solution. The grid prevents denominator growth. A
failed history must therefore yield explicit
infeasibility of this narrow-error test. This is a
check on the measured trial matrices; it is not a
claim that a later price run finds small losses.

## 4. A simpler positive version: relay the means

For a construction without signed votes take the
ordinary Q199 positive game (cap one), with the
two-sided arrays, P0=1 and the same schedules. In a
block I write Q_(I,a,g) for one reply mean. Seek
convex mixtures of next emissions matching these
vectors up to small maximum norm. There is a relay
that preserves the block capacity without a matrix
conditioning test:

* For each g take a doubly stochastic array D^g on
  **blocks**, independent of a. A permutation is a
  special case. For each source pair (I,a) choose
  coefficients r^g_(I,a,J,k)>=0 summing to D^g_(I,J)
  over next labels k. Dummy labels are permitted.
* Measure e_i as an upper bound on the maximum norm
  of Q_(I,a,g) minus sum_(J,k) r^g_(I,a,J,k) U_(J,k)
  at the next cut, simultaneously for all a,I,g.
  For fixed e_i these are linear constraints. Blocks
  and weights can be chosen after all price rounds.

Send a law of block mass 1/S along this relay. At
each new block the mass is again 1/S, since the block
transition is independent of the source label and
has column sums one. Thus (F2) can be used again,
without any increase in the coefficient cap. The
positive version of (F4) has total slack cost
<=2/64 and the same remaining estimates, so on an
all-price exit

    sum_(i<=h-2) e_i >  1/2 - 1/16.

This is a low-loss passage through bounded-width states
whenever the block reply dictionaries admit such
relays, even if a different price index is selected
on every trial. No maximum-support label on a hidden
graph is being predicted. In particular blockwise
permutations can be quite different for different
letters. Relaying the **averaged emitted vector**,
rather than relaying the random state, is essential.

An additional useful use of the dummy is to send a
subprobability instead: allow row sums <=D^g_(I,J)
for the active labels and put all missing mass on
the dummy. This can only be used when the measured
e_i for those shortened mixtures is small; there
is no renormalization on survival.

## 5. Boundaries

With one block and literal rule indices the positive relay
is ordinary convex interpolation of the time means. At
S=T a single pulse is available, but B>=T and the chosen
accuracy schedule cannot hold. One cannot retroactively
obtain free pulses at every time. For a legitimate S one
can retain **all** S block pulses in the frame analysis
without requiring S times the state count; selecting
an individual column at full magnitude would cost S in
(F1). The coefficients represent a real calculation on
the histories, not extra input wires.

If g gives several different permutations of the labels,
these can all cost zero in the positive test, with no
growth in m. For the signed test, a common uniform shape
per block can pass orthogonal rotations of arbitrarily many
columns with zero loss, provided the actual response and
emission matrices obey the corresponding relation. This
last statement is linear algebra about the local test; the
fixed end conditions rule out zero losses everywhere on
an all-price exit.

The open issue is to choose the causal emission rules so
that these losses are small enough, or to exploit the
measured failures. No general estimate of (F3) or of the
positive relays follows here from short source length.
[State couplings](state-couplings.md) gives a different
way of bounding the dimension without requiring the same
state labels across blocks. A successful sequence of
signed games would use signed-history's Q110 transfer,
and a successful sequence of positive games Q198's; both
are table-only, same physical n wires with all-tapes exact
assembly and the full comparison including unequal lengths.
There is no claim of success on all required contests.
