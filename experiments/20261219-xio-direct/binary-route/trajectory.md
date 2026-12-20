# A path menu, one anchor per block, and a logarithmic mistake bound

20 December 2026. [Checkpoint](trajectory-checkpoint.md),
[Q112 Section 8](../list-reduction.md), [December B](../plan.md).
**Proved transfer, conditional on the specified algorithmic input.
Not an unconditional list generator.** No advantage over competing
answers is needed. The loss is now in the length of the *sources
queried*, not exponential in the menu size. In particular this gives
an intermediate exact word result for inverse powers of N under a
polynomial source bound.

## 1. Rates

Take the n-wire positive NOT/CNOT/Toffoli convention of Q112, distinct
wires, rightmost acts first, N=2^n, original length at most a fixed
polynomial s. Fix rational 0<alpha<=1/4, put

    delta=alpha/10^6,     2 <= t <= 1+N^delta,
    q=ceil(64(n+1)^2 N^delta),     E=N^(1-alpha).

Use the Q112 pointwise task at probability N^(-delta), length and
exception bound E, with complete-word comparison including blanks,
bounded poly(N,s) work and independent fresh draws. Besides P itself
we need the task only for contiguous products of at most t copies of
the source P separated by affine permutations (including translations),
of length <=t(s+100(n+1)^2). It is enough to compare the corresponding
products with the same separators for the two original spellings.
Alternatively supply comparable menus of q permutation words directly
with at most E missed inputs per menu and negligible failure (in
particular q'=floor(N^delta) direct entries suffice; pad with
duplicates). With
draws, take q of them and replace blanks by identities. At any promised
point the chance of no true image is <=exp(-64(n+1)^2); union bound
over all points and calls. No count threshold or assumption about
the distribution of other images.

**Result.** In bounded poly(N,s) work, up to a common dummy of
negligible probability, get a compared menu for P and a one-hot
selector with

    mistakes <= 4 N (log2(q)/(t-1) + N^(-alpha/2)).                (1)

For sorting as in [Q110](../sorted-mixture.md) any selected index
comparison under its specified affine input injections costs at most
N^(1-alpha/64) actual gates eventually. These two bounds hold
simultaneously. The menu is not evaluated by a clean-register oracle.

* With a sufficiently large **polynomial** t this yields exact
  compared positive words of eventual common length floor(N/n^a)
  for any prescribed fixed positive integer a, with the input
  guarantee required at the corresponding fixed polynomial bound.
* With t-1=2^floor(delta n) this gives the **fixed exponent** conclusion
  of December B, e.g. epsilon=delta/10^6. This second statement
  requires the stronger path-source range above, not supplied by
  the polynomial-source task. It does not need arbitrary new
  permutations of length N^delta as sources.

## 2. List whole paths without composing an exponential tree

First consider one path. For j=2,...,t take independent uniform affine
bijections g_j. Write

    y_1=P(x),    v_j=g_j(y_(j-1)),    y_j=P(v_j),
    F_j(x)=y_j,     G_j(v_j)=y_t     (2<=j<=t).

Draw menus for all prefixes F_j, all suffixes G_j and P, reusing
the P menu for F_1 and G_t. Prefix F_(j-1) and suffix G_j are
spelled without g_j, and neither its bits nor any dependent choices
are used in generating those menus. Let S_W(z) denote the menu
images of z for W, repetitions allowed.

For the analysis call x good when all these true images at their
respective trajectory inputs are covered (including P at every step),
and for every j>=2 and distinct u,u' in S_(F_(j-1))(x), the sets

    S_W(g_j u),    S_W(g_j u')

are disjoint for W=G_j and also for W=P, separately. Expected bad
fraction is at most

    3t E/N + 2t q^4/(N-1) + negligible <= N^(-alpha/2).           (2)

Indeed, for each realized path all true intermediate addresses are
permutations of x, so misses cost at most 3t E except on the menu
failure event. For disjointness fix the two indicated menus first,
not the final or other dependent ones. Under g_j the two addresses
are uniform ordered distinct points. For a pair of words, fixing
the first address leaves at most one second address making the
images equal. Sum over pairs of prefix guesses and pairs of W words.
The uniform ordered pair property follows by extending a nonzero
difference to a binary basis and using the independent translation.
Do not condition the disjointness calculation on successful coverage.

Here is the key bounded list of trajectories at x. For each of the q
final guesses w in S_(F_t)(x), set u_t=w. For every j=2,...,t
**in parallel**, set u_(j-1) to the unique distinct value u in
S_(F_(j-1))(x) satisfying

    w in S_(G_j)(g_j u).

Discard if any such value is missing or not unique, or if any
adjacent pair violates u_j in S_P(g_j u_(j-1)). For good x the
true final guess supplies the entire true path. There are at most
q surviving paths, counting final indices, not q^t. Moreover, on
good x any two surviving paths agreeing at j-1 agree on their
whole history through j-1: go backwards by the disjointness for
W=P in each adjacent-pair test. Requiring these pair tests avoids
having to reconstruct a supplied history in the printed circuit.

At step i>=2, given x and the **one** true preceding value y_(i-1),
retain surviving paths having u_(i-1)=y_(i-1). Predict the plurality
of their u_i values, giving each path one vote; choose the first
P menu index at v_i of maximum count, with deterministic defaults.
On good x all these votes are menu values. Each wrong prediction
leaves at most half the paths at the next step: matching the true
u_i forces the preceding history, and a different value had at
least as many votes. At the last step use the same argument with
the paths matching through t. At least one true path remains.
Thus, for each good x, at most log2(q) of the t-1 predictions fail.
No independence between coordinates of a path is used.

## 3. Supply the preceding value to many queries at once

Averages in Section 2 were on paths, not on independent
prediction calls. The following random experiment recovers exactly
the needed marginal for one call at each address. Set

    r=floor(alpha n/32),    J=2^r,    H=N/J.

Write v=(b,j) with slot j in the r low bits. Pick i uniformly in
2,...,t and a uniform global slot c. Draw a base sequence of g's.
Generate **J** paths indexed by d in the slot space, using the same
separators except for

    g_i^(d) = T_d g_i,   T_d(b,j)=(b,j+d).

Use a common menu for P and for F_(i-1) (the same one if i=2);
use fresh menus for the other positions as needed. For each block b
the compiler, using the actual tables, computes

    y = g_i^(-1)(b,c),    x = F_(i-1)^(-1)(y).

Store just one index p of a prefix menu word A_p satisfying A_p(x)=y,
or the first index if absent. For query v=(b,j) use d=j+c. In the
chosen path the predictor at i now has v_i=v and the printed input
expressions are

    y = g_i^(-1) T_d(v),       x = A_p^(-1) g_i^(-1) T_d(v).       (3)

These are full permutations for every fixed d,p. On good records
the stored preimage is exact; using the first index among ties is
harmless. In particular the lookup does not store a trajectory or
a full answer per slot.

To check the expectation take v uniform, independently of the
construction. For fixed i,c,v the separators of path d=j+c are
independent uniform affines. Its menu law is precisely that for
one path in Section 2, provided menus are sampled from the actual
affine maps using a fixed canonical affine spelling (not a spelling
encoding the index d or i). Use one independent menu per named
prefix and suffix, except the specified P reuse, just as in Section 2.
Hence this marginal path law does not depend on v or i. Given the
path and i, the true x mapping to v is uniform. Summing over i gives
expected error fraction <=log2(q)/(t-1)+N^(-alpha/2) by (2).
One may charge all nongood records even if (3) happens to work.
This analysis needs no independence of different block decisions.

Check (1) by table evaluation, keep the first successful experiment
among n^2 independent attempts, else use a dummy. Markov's inequality
and independence give negligible exhaustion. Independent uniform
affines can be obtained by uniform binary matrices with a cap of
O(n^2) tries each, aborting that attempt on exhaustion: full rank
has probability product_(j=1)^n(1-2^(-j))>=1/4 by separating the
first factor and union bounding the rest. The extra charge is
negligible even over all calls. For arbitrary t, sample i by rejection
from the next power of two with the same cap. Use floor(log2 q)
in both the integer mistake bound and the check in (1). Bounds
with rational exponents can be compared by integer powers.

## 4. Literal cost and comparison

For a fixed p,d all the guesses needed above are bits of fixed
concatenations. In particular test a possible predecessor using
each suffix word following g_j and each prefix candidate at x
from (3); test adjacent membership with P menu words in place
of suffix words. Precompute tests for all pairs of candidate
indices, not all sequences. Equality to y, to a final guess, and
to a P candidate at v use the same probes. Each concatenation
costs O(E+poly(n)); none spells the true F_j or G_j. Use [Q108](
../exact-probes.md) at eta=alpha/128 under the sorting injection.

For clarity, the Boolean part above probes can use depth

    <= 2000 log2(q+t+2) + O(log n)

over binary AND and unary NOT. String equalities are parallel.
For each final index and each position, OR over q suffix indices
for each proposed prefix value, taking the first matching prefix
index and testing that no distinct matching value exists. For
adjacent tests OR over the two chosen prefix indices and one P
index, then AND the conditions over all positions. Gate votes
by validity and equality at the preceding position; match the
current value to each P word at v by OR over the chosen index.
These are a constant number (<20) of layers of balanced reductions
of fan-in at most (q+t+2)^4. Count q votes per candidate by the
carry-save bound of [Q109 Section 4](../weak-reversible.md), compare
all pairs of binary counts in parallel by first differing bits,
and choose the first maximum. Duplicate images get identical
counts, not extra votes. The displayed depth allows ample slack.
Thus even with the literal factor 4^depth, all selected-index flags
for a fixed p,d cost at most

    poly(n) q (E+1) 2^(alpha n/128) (q+t+2)^4000.

For each p form the XOR over d gated by the actual slot j=d+c.
Only then AND with the predicate for blocks assigned p. Print the
latter by XOR of block equalities on the affine query as in
[Q111 Section 4](../two-list.md); the lists total H entries for
each desired flag. XOR over p. For two sorting queries, including
comparing their selected indices, a loose total bound is

    poly(n) (q+t+2)^4100 [ H + J (E+1) 2^(alpha n/128) ]
        <= N^(1-alpha/64).

Here XOR has linear price by the conditional double-swap rule.
In particular 1/32 - 4100/10^6 > 1/64. Every path table, test,
and printed word is generated in bounded poly(N,s) time, even
when t is exponential in n in the stated range.

Preallocate all attempts and compare complete draws one at a time.
Condition only on the common path choices, not on their success.
Every queried product uses the same separators in both spellings.
Other draws can be generated with the two given originals, and
all selection, verification and rendering use only common tables,
these choices and compared draws. The gap multiplier is at most
O(n^2 J t q) at enlarged polynomial size plus both honest exhaustion
probabilities for the actual fallback. Independent repetitions cost
the usual extra polynomial factor. No private prefix spelling or
chosen source index is used to break a tie.

## 5. Exact output for both chain regimes

Here t is the chain length (D in the question); write B for the
block size called D in Q110. We use its actual construction, not a
black-box appeal to its statement with an error-dependent parameter:
q could violate that statement for a small parameter. Put

    b=floor(alpha n/1024),   W = Q110 sort in bins of size 2^b,
    e_t = 4 N (log2(q)/(t-1) + N^(-alpha/2)).

By Section 4, including every repeated copy,

    |W| <= poly(n) 2^(5b) N^(1-alpha/64)
         <= poly(n) N^(1-11 alpha/1024).

For any integer k with d=floor(k/100)>=2 and k<=delta n,
put B=2^d and R=P W^(-1). For each of d low flips T_j, the exact
conjugate R T_j R^(-1) costs, by [Q110 Section 3](../sorted-mixture.md),

    poly(n) [ q(E + |W| + N/2^b) + e_t + (q+1) B N/2^b ]
       <= poly(n) (N/2^k + e_t).                                (4)

Indeed log2(q+1)<=delta n+O(log n), d<=delta n/100 and
alpha/1024>900 delta. The e_t term is **not multiplied by q**:
for fixed j each bad sorted input belongs to at most one pair
among all kept blocks and all selected indices. The triangle
inequality for conjugated matchings thus charges at most 4 e_t
disagreements, even if bad images coincide. The omitted blocks
cost at most (q+1) B points per bin. Correct the even residual by
its table as there. This is why a sparse set of errors can be
paid for even with exponentially many original menu indices.

Whenever e_t<=N/2^k, use the [Q24 Section 2](../orbit-copies.md)
assembly on R^(-1) with these exact conjugates, then append or
prepend W in the order giving R W. Its literal count including W
is at most

    poly(n) [ N/B + B^28 N/2^floor(k/2) ] + |W|
       <= C n^c N/B.                                           (5)

The polynomial here is **independent of t and k**: (4) has already
absorbed the menu and the prefix probe price; the subset products
use at most n exact conjugates. The assembly estimate uses the
displayed D2/D2.1 arithmetic in Q24 with bin bits 6d, not any
asymptotic lower bound on k/n. The conditions d>=2, 6d+3<=n and
floor(k/2)>=50d hold also at logarithmic k. The second term in
(5) is at most N/B. No Q108 call with a shrinking eta is needed.

For t in the stated range such that the following k is at least 200,
one may take

    k=floor(log2((t-1)/(16(n+1))))

Indeed log2 q<=n eventually and
(t-1) N^(-alpha/2)<=1. This gives an explicit general price
O(n^c N ((n+1)/(t-1))^(1/100)), with fixed polynomial overhead.
In particular:

1. For t=1+2^floor(delta n), we have t-1>=N^delta/2, so (1)
   gives O(n N^(1-delta)) errors,
   <=N^(1-delta/2) eventually. Taking k=floor(delta n/2)
   gives price poly(n) N 2^(-delta n/200), well within length
   2^floor((1-delta/10^6)n). This is a fixed-saving transfer
   at both q'=floor(N^delta) and the larger sampled menu.
2. Fix a>=1. Choose any fixed integer L>100(a+c+3) and take
   t=1+n^(L+2), k=floor(L log2 n). Then (1) gives O(N/n^(L+1))
   errors, (4) meets its input budget, and (5) fits floor(N/n^a)
   with slack. Here t(s+100(n+1)^2) is still a fixed polynomial.
   The existence of such L uses the independence of c from L,
   not a varying choice of polynomial in an input-size guarantee.

Use the Q109 finite conventions and deterministic positive padding
(two- and five-letter identities with six spare positions at large n),
verify the full word by tables, and on actual failure use the padded
original. This is exact on all tapes, with the comparison charges
of Section 4. The comparison-B goal for **polynomial** source bounds
would still need a fixed saving in the second case. The path argument
only bounds the total number of mistakes along a path. It gives no
uniform-in-address failure estimate permitting independent majority
to turn the polynomial-chain error into a power of N.
