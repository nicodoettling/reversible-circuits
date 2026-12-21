# Switch products for the uniform color problem

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](color-flow-checkpoint.md), [joins](color-joins.md),
[Q186](../uniform-word.md),
[Q183 switch policies](switch-policy.md), [contract](../plan.md).
**Unconditional deterministic search and rounding theorem.
Not an all-input weak score bound.** No premise is used.

## 1. Task and a schedule that always contains a zero

Use Q186: 0<beta<=1/128 fixed rational, N=2^n, r=floor(beta n),
d=floor(r/2^28), p=2^-d, H=2^(3r), L=2^(floor(n/2)-5r).
On the uniform n-bit space use the normalized real inner
product and let

    f(x)=(-1)^(last bit of U(x)),    g(x)=(-1)^(last bit of x).

Here U is the given shear of length <=H. Its actual use from
Q186 Section 2 is the parity of the n 2^r raw bits of a row
of a polynomial-size reversible source under one binary mask.
The search needs the **sign table** only. Sending f to g by
moving the colored points through a permutation W gives the
desired last-bit answer. Letters act rightmost first; layers
below are chronological. Nothing is initialized or pinned.

Open each of H slots into one layer for every n-wire positive
distinct-wire NOT, CNOT and Toffoli. Let T be this total number
of layers. Each layer has the disjoint transpositions of that
gate. Partition the pairs into cells, e.g. by q fixed other
nontarget bits, and allow one bit per cell saying whether
to perform **all** its swaps. The layer also fixes its original
inactive points. Use

    q=floor(n/2)-8r-ceil(C log2(n+2))

for a sufficiently large fixed C. Enumeration of the 2^q
settings of the indexing wires costs poly(n) 2^q per layer:
combine the cell tests with the original controls, discard
contradictory literals and use a spare and NOT conjugations
as in Q24 Section 1. Thus T poly(n) 2^q <= L. Other choices
within this price are allowed, including no subdivision.

A genuine word uses the same decision in every cell of a
layer, at most one enabled layer per slot, blanks if needed.
Hence this schedule contains a perfect solution **for every
input**, including every chart and every mask of Q186. The
returned decisions may be much less uniform.

## 2. Unrestricted uniform rounding

First consider an arbitrary layered graph of modes with
permutation-labeled edges e, real nonnegative unit flow
w_e and one starting and one ending vertex. Edge labels
can be precomputed words if every path fits the price.
At each occupied vertex v give a conditional mean color
c_v, and on each occupied edge e a pre-action mean a_e.
With P_e the permutation operator on colors (push forward),
require

    c_v = mean_out a_e = mean_in P_e a_e,
    c_start=f,  c_end=g,                                        (1)

using the conditional flow weights and omitting nonexistent
averages. Use actual uniform vectors, not distributions
weighted by the number of examples reaching an address.
For a distribution of genuine words independent of the
uniform input this follows exactly: conditional on any
word, at every cut the current address is uniform. In
particular conditioning on any word event does not
reweight the addresses. Fractional data satisfying (1)
need not come from any joint word law.

Draw a path by taking outgoing edges with probabilities
w_e/w_v at mode v. Let b_v be the expected final g pulled
back through that Markov suffix, b_end=g. Its average is
the mean of P_e^* b_child over outgoing edges. Write

    C = <f,b_start>,   D = sum_e w_e ||a_e-c_parent||^2.

The change of the level average of <c_v,b_v> telescopes:

    1-C = sum_e w_e <a_e-c_parent, P_e^* b_child-b_parent>.

By isometry the sum of the weighted squared norms of the
second arguments is exactly 1-||b_start||^2, not T. Hence

    (1-C)^2 <= D(1-||b_start||^2) <= D(1-C^2),
    C >= (1-D)/(1+D).                                         (2)

This includes C=1 by inspection. One can pick an actual
path attaining at least C by conditioning successive edges
on the better continuation using the computed b. The rule
pays for uncertainty in conditional **colors**, not the
entropy of the branch choices. Arbitrarily many branches
with the same pre-action colors incur no loss. The estimate
is valid even for unbounded real intermediate colors.

## 3. Eliminate the flow, keep the exact local price

For the schedule in Section 1 use just one real table c_i
per cut, with c_0=f,c_T=g. Require pair sums to be conserved
at every layer and every inactive value unchanged. These
are **linear** equations. For a cell e at layer i let x,y
be vectors on its pairs of the oriented half-differences
of c_(i-1),c_i respectively. Use the same orientation
on both sides and squared norm (2/N) sum over these pairs.
Write

    u_e=x+y,   v_e=x-y,   A_e=||u_e||,  B_e=||v_e||,
    D(c) = (1/2) sum_e A_e B_e.                                (3)

This is the whole optimization: no unknown discrete word,
no labeled input trajectories, no disjointness constraints
between rows and no charge for a history of modes. A zero
means an actual word: at each cell y=x or y=-x throughout,
so keep or exchange all pairs. Conversely every perfect
word of the schedule gives a zero by using its actual
moving colors. In particular with the additional box
constraints |c_i(z)|<=1 the minimum is still zero.

**Rounding any tables.** On e use mean switch sign s_e in
[-1,1], keeping with probability (1+s_e)/2. On pairs the
mean operator is identity on averages and multiplication
by s_e on differences. Use the backward mean vectors b_i
as in Section 2, and let t_e be the half-differences of b_i
at the output side. Direct telescoping gives

    1-C = sum_e < y-s_e x, t_e >,
    1-||b_0||^2 = sum_e (1-s_e^2) ||t_e||^2.                    (4)

The second identity uses uniformity; there is no degree
or number-of-visits factor. The Cauchy-Schwarz price is
therefore sum_e ||y-s_e x||^2/(1-s_e^2). At deterministic
cells require zero residual and use zero for that summand.
For an interior choice write t=(1-s_e)/(1+s_e). The price
on the cell is

    ( t A_e^2 + B_e^2/t - 2 <u_e,v_e> )/4.

Here <u_e,v_e>=||x||^2-||y||^2, whose sum is zero by
conservation and the two unit endpoints. Minimize at
t=B_e/A_e or s_e=(A_e-B_e)/(A_e+B_e). When A_e or B_e
vanishes use the corresponding deterministic sign (either
for two zeros). The total price is **exactly (3)**, and
(2) applies with this D(c). A new fit to a different
partition can reuse all the real tables. Splitting a cell
cannot increase (3), by Cauchy-Schwarz. This is different
from committing to the most likely switch at each cell.

For rational tables one need not round any irrational
probability for a permanent trial. Compute approximations
to each keep probability within p/(16T), then use dyadic
probabilities. The induced operators are contractions,
and the norm error in a layer is at most p/(8T), by the
disjoint pair decomposition. Thus the loss in C is <=p/8.
Squared lengths and zero tests are rational; bisection,
with precision relative to the nonzero squared lengths,
costs polynomial bit work. Derandomize each layer on the
actual input color after the fixed prefix, using the
known b_i for the unfixed suffix. Choose the better
inner product on each cell separately. This fixes **all**
cells of one layer in parallel without a combinatorial
search. It never uses the input spelling. In particular

    D(c) <= 1-6p  implies actual signed correlation >=2p         (5)

eventually. Score every candidate by scanning the table;
the measured absolute correlation can be better.

At zero disagreement (3) returns the realized labels. For a
one-cell last-bit switch with only f,g at its ends, if
the fraction of changed pairs is a, (3) is
2 sqrt(a(1-a)). At a=1/2 this is one and both actual
choices have correlation zero. In particular the threshold
one in this method cannot just be replaced by a large
positive price on the strength of uniformity.

## 4. Search the real paths, not a menu of proposed words

Take the polytope X of the endpoint, pair conservation and
box constraints above. Any polynomial rational linear lift
retaining all genuine color paths can be used. For example
disaggregate the incoming and outgoing vectors of a slot
by all single-letter choices and blank; the outgoing
branch vector is the literal permutation of the incoming
one, with intermediate vectors transported through the
specified layers of that slot. Bound branch entries by
the branch probability in absolute value, and require
the branch sums to equal the original tables. This couples
the switch choices across cells **in the search**, not in
the rounding. Section 5 gives a larger lift. Nonemptiness
comes from the promise, not a guessed order for the source.

For c,z in X set

    Q_c(z) = (1/2) sum_e (A_e(c) B_e(z) + B_e(c) A_e(z)).

For fixed c this is a convex pricing problem over z.
The triangle inequality gives, for 0<=l<=1,

    D((1-l)c+l z) <= (1-l)^2 D(c) + l(1-l) Q_c(z) + l^2 D(z).
                                                                    (6)

Use tolerance eta=p/32, or any inverse-poly(N) tolerance.
Start from any LP feasible point. At each step perform the
rounding and keep the best actual correlation. Approximate
the minimum of Q_c to additive eta/8. If the returned z
gives Q_c(z)<=2D(c)-eta/2, step towards z with
l=eta/(16T). Otherwise stop. For exact implementation
compare approximations of Q_c(z)-2D(c) to -eta/2 within
eta/8. In the step case the true gap is >=3 eta/8.

In fact D(c),D(z)<=T since in each layer
sum_e (A_e^2+B_e^2)<=4 by the box constraints and
orthogonal decomposition. Thus (6) saves at least
l eta/4 per step. In polynomially many steps the search
has either succeeded or produced an explicit path c
with the following **global** certificate:

    Q_c(z) >= 2D(c)-eta          for every z in X.              (7)

This includes every embedding of every spelling through
these slots, even ones using entirely different tables.
Only one of A_e(z),B_e(z) can be nonzero on such an
embedding. With e of address mass m_e, its nonzero
factor is at most 2 sqrt(m_e). Thus every genuine
setting vector b (one for an enabled cell) satisfies

    sum_e sqrt(m_e) [(1-b_e) B_e(c) + b_e A_e(c)]
         >= 2D(c)-eta.                                          (8)

The same polytope may be shrunk for later attempts using
these linear constraints on slot-choice marginals, rounded
outwards. A cell of an enabled slot letter uses b_e=1
even if its true colors happened to agree. No membership
in a guessed label or input family is needed for (7).
Cuts derived with previous valid cuts are valid by
induction. A valid cut need not be new or tight.

**Bit complexity.** Here are details so that the pricing
rule does not require an exact real optimizer. Let J be
the number of cells. Each norm is that of a linear map
of Euclidean operator norm <=2 from the stacked real
tables. Replace a variable norm ||v|| by
sqrt(||v||^2+delta^2), delta=eta/(1024(J+1)), and the
fixed nonnegative weights by rationals of error <=delta
clipped to [0,2]. The error of the sum is <=6J delta.
The gradient is Lipschitz with constant <=16(J+1)/delta
by differentiating the smoothed norm. For polynomially
many sign columns below use the same normalized norms
and bound. The squared diameter Z of the color coordinates
is at most four times their number.

At iteration i=0,1,... minimize the linearization over
X by rational LP, moving 2/(i+2) of the way to its
minimizer. Bisection and rational arithmetic give gradient
inner products with errors on differences of feasible
points <=eta/64 (approximate each entry within eta
divided by 256 times the number of coordinates). If
the current smoothed gap is a_i and step v=2/(i+2),
convexity and the gradient bound give

    a_(i+1) <= (1-v) a_i + v eta/64
                + v^2 8(J+1) Z/delta.

Since the first step is one, induction gives a_i <=
eta/64 + 32(J+1)Z/(delta(i+2)) for i>=1. Choose i
so the second term is <=eta/32. This gives the stated
eta/8 accuracy including smoothing. Use basic feasible
points with public ties and the fixed original rational
constraints for an entire run. Denominators of vertices
have polynomial bit length by minor bounds; taking
polynomially many rational convex combinations adds
polynomially many bits. For repeated runs round cut
coefficients to a fixed dyadic mesh with total outward
error <=eta to avoid precision feedback. All loops
remain polynomial in N (not necessarily in n).

## 5. Use every unchanged coordinate of the shear

Write x=(a,t) with t the **single last bit**, and
U(a,t)=(a,t XOR B(a)), with B also ignoring r-1 bits
of a. For each binary mask j on a let chi_j(a) be its
parity sign. Run (3)-(7) jointly on the N/2 columns

    f_j(x)=chi_j(a) f(x),       g_j(x)=chi_j(a) g(x).

Give columns uniform mass in every norm; the very same
switch sign is used on every column. All endpoints are
known, and every genuine spelling is simultaneously a
zero. This is stronger information than a realization of
one coloring. For example, the vector of colors initially
at address (a,t) is a signed row of the Walsh matrix.
Two different such vectors are orthogonal or opposite,
never equal. Hence matching all columns pins the entire
permutation. For a genuine history each pair difference
has normalized squared length 1/2 or 1. Its nonzero
factor in (8) is now always between sqrt(2m_e) and
2 sqrt(m_e) for a nonempty cell. It cannot disappear
because a tested gate happened to be color-blind.

One can carry, in the slot LP, a nonnegative transport
matrix of all original addresses to all current positions.
Give it row and column sums one. Split it at each slot
into matrices with both sums equal to the respective
letter probabilities, permute the positions on each
branch, and sum. Require initial identity and terminal U.
Project these matrices linearly to the above colors,
including intermediate layers. This is a polynomial
size tightening with an explicit feasibility witness on
**all** the instances of Q186.

To pay for the following conversion, reduce q by
ceil(n^(3/4)) in Section 1. If desired take the least
integer with fourth power >=n^3. The common output W
of rounding now has length <=L 2^(-ceil(n^(3/4))).
Its signed joint score has an exact interpretation:

    mean_j <f_j, g_j composed with W>
      = Pr[W(x)=U(x)] - Pr[W(x)=U(x) XOR e_last].               (9)

Indeed summing characters kills every change of a.
Choose a mask with at least the mean score by scanning
the tables. Write W=(W_a,W_t). Its bit

    W_t(x) XOR j dot W_a(x) XOR j dot a XOR t

predicts the shift B(a) with that signed score. Fix three
idle input bits including t at a pattern whose conditional
score is at least this score, by averaging. Since r>=3
eventually, the target shift is independent of the pattern.
On the other n-3 bits, all needed W queries use the
same **injective** affine inclusion with this pattern.
Use Q134 to control triples on the three local bits by
these answers, convert to a common double swap for XOR,
and implement a flip of the actual last bit at **all**
settings of the other two (two double swaps). Each
literal summand and constant is included. This adds
the guessed shift to the live last bit on the entire
domain. The overhead is poly(n) 2^O(sqrt(n) log(n+2)),
absorbed by the reserve above. The returned bit is an
ordinary n-wire output. This step would not be justified
by simply XORing input bits into a nonlinear output of
W after it had changed those input bits.

## 6. Discover conditional colors using moving anchors

There is a second search which can escape a stall of (7).
Use only the two literal options per layer (off and on)
for this step. One can instead use the original slots and
one letter or blank per slot. The final printed path in
this step costs at most T. This step uses the full given
permutation U in the fit even for the single color f.

Take the simultaneous trajectory LP for ordered tuples of
up to three input points. Each tuple has unit flow, starts
at those inputs and ends at their U images. Use distinct
positions for distinct inputs, apply the **same** chosen
letter to all entries, and require consistent marginals on
every subtuple (including the empty subtuple) at vertices
and on letter-labeled edges. Include the following
occupancy equalities. Given positions of at most two
named inputs and an additional **position** y, sum the
joint mass over all possible original inputs for y. This
must give the given mass. At an already named position
use its known input; otherwise sum over the remaining
inputs. Impose also at edges with fixed letter. There is
one preimage of y under each genuine prefix, so these
equalities hold. Tuple sizes and the number of copies of
the LP are fixed or polynomial in N. Use any rational
feasible solution with public ties. No actual distribution
of full words is assumed.

At cut i one possible chart is a choice of one input
anchor a. Modes are its occupied positions v. Their
masses w_v are the anchor marginals. Compute a color
table for each by the rule

    w_v c_v(y) = sum_x mass[a at v, x at y] f(x).               (10)

The empty anchor gives the unconditional color. One may
also group positions by any public map. The bound
|c_v(y)|<=1 follows from occupancy. For the vector case
use all f_j in place of f in (10).

For any two chart choices at consecutive cuts make an
edge for each positive joint event

    old anchor at v, chosen letter L, new anchor at v'
    after the letter.

The new anchor was at L^(-1)(v') before the letter. Thus
this uses only a pair marginal. For the **pre**-action
edge color use (10) with the edge event instead of the
vertex event; this uses at most three inputs. Coalesce
repeated names and omit inconsistent events. Projection
consistency gives the outgoing equality in (1). For the
incoming equality simply carry x from y to L(y) before
projecting. In particular switching anchors does not
give license to multiply independent conditional means.
The lift just described supplies the missing joint data.

Price a transition between charts by its sum of the
nonnegative edge costs in (2). A shortest path with
empty anchors at the two ends finds the least D over
**all sequences** of these charts. A supplied LP
history need not be guessed, and there is no product
of the costs of enumerating an anchor at each layer.
Fixed q0 simultaneous anchors work with tuple order
2 q0+1. Use only a fixed q0, independent of n.

### Reconnect all modes by one convex optimization

Keep the individual conditional tables (10) as possible
vertices, **not** their weights. Pool tables from different
charts, different LP solutions and the single-mode real
paths. It is fine to add other public tables of that
layer. On the chronological graph include all connections
between consecutive layers labeled by either allowed
letter, or any larger budgeted menu. A path need not be
a supported history of a particular LP. Use one vertex
at either endpoint with values f,g. Retain the single-mode
conditional tables too, to assure feasibility.

Use variables w_e>=0 for unit flow and tables b_e for
unnormalized incoming colors on edges before moving.
Impose |b_e(y)|<=w_e, and the linear constraints

    sum_out b_e = w_v c_v = sum_in P_e b_e                       (11)

with the same endpoint conventions as (1). Compute a
near minimum of

    sum_e ||b_e - w_e c_parent||^2 / w_e                       (12)

with a zero summand for w_e=0. The numerator uses the
normalized squared norm. This is convex by the
quadratic perspective (or weighted Cauchy-Schwarz).
Both weights and the choice of reconnections are free.
The optimal value is at most that of any of the single
chart paths just proved feasible. Nothing requires
products of a guessed probability and an unknown table:
it is important here that c_v is a **candidate list**.
The minimizer need not be integral. Apply (2) directly
to its positive edges with a_e=b_e/w_e. Every actual
rounded path is made of the listed literal words;
neither c_v nor any location of an anchor is printed.

For additive eta accuracy replace the denominator by
w_e+delta with delta=eta/(16(1+#edges)). The loss of
each summand is <=4 delta because the deviation has
norm <=2 w_e. The smoothed function is still convex:
its variable denominator is positive affine. Its
second derivatives on the feasible set are polynomially
bounded by the quotient rule (for example O(delta^-3)
per entry). The linearization algorithm in Section 4
with the corresponding polynomial diameter and gradient
bound applies. Thus (12) is optimized in bounded poly(N)
bit work for inverse-poly(N) tolerance. This supplies
an actual search, not just evaluation of D on a given
random program.

## 7. A first-order stall and its removal

Here is an arithmetic boundary case for both price rules.
Use any shear with a realization fitting between two
additional last-bit NOT opportunities. Such space can
also be arranged by adding two slots to the schedule
and changing the constant price reserve. Consider the
equal mixture of this realization and the same one
bracketed with both NOTs. Since U commutes with the
last-bit flip, these are genuine histories of the same
endpoint. They use exactly the same internal moves.

The aggregate path c is zero throughout the middle,
since the arriving precolors there are negatives at
every address. This is true also for the full sign bank
of Section 5. Take the two outside NOT opportunities
as the first and last layers. On either one, each cell
has A_e=B_e=sqrt(m_e). Thus D=1, and the probabilistic
switch fit in Section 3 has zero correlation. Moreover
for every feasible z,

    A_e(z)+B_e(z) >= 2 sqrt(m_e)

at these layers by the triangle inequality and the
fixed endpoint half-differences. Hence Q_c(z)>=2=2D(c).
Even an exact pricing oracle in Section 4 can stall.
This is not evidence that every deterministic rounding
fails, and the example is not predicated on receiving
the two words.

For this very same fractional fit, including its tuple
data, one anchor of any fixed name distinguishes the
two histories at **every interior cut**: their positions
differ just after the first NOT and a common permutation
keeps them distinct. The edge precolors then equal
their parent colors at every branch, including the
initial branch. The chart cost and (12) are zero. The
algorithm obtains a perfect actual word from the fit
even without names for the two realizations. More
generally (2) charges nothing for any amount of hidden
branching that does not change those conditional colors.

## 8. Scope and first remaining step

Try both signs at final scoring, retaining the best
absolute score of all actual words (and the unmodified
last bit as a baseline). For (12) take eta=p/32.
For instance it suffices to have price <=1-10p in
either search on half the actual Q186 Section 2 law
for each P and orientation. Even with the numerical
losses, the signed score there is at least
(10p-eta)/2 - p/8 >4p. The
remainder can score zero. Every test uses only U's
table, not a preferred spelling, and every emitted word
respects L. Q186 would then give full comparison B
with epsilon=beta/80000 for each fixed polynomial
source bound, exact on all tapes on the original n
wires, with its finite and fallback conventions,
including unequal equivalent inputs, both spellings
given and polynomially many fresh complete outputs.

**Open.** Every required shear gives a simultaneous
zero of (3) and an integral feasible tuple lift. This
does not imply that an arbitrary fitted LP solution
exposes enough conditional colors for (12), or that
the real-path optimization reaches (5). In particular
the identity of the state marginals has removed the
state-flow error entirely, not the conditional color
error. The first unproved step is a subunit price
bound with quantitative slack on the actual random
row parities, or another exit when both searches stall.
No unconditional unrestricted B claim follows here.
