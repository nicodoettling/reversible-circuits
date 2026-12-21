# Fold the slot into the completion; verify from both ends

21 December 2026 on 146675c with direct drafts.
[Two fronts](two-fronts.md), [audit](q194-q195-audit.md),
[Q186](../uniform-word.md), [Q194](../prefix-routes.md),
[Q195](../split-prediction.md), [Q110](../sorted-mixture.md),
[Q185 check](q185-audit.md).
**New transfer for arbitrary short sources. No unrestricted
weak producer proved.** This uses only the first predictions
on the two sides. There are no later projections, no separate
selector supply and no need to evaluate an expensive reader
inside each scan. A small redundant part of the predicted
label is important.

## 1. Statement

Use the full December comparison B contract and Q186's
conventions and parameters. Put

    beta/128 <= alpha <= beta/4,  0<beta<=1/128,
    n=log2 N, r=floor(beta n), d=floor(r/2^28), p=2^-d,
    a=floor(n/2), b=n-a, e=ceil(alpha n/128),
    delta=alpha/8192, T0=N^(2 delta),
    L0=2^(floor(n/2)-ceil(2 alpha n)).

All constants are fixed rational, claims eventual. Use
input coordinates (D,K) of lengths a,b and output coordinates
(L,E) of lengths a,b. Write L+ for L together with e bits
from E. Fix any linear output coordinates. Choose the linear
input coordinates by the public rule of Section 2.

Request just the two Q195-style tasks for

    L+ P      and      K P^(-1),                                 (F1)

each with its own uniform Q186 chart and uniform binary mask
on the corresponding 2^r records. Require mean absolute
uniform correlation >=2p per task per source for n-wire
responses of length <=L0, with blank counting zero. The
same bounds on compilation and whole-response comparison
as in Q195 are required; table-only answers suffice. These
are the **only** missing supplies. The input to each task
has length <=H=2^(3r) exactly as in Q195. The underlying
source P is an arbitrary positive distinct-wire n-wire
NOT/CNOT/Toffoli word of any fixed polynomial length bound;
rightmost letters act first.

**Then** comparison B follows at eventual common length
2^floor((1-alpha/2^24)n). In particular alpha=beta/128
allows log length n/2-r/64+O(1) for both responses. The
projection widths are near n/2. This is not a reduction
to predictions of each individual output bit, nor to one
joint task on the entire output. No constant-width credit
is taken for the e bits: they are inside the forward query.

There are two separable improvements. Section 4 removes the
slot factor even though each output must be an ordinary word.
Section 6 allows an expensive **partial** inverse test on
candidate outputs at **additive** price. With the old
unfolded slot convention the second improvement still works
with a smaller response budget.

## 2. A nearly unique diagnostic on true edges

For y=P(x) form the coarse and fine cells

    (L(y),K(x)),         (L+(y),K(x)).

Choose the input chart so that the counts of ordered
distinct true pairs in the same cell are respectively
<=2N and <=2N/2^e. Indeed a uniform nonzero binary field
multiplier on x has probability <=2^-b of K agreement
on distinct x. For each of N edges there are <2^b
competitors equal on L and <2^(b-e) equal on L+. Thus
the sum of the two collision counts normalized by N
and N/2^e respectively has expectation <2. Minimize
over the N-1 choices by the table; use Q191's public
binary field convention. This is done before any query.

If n_z is the coarse true load, sum n_z^2<=3N. Apart
from <=2N/2^e edges, the fine cell is unique. In
particular for such a true x, a candidate y' is correct
whenever

    L+(y')=L+(P(x))    and     K(P^(-1)(y'))=K(x).               (F2)

This statement alone would not give affordable selection:
the second comparison is on the proposed output, not on x.

## 3. Fresh trials, and what is allowed to change

The plan is the m=0, one-chunk-per-side case of two fronts.
On the x side keep K and write L into D. On the y side
keep L and write K into E. Use independent random choices
on the two sides. The tag is two of the kept bits, with
all four possibilities tried on each side.

Independently on each side and in each trial draw the
question chart A and the Q186 Section 4 mask family, with

    J=2^l-1 >= 512(n+1)^3 / p^2

minimal of this form. Use the same J masks and vector of
l guessed signs across all layers of this side. For each
nonzero combination, each slot and each needed bit, obtain
an independent response at that mask plus its specified
unit shift. Orient as in Q186 using the table, with a
fair constant prediction for blank. The constant bit is a
prediction of the masked parity **after** removing the
input last bit. Responses can be reused across layers.
For each trial print all (J+1)^2 choice pairs and tags.

For an original point v on either side write
A^(-1)(v)=(u(v),t(v)). A read for slot t(v) evaluates
the oriented response at

    (u(v), z + shift),

XORs the input last bit there and the guessed mask sign,
and takes the usual majority over combinations. Here
z is determined from the *current switch context* below.
Use independent uniform r-bit shifts per layer, mask
combination, slot and bit, or other choices retaining the
stated independence across combinations. These are compiler
coins, not random inputs required by the printed circuit.
The z for a given proposed record can change with the
layer and the visible prefix. Consequently one cannot use
the fixed-map version of the Q185 collision argument.

On the true path the prefix and suffix are always specified
by the true charted endpoints in the following probability
calculation; no conditioning on success of previous layers.
For a fixed true point, conditional on its question chart
and route charts, the extra address in each read is uniform.
In particular Q186's row score g(A,u) is unchanged. For the
proof choose the actual l base-mask parities on its row as
the guessed signs, not conditioning on their values. For
one bit at one layer, the J correctness signs are pairwise
independent with this mean: the masks are pairwise independent
and coins of distinct response calls and shifts are independent.
If g>=p/2 then the error probability is <=4/(J p^2).
The union over at most n^2 bit-layer pairs leaves probability
>=31/32 of all correct on that side. The two sides use
independent masks and calls.

Except on at most 2 N 2^(-r)/p^2 true edges, each side
separately has probability >=p/2 of g>=p/2 over its chart,
by Q186 (186.2) applied separately, pulling inverse points
back by P. Thus on each remaining edge the probability of
both good rows and all the asserted true-path predictions
is >=p^2/5. This is a joint statement in a **fresh** trial.

## 4. Fewer completions per slot

On one side let l0=a or b be the block to be overwritten.
Apply a uniform invertible affine chart on its l0 old bits
and an independent such chart on the l0 predicted label bits.
At each layer j=1,...,l0 the visible context consists of
the kept bits except the two tag bits, j-1 written prefix
bits and l0-j old suffix bits. Condition the double swap on
this context exactly as in Q194: scan possible old records,
test the passing hash, compare predicted prefix to the
visible one, XOR their old/new bit differences. Undo the
new label chart on completion. Every switch is a physical
permutation. On an intended path the correct record must
be the only passing record at each switch.

For j<=l0-r use the ordinary Q194 affine completions and
the ordinary 2^r-slot multiplex, taking z=t(v). This costs
at most 2^(j+r)<=2^l0 slot-completions. For j>l0-r the
following gives **2^j in total**, not 2^(j+r).

Require the r-bit slot map t to have full rank on the
j-dimensional old completion directions (all other original
coordinates fixed). For fixed route charts its failure
probability over A is <=2^(r-j), by a union over nonzero
combinations of the r rows. Each combination is uniform
nonzero. The total failure probability over both sides
is <=2n 2^(2r-a)=o(p^2), even without conditioning on a
good row. Discard such trials. Thus j>=r+1 in the use below.

For each slot s solve t(v)=s for r pivot completion bits;
the other j-r bits are free. The constants in the affine
solution depend on s, kept coordinates and old suffix.
Enumerate the 2^(j-r) settings, XORing j-r-1 of the visible
prefix bits into distinct free bits. Use the remaining r
prefix bits as z. At a fixed context this permutes the
free settings for every s and enumerates every old record
once. For a fixed slot and completion index the map

    external n-3 bits -> (u(v), z + shift)

is affine **and injective**. Indeed u and the known slot
recover v, hence the kept bits, old suffix and the copied
prefix bits. The remaining prefix bits are recovered from
the extra address. The original v alone is not injective;
only its affine bits are needed there for hashing and the
old difference. All word probes use the displayed injective
address. The slot s is fixed for the response choice.
There is no evaluation of a supplied word at rank-deficient
arguments, and no need for the printed circuit to know
an actual row parity.

Q134 and the Q186 majority computation now give price
per side, including inversions of the whole completed
front when used backward,

    2^(l0+400d+o(n)) (L0+1) <= N^(1-alpha)

with slack for both sides together since
400d/n <= (400/2^21) alpha. The ratio follows from
alpha>=beta/128. Merge the two sides by running the first
front then the inverse of the second, matching the common
coordinates. No factor equal to the number of layers or
gates of a front is omitted: summing the earlier and later
geometric counts costs <=4 times 2^l0 per side.

## 5. Isolation with a changing prediction

For analysis define the **marginal** distribution of a
predicted label for an arbitrary original point v and fixed
guess index i. Average over fresh question data, calls and
coins using a uniform extra address per read. This distribution
is independent of the route charts. At a specified context
for v, conditional on those charts, each actual extra address
has exactly that uniform law because the shifts are fresh.
This statement concerns the joint bits of one predicted
label, not independence of different records. To avoid
conditioning on the rank event, define the failed-rank
case mathematically by ordinary unfolded reads with uniform
shifts. It will be subtracted separately.

For a side and guess i let M_i(z) be the sum over points
with the specified kept coordinates of their probabilities
of predicting the indicated other component of coarse cell
z. Then sum_z M_i(z)=N. Discard from the coverage proof
true edges in cells with M_i(z)>T0 for any i on either
side. By Section 2 the total discarded is

    <= 2(J+1) sqrt(3) N / sqrt(T0).                              (F3)

The algorithm does not compute these probabilities.

For a remaining true edge, a given layer and a fixed
guess, bound competitors over all 2^l0-1 other old
records with the same kept bits. The visible prefix used
in evaluating the competitor is the **true** new prefix;
the old suffix must match. Given both route charts this
is a specified context when the suffix matches, so its
conditional label law is the marginal just described.
For each distinct predicted label, the chance of suffix
and prefix agreement averages to at most
2^(-(l0-j)) 2^(-(j-1)) over the two independent charts.
Summing with the marginal probabilities costs <=2. The
equal-label terms cost at most M_i(z)<=T0. Thus the
expected count per layer is <=2+T0. In particular no
union over the possible values of the visible prefix,
and no independence between an edge and its competitors,
was assumed.

Use an independent affine hash on original addresses per
side, held fixed throughout that side, with acceptance q
the largest inverse power of two satisfying

    q <= p^2 / (256(n+1)(J+1)(2+T0)).

Condition only on the two true addresses passing. Probability
q^2; all charts, predictions and shifts are unchanged.
Every distinct competitor on its side passes with probability
q. A union bound over layers, sides and **all** guesses
on the corresponding side costs <=p^2/128. This avoids
conditioning on the true guessed signs or on a fortunate
row. Subtract the rank failures too. Combining with Section
3, a trial covers a remaining edge with probability at least
q^2 p^2/8, for all large n. The tag pairs and guessed
indices are all printed; the two extra active tags may
be arbitrary fixed distinct partners.

Use ceil(64 n^2/(q^2 p^2)) fresh trials. The probability
of failing any eligible true edge is negligible after
the union bound. There are R candidate permutations with

    log2 R <= 4 delta n + 10d + O(log n) < alpha n/1000.

Indeed log2(1/q)<=2 delta n+4d+O(log n), and the list
of guess pairs costs 4d+O(log n). The saving in (F3)
is delta-2d/n-o(1)>alpha/16384. All constants here
allow alpha=beta/128. No trial requires resampling until
success; sample affine charts by capped generation as
in Q185 and allow the negligible exhaustion event.

## 6. Verify with the same two question types

Independently apply Q186 Section 5 to the **same projections**
as in (F1). For each side obtain a table of predicted
labels correct except on <=N 2^(-r)/p^2 points, up to
negligible failure. Each bit has a conditional triple
reader at price

    2^(400d+o(n)) (2^r (L0+1)+2^(n-r)) <= N^(1-beta/2).

Forward bits are read on original inputs. For inverse
bits, composing this reader naively with a long route
is not justified. Instead convert each to one literal
word which predicts the **balanced** inverse bit, then
compose that word with the route before Q134.

Specifically take bins of J0=2^floor(alpha n/128) points
in a public affine chart of y. For any one balanced true
bit the expected sum of absolute bin imbalances, in
number of ones minus J0/2, is <=N/(2 sqrt(J0)). Indeed
a random pairwise-uniform chart samples two different
slots without replacement, so the bin count variance
is <=J0/4. Choose a chart attaining the bound by trying
the field multipliers and translations as in Q191,
**on the true table**. Sort each bin by the predicted
bit, zeros first, reserving two slots, using Q110's P7
insertion with J0 in place of J. The top slot bit is a
literal output. Compared to the true bit its error count
is at most

    N/(2 sqrt(J0)) + 2 N 2^(-r)/p^2 + 4N/J0.                   (F4)

For a full sort the predicted imbalance changes by at
most one per wrong bit, and one more error is charged
on return to truth. Excluding two slots changes the
classification at <=4 positions per bin including the
reserves. The sort uses only the predicted bit on
original addresses, with constant extra depth per
comparison. Its price poly(n) J0^5 N^(1-beta/2)
is <=N^(1-beta/3). Independent charts per bit are fine.

For each literal route Q_i and inverse bit reader word
Z_j just constructed, use Q134 on the concatenation
Q_i then Z_j. The measured route price in Section 4
is <=2^(n-2 alpha n+400d+o(n)), so this composition
including the probe costs <=N^(1-alpha). Use the two
comparisons of (F2) with the forward readers and those
probes; select the first passing route, defaulting to
the first. Only the routes are index colors. There
is no invocation of V at a nonlinear input in this
argument. The extra Boolean cost inside one comparison
is O(log n) for the parallel bit checks.

Each Q_i is a permutation, so the number of inputs for
which **any** of its tested inverse bits is wrong is
at most R b times (F4) after union over the routes.
The leading saving is alpha/256-alpha/1000-o(1),
greater than alpha/16384. The exceptional true fine
cells cost <=2N/2^e, and the forward and row exceptions
are smaller. Except there and on (F3), the correct
route exists and only the correct image passes, by
(F2). Hence the total selected error is eventually
<=N^(1-alpha/16384) with negligible failure.

Use the Q194 sort and reduced-dimension assembly checked
in [the audit](q194-q195-audit.md), with precisely these
leaf prices, list count and error. The selector comparisons
use original slots including the composed-word probes.
All output permutations are verified, positively padded
and replaced by the padded original on any actual failure;
the same finite conventions including the one-wire exception
apply. As in Q195 all choices are postprocessing the joint
answers, public coins and common table, including empirical
orientation, chart choices and all composition. Every
corresponding question is equivalent on equivalent sources.
Single-call hybrids, the two honest fallback probabilities
and polynomially many fresh calls give negligible gap in N
given both whole source spellings, also at unequal lengths.
All computations are bounded poly(N) for the fixed source
bound. No side information is added to the literal word.

## 7. First gap

This really uses (F1), rather than computing the later or
inverse responses at a different price. If the fine diagnostic
were just the coarse one, (2) of two-fronts would not say
that almost all true cells are unique. Also, mere validity
of the cheap projected predictions on the true edges does
not certify a verification bit on the proposed output; (F4)
and the permutation property are needed. What remains is
to find comparable weak readers for the two projected laws
for every short source. No such discovery guarantee follows
from the folding, the balanced sorting or the short original
spelling.
