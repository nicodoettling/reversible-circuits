# Q203. Fit a shared word law to exact one-address paths

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q198](whole-history.md), [earlier posterior fit](
constructive-resume/word-posterior.md), [state coupling](
constructive-resume/state-couplings.md), [tape calculations](
constructive-resume/two-letter.md). **Author algorithm,
variational identity and failure certificate. No unrestricted
success guarantee.** No premise.

This search works on actual word distributions, without
a price history or hidden selectors. It conditions on the full
endpoint at a random single input. It optimizes the **weighted
average log probability of individual exact endpoints**, not
the log probability of the entire permutation, the squared
score of an output bit or the least mass of a true spelling.
It allows replacing the memory completely at each accepted
update.

## 1. Test and conditioning

Use Q198 Section 1 with any fixed polynomial length bound
h>=1, N=2^n, positive distinct-wire NOT/CNOT/Toffoli letters G
including internal no-op, chronological paths, rightmost gate
first when printed. Use the **forward** original source table
P throughout. On a given rival law D let w_x=sum_y D(x,y).
Take a deterministic layered memory U of polynomial width
in N with fixed start. The next state is a public function
of the current state, time and letter, not of which input
will be tested. A policy Q gives a distribution on letters
in each row (time,state), hence a law on h-letter words.
Let

    p_x(Q)=Pr_Q[W(x)=P(x)],
    F(Q)=-sum_x w_x ln p_x(Q).

All logs here are natural. Start with independent uniform
letters. Then F<=h ln |G| by the source promise. Keep
strictly positive letter probabilities. For any Q one can
contract all p_x and the exact mean rival difference in
Q198 by a layered forward pass carrying one address per
fixed input. This never requires keeping a trajectory for
all inputs in the memory.

If the mean difference is >=1/64, select one word attaining
at least that score by successive conditional expectations
over next letters, evaluating the same address sums. The
memory follows the fixed letters, not the tested point.
Drop no-ops. On a smaller mean,

    sum_x w_x p_x(Q) < 65/128,   F(Q)>ln(128/65).                (203.1)

Indeed a wrong output can lose at most one, so the mean
difference is at least twice the mean agreement minus one.
Apply convexity of -ln. The strict lower bound is just
below ln 2. A positive margin needs a little more than
half agreement if one only controls agreement.

Given Q define a joint law R on x,W by first taking w,
then Q conditioned on W(x)=P(x). For any new deterministic
memory V, let r_(i,a,g) be the joint R probability of V
state a before letter i and letter g. Compute these values
by forward and backward passes on U,V and one address,
separately for each x, dividing by p_x(Q) **before**
weighting by w_x. This is not a single conditioning of
the product law on success, which would bias x. Let

    q^*_(i,a)(g)=r_(i,a,g)/sum_j r_(i,a,j)

on positive occupancy (j here ranges over letters) and
use uniform otherwise. This policy on V is a proposal
only. All quantities determining it are public table
computations. No trajectory sampled from R is printed.

## 2. Exact cost of forgetting the address

For any law S on (x,W) with x-law w and supported on exact
hits at x, and any policy Q on the chosen memory, one has

    d(S || w x Q) = F(Q) + d(S || R_Q),                          (203.2)

where d is relative entropy and R_Q is the row-conditioned
law above. This follows by the density ratio 1/p_x(Q)
on the support, with the usual infinite-cost convention.
For fixed S, minimizing the left over policies on V gives
its conditional letter frequencies q^*_S on the V rows,
since the only variable term is the expected negative
sum of the log letter probabilities. Write the minimum
I_V(S). It equals

    sum_i I_S(g_i ; x, g_1,...,g_(i-1) | a_i(V)),               (203.3)

the sum of conditional mutual informations: expand the
chain entropy of W given x and use that the memory state
is determined by the past. This equality is a calculation,
not an assertion that the rows are independent under S.

Thus minimization over S of I_V(S) has optimum zero, even
for the one-state memory, by the unknown true spelling.
This is **not** an efficient convex optimization argument.
But any computable S with computable row marginals and
I_V(S)<=ln(128/65) gives a positive word: use q^*_S, then
(203.2), (203.1) and the score test. In particular arbitrary
recombinations of paths after dropping x are accounted for.
A precise stronger sufficient condition is

    sum_x w_x (1+dmax_x) exp(-d_x) - sum_x w_x dmax_x >= 1/64,

where d_x=d(S(W|x)||q^*_S) and dmax_x=max_y D(x,y)/w_x.
Indeed p_x(q^*_S)>=exp(-d_x), and a wrong answer loses
at most dmax_x conditionally. Only the exact score test
is needed for deciding success, not evaluating exponentials.

For S=R_Q the actual I_V is easy: it is F(Q) minus

    G_V = E_(R_Q) ln(q^*(W)/Q(W)),                              (203.4)

a difference of sums of row occupancies times log
probabilities. The proposal never gives zero to a
positive-probability path of R_Q. When V=U, G_U is
a sum of conditional row divergences and nonnegative.
More generally if a proposed V includes the old state
then G_V>=G_U. There is no such guarantee under deletion.
Unlike a pointwise conditioning gain, the score bound
is independent of the number of paths in a terminal fiber.

## 3. Bounded iteration and a stronger stop test

Use any polynomial list of proposed memories per turn,
including U and subject to one polynomial width cap. For
example fix some point tracks and try adding, dropping
and exchanging tracks; include block-boundary summaries
or fixed length windows of recent letters. With Q still
the old policy, compute q^* separately for every V.
Try every exact proposal for the score test of Section 1,
including those that would lose log likelihood.

For iteration choose a public dyadic 0<delta<=1/8,
inverse polynomial in N. To round a proposal, use
L a power of two >=64 h |G|/delta. Give each letter
integer count ceil(L q^*(g))+1 per row, then normalize.
This gives a positive policy Q' with Q'(W)>=
q^*(W) exp(-delta/32) since a row total is <=L+2|G|.
Keep the rounded policy alone, not the growing product
memory. Try its exact score too. One can choose the
smallest such L. Proposal and update bit lengths stay
polynomial: a common denominator of a word distribution
is a product over all its public rows, forward and
backward probabilities use subproducts, and all N
conditioning denominators may be cleared once. The next
stored policy has the prescribed count bound regardless
of the old denominators.

For a proposed Q' compute F(Q)-F(Q') to absolute error
<=delta/8. This uses polynomial precision: split positive
rationals into powers of two and mantissas in [1,2], then
use ln z = 2 sum_(j>=0) y^(2j+1)/(2j+1),
y=(z-1)/(z+1), |y|<=1/3, also for ln 2. Bound the tail
by a geometric sum, allowing for the polynomial-size
exponent. Take an update when the estimated decrease
is >=delta/2, using public ties. Every update decreases
F by >=3 delta/8. Stop after a failed turn, or after
at most ceil(8 h ceil(log2 |G|)/(3 delta))+1 tests of
the update condition. At a stop without a word the
current policy obeys (203.1), and for **every** proposed V,

    G_V + d(R_Q || R_(Q')) < delta.                            (203.5)

Indeed insert S=R_Q into (203.2) with Q' as reference.
The actual decrease is E_S ln(Q'(W)/Q(W)) plus that
last divergence. Rounding reduced the expectation
compared with (203.4) by at most delta/32. A failed
decrease test places it below 5 delta/8 for the sum
using Q'. In particular for the unchanged memory both
the row gain and the average divergence of the full
one-input conditional word laws must be small.
For other memories the first term can be negative;
(203.5) constrains their **sum**, not each separately.

## 4. A test not tied to local improvements

For any published h-letter policy Q with positive hits
and any deterministic V, take its posterior R_Q and
the above fitted policy q^* (without rounding). Try the
following deterministic comparison as well. Split words
into paths on a **constant** number of other starting
points, by their joint address state at one or more
fixed cuts, retaining polynomially many cells. More
generally take polynomially many cells recognized by
polynomial-state deterministic machines, required to
form a partition. For each cell with positive q^* mass
compute the conditional score by the same transfer with
the cell machine. Test a real word by conditional means
if it passes. Cells may themselves be chosen using
the current table and the fitted policies.

For a partition variable C=C(W), the following exact
lower bound explains when this works. Let S=R_Q, let
q be q^*, and write s_c,q_c for the cell masses. For
s_c>0 set

    D_c=d(S(.|c) || w x q(.|c)).

This accounts for a possible change in the x marginal.
The divergence chain rule gives

    sum_c s_c D_c = I_V(S) - d(s || q_C).                        (203.6)

Here the last divergence refers to the **cell** laws.
The product law w x q(.|c) gives the correct endpoint
event probability at least exp(-D_c) because S(.|c)
is supported on that event. Thus it suffices to find
a partition with the right side <=ln(128/65).
Every term on that side is computable by contractions
and scalar logs. Fixed cells on many distinct cuts
need not be carried permanently in the next memory.
One may also combine several tests within the fixed
product-width allowance. In particular a discrepancy
that is large on a retained partition is subtracted
from the cost of forgetting the address, even when
the new row law has almost no local gain.

## 5. Remaining obstruction

The hit and the stall inequalities hold for every rival
call, not just for initially uniform addresses. If the
needed calls succeed, Q198's exact deterministic compiler
and identical full-word conclusion apply without using
any new security premise. I have not proved that every
stall admits a low-cost fit or sufficiently informative
polynomial set of cells. No positive bound on the mean
score follows from mere stationarity of the updates.

## 6. Small arithmetic check

[Check](check_address_fit.py), [record](address-fit-results.json).
From the root on 146675c plus drafts, Python 3.14.4, standard
library, deterministic:

    python3 -B experiments/20261219-xio-direct/check_address_fit.py

Enumerate the 1,089 words over no-op and two noncommuting
CNOTs at lengths two through six. Take weights proportional
to one plus the input index. Test the one-state fit and
a partition by two probe addresses halfway through. The
probabilities are rational; logarithmic identities are
checked to tolerance 1e-10. At length four the cell
subtraction changes 1.05307 nats to 1.02238 nats, still
above the sufficient threshold. Direct best-cell agreement
3698/6561 nonetheless exceeds 65/128. This illustrates the
value of checking the score even when the sufficient tests
fail. It is not a general convergence check.
