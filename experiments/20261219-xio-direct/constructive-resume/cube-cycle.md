# Five-cube cycles: joint completion, one remaining product

Role 2 on 146675c with direct drafts.
[Checkpoint](cube-cycle-checkpoint.md), [plan](../plan.md),
[Q160](../fair-tiles.md), [absorbed bottom](absorbed-bottom.md),
[bilinear bottom](bilinear-bottom.md) Sections 4-7,
[two holes](report.md) Sections 4-6.
**Verdict: keep as a conditional transfer, with the connected
cycle, cap dimensions and height accounting below.** I find no
need for a comparison at a fixed ordinary matrix, or for a
challenge opening. The terminal positive publisher remains open.
The shorter splice in Section 7 need not use Q160 at all.

B means every fixed polynomial positive source bound on n wires,
distinct-wire NOT/CNOT/Toffoli with unordered controls, rightmost
gate first, N=2^n, bounded poly(N) generation, exact same-wire action
on every tape, one length Theta(N^(1-eps)), constant eps>0. Compare
the complete words and public fields given both equivalent inputs
even at unequal lengths with negligible gap in N for nonuniform
poly(N) tests including poly(N) fresh calls. Constant comparison
bounds below are intermediate only. This is not a uniform-word law.

## 1. Parent and cycle

Keep the second dimensions of absorbed bottom: scalar height
n/4<=h<=n-3, b=ceil(h/2), I=2^floor(h/2), J=2^b, M=2^(b+o(n)),
W=2^floor(b/64), T=2^floor(b/65536), k_b=2^(2 floor(b/8)).
Use B=M/W below for an axis width, distinct from the contract.
One invocation comprises **all I rows**. A parent has public
binary dictionaries D and J_j,K_j with M rows, the latter two
of width B, and arbitrary private coefficients per row. Its
pointwise table is

    Phi = D z + sum_(j=1)^q (J_j a_j) .* (K_j b_j).              (1)

Here .* is coordinatewise multiplication. Parameters in (1)
can be fixed arbitrarily, including identical dictionaries or
zero coefficients. For a Q160 packet after (D3), D consists of
the two incident linear dictionaries, z their actual port
coefficients. The J_j,K_j at (t,x,y) pick (t,x) and (t,y).
The old tile products and the two sets of n^2 port products
give (1) after absorbing the switch bits on the left. Keep
the original raw tapes outside this encoding. In particular
none of the one-hot dictionaries depends on any target hit,
flag or private factor. This is for one packet per row,
not a concatenated pool.

Use the following choices:

    k1=2^(2 floor(5b/16)),     delta1=k1^(-1/2),
    P=8*31=248,                C=2^100,
    s=ceil(log_8(4 n^2)),      m0=ceil(log2(12n)),
    m7=m0-s-1.

Use sufficiently large n so m7>=1. In the first splice take
m7 old cycles including the Q160 cycle and then s intermediate
new cycles and one terminal new cycle, descending from parent
to leaf. The complete graph and frame are above these m0
levels. Use the actual smaller m7 in the old rank schedule.
With Ktop=2^(2 ceil(log2(log2(n+4)))+1)-1, the bottom
number of products before the new cycles is

    (14+Ktop-1+2(m7-1))n + 2 n^2 <= 4 n^2

eventually, and 2 k_b<=3 k1. Pad to q0=4 n^2 and linear
width 3 k1 by zeros. These are formal padding coordinates.

Each new level uses **one P-cycle**, with eight consecutive
groups of 31 vertices. Assign disjoint lists of the q terms
to the groups, padded to ceil(q/8) each. Partition the
linear columns with their coefficients as well, padding each
group's block to k1. Use distinct formal variables even when
their original values are the same. In each group identify its
31 points with the nonzero elements of F2^5. Share every public
entry in its assignment by the evaluations of its prescribed
constant plus a fresh uniform linear form. Do this **once**
across all I rows. Share every private entry the same way with
fresh independent forms in each row. This applies to every
padded position too. The degree of any resulting scalar
monomial in the five variables is at most four, since the
public and private factors in each contraction both vary.
Each multilinear monomial misses a variable, so has zero
sum over the full cube in F2. The punctured sum therefore
returns the assigned parent part, for every tape. Summing
over groups returns (1). Do not give each group a separate
edge cycle: the following proof needs a single conserved XOR.

## 2. New edges and terminal law

Each edge has one independent fair M by k1 matrix G shared
across the invocation, and independent uniform k1-bit p and
independent length-M iid rate-delta1 bits e per row. Each
edge contribution Gp+e occurs identically at its two ends.
At intermediate levels replace e by ecap: in a tile with
at most three hits use the actual hits, otherwise set that
tile to zero. Use the same result at both ends. Encode it
using three products of the same two public axis dictionaries
as above. In each tile use one pair of unit vectors at each
retained hit in fixed order and zero pairs for unused lanes.
One formal product position handles one hit **per tile**;
the (t,x),(t,y) array widths are B. No selected coordinate
is part of a public dictionary. Use G,p for the linear portion.

The intermediate child again has shape (1) with linear width
k1+2 k1=3 k1 and product count

    q_(j+1) = ceil(q_j/8)+6.

Thus q_s <= q0/8^s + (55/8) sum_(i=0)^(s-1) 8^(-i)
<=1+55/7 <9. It is integral, so the final eight groups each
need just one product after padding. At the terminal cycle
add the two edge contributions directly as value summands,
not as six more products. For actual generation use the
[Q238](../shared-dictionary-cycle.md) terminal convention:
replace the entire error by zero on weight >M/(8T), once
per edge and row at both ends. This protects the price of
the clear branch even on extreme tapes. The independent
**uncapped** law below is the comparison goal.
Every level preserves the XOR identically, including on all
cap failures.

At one terminal vertex before that cap the law on the whole batch is:

* J0,K0 independent uniform M by B, and D0 independent
  uniform M by 3 k1, shared across every row. The three
  k1 blocks of D0 are the assigned block and the two edge
  matrices in a fixed order.
* For every row, independently of these and of all other
  rows, a,b uniform B-vectors, z uniform of length 3 k1,
  and e-,e+ independent full iid rate-delta1 tables.
  The answer is

      (J0 a) .* (K0 b) + D0 z + e- + e+.                       (2)

The uniform law is for actual formal coefficients, including
the two edge seeds as distinct parts of z. The two noise
rates are k1^(-1/2), not (3 k1)^(-1/2). One-point uniformity
of every shared formal bit and independence of the two new
edges prove the statement for every fixed parent.

The missing algorithms are bounded positive Real on all
these packets and Sim on the same public matrices, all
companion packets and an arbitrary M-bit supplied target
answer, **without** its private a,b,z,e-,e+. Compare their
whole publications on genuine data with the full original
input law and the designation included. A leaf Boolean gap
and honest probability of more than M/T errors in the
designated row each <=1/(64 C) at the enlarged polynomial
sizes suffice. These are goals, not new assumptions. Include
the Q228 deterministic corrections, Real clear overflow and
Sim designated dummy. At genuine inputs one common dummy
convention is shared postprocessing given the full tapes;
changing only the Real designated overflow costs its honest
probability. At one vertex couple both incoming tapes in
all I rows to their iid versions. With t=M/(8T)+1 integral
eventually, a single cap occurs with probability at most

    z0=(3 M delta1/t)^t <= (24 T delta1)^t.

On the iid comparison extend an unrenderable clear branch
by fixed placeholders. This is only a bounded extension;
it agrees on every capped input. The bounded-test gap
b_0<=4/(64 C)+8 I z0<=1/(4 C) follows by charging the
two endpoint couplings. The cap outcomes can be carried as
deterministic postprocessing of raw tapes when copying
an edge; the vertex algorithm needs only the capped answers
and records.
The positive Sim has test bound one for every supplied
table including inconsistent ones.

A subbank version uses I/T^3 subbanks of T^3, and for
example T groups of T^2 within one. A one-group comparison
including all three matrices and all that group's inputs
suffices if the other groups are independently implementable
conditional on those matrices and fixed public layout. Generate
them jointly on the supplied matrices, never with new ones.
A uniform physical designation suffices with the Q228 shift
of the complete private packets and labels within the subbank.
The shift is one of the retained fields and acts only at
this positive invocation. For arbitrary fixed logical target,
the actual physical input law given the matrices is invariant
under these shifts. No budget is summed over groups.

## 3. Stopped comparisons

Here is the conditional sampler at the only step using the
averaged terminal comparison. Fix **all** parent constants
and companion rows. For two distinct points of one cube group
the two nonzero binary row vectors are linearly independent.
Their evaluation map on five uniform coefficients thus has
rank two, for every prescribed constant. Sample free columns
and complete two pivot entries of the sharing forms for each
assigned bit. For different groups the forms are independent,
so instead complete one pivot per affected group. For the
public matrices do this once, using the two supplied **whole
public evaluations**; for coefficients do it independently
in each of the I rows. The law for all these arrays is
the product of the two correct marginals. This holds under
the fixed dummy target just as under the real target, including
if the entire parent D is prescribed or repeated.

A nonadjacent pair has four distinct incident edges, also
at group boundaries and the wrap. Their matrices and all
private packet components are independent across the two
vertices. Attach each supplied edge matrix at its mate, and
copy the supplied seeds and both occurrences of each error
at the corresponding rows. Draw all unused edges freshly.
Complete all the other vertices, including any neighbor of
both selected vertices. This uses the genuine full inputs
included at the stopped comparison, not dishonest access to
a Sim argument. Complete in logical order, applying any
leaf permutations in their actual places. Conditioning is
on inputs, not on publication coins or test outputs. The
one-vertex completion is the same with a single equation.

At higher steps the child estimate is pointwise on arbitrary
dictionaries and private inputs. One may fix all the sharing
and aliases *for the signed product bound*, and invoke the
different child channels with independent private randomness.
This does not license fixing a matrix at an ordinary switch.

## 4. Completed terms and switches

Use the three-term simulator of two holes Section 5 with
nonadjacent holes 0 and 2 on the **whole** cycle. At the
target row use zero private parent coefficients with the
**same** public parent as in Real. This dummy has value
zero. Generate the same sharing law about these constants;
at a chosen hole shift the table argument by the requested
parent value Y. With Q(A,r) denoting simulation at A, shift
at r and honest channels elsewhere, the signed simulator is

    Q({0},0) + Q({2},2) - Q({0,2},0).                           (3)

In an expansion of the genuine comparison, stop at the
first two nonadjacent differences. A completed exposure set
E is empty, a singleton or two neighbors. Its coefficient
on the dummy side is one: the two indicators for avoiding
one hole minus their product, and E cannot meet both holes.

Retain all public arrays and the companion input data. They
are independent of the target private constants: public
sharing uses the same fixed constants on both sides, and
private sharing randomness is fresh across rows. The one
or two target evaluations at E are uniform even conditional
on those arrays, by the rank calculation. At adjacent
vertices an internal exposed edge is a **single** common
tape, not two independent ones. Exposed boundary tapes
stay attached at the surviving ends. This joint distribution
is independent of the parent target row; it need not be
independent of the public matrices. In particular this
proof does not require the entire set of public evaluations
to hide a change of **public** parent constants.

The surviving graph is connected. Use a spanning tree,
changing only target contributions on its edges. No edge
meeting E is changed. Both surviving endpoints use their
target only through table arguments of S, even if a hole
there has a shift. In particular no terminal private seed,
error, or intermediate hit factor of that edge is separately
needed. For a capped edge first undo the cap for this one
target string, coupling both occurrences. Do not remove the
companion caps. For the ordinary change take the fresh
ordinary M by k1 matrix as that edge's G. Generate all
companion rows on it, both copies in the child's public
dictionary, all later public sharings of those copies,
all fixed axis dictionaries, and all other uses in the
published fields. Use the supplied response **twice** in
the two target tables, with their respective other terms.
Earlier changed edges use one independent uniform table
each, still twice. No trial calls for any opening or for
forming unit hit pairs from that response. At a terminal
edge undo only its target weight cap, costing <=2 z0.

For one change on bounded tests the charge is at most
eta_M(k1)+2 zeta at intermediate levels and eta_M(k1)+2 z0 at
the terminal level, with the ordinary binary input exactly
as in bilinear bottom Section 1. Here

    zeta <= (M/W^2) binom(W^2,4) delta1^4
          <= (M/W^2)(W^2/sqrt(k1))^4
           = 2^(-5b/32+o(n)).                                  (4)

Indeed the log exponents are 31/32 and 4(1/32-5/16).
A rank-three cap at the smaller k_b is not justified by
this union bound. M,N and all enlarged test sizes are
polynomial in k1. Using even the same G as a public child
entry is allowed: it is supplied unconditionally and the
whole computation is resampled around it. The prescribed
dictionary at the *parent* is not this new ordinary matrix.

Conditional on the remaining data after the switches, the
independent uniform tree tables map bijectively to the
surviving table tuples with XOR equal to

    Y + XOR_(j in E) exposed_answer_j.

Assign the edges from the leaves inward to see the bijection.
Every incident term, including all boundary aliases and
any shift inside a surviving S argument, is accounted for
by the one global sum. The target evaluations at unexposed
vertices need not be independent of those at E; after
this averaging their effect is only the displayed total.
Thus all completed terms of (3) cancel against the
corresponding honest expansion up to the stated changes.
Independent disjoint cycles would instead leave several
totals and the single shift would not justify this step.

## 5. Arbitrary arguments and the absolute lists

Use A_i for list length, L_i for the signed test bound on
arbitrary tables with fixed companions and parameters, b_i
for the genuine bounded-test difference. Height i counts
up from the terminal issuer. Each constituent channel is
total; mass of (3) is exactly one, A_0=L_0=1 and
A_(i+1)<=2 A_i+A_i^2<=3 A_i^2. The arbitrary bound is
not inferred from mass one. The second summand of (3)
costs L_i. The first minus the third has one shifted S
and a genuine difference at vertex 2. At i=0 integrate
the shifted **positive** channel inside the test via the
one-vertex completion at 2; no comparison on a shifted
terminal input is requested. Later fix the sharing and
apply the independent signed product estimate from two
holes Section 4 with slack sigma_i. Hence

    L_(i+1) <= L_i(1+b_i)+sigma_i.                              (5)

For the genuine bound the two nonadjacent differences
selected in a stop cost b_i^2, up to slack. At i=0 use
their product law including both full inputs and Section
3 completion inside the joint test. Any third difference
can be expanded into two ordinary channels. Later apply
the pointwise product estimate at the fixed inputs.
There are at most three differences at a stop and the
others are S or honest, possibly shifted S. For fixed
P<=248 there are <=1+2P low exposure sets and
<=P(1+2P) stops per expression. With L_i<=1+2^(-90)
one has L_i^P (1+L_i)<4. Thus a stop costs at most
4(b_i^2+sigma_i). Each completed exposure costs at most
P(1+A_i)^P eta_i per expression by expanding the lists
for the ordinary switches. Counting all four expressions
gives, with room in C=2^100,

    b_(i+1) <= C [ b_i^2+sigma_i+(1+A_i)^P eta_i ].            (6)

Here eta_i includes only this level's edge costs. This
uses the actual small bound in (5), not the crude 3^P
estimate from the seven-cycle proof.

Take a_i=2^(-2^i)/(2C) and sigma_i=a_(i+1)/(8C). Induct
b_i<=a_i and L_i<=1+2^(-90): the product bound from
(5) is <=exp(sum_j(a_j+sigma_j))<=1+2^(-90), and
C a_i^2=a_(i+1)/2. Require
(1+A_i)^P eta_i<=a_(i+1)/(4C). At i=0 both the ordinary
and terminal cap costs are negligible. At 1<=i<=s the extra (4) suffices:
log2((1+A_i)^P/a_(i+1))=O_P(2^s)=O(n^(2/3))=o(b).
At higher levels use the original negligible terms
including Q160's own error if used. Do **not** substitute
the inverse-polynomial cap error (4) at all heights.
Since 2^m0<24n, A_i<=3^(2^i-1)<=N^40 and the ordinary
negligible terms suffice at every enlarged polynomial size.
The signed-test size cost per step is a factor
2^O_P(2^i) on test size plus a common polynomial work
budget inside the factor, from the sampling and clipping
proof in two holes Section 4. Its product through m0 is
polynomial in N. The honest tree size <=248^m0 is polynomial
in n. At the top b_m0<=N^(-12). This is why the added
cycles replace height rather than simply being appended
above an unchanged m0; the latter list estimate would
not give a fixed polynomial in N.

## 6. Splice at the original Q160 packet

The new s+1 levels give pointwise estimates at the Q160
packet *even for arbitrary fixed incoming dictionaries*.
At the original seven-vertex step this is now a positive
height child in (5)-(6), not the averaged terminal issuer.
Always keep its actual public pair D_,D+ and the axis
matrices. In a true packet the coefficients of the two
parts of D are the supplied translated outgoing and
untranslated incoming port seeds. On an arbitrary table
the signed child uses the prescribed public pair, companion
packets and that table only. It never uses the unexposed
target's raw nonlinear factors as public data.

Consequently the existing Q160 changes have their original
interfaces. In a completed seven-vertex term the two
possibly exposed neighbors involve just one doubly seen
color share. Keep one uniform translation on that edge
with a common port product. Each other singly exposed
seed is independently uniform even at fixed shares.
Conditional on the old incoming affine matrix, (D1)
can be sampled on the two color classes with one new
ordinary matrix fixed by its supplied value. On a
changed tree edge use Q160's single transformed matrix
and transformed response plus its independent summand,
extend (D1) by XOR, and use the same table twice, once
with the prescribed known translation. Resample all
public sharing below those vertices on that D pair.
No true target factor or rank is supplied there. For
an old stop the nonadjacent pairs have the original
four-edge (D1) completion (each class retains a free edge);
alternatively, the improved pointwise bound allows fixing
the old sharing in the stopped product. Thus no new
ordinary assumption or matrix alias is introduced. Use
the original negligible Q160 charge at this one step.

## 7. Shorter splice and physical interface

Keep m7 old cycles but make **all m7 upper-type cycles**
with (4a) of bilinear bottom and the second dimensions of
absorbed bottom Section 3, i.e. no seven-vertex absorption
at the end. Use its arbitrary G as the parent affine
dictionary. The number of linear positions is at most
E k_up^2+(Ktop-1+2m7)k_up, k_up=2^(2 floor(b/20)).
It is <=2^(b/5+o(n))<3 k1 eventually. The number of
tile products is (14+Ktop-1+2m7)n<=4 n^2. The same
one-hot encoding gives exactly (1). Sections 1-5 apply
without D1, color translations, Q160 randomization or
conditioning on fresh ordinary matrices at the leaf.
Here the old m7 upper levels still have the original n
caps and negligible cost. Both splices have m0 levels.

All public matrices in (2) are globally shared in the
invocation. A clear row uses 2B+3 k1 named global column
controls paired with private row bits and one product of
parities, and the two terminal lists of length <=M/(8T).
Since W>=T^1024 and k1=o(M/T), this is within poly(n) M/T
global. The M by B bit storage is polynomial in N, not
a fresh group-addressed control at every physical row.
The same limits must hold for the *proposed publisher*:
poly(n) M/T global, poly(n) T per group and poly(n) T^2
per subbank, including all fields and copies. The fixed
parities and correction and clear choices use the Q228
and bilinear-bottom rendering rules. Intermediate formal
inputs and sharing random bits are private, not printed
alongside the leaf. The resulting conditional scalar bill
is still

    2^o(n) [(I+J) M/T + (I/T^3)(T^3+J) T^2]
        <= 2^(h-floor(b/65536)+o(n)).

The top single accumulator uses the **old** complete
graph edge and frame inputs, not (2) as an ordinary
stream. At a fresh absorption its single new genuine
edge is a legal input with all other private positions
zero, on the actual padded public dictionary. Its two
ordinary switches rebuild all later sharings and companion
uses from that supplied matrix, and its temporary uniform
table needs only the S argument. The top pointwise bound
N^(-12), length N^40 and test enlargement are precisely
the hypotheses of bilinear bottom Section 6: at any fixed
requested exponent c' stop at q' differences, 12q'>c'+50,
eventually q'<ceil(log2(log2(n+4))). The old exposure
and frame argument and the array/outer handoff are separate
dependencies, not recertified here. The same conditional
xi=1/(4*65536), eps=xi/[144(8+xi)] would result.

## 8. Check of the concurrent Q238 text, Sections 1-7

[Q238](../shared-dictionary-cycle.md) uses a different
consistent schedule. **Keep as a conditional transfer;
no blocking issue found.** Its direct replacement runs
all m0 levels with one P=1984 cycle per level, k=k_b
throughout, and linear width B-2 i k at height i. The
linear part is assigned only to group one; the other
groups still share formal zero blocks. B=2^(63b/64+o(n))
dominates both 2m0 k and the original frame and complete
graph width above, so all extensions are legitimate.
After concatenating the two fresh k blocks the final
affine width is exactly B. The three equal-width matrices
of (238.1) are independent at a vertex. The raw e0,e1
remain separate, before the weight cap in actual issuance.
This is not the 3 k1 affine width or noise rate of (2).

The proof above did not use any property of the number
eight except counting, the product recurrence and the
linear capacity. For Q238 the signed constants can be
checked directly: for L<=1+2/C one has L^1984<2,
the four expressions contribute <=4 P(1+2P) stops at
<=6(b_i^2+sigma_i) each, and <=4(1+2P) completed sets
with <=P changes each. Both prefactors are <2^28<C.
The simultaneous product estimate is valid since
sum_(i>=0) 2^(-2^i)<1 and the slack sum is smaller still.
The terminal weight bound of Section 2 applies with k_b;
multiplication by I and bounded-test constants is harmless.
For upper n caps, W^2 delta<=2^(-3b/32+1) suffices.
For lower 16 caps the probability exponent is
(31-17*3)b/32+o(n)=-20b/32+o(n), whereas the log
of the signed multiplier and reciprocal target at those
steps is O_P(sqrt(n)). At the midpoint the upper recurrence
has contracted (14+Ktop-1)n to O(n); at height one the
remaining additive bound 33*64/63 plus o(1) fits 64.
The residual ordinary term is always the independent
input at k_b on this new ring; k_up applies above it.
Sections 3-5 here check the sharing, signed completion,
unconditional switches and arbitrary input cases for
exactly this group geometry too. The all-tape terminal
cap of Q238 is material for the price; absent it the
clear lists need not fit on arbitrary tapes.

**Optional smaller ring, unchanged (238.1).** Keep every
width, height cut and ordinary input of Q238. Use 24
groups (P=744) and 10 instead of 16 for the lower
intermediate cap. The lower exponent becomes
(31-11*3)b/32+o(n)=-2b/32+o(n), enough against
O_P(sqrt(n)) in the log. At the midpoint the upper
bound is still O(n), and

    q_1 <= O(n) 24^(-(floor(m0/2)-1)) + 21*24/23 <24

eventually, as log2(24)/2>1. Hence one terminal product
still suffices. The ring need not have power-of-two
length; no uniform draw of a vertex is used. Alternatively
keep eight groups and use k1 on the intermediate levels
of Section 1 but k_b on the terminal one, prescribing the
top affine width by subtracting the actual two edge widths
at each level from B and sharing the linear part in just
the first group. This also reaches exactly (238.1) when
the other parameters of Sections 1-5 are used.

**First open operation:** the positive whole-publication
issuer for one product, one linear term and the two iid
errors, including a total record-deletion algorithm. No
one-block single-product comparison, including for (238.1),
is proved by the sharing identity or by the cap estimates.
