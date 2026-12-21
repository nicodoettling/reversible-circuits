# Q238 direct audit, f=64, P=1984

Role 2 on 146675c with direct drafts.
[Q238](../shared-dictionary-cycle.md) Sections 1-7,
[plan](../plan.md), [signed proof](report.md) Sections 4-6,
[bilinear frame](bilinear-bottom.md) Sections 2,6-7,
[upper parameters](absorbed-bottom.md) Section 3, second option.
**Keep as a conditional transfer. No blocking error found.**
This audit uses Q238's own schedule throughout. It does not
replace it by the alternative in [cube-cycle](cube-cycle.md).
One wording correction to Section 2 and a qualification on
shared setup are below.

The target is B for each fixed polynomial positive source
bound, distinct-wire NOT/CNOT/Toffoli, unordered controls,
rightmost first, N=2^n, bounded poly(N) generation, exact
same-wire permutation on every tape, one length
Theta(N^(1-eps)), constant eps>0. Compare full words and public
fields given both equivalent spellings even at unequal lengths
for nonuniform poly(N) tests including poly(N) fresh calls
with negligible gap in N. The constant base budgets are not
the desired final comparison. Only forward generation and the
existing ordinary binary decision input enter the cycle proof.

## 1. Sizes and coefficient counts

Use b=ceil(h/2) for n/4<=h<=n-3, I=2^floor(h/2),
J=2^b, M=E L=2^(b+o(n)), W=2^floor(b/64), a=M/W,
k=2^(2 floor(b/8)), delta=k^(-1/2), T=2^floor(b/65536),
l=T^2, r=T^3, C=2^100 and m0=ceil(log2(12n)).
The powers in E,L make W^2|M and the list thresholds integral
eventually; l|r|I. All ordinary sizes here are polynomial in k
with fixed exponents since k=N^Omega(1). The affine width
d_i=a-2 i k is positive even at m0, with
d_m0=2^(63b/64+o(n)). The earlier k_up=2^(2 floor(b/20))
gives E k_up^2+(K-1)k_up<=2^(b/5+o(n)), so the stated top
padding fits. A one-hot lookup has exactly (M/W^2)W=a
columns, not M or W alone.

Write p=floor(m0/2). At height m0-j in the upper half,

    q_(m0-j) <= 64^(-j)(13+K)n + (2n+1)*64/63.

Here K=2^(2 ceil(log2(log2(n+4)))+1)-1=O(log^2 n).
I would replace "after the first few divisions" by "after
ceil(log_64(13+K)) divisions": a fixed number need not be
enough. This many divisions are available above p. In
particular q_p=O(n), and

    q_1 <= 64^(-(p-1)) q_p + 33*64/63
        <= O(n^(-2)) + 33*64/63 < 64

eventually. The last cycle assigns zero or one old term to
each of its 64 groups and pads to one. It does not append
32 products at height zero. No multiplication of counts
by 31 or by 64 along a single branch is hidden here.

## 2. A call ledger for shared matrices

Use one simple ring of 64 consecutive groups, not 64 rings.
Make every sharing at a **new call** with fresh internal
randomness. Keep each public constant fixed across the I
rows, and draw its five coefficients once across the rows;
for a private entry draw five per row. Share formal zero
entries too. The full five-cube sum of a monomial of degree
<=4 vanishes since some variable is absent. Thus every
punctured group returns its own summands, including the
affine term only at group one. The two incident G blocks
are fresh matrices and each edge adds the same Gs+e' at
both ends. The cap, any hit positions, and the padding
of unit pairs are computed once per edge and row. Only
the private coefficients depend on hit positions. This
gives the exact XOR for arbitrary prescribed parent
matrices, including padded ones.

The following scopes of fixing randomness are different:

1. At entry to height i>=1 one may fix arbitrary parent
   matrices, the complete list of companion coefficients,
   the true target row for a genuine comparison, and
   any prior outside transcript of polynomial length.
   For an arbitrary-table bound use the prescribed target
   table instead of the true private row. The next node's
   internal tapes are fresh. The nonuniform pointwise
   estimates allow hardwiring these data; an input chosen
   from earlier, independent calls is covered. This is
   not conditioning the current invocation on its output.
2. At height one each vertex before caps has the full
   (238.1) law even given the above data. Each inherited
   entry is masked by its own random linear form at a
   nonzero point. The last 2k columns of D and last 2k
   coordinates of w have independent uniform edge sources.
   Use d_1+2k=a. Distinct formal occurrences of identical
   lookup matrices must use distinct random forms. The
   dictionaries A,B,D at this one vertex are common to
   the entire batch, not independent samples per row.
3. Enlarge the single physical group comparison to the
   full I rows **before** using any stopped products.
   Given the supplied A,B,D, true records and raw noise
   of this group and one publication, generate other
   groups on these same matrices and run their actual
   channels with independent coins. Do not fix prior
   publications of these groups when using the averaged
   comparison. In a sequential implementation they can
   all be regenerated in the postprocessor. A uniform
   physical designation from cyclic relabeling is
   independent of the ordered iid data, even conditional
   on A,B,D. Include the relabeling and undo it for
   wiring. No constant is summed over groups or rows.
4. In a stopped product involving two terminal vertices,
   no earlier use of their sampled dictionaries is held
   fixed separately. Sample the other vertices conditional
   on the **two enlarged inputs**, generating the entire
   surrounding signed branch and test afterwards. Two
   distinct nonzero five-bit points in one group have
   rank two; sample three free coefficients and complete
   the two pivots for each public entry once, and for
   every private entry separately. In different groups
   use one pivot each. Nonadjacency gives disjoint incident
   edge sets. Copy the supplied edge matrix and all private
   edge tapes at the mates, including a common neighbor
   if applicable. Retain the supplied raw errors for
   deterministic caps. The selected enlarged inputs
   are independent; the other 1982 inputs need not be.
   A single-vertex completion is identical with one pivot.

The same order works when all target parent coefficients
are zero in the dummy and when a non-challenged hole gets
an arbitrary shift. Which branch is expanded, stopped or
absorbed is a choice in the proof expression, not a filter
on current publication coins. For an adaptive outside
computation depending on a current result, regenerate that
computation **after** inserting the result. If it makes
additional honest calls on their prescribed data, they
use fresh randomness. For a fixed signed branch regenerate
each occurrence with that branch's prescribed input. A
signed argument may depend on the sampled edge response
through a table. It cannot require a later opening of that
response.

**Setup qualification.** Section 1's independent group coins
given the common matrices, and generation of the other groups
from the challenged view, matter. If additional shared setup
coins influence the group algorithms, they must either be
available with their actual joint law in the compared view
for this completion, or be independent postprocessing coins.
An unprovided private master shared across groups would not
be justified by the single-group marginal. No such master
is needed for the reduction. A global control cannot be
chosen independently by every group and charged once.

## 3. Completed branches, switches and top use

Keep *exactly the same public parent constants* on both
sides of the signed comparison. A dummy replaces only one
row's private entries by zero; its unshifted value is zero
regardless of the public matrices. At exposed vertices
(empty, singleton or two neighbors) all private shared
target evaluations have parent-independent law, even given
all the current public evaluations and companions. In an
adjacent pair the internal edge is one common tape; copy
its boundary edges at the unexposed neighbors. This argument
does not require the public evaluations as a whole to be
independent of the original public constants.

Deleting these vertices leaves a connected graph even
across a 31-point boundary. The combined dummy coefficient
is 1[0 absent]+1[2 absent]-1[both absent]=1. For a surviving
tree edge only, first undo its target cap by coupling.
Take the ordinary M by k matrix as this entire edge's G
and one response as the target contribution at **both**
ends. Generate the private companion seeds and caps once
per row on it. Insert G into the two actual affine blocks.
All further public sharings, uses at any address, clear or
correction fields and all repeated calls of these children
within this expression must use those blocks. Their local
sharing coins are separate even when their parent blocks
are equal. Generate any earlier fair substitutions and
later genuine ones on their prescribed edges. Neither
simulated end reads a private target seed, error or
target hit coefficients on this edge. The dummy's shift
is the parent answer, independent of this fresh G and
response at entry. The reduction is averaged over **its
own** G: the fixing in point 1 of Section 2 applies to
the parent, not a sampled descendant edge being changed.
No comparison on an exposed edge is used.

After these substitutions tree variables give a bijection
to all surviving table arguments of the required XOR,
by eliminating leaves. This sum is the true parent answer
plus exposed answers in both cases; every possible shift
in a completed dummy term is at a surviving vertex. Public
arrays and companion records survive the coupling. Only
the other target information is no longer needed. This is
an equality for the joint arguments before running the
remaining signed channels, not a claim that conditioned
outputs of those channels are independent.

At the older complete graph retain the original k_up
edges. In the accumulator step the old (root,j) edge
appears in only the two table arguments, even after earlier
absorptions; the updated root table depends on their XOR.
Perform the ordinary changes rebuilding both descendants
on the same supplied top matrix, including all companion
uses. The fresh reversal needs a response only at this
step. At the subsequent genuine endpoint the fresh input
has just that active port, zero unused private coefficients
and the actual fixed padded public matrices. Use the
pointwise difference estimate there, not a leaf estimate
for an independently uniform port. Thus even a new input
constructed as a function of earlier tapes has the
appropriate interface. This is the bilinear frame's
one-accumulator proof, not an ordinary use of (238.1).

## 4. Signed budget and totality

Use the positive terminal algorithms on arbitrary inputs,
without access to the true missing target except in the
comparison test. Let t=M/(8T), zeta_1=2 I (8 exp(1) T
delta)^t. The terminal cap probability over all I rows on
both incident edges is at most zeta_1 by the subset union
bound at t. Keep raw and capped tapes together if needed
in the postprocessor. Define a fixed placeholder on an
oversized clear list in the hypothetical iid comparison,
never needed on actual capped data. Postprocess with the
same designated dummy on both sides, then pay the honest
overflow once. The Boolean to bounded-test factor is two.
Including both endpoint couplings,

    b_0 <= 2(1/(64 C)+1/(64 C))+4 zeta_1 <= 1/(4 C).

An arbitrary supplied answer in Sim need not have sparse
noise. Its correction/overflow rule uses that answer with
the fixed dummy fallback. Other clear rows have their
actual coefficients and capped tapes outside the inner
printer. Exact Real arithmetic holds on every tape.

Write A_j for absolute list length, L_j for the bounded-test
estimate on arbitrary simulated arguments. Initially
A_0=L_0=1. The three terms with holes 0,2 and {0,2} have
mass 1+1-1=1. Their list count is <=2 A_j + A_j^2.
The second term alone costs L_j. The first minus third
has one shifted S and a genuine difference at 2; at j=0
use single-vertex completion with the shifted positive
channel inside the test, not a comparison for its arbitrary
argument. For j>=1 fix the shared inputs, then use the
signed product estimate on independent private calls.
Thus L_(j+1)<=L_j(1+b_j)+sigma_j. Mass one alone would
not give this estimate.

Before the first stop there are <=1+2P low exposure sets;
including the last difference gives at most three. Over
the four expressions the stop count is at most
4P(1+2P)=31,497,984. At j=0 expand the third difference
into two ordinary channels and use the independent-input
completion. The cost is <=2(b_0^2+sigma_0) per stop.
Above it, L_j<=1+2/C implies (1+L_j)L_j^P<6, so including
the other difference or shifted factors costs at most
6 b_j^2+sigma_j. Six times the count is 188,987,904<2^28.
The completed count times P is also <=31,497,984.
Expanding a signed branch for an ordinary switch costs
at most (1+A_j)^P. Thus C=2^100 comfortably bounds each
coefficient in Q238 Section 6, with eta the ordinary gap
on [-1,1] tests (double a Boolean version).

For j+1>=2 use the tile bound of Section 6. Indeed
log2(M/W^2)=31b/32+o(n), log2(W^2 delta)<=-3b/32+1,
so the 17-hit cost is <=2^(-20b/32+o(n)), and the n+1
hit cost is <=2^(-Omega(n^2)). No use of the former
as negligible in N. With x_j=2^(-2^j)/(2C) and dyadic
sigma_j=x_(j+1)/(8C), one has C x_j^2=x_(j+1)/2.
For j+1<=p the log base two of (1+A_j)^P/x_(j+1)
is O_P(sqrt(n)); otherwise it is O_P(n). The terminal,
ordinary and applicable cap costs therefore fit the
remaining quarter eventually. Induct b_j<=x_j and
L_j<=exp(sum_i(x_i+sigma_i))<=1+2/C simultaneously
using sum_i 2^(-2^i)<1. This gives b_m0<=N^(-12)
and A_m0<=3^(2^m0-1)<N^40 as 24 log2(3)<39.

The signed product lemma uses a constant number <=1984
of signed factors. Sample the original suffix branches
for its dyadic clipping estimate; do not recursively
sample an estimator of an estimator. Per level its
enlargement is 2^O_P(2^j) on test size plus a common
polynomial branch budget inside that factor. The product
over the levels is 2^O_P(n)=poly(N). At the final upper
accumulator stop, for each fixed exponent c' the cited
cutoff 12q'>c'+50 still beats the possible N^40 list
and K^O(q') terms. It is not a change to the issuer.
The level m0 bound alone is only inverse polynomial.

## 5. Price and limit

P^m0=poly(n). Per leaf 3Ma common matrix bits and 3a
named-column controls fit: a=M/W, W>=T^1024. The clear
calculation uses three parities, one pointwise product
and two capped lists of size <=M/(8T); add the canonical
M/T corrections, flags and all copies. A proposed
publisher must separately meet the same poly(n) M/T global
and poly(n) T group bounds. Its common controls must be
identical across the I rows. The prescribed Q228 parity
and product layout then gives poly(n) T^2 per subbank,
hence the stated scalar bound
2^o(n)[(I+J) M/T+(I/r)(r+J) T^2]<=2^(h-v+o(n)).
One cannot infer a price for an arbitrary a by a array.

**First open operation:** construct the bounded positive
joint issuer at (238.1) including deletion on arbitrary
answers. This review checks the reduction, not that issuer
or the separate upper frame, array and outer hypotheses.
The original conditional xi=1/(4*65536) and
eps=xi/[144(8+xi)] are unchanged.
