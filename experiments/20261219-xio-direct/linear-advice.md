# Q201. Nonlocal readings of hidden information without a joint table

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q198](whole-history.md), [Q199](selector-chains.md),
[Q200](advice-factors.md), [interior caps](
constructive-resume/history-frames.md).
**Author algorithm and conditional transfer.** The product
restriction in Q200 can be removed entirely for local reads
by allowing more trials. More generally the hidden choice
can assign probabilities using dense linear measurements.
The required small loss on some path is still open.

## 1. Same positive word even with large interior caps

Use the Q199 box game with N=2^n, a fixed polynomial source
bound h>=3, n-wire positive distinct-wire NOT/CNOT/Toffoli
letters and internal no-op, rightmost gate first. Shorter
h can simply be enumerated. The graph pairing is a sum on
N^2 entries; the initial and final weighted graphs f,b and
root price c depend just on the table and on one reached
Q198 rival law. Write s_0=f,...,s_h=b for the nonnegative
l1-unit graphs along any genuine path with L_(g_i) moving
columns. The only required sign at the exit is positive.

Choose a public integer A>=1 polynomial in N. Use mass cap
A on each transition except the last, whose cap remains
one. By the interior-caps observation, the **complete**
path mass is still <=1. Indeed the reached amount on every
edge is at most that edge's mass even at a node sending
out more than it received. Errors are still charged once
per node, so (198.3) applies. Thus a fit still supplies
one literal word of length <=h and score >=1/64, not a
word with score paid down by A. In Q199 Section 1 take
gradient bound 2hA instead of 2h in the step size and
iteration count. A mass response still uses one favorable
edge per stage or none. The same additive tolerance works.
On a miss in trial t the slacks satisfy

    A sum_(i<h) sigma_(t,i) + sigma_(t,h) < 1/64.               (201.1)

Use H_(t,j) and Z_(t,j) from Q199, with zero included at
all non-root cuts. The test on the last b only needs its
ordinary unscaled bound.

## 2. A linear memory at each cut

Take public integers W,U>=1 polynomial in N. Set

    A=8 N W U,       T=(128 h N W U)^2.

Allow each j=0,...,h-2 a polynomial number of rules. A
rule uses D=poly(N) real coordinates. For each trial:

* Before the prices the rule provides a polynomial list of
  rational features phi_a in dimension D. This list can
  depend on the complete public past.
* After the prices it selects a subset I of the list and
  for each selected a chooses a price u_a in Z_(t,j) or
  its rational convex hull. Require sum_(a in I) ||phi_a||_2
  <=W. A rational upper bound suffices. All these choices
  are public. The rule and all its data have bounded
  polynomial work and bit costs in N.
* For the proof only, one may later choose **any** fixed
  vector theta of norm <=U. The resulting coefficients
  p_(t,a)=<theta,phi_a> on the selected indices must be
  nonnegative and have sum <=1 at each t. Define

      u_t(theta)=sum_(a in I) p_(t,a) u_a.

  Missing mass is put on zero. At the root just use c with
  unit coefficient. No algorithm is being given theta.

Here is the update, separately for every g at i=j+1. Keep
one D by N^2 matrix R, initially zero. Before pricing insert
as directions at i

    v_a = (R^T phi_a) / ||R^T phi_a||_1

for the **entire** list, interpreting zero as zero. They
are signed directions but do not require negative emitted
paths. On a miss take q_a maximizing on v_a in Z_(t,i).
After selection set

    Delta_a = L_g u_a - q_a,
    R <- R + sum_(a in I) phi_a Delta_a^T.                      (201.2)

No covariance inversions are involved. Each increment has
Frobenius norm at most 2 N W. Its scalar product with the
old R is at most

    sum_(a in I) sigma_(t,i) ||R^T phi_a||_1
             <= N W sigma_(t,i) ||R||_F,

using (199.2) on each normalized direction. Therefore
after T misses

    ||R||_F <= 2 N W sqrt(T) + N W sum_t sigma_(t,i).

For example majorize the next norm by
sqrt((||R||_F+N W sigma_(t,i))^2+(2 N W)^2) and induct
using the triangle inequality. Every feature is public and
bounded in bit length. Over T steps denominators of the
additions can be cleared by multiplying one common
denominator per step; box pricing rounds independently as
in Q199. Only polynomial bits are needed. Do not feed
unbounded rational numerators back into the feature rule.

Multiply (201.2) on the left by theta^T and test on the
actual s_i, of Euclidean norm <=1. Since the q_a mixture
has support bounded by H_(t,i), with the true g_i this gives

    mean_t <u_t(theta),s_j>
       <= mean_t H_(t,i)(s_i)
           + N W U (2/sqrt(T)+mean_t sigma_(t,i)).               (201.3)

The comparison is simultaneous over all theta satisfying
the stated restrictions. Neither R nor theta is ever read
by the printed word.

## 3. Application and accounting

Define e_j as the mean loss H_(t,j)(s_j)-<u_t(theta),s_j>
of any one such rule and theta at j. In (201.3) each rule
may be chosen retrospectively, separately at each cut. Use
b on the final transition without scaling. Summing and
using (201.1) shows that every true path on an all-price
run obeys

    sum_(j<=h-2) e_j
       >= 1/2 - 2 h N W U/sqrt(T) - 1/64 > 3/8.                (201.4)

This uses N W U<=A and charges the weighted slacks **once**
across the cuts. Hence it suffices to realize loss <=1/(4h)
per cut on some path for each required call. The number of
trials is generally polynomial in N rather than n. The
Q198 choice of q votes, physical assembly, length saving
and complete-word comparison do not change. There is no
dependence of the printed length on the number of trials.

**All small reads with arbitrary overlaps.** Take every
set S of k or fewer of the h tape positions as in Q200,
with k=floor(C n/ceil(log2(n+2))). Index coordinates by
(S,assignment); give their unit-vector features. This is
a polynomial list in N. After prices choose any one S,
select its entire assignment block, and name replies for
all assignments. Set W equal to the largest block size,
U to the number of sets. For any one tape, theta can
have a one on its actual assignment in every block and
zero elsewhere. This is a legitimate retrospective choice
**even when the sets together form a complete graph**.
It does not matter that this larger relaxation also allows
inconsistent local guesses. No joint factor computation or
tree certificate is required. Nor is the tape length a
memory bound: any fixed polynomial in n, including an
auxiliary record of polynomially many gate statistics,
works at these read sizes.

**Dense readings.** One can also put a hidden graph s_j
itself in theta together with a constant coordinate.
For example, offer two features (1,d)/2 and (1,-d)/2 for
any proposed d in [-1,1]^(N^2). These yield weights
(1+<s_j,d>)/2 and (1-<s_j,d>)/2. A list of alternative
pairs may be offered; only one pair need be used. More
generally for a fixed positive integer k one can include
tensor powers of s_j through order k. Their array sizes
N^(2k) and norms are affordable. This covers any
polynomial list of bounded-degree probability functions
in the entries of the hidden graph with bounded coefficient
costs. The features need not correspond to a small list
of gate positions.

**Limit.** The proof does not give a maximum selector from
access to these linear probabilities. It also does not
permit inserting a new feature for a test chosen from the
current prices *after* pricing. A public list covering
those tests, or an approximation with charged error, is
needed. Enumerating all previous price assignments as
features can exceed the allowed dimension. The number of
features and W,U have to be fixed polynomial caps; choosing
one independent coordinate per trial in the above T formula
is not a valid general construction.

## 4. Small arithmetic check

[Check](check_linear_advice.py), [record](linear-advice-results.json).
From the root on 146675c plus drafts, Python 3.14.4, standard
library, no randomness:

    python3 -B experiments/20261219-xio-direct/check_linear_advice.py

For every hidden binary tape of length five, the update used
every pair of positions five times. The matrix evaluation
agreed with directly adding the chosen errors in all 1,600
cases. Two dense linear readings per trial gave 200 further
checks on four possible unit vectors. Both tests verify the
sign of the cross term under specified price replies, not the
existence of a successful sequence of measurements.
