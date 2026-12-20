# Q33. Many different adaptive trees, even with exceptions

20 December 2026. **Author proof, unconditional at restricted scope.**
This is an application of [Q32](fixed-subcubes.md) to descriptions of
scalar bits. The compiler fits a tree on each actual restriction. It
does not require or publish a tree from either input spelling.

## 1. Sufficient condition

Use [comparison B](plan.md), N=2^n, an arbitrary fixed polynomial input
bound. Fix g>=1 an integer and rational 0<epsilon<1. A tree on n bits
may adaptively choose a nonempty set of <=g still available bits.
Apply **any partition** of their possible strings into nonempty classes,
branch on the class, and discard that entire set on this path. Different
children may have unrelated subsequent tests. Leaves have bit values;
an ordinary decision tree is g=1. There need not be a global ordering
or grouping, nor must the same point depend on the same wires across
output bits.

For each of P and P^(-1), require that n independent binary linear
combinations of its output bits have, individually,

    number of tree leaves <= N^(1-epsilon),
    number of point errors <= N^(1-epsilon).                       (33.1)

The error sets can differ and do not have to be identified. No
restriction on unused intermediate wires of the original spelling is
imposed. This is a property of the endpoint. In particular it suffices
for its actual coordinates in both directions. The conclusion is the
exact, deterministic, zero-gap compiler of Q32 with

    c = 1/(2g 3^g),       eta = c epsilon/2.

That is, eventual public length 2^floor((1-eta/64)n) positive gates,
same n wires, bounded poly(N,s) compilation, exact on every tape,
identical complete outputs for equivalent spellings with such an
endpoint including arbitrary unequal lengths and any number of fresh
calls. This is a **sufficient** condition only. Verification, finite
size and the one-wire parity convention are as in Q32.

## 2. Simultaneous contraction on one coordinate set

Use z=floor(n/3) live variables. For the proof only, fix one witness
tree for each of the n masks in a direction. A leaf region is a box:
a product of subsets of alphabets on disjoint blocks of at most g
coordinates each. Regard untested bits as free one-bit blocks.
Let its volume be v, the product of the cardinalities v_j of these
subsets. Only disjointness along the path is used. Branches of other
paths need not share these blocks.

First let each bit be live independently with probability 1/3. Write
C for the complement of the live set. The leaf survives exactly
|proj_C(box)| restrictions, one per occurring fixed string. For a
block with v_j>=2 the projected set has at most v_j elements, and
has just one if the entire block is live, an event of probability
at least 3^(-g). Hence

    E |proj_C(block)| / v_j <= 1-3^(-g)/2 <= v_j^(-c).

Indeed v_j<=2^g and 1-t<=2^(-t) for t>=0. For a singleton the ratio
is one. Multiply by block independence to get

    E |proj_C(box)| <= v^(1-c).                                    (33.2)

The numerator counts distinct restrictions, not surviving points.
In particular it need not be small for a box of singleton constraints.

With L leaves the volumes sum to N. By concavity of x^(1-c) the
expected total number of surviving leaves, over **all** restrictions,
is <=L^c N^(1-c)<=N^(1-c epsilon). Conditioning on exactly z live
positions costs at most n+1 since floor(n/3) is a mode. Summing over
the n witnesses, some **one** z-set therefore has total at most
n(n+1) N^(1-c epsilon). Use a separate set for the inverse. Restricting
a tree means intersecting its node test with the fixed assignment,
deleting empty branches and contracting any vacuous tests. This
remains a legal tree on live variables and cannot cost more leaves
than counted. The total number of errors across all cosets of one
bit is just its original error count.

## 3. Finding adequate programs without the witness

Try all z-sets, both directions, and all nonzero n-bit masks. The
truth table of the indicated bit is directly available. On a
particular coset use dynamic programming on the at most 3^z ordinary
ternary restrictions of its live coordinates. A child reached by
a class T of block values must be reused for every member of T.
Optimizing just the point errors at the first member would not
justify a global error guarantee. Instead output exact repaired
programs throughout the recursion.

At each state let d be unnormalized disagreement on the relevant
remaining cube. Minimize the following charge in the recurrence:

    leaf count + number of designated point repairs.                (33.3)

Try every test set B of at most g available positions, B nonempty,
and every partition of its possible values. For each class T try
each representative b in T. Use just the already repaired program
for the restriction B=b, and, for each
other member b' in T, individual flips at the remaining assignments
where the true restrictions at b and b' differ. For a leaf choose
a constant and repair its errors. Program syntax is that of a
decision tree **with** point repairs, which may be attached below
any edge. Each repair specifies the entire suffix at that node,
including the value b' of the current block. Count one per repair,
even if inherited independently by different branches. Since all
child programs are exact, the extra charge for b is precisely

    sum_{b' in T} d(F_b,F_b').

This is computable without the witness or a candidate traversal.
Minimize the sum of child costs plus these charges, or the repaired
leaf cost, using the least tie at each state. There is no duplication
of the representative program across members of T. In particular
the cost is not multiplied by |T|. The number of decisions per state
is polynomial in n for fixed g. Programs and their point sets can
be generated from backpointers, always bounded by the direct leaf
cost at the root.

**Approximation guarantee.** On a u-variable state with witness leaf
count L and E errors this cost is <=L+(2u+1)E. A leaf is immediate.
At an internal node the same witness subtree G_T of L_T leaves is
used for every b in T. Write e_b=d(F_b,G_T). For a uniform b in T
the expected child cost by induction is at most

    L_T + (2(u-|B|)+1) sum_{b in T} e_b / |T|.

The mean extra charge is at most 2 sum_{b in T} e_b by the triangle
inequality through G_T. Sum over classes and use |B|>=1 to get
L+(2u+1)E. The minimum does at least as well. This also proves the
zero-error case without a requirement to know which restrictions
agree. The exact repairs are part of the proof even if the input
witness is only approximate.

**Printed programs.** XOR the tests of root-to-one-leaf paths and
all individual repairs. A repair is gated by the ancestor class tests
and its specified suffix, not by an additional copy of the subtree.
The path indicators and the tests of the specified points are
balanced conjunctions of O(n) arbitrary constant-size predicates.
They each cost poly_g(n) five-state instructions. XOR is linear in
the sum of lengths by using a double transposition as the common true
element, concatenating then converting back once (P7 Section 3 in
Q32). Unfolding one path per term is why a long adaptive path incurs
only a polynomial factor. Overlapping repairs act by XOR exactly as
in the recursion. There is no initialized bit or adaptive instruction
in the printed program.

For each mask sum the actual charges over all restrictions; greedily
take a minimum-cost independent mask basis in that direction or just
the first basis meeting a per-mask cap. In detail the witnesses
give n independent masks each of charge at most
n(n+1) N^(1-c epsilon)+(2n+1) N^(1-epsilon). Use that cap and
fixed tie ordering. Integer powers can be compared after clearing
the fixed rational exponents, or use a larger integer cap
2^floor((1-eta)n) eventually. Select the first z-set admitting a
basis. Converting back to actual coordinate bits costs at most a
polynomial factor. Thus (32.1) holds. This is bounded polynomial
time in N even with all z-sets, masks, cosets and 3^z states, not
in n alone. The alphabet partitions are constants depending on g.
All selections, including exact repairs, depend on the endpoint only.

## 4. Alternative: overlapping boxes from a listed family

A version without a tree works when an explicit dictionary of
poly(N) boxes is computable from the common table in poly(N) work.
Each box uses disjoint blocks of size <=g internally, but boxes can
use unrelated partitions and overlap. For one required bit let
its one-set be a union of <=N^(1-epsilon) boxes in the dictionary
of total volume <=N^(1+gamma), gamma <= c epsilon/4. The dictionary
can include all ordinary subcubes (3^n), for example. It need not
identify which boxes belong to a good cover.

By (33.2) the expected sum of surviving boxes across all restrictions
is <=N^(1-c epsilon+(1-c)gamma) before conditioning. Thus the same
common z-set argument works with slack for eta. On each restriction
discard candidate boxes not contained in the one-set, include
singleton candidates, and repeatedly choose a box reaching the most
uncovered ones. A cover of size q>0 reduces the uncovered count by
a factor <=1-1/q per iteration until none remain; O((n+1)q) choices
suffice. The empty one-set costs only a constant.

For a short **whole-product OR** of the selected indicators, use
parities of subsets of them. A uniform random parity is zero on every
negative and is one with probability 1/2 on every positive. Fix the
subset bits greedily by conditional expectation so it hits at least
half the remaining positives: a point with an unfixed active indicator
still has mean 1/2, and all other points have fixed parity. Repeating
at most z+1 times covers the positives. OR just those z+1 parities by
a balanced tree. Each box indicator on the restriction has poly_g(n)
price, so the cost is polynomial times the cover size plus one.
All choices are deterministic, and the mask selection of Section 3
works with the larger eventual cap. No unverified sparse decomposition
or arbitrary grouping search is required.

**Limit.** For general reversible words we have neither (33.1) nor
the cover guarantee. For example arbitrary small *DAG* size does not
by this argument bound leaf count after unfolding an adaptive tree.
This is a new unconditional family, not a proof of comparison B for
all polynomial sizes.
