# Q138. Why changing a single chart is insufficient

21 December 2026, resumed fork at 146675c. **Unconditional author
proof, scoped to the representation in [Q137](rectangle-union.md).**
This is not a negative result about comparison B. The very same
examples have a short product representation. [Contract](plan.md).

## 1. Statement

For N=2^n, fix in advance any family F_n of pairs of bijections
(B,C) on n bits. Suppose log2 |F_n|<=n^c for a fixed integer
c>=1. The pairs need not be computable. For all sufficiently
large even n there exist permutations P given by **positive NCT
words of length polynomial in n**, using just the n wires, for
which all the following hold.

1. For **every** (B,C) in the family and every coordinate cut
   of the input and output of Q=C P B, the minimum total charge
   of a rectangle union is at least N/(2t), t=n^(c+1).
2. Even a union containing only a fraction alpha of the edges,
   with no false edges, costs at least alpha N/(2t). This covers
   a schedule reserving the rest for explicit repair. Overlaps
   do not help. One may freely rename the elements of each bank
   separately by arbitrary bijections after choosing the cut.
3. If the identity chart is included, P itself has no such
   one-stage saving. Nevertheless it is a product of polynomially
   many permutations, **each** admitting a coordinate cover
   costing O(sqrt(N)) for the same balanced cut.

In particular one can include *all* pairs of invertible affine
charts (take c=3). Even choosing the best pair after observing P
does not help. The length polynomial can depend on c: this does
not say one source bound defeats all polynomial-description chart
families. Indeed a family large enough to include the inverses of
all sources at a fixed bound makes the representation trivial.
Selecting an inverse **as a short comparable word** would then
be the real problem.

## 2. A table condition

For a permutation Q write

    D(Q) = max_(a!=0,b) # { x : Q(x+a)+Q(x)=b },

using binary addition. If a valid rectangle X times Y for Q
has two left entries (z,u),(z',u'), the two input and output
differences are fixed over all of Y. They are nonzero since
both local maps are partial bijections. Both input points for
each right entry contribute, and all 2|Y| are distinct. Hence
2|Y|<=D(Q). Interchange the roles for the other bound. In
particular the area of **any** valid rectangle is at most
max(1,D(Q)/2) times its charge, including a one-sided star.
For affine charts D(C P B)=D(P) since the linear parts permute
the difference labels and the offsets cancel. For arbitrary
separate bank renamings simply pull back the lists; every
rectangle remains a rectangle of exactly the same dimensions.

It suffices below to ensure D(C P B)<2t simultaneously. This
measure rules out a particular product decomposition of the
table. No claim concerns computation of the permutation by
other means.

## 3. Short words with controlled tuple distributions

Put m=n/2 and k=2t. All estimates are for sufficiently large n.
We construct a distribution of positive n-wire words for which,
on every ordered list of k distinct points, the output list is
within 2^(-3nk) in total variation of uniform sampling without
replacement. Here is a direct proof to avoid a dependence on a
specific limited-independence construction.

First build a random function H from m bits to m bits for a
reversible shear. Put b=ceil(log2(4 k^2)), b<m. Independently
repeat n times:

* Choose a uniform invertible binary map on m bits and project
  to its first b bits.
* Follow by an independent table of 2^b uniform m-bit strings.

XOR the n results to define H. For any fixed k different
arguments, each pair has equal projection with probability
(2^(m-b)-1)/(2^m-1)<=2^(-b) by transitivity. With probability
at least 7/8 a single projection is injective on the list, by
the union bound. Except with probability <=8^(-n) one of the
projections works. Conditional on all projections and on the
other tables, one such table gives **independent uniform**
answers at the k arguments. The first successful index uses
only the projections, not any table. This proves an 8^(-n)
total variation bound for a single list, including shorter lists.

The shear (x,y) -> (x,y+H(x)) prints directly: apply each
linear map to x, use equality-controlled flips on y for each
table entry, then undo the linear map. There is a spare since
b<m. The positive borrowed-bit implementation in Q24 Section 1
has polynomial cost per flip; elementary elimination uses
NOT/CNOT and wire swaps as needed. The price is poly(n,k)
on every choice of tables and matrices. Uniform matrices here
merely define a finite distribution for the existence proof.
No rejection loop is needed by an eventual endpoint compiler.

One block uses three independent shears, alternating sides:

    y' = y + H_1(x),    x' = x + H_2(y'),    y'' = y' + H_3(x').

First analyze truly random functions. On k distinct input
pairs, a pair with equal x has unequal y', and every other
pair collides in y' with probability 2^(-m). Unless there
is a collision the list x' is independent uniform, and unless
that list collides the list y'' is independent uniform too.
More precisely, conditional on both successes, x' is uniform
without replacement and y'' is iid uniform independent of x'.
This is the uniform law on distinct pairs conditioned on the
first halves being distinct. Removing that last conditioning
costs at most binomial(k,2) 2^(-m), by the same uniform
distinct-pair calculation as for a projection. Thus on every
input tuple the block differs from the uniform distinct-tuple
law by at most

    delta = 3 binomial(k,2) 2^(-m) + 3 * 8^(-n)

after replacing the three functions by the implementable H's.
For each replacement condition on the preceding choices; use
the bound on the list of **distinct** actual arguments, and
copy answers for repeats. Later operations cannot enlarge TV.

The uniform distinct-tuple law is exactly stationary because
every realized block is a permutation. Any two transition rows
have TV distance <=2 delta, by the triangle inequality. Hence
applying the block kernel contracts arbitrary TV distances by
at most 2 delta: cancel the common mass first and compare the
two remaining mixtures of rows. Eventually 2 delta<=2^(-n/3).
Use 9k independent blocks to obtain the stated 2^(-3nk)
bound, still at polynomial gate count. Only tuples of polynomial
length are being compared, not the law on all permutations.

## 4. Counting equal differences

Fix a chart pair. Applying B to a given tuple retains distinctness;
applying C to the output preserves the uniform law. Thus Section 3
holds for Q at every fixed chart pair. Fix a!=0 and b!=0.
Translation by a partitions the inputs into N/2 pairs. For any t
specified such pairs, in the uniform tuple law the probability
all output differences equal b is at most

    (N-2t+1)^(-t) <= (2/N)^t.

Expose one pair at a time; after its first image there is at most
one permitted second image. For Q add 2^(-3nk) to this probability.
Consequently the probability of D(Q)>=2t is at most

    N^2 binomial(N/2,t) ((2/N)^t + 2^(-3nk))
    <= N^2 (1/t! + N^t 2^(-3nk)).

The threshold counts both points of each pair. The case b=0 is
impossible for a permutation. Multiply by 2^(n^c) for all chart
pairs. The resulting bound tends to zero: even the largest
floor(t/2) factors of t! give log2(t!) of order t log t.
Fix a successful word. Section 2 yields the first two claims,
with room in the constants. The argument already handles all
coordinate cuts of each Q without another union bound.

## 5. A path exists, but is not supplied canonically

Use the original balanced physical halves. A single NCT gate
meeting both sides is a union of at most four product maps:
condition on the controls in the half opposite the target, then
the target half has a fixed local operation and the opposite
partial map is identity. A local gate needs just one rectangle.
The charge is <=8 sqrt(N) per gate. Hence the example has
a cheap path in this same cover geometry even though the direct
edge is expensive. This proves Claim 3. It also applies to every
short word, independent of the special distribution in Section 3.

The missing algorithm should find a path or equivalent description
from the endpoint, or compare the printed choices made from
different paths. Using the source's own path verbatim only proves
existence. [Q137](rectangle-union.md) supplies a way to render
an overlapping-cover edge, not the whole path search.

## 6. Reproduction

At 146675c with the experiment delta, standard library, Python
3.14.4, no random draws, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_rectangle_charts.py

[Script](check_rectangle_charts.py), [results](rectangle-charts-results.json).
Over all 40,320 permutations of three bits and the four nontrivial
ordered bank-size pairs, the rectangle charge inequality held
for every exact optimum. The affine equality (137.1) held in
all 5,376 applicable cases. Computing on the 15 nonzero
differences of two points under an ideal four-bit three-shear
block gave worst uniform TV 11/60 and row contraction 5/16.
This tests only the ideal two-point projection and finite table
identities. The tuple amplification and existence of the short
family in growing dimension rely on the proof.
