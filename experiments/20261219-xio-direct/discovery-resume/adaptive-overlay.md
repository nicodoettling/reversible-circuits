# Exact diffusion off chosen records, before pricing

21 December 2026, 146675c with the experiment delta.
[Adaptive search](adaptive-price.md), [Q143](../tuple-laws.md),
[Q142](../frequency-transport.md). **Unconditional positive path
algorithm for arbitrary permutations. Its guaranteed signal
is smaller than (142.1).** It also gives an automatic pass on
concentrated prices of either sign without any suffix search.

Use the [December B](../plan.md) model: N=2^n, original n wires,
positive distinct-wire NOT/CNOT/Toffoli, rightmost gate first,
any fixed polynomial source bound s. Fix rational 0<eta<=1/16,
L=2^floor(eta n/4), W=2^floor((1/2-eta)n). For large n set

    l=floor(eta n/4)-ceil(sqrt(n)),    m=2^l.

The basic operation works for 2<=l<=n-2 at cost poly(n)(m+1).

## 1. An exact law for a partial bijection

Given **any** m distinct sources S and specified distinct images
Y via a bijection F:S->Y, produce a public list of N-m
permutations with equal weights so that

    x in S:       Q(x)=F(x) in every entry;
    x outside S:  Q(x) uniform on the complement of Y.

This is not a claim that different inputs have independent
images. All words have length poly(n)(m+1). The list is
generated in bounded poly(N) work, including any tie breaking.

Take the aligned set B with first n-l bits zero. Map B
in order onto S by A, and onto F(S) in the corresponding
order by C. For either injection extend on the union of
domain and range by matching unused domain and range points
in order. Fix the rest. Correct odd parity by a transposition
outside this union. Implement the two even extensions by
[Q24](../orbit-copies.md) Section 1 in poly(n)(m+1) gates:
decompose on at most 2m+2 points into swaps, then pairs of
swaps into triples, including a single triple for overlapping
swaps. This does not require the global P itself to be even.

On the upper u=n-l bits, fix zero and rotate the remaining
2^u-1 labels by a uniform offset h in their cyclic order
1,...,2^u-1. One step is addition of one modulo 2^u followed
by the swap of labels 0 and 1. Use controlled flips from
high bit to low before changing the low bit, borrowing from
the suffix. For a general h, **do not** repeat h times.
Bit rotation by i positions multiplies the nonzero-label
residue by 2^i modulo 2^u-1, with all ones representing
residue zero; it fixes the excluded all-zero label. Conjugate
one step by these rotations for the set bits of h. The cost
is polynomial in n. Independently XOR a uniform l-bit shift
into the low bits exactly when the upper part is nonzero.
For each shift bit use an unconditional flip and one with
all upper controls zero; another low bit is available.

Call the resulting permutation R. It fixes B pointwise,
and for every point outside B the N-m choices visit every
point of its complement exactly once. Print C R A^(-1).
There is no fresh initialized wire, and all actions are even
on the full register. For the chosen m all lengths are <=L
eventually. The erased region can be large because no
arbitrary function on it is being printed.

## 2. A table-adaptive signed baseline

Choose S by mapping B under the public pair-uniform list of
Q143 Section 3 (k=2). Only the **pair law** is used, not a
law conditioned on m points. Take F=P restricted to S.
The images of the two aligned positions show that each x is
included with probability m/N and each ordered distinct
x,x' with probability m(m-1)/(N(N-1)). This gives

    Pr[Q(x)=P(x)] = (m+1)/N,
    Pr[Q(x)=y] = (N-m-1)/(N(N-1))  for y!=P(x).

For the second formula require x and P^(-1)(y) outside S,
then multiply by 1/(N-m). Thus the positive expectation is

    m/(N-1) P + (1-m/(N-1)) J,

where J is uniform. Subtract the uniform translation law
with the indicated coefficient, then rescale. The exact
signed charge is 2(N-1)/m-1 before normalization. The
positive version alone gives true signal
N^(-1+eta/4-o(1)) with wrong entries <=1/N. All tables
and amplitudes are computed before pruning. The work need
not enumerate arbitrary m-subsets: only poly(N) choices of
S are used. In particular this bypasses the fixed-k cost
of applying the Q143 conditioning construction itself at
growing k. The signal is still less than 1/W; no comparison
conclusion follows from this baseline alone.

## 3. Price-directed use

Use a round of [the search](adaptive-price.md) with price D,
entrywise l1 norm one. This time choose the injection itself
from the price **before** making the list. For either sign
sigma, any m-entry partial matching A gives an actual word
with

    sigma <D,Q> >= sum_((x,y) in A) sigma D_xy - 1/(N-m).

Indeed the remaining part of the mean has absolute value
at most 1/(N-m); take the best literal word by table scans.
Maximize the first term by a cardinality-m assignment on
either signed matrix. For example add N-m dummies on each
shore, allow real-dummy edges of weight zero and prohibit
dummy-dummy matches. Every perfect assignment now uses m
real edges, and each size-m matching extends. Use the
polynomial matching procedure of [the transport note](
public-transport.md) Section 2 or the elementary augmenting
version there. No single matrix entry carries an inferred
gate value.

Take the better sign and accept at price >=2/W. Include the
actual word as one whole candidate in the adaptive procedure;
its permitted length is now L rather than T, which Q142
allows. If both attempts fail, then for every partial matching
of size m,

    |sum_A D_xy| < 2/W + 1/(N-m).

In particular when search is needed the true mass u>=1/16
and its top m entries together are below that bound, as are
all m mutually disjoint rival entries. Hence on removing
the top m true entries the residual normalized true price
has maximum atom <=O(1/(m W)): the discarded mass is O(1/W)
and every remaining true entry is no larger than their
average. This cap follows from a constructive weighted path
choice, not a premise that the questioner gives diffuse
prices. We keep the original price for the actual search.

**Limit.** For uniformly weighted true entries the displayed
mean only buys m/N, not 2/W. The proof does not align the
remaining dense part using the fact that P has a polynomial
spelling. It therefore changes the guaranteed scale and
removes some prices, without supplying the needed uniform
bound on the adaptive search.
