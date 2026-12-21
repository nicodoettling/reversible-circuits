# Q200. A read-many rule for the entire hidden spelling

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q198](whole-history.md), [Q199](selector-chains.md),
[Q199 audit](constructive-resume/chains-checkpoint.md).
**Author algorithm and conditional transfer, no premise.**
This removes a particular O(n)-bit storage constraint in the
Q199 search. There remains a restriction on *joint use* of
the bits. In particular this is not an efficient procedure
for looking up an arbitrary function of a hidden circuit.

## 1. Marginals before prices

Use the Q199 box game and its weighted graph notation exactly.
N=2^n, any fixed polynomial h>=1 bounding the original length,
positive distinct-wire NOT/CNOT/Toffoli letters G including a
no-op, chronological paths, products act rightmost first. Fix
one rival distribution D reached by Q198. All operations below
are deterministic and use only the table and the public game.

Consider one cut j<=h-2 and the following different type of
rule. It has a finite advice space X with at most 2^B elements,
where B is polynomial in n. The implementation never receives
advice. It starts with uniform weights on X. At each trial t,
before the prices, give one or polynomially many public
partitions of X. A partition has at most poly(N) parts. After
the prices the rule chooses **one** partition and names a price
u_t(a) in Z_(t,j) per part a (root always c). Make public
choices and use the same partition and map for all advice.
The choices can depend on all prices, including the current
ones. Denote the selected part at x by a_t(x). To avoid
confusing x with an input address, write l for a graph entry.

Take eta and T as in Q199. For each g separately define,
implicitly, nonnegative weights F_(t,g)(x,l), starting at
1/|X|. Before each trial and for every proposed partition
compute for each part a

    A_(g,a)(l) = sum_(x in a) F_(t,g)(x,l).

Insert A_(g,a) normalized by its total entry mass at cut
i=j+1, or zero for an empty part. Use Q199's common price
solve. If the word exit is not taken, for the chosen
partition let q_(t,g,a) maximize on this direction in
Z_(t,i). Put

    Delta_(t,g,a) = L_g u_t(a) - q_(t,g,a),
    F_(t+1,g)(x,l) = F_(t,g)(x,l)
                         (1+eta Delta_(t,g,a_t(x))(l)).         (200.1)

Assume that these marginal sums, public choices and implicit
arithmetic take polynomial work and bits in N. Section 2 gives
an explicit implementation. The sum over all x,l for each
g starts at N^2 and grows by a factor at most 1+eta sigma_(t,i).
Indeed group the update by **the selected partition only**.
Its directions were all listed. Apply (199.2) separately to
each part. The other partitions cost list entries, but no
factor in the growth bound. In particular this is valid for
adaptive partition choices.

Keep just one x and l in the final nonnegative sum. Taking
logs as in (199.5) gives simultaneously for every x,l,g

    mean_t Delta_(t,g,a_t(x))(l)
        <= mean_t sigma_(t,i) + 4 eta + (B+2n)/(eta T).          (200.2)

No event probability or stochastic adaptation is needed.
Q199's telescope now holds with the best advice chosen
retrospectively on each cut. In particular, if for some
true path s_0,...,s_h and every j<=h-2 an advice x_j
has

    mean_t [H_(t,j)(s_j)-<u_t(a_t(x_j)),s_j>] <= 1/(4h),       (200.3)

all-price exit is impossible. Different rules may work at
different cuts. Include any fixed polynomial number of rules
and all of their listed marginals on every trial. This is
a statement about the history they **jointly** generate,
not a presumption of a fixed price array before insertion.
The first successful trial supplies the positive score
>=1/64 required in Q198, without reading any advice.

## 2. A whole circuit on a reusable tape

Take X=G^h and B=h ceil(log2 |G|). One useful proof choice
of x is the actual reversed padded source, the same object
on every cut and trial. Other choices are allowed. There
are potentially far more than poly(N) possible tapes. Let
k=floor(C n/log2(n+2)), C>0 constant (round the logarithm
up for a discrete implementation). At any trial propose
all partitions that reveal the letters in a set S of <=k
positions. For a fixed source polynomial the number of
sets times the maximum number of assignments is at most
(1+h |G|)^(k+1)=poly(N). The current reply may be an
arbitrary public function of those letters and the entire
public history. A letter can occur in any number of trials;
the advice charge is paid **once**, not on each reading.

The following restriction on the sets actually selected
suffices. After each trial the rule supplies a polynomial-
length tree of bags of tape positions, each bag of size
<=k, with these properties:

* Every previously selected set (including the current one)
  lies inside at least one bag.
* Every position is covered, and the bags containing any
  one position form a connected subtree.

The trees can be public and different on each trial. Check
the properties directly. If a proposed extension lacks a
certificate, one can always use an empty read, keeping the
previous tree. No operation here has to find a minimum
width order. Singleton bags joined arbitrarily suffice at
the start. One simple rule fixes an overlapping interval
cover, another allows any pair that keeps a forest. Bags
do not have to be intervals in the time order of reads.

For a fixed g,l and the tree for the past, the function
|X| F_(t,g)(x,l) is exactly a product of the preceding
factors in (200.1). Assign each factor to a bag containing
its entire read. To compute a part mass for **any proposed**
set S and fixed assignment, add unary indicators for the
specified letters, each at one bag containing its position.
Root the tree. Each node sends to its parent, indexed by
the common positions, the sum over its other positions of
its local product times the child messages. At the root
sum over all remaining positions. This gives the required
sum before division by |X|. Indeed different child subtrees
can share a position only if it is in the parent bag, and
any occurrence outside a subtree also occurs on the
separating edge. Induction therefore counts each complete
assignment exactly once. A proposed S **need not lie in a
past bag** for this computation. Only the set ultimately
used in an update must fit the new tree.

There are |G|^k assignments per bag. Use polynomially many
such sums per trial and per computational graph entry, all
offline. Clear the polynomially many factor denominators
per trial, with the price rounding convention from Q199.
Every partial message has a denominator dividing the product
of the factor denominators in its subtree, and magnitude
<=|G|^h 2^T. The bits fit polynomially in N even when the
uncompressed table F does not. Public maps, certificates
and their selection must meet this same time and bit cap.

For example, one can first read disjoint blocks of k letters
and later read all of them again, in their original order.
A left-to-right process that had to reproduce all these
**exact** block labels with certainty after a uniform first
pass would require |G|^h different intervening states: two
different tapes reaching the same state would have to
produce different deterministic continuations. The product
calculation uses one bag per block. This observation concerns
literal replay, not all possible ways to achieve small
average loss. The proof does not implement the exponential
table by an n-wire reversible replay mechanism.

## 3. What is still needed

For each D it would suffice to find public read schedules
and decoding maps that meet (200.3) along one spelling.
Alternatively any successful word found by the games can
be used directly. The new freedom is to reserve all h
letters in the advice **simultaneously**, use overlapping
parts repeatedly, and choose the reads after seeing prices.
It is not justified to evaluate a whole physical prefix
on every graph entry given only k letters, nor to keep
interactions of unbounded width simply because each read
is small. A tree for the formula computing one reply does
not by itself certify a common tree for the product of
all earlier factors. No unrestricted success claim follows
from this construction.

## 4. Small arithmetic check

[Check](check_advice_factors.py), [record](advice-factors-results.json).
From the root on 146675c plus drafts, Python 3.14.4, standard
library, no randomness:

    python3 -B experiments/20261219-xio-direct/check_advice_factors.py

Six ternary positions, bags of two adjacent positions.
Fifteen trials included a replay of five overlapping reads,
followed by adaptive choices. All 1,620 tested marginal
entries, including the first/last position proposal outside
any one bag, agreed with direct enumeration. All 729 final
weight rows were distinct. This checks factor evaluation
and the growth inequality for prescribed replies, not the
existence of good decoders or the full box game.
