# Exact alignment of selected records at any time

2026-12-21, role 1, checkout 146675c. [Unordered sample model](
unordered-samples.md), [Q139](../sampled-cut.md).
**Keep: unconditional local operations at every capacity;
not a full score solution.** This uses the free-core variant
of the path, not a claim about the cost of one G p G layer.
The [December contract](../plan.md) and positive, rightmost-first
n-wire NOT/CNOT/Toffoli conventions apply.

## 1. Sparse exact changes are parallel

Let a layer be any permutation on the b-bit core and up to three
other bits, fixing and not reading the rest. Write q=2^b>=4,
e=n-b>=4. All costs in this note are in these layers. Assume
q<=poly(n) when using the learning transfer, so a layer has a
polynomial-in-n literal positive implementation. No clean wires.

**Lemma.** For any two h'-subsets X,Y of n-bit points with
N-2h'>=2 let d=|X minus Y|. There is a deterministic setwise
transport X -> Y supported on their symmetric difference and at
most two additional points, in

    C(d) = 64 n ceil(2(d+(d mod 2))/q)                            (P1)

layers. Thus for d=0 none is needed. The algorithm takes bounded
poly(N) work even allowing all choices of the sets in the stated
range. The construction recovers a genuine permutation on the
whole domain, not a partial gate whose other effects are unknown.

Pair the two differences by ordinary order. If d is odd add a
transposition of two points outside X union Y. There are now
evenly many disjoint transpositions. Group them into batches of
at most q/2 transpositions, each batch even. We print one batch
as follows.

**Inject selected strings into the core.** There are <=q distinct
selected points. Scan the outside positions. After each position
require equality of core names on the selected points to be
exactly equality of their original core and all positions read
so far. For the next bit the occupied (core,bit) pairs therefore
encode precisely the new prefix classes. There are <=q of them.
Name these pairs by different core values with bit zero, then
extend arbitrarily to a permutation of the 2q labels in fixed
order. This is one layer. Previously scanned bits are untouched.
At the end the selected points have distinct core labels and
all outside positions zero. Since the scan is bijective, no
other input lands on one of these selected labels with zero
outside. The inverse scan will be paid.

**Localize a pack of triples.** On four different core labels

    (a b)(c d) = (a c b)(a c d).

Pair the transpositions. The core action is a product of two
packs of disjoint triples. For any one pack choose core
involutions I,J made of disjoint swaps, one on the first two
and one on the last two labels of each triple. Choose the order
so their commutator gives the required orientation on every
triple (invert individual orderings as necessary).

Split the outside bits into two nearly equal sets. Perform I
on the first set being zero and J on the second being zero.
Commute these **completed** conditional permutations. Since
each restores all outside bits, the resulting pack acts exactly
on the zero slice. This avoids separate address tests per
selected point.

Here are linear-cost details. For s controls on one half use
a temporary bit w and s-2 other dirty bits from the opposite
half when s>=2. There are enough since s-1<=floor(e/2).
To toggle w on all s controls change the first dirty bit
by the product of the first two controls, then for j=2,...,s-2
change dirty bit j by dirty bit j-1 times control j+1.
Toggle w by the last dirty bit times the last control and
reverse the changes. Repeat, omitting the first dirty-bit
change and its inverse. All initial garbage terms cancel:
the difference at the first dirty bit is the product of
controls 1 and 2, and each successive difference multiplies
by the next control. For s=2 just use Toffoli. Tests for zero
instead of one are allowed in a single layer on the same
three positions. This gives a toggle F in <=4s layers. A
core involution controlled by w costs one layer. Alternate
F and that controlled involution twice; the two values of
w differ by the desired predicate, giving the conditional
core permutation while restoring w. Cost <=8s+2. The two
packs therefore cost at most 32e+16 layers, and both scans
cost 2e. Conjugation by the scan restores every unselected
point, proving (P1). This works for q=4 as well.

## 2. A real operation and a smaller unresolved score

For two sets let

    Delta(X,Y)=min_(g in G) |g(X) minus Y|

where G permutes the core. Compute it by maximum-weight
perfect matching of the two lists of core fibers using
intersection size as edge weight, subtracting from h'.
This is polynomial by the matching proof in [public transport](
public-transport.md) Section 2. The permutation attaining the
minimum is explicit, including on empty fibers.

**Unconditional resplitting.** If the common set task X -> Y
has t>=C(Delta(X,Y))+1, find the G renaming and use Section 1
on the remaining difference. Pad to t and split in the middle.
This ignores the supplied path and has score overlap **one**
for every witness and every such dyadic t. Also use an identity
or a single G whenever possible. It applies to arbitrary loops,
not just paths with few exchanges. In particular at large enough
t relative to h'/q the entire setwise task needs no score
hypothesis at all.

**Coarse alignment with a reserve.** Suppose a proposed split
V U has each length <=t/2-C(d), with a free core change at
the adjacent ends (reserve one more layer if a half is empty).
Let Z=U(X). Instead of a score K(Z), one may give the core
orbit of *any* h'-set B with Delta(Z,B)<=d. Choose its canonical
representative B*. Match fibers, obtaining g. By Section 1
obtain F sending g(Z) to B*. Return

    (F g U,   V g^(-1) F^(-1)).

Both fit the original budgets and the actual entire product
has not changed. Hence any overlap in the coarser names gives
at least that overlap in the revised midpoint score. In
particular one may name only the multiset of restricted fibers
after deleting <=d records, retaining the q positions with
empties. Canonically complete that smaller set to size h'
by first unused points. The resulting set is within Delta
distance d of the old one; only its selected part must align.
The deleted records need not be the same in two runs. This
uses the *setwise* child semantics. It would not be a valid
argument for preserving the ordered intermediate lists of Q139.

The reserve is a condition on the **proposed** split, not
an assumption that a witness supplied at a later refresh still
contains any unused capacity. In particular one cannot spend
the same padding independently at every round. The first
operation above is unconditional on the indicated endpoint
distance and does not have that problem.

## 3. Price check and first gap

A tempting construction is to raise T until every pair of
samples can use the first operation, then appeal to the small
number of original spellings. That is not valid. In Section 1
of the unordered note, H must cover all returned candidates,
not just the starting witnesses. With H=T B and B>=8q log2(8q)
the chosen h=2048(H+1) is already much larger than T q/n.
More concretely, for disjoint samples the direct correction
itself can fix every other point. Even if P is the single
NOT on one wire, sending X onto P(X) by that sparse rule
can agree with P on at most 2h+2 points on the whole domain,
regardless of sample accuracy. This is a feasibility check
on the proposed generalization argument, not a limitation
on all possible path algorithms.

Thus (P1) actually aligns selected records at arbitrary times
and gives a complete update on a class of set endpoints. It
does not yield the required overlap when the masks left to
agree are large and the two witnesses have no short split
near common core fibers. The open part remains the general
score operation of the unordered note, or a method controlling
the descriptions of the *completed* paths more tightly.

**Finite checks.** See the [audit](q139-audit.md) for checkout,
command and interpreter for [check_time.py](check_time.py) and
[counts](time-results.json). On a three-symbol core with two
outside values, 924 equal-cardinality set pairs checked the
fiber matching formula and complete invariant. On six points
5,040 invariant pairs of a permutation and set checked the
cycle packing inequality in the [learning note](unordered-samples.md).
For (q,e)=(4,4),(8,5) use the first q terms of every progression
starting at i with stride 2i+1 modulo the domain size. Check
the scan and zero-slice double swaps under inverse scan at
69,632 point positions. Separately check all 43,680 assignments
of positive controls, dirty bits and target for 3 through 8
controls. These test local identities, not path overlap.
