# Independent Q185 check: sparse paths and the last selector

21 December 2026 on 146675c with the direct drafts.
[Q185](../sparse-routes.md), [Q110](../sorted-mixture.md),
[Q109](../weak-reversible.md), [Q134](../component-probes.md),
[Q24](../orbit-copies.md), [December B](../plan.md).
**Verdict: no blocking error in Sections 1-4.** Section 5
below also eliminates the route coins. Neither check supplies
the required maps on general short sources. No premise review.

## 1. Isolation is for a mutual edge, not a random input

Use the Q185 names, with m=n-2, q=2^-w. Fix the supplies,
a true edge (x,y) and its witnessing map indices. The forward
graph has exactly one edge from each x; the backward graph
exactly one into each y. For any one predictor at most
N/2^floor(n/4) images have larger preimage count. Pull these
sets back along the **bijection P** or use them on the input
side. The displayed exceptional count 2^(h+1)N/2^floor(n/4)
is valid without uniqueness of the witnessing indices.

For the retained edge, follow its actual tags; there is no
conditioning on a particular tag. For a nonzero difference
and l prescribed zero positions under a uniform linear
isomorphism, the probability is

    (2^(n-l)-1)/(2^n-1) <= 2^-l.

At j the X test uses m-j bits, the Y test j-1 bits.
Ignore the two tags altogether in this upper bound. With
both differences nonzero the product bound is 2^(-(m-1))
by independent charts. Multiplying by N gives **8**. In
the forward scan a competitor cannot share x; one sharing
y costs at most 2^(-(m-j)), and m-j>=ceil(m/2). In the
backward scan it cannot share y; one sharing x costs at
most 2^(-(j-1)), and j-1>=floor(m/2). These cases include
the odd-m changeover. The extra term in either scan is
at most 2^(floor(n/4)-floor(m/2))=o(1).

Distinct ordered edges, even if they agree at one end,
give independent mask outputs: adjoining the constant
coordinate makes their two evaluation rows linearly
independent. Conditioning on the mutual edge passing
leaves the charts unchanged and costs q per competitor.
The **same** mask is required in both views. The union
bound is <=9mq<1/2 eventually. There is no need to
multiply the success probability by a tag probability
or to take independence across j. Failure after the
stated repetitions is <=exp(-4n^2) per edge before
the union bound. Independent full trials suffice; the
words for the 16 tag pairs are separate proposals.

## 2. Rank, gates and activation in the scans

At a forward layer the m-1 external bits consist of
j-1 Y positions and m-j X positions. For each of 2^j
completion indices, copying the Y prefix by XOR into
different missing X positions gives rank m-1. At fixed
external data it permutes the missing strings. The
backward case copies the m-j X positions into the
m-j+1 missing Y positions. The maximum backward count is
2^(m-floor(m/2)), so the ceiling in (185.1) is correct.
Both endpoint layers have rank m-1, too. The external
address, not the value of the target bit, selects the
switch.

Filtering for the other tag, common positions, mask
and changed bit uses only linear tests and balanced
Boolean combinations above injective reader calls. The
three local wires have eight points; constant products of
controlled triples suffice for the five-cycle rules and
the same double swap at every term of the XOR. Activate
the second swap on a **different** fixed tag. The XOR
of these involutions preserves the tag. Consequently the
intended path sees the prescribed change, including the
identity if its unique edge has zero change. There is no
conditional call to a reader on a partially known nonlinear
input. The scan does not require the nonmutual edges
themselves to be consistent from layer to layer.

The price per word before rounding is at most
poly(n) 2^ceil(m/2) N^(1/2-2 alpha), giving the asserted
N^(1-alpha) for fixed alpha eventually. It is not a
factor of 2^h larger: map indices and tags index different
words. The entire count has log2 at most
2h+O(log n)<=alpha n/1000 eventually.

## 3. P7 insertion and the extra reader

I checked the actual P7 Section 5 in publisher/charts-v1.md
at the earlier worktree named in the plan. Its digest is
cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77.
The operation used here is the **endpoint insertion**,
not the entire P7 sweep or its earlier label criterion.

Write R for the number of literal candidates (dummy if
needed), b=floor(alpha n/16), J=2^b. For each specified
original slot decide which i first satisfies W_i(x)=V(x).
Use equality, balanced prior exclusions and a separate
no-match term for i=1. These flags are one-hot even if
several images agree or none agrees. The overhead depth
is <=4 log2(R+2)+O(log n), within alpha n/16. Comparing
two one-hot outputs with fixed slot tie costs an additional
<=4 log2(R+1)+O(1) by OR over index pairs. The V leaves
need not be permutation bits: the call fixes the original
slot and three specified temporary bin bits. The other
n-b-3 bits go injectively into the original n coordinates.
The local register is all b+3 remaining bits. This is
precisely Q185's reader interface, also when a comparator
is used many times. W_i bits use Q108 or Q134; only W_i
appear later in the conjugations. There is no activation
on V(x) as a new physical input, nor a request for V^(-1).

For clarity, insertion j counts r earlier **original**
indices smaller than j in the selected order. The earlier
items have moved but this comparison is on constants for
the original indices and on the bin. Before step j the
original j is still at j. The rotation on r=k is made even
by the reserve swap if necessary. Here is why the equality
test works without initialization:

* Pin three external bin bits symbolically to one pattern.
  Specialize all comparisons to it. In the enlarged local
  alphabet increment the J-counter on **all eight** temporary
  patterns per true comparison. This action is even and costs
  O(J) controlled triples per comparison.
* For this increment product U, conjugate the toggle of
  local bit l at t=0 and counter k by U^(-1) on the left
  and U on the right. The third temporary bit makes that
  toggle even. This involution fixes the t=1 points. On
  the all-zero local point s it moves to its l-neighbor
  iff r=k, since 0<=r<=j<J.
* Commute with (s a)(p q') for three distinct points
  with t=1. The supports are disjoint on a false test and
  intersect exactly at s on a true test. The result is a
  single controlled triple. Relabel this complete operation
  onto the three desired slot points in the specified
  temporary pattern. Repeat at all eight patterns. Thus
  temporary values are restored, and never leak into a
  later insertion. Restricting the increments themselves
  to the one desired pattern would not be this proof.

There are O(J^2) insertion/position cases, O(J) triples
per parity-adjusted rotation, O(J) comparisons per count
and O(J) triples per comparison increment. Constant factors
cover the inverses, commutators and patterns. Thus the
charge really is poly(n) J^5 times one comparison. Using
Q108 at alpha/16, the total exponent above 1-alpha is
at most

    alpha (5/16 + 1/16 + 2/16 + 8/1000) + o(1)
       = .508 alpha + o(1).

The V leaves are below the same leaf charge. The claimed
poly(n) N^(1-alpha/3) has slack. A spare tag or selector
wire was not assumed.

## 4. Importing the rest of Q110

On the good event, off the three listed exceptional sets
the **selected value** equals P(x), even if the selected
word is not the one that isolated this edge. The error
bound is <=N^(1-alpha/100) eventually. Let W be the sort,
R0=P W^(-1), k=floor(alpha n/128), d=floor(k/100),
D=2^d. A sorted interval of a fixed index gives an interval
of full aligned blocks. The index boundaries and the
reserve tail omit at most R+1 blocks per bin. Each kept
block is preserved by each of the d low translations.

On a pair in a kept block of i, compare conjugation by
W_i W^(-1) to conjugation by R0. At most e pairs touch
erroneous original inputs, and a changed transposition
costs at most four points. Overlap of actual images on
different bad pairs is harmless by the bi-invariant
triangle inequality. This gives

    4e + (R+1) D N/J

before the single even repair, not R e. The dyadic
interval switches have another free low bit eventually.
The cost term R (N^(1-alpha)+|W|+N/J) and both error
terms fit poly(n) N/2^k: in particular alpha/100 exceeds
alpha/128, and 1/16-1/12800-1/1000>1/128. These are
exact conjugates for tau=R0^(-1), so the Q24/D2.1
assembly applies. The two orbits-v1/v2 digests agree
with Q24 Section 2; D^28 2^(-floor(k/2))<=1/D. Recover
R0 and then R0 W, with d/n tending to alpha/12800,
strictly larger than alpha/20000. The Q110 error and
parity conventions suffice. This checks the handoff,
not an independent reproof of all earlier D2 lemmas.

As usual joint comparability of all supplies is necessary
for this argument. Deterministic fitting, or conditioning
on fixed public coins before postprocessing, uses the
same algorithm and P on equivalent inputs. The supplied
spelling is only needed in the verified fallback. The
two failure probabilities and polynomial fresh-call
accounting are as stated in Q185.

## 5. Optional deterministic route choice

One can avoid even the isolation failure event. Compute
the map tables first. If only reader descriptions are
given, use an affine inclusion through each requested
input and evaluate the printed conditional triple on
one of its three points. This is bounded polynomial
table work; it does not increase the final price.

For each fixed a,b, let U be its not-yet-covered mutual
true edges outside the heavy exception. Choose the
linear parts of A,D to minimize by conditional expectation
the total number C of pre-mask competitors over U and
layers, counting competitors repeatedly, ignoring tags.
The proof of Section 1 gives E C<=9m |U| eventually.
Choose zero biases since the count depends on differences
alone. Fix columns of each uniform invertible matrix in
order, trying all candidates outside the previous span.
For a difference in the exposed input span the image is
fixed. Otherwise its image is uniform outside the exposed
output span, by invertible extensions. With t columns
fixed and l specified zero positions, the probability is

    (2^(n-l)-2^(t-rank)) / (2^n-2^t),

where rank is the rank of the t columns projected onto
those positions. Use the fixed-image rule at full rank.
Products across charts and the sum over competitors give
exact conditional means. Retain the least minimizing
choice at each step. This takes polynomial work even
with N trials for a column.

Now fix the affine mask by maximizing the conditional
mean of

    # passing members of U
      - # pre-mask competitor incidences with both edges passing.

Initially this mean is q |U| - q^2 C >= q |U|/2.
Each term under partial mask constraints is a probability
of one or two sets of binary linear equations, computable
by elimination. Fix bits individually. Every nonisolated
passing member incurs at least one subtraction. Hence
at least q |U|/2 members are isolated even with tags
ignored. Print the 16 words and remove those members.
After ceil(8n^2/q) rounds the remaining count is at most
N exp(-4n^2)<1. Stop early on the empty set. All choices
use only P and the joint supplies, with the original
list-length bound. This removes the chart and mask
randomness; it does not remove any failure probability
in producing the supplies.
