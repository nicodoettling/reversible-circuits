# Q110. Sort once, then conjugate inside single-color blocks

20 December 2026. **Author proof of a general transfer, candidate
construction open.** [December B](plan.md), [Q108](exact-probes.md),
[mixing paths](review-q9-q11/mix-paths.md). This is an alternative
to the [one-bit task Q109](weak-reversible.md). Here a candidate
may have *any fixed exponent saving* from N, even much longer
than sqrt(N). It must sometimes predict an entire output string.
No requirement that a typical sampled candidate be a good
approximation to the whole permutation. No cryptographic theorem
used in this transfer.

## 1. Statement

Fix rational 0<alpha<=1/4, N=2^n, any fixed polynomial bound
s(n) for positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost acts first). Given the table of the source permutation
P and the following data:

* q<=N^(alpha/1000) literal positive words Q_i on the same wires,
  each of length <=N^(1-alpha);
* a one-hot selector of depth <=alpha n/16 over two-input AND
  and unary NOT, on x and all the Q_i(x) bits. It may also use
  bits of additional same-wire words under the same q and length
  bounds (count them among the q and set their selection flags
  false). Require a polynomial-in-N description, not a shallow
  description of the Q_i themselves;
* at most e<=N^(1-alpha/100) x where the selected answer differs
  from P(x),

there is a deterministic bounded poly(N,s) compilation into a
literal exact word of eventual length 2^floor((1-alpha/20000)n).
No invariant subspace, private setup, extra wires, or selector on
the inverse is needed. The erroneous inputs need not be known in
advance, and the proposed answers may collide on them. All tests
are on feasible input data only; the selector must be one-hot on
those data. For comparison use common data from P or the compared
sampling procedure of Section 4. Giving the raw source as Q_1
is *not* enough for comparison.

## 2. Rearrange inputs

Set b=floor(alpha n/16), J=2^b, k=floor(alpha n/128),
d=floor(k/100), D=2^d. Work at sufficiently large n with d>=2.
Use the b low bits as slot within each of N/J bins. Sort the
first J-2 **original slots** in each bin by selected index,
breaking ties by original slot. Use the other two labels as
reserves. All comparisons are functions of the bin, for two
specified original slots. One may compare the two one-hot outputs
by a disjunction over pairs i<i' and over ties as appropriate.
Using a binary OR tree with NOTs adds <=4 log2(q+1)+O(1) depth.

To print a comparison-controlled triple use [Q108](exact-probes.md)
at eta=alpha/16 for the bits of the original Q_i. Pin the slot
and three temporary bin bits to the specified pattern, retaining
all other bin bits as the context. Relabel the completed triple
as needed. A literal bin bit on this context or the pinned data
is also available. Implement the Boolean circuit above those bits
by the same 5-cycle AND/NOT rules of [Q109](weak-reversible.md),
with both sides of the comparison reading **original**, not
partially sorted, slot values. Thus one comparison costs at most

    B = poly(n) (N^(1-alpha)+1) 2^(alpha n/16)
                      4^(alpha n/16+4 log2(q+1)+O(1)).

Use P7 Section 5 endpoint insertions as in [Q106 Section 5](
bank-charts.md), including simultaneous counter increments at
all eight settings after specialization and compensating any odd
insertion by a swap of the reserve pair. No slot starts clean.
This gives a literal permutation W mapping the original input
into its sorted position, at cost poly(n) J^5 B. In particular

    |W| <= poly(n) N^(1-alpha/3)

by 5/16 + 1/16 + 2/16 + 8/1000 < 2/3. All accounting includes
actual repetitions of complete words.

## 3. Conjugate without an input-to-output controlled copy

Put R=P W^(-1), a mathematical permutation available by table
evaluation. For a low bit j among the last d positions, let T_j
flip it. We want an exact word for

    C_j = R T_j R^(-1).

Partition each bin into aligned blocks of D consecutive slots.
Keep the blocks contained in the first J-2 positions with a
constant selected index i throughout. Omit at most q+1 blocks
per bin (only boundaries and the reserves). Write S_(ij) for
T_j restricted to kept blocks of i and identity elsewhere.
For each i, its kept blocks form an interval of block numbers
within each bin. Decompose an interval into O(b) aligned dyadic
ranges, and flip j on each range by a prefix-controlled gate.
The other d-1 low wires are unused, so a borrowed-wire
implementation works. Thus |S_(ij)|<=poly(n) N/J for each i,
even when the ranges are arbitrary functions of the bin.

Use the product, in fixed order over i, of

    (Q_i W^(-1)) S_(ij) (W Q_i^(-1)).                             (110.1)

These are actual conjugations **without** an extra control wire.
Compare with the ideal conjugates by R. In a kept block they
conjugate the same disjoint pairs, with identical images for every
pair not meeting a wrongly answered input in sorted coordinates.
At most e pairs are affected over all i for fixed j. Each such pair
costs <=4 disagreements. Even if different actual conjugates collide
on bad images, bi-invariance of disagreement count and the triangle
inequality give total distance to C_j at most

    4e + (q+1) D N/J.

The second term pays for all omitted blocks. Compute the true
residual, an even permutation since n>=4 and T_j and the printed
products are even. Correct once by [Q24 Section 1](orbit-copies.md).
Total literal cost for one exact C_j is at most

    poly(n)( q(N^(1-alpha)+|W|+N/J) + e + (q+1)D N/J )
        <= poly(n) N/2^k.

Here the e term has saving alpha/100 > alpha/128, and
b-d-log2(q+1) >= k eventually. No test of the selected index on
a target image is necessary.

Apply [Q24 Section 2](orbit-copies.md)'s deterministic assembly
to tau=R^(-1) and the d low directions. Its inputs are precisely
the literal words tau^(-1) T_j tau constructed above; every subset
product costs poly(n) N/2^k. This use is of D2 Sections 3-5 and
D2.1's corrected final assembly at the verified hashes there.
The phase calculation and bin sort give cost
poly(n)(N/D + D^28 N/2^floor(k/2)) <= poly(n) N/D including the
sparse even repair. R is even. Invert as necessary to get R,
then form R W=P. This fits the public length with slack.
Generation, evaluating W and all correction tables, and final
verification are bounded poly(N,s) for the stated fixed constants.
Use the same padding, finite conventions and verified fallback
as [Q109 Section 5](weak-reversible.md), including the one-wire
parity exception.

## 4. A sufficient weak vote on the entire domain

Here is a general sufficient *construction task* using the public
source or its table. Put kappa=alpha/10^6 and tau=2^(-floor(kappa n)).
Each draw takes bounded poly(N,s) work and gives a positive
n-wire word of length <=N^(1-alpha).
It can abstain pointwise by giving two such words, voting their
common image where they agree, abstaining elsewhere. On all but
<=N^(1-alpha/100) inputs x require, for every y!=P(x),

    Pr[vote P(x) at x] >= Pr[vote y at x] + tau.                  (110.2)

No identification of exceptional inputs is needed. The output law
of a draw must be common on equivalent inputs, or have a negligible
gap uniformly over eligible pairs on the **complete data** given
both sources at every nonuniform
poly(N) size. This is a task, not an added assumption.

Take T=ceil(64(n+1)^2/tau^2) independent draws. For a fixed comparison
of true and rival votes the summands in {-1,0,1} have mean >=tau.
The bounded independent sum estimate gives error exp(-Omega(n^2)).
Union over <=N^2 comparisons. Use the first candidate image having
maximum count of active votes, defaulting to the first on no votes.
A maximum with positive count is an image of some word in the list,
even if the first word with this image itself abstained. The selector
is one-hot. As in [mixing paths Section 6](review-q9-q11/mix-paths.md),
pairwise equality, counting by carry-save triples and parallel
comparisons with fixed ties cost depth <=1024 log2(q+2)+O(log n)
for q<=2T. Since log2 q<=2 kappa n+O(log n), both size and depth
meet Section 1 eventually. The high-probability event gives the
required error budget, which is checked directly by the compiler.

When the draws are computed from the table alone the entire result
up to a fixed dummy upon failure has the same distribution.
Otherwise telescope the <=T complete draws, with both descriptions
known and the rest generated internally by an enlarged polynomial
test. Add the negligible failure probabilities for the supplied
spelling fallback. This multiplies by at most the number of fresh
words for repeated use. Exactness is enforced even on failure.

**Limit.** Relative to the earlier mixture bound, the cost barrier
at a path length near sqrt(N) is removed. No construction here
establishes (110.2) with comparable whole draws for all short
endpoints. A gain in one output bit (Q109) is different from a
plurality gap on whole images; neither task is substituted for
the other.
