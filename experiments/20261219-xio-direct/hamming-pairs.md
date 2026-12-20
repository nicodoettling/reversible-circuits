# Q78. One unweighted Hamming test, with a square-root period

20 December 2026. **Author proof of a conditional reduction** to
[December B](plan.md), following [Q77](twin-sums.md). Replace all
the coefficients by bits. Only ordinary Hamming distance to a
public binary pattern is read. The same modulus, a power of two,
is used at every entry; it is exactly the square root of the
number of bits. This does **not** make the bit an unwrapped
majority. No new assumption is used.

## 1. Sufficient problem

Use Q77 with p as there, P=2p and U=P^2. Transform the public
queries into binary strings q_(i,m) of length U. The publisher
is given **one** string y of length U and these patterns (or just
their literal public generator). The comparison supplies both
private strings to the observer, with all the auxiliary data
and private-generation context in Q77, including the additional
randomness below but not the publication coins. Use

    b(y,q) = 1[ dist(y,q) mod P >= P/2 ].

For each of ordinary and mixed, at every slot and every address
the two distances divided by P are within 1/32 turn of the
**same** center, 1/4 or 3/4, modulo one. In either law, before
the context or patterns are given, the pair of private strings
has distance in total variation at most

    2 exp(-U/8) + U^2 2^(-n^2)                                (78.1)

from two independent uniform strings. Each is exactly uniform.
This bound holds even if the original pair of Q77 keys and
queries is fixed in advance, before randomization here. It does
not assert independence given the public transformations.

It suffices to realize Q77's two requirements with this bit:
average correlation >=delta on the first private string in
the ordinary experiment and negligible comparison gap beta in
the mixed one for the full publications. Use the Q76 packed
five-state cost or the [alternative](binary-route/open-audit.md)
with its own shape. It is also sufficient to publish from y
and just the **explicit pattern list**, a poly(N)-time input,
but this list cannot be charged as a free bank. Its succinct
generator is described below. An algorithm that works pointwise
for all pairs with the indicated margins and all such lists
would in particular suffice. None is assumed.

## 2. A balanced encoding

First undo Q77's XOR change of variables, **after** rounding.
That is, precompose (77.1) with XOR by the public t0, using
the same constant and sign adjustments in Z/p. For each query
write the new constant as c and the k coefficients as a_j, all
in [0,p). On the unshifted vectors v0 and v1 of Q77 this reads
exactly its two answers before thresholding. Every coordinate
belongs to one side: on that side it carries a bit X and on
the other side it is zero. The first block belongs to side 0,
the remaining two to side 1. X may be zero. Given just one z
and Q77's public fields the publisher knows its side from the
dummy block of z XOR t0, since w is nonzero. There is no need
to determine the other side's active bits.

Allocate 4p positions for each coordinate j. Fill the strings
and the pattern as follows, with each entry describing p pairs:

    positions        active side     passive side   pattern
    first  2p        (X,X)           (0,0)          (0,0) a_j times,
                                                    (0,1) otherwise
    second 2p        (X,X)           (1,1)          (0,1) throughout.

Between the two private strings this block has distance
**exactly 2p**, independently of X. On side b its distance to
the pattern is

    2p - a_j + 2 a_j v_b[j].

The second half balances the inter-string distance while adding
the same p to both pattern distances. This avoids preparing any
randomness conditionally on a missing secret.

Let B=4pk. Allocate an additional P coordinates with zero on
both sides. Put exactly (2c + sum_j a_j) mod P ones there in
the pattern, in initial positions. The distance on side b is
now exactly twice the corresponding Q77 residue, modulo P.
No secret-dependent quantity was needed to form the pattern.

## 3. Randomization and price

There remain R=U-B-P positions. Draw U independent fair bits
and count their ones W. Clamp W to the integer interval
[B/2,B/2+R], writing the result as D. Fill the remaining
coordinates by all zeros on side 0 and D-B/2 initial ones
on side 1 followed by zeros. Use the same fixed alternating
pattern 0,1,0,1,... there. The change to the distance on side
0 is R/2; on side 1 it is R/2 plus at most one (one if the
prefix is odd). Since R/2 is P/2 modulo P, compensate by
adding P/2 modulo P to the preceding prescription for the
number of ones in the P common positions. Thus in total

    dist(y_b,q) = 2 V_zb + e_b mod P,     e_0=0,  e_1 in {0,1}.  (78.2)

The correction is the same at every cell. Indeed U/2 and B/2
are multiples of P, and the subtraction of P/2 accounts for
the P common positions. No approximation occurs on the tails
of W. The old 1/64-turn error plus 1/P is <1/32 for these
parameters, proving the exact predicate and center claims.

Permute the coordinates simultaneously by sorting U independent
n^2-bit tags with fixed index ties; XOR the same independent fair
U-bit mask into both strings and every pattern. Use this same
permutation and mask for the whole batch. These two operations
preserve distances. The probability of ties is <=U^2 2^(-n^2).
Otherwise the order is exactly uniform. The unclamped W lies
in [U/4,3U/4] except with probability <=2 exp(-U/8), and that
interval is inside the allowed one since p>=256(k+2). In the
ideal coupling, a uniform permutation of a difference of weight
W is uniform among weight-W strings. Mixing by the binomial
law gives a uniform difference. The XOR mask makes the first
string uniform independently of the difference. Coupling on
no ties and no clamping gives (78.1); the actual algorithm uses
only bounded fair coins. No idealizations are needed in (78.2).

All sizes are polynomial in n. Tags, permutation, mask and
D use only fresh independent coins, and the query generator
uses Q77 public fields. Pattern computation from the modular
coefficients uses polynomial bit counts, comparisons and fixed
permutations, with additional O(log n) Boolean depth by
carry-save summation, final carries and multiplexing. Similarly
the count in b costs O(log n) additional depth. Fixed fresh
constants may be included in the public data. Hence the same
short **nonprivate** literal evaluator exists. In particular
this padding does not require a separate M-bit option for
every slot.

Run any qualifying publisher on that side's transformed string.
The unused-copy comparisons of Q77 need only this one string:
its active input bits are known, its passive blocks are fixed,
and the entire pattern generator is public. The occurrence of
the **other** string in the mixed comparison does not make
it an input to this computation. All publications and fresh
fields are therefore admissible postprocessing in each such
step. The ordinary gain is unchanged by (78.2); the mixed
comparison is precisely the one needed. There is **no** term
for (78.1) in the transfer, since the publisher requirements
are on the actual laws. In particular an average guarantee
for two uniform keys with independently chosen queries would
not suffice. The total batch gap is still (77.4).

**Open.** Produce a cheap privately comparable reading, not
just the unweighted representation. An exact literal evaluator
containing y is not the required algorithm.
