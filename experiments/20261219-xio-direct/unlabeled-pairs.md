# Q205. An unweighted matching with no output labels

21 December 2026 on 146675c with direct drafts. **Author
reduction, matching search open.** [Contract](plan.md),
[Q204](common-weight.md). No cryptographic premise.

## 1. Sufficient finite search task

Take K=2^16, d=floor(n/K) or ceil(n/K), M=2^d, b=floor(d/8),
J=2^b, N=2^n. All asymptotics are eventual. Throughout, a
literal sign is (-1) to the power of a designated bit of a
positive distinct-wire n-wire NOT/CNOT/Toffoli word, rightmost
first, with optional overall polarity.

Input: **just J disjoint unordered pairs of n-bit strings**.
No weights, labels, endpoint table, chart or source word.
Promise: a literal sign of length <=s(n) is constant on each
pair, with J/2 pairs of each sign. Here s is any fixed public
polynomial. For H a sign, define its panel score

    D(H) = (1/J) sum_{pairs {x,x'}} H(x) H(x')
           - [ (1/(2J)) sum_{sampled x} H(x) ]^2.              (205.1)

A promised sign scores one. A constant scores zero. Seek just
one sign of length <=floor(J/(n+1)^2) scoring >=1/8; no need
to recover any supplied wording, output value, pair labeling
or prescribed parity. Require bounded poly(N) generation, with
success >=N^(-C) for some fixed C on promised panels, no
behavior required on other panels beyond the cap. This is
also polynomial in J with a large fixed exponent.

**Conditional transfer.** A procedure for that task for all
fixed s gives the full December B conclusion with the epsilon
of Q204. In particular accuracy is exact on every input and
tape; the full word laws at equivalent descriptions of even
different lengths have negligible statistical distance in N,
including polynomially many fresh calls with both descriptions
known. The same proof works asking for success over the
particular panel draws below rather than worst-case panels.
In that version require the floor at **each reached call**
conditional on drawing a panel with all points distinct, or
for the joint event of distinctness and success. Do not count
repeated-point panels toward a rare success probability.
The search task, not a claim that it has been met, is the
point. This is not a security or hardness assumption.

## 2. A smaller exposed alphabet permits every balanced split

Use Q204 Section 3 on one block. Write y_x for its true d bits,
v for the current trimmed input marginal and D_x for the
conditional uniform rival law. Put B=2^floor(d/2), q=2^20,
gamma=1/64 and w=(1-gamma/16)v+(gamma/16)Uniform. Then

    max_z D_x(z)<=1/q,          p_z=sum_x v_x D_x(z)<=1/B,
    rho_z=sum_{x:y_x=z} w_x <= B/M.

The last inequality uses the cap B/N and N/M preimages.
As in Q204 write c_az=sum_x v_x D_x(a)D_x(z) for a!=z
and c_aa=0. Its mass m is <=1, both marginals <=1/B.

Choose a permutation F of the block, and let h(z) be the
first b bits of F(z). Define the bucket vector and pair matrix

    r_i = sum_{z:h(z)=i} rho_z,
    C_ij = sum_{a,z:h(a)=i,h(z)=j} c_az.

There is a deterministic bounded poly(N) choice with F of
polynomial gate length in n and

    ||r - 1/J||_1 <= 1/128,
    ||C - m/J^2||_1 <= gamma^2/32.                              (205.2)

Norms on matrices here sum over **all entries**. It follows
for **every** f in {-1,1}^J with sum f=0, simultaneously, that

    sum_x v_x (sum_z D_x(z) f(h(z)))^2
       <= 1/q + ||C-m/J^2||_1 <= gamma^2/16.                   (205.3)

Indeed the diagonal has mass at most 1/q, and the constant
matrix contributes zero. This proves Q204 (204.2) with
b_t(z)=f(h(z)), even if f is picked adaptively from roughly
2^J choices. No enumeration over f is needed.

**Proof of (205.2).** Use just one shear triple of Q204
Section 2, of polynomial degree <=3 per output bit. For
any <=4 distinct labels, the joint images have distance
O(1/B) in TV from independent uniform labels, by the
interpolation and two half-collision bounds there. In
particular for two distinct labels the probability of equal
buckets is 1/J+O(1/B). Expanding the sum of squares of r_i
gives

    E ||r-1/J||_2^2 <= B/M + O(1/B).

For the matrix, expand sum C_ij^2 using two independent edges
of submass c. With four distinct ends the two simultaneous
bucket collisions have probability 1/J^2+O(1/B). The mass
with any cross-edge equality is <=4/B by the row and column
bounds; neither edge is a loop. Subtracting m^2/J^2 gives

    E ||C-m/J^2||_2^2 <= O(1/B).

Choose F by minimizing the conditional expectation of

    J ||r-1/J||_2^2 + J^2 ||C-m/J^2||_2^2

one coefficient bit at a time. This uses only tuple transitions
on <=4 labels and exact rational elimination as in Q204. With
J<=M^(1/8) the initial expectation tends to zero. Each squared
one-norm in (205.2) is bounded by the chosen potential by
Cauchy-Schwarz, proving the claim eventually. The chart cost
depends on n, not on the number of splits. One can equivalently
retain degree 23 and sixteen triples; neither is needed here.

## 3. Two points per bucket, then erase the bucket names

Define mu_i as the law of x under w conditional on h(y_x)=i.
Each bucket has N/J preimages and w_x>=gamma/(16N). For each i
independently take X_i,X'_i iid from mu_i. Each mu_i has maximum
point mass <=16 J B/(gamma N); the probability of any repeated
point is <=16 J^2 B/(gamma N)=o(1), since buckets are disjoint.
On repetition discard this panel. Sort the two entries of each
pair and sort the pairs. Do not retain bucket labels in the
input for the search.

Every distinct panel meets the promise of Section 1. In fact
one bit of h(y_x) gives a perfect sign: precisely half the
buckets have that bit set. Its length is at most the source
bound for this Q112 call plus the polynomial cost of F. Use
the same enlargement for inverse queries and all recursion
levels as specified in Q204. This short sign is not handed
to the search, or printed from the original spelling.

For any fixed possible answer H write

    a_i=E_{mu_i} H(x),   A=(1/J) sum_i a_i,
    V(H)=(1/J) sum_i a_i^2 - A^2.

Before discarding repeats, the expectations of the first term
of (205.1) and the unsquared mean in its second term are
respectively (1/J) sum a_i^2 and A. They are averages of
J independent variables in [-1,1], not necessarily identically
distributed. Separately for either mean the probability of
deviation >1/128 is <=2 exp(-J/(2*128^2)). For instance, the
second derivative of the log moment generating function of a
bounded variable in this interval is its variance under tilting,
at most one. Integrating twice and applying the exponential
Markov bound gives the estimate.

There are at most 2n(1+n+n^2+n^3)^L possible signs of length
<=L=floor(J/(n+1)^2), including polarity and padding positions
with a formal blank. The log count is o(J). Thus except with
probability exp(-Omega(J)), **simultaneously** for all such H,

    |D(H) - V(H)| <= 3/128.                                      (205.4)

This uses |a^2-b^2|<=2|a-b| on [-1,1]. It justifies choosing
H *after* examining the panel. We only need a lower bound on
the probability of a panel both distinct and satisfying (205.4),
so subtract the two failure probabilities without conditioning.
The same proof allows any fixed length envelope o(J/log(n+2)).

Any successful H on such a panel has V(H)>=13/128. Compute
a_i exactly from the actual table and w. Assign f_i=+1 to the
largest half, -1 to the rest with deterministic ties. Then

    (1/J) sum_i f_i a_i >= V(H)/2.

Indeed this choice maximizes the linear form over all vectors
in [-1,1]^J of sum zero (transfer weight to larger entries).
The vector with entries (a_i-A)/2 is feasible and attains
V(H)/2. This argument uses a real vector only to bound the
objective; the selected split is a sign. By (205.2) we have

    E_w H(x) f(h(y_x)) = sum_i r_i f_i a_i
        >= 13/256 - 1/128 > gamma.                              (205.5)

No training-label fit, recovery of the chart, or independence of
the returned H from the data was used. In particular (205.5)
is not deduced just from high pair agreement without the squared
mean subtraction.

## 4. Honest selection, prices and comparison

Draw a fresh panel and search on each attempt. Use exact integer
weights after clearing denominators, drawing a uniform integer
below the total by rejection from the next power of two, with
n^2 trials then abandon the attempt. This gives per attempt
additional failure <=2J 2^(-n^2). Validate the sign format,
length and score. Compute the split and **check (205.5) on the
full table**, requiring >=gamma before accepting any vote.
That check suffices even on an atypical panel. Success on
any reached call is at least N^(-C)/2 eventually: for worst-case
panels multiply the success floor by the probability of a good
distinct panel. For conditional-average success multiply by the
probability of distinctness, then subtract the exponentially
small estimation and sampling failures. Use
ceil(4 n^2 N^C) attempts, taking C a nonnegative integer
by enlargement; a failed call propagates a common dummy.

Replace Q204's parity in each update by b_t=f_t composed with
h_t. Equations (205.3) and (205.5) supply exactly its two
requirements. In the rank circuit the b_t(z) are still **fixed
constants for a proposed label z**. The J-bit table of f_t
is not an extra input-dependent lookup inside a vote.
The actual H_t word has length <=L. With K=2^16 and the Q204
reader depth, per-bit price before a prefix is now at most

    N^(1/16 + 1/(8K) + o(1)).

Thus the Q185 route words have exponent <=1/2+1/16+1/(8K)+o(1)
<5/8. With arbitrary allowed prefixes of length poly(n) N^(5/8)
the level-zero reader exponent is <=5/8+1/16+o(1), since a
literal concatenation **adds** the prefix and H lengths.
The Q112 induction, miss counts, finite conventions, verification
and final common length are unchanged.

The total number of calls is polynomial in N with fixed constants.
Even conditional on an earlier successful history the probability
of failure at the next reached call is <=exp(-2 n^2). A union
bound gives negligible exhaustion in N. Use the same public
polynomial size bounds and deterministic table-driven choices
throughout, and couple the whole construction by the same coins
on equivalent descriptions. No private spelling enters the
selection. On successful runs the outputs agree exactly. Upon
actual failure use the verified padded original as in Q204;
the probability of disagreement is negligible, also after
multiplying by any polynomial number of fresh calls. Every
tape has exact functionality. Neither this argument nor
(205.4) requires cryptographic security of a search algorithm.

**What is missing.** A procedure for (205.1) meeting the size,
runtime and probability requirements. There is no claim of
an algorithm for every promised matching, nor does the reduction
show that solving those worst-case instances is necessary. A
printed circuit large enough to memorize an entire panel is not
justified by (205.4).

## 5. Checks and a shorter transfer

[Role 2 audit](constructive-resume/unlabeled-checkpoint.md)
found no blocking issue, distinguishing the two success
calculations above. This is an internal proof review only.

[Finite check](check_unlabeled_pairs.py), [results](unlabeled-pairs-results.json).
From 146675c with direct drafts, Python 3.14.4, standard library,
deterministic, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_unlabeled_pairs.py

The 15,625 rational vectors of six entries exercise balanced
split optimality against all balanced choices. For four buckets
of two points the test checks all 256 ordered draw patterns
against all 256 signs, including the nonzero bias of the squared
mean. The empirical product is unbiased, the **score** need
not be; (205.4) uses a tail estimate. For eight labels it also
tests the matrix identity and norm bounds across 2,520 bucket
charts and 15,120 chart/split combinations. These are small
identities, not a demonstration of the required search.

**Prefer the [two-class transfer](discovery-resume/two-fiber.md)
for worst-case matching solvers.** It uses half of the pairs
from either side of one true output bit. Individual class
sampling without replacement permits much larger matching sizes.
The limiting score is the square of half the difference between
the two class means. A successful algorithm on those draws
therefore supplies an ordinary supervised bit vote directly.
It also permits a different solver for opposite-bit pairs.
These are different distributions from the one-pair-per-bucket
law of this note. A solver guaranteed only on the latter cannot
be plugged into the former without a separate argument.
