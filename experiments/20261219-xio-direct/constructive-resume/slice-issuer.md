# Q183: learning two literal shears from weak partial agreements

Role 2 on 146675c with direct drafts. [Transfer audit](slice-audit.md),
[Q183](../slice-pairs.md), [Q130](../formula-products.md),
[plan](../plan.md). **Unconditional table-only proposal algorithm
and restricted utility theorem. Not unrestricted B.** This does
not need an evaluator for graph parities or an input spelling of
either shear. It uses both truth and rival labels at training only.
The program fitted to a point need not name its hidden component.

Use the December B contract of the audit and all the task
definitions of Q183 Section 1. For concreteness take

    alpha=1/8, g=1/4096, z=floor(n/8), B=2^z,
    h=floor(gn/10^6), p=2^-h, theta=2^-floor(h/1000),
    L=2^(z-ceil(gn)).

All assertions are eventual. The large separation of constants
is to price a simple explicit formula implementation. Everything
below is deterministic poly(N) for N=2^n, on the full permutation
table, b, question and flat. Retain the best actual proposal only
if it passes (183.1). Blank is always available. Thus the joint
outputs on equivalent spellings are identical, including the
flat, all retained gates and the blank decisions.

## 1. A concrete sufficient case

In affine input coordinates write a point above the flat as
(X,0), X=(u0,t) of length z+1, with u0 the z coordinates in
the flat and t the original switch bit. Fix any affine output
chart writing a point as (H,V) of lengths z+1,n-z-1. Let
I,J be the two halves of u0; let K,D be the two halves of
the first z+8h bits of V, rounding one half down. Within
the two chart spaces one may freely specify these coordinates.
Use any deterministic poly(N)-sized menu of such charts made
from the table and question; always include canonical input
coordinates and the identity output chart. Actual comparison
uses one fixed rule for this menu.

Let U be the tested rows of this flat and d0=|U|. Use

    pB/4 <= d0 <= 4pB.                                         (1)

The following is sufficient on the flat for a chart tried.
All additions within bit strings are XOR.

* There is a rectangle of rows I in R, J in C, and a map of
  ordered pairs of V strings

      f*(I,J) = A(I) + B0(J).

  There are >=theta d0 rows of U in this rectangle forming
  a set S. For each of them choose an ordering of its **true**
  pair, independently of other rows. On S the two V strings
  in this order are f*. Inside the rectangle on U, f* equals
  the two projected rival strings in either order on at most
  theta^16 d0 rows. No restriction on *other* wrong answers.
* For endpoints in S the (K,D) projections are unique among
  the 2d0 true endpoints in U. It suffices to take S after
  dropping collisions. On these endpoints, in the chosen
  order t, two more maps satisfy

      G*_t(K,D) = C_t(K) + D_t(D) = H + (u0,t).                 (2)

  The maps for the two t can be different. All the displayed
  component tables and the rectangle, S and orderings are
  **unknown**. No compatibility is asked for between the
  maps off these points.

Under these conditions the algorithm emits a passing literal
word. In particular it would suffice if for every polynomially
short source, b and supplied question these conditions held
on probability >=p of flats (including (1)). The thresholds
are also useful locally: a chart can work for just one
question. This is a geometric condition on the **observed
pairs**, not a comparison assumption on a generator.

Condition (1) costs only O(1/(pB)) exceptional probability by
the pair inclusion calculation in the audit. Also, for uniform
invertible output coordinates the expected number of true
endpoints with a (K,D) collision is at most
(2d0)^2 2^(-z-8h) <= 64 p^10 B under (1). If desired choose
coordinates greedily by minimizing the expected ordered collision
count under uniform basis completion. With r independent rows
chosen the chance for an as yet unseparated nonzero difference
is (2^(n-z-8h)-1)/(2^(n-r)-1); already separated differences
cost zero. This uses polynomial table work. This observation
does not ensure that the same coordinates give the additive
agreements.

The main new ingredient is a **signed** learner below. It avoids
having to pick a single lucky corner with success smaller than
the price of the rival mistakes, and avoids assuming efficient
search over unknown row and column tables.

## 2. A signed large-alphabet learner

Use a grid of Q cells, with sides of at most
A0=2^ceil((z+8h)/2) entries, and a set of d occupied cells,
one example per occupied cell, d/Q>=p^10. Grid indices and
output labels are O(n)-bit strings, labels interpreted in a
binary vector space. Each example scores at most one label +1,
at most one other label -1, all others zero. Either or both
may be absent. Zero score is also available by a fixed default.
Write r(x,y) for the score at cell x=(i,j). All score data
are at generation. Let p<=delta<=1 be one of the dyadics
used below. Suppose some a(i)+b(j), on some rectangle of this
grid, has total score >=delta d on occupied cells of the
rectangle. Outside, give it zero. No columns of a,b or sides
of the rectangle are provided.

**Claim.** One can deterministically fit a rule of total
score >=delta^5 d / 2^17. It prints each output bit by a
formula of size at most

    poly(n) A0 p^(-2000000).                                   (3)

The default may instead be a distinguished no-answer flag.
All polynomial-time claims refer to N, not to n alone. A
failed search may return default; every claimed score can
also be checked by scanning the given table.

### 2.1. Make a menu by three corners

Fill a matrix Y with the positive labels, using arbitrary
strings elsewhere. For each pivot (i0,j0) form the **whole**
candidate

    f_k(i,j)=Y(i,j0)+Y(i0,j0)+Y(i0,j).                           (4)

Each is an additive map given by two small arrays. Mark
positive cells whose correct label occurs under at least
gamma=(delta d/(8Q))^3 of all pivots, as a fraction. Choose
a list of pivots covering these marked cells greedily by
the number still uncovered. Every step covers fraction
>=gamma of the remainder by averaging. At most
ceil((1+log Q)/gamma)+1 pivots suffice (or take them all),
with log natural. Use one dummy pivot if needed. The list
length R0 is <=p^-35 eventually.

Fix the unknown comparison rectangle and additive map.
Among its positive hits, look at the unmarked ones. If they
have density b in the entire grid then a uniform choice
of i,i0,j,j0 has all four corners in that set with probability
>=b^4. Indeed average the squared fraction of common columns
of two rows, then apply Jensen also to the column densities.
Repetitions are permitted. Three such corners reproduce the
fourth by XOR. Conditioning on the first corner would give
probability <gamma if b>0, so b^4<=b gamma. At most delta d/8
positive hits were lost. This works even if the occupied
cells are chosen very nonuniformly. There is no charge for
printing the pivot search or this mark set.

Call k valid at x if no earlier menu entry gives f_k(x).
Only the first occurrence of a label is used; this test is
evaluated from (4). Put r_k(x)=r(x,f_k(x)) on valid occupied
entries. In training sum only on such entries, dividing by
d, **not** by R0 d. Denote this inner product by < , >.
Let H_k(x) be the indicator of the comparison rectangle
and equality f_k(x)=a(i)+b(j) there. Then

    sum_{k valid} H_k(x)<=1,   <r,H> >= 7 delta/8.

For each k the equality is an average over all binary
characters of products of a row sign and a column sign:
the discrepancy is itself a row string plus a column string.
Multiply the two factors by the respective rectangle indicators.
This is used for existence of an update only; nothing about
the unknown tables has to be learned explicitly.

### 2.2. Fit signed scores but select only positive weights

Set T_k=r_k-delta/8 on the training entries (T here a
target, not Q183's question). Start real scores s_k at
zero, kept in [-2,1]. Write q_k=max(s_k,0). Use potential
||T-s||^2, initially <=4R0. Stop at

    <T,q> >= delta^2/64.                                       (5)

If not stopped and ||q||^2 >= delta^2/8, simultaneously
replace s by min(s,0). This decreases the potential by
||q||^2-2<T,q> >= 3 delta^2/32. This **reset** is important:
a negative indication cannot just be printed as a positive
proposal with a negated label.

Otherwise <T,H> >= 3 delta/4 and <s,H> <= ||q|| by disjointness.
Thus <T-s,H> > delta/4. Some k and product of bounded row and
column functions have correlation >=delta/(4R0) against the
k residual with divisor d, by the character averaging above.
Here is a completely elementary search. Put

    Z(i,j)=(T_k-s_k)/4

at valid occupied entries of k and zero elsewhere. Its
absolute value is <=1. With uniform grid averaging its
correlation with a bounded product is at least
delta d/(16 R0 Q)>=p^48 eventually. Squaring twice by
Cauchy gives

    E Z(i,j) Z(i,j0) Z(i0,j) Z(i0,j0) >= p^192.

To see this first remove the row factor by squaring the
conditional column mean, then remove the two column factors
by squaring the conditional row mean for a pair of columns.
Some pivot therefore gives the stated correlation with
the product of the other three entries, a bounded row
factor times a bounded column factor. Replace each factor
by a sign via an independent common uniform threshold on
[-1,1], giving the original value in expectation. Scanning
the finitely many threshold intervals achieves at least this
gain. Scan all k and pivots. On the original scale an
update direction U, supported on one k and given there
by two sign arrays, satisfies

    <T-s,U> >= p^210,    ||U||^2 <= 1.

Add p^210 U and clip to [-2,1]. The potential decreases
by >=p^420 because the target lies inside the interval.
Update as functions on the **whole grid**, scoring only
on the training mask. No mask table is required at use.
There are fewer than p^-460 steps eventually. The additions,
resets and clipping are dyadic with O(n)-bit precision; all
searches and the loop cap are bounded poly(N). One can
stop with default at a missed update or exhausted cap.
The argument proves this does not happen under the claim.

On reaching (5), the sum of positive weights on all
training entries is <=8d/delta: indeed <r,q><=1 since
there is only one possible valid positive per cell. At
use, total the positive weights **on valid candidates**
at the cell. Above J0=1024/delta^3 issue default. This
removes at most delta^2 d/128 occupied rows, each losing
at most one positive unit. Otherwise give candidates
successive intervals of lengths q_k inside [0,J0), and
return the one covering a common threshold, or default in
a gap. The expected signed gain is at least

    (delta^2/64 - delta^2/128) d / J0 = delta^5 d / 2^17.

Choose the best single threshold by the actual score over
all interval breakpoints, with half-open intervals. This
is a deterministic selection. In particular there is no
factor R0 in the achieved utility or the requested number
of votes.

### 2.3. Formula size, including the resets

For a fixed k the operations are additions of signed constants
from two arrays followed by clipping, or clipping with upper
endpoint zero and no addition. Let S_i be the sum of all
additions through step i without clipping. After subtracting
S_i, step i just clips the previous adjusted value into
[l_i-S_i,u_i-S_i], where [l_i,u_i] is the specified interval.
Writing the adjusted endpoints as L_i,U_i, the final
adjusted value after a steps is

    max_{0<=i<=a} min(L_i,U_{i+1},...,U_a),      L_0=0.

This follows by distributing min over max at every step.
Add back S_a. Thus the issued score uses parallel sums,
one minimum and one maximum layer, not a deep iteration.
An empty history gives zero. The same computation is
used for every candidate. All sums, including unadjusted
partial sums and threshold counts, have O(n) bits after
common dyadic scaling.

Here is a loose explicit check of (3). Treat a lookup of a
single bit on one grid side as a leaf; it costs O(A0)
multiplexer nodes by a binary decision tree. Above leaves,
any parallel sum of at most p^-460 numbers costs depth
<=100 log2(p^-460+2)+O(log n) over binary Boolean gates:
reduce triples of rows to two using full adders of depth
<=16, then add two O(n)-bit numbers by a balanced OR of
carry-generation terms with balanced ANDs of propagations.
Signed sums use sufficiently wide two's complement. An
extremum among that many numbers uses parallel comparisons,
balanced trees for winner tests and OR for output bits,
depth <=4 log2(p^-460+2)+O(log n), with deterministic ties.
Use these bounds on the parallel prefix sums S_i, two
extrema, final addition and positive part; validity uses
parallel earlier-index equalities and an AND. A second
parallel sum computes each prefix of the valid weights and
the total, followed by interval tests and an OR over the
winning outputs. Even 2000 log2(p^-460+2)+O(log n) bounds
this depth, including constants, affine substitution of raw
input bits and a bounded number of parallel copies followed
by bit selection. Unfold fan-in two once, then replace
leaves by lookup trees. This is within (3). Importantly
no layer looks up a table **at the address returned by
another large table**.

## 3. Pay for the reverse update first

Work only with true endpoints whose (K,D) cells are unique.
Require at least theta d0 such cells and use the exact d/Q
check of Section 2. In (1)-(2) there are at least 2 theta d0
such cells, and their grid has Q=B p^-8 cells. Thus these
checks pass under the sufficient conditions:
d/Q>=theta p^9/2>=p^10 eventually. At the cell of (H,V)
coming from row u0 give a positive score to **both**
possible corrections H+(u0,t), one at a time as follows.

Maintain a collection of functions. A required occurrence
is one of these two answers at a unique cell. Initially
both are required. For each of t=0,1 run the learner with
delta=theta/32 and the positive target H+(u0,t) at
still-required occurrences for this t, all other scores
zero. Always keep the original d as denominator. Add a
returned function with >=delta^5 d/2^17 hits on these
requirements and remove every occurrence it meets (for
either t). If neither run reaches the threshold, stop.
Use (say) zero as the completion of a no-answer flag,
and count at least the certified hits when making the
addition. This works also when no no-answer string is
available inside the label group: use a formal flag and
complete it only after the learner's score check.
There are at most 2^18 (32/theta)^5<=theta^-6 additions
eventually, by disjoint removals.

Now for either t fewer than (theta/32)d occurrences of
G*_t on the chosen S can remain uncovered, or the learner
would have succeeded with that very comparator. Here it
is essential that (2) specifies the correction, not the
whole endpoint and not a single Boolean bit. At least
(7/8) theta d0 rows of S therefore have functions in the
collection giving both required corrections, since d<=2d0.
The two V strings on each such row differ. Enumerate
functions G(V) obtained by branching on one bit of V and
using two members of the collection in either order. The
number is at most 2n theta^-12 <=theta^-13 eventually.
Each good row has some such G working for both endpoints.
Some fixed G works for >=(7/8) theta^14 d0 rows, with
no assertion that it works elsewhere.

## 4. Learn the forward update against this actual reverse rule

For each G tried, the proposed whole word in chart
coordinates will be

    (X,Z) -> (X,Z+f_t(I,J)) -> (X+G(Z+f_t(I,J)), Z+f_t(I,J)).

Here f gives two V strings and Z is the **original** second
register. Both operations are permutations on every input.
On the flat Z=0. At an occupied cell (I,J) form the exact
signed objective as a function of its ordered pair of
proposed V strings. To receive a positive vote each output
(H,V) must have X=H+G(V). Thus there is at most one
winning ordered pair: the assignment of the two targets
to X=(u0,0),(u0,1) is forced if possible. The very same
holds for the rival even with repeated V strings. Distinct
unordered pairs cannot require the same ordered pair for
fixed X and G. Use for default a repeated V string absent
from all true and rival projections in U; this exists
since 2^(n-z-1)>4d0. Thus the input to Section 2 is
literal, including all zero-only rows.

For the G proved to exist, f* on its rectangle has signed
gain at least

    ((7/8) theta^14 - theta^16) d0 >= theta^15 d0.

The negative charge here uses **only** the projected
rivals in the rectangle, not arbitrary errors. Outside
the rectangle there is no condition. Apply Section 2
with delta=theta^15 on the B-cell forward grid. Its
d0/B>=p/4 and delta>=p. The resulting signed score is
at least

    theta^75 d0/2^17 >= theta^75 p B/2^19 > p^2 B

eventually. All choices use the table, and the final
check is the original unnormalized (183.1). Thus no
test in the word consults T, S, or the rival table.

## 5. Physical price and limits

Use Q130 Section 1 with eta=1/10 on (3). For a single
target bit of either XOR update, the other bits of its
target register include the necessary constant-size
bank. If A is the Q130 addition of q times the formula
into the target, execute A, NOT q, A, NOT q with q a
different bank bit. Both calls restore the bank other
than the target, and the net target XOR is the formula
on **every** initial bank value. The formula reads solely
the other register. The t selection is from X in the
first update; in the second, the extra branching bit is
from V. Do not substitute the first formula into the second.
The intermediate register already contains the address.
Separate affine input and output charts need not be
inverses; implement them by elimination.

Counting all bit outputs and chart gates, the length is

    poly(n) (2^ceil((z+8h)/2) p^(-2000000))^1.1.

The exponent is <= .55 z + 2200005 h + O(log n), below
z-ceil(gn) eventually since gn=n/4096 and h<=gn/10^6.
All loops, including trials of G, use only fixed
polynomial powers of N; their **other** proposals are
not printed. The cap can be enforced explicitly, returning
blank for any overflow or startup. The computation is
positive NCT with no supplied initialization: the two
XOR formulas are unconditional on the whole space. The
use of the zero input register concerns scoring only.

**Status.** This is an actual signed proposal construction
for the sufficient case, including unknown labels and
arbitrary other behavior on the flat. An equivalent
description not showing the useful structure gets the
same result. For a general short input I have no proof
that a tried pair of charts has the simultaneous sparse
agreements and rival bound on probability p of flats.
The raw source supplies neither the additive structure
nor a comparison for its own syntax. The construction
does not close the all-source utility requirement.
