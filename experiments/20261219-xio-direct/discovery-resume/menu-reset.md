# Ordinary polynomial menus: a saving of order 1/log q in the exponent

21 December 2026 on 146675c with direct drafts.
[Checkpoint](menu-reset-checkpoint.md), [Q112](../list-reduction.md),
[trajectory](../binary-route/trajectory.md),
[sparse triple](../binary-route/fold.md),
[contract](../plan.md). **Conditional on the ordinary menu
task. This is an intermediate rate, not constant saving for
unbounded q and not an unconditional menu construction.**

## 1. Parameters

Write X for n bits, N=2^n, and use the positive n-wire
NOT, CNOT and two-control Toffoli conventions of Q112 with
distinct wires, unordered controls and rightmost first.
Let s be any fixed polynomial source bound. Fix rational
0<alpha<=1/4, and an effective bound 2<=q<=poly(n).
Assume the ordinary Q112 interface (112.1), with q slots,
individual length and miss cap E=N^(1-alpha), on the
polynomially enlarged source range specified below. Use
its full-menu-or-blank comparison and independent fresh
draws with success >=N^(-C), C fixed. The same q and
alpha must work on this range. Set

    t = ceil(16 log2(q+2)),       r = floor(alpha n/8),
    J = 2^r,     H=N/J,           k=floor(alpha n/(10^7 t)),
    p = 2^(-k),                   gamma=p^(t-1)/(4t).

Use the common public selector and assembly below. The
eventual length can be taken to be 2^floor(n-k/1000),
on every tape, with negligible comparison gap in N for
nonuniform poly(N) tests given both input spellings, also
of different lengths, and poly(N) independent calls.
In particular for polynomial q this improves the
inverse-polynomial-in-n loss to a factor 2^Omega(n/log n).
Use only sufficiently large n, so that r>=t+3 and
k/log(n+2) tends to infinity.

## 2. A packed menu made from ordinary reversible sources

For offsets d_1=0,d_2,...,d_t in X and binary row vectors
a_1,...,a_t of length n we want a q-list at w of

    ( a_j P(w+d_j) : j=1,...,t ).                            (M1)

The list need not be a permutation. Here and below additions
of addresses and data bits are XOR. Split w=(u,c) with
u the n-r high bits and c the r-bit slot. For each c make
one actual n-wire word W_c. On (u,0) the desired output
has the t answer bits in the slot; all other labels can
be ignored. The following construction uses the short
source, *not* its supplied menu.

For bit j apply Section 4, formula (F3), of binary-route/fold
to the source w -> P(w+d_j), linearly changing the output
basis to put a_j in one row. Skip a zero mask. Use the
fixed input slice c. That construction realizes a fixed
local triple on the labels over u controlled by the desired
bit, up to O(N/J^2) full-point discrepancies. To recall
the bound, V pairs moved points across a uniform nonzero
direction in the selected output-bit kernel. Only partners
between the six named labels can spoil the nested
commutators. Their expected number is at most
(6N/J)^2/(N/2-1); choose a minimizing direction from the
table. Bi-invariance charges a constant number of errors
per contact. Importantly the **actual** word, not just
its ideal restriction, has action determined by P and
the public choices. A bounded number of copies of the
source and its reverse and poly(n) other gates suffice.

Load the t bits successively. At stage j, for each filling
of the previous j-1 bits apply a copy of that triple,
conjugated by a label-only affine permutation, mapping
the current zero-padded label to the one with bit j set
if the answer bit is one. Give each such pair its own
third label outside the data labels. This is possible
since J>=8*2^t, and distinct ordered triples of binary
labels are affinely equivalent. Within a stage the ideal
supports are disjoint. Thus on a zero initial label the
ideal action writes (M1). Across stages we charge the
sum of discrepancies, without assuming disjoint errors.
The source length is O(2^t (s+poly(n))) per W_c, a fixed
polynomial; for example one may use a sufficiently large
absolute multiple of 2^t(s+(n+1)^6) by Q211's controlled
toggle and affine costs. This and P itself are the only
source range needed. In particular no parity on a large
subcube or exponentially long chain is passed to the menu.

On each slice use W_c's ordinary menu evaluated at (u,0)
and read those t positions. The family of all slices,
generated independently in fixed order for given offsets
and masks, misses (M1) at a fraction at most

    eta = J E/N + O(2^t/J) <= N^(-alpha/10)                  (M2)

eventually. Indeed each failed menu point costs at most
one u on its slice. Generate by bounded repetitions with
the Q112 table check; abort on exhaustion. For analysis
one can extend a failed call by any successful data using
the same conditional law, charging exhaustion separately.
Choose the spelling of W_c from **only** the source, masks,
offsets and c, not a distinguished tuple index.

## 3. Hybrid on arbitrary competing values

Let D be any rational law on pairs (x,y) with y!=P(x)
and D_X(x)<=1/(pN). No test for membership in a hard set
is assumed. Draw t independent pairs (x_j,y_j) from D,
independent uniform masks a_j, and put w=x_1,
d_j=x_1+x_j. Generate the packed list by the rule above.
Under uniform independent x_j, w is uniform independently
of the offsets. Thus (M2) bounds the miss probability
on the all-true projected tuple under D by eta p^(-t).
This bound uses the whole tuple, not independent menu
success at its positions.

Now independently at each j use either P(x_j) or y_j
with equal probability, projecting by a_j. Conditional
on the pairs and the masks, the tuple has maximum atom
2^(-b) if b projections distinguish the two alternatives.
The list may depend arbitrarily on the masks and offsets
but not on these independent selection coins. Its hit
probability averaged over the masks is <=q(3/4)^t,
because each nonzero difference is detected with
probability 1/2 independently.

Take i uniform in 1,...,t. Use the random mixture before i,
true values after i. Test the list membership of the tuple
with a proposed value z at i. The expected difference
between using P(x_i) and y_i is at least

    2(1-eta p^(-t)-q(3/4)^t)/t >= 1/t.                      (M3)

This is the telescoping difference divided by t and
multiplied by two, since each switch was to a fair mixture.
This argument alone does not give a printed test of (x,z):
it still uses t-1 other examples from D.

## 4. Paying explicitly for the conditioning

Here is a **single random Boolean test** B(x,z) independent
of the live example, built by the compiler knowing P,D.
Choose i and the masks as in Section 3. For each j!=i draw
independently a uniform pair of high and slot offsets
(b_j,c_j). For x=(u,v) the intended other addresses are

    x_j=(u+b_j,c_j)    (j!=i),       x_i=x.

For each fixed v the differences x_1+x_j are constants
independent of u. Generate the packed families at exactly
those offsets, for all v, independently even on duplicates.
The chosen slice for v is v if i=1, c_1 otherwise.
The high part of w=x_1 is u if i=1, u+b_1 otherwise.
This gives precisely Section 3's packed menu law on a
test at any fixed x, conditional on the addresses and masks.
It is important that only the chosen marginal has to
agree; the families over v need not simulate independent
experiments for different x.

At each high block u, independently for each j!=i, accept
the corresponding address with probability pN D_X(x_j).
Abstain on that whole block unless every acceptance succeeds.
Store the acceptance bit and the t-1 projected labels of
the other positions in this block: use true labels at
j>i and the fair mixture at j<i, sampling the rival
conditionally on x_j. On zero mass use rejection and
arbitrary dummy labels. All these entries depend on u,
**not** v. Use independent coins for different positions
even at a repeated address. Define B to be zero on
abstention, and otherwise the membership test using the
stored labels and a_i z in the chosen packed menu.

At fixed (x,y) under evaluation the other addresses are
independently uniform before acceptance. The joint
acceptance probability is exactly p^(t-1) and the
conditional laws of the other pairs are exactly the D
laws in (M3). Thus

    E_B E_D [B(x,P(x))-B(x,y)] >= p^(t-1)/t = 4 gamma.       (M4)

There is no conditioning of the printed vote on a global
success event that depends on the evaluation address.
In particular a weighted coverage improvement in (M2)
alone would not cancel this second loss.

## 5. From a weighted test to a common selector

Take one successful ordinary menu A_1,...,A_q for P.
Use the risk set of all (x,j) with A_j(x)!=P(x). Repeated
indices may count separately. Put K=q p N (an integer).
If there are fewer than K risks, even choosing the first
index misses at most K plus the original menu exceptions.
Otherwise maintain weights w on the risks, initially
uniform, capped by 1/K. Sending (x,j) to (x,A_j(x)) gives
a D as in Section 3: at most q weights land at any address.
For each trial calculate all the corresponding gains

    G(x,j) = B(x,P(x)) - B(x,A_j(x)).

They are computed with the true table at the compiler, not
by reading P in the output. By (M4) a test of w-mean gain
at least gamma appears with probability >=gamma, since
gain is at most one. Try ceil(8(n+1)^2/gamma) independent
times with that w and take the first passing test.

Use the capped update of [Q109 Section 2](../weak-reversible.md)
with lambda=gamma/4: multiply by 1-lambda G and rescale
to mass one, capping at 1/K. For any comparator law v
under the cap, the change in relative entropy from v to
the current weights is at most

    lambda E_v G + lambda^2 - lambda gamma.

Indeed normalization gives the last term by log(1-u)<=-u;
the first two use -log(1-u)<=u+u^2 for |u|<=1/4. The cap
can only improve the comparison: the log ratio of capped
to uncapped normalized weights is smallest at saturated
positions where v is no larger than the capped law, hence
its v-average is at least its capped-law average, which is
nonnegative. All rescalings are defined since the positive
support has at least K elements.

Take S=ceil(128(n+1)/gamma^2) rounds. If at least K risks
have nonpositive total gain, take v uniform on K of them.
Summation would reduce relative entropy by more than its
initial upper bound ln(Nq). Thus fewer than K such risks
remain. At x choose the first A_j(x) maximizing

    sum_{b=1}^S B_b(x,A_j(x)).

Every true candidate beats all distinct rivals outside
the resulting bad addresses. There are at most

    e0=E+K <= N 2^(-floor(k/2))                              (M5)

errors eventually, since log2 q=o(k). All charges are
uniform for adaptive honest histories. The rational
weights have polynomial bit length as in Q109: per
update clear the common denominator for lambda, sum
the unsaturated numerators and rescale by the remaining
rational mass with denominator K. This adds polynomially
many bits per round, not a product of the preceding bit
lengths. Use integer rejection capped at (n+1)^2 tries
per rational draw from a next-power-of-two range, charging
negligible exhaustion over polynomially many draws.

## 6. Separate physical price check

Only a comparison of the two winners at the specified
original addresses of the [Q110](../sorted-mixture.md)
sort is required. These are affine injections of the live
context. For clarity write the price of one supplied bit
as the cost of the corresponding conditional local triple,
as in Q109 and Q110.

* One packed-menu bit, at a fixed index and projection
  coordinate, is a multiplexer over v. At slot v the
  queried word receives (u+b_1,0) if i!=1 and (u,0)
  otherwise. Implement this on the live x by the full
  translation (u,v') -> (u+b_1,v'+v) or its zero-high
  version, **gated on v'=v outside the word**. Thus no
  noninjective address reset is made before the probe.
  Q134 costs (E+1)2^o(n) per word bit. Use a linear-price
  XOR of the mutually exclusive gated terms (Q109 Section
  4). Including the polynomial slot tests this costs
  J(E+1)2^o(n). Only the chosen slice per v is printed.
* Each of the t-1 other projected labels and the block
  acceptance flag is a Boolean table on u **outside** this
  multiplexer. XOR the equality tests for its high blocks,
  at cost H poly(n) per bit. In particular there is no
  J H charge. Bits of each A_j(x) use Q134 at the original
  affine injection. Its masked parity, the membership
  comparison against q projected tuples and the acceptance
  test take O(log(n+2)) binary depth above these inputs.
* Count S votes per A_j by carry-save triples and parallel
  comparisons, then take the first maximum. For two inputs
  compare the resulting one-hot flags. As in Q110 Section
  4, a loose bound above the assembled bits is
  1024 log2(S+q+2)+O(log(n+2)) in AND/NOT depth:
  balanced equality and OR for the projected test,
  simultaneous counts to O(log S) bits, first differing
  bit comparisons, then ANDs of the prescribed strict
  and weak comparisons and a final OR over pairs.

Hence the complete comparison including all repeated copies
costs at most

    2^o(n) (S+q+2)^2048 ( J(E+1) + H ) <= N^(1-alpha/10).

Indeed log2 S <= 2 alpha n/10^7 + O(log n), H<=2N^(1-alpha/8),
and J E<=N^(1-7 alpha/8). This price includes the labels
stored for each vote, not only the menu query cost.

Use bin bits b=floor(alpha n/1024) in Q110, so the sort W
costs at most poly(n) 2^(5b) N^(1-alpha/10) <= N^(1-alpha/12)
eventually. Take k'=floor(k/2), d=floor(k'/100), D0=2^d.
The low conjugate in Section 3 there costs at most

    poly(n) [q(E+|W|+N/2^b)+e0+(q+1) D0 N/2^b]
       <= poly(n) N/2^k'.

Use its actual count rather than the fixed-exponent statement.
Here (M5) is paid once per direction by disjointness of the
affected source pairs. The [trajectory Section 5](
../binary-route/trajectory.md) variable-k application of Q24
therefore gives

    poly(n) (N/D0 + D0^28 N/2^floor(k'/2)) + |W|
       <= 2^floor(n-k/1000)

eventually, since k/log(n+2) tends to infinity. Restore the
correct multiplication order, verify on every address, and
use Q109's padding, finite conventions and padded-source
fallback. No additional wires are used.

## 7. Comparison and limit

Each weak attempt needs at most J^2 packed calls before
amplifying coverage, even when generating all slices at each
v. Use ceil(16(n+1)^2 N^C) draws per menu, taking the first
verified success. Conditional on the common public history
of a switched call, both original descriptions yield the
same actual derived permutation, **including** the errors
of (F3). Subsequent mixed-side calls are computable given
the two original spellings, and the decision tests and
printed data require only the public table and compared
data. Use a dummy on failures in these hybrids. The
polynomial number of replacements and both honest
exhaustion probabilities give negligible gap over entire
words, also over polynomially many fresh calls. All
histories, rational calculations and printed data have
bounded polynomial cost in N. Every tape is correct.

This uses no menus for a longer-than-polynomial source.
The first missing step for a fixed saving is keeping
gamma at least N^(-c alpha) for sufficiently small absolute
c **when p is a fixed inverse power of N**. Both the
tilted true hit estimate and the anchor rejection currently
depend on t. Independently, the ordinary menu task itself
has not been constructed in general.
