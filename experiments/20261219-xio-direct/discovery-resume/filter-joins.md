# Recode a true path between bounded-width filters

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](filter-joins-checkpoint.md), [Q186](../uniform-word.md),
[Q187](../word-filter.md), [Q188](../word-marginals.md),
[color flows](color-flow.md), [joins](color-joins.md),
[December B](../plan.md). **Unconditional polynomial search and
alternative. Not an all-source utility theorem.**

The object to improve here is the weight of an actual word,
but we do not require the *same* word to carry it at successive
steps. At each step even the location of the useful rewrites
can depend on the unknown witness. The proof can use a
different component of the new fit for each old path. No
computation takes a supplied spelling as its preferred path.

## 1. Parameters and result

Use the Q186 constants

    0<beta<=1/128, r=floor(beta n), d=floor(r/2^28), p=2^-d,
    H=2^(3r), L=2^(floor(n/2)-5r), N=2^n.

Let U denote the **whole table** of the promised shear.
Positive NOT, CNOT and two-control Toffoli on distinct wires,
with unordered controls and a blank, form G. Write w in
execution order internally, rightmost gate first in products.
The score S is Q187's uniform last-bit correlation with U.
A true path below means that its permutation is U, not just
that |S|=1. The input promise supplies one such path of length
H after padding.

Use

    T=H ceil(log2 |G|)+n^2,   h_t=H+2Ht,   0<=t<=T.

Thus h_T<=2^(6r+O(log n))<L eventually. The time bound is
polynomial in N throughout, including polynomial in T.

Start at t=0 with one uniform law on words of length H. At t
have a polynomial list of full-support generators P_i of
length h_t and polynomial width. Keep just this list for
the next comparison. Try the Q187 exit on **every** law:

    mu_i = E_(P_i) S^2 >= 16p^2.                               (F1)

The same two-address contractions with the component state
and successive fixing of letters yield a word with |S|>=4p.
No endpoint constraint is imposed during extraction.

On failure run the fit in Sections 2-4. Either it returns
a fresh list of generators D_j of length h_(t+1) such that

    for every true w of length h_t and every i, some j
    and true v of length h_(t+1) satisfy
                     D_j(v) >= 2 P_i(w),                       (F2)

or it gives the common fractional obstruction (F7) below.
In the first case use the fresh list at the next step. In
the second, try the color exits below and give blank if
none succeeds. All tie choices can be public.

The number of rounds is bounded **without** any assumption
on the number of aliases of U. Start from any true spelling.
After each successful fit move as in (F2); after T such
steps one probability would be at least
2^T |G|^(-H)>1. In fact (F1) already succeeds if a true
word has mass >=16p^2 in one component. The search did not
have to identify the moving path. This is a maximum over
the components in the proof, not sampling an index in
the output law. There is no log(list size) debit per move.

## 2. A simultaneous lift for the unknown old word

Set q=max(1,floor(n/ceil(log2(|G|+1)))). Use a fixed integer
k>=1. The raw LP K_t contains the following finite data:

* for every ordered tuple of up to k+3 distinct original
  inputs, the unit trajectory flow through all letter
  positions from that tuple to its U images, with common
  letters within a tuple and no repeated current position;
* the joint distributions of the tuple's starting positions
  and literal substring on every interval of <=3q letters,
  with all intermediate positions determined by the substring.

Use the empty tuple too. Require common projections under
deleting/reordering tracked names, shortening an interval,
and onto the vertex and edge flows. Include occupancy:
conditional on any smaller tuple event (including the
substring), the masses for the possible preimages of any
further position sum to that event's mass. Already named
positions use just their known preimages. These are linear
equalities on unnormalized masses. All tables have polynomial
size because |G|^(3q)=poly(N) and tuple orders are fixed.
The same rule with any larger fixed order is valid.
Every true word has a deterministic lift. This is the only
realizability requirement. A general member need not be a
distribution of full paths.

Allow polynomially many old selectors i by taking a convex
combination of copies of K_t, one per selector. In equations
this means separate nonnegative, scaled instances r_i with
masses theta_i summing to one, homogeneous right sides.
Denote the aggregate lift by r0=sum_i r_i. A deterministic
lift can be assigned entirely to any one i. For a law P_i
let l_i(r_i) be the expectation of -log2 P_i on that
copy, using its one-step or block code entries. As made
explicit below this is a linear form even for a fractional
lift. Put

    old(r) = sum_i l_i(r_i),         r=(r_i)_i.                (F3)

## 3. Candidate joins and coordinate changes

Use all consecutive segmentations with block lengths <=q.
At each cut a chart chooses a permutation K_j of the n bits
given by a word of length <=q_j<=q. Allow q_j=0. The first
and last charts are identity of zero length, and the sum
of q_j over interior cuts is <=H. Charts can be taken from
all such short constant words. Also allow a polynomial menu
of **rules**, each returning such a word given at most one
current anchor position at that cut. The rule and anchor
name are part of the chart. The rule may use public tables.
Only the selected word, not the rule, must have length q_j
or less. For instance use a wire change or a controlled
letter selected by the bits of a tracked position. These
are changes to a proof spelling, not instructions evaluated
on individual inputs of the final permutation.

If the raw block from cut j-1 to j has permutation B_j, take
the emitted block to be a canonical word for

    V_j = K_j B_j K_(j-1)^(-1)                                 (F4)

of length raw length + q_(j-1)+q_j, padding as needed.
Find the first shortest word by enumeration through 3q
letters. In particular this recoding can identify many
literal substrings without prescribing their representatives
as raw inputs to the LP. The charts cancel, including
when chosen using positions of the unknown **raw** prefix.
Pad the remaining room up to 2H extra letters by trailing
blanks. This produces a word v(w) of the same permutation.
The permitted growth by 2H is **additive per round**, not
a factor per block per round.

For the emitted generator choose a tuple of at most k fixed
input anchors and track their positions under the emitted
prefix. Use one fixed tuple per generator, including the
option of no anchors. Its state update is deterministic
given the emitted letters. At a block boundary the positions
in the recoding of w are the raw ones acted on by K_j.
Thus each local joint table of starting state s and emitted
block v is computable **linearly** from the old LP: the
tuple, two chart anchors, and the substring suffice.
The next-state marginal agrees across the cut by projection.
There is no need to evaluate the raw rule given the emitted
word. A generator simply samples the entire next block
given its current state, then updates by that block.
In particular there are not unobserved chart choices whose
likelihood would need to be added when this generator is
used as an old law at a later round.

Fix a candidate consisting of this segmentation, the charts,
tuple and row laws D(v|s) for its blocks. Write l_D(r0)
for the sum of the expected negative logarithms of the
emitted block probabilities given the recoded states.
Include the fixed trailing blanks. This is linear on the
raw lift and equals -log2 D(v(w)) on the lift of w.
When used as an **old** law, evaluate that generator
instead on the actual literal blocks of the new raw path,
not on a second recoding, with its own tracked positions.
This proves the claim of linearity in (F3). Keeping
3q-letter marginal windows of raw paths matters here.

Let m denote the candidate without its probability tables.
If the aggregate lift is fixed, the minimum of l_D is

    H_m(r0) = sum_blocks H_2(emitted block | starting state)    (F5)

computed under the indicated marginals. Trailing blanks
have zero entropy. Use empirical conditional probabilities
(uniform at unvisited states). The identity follows by
nonnegativity of the conditional relative entropies, or
the weighted arithmetic-geometric mean inequality. No
joint generator with those marginals is assumed in the LP;
the fitted generator does reproduce them because the
emitted state update is deterministic. Minimize (F5)
over m by a shortest path over cuts and their charts,
carrying the cumulative q_j as integer budget. Each cost
uses only the adjacent charts. Try all input tuples. In
particular the number of complete chart sequences is not
charged in storage or in the information inequality.

The emitted word law has polynomial width even as a matrix
product on **literal** letters: remember the tuple and
the as-yet unprinted suffix of a sampled block, or factor
the block law by its observed prefixes. Its squared-amplitude
analogue is unnecessary. The score-bearing weight is the
actual nonnegative probability of a literal history.

## 4. Simultaneous pricing

Consider the game with a lift r and a candidate D,

    loss(r,D)=l_D(r0)-old(r).

For fixed r the best response is (F5) minus (F3).
The following finite algorithm gives a polynomial mixture
of candidates D_j and a lift r* for which

    max_r mean_j loss(r,D_j)
        <= min_m [ H_m(r0*) - old(r*) ] + 1/4.                (F6)

Weights in the mean may be nonuniform after support
reduction. See Section 6 for precision and size.

If the left side is <=-1, apply it on the deterministic
lift of w in selector i. Some j attains log gain >=1.
Its word v_j(w) is true by (F4). This proves (F2).
Otherwise, allowing slack for numerical comparison, the
same single lift satisfies

    H_m(r0*) >= old(r*) - 2       for **all** m.                (F7)

This statement permits every segmentation, chart sequence
and tracked tuple tried, not only those that won in the
computation. Thus an obstruction must pay for true endpoint
and local path constraints simultaneously with high code
cost for every recoding. A loss at an unrelated average
word of a pilot is not the alternative. The numbers 1
and 2 can be replaced by any fixed or inverse-poly(N)
positive constants a and 2a using finer precision and
ceil(T/a) rounds; check the resulting length. For example
a=1/16 changes the horizon only by a constant.

### Direct comparison to (188.3)

Here is a version with **no** chart changes, fixed h=H,
and every recoding the identity on literal strings,
including ties. One may still try any segmentation and
tuple. For a stronger one-step test ask for left side
<=-2 in (F6). The new arithmetic mixture D then has
D(w)>=4 P_i(w) for every true w and every old component
by arithmetic-geometric mean. In particular D(w)>=4 P_t(w)
for their mixture. Use (P_t+D)/2 as in Q188 if desired.
This is a factor >=5/2 on all true paths. For Q_t=P_t
S^2/mu_t the exact pointwise log loss of this alternative
code is

    log2(Q_t(w)/D(w)) <= log2(1/mu_t)-2

at every true w. This uses the **actual** mu_t, not an
upper bound. With very small mu_t the right side may
exceed d; the direct probability telescope, not an
incorrect substitution in (188.3), gives the gain.
One may also require gain log2(1/mu_t)-d if the explicit
small-information criterion is desired. In this variant
keep at most T successive mixtures of polynomial supports.

With different rewrites for different components one
cannot assert this same pointwise mixture inequality.
Instead define b_t as the maximum of P_i(w) over i and
true w. Then (F2) gives b_(t+1)>=2 b_t. Equivalently
each round one can follow the old maximizing pair, its
improved equivalent recoding and then the new maximizing
pair. This uses the freedom behind (188.4), now also
switching which separately tested component carries the
weight. There is no claim that an arithmetic mixture
assigns its largest atom to every component's preferred
representative.

## 5. A color and information exit on the same lift

Take the aggregate r0* from (F7). In fact this test works
on **any** aggregate feasible lift. For j=0,...,k+1 let

    V_j = min_m H_m(r0*)    with at most j carried inputs.

Use the same allowed segmentations and gauge rules at all
levels. These numbers are available by separate shortest
paths. Let m be a minimizer at j<=k, and D its exact
empirical generator (no smoothing for this test). For x
one further original input use exactly the same recoding
with its emitted position y added to the carried state s.
Then

    Delta_x = H_m - H_(m+x)
            = sum_blocks I(emitted block ; y | s)
            <= V_j - V_(j+1).                                 (F8)

This only uses local marginals with at most k+3 names:
the old tuple, x and the two boundary gauge anchors.
When names coincide coalesce them. If x is already in
the tuple, use Delta_x=0. At an interval endpoint the
next y is determined from the current y and V_j of (F4)
(here the V_j in (F8) denote costs, not permutations).
It is **not** necessary to determine the gauge from the
carried state.

### Why color variation is paid by the code

For fixed starting state s and emitted block v let

    K_sv(x,y) = Pr[x has emitted starting position y | s,v].

These are doubly stochastic matrices in the fractional
fit: for a fixed raw event occupancy holds, and applying
the same bijective gauge to all positions preserves it.
This statement still holds if x is itself a rule's
anchor, by summing first with the rule anchors fixed.
Write K_s for their conditional mean. Put

    a_sv(y)=sum_x K_sv(x,y) f(x),   c_s(y)=sum_x K_s(x,y) f(x).

Here f is the target sign on original inputs. Positions
of a named input are transported by the emitted block,
so (1) of [color flows](color-flow.md) holds on these
edges. At the two ends the colors are f and the last
literal g because the raw endpoints are fixed. The
Markov rounding of the color flow is exactly D.

For probability vectors u,w and any sign function f,
(sum_x (u_x-w_x) f(x))^2 <= 2 ln(2) KL_2(u||w).
For example group the positive and negative f values by
the log-sum inequality; binary relative entropy in nats
has second derivative >=4 in its first argument. Apply
this to each **column** of K_sv,K_s. Summing the resulting
log terms by rows instead, averaging over s,v and adding
the blocks yields

    D_color = sum Pr[s,v] ||a_sv-c_s||^2
       <= (2 ln(2)/N) sum_x Delta_x.                           (F9)

Consequently one can print with signed correlation
>=(1-D_color)/(1+D_color). This bound needs no
independence between different x. If different fixed
anchors are useful at different cuts, also use Sections
6-7 of the color-flow note on the emitted-position
marginals and [color joins](color-joins.md) on the
resulting graphs. For two moving q0-tuples plus one
color name and two gauge names use order 2q0+3 in the
original LP. All such orders must stay fixed.

### A stronger scalar exit from the full endpoints

In the law fitted to m+x, y starts at x and ends at
U(x) with probability one, by the induction on observed
marginals. The conditional code for m+x compared to D
incurs exactly Delta_x bits of KL: both states are
deterministic on emitted prefixes, and the expected log
ratio is the difference of the two conditional entropies.
Therefore

    Delta_x >= -log2 Pr_D[v(x)=U(x)].                           (F10)

This follows by conditioning D on the indicated event.
In particular D cannot give that event zero probability.
Taking the arithmetic mean of the lower bounds on the
probabilities and using convexity gives

    E_D S >= 2^(1-mean_x Delta_x) - 1.                          (F11)

Indeed equality of all output bits implies equality of
the last bit. Hence absent a Q187 exit on D,

    V_j - V_(j+1) >= mean_x Delta_x
                        > 1-log2(1+4p)                         (F12)

for **every** j tested. For approximated minimizers allow
their additive tolerance on the left. The empirical
probabilities for this extra exit are rational from
one LP lift and are not fed recursively to the next
round, so exact evaluation is affordable. Choosing a
law within p/8 of the minimum suffices for the version
with p/8 slack. Thus one gap <=1-8p gives a word
eventually. Use (F1) as the exact termination test.

In particular (F7) is not by itself a reason to stop.
For the H_m optimum with **no** anchors the excess
above old(r*) must be at least

    (k+1)(1-log2(1+4p)-p/8) - 2

if (F7) holds also at k+1 and all the tests fail.
To impose (F7) at k+1 simply include that level in
the game and increase the tuple order by one. This
is a simultaneous requirement on a single fractional
history, not k+1 unrelated fitting failures.

The joint sign bank of the color-flow note gives a
further test in (F9). Here h_T is so far below L that
the Q134 conversion there is affordable. The sign bank
does not replace the endpoint condition in (F10).

## 6. Finite game calculation and rank budget

Here are details for (F6), including the repeated support
bound. They also specify one possible algorithm; there
is no invocation of a game on an enumerated set of full
histories.

**Response.** Allow absolute error e0=1/256 per game
quantity. Evaluate each conditional entropy by differences
of ordinary joint and marginal entropies. Assign a total
rounding allowance e0/4 over the whole polynomial DP and
choose an approximate minimizer. At visited states round
the empirical law on the block alphabet of size J to
denominator 2^b by the rule of Q188, with

    2^b >= 4096 (h_T+1) |G|^(3q),

using the least b. Treat trailing blanks as separate
one-letter distributions. Each visited probability is
multiplied by at least 1-J/2^b, costing less than e0
bits over all blocks by -log2(1-u)<=3u for u<=1/2.
Use any fixed rounded full-support law at unvisited
states. Thus a best response is within 2e0 of (F5)
summed across the whole word; this bound is not per
letter. Every old generator has b-bit tables, also
after a change of layout. The initial uniform law is
used exactly. Polynomial precision logarithms of
positive rationals can be obtained by removing a binary
exponent then expanding ln v=2 sum_(j>=0) t^(2j+1)/(2j+1)
for t=(v-1)/(v+1), 1<=v<=2; the tail is geometric.
Use 0 log 0=0. All zero events in (F5) require no log.

Round each linear price vector on the original raw
coordinates to a common dyadic mesh with error <=e0
on the entire unit polytope, e.g. round coefficients
within e0 divided by twice the number of coordinates.
All components of a scaled lift lie in [0,1]. For
old(r), use the same unit error on each unscaled copy;
scaling sums the errors with weights theta_i. Write
tilde loss for the rounded vector, differing by <=2e0.

**Game.** The scaled LP domain lies in a unit cube of
dimension Z=poly(N). Put D0=max(1,Z), and take an
integer polynomial upper bound B0>=1 on the Euclidean
norms of the rounded loss vectors. Such a bound follows
by counting all terms of the block prices with magnitude
<=b+log2 |G|; equivalently each relevant local marginal
is a sum of coordinates of the lift. Starting anywhere
feasible, at r_j generate the above best response d_j,
write l_j for its rounded loss vector, and update by
approximate Euclidean projection of r_j+lambda l_j
onto the scaled LP domain. For definiteness take

    lambda=e0/B0^2,
    J0=ceil(D0^2/(lambda e0)) steps,
    projection distance error <=lambda e0/(4 D0).

Use feasible approximate projections. For any feasible
r, exact projection cannot increase distance to r (the
minimizing direction has nonnegative derivative toward
r). Approximation adds at most lambda e0 in squared
distance by the diameter bound. Expanding one square,
summing and dividing by 2 lambda J0 gives

    max_r mean_j l_j dot r <= mean_j l_j dot r_j + 2e0.

Take r*=mean_j r_j. Each chosen response on its own
r_j is within 2e0 of the best unrounded conditional
code. The average of the minimum losses is at most
the minimum of their averages: for fixed m conditional
entropy is itself the infimum of linear code costs.
Including vector errors proves (F6) with slack. Test
the rounded maximum by one LP, continuing only if it
is <=-1-2e0, so that the genuine value is <=-1. Otherwise
(F7) holds.

Projection requires only a polynomial number of rational
LPs. Minimize half squared distance using the affine
linearization iteration of the color-flow note, step
2/(j+2), with gradient Lipschitz constant one. The gap
after j>=1 steps is <=4 D0^2/(j+2); the distance error
is at most the square root of twice this gap by the
projection derivative property. Start each projection
from a fresh basic feasible point and choose basic
vertices with fixed ties. Their bit sizes are bounded
using minors of the fixed rational constraints, not
the previous objective. The step fractions over
polynomially many iterations add polynomially many
bits. The same applies to the average r*.

**Support.** It is essential not to replace each old
component by a whole new game independently and then
iterate that branching. Only retain the average of
the **new** rounded price vectors on the original
unscaled lift coordinates, of dimension Z0 independent
of the old list size. Take a basic solution expressing
that vector as a convex combination of the tried
vectors, preserving the sum of coefficients one.
At most Z0+1 positive entries are needed by linear
dependence. Replacing with that list leaves all rounded
comparisons identical, and the same 2e0 bound to actual
losses still holds. Store the actual generators, not
this log vector, for (F1). Z0 is bounded by the maximum
raw LP size through h_T, so every subsequent Z and
number of iterations are bounded by a fixed polynomial
in N. There is no product of widths over the T games.
The reduced mixture itself is not needed as the old
law in (F3); only the b-bit individual generators enter.

## 7. Exact gap

Stop on a measured exit, trying every retained generator
and all the additional fits in Section 5. Under the Q186
distribution in each orientation it suffices to do so
on probability >=1/2, since the nonblank score is at
least 4p there. All returned words are deterministic
table functions for fixed menus. Subject to that missing
utility and the Q186 transfer, the result would be
comparison B with epsilon=beta/80000 for each fixed
polynomial source bound, exact on every tape on the
same n wires and common eventual length
2^floor((1-epsilon)n), including both descriptions of
possibly different lengths and polynomially many calls.

The simultaneous stall is a scaled feasible lift paying
(F7), positive successive drops (F12), and no direct
color-join exit. In particular a law for which one
new trajectory is cheap to add is **not** enough to
stall. What is missing is to exclude such lifts or
profit from the entropy drops for arbitrarily many
refinements **without** carrying an unbounded tuple.
The maximum possible unconditioned code length is
of order h_t log |G|, not O(1); (F12) at every fixed
order does not spend that budget. No inference that
the lift is realizable follows from the raw promise.
