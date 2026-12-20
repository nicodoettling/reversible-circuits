# I1 from one paired-name histogram

20 December 2026. **Keep, conditional constructive reduction.**
[Checkpoint](i1-checkpoint.md), [December B](../plan.md), N=2^n,
positive n-wire NOT/CNOT/Toffoli, rightmost acts first.
Use [the current array handoff](../binary-route/array.md) (A)
Sections 2-4 and 7-8 and [outer](outer.md) with their separate
ordinary inputs unchanged. I1 refers to interface/threshold-v1.md,
campaign/xio-pairing-free-20261219, uncommitted at base 1172f72,
identified in A Section 1. Only its forest, change-of-coordinates
identity and physical implementation are relevant, **not** its
older generator. I take the ordinary D13 array/one-puncture
interface in A as a black box. This note does not solve the
remaining publication task.

## 1. Smaller scalar task

**Result.** Replace the general shallow scalar compiler in A by
a compiler for a single fixed formula template. No variable BP
topology, factor, state-ranking circuit, or threshold choice
between two factors is inside that template. Its input data are
tables of strings for a fixed tree walk. Only the following two
comparisons are required: permuting pairs at **one explicit leaf**,
and moving the common private cursor by one while preserving the
individual pair functions. Not even all equal-histogram inputs
need be compared.

Here are precise sizes. Use A's h-bit BP addresses, M0,W,T and
k-bit digits (Section 3), with

    b=ceil(h/k),   c=ceil(log2(8(T+1)W^2)),    L=2^c .

The scalar input bits are x of length h and two color addresses
u,v of length c each. Use a public pin (j,e), meaning overwrite
bit j of x by e; write y for this pinned x. Pin choices are public and **fixed
within a comparison**. Pad y on the left in base 2^k to b digits.

Use the deterministic digit expansion in A Section 2 ending in
c bits of the terminal array. A table for a stream consists of
the off-path seeds at the b levels of one common private address
p, and c explicit bits at p. At y!=p start at the first differing
child and evaluate the suffix. At p return the explicit color.
The same fixed topology works everywhere: store all child slots,
ignoring the on-path ones (pad them with zero). No actual root
belongs to the description. Unreachable padded children may be
filled with zero. Take W ordered pairs of such streams (U_a,V_a),
all at the same p. The target bit is

    XOR_(a=1..W)  [ U_a(y) = u ] [ V_a(y) = v ].                 (I)

The square brackets are equality indicators, not independent
publication requests. In particular a summand is just one equality
of a concatenated pair to a public address. Apart from the fixed
walk, only equalities and parity occur. The data size is
O(W(b 2^k times seed_length + c)+h)=2^o(n). Depth is
O(sqrt(n) log^2 n + log W) by A's evaluator, one frontier
selection and balanced comparisons and parity. Even the pin can
be a public constant field in a common layout. There is no
private choice of the operations in (I).

Use bounded poly(N) generation, exact whole-product A5 output
on all inputs and tapes with A's length convention, and fixed
positive saving xi on h+2c bits. Require uniform negligible-in-N
gap delta at every enlarged nonuniform poly(N) size, both inputs
known, for just:

1. **Leaf transposition.** Exchange the two *complete color pairs*
   at p of two specified rows. Everything else stays fixed.
2. **Cursor move.** Advance p to its lexicographic successor,
   wrapping at the end. For each row the two streams have the
   same ordered values before and after the change at every
   address satisfying the pin. The frontier tables can differ.

These are sufficient algorithm goals, not new assumptions. In 2
the public substitution gives equality for all x; no agreement
on unreachable raw stream values is needed.
In 1 the two rows can be arbitrary; no comparison for changing
an arbitrary list of explicit bits to another with just the
same parity is needed. A table-only algorithm on (I) is one
possible way of meeting both requirements.

## 2. Preparing the factor schedule

Take the deterministic forest conversion of A Section 3: its
whole W-state product is identity on rejection and one fixed
triple on acceptance. Make the tested wire of each factor
public as follows. Replace each position by h positions, one
per wire in fixed order; only its actual tested position acts,
all others are identity. Put constants at the first position.
Redefine T as this padded length **before** choosing c. Write
P_i(e) for the resulting constant permutations on each branch
of factor i. The BP description, including the active wire,
need not be exposed. A fixed alphabet of public positions and
two public pin choices per position suffice.

Use independent trials R=ceil(n^2). In each trial choose
independent fresh ordinary root seeds for every state a and
every boundary i=0,...,T-1, and write C_(i,a)(x) for their
colors. Set C_T=C_0 **by reference**, with no extra root.
For each factor i and each e=0,1 issue one (I) with the
appropriate pin. At the real endpoint take cursor zero and
open each root into its true frontier and explicit color
(zero the explicit colors whenever the cursor violates the pin).
In row a put the two streams

    C_(i-1,a),     C_(i,P_i(e)(a)).

Only the stored data are permuted. The publisher never takes
P_i itself as an input. Tapes for different (I) calls are
independent; the underlying stream values are intentionally
shared. Use these same lists by specializing u,v to constants,
selecting the branch e by the actual public wire value. Thus
neither an unused-branch value on the wrong input nor the
issuer's private choices are needed in the reader.

## 3. Complete comparison

Let superscripts 0,1 denote two equivalent padded BPs. At a
threshold q, for a given factor and branch, match its right
stream according to P_i^1(e) at addresses x<q and P_i^0(e)
elsewhere. This sentence specifies the **data preparation**
only. Before step q<2^h use cursor p=q. Every off-path child
lies entirely on one side of p by digit order, so its slot
can be filled from the corresponding root expansion. The
explicit right color is still chosen by rule 0 if reachable.
Left streams are unchanged. Use the same rule on a whole
off-path child including unreachable addresses.

At x=p replace all T W explicit colors jointly by independent
uniform ones, keeping the full off-path frontiers. By A's
one-puncture bound on the independent roots this costs at
most T W (2b+1) eps_H per trial. Each application regenerates
every list that uses the changed root, including both references
to boundary zero. No other use of that root or its on-path
seeds is made. Lists, not the roots, are the observations.

At this point abbreviate P_i^j=P_i^j(p_(wire i)). Put

    pi_0=I,    pi_i=P_i^1 pi_(i-1) (P_i^0)^(-1).

Equality of the forest products at p gives pi_T=I. Reindex
the explicit colors by C'_(i,pi_i(a))=C_(i,a), preserving
their independent uniform law even with collisions. For the
active branch, the old row a and new row pi_(i-1)(a) have
identical explicit color pairs:

    P_i^1 pi_(i-1)(a) = pi_i P_i^0(a).

Thus <=W-1 leaf transpositions suffice per active list, with
no comparison of distinct histograms and **no tie loss**.
For the inactive branch p cannot be queried at all. Make its
explicit tuple a fixed all-zero dummy on both sides whenever
the cursor violates the pin. All off-path slots stay fixed.
After the switches restore the true explicit colors at the
same cost as above, now with threshold q+1 and cursor q.

Finally move the cursor to q+1, or zero after the last point.
Both representations are legitimate: any off-path child at
either cursor lies on one side of the new threshold. On the
pinned domain the ordered functions in every row agree, so
comparison 2 applies. At threshold zero and after wrapping the
layouts are exactly the real layouts, including the inactive
dummy convention. All scalar comparisons are on fixed data,
with any other lists and seeds hardwired as context; averaging
afterwards is valid by uniformity. This is different from the
array switch, which rebuilds all dependent lists.

Before any endpoint correction the total hybrid price is at
most

    R 2^h [ 4 T W delta + 2 T W (2b+1) eps_H ].                  (H)

There are just 2T lists per trial; the W factor allows for
the intermediate leaf transpositions. The whole-product
equality of equivalent BPs is needed for pi_T, not equality
of corresponding single steps.

## 4. Physical reader and correctness

At x select the proper branch of each factor, using both
published lists and the corresponding public wire. Specialize
the color inputs to each pair of constants u,v. At boundary i
the XOR over v of the outgoing histogram gives

    O_i(u) = |{a : C_(i,a)(x)=u}| mod 2.

Declare the trial valid iff every boundary 0,...,T-1 has
sum_u O_i(u)=W as an **integer**. Indeed the deficit is twice
the sum of floors of half the multiplicities, so this detects
exactly injectivity at all boundaries. Select the first valid
trial at x. These tests use just the lists. Carry-save addition,
final carries, balanced parity and conjunctions (including the
prefix of failed trials) take O(log(RTL+2)) fan-in-two depth
above them. A Section 4 converts this to whole-product controls
with poly(R,T,L) copies, including the case of no winner.

Use the same pins as A Section 4, now adding
max(0,ceil(log2(2L+5))-d0) temporary selectors for a specified
triple on d0>=3 disjoint target bits. There are O(L) assignments;
substitute their values everywhere in the issued lists and
branch tests, not in fresh smaller scalar requests. In this
extended target use two L-point banks, three anchors and a
parity pair. At each step swap (0,u) with (1,v) for each true
entry in fixed order, pairing each swap with the parity swap.
Then perform all L similarly paired identity-matching swaps.
For a valid trial the true entries are a matching; occupied
points in bank zero thus move to the next occupied names in
bank zero. No requirement is made on other points. Even for
invalid trials this gives a permutation U fixing the anchors.

For each u test movement of s_u=(0,u) under U by exactly the
two commutators in A Section 3: with anchors b',c',e',

    A'=(s_u b')(c' e'),  B'=(b' c' e'),  V'=U A' U^-1 A',
    V' B' (V')^-1 (B')^-1 = (b' s_u c') if moved, else I.

Rename to common target points by affine conjugation. Gate by
winner and O_0(u), then take parity over u and trials by A's
five-point rules and convert to the specified triple. On the
occupied part of a winning trial U is the forest product in
the original boundary-zero names, since C_T=C_0. Exactly
three occupied points move for acceptance and none for rejection.
Thus the parity is correct. The final triple can be placed at
the chosen temporary assignment; all other points are restored.
Assignments have disjoint final supports. In particular no
input wire must be clean and no color-address wire is required.

For fixed x, per real trial, the probability of invalidity is
at most

    T binom(W,2)/L + T W (2b+1) eps_H <= 1/4

eventually, by the same one-puncture replacement with the
collision predicate on the colors, then the union bound. No
conditioning on globally good roots was used in (H). Trials
are independent for this fixed x. Exhaustively check from the
lists if some x has no winner; probability <=2^h 4^(-R).
On this event alone substitute the known original factor
product using A's two W-bank construction directly with
one-bit controls, price poly(n,T,W). This gives exact correctness
on every tape. Analyze the pre-fallback law (no winner means
identity) by (H) and add at most 2^(h+1) 4^(-R) for both actual
endpoints. No fallback is needed inside the hybrids.

## 5. Stronger specialization: no color queries, two bits per row

One can even dispense with both color arguments and arbitrary
equality constants. **This alternative is sufficient by itself.**
Set d=ceil(log2 W), p0=2^(-d), K=ceil(256 n^2 / p0). Each stream
now returns the single bit that the first d terminal bits are all
zero, with just **one** explicit bit at the cursor. The only task is

    x |-> XOR_a ( U_a(y) AND V_a(y) ).

Keep the pin and the same two edits, now on bits. At each boundary
i and state a use K independent stream roots, and identify boundary
T with zero. At a fixed x write X_i(u,a) for these indicator bits,
1<=u<=K. Use just one collection, 2 T K^2 independent publications
indexed by i,e,u,v. Row a is the stream for (i-1,u,a) paired with
the stream for (i,v,P_i(e)(a)). Thus after branch selection

    E_i(u,v) = XOR_a X_(i-1)(u,a) X_i(v,P_i(a)).

The same pi_i reindexes all K explicit bits for a state jointly.
Each publication undergoes only swaps of complete two-bit pairs.
The puncture replaces d terminal bits before taking each indicator;
the independent biased bits are invariant under reindexing. There
is no conditioning. The price corresponding to (H) is at most

    2^h [ 4 T K^2 W delta + 2 T K W (2b+1) eps_H ].              (H')

**Reading.** For a fixed x first analyze independent Bernoulli(p0)
matrices. At every boundary each state has a singleton row (the
corresponding unit vector) except with total probability at most

    TW exp(-K p0/4),

since p0<=1/W and (1-p0)^(W-1)>=1/4. To recognize singleton rows,
count the ones in each outgoing row of E. Given a left row of
weight t the count is binomial on K trials with parameter

    [1-(1-2p0)^t]/2.

Indeed the right boundary is independent of the left (T>=2)
and P_i bijective. This parameter is zero at t=0, p0 at t=1,
and >=3p0/2 at t>=2 since p0<=1/4. Select rows whose counts
are in [K p0/2, 5 K p0/4]. By multiplicative Chernoff the total
misclassification probability is <=2TK exp(-K p0/48): for the
last case the downward relative deviation is at least 1/6.
The bounds are unconditional union bounds, not statements after
selecting singleton witnesses.

Among selected rows with equal outgoing E rows retain the least
index. When both events are good, equal rows are exactly copies of
the same singleton: distinct states lead to distinct next states,
distinguished by the corresponding right singleton. Thus there
is now one representative per state. Restrict E_i to retained rows
and retained columns (determined by the next outgoing matrix,
cyclically). This is precisely the matching of Section 4 with
K bank points and the retained indices as occupied points. Counts,
exact row comparisons and least-index choices cost O(log(KT))
fan-in-two depth above the scalar lists. No sequential traversal
of T layers occurs inside this Boolean wrapper.

Off the good event the same sequence of paired swaps still fixes
the anchors, so the movement test and parity still define a bit.
Check that bit from the lists against the BP on **every x** and
substitute the direct BP implementation on any disagreement.
This is a generation-time semantic check, not a printed truth
table. Per endpoint its probability of substitution is at most

    2^h [ TW exp(-K p0/4) + 2TK exp(-K p0/48)
          + TKW (2b+1) eps_H ].

The last term follows by applying the fixed-point replacement to
the bad-event indicator, not by asserting independent matrices in
the actual distribution. Add twice this bound to (H'). This is
negligible in N with A's quantitative input. The two endpoints
alone need exact fallback; no hidden metadata enters the common
pre-fallback reader.

## 6. Price and scope

In Section 5 put D=K, J=2TK^2, G=TKW; in Sections 1-4 put
D=L, J=2RT, G=RTW. For scalar list cap B, count J fresh
lists, G independent roots, J times the scalar tape cap plus
G seed lengths of fair bits. All specializations, reuses and
inverses are deterministic postprocessing. Generation takes J
scalar time bounds plus poly(N,B) time including exhaustive
semantic checks. There are O(D) temporary assignments, at most
RT(D^2+D) paired swaps across all trial products per assignment
before expansion, O(D) movement tests per trial and only
poly(n,R,T,D) further copies for wrappers, conjugations and
literal gates by A Section 4. In particular the literal price is

    poly(n,R,T,D) (B+1) <= 2^((1-xi)h+o(n))

for 0<xi<1, including the fallback. Indeed log W, log T, log D
are o(h), and in (I) the extra 2c=o(n) input bits are specialized
constants, never extra physical wires. Section 5 requires only
B<=2^((1-xi)h+o(n)) at the original h. Include public padding
where needed. Replace (A2) by the corresponding total gap above;
(A3) holds for any fixed rational 0<chi<min(xi,1/2). Hence use
A Section 8 unchanged with alpha=chi/(2+chi), eta=alpha/8,
gamma=1-alpha/3, its actual J_Q collections and its composed
size enlargement. The repair must still be recomputed. All
hybrid multipliers, including polynomially many emissions, are
poly(N). The remaining outer losses, different outer length and
small-n conventions are as in [outer](outer.md).

Even **one public arity** h0=floor(n/4) suffices in Section 5.
First restrict each h-bit BP separately to every assignment of
the other h-h0 bits, padding constants as before, still using
M0(n). Issue independent collections, use only h0 selectors for
temporary borrowing and gate each final triple by its assignment
using A's whole-product AND wrapper. Each branch restores all
wires outside the specified triple; just one branch acts.
Equivalent BPs stay equivalent in every branch. Multiply the
gap and price by 2^(h-h0) and allow poly(n) wrapper cost, i.e.
price 2^(h-xi h0+o(n)); now take chi<min(xi/4,1/2). This optional
restriction loses rate but imposes no promise on the source.

**Verdict.** Conditional handoff for arbitrary polynomial-size
original R, not a publisher. The open part is a short exact
whole-product algorithm with both local comparisons even for
Section 5's fixed parity of paired zero tests. In particular
the frontier data, pairing and cursor are private, and a
comparison only on average independent roots would not justify
the intermediate edits. No new primitive or claim on the
underlying ordinary inputs is made.
