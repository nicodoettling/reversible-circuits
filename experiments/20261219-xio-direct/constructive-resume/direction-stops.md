# Q196: realize a missing direction by an actual prefix

Role 2 on 146675c with direct drafts.
[Bounded-price checkpoint](direction-checkpoint.md),
[Q196](../direction-flow.md), [cut starts](cut-starts.md),
[Q186](../uniform-word.md), [contract](../plan.md).
**Constructive failure alternative.** This produces actual
prefixes close to a useful missing direction and to a genuine
trajectory at the same time. It does not imply a long enough
advance or an unrestricted solution. No assumption.

Keep all parameters and conventions of the checkpoint. In
particular h=2^(3r), p=2^(-floor(r/2^28)), r=floor(beta n),
0<beta<=1/128 a fixed rational, and all time bounds poly(N)
at fixed exponents. Write P_w for forward transport, b for
the last-bit sign and f for the balanced Q186 target. All
distances and norms use uniform probability on N=2^n sites.

## 1. Statement

Use the modified fit (A). On a miss use (B), not an arbitrary
rescaling of a Q196 least-squares residual. There is a
deterministic polynomial-size list of records

    (i,v,w),    1<=i<h,   ||v||<=1,    length(w)<=i,

with w given by a literal chronological prefix including
no-ops as needed. For every recorded direction,

    D_i(v) > p/(16h) > sigma_i,     ||P_w f-v||^2 <= 1024p.      (1)

Here D_i is exactly Q196 Section 4 for the new prices.
In particular it is permissible to use **all** the recorded
directions in the next fit. The prefix w is public and need
not be a prefix of any genuine spelling.

For **each** true path with signs s_i some record satisfies

    ||s_i-v||^2 <= 1024p,      ||P_w f-s_i||^2 <= 4096p.         (2)

Consequently there is a continuation of that very prefix w
attaining signed score >=1-2048p, by the true remaining
letters. The algorithm is not given those letters or the
choice of record. This is stronger than finding a violation
at a direction unrelated to a true trajectory, or asserting
that some unknown prefix is good. Neither (1) nor (2) says
D_i(P_w f)>sigma_i; the margin in (1) is much smaller than
the allowed distance. Keep the two separate.

The idea is to propagate the **dual** vectors by positive
transitions, with an extra stopping option on a slightly
larger ball. Match their means, not each edge. Almost all
the variance budget is already used by the initial alignment
in (B). This bounds the error at the first unrepresented
portion, even if individual transitions branch repeatedly.

## 2. A positive propagation of the prices

For each price z_(i,a) use two states with labels
+z_(i,a) and -z_(i,a). Include zero; this does not change
the support function H_i, and the terminal hull is {0}.
Begin at z_(0,1) with positive orientation. At a live
state labeled x at cut i-1, a chosen letter g asks to
send y=P_g x to the next cut. Write C_i for the symmetric
hull there. Put

    R=1+p,                  delta=p^2/(1024h).

Construct a transition with the following outcomes:

* Live labels in C_i's defining list, of total probability
  1-lambda, barycenter conditional on continuing q in C_i.
* A stop of probability lambda, with label R v, ||v||<=1.

The mean label differs from y by <=6 delta. When lambda>0,

    D_i(v) >= <y,v>-H_i(v) > lambda p.                          (3)

The first inequality uses the two orientations and the
absolute value; a zero predecessor can just propagate zero.
On reaching h even the live outcome ends the process and
has label zero. An ordinary stop is indexed by the cut,
the previous oriented state, and g. There is at most one
stop record per such triple.

**Construction and bits.** In order on the grid
l=0,delta,2 delta,...,1 (delta is an inverse integer),
approximately project y onto (1-l) C_i. Keep a convex
combination q with d=y-(1-l)q satisfying

    max_(q' in C_i) <d,(1-l)(q'-q)> <= delta^2/8.               (4)

The maximum uses just vertices. Starting at zero, if the
test fails move with fraction delta^2/32 toward a best
vertex. The squared distance decreases by at least
delta^4/256 by expansion using diameter <=2. The combination
weights, stored explicitly, remain rational with polynomial
bit lengths. For l=1 the test is automatic. No real-valued
projection or subsequent numerical equality is needed.

At the first l with ||d||<=l R+delta, stop the grid scan.
This occurs by l=1. If l=0 take lambda=0 with that q.
Otherwise use the **preceding**, unsuccessful grid point
lambda=l-delta and its q,d. We have

    lambda R + delta < ||d|| <= lambda R + 5 delta.              (5)

For the upper bound reuse the successful q at the preceding
scale, costing <=delta more. Condition (4), expanded against
that competitor, puts our squared distance at most
delta^2/4 above its squared distance. This proves (5)
since R<=2 eventually. Choose v=d/B with rational
||d||<=B<=(1+delta/8)||d|| by bisection. The claimed drift
follows from (5). Moreover, by (4),

    <y,v> - (1-lambda) H_i(v)
       >= (||d||^2-delta^2/8)/B > lambda R.

Indeed ||d||>delta and lambda R<=2. Subtracting
lambda H_i(v)<=lambda gives (3). For lambda=0 with
an unsuccessful grid point, the same drift bound applies
with no stop. The grid and all precision costs here are
polynomial; in particular this is a construction even
when the support maximizer of the old pricing is not unique.

## 3. Stop without a per-cut variance charge

Allow any choice of letters based on past and current
labels and all past letters, before drawing the next
transition. Carry alongside the random label X the
actual transported sign F of the prefix selected so far.
Their inner product is preserved by moving both by the
same letter. Taking the conditional expectation over the
price transition costs at most 6 delta because ||F||=1.
Freeze both coordinates on stopping. Initially the inner
product is rho>1-65p. At the end take V=v for a stop
and zero on live terminal mass, so X=R V. Thus

    R E <F,V> >= rho-6h delta,
    E ||F-V||^2 <= 2-2(rho-6h delta)/R <= 134p.                (6)

In particular this holds on the fixed sequence of letters
of **any** word. Nothing conditioned on a rare state
has been asserted. Small stops (lambda<1/(16h)) have
total probability <=1/16, by summing their actually
reached masses. Live terminal mass has probability <=134p.
If the word is genuine, the only menu member
at h is its final sign b, with price zero, and (4)-(5)
give v in the direction P_g x since C_h={0}. Now
||P_g x|| may exceed |<P_g x,b>|, so use the scaled bound

    |<b,v>| <= sigma_h / ||P_g x|| <= sigma_h / delta           (7)

at a positive stop, using (5). This is o(1) by (B) and
M >> h/p. Hence terminal stops cost at least 1/2 in
squared error eventually. We will not rely on any
unscaled bound for <b,v>.

Equivalently, one can bound the entire terminal probability
without the denominator: whatever the true word, if
its actual last sign is b, the conditional alignment just
before the last price update is <=sigma_h for every
live state, since the *chosen last letter* sends the
true penultimate sign to b. Total available alignment is
near one and even stopped labels have norm <=R. This
also excludes substantial terminal mass. Both arguments
use the special listed final direction, not a purported
identity of arbitrary computed middle signs.

## 4. Finding the actual prefixes, not just price labels

Call a stop eligible if i<h and lambda>=1/(16h). Mark
none initially. Optimize the probability of hitting an
unmarked eligible stop, over choices of letters up to
the first stop. This is a finite **maximization of
probability**, not of the unknown score. Backward
recursion with the present label as state is exact:
each available letter specifies the probability of
immediate reward plus the weighted future optima.
One deterministic choice per state and time suffices;
an arbitrary history cannot improve those conditional
maxima.

While the optimum is >=1/4, fix the maximizing policy.
With E the event of such a hit,

    E_policy [1_E (1024p-||F-V||^2)] >= 256p-134p > 0.

Select one successful trajectory of positive payoff by
successive conditional expectation. For fixed choices
already made, the term ||F||^2=1 is known, the term
||V||^2 depends only on the stop, and <F,V> needs a
single physical address run through the same letters.
The remaining policy depends only on the label, not on
that address. Use ordinary graph sums and the known
prefix permutation for these sums. Fix the stop and
the **actual** word just obtained as a new record;
mark that stop. This takes at most twice the number
of node-letter pairs plus the zero modes. All path
sums are polynomial-bit rationals by clearing edge
denominators once in the acyclic graph. The error
criterion is on the terminal **table**, not the
realization at a randomly selected address.

At termination every fixed word hits an unmarked
eligible stop with probability <1/4. For a genuine
word the exceptional probabilities are now bounded by

    1/4 + 1/16 + 268p + 134/1024 < 1

eventually: unmarked, small, terminal (including
continuing to zero), and ||s_i-v||^2>1024p by (6).
On the remaining positive probability the same v
has a marked witness from the search. Triangle
inequality proves (2). The bound on sigma_i in (1)
follows from (B) and M>1040h eventually. This is
a simultaneous, deterministic list theorem; no union
bound over exponentially many genuine paths is taken.
One may keep probabilities and the entire graph
internally, but the useful candidates are ordinary
prefixes, not a simulator for a missing sign.

## 5. More than one starting prefix, one price family

A useful way to exploit the list is to **pool** multiple
suffix searches. Suppose supplied polynomially many
literal prefixes w_a with specified starting cuts j_a<h,
and F_a=P_(w_a) f. Put one special source per prefix at
that cut, with incoming mass theta_a, the theta's on
one probability simplex across *all* starts. Each
source emits like a Q196 node into the ordinary next
layer; no other edge can enter it. All other internal
nodes are shared. Place special sources alongside ordinary
nodes, not instead of required successor menus. The
boundary at h remains b. Use the same cap M on total
emissions at each absolute step and the same sum of
residual norms.

Unfold first choosing the source with its theta mass,
using w_a before its emissions and transporting its
residual back by that prefix. The weighted initial sum
is exactly sum_a theta_a P_(w_a)^T F_a=f. Terminal
absolute mass is still <=M, since every source has at
least one step left. There is no multiplication of
the prefix count into the price. Each sampled path
still fits h, since length(w_a)<=j_a. In (A), minimize
over theta too. This replaces rho by

    min_a <z_source(a),F_a>,

with sigma maximizing also over the special parents
of each layer. The norm bound D is unchanged. Hence
either one prints a successful Q186 word or **every**
source price is aligned as in (B). This is not a
separate near-optimality assumption per start.

The price transition construction applies to each of
these starts. In the marking loop maximize also over
the initial source, outputting the whole prefix in
each record. Bounds (6) and the coverage of unmarked
stops now hold for every starting prefix and policy.
The number of *ordinary* stop names is at most
(2J_ordinary+h) |G|, independent of how many sources
were pooled. Only the very first step of a run can have
a source-specific name.

### A quantitative reuse procedure

For the exits below use squared error on **actual signs**,
so errors add as disagreement probabilities, not just
distances. If there is a continuation from some start
with final squared error e0<=1/8 from b, the argument
still gives some marked approximation (2) to that start
along its suffix. Indeed for any terminal stop (7)
gives |<F,v>|<=sqrt(e0)+o(1), so its squared error
is >=1/4 eventually; the exceptional terminal bound
can be replaced by 536p. The same continuation after
the new prefix therefore has squared error <=e0+4096p:
the symmetric difference of two disagreement sets is
contained in their union, and squared distance is four
times disagreement probability for signs. No clean
state or physical evaluation of v is needed.

This observation gives a concrete test for repeated
use with **polynomially many** prefixes. Fix any
constant C and l=floor(C log N / log |G|), logs in
the same base. Enumerate completions of length <=l
at every start before a new fit, checking the actual
score (terminate at >=4p). Use a fixed polynomial
ordinary menu bound on each pass. Keep every marked
ordinary stop and the actual prefix for it. For a
special-source stop keep the exact one-letter
extensions of the corresponding start instead of
a replacement from the marking loop. To bound list
growth, allow at most l consecutive such extensions
since the last ordinary stop or the root; reset this
count at every ordinary stop. The extension records
can just be all g choices even if not marked. One
can retain separate copies of the same word with
different counts. The total number of starts in any
pass is bounded by

    (1+sum_(recent <=l+1 passes) #ordinary records)
                           (1+|G|+...+|G|^l).

Take at most min(h, floor(1/(65536p))) replacement
passes beginning with the empty prefix. Each successful
ordinary replacement adds <=4096p to e0. Exact
extensions add zero. Thus throughout this procedure
e0<=1/16 on a chain of useful replacements. A useful
chain finishing within l steps of h gives a hit by
enumeration. This is one way of using the result
without requiring a known probability on the true
letters.

More explicitly, along any maintained prefix and
continuation of error <=1/16, simulate its **fixed
letters** in the price process for the proof. If the
probability of an eligible ordinary stop at distance
>=m>=2 is >=1/2, there is a marked replacement advancing
at least m with the stated error increment: subtract
1/4 and 134/1024 as in Section 4. If not, (2) still
permits a shorter replacement or an exact extension
unless the consecutive-extension budget is exhausted.
In particular advancing by at least
ceil(2^18 h p) at each such step suffices within the
pass budget, as does any sequence with adequate
cumulative advances. This is a condition on depth
of the positive stopping process, not an assumption
about a new distribution.

## 6. Limits

If all menus are zero in the middle, there is no reason
for the stopping process to wait. It can stop essentially
at the first letter. Even the strong alignment in (B)
is not a proof of long progress. Terminal exclusion, in
contrast, critically uses the **true** remaining score;
for arbitrary words all probability could reach h. The
algorithm never needs to know that score.

This is a way of obtaining genuinely useful partial paths
**from the failure alternative** rather than just adding
unpriced unit vectors. It is not a general bound on
coverage of a long path. The companion [short-source
version](source-stops.md) removes one of the two budgets
in Section 5: cumulative distance loss over all steps.
It still needs a bound on consecutive unpooled branches.
No hardness or security premise enters either version.
