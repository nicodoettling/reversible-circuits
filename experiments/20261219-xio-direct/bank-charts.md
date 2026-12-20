# Q106. Read the graph directly in separately mixed coordinates

20 December 2026. **Unconditional, restricted; author proof.** [December
B](plan.md). This is a deterministic compiler with identical complete
words on the stated class, not a computational comparison or a uniform
word sampler. It strengthens [Q31](bank-routing.md) and its [binning
refinement](review-q9-q11/banks.md) by using the graph only to answer
short-address queries. It never has to turn each rank-one summand into
an individually valid set of reversible swaps. There is no assumption
about being given the partition, factors or protocol.

## 1. Two parts

Fix a rational 0<lambda<1/2, a fixed polynomial s(n), and N=2^n.
The input is a positive n-wire NOT/CNOT/Toffoli word of length
<=s(n); rightmost acts first. Compute its permutation P. Split the
**input** coordinates into parts of sizes a and n-a, and independently
the **output** coordinates into parts of sizes c and n-c. The matrix is

    H[(x1,y1),(x2,y2)] = [P(x1,x2) = (y1,y2)].

The subscripts are parts, not time steps. Write r for its binary rank.
It suffices that for some splits

    log2 r + lambda n <= min(a,n-a,c,n-c).                      (106.1)

More generally take rank modulo any prime p<=n^C for a fixed positive
integer C or use rational rank. For rational rank the binary rank cannot
be larger, by the nonzero-minor criterion applied to the integer matrix.
The two-part algorithm tries all splits and indicated primes (binary
suffices for the binary result). A listed pair of cheap invertible
coordinate changes can be tried as well, charging both changes, if
the list and choices are table-only and polynomial in N and the literal
costs are polynomial in n. No such changes are needed for (106.1).

**Conclusion.** Bounded poly(N,s) compilation, exact on every input
and every tape, using the original n wires. For all sufficiently
large n the public length is

    2^floor((1-lambda^2/128)n).

At qualifying endpoints the entire output word is identical even on
different-length inputs, so comparison B has gap zero, also with both
inputs known and arbitrarily many independent calls. Exactness and the
length convention apply outside the class too, but not the comparison.
Constants in the time bound can depend on lambda and C.

In particular any deterministic protocol for P with this allocation
of local inputs and outputs and at most t communicated bits gives
r<=2^t. Each terminal transcript selects a Cartesian product of local
input sets; impose its two local output functions on the respective
factors. These two local graph indicators multiply to the transcript
graph. The graphs partition the full graph. Pad to worst-case depth
or count leaves in the binary protocol tree. There is no extra cost
|a-c| in this *sufficient test*. For equal halves this admits t up
to (1/2-lambda)n instead of the earlier (1/3-O(lambda))n. This is
a sufficient range, not a separation between compiler classes.

For example, order the n wires arbitrarily. A positive letter crossing
a prefix cut needs at most one bit (the AND of the controls across
the cut from the target). Thus if the sum of spans, maximum minus
minimum occupied position per letter, is at most (1/4-epsilon)n^2
for fixed 0<epsilon<1/4, take lambda=epsilon. Failure of the
communication bound at every prefix would force the sum to exceed

    sum_{j=1}^{n-1} (min(j,n-j)-lambda n)
       = floor(n^2/4) - (n-1) lambda n,

a contradiction for large n. This includes up to (1/8-epsilon)n^2
non-NOT gates on consecutive triples for fixed 0<epsilon<1/8. The
order need not be known: all the relevant cuts are among the subsets
scanned. No arbitrary polynomial-size word bound on the spans follows.

## 2. More than two parts and the query to implement

Here and below k>=2 is a **constant** number of parts, not a wire
count. Split the two sides into parts with lengths a_j,c_j >= lambda n
respectively. Let D=max_j max(a_j,c_j). A sufficient graph expansion
over the prime field is

    [y=P(x)] = sum_{t=1}^R product_{j=1}^k F_{jt}(x_j,y_j),
    R 2^D <= 2^((1-lambda)n).                                   (106.2)

Require a deterministic table-only way to find the expansion in
poly(N,s) time. For k=2, (106.1) gives exactly this by ordinary rank
factorization. For general k, a sufficient check is the product of
the k-1 ranks at successive prefix cuts in place of R. To see this,
for each prefix length i take independent actual rows of the prefix
flattening as a basis of suffix functions. Start with the one whole
function; end with the constant basis 1. Restrict a basis function
to any value of the next local pair. It is an actual row at the next
cut, hence has computable coordinates in the next basis. Multiplying
these transition matrices and expanding the intermediate indices
proves the check. Scan all at most k^(2n) ordered assignments. Merely
having small abstract tensor rank is not a search algorithm.

The physical routing used below is [Q32](fixed-subcubes.md) Sections
2-4 and P7 Sections 3-6, publisher/charts-v1.md in the uncommitted
campaign/xio-pairing-free-20261219 at base 1172f72 from the plan
(SHA-256 cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77).
We replace both the chart choice and the record reader. In particular
we do not invoke P7's product-identity hypothesis, Q31's temporary
regions, a private publisher or any external mixing theorem.

Write beta=lambda/16, b=floor(beta n), m=n-b, M=2^b,
l=b+ceil(b/2), l1=floor(l/2), l2=l-l1. Mix each of the 2k parts
**separately** by an affine bijection. In each side separately
interleave the resulting bits so every prefix of length u contains
u a_j/n + O(k) bits of part j on the input side, and u c_j/n + O(k)
on the output. For instance sort the positions q=1,...,a_j by
q/a_j jointly across j with fixed ties. At any cutoff fraction the
counts are within one of the corresponding fractional lengths and
the total within k. The same estimate with twice the error holds
on every interval. Denote the two complete charts by A and V.

For a record put a'=A(x), v=V(y). Boundary i=0,...,m uses the m
main positions (v[1..i],a'[i+1..m]); transition i to i+1 uses the
common m-1 positions (v[1..i],a'[i+2..m]). Use the first l1 bits
of the low b bits of a' and the first l2 of the low b bits of v
as tag, in that order. Its first b bits specify the coarse key.
A query specifies the common positions and an entire fixed tag;
at either endpoint it specifies one full side, including a fixed
low slot. For each j, **the number of externally varying bits**
in a query coming from part j on both sides together is at most

    (i c_j + (m-i-1) a_j)/n + O(k) <= D + O(k)

in the interior, and <=D at an end. The bits of the tag are
constants of one query, not varying bits of a table index.

Two promises on the charts are needed: constant occupancy per
transition query, and small total discrepancy of coarse keys over
buckets. The charts are not jointly uniform across different records
which share part values. We prove exactly these promises next.

## 3. Balance and occupancy

Start with independent, unconditioned uniform binary matrices and
biases on all 2k parts. Each matrix is invertible with probability
at least 1/4 (separate the first factor in the product and subtract
the sum of remaining failure probabilities). Thus all are invertible
with probability >=theta=4^(-2k).

For a bucket at boundary i and an aligned dyadic interval of u coarse
values, let X count the records selected. This fixes e=n-log2 u bits
in a constant number of intervals on the two sides. Each record is
selected with probability P0=u/N because of the biases. Given a first
record, group the other records by which input parts and which output
parts differ from it. Let A0,C0 be the sums of the dimensions of
the differing parts on the respective sides, h=min(A0,C0). Both
sides change since this is a permutation, hence h>=lambda n. There
are at most 2^h possibilities for this class, bounding separately by
input and output injectivity. The specified positions on differing
parts number at least

    E_x A0/n + E_y C0/n - O(k^2) >= e h/n - O(k^2),

where E_x,E_y are the specified counts on each side. Each such row
independently kills the corresponding nonzero difference with
probability 1/2, even conditioned on the first selected record
(the fresh bias hides the row). If all parts differ on both sides,
the pair is independent, so omit it in the variance. In any other
class h<=(1-lambda)n. Consequently

    E (X-u)^2 <= u [1 + O_k(1) max_h 2^(h(1-e/n))]
              <= O_k(1) u M^(1-lambda).                          (106.3)

The maximum in the first inequality ranges only over the remaining
classes. Sum these squares over boundaries, buckets and all dyadic
intervals, including the full one, to get W. Summing u on each level
gives M per bucket, so E W <= W0 eventually for the explicit integer

    W0=(m+1)(b+1) n N 2^ceil((1-lambda)b).

For the load bound, put d=ceil(8/(lambda beta)). Count in Z the
ordered (d+1)-tuples sharing one transition query, summed over the m
steps, with the following greedy independence requirement. At each
extension beyond the first record, relative to that first record,
the new difference is outside the span of previous differences
**in at least one input part and at least one output part**. Spans
are separate within each part. The parts witnessing this can change
at every extension. This is weaker than independence everywhere.

Fix a prefix with j<d differences. Group extensions by their sets
of independent parts on each side, and use A0,C0,h as above now for
these sets. There are at most 2^(h+kj) choices: use all values on
independent parts and at most 2^j choices per other part, taking
the better side. Conditional on the previous coincidences, each
specified row of an independent part kills its new difference with
probability 1/2, independently; these are uniform linear forms
vanishing on the earlier span. The number of such rows is at least
e' h/n - O(k^2), where e'=m-1+l. Thus the sum of the conditional
probabilities of all next extensions is at most

    O_{k,d}(1) 2^(-(e'-n)lambda).

Indeed h>=lambda n and e'>n eventually. Iterating this bound gives

    E Z <= m N (O_{k,d}(1) 2^(-(ceil(b/2)-1)lambda))^d = o(1).

If a query held more than K=2^(1+kd) records, one could extend
greedily d times: at most 2^(kj) records have all input parts in
the corresponding affine spans and as many have all output parts
there. Thus Z=0 ensures the required fixed cap.

Minimize by conditional expectations

    [any matrix singular] + theta W/(4 W0) + Z.

The initial expectation is <1 eventually. Fix one full column of
one matrix at a time, then the biases, with fixed ties. Conditional
invertibility is zero after a dependent prefix and otherwise given
by successive independent column extension probabilities. Every W
or Z event is a system of linear equations in the remaining bits;
its probability comes from elementary elimination. Tuple eligibility
is checked on the actual records, not on the random images. At most
m N^(d+1) tuples are inspected per candidate; d is fixed. Exact bit
work and memory are polynomial in N. The final charts are invertible,
Z=0 and W<=4 W0/theta.

Before deletion the maximum initial-segment discrepancy of each
bucket is bounded by the square root of (b+1) times its contribution
to W, because an initial segment is a disjoint union of at most
b+1 dyadic intervals. Delete records with either low slot among
M-2,M-1. There are at most 4N/M such records globally. For the
resulting discrepancies D_g, summing over all (m+1)N/M buckets gives

    sum_g (D_g+1) <= sqrt((m+1)(N/M)(b+1) 4 W0/theta)
                       + 5(m+1)N/M
                   <= poly(n) N 2^(-lambda b/2).                  (106.4)

This loss relative to full independent charts is why the stated
saving is quadratic in lambda. No uniformity of pairs sharing a
part is claimed.

## 4. A literal reader, including deletion

Each selection needed for a transition specifies the common address,
tag, and possibly some original input coordinates or an individual
pile bit. Require retention too. For each of the two low slots use
the disjoint partition of allowed values by the position of the
**first zero among the top b-1 bits**; the two excluded values have
all those bits one. This produces O(b^2) separate conjunctions.
All constraints in one conjunction factor locally: the affine
charts mix only within parts. In particular comparisons against a
low-slot cutoff have not been treated as one local factor.

Given a conjunction, let L_j(z_j;x_j,y_j) be its local indicator
in part j, with z_j the external query bits in this part. The
number of selected records modulo p is exactly

    sum_{t=1}^R product_j T_{jt}(z_j),
    T_{jt}(z_j)=sum_{x_j,y_j} L_j(z_j;x_j,y_j) F_{jt}(x_j,y_j).   (106.5)

There are at most 2^(D+O(k)) entries per T, all computable by
enumeration in poly(N) time. For an endpoint specify the entire
slot and main address on one side and read individual bits of the
unique record, **without deleting it**. Test retention and order
afterwards, using the ordinary retained-first comparison of the
original slot labels. The same formula applies, including after
pinning any external bits.

For p=2, individual table entries use conjunctions of literals,
XOR of the entries is a lookup, products of k of these are constant
fan-in ANDs, and the sum across t and the disjoint deletion pieces
is one more long XOR. The whole-product rules of P7 Section 3 charge

    B = poly(n) R 2^D <= poly(n) 2^((1-lambda)n)                 (106.6)

per Boolean query. In particular an exponentially long XOR costs
linear in the sum of input lengths; it is not expanded as a tree
of increasingly long commutators.

Here are details for other primes, optional for the communication
result. Work temporarily on p+4 abstract states for odd p (or
more, polynomial in n). Test each local table equality to a
specified field value by its Boolean lookup as above. Enumerate
the p^k tuples of values per t; a true conjunction contributes
the corresponding product as a cyclic displacement on p states.
It is an even action since p is odd. Turn the conjunction's
conditional 5-cycle into this action by a product of O(p) triples,
each a product of a bounded number of relabeled 5-cycles. Over
all tuples, terms and disjoint pieces their concatenation U adds
the desired sum on the p states and fixes four auxiliaries. Test
equality to z by the commutator of

    U (0 a b') U^(-1)   and   (z c' d'),

with four distinct auxiliary states off the cycle. This commutator
is identity if the supports are disjoint and a known triple if
they meet at z. Relabel and concatenate two such triples to get
a chosen whole-product 5-cycle on equality. Programs may use all
abstract states internally, with each record a pair of fixed even
actions selected by one external bit or a constant. The polynomial
overhead fits (106.6) for fixed k,C. This argument uses a prime
field, not an unexplained conversion of large-field rank into
binary rank.

For any selected set of <=K records test that its count equals
1 modulo p. For each original input bit recover the count with
that bit one, demanding 0 or 1, giving a candidate word. Require
agreement of all pattern counts on <=K input positions with the
singleton at that candidate, always modulo p. If the selected
set differed, a point of the symmetric difference of size <=K+1
could be isolated by <=K positions; the count difference there
would be 1 or -1, impossible. To obtain all singletons first try
all additional patterns on <=K-1 positions. Every actual record
is isolatable. Deduplicate, rank by x within tag, and recover the
individual pile bits for the selected singleton by the same count
queries. All these combinations use Boolean depth O_K(log n)
above the equality queries, as in P7. The price remains (106.6).
Empty queries are allowed.

## 5. Whole permutation and scope

Use the P7 Section 5 endpoint insertions and two-pile sweep. On
the b slot wires, or the b+1 local transition wires, the number
of available points eventually exceeds p+4. To apply a controlled
triple, convert its Boolean 5-cycle test to the desired triple by
relabellings within this local space. Each individual record has
a fixed even action per branch and costs poly(n) actual gates:
split into triples, append the selector bit at its branch value
to each triple, and use P7 Section 3's affine normalization and
controlled-flip commutator. This acts correctly on **all** local
points without a clean state. The endpoint insertion count uses
three temporarily pinned external bits specialized at all eight
patterns; there is still space for these same tests. These are
literal charges, not reuse of an unprinted table.

Each endpoint insertion uses O(M^2) insertion/position cases,
O(M) triples each, with O(M^2) comparison-controlled triples
for the counter per triple. Each transition uses 2^l tags, K
ranks, four pile pairs and O(M) triples per event. As in P7
charge poly(n) per bucket for its actual offset and parity
adjustment. The rank tracking there needs only the chronological
tag order, actual pile tests and discrepancy: lose at most
2D_g+6 positions per participating pile plus global deletions.
Thus (106.4) bounds all disagreements up to polynomial factors.
The residual P times the inverse constructed permutation is even
for n>=4 and can be evaluated and corrected once by O(poly(n))
gates per moved point. Overall prepadding cost is at most

    poly(n) ( N 2^(-lambda b/2) + M^5 B + M 2^l B ).

With b=floor(lambda n/16) this fits the declared length with
six spare gates eventually. Verify on all N inputs. All choices,
including the first successful partition and prime, depend only
on the table. Use the Q32 conventions: for n>=2 take the maximum
of the displayed public length and s(n)+6, pad deterministically
by NOT pairs and the five-letter identity for odd surplus. On a
failed test outside the class use the supplied spelling padded.
For finite startup sizes use canonical shortest enumeration with
fixed ties through s(n), empty at n=0 and shortest at n=1 (the
two one-bit endpoints necessarily have different parities).
Equivalently if a qualifying table hits a size exception, including
an overflow or a failed verification, enumerate there; all such
exceptions are confined to bounded n for the fixed constants.

**What remains.** This is an unrestricted *reading procedure* once
the graph has a short expansion of the indicated form. No bound
(106.1) or (106.2) is known here for arbitrary polynomial-size
spellings. In particular rank of a scalar output table is not
rank of the graph; a separate protocol for each bit cannot simply
be charged once. Nor does a full-rank graph at one split exclude
success at another split or by an unrelated compiler.
