# Q119. A deterministic average test and a real projection criterion

20 December 2026. **Author proof, general transfer and restricted
unconditional compiler.** [December B](plan.md), [graph query](
graph-parity.md), [packed questions](binary-route/compact.md).
There are now only poly(N) different questions, not just
polynomially many bits describing a question. The compiler
can actually search the complete question space. In particular
one can test a bank of candidate procedures on the given
permutation, use whichever works best on each question, and
give an identical word on every equivalent spelling passing
the test. The unresolved issue is universal coverage.

## 1. Finite distribution

Use Q118's positive n-wire NOT/CNOT/Toffoli words (distinct
wires, rightmost acts first), N=2^n, any fixed polynomial
source bound s, and its k,H,L,r,b,m,z,alpha and rho=(n+1)^(-c).
Replace the distribution separately at each position as follows.

* Choose a uniform binary Toeplitz k by z matrix with full row
  rank as the first k rows of phi, and complete deterministically
  to a linear bijection. Thus only k+z-1 random bits before
  conditioning. For each nonzero input difference its image
  before conditioning is uniform: reveal diagonals in order,
  using the first nonzero input coordinate to supply a new
  independent bit at each successive row. The same holds for
  the transpose. The union bound on nonzero left vectors gives
  failure <2^(-r). The second moment in (116.2) before conditioning
  is at most the sum of squared address weights. Condition this
  **nonnegative** moment on success. Thus the expected discrepancy
  at Q118's cap is <=sqrt(2^floor(alpha n/16)/(2^r-1)), still
  <=rho/8 eventually.
* Split the R=r+4n binary labels into p blocks of g=ceil(log2(n+2))
  bits, allowing a shorter last block. For a block of length j,
  assign distinct field codes to its 3^j patterns of zero, one,
  and wildcard. For each actual j-bit string v define E_v(X) by
  univariate interpolation, value 1 at the codes of patterns
  matching v, zero at the other codes, degree <3^j. Use the same
  alphabet and order for all records. Write

      D0 = 1 + p 3^g,    q = least power of two >=2^22(D0+1)rho^(-4).

  This is polynomial in n. Work over K=GF(q) as in Q118. Use
  a single uniform field element Z_j per block and one more
  Z_0, all independent. The polynomial for row u becomes

      F_u(Z) = Z_0 sum_(records in row u) product_(j=1)^p E_(v_j)(Z_j),

  where v_j are that record's block strings. The target bit is
  lambda0(F_u(Z)) for the same fixed nonzero binary form. Total
  degree is <=D0. The number of bits for Z is (p+1)log2 q=O_c(n).
  Together with the chart there are only 2^O_c(n) possibilities.
  Each required conjunction in Q118 corresponds to one target
  point I per slot: set I_0=1 and use the pattern codes for the
  other entries. This works also when a block crosses a label
  boundary.

Run the Q118 proof with this degree and these points. To realize
all nonzero forms scale only the zeroth field coordinate by the
desired scalar. Each transformed query is a permutation of this
question space over a fixed chart. The target identities, line
normalization, simple-root decoding, discrepancy, slot-first
multiplexing, correction and assembly go through unchanged.
The Q118 random comparison proof works with these random questions
when responses are not table-only: within a position take the chart
directly from the challenge and recover the anchor by inverting
the transformations. Conditioning the chart can use capped
rejection with negligible exhaustion. The position law can still
be uniform for comparison.

## 2. Deterministic criterion

Suppose instead the candidate production is deterministic from
the known table with fixed ties and poly(N,s) work. Allow a bank
of poly(N) candidates for each individual question, not necessarily
the same bank. Use the best by absolute score including its
polarity. We may include constant actions to avoid blank randomness.
It suffices for the average over the enumerated questions at each
position to be >=rho. This condition is directly verifiable.

In the proof of Q118 take one **common** translation of the unused
input bits in all respondent evaluations of a trial (none needed
for procedures reading only u). Every fixed address still sees a
uniform suffix. Conditional on the direction and this translation,
the responses for one slot reindexed by actual points and forms
are fixed regardless of anchor location: the candidates were
determined solely by their individual questions. Do not select
them by their scores against a trial reference or a training
distribution. A single shared independent fair abstention bit
in the proof suffices. So the averaging proof of a good weak vote
still holds, with only O_c(n) random bits. Enumerate the chart,
anchor, translation and abstention bit and take the first adequate
vote in every round. No random coins or probability of fallback
are now necessary on passing tables. Every valid chart has equal
multiplicity. All actual tests, including rational comparisons and
the weight update, take poly(N,s) time. As in Q118 one may use
explicit procedures returning conditional triples, rather than a
word output bit. They must work at all required substitutions.
Specialization with b or more local wires suffices here.

This gives exact identical words of eventual common length
2^floor((1-alpha/10^6)n) on passing tables. Use Q109's finite
conventions, canonical choices through s at startup and verification
for all inputs. Outside the claimed class the original can be
padded. No general guarantee of success is implied.

## 3. One bank with a proof of coverage

Here is a purely semantic sufficient test for the *existence*
of the candidates. It permits dense entrywise errors with no
supplied locations and does not ask for low rank of the whole
graph. Fix rational 0<theta<=1/8, integer C>=1, set

    alpha=theta,   tau=(n+1)^(-C),   c=2C+1.

The field and questions in Section 1 use this c. For each
question form the H-entry sign table S(u)=(-1)^target.
Arrange it as a matrix with a=2^floor(k/2) rows and H/a columns.
We may try poly(N) bijective layouts, for example invertible
affine changes of u drawn from a fixed enumerable bank. For
this proof take layouts with poly(n) whole-product bit prices
including substitutions, and with both directions computable
in polynomial work.

At each position suppose at least a fraction tau of the questions
admit one tried layout in which **some real orthogonal projection**
Pi of rank at most r0=floor(H^(1/2-2 theta)) satisfies

    ||Pi S||_F^2 >= tau H.                                       (119.1)

The subspace, layout and subset of questions are unknown. This is
a promise on energy, not exact rank or entrywise recovery. It also
applies after transposing the matrix by interchanging the sides.

**Find enough directions by rational arithmetic.** Start with
no selected columns and P0=0. At an iteration let P0 project
orthogonally onto the selected original columns. If the captured
energy is below tau H/4, set Y=(I-P0) S. Then

    ||Pi Y||_F >= ||Pi S||_F - ||Pi P0 S||_F >= sqrt(tau H)/2.

Cauchy-Schwarz for matrix entries gives

    ||Y Y^T||_F^2 >= ||Pi Y||_F^4 / r0 >= tau^2 H^2/(16 r0),

since ||Pi||_F^2<=r0 and trace(Pi Y Y^T)=||Pi Y||_F^2.
For each nonzero residual column y, the gain from adding its
original column is ||Y^T y||^2/||y||^2. The weighted average
with weights ||y||^2 is ||Y Y^T||_F^2/||Y||_F^2, so the best
column gains >=tau^2 H/(16r0). Select the first best. Within
ceil(4r0/tau) selections we reach the claimed tau H/4. Use this
cap even when (119.1) need not hold. Exact projections and gains
use rational arithmetic on independent submatrices of S, with
polynomial bit length by integer minor bounds. The procedure does
not need to compute real eigenvectors or even decide (119.1).

**Round and take a threshold.** Put T=P0 S. Then

    <S,T>=||T||_F^2 >= tau H/4,   ||T||_F^2 <= H.

Write T as a sum of f<=ceil(4r0/tau) outer products of orthonormal
directions and their scalar products with S. Entries of either
factor have magnitude <=sqrt(H). Each can be rounded to absolute
error <=2^(-4n) in polynomial time: the residual direction is
rational before normalization, and normalized coordinates and
scalar products are a rational divided by the square root of
a positive rational, so comparisons to dyadic numbers reduce
to sign and squaring. Use denominator 2^(4n). The resulting
matrix T' differs entrywise by <=f(2sqrt(H)+1)2^(-4n)=o(tau).
No large rational coefficients are printed.

Clip T to [-1,1]. For any real t the discarded magnitude
max(0,|t|-1) is <=t^2/4 by (|t|-2)^2>=0. Hence at most a
quarter of the captured correlation sum is lost, since that
sum was exactly ||T||_F^2. Clipping is 1-Lipschitz. Thus
<S,clip(T')> >= tau H/8 eventually. Threshold T' at a uniform
real point of [-1,1], outputting sign +1 above the threshold.
Its expected correlation with S is >=tau/8.
Enumerate distinct clipped entries and endpoint intervals,
trying midpoints; no continuous sampling is needed. Retain the
best threshold and layout. Its sign is obtainable by comparing
the untruncated sum of integer products with an O(n)-bit integer
threshold, because the denominator is common. Thus the average
absolute correlation at a position is at least tau^2/8>=rho
eventually.

## 4. Literal cost of an exponentially long threshold sum

One must not apply a generic Boolean majority formula with
polynomial overhead in f. We give the linear dependence here.
The integer products have magnitude at most 2^(10n) eventually,
so the whole signed sum has magnitude <2^(12n). Use all maximal
prime powers <=40n, one per prime. They are pairwise coprime
and their product M=lcm(1,...,40n) exceeds 2^(16n) eventually.
Indeed each binomial coefficient of order 40n divides that
lcm: in the prime valuation sum over powers each floor difference
is zero or one. The largest coefficient is >=2^(40n)/(40n+1).
Also log M=O(n log n) by the factorial bound.

For each modulus m0 do the following on local labels. For each
outer product index and each pair of possible residues of the
two factors, test those two table values at the row and column.
Each test uses a scan of at most 2^ceil(k/2) entries with
poly(n) overhead by XOR of mutually exclusive equality predicates.
A true pair advances an m0-cycle by its product modulo m0.
If the advance is an odd permutation (even modulus, odd
displacement), pair it with a swap on two fixed spare labels.
There are polynomially many residues and such controlled
permutations decompose into polynomially many triples. The
composite U translates by the desired residue, independently
of initial register state. To test a given displacement j
commute U(0 a b)U^(-1) with (j c d) for four distinct further
unused labels. Only the desired displacement gives a common
point and hence a prescribed triple. This is the cyclic reader
of Q106 Section 4 with the spare swap added, so even moduli
are harmless. All labels fit on b local wires eventually since
the moduli are O(n). Repeating for all residues still costs
only a polynomial factor in n.

Recover the integer using these residues. Sum their products
with the fixed Chinese remainder coefficients
(M/m0) ((M/m0)^(-1) mod m0), taking least nonnegative inverses.
The result is a nonnegative integer bounded by poly(n) M.
Try the polynomially many multiples of M to subtract until the
unique representative in (-M/2,M/2] is found. Binary additions,
fixed products and comparisons have polylogarithmic depth by
balanced trees. The signed threshold is then exact. Above the
residue tests this costs 2^o(n) actual copies. Consequently
the entire bit price is at most

    2^o(n) f 2^ceil(k/2) <= H^(1-2 theta+o(1)) <= L

eventually, with all prescribed affine substitutions, slot
gates and layout tests accounted for. The local commutator
actions are computed anew per predicate and restore all other
labels; no abstract clean work register was used.

**Scope.** The criterion gives a deterministic unconditional
same-wire compiler on the stated tables. It needs no public
setup, no sampler-specific hypothesis, and no claimed general
energy bound. A more direct or unrelated candidate can be
included in the search under the literal price budget.
What remains is to construct a bank with the required *average*
coverage for every short input, or another sufficient uniform
predictor outside this test.
