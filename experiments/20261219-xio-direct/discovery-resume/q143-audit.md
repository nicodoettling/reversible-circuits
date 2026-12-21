# Q143 independent audit: tuple correction and task order

21 December 2026 at 146675c with the experiment delta.
[Q143](../tuple-laws.md), SHA-256
91a879d3a0d4b81aa0b82ad93d973ace633843ba1702acab17394a89a2184921.
**Keep. No blocking error found.** Single-reader proof check;
the exact laws and the fixed-dictionary bound do not establish
or rule out the unrestricted positive compiler. Use [December B](
../plan.md), N=2^n, positive distinct-wire n-bit NOT/CNOT/Toffoli,
rightmost gate first, chronological row matrices. Here a law is
a rational finite graph for calculation, not an exact sampler
from a bounded number of fair bits.

## Approximate blocks, lines 54-116

For j=2k fixed and n sufficiently large, w fits either bank.
For a fixed nonzero difference in a bank of a bits the kernel
probability is (2^(a-w)-1)/(2^a-1)<=2^(-w). A fresh function
is used at each stage. Couple on its **distinct** arguments
after the previous stages; no independence across repeat
arguments is needed. In the ideal experiment equal x's imply
distinct shifted y's, and otherwise each pair collides with
probability 2^(-b). Conditional on no such collision the next
x's are independent uniform, regardless of earlier values.
Condition further on distinct new x's to get independent
uniform last y's. The reference distinct-point law loses at
most binom(j,2)(2^b-1)/(N-1) by requiring distinct x's, within
the stated bound. Thus rows are within 1/4 of uniform, each
pair within 1/2, and the stationary law is uniform. Iteration
contracts TV of signed zero-mass differences by 1/2. Bounding
each Euclidean row norm by its l1 norm gives the factor
2 sqrt(B) in the Frobenius estimate.

In the empirical mean squared error, diagonal inner products
are exactly B, cross products of distinct trials factor, even
after revealing edges of the current trial in sequence. The
mean squared error is <=epsilon^2/2 initially. Conditional
minimization therefore gives (143.1) with slack. B<=N^(2k),
L=1024 B^13, and each menu has 2^O_k(n) choices, not a
generic function on a half of n bits. Products of O_k(n)
denominators and their polynomial sums have polynomial bit
length. The linear changes use O(n^2) gates, each table at
most O_k(n) constant-control flips (at fixed w), and the
extra wire exists for large n. Thus the power of n in the
O_k(n^3) final literal count is independent of k.

## Correction on the generator space, lines 118-179

For the convention (R_g f)(h)=f(h composed with g), an
indicator indexed by (x,y) moves to (g(x),y). This is the
column action, not the row-image product on a single
coordinate vector. The map from the direct sum of B such
spaces onto F_(2k) is equivariant. Both its kernel and its
orthogonal complement are invariant since every action is
orthogonal and invertible. On the complement the polar
isometry intertwines: the positive Gram operator commutes
with all actions and so does its inverse square root on this
space. The norm of the signed average is therefore at most
the norm on a full summand, unchanged by transposition.
Evaluation at identity has norm sqrt(dim F_(2k))<=B by
translation symmetry. This proves both inequalities in
(143.2) without a numerical conditioning assumption on the
redundant tuple columns. All these real maps are proof devices.

For f in F_k, f^2 lies in F_(2k), including conflicting and
overlapping records. Thus the empirical quadratic form is
bounded below by (1-B^2 epsilon)||f||_2^2. The redundant
system has solutions and determines the function uniquely.
Taking f=h gives the stated infinity bound, strictly less
than one, so even repeated list entries have positive weights.
The constant test forces total mass one. The system uses
O_k(poly(N)) rational coefficients of polynomial bit length
and can be solved exactly by minors or reduced elimination.
The uniform reference need not be generable as a group by
the list words; k is fixed and distinct tuples have large
unused complements. No parity obstruction at the claimed scope.

## Consistency, lines 181-232

Blank padding must synchronize positions **before** exposing
gate values. Conditioning on positions of positive probability
is a product restriction on the independent blocks. A free
block gives probability 1/(N)_l of the endpoint event even
after fixing all other blocks. For the conditional graph the
outgoing weights proportional to original weight times
backward probability must be divided by the backward probability
at the current node. Positive-mass states admit this division;
zero states are dropped. Path weights telescope. The claim is
valid also for r=0, l=1 and at block boundaries.

There are at least two unexposed blocks. At a single time
only one can be split. For a later free block the prefix is
unchanged in law; for an earlier one the suffix is unchanged
and the intermediate state is its inverse on P(X). When
both apply, both descriptions are uniform on the tuple.
These are common pushforwards by permutations for **all**
tuples at that fixed time and specification. Thus column
as well as row sums hold, and deleting or reordering records
is consistent. Zero-mass specifications get the zero matrix.
The rowwise actual conditioned law proves both the gate step
and summation over the next specification even when the
chosen free-block description changes. This does not give
a common joint law over several times. Enumerating all
specified positions and values costs poly(N) for the stated
r=O(n/log(n+2)), not for arbitrary polynomial r. The identity
versus NOT argument applies only when the chosen common
gate marginals alone determine the generated experiment.

## Pricing and fixed dictionaries, lines 234-295

The true diagonal probability is k/N+(1-k/N)/(N-k)=(k+1)/N.
The others are equal by symmetry and normalization, giving
exactly the coefficient k/(N-1) of P and absolute charge
2(N-1)/k-1. For a fixed dictionary entry, (Z)_k counts ordered
matches; its expectation is one even for odd entries, by
the design. For fixed k, (ceil(sqrt(N)))_k is asymptotic to
N^(k/2). Union over N^C entries costs O(N^(C-k/2))=o(1).
For random independent dictionaries average first over the
design, then fix one P for that dictionary distribution at
each n. This is not a single P for every possible dictionary.
The signed true sum is at most the maximum agreement because
the absolute weights sum to <=1. With W as in Q142, N/W
beats ceil(sqrt(N)) for large n. The degree bound above
gives the common n^4 source budget eventually for each
fixed C. A target-aware choice **before** keeping the final
paths is not restricted by this result.

## Reproduction

Python 3.14.4, standard library, no randomness:

    python3 -B experiments/20261219-xio-direct/check_tuple_laws.py

[Script](../check_tuple_laws.py) SHA-256
ff7fcc41c44312351552eac72dd25e6d1b01e4e4eba59285aab2b12ff63eae32
reproduced [data](../tuple-laws-results.json) byte for byte:
rank 10 and 23 for the corrected laws; 18,816 one-letter
conditionals, 2,688 projections and 13 distinct required menu
endpoints on 56 ordered pairs. The latter uses whole affine
menu letters and not individual gates. Neither example tests
the asymptotic enumeration cost or a full compiler.
