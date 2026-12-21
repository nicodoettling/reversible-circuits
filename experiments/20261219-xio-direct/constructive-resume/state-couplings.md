# Q199: coupling and choosing the next state's price

Role 2 on 146675c with direct drafts.
[Q199](../selector-chains.md), [checkpoint](chains-checkpoint.md),
[block frames](block-frames.md), [Q198](../whole-history.md),
[contract](../plan.md). **Unconditional bounded-width
procedure and loss bound; the unrestricted loss bound is
open.** No assumption. The procedure here stays with the
original Q198 positive score and Q199's box, including
the one-sided terminal test.

The point is that one can propagate a **law of prices**
through the cuts even if the state names of the responses
are changing. The memory for that law can have a fixed
width m, not m times the number of letters at each new
cut. I give both a local information accounting rule
and a causal procedure actually choosing the shared
prices. It is not necessary to run an optimizer on the
argmax indices of a hidden graph.

## 1. A local rule for transmitting changed histories

Use time t=1,...,T for trials, j=0,...,h for physical cuts.
Use Q199's graph convention and positive distinct-wire NCT
letters G with no-op, rightmost gate first in products;
N=2^n, h>=1 a fixed polynomial source bound, deterministic
table-only choices with public ties. A process at cut j has
reference Markov law Q on **states** a_t, with prescribed
initial distribution and kernels K_t(a'|a). Emissions at
time t are deterministic functions of the state and public
history, learned below. At cut j+1 use reference Q' with
kernels K'_t(b'|b). These are not assumed stationary.

At one fixed letter g consider a stochastic routing
W_t(b|a). The desired output marginals from any input
law with state marginals p_t are p_t W_t. It costs
nothing to reassign different labels to the same current
price. The question is whether the routed marginals
have a low-information realization at the **next**
process. All calculations here are on a fixed public
history. No replica of the state law of a true sequence
is needed in the algorithm.

Suppose that for each t<T there is a kernel
J_t(b'|a,b,a') satisfying

    sum_b W_t(b|a) J_t(b'|a,b,a') = W_(t+1)(b'|a'),              (R1)

    sum_a' K_t(a'|a) J_t(b'|a,b,a')
                        <= C_t K'_t(b'|b),                       (R2)

where C_t>=1. Require (R1) for supported a' and (R2)
for supported b at a. Also require q_1 W_1 <= C_0 q'_1
entrywise for the two reference initial laws.

Then **every** supported alternative R at this cut has
a law R' at the next cut with those routed marginals and

    d(R'||Q') <= d(R||Q) + sum_(0<=t<T) log2 C_t.                (R3)

Indeed given an entire input history draw b_1 from W_1
and successive b' by J_t. Its conditional time marginals
are W_t by (R1), even given that entire history. Under
the reference input the output law is dominated pointwise
by Q' times the product of the C's: condition on the
observed past outputs and the input through a, then
the next input still uses K_t, so (R2) applies. For
alternative input the divergence of the **joint** law
from the joint reference is exactly d(R||Q) since the
same channel is used. Discarding the input cannot
increase it (group terms and use convexity of x log x).
Changing the output reference to Q' adds at most the
displayed log ratio. This proves (R3), including zeros
by support. The output need not be Markov; (C2) in
the checkpoint lets one re-Markovize it.

For fixed kernels and bounds these are linear checks
in the flows W_t(b|a) J_t(b'|a,b,a') and W. In particular
one can verify proposed rational channels without
optimizing over long word histories. No equality of
the **unobserved** trajectories from different cuts is
being assumed. Letter-dependent W and J are allowed;
only one letter per physical transition occurs on a
fixed path.

**Cases.** With fixed state within a block and independent
uniform refresh between blocks, a fixed permutation of
the labels within each block (changing at refresh times)
gives C_t=1: at a refresh set b' by the new permutation
of a', otherwise keep b. Thus even a new permutation
every trial costs no information under an independent
uniform reference every trial. This example transmits
distributions, not a way of forcing any one deterministic
sequence to be frequent. More generally arbitrary routings
constant within a block work with C_t the maximum output
density relative to the next reference at refresh and
one elsewhere. In particular a load of at most k input
labels per output under equal-width uniform refresh
costs only log2 k per block. The price of a change is
not the size of the whole previous history.

## 2. A second rule with no dependence on the number of cuts in the information cost

For the version below use S equal time blocks and allow
**any** routing W constant on each block. Let every
reference have uniform independent initial label in each
block, kept until the next boundary. At the root one
label suffices. Inductively route the starting distribution
in each block by the chosen letter's W, independently
of what occurred in other blocks. There is a reference-
supported process with the resulting block marginals
whose divergence from its reference is at most

    B=S ceil(log2 m),

where m>=2 bounds the width. Just take the independent
product of the new marginals: the joint law of different
blocks is not used. This **resets** rather than sums
the information charge at the cuts. It does not work
for arbitrary rapidly changing labels under a sticky
reference. Equation (R3) is an alternative when a
more structured reference is useful.

## 3. Price the *grouped* requests

For each physical transition i=j+1<h maintain a family
of nonnegative arrays A_(a,g,l) with one layer for
each g and the D0=N^2 physical entries l. At the start
every g,l column is initialized to q_1(a), the initial
reference probability at j. The g index is **not**
a part of the state at j+1. In a trial t let

    D_(a,g) = (A_(a,g,l))_l,
    Phi = sum_(a,g) ||D_(a,g)||_1.

All arrays and choices below are separate for each
physical transition. Subscripts t and i are suppressed.
Insert D_(a,g) divided by its l1 norm into the next
price menu (zero on an empty row). Do this at all
transitions before the one common box game. On
price exit the labels at the preceding cut use a
price u_a in its Z, starting with c at the root.

For each g take a routing W^g from a to the available
next labels b. Compute

    D'_b = sum_(a,g) W^g(b|a) D_(a,g),
    u'_b in argmax_(z in Z_(t,i)) <D'_b,z>.

Use zero on empty groups. These u'_b are the actual
emissions at the next physical cut. At that cut repeat
the construction with its own arrays. There is no
dependence of an inserted direction on these new
emissions. The assignments may use disclosed prices
and u_a as long as their information cost is accounted
for. Section 5 gives concrete rules.

Use the array update of Q199 with the reference kernel
on states a, but this time with increment

    Delta_(a,g) = L_g u_a - sum_b W^g(b|a) u'_b.

In particular **the same** W used for the next marginal
is used in the pricing increment. Entries are in [-2,2].
Let H be the support function of the disclosed price
set at cut i. Measure the nonnegative pooling loss

    Gamma_(t,i) =
      (sum_(a,g) H(D_(a,g)) - sum_b H(D'_b)) / Phi.              (R4)

Subadditivity proves its sign. The measured price
can only improve if instead using

    max(0, [sum_(a,g)<D_(a,g),L_g u_a>
             - sum_b H(D'_b)]/Phi - sigma_(t,i)).

Indeed each normalized original demand was **itself**
listed, so (199.2) applies individually. Either way
the potential update satisfies

    Phi_next <= Phi (1+eta(sigma_(t,i)+Gamma_(t,i))).            (R5)

To verify this, expand the update, sum over all new
states and use the exact choice of u'_b. This is why
the error due to many requests sharing one state is
a measured scalar, not a price for choosing one of
their hidden trajectories. There is no factor |G|
multiplying this scalar. It would be incorrect to
insert only D'_b and then apply (199.2) to each
D_(a,g) separately.

## 4. Guarantee for the actual procedure

Let B bound the bit divergence of the routed process
at every cut, using either (R3) with the full chain of
costs or Section 2. Let

    eta=1/(128h),   b0=B+2n+ceil(log2 |G|)+1,
    T >= 256 h b0 / eta,

rounding up to an appropriate multiple for equal
blocks. The bit bound can be fixed in advance. Use
the positive Q199 price game, not a signed enlargement.
All arrays for all trials refer to a public history,
not one using a random trajectory in a game call.

On an all-price exit, for any genuine word let p_(t,j)
be the routed state marginals at j. Define

    x_j = (1/T) sum_t sum_a p_(t,j)(a) u_(t,j,a).

Then x_0=c. For each of its fixed letters g at i<h,

    L_g x_(i-1) - x_i <=
        mean_t (sigma_(t,i)+Gamma_(t,i)) + 4 eta
                                          + b0/(eta T)          (R6)

entrywise. Indeed the initial potential at a transition
is |G| D0. Retain the single g,l column of its final
expansion in (R5), then apply (C1) using the routed
process at the **previous** cut. Its time marginal
applied to W gives exactly the next marginal, by
construction. This proves (R6). Even if the routed
law depends on the price history, the comparison holds
after the history is fixed. No successful trajectory
of an unknown process has to be identified.

Pair with the corresponding true s_i, nonnegative
of l1 mass one. At the last step use (199.2) at b
for every current penultimate emission, then average.
The initial <c,f>=1/2 thus implies

    sum_(i<h) mean_t Gamma_(t,i)
      >= 1/2 - 1/64 - h (4 eta + b0/(eta T)) > 3/8.             (R7)

This differs from a loss certificate only on unknown
intermediate graphs: **all** terms on the left can be
calculated from the arrays and the disclosed prices.
The aggregation is width m at every cut. It uses
O(h m |G|) ordinary directions each trial and polynomial
bit lengths under Q199's grid. Rational routing and
reference kernels use a polynomial-bit public cap;
multiply their denominators into a common denominator
per trial for the arrays. Maxima and comparisons do
not increase precision. Phi_1=|G| D0 and all factors
are in [1/2,2]; there is no need to evaluate logs
in the updates.

## 5. Choosing assignments causally

One explicit fixed-width procedure is as follows.
Take S polynomial in n, use Section 2 and W constant
per block. At the first trial in a block, after prices,
choose a maximizing price separately for every D_(a,g).
Collect identical selected prices, weighting them by
the sum of ||D_(a,g)||_1 in their group. Use the m
heaviest groups as provisional centers. If there are
at most m groups, all are kept. Assign each request
to an available center maximizing its pairing with
the request, breaking ties by a fixed rule, and freeze
these assignments until the next block. In *every*
trial recompute the actual u'_b by the aggregate rule,
not by fixing the original center. This is a legitimate
public process; reference states refresh uniformly at
a boundary whether or not a group was empty. Empty
rows do not create an undefined maximizer.

Here are two quantitative guarantees.

* At assignment time the loss is at most twice the
  omitted request mass fraction; exactly zero if all
  groups fit. Indeed the provisional choices already
  achieve this by the price box, and reoptimization
  improves the total. For later trials in the block
  one may compute the exact new (R4), even if none
  of the original price vectors still occurs.
* At any trial let v_e be a normalized nonempty demand
  for e=(a,g), with weight w_e=||D_e||_1/Phi. For
  each group choose any l1 unit-ball center h_b.
  Then

      Gamma <= 2 sum_(e,b) w_e W_e(b) ||v_e-h_b||_1.

  Compare to selecting a price best on h_b and use
  the two Lipschitz bounds for the support and that
  price. This permits assignments before the game,
  and permits all the maximizing prices to change.
  It is enough for the accumulated mean weighted
  distances over all cuts to be <=3/16. One can
  replace the l1 distances by widths over the **actual**
  price differences, using the same comparison proof.

For another concrete version use sticky independent
references as in Q199 Section 4, with state names
1,...,m. Allow deterministic assignments to change at
any times, not just fixed blocks. On an input law with
expected number of changes r, pushing each label a
to W_t(a) produces an output law with expected number
of changes at most

    r + sum_t Pr[W_(t+1)(a_t) != W_t(a_t)].

This is just inclusion of events. Bound the second
term by the number of relabeling times, or the sum
of their actual mass bounds. Starting with a constant
root, one may therefore reassign at a total of R
times **summed along the physical cuts**, including
just those of the selected letters. Relative entropy
from each sticky reference is bounded by the cross
entropy, at most

    ceil(log2 m)+R ceil(log2(mT))+2

since no-change probability is at least 1-1/T.
Choose any polynomial R in n and B large enough
before setting T, for instance (n+1)^2(R+1)
eventually for the polynomial parameters. One may
thus reassign online after observing a large current
pooling loss, up to a public counter. This argument
does not allow a free different partition each trial.

The certificates are complementary: (R7) uses the
actual response choice in the current pricing process;
[block frames](block-frames.md) can test transfers
after timing is known and allow signed changes of
coordinates. In particular a passage from m |G|
requests to m states does not require literal
trajectory duplication, but for unrelated exposed
requests its error has not been bounded by a small
constant. The first open step is to force small
accumulated pooling loss, or to use the disclosed
large-loss groups in another extraction. All searches
return only real positive words when the game succeeds.
If they succeed on every required rival contest, Q198
gives the identical-word B conclusion with the
original all-tapes and comparison requirements.
This note does not prove that premise of the transfer.
