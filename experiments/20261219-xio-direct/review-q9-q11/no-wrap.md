# One ordinary majority, using the public half-period

20 December 2026. **Proved, restricted; keep as a partial issuer.**
[December B](../plan.md), [Q29](../shift-bit.md), [Q30](../sparse-shifts.md).
This is a deterministic table construction. No new primitive or comparison
assumption. It does **not** establish the carry condition below for the
general compiler.

The useful side information in Q29 is not only the public bit that will
be XORed back. The public reading modulo a half turn gives a separating
threshold with **constant** slack, even when the margin from a fixed cut
is exponentially small. This permits an approximate, row-dependent
description of the whole turns with sparse exceptions. The algorithm
needs neither the description nor the exceptional set as input.

## 1. Sufficient condition and exact reduction

Use the Q29 notation and public formats. In units of one turn write

    z_ij = sum_u X_iu Y_ju / p,         k_ij = floor(z_ij),
    B_ij = T_p(sum_u X_iu Y_ju),        sigma_ij = 2 B_ij - 1,
    t_ij = ((U_i(j)+s_j) mod Delta)/q + 1/4 .

Here z is an **ordinary** sum of the individually rounded terms. Its
definition includes the shift. Use the same t with the effective shift
of Q30 (in q units) if using its bucket scheme. All t's are computable
from the public reading data. On the ordinary Q29 inputs, and likewise
on the admissible programmed row,

    | z_ij - k_ij - B_ij/2 - (t_ij-1/4) | < 1/32                 (1)

eventually. Indeed the distance modulo 1/2 is at most
(r g + E0 + H)/q, and the shifted public reading has greater distance
than this from the endpoints of its half-turn interval by (29.4).
Thus the residues modulo 1/2 differ by that amount as ordinary numbers.
For Q30 use its final margin >t grid units with t>r+2, and include
the exact integer correction. No equality of the two integer k's is
asserted.

Fix a public dictionary of functions D_l(i,j) in [-1,1], polynomial
in N in count, with uniformly bounded poly(N) evaluation. Require
that a specified atom can be read cheaply as detailed below. Suppose
on the **honest** inputs there exist real coefficients c_il with

    sum_l |c_il| <= K0,
    | k_ij - sum_l c_il D_l(i,j) | <= 1/8                        (2)

outside b_i cells of row i. Coefficients and supports can vary freely
between rows; exceptional sets are arbitrary. K0 is publicly bounded.
This is an extra structural regime, not an assertion about any
cryptographic source. For example arbitrary integer step profiles with
small total variation along a public column ordering fit by taking
the constant and all suffix indicators, with norm bounded by the
absolute initial value plus the variation. The step locations need
not be public, shared, or chosen in advance. A sum of profiles in
different public orderings works as well. Another example is a sum
of signed subcube indicators with bounded sum of absolute weights:
all 3^b subcubes can be in the dictionary.

Take an integer K >= r+K0+3. Use as public features D_l, t and the
r individual column numbers Y_ju/p. Then for each i a linear
combination of norm (sum of absolute coefficients) <= K has value

    z_ij - sum_l c_il D_l(i,j) - t_ij .

Multiplying by sigma gives >= 1/4 - 1/32 - 1/8 = 3/32 off the
exceptions. For Q30 use just r original numbers and a single feature
8 c_ij/p for the public bucket correction, **not** all the unary
coordinates. Here c_ij denotes Q30's hit count. Its feature is in
[0,1]. Keep the unexpanded presentation available to the generator.

For each feature F use binary atoms of value +1 if
u <= floor(64 K (1+F)), and -1 otherwise, for u=1,...,128 K,
as well as their negatives and both constants. Their uniform average
over u differs from F by at most 1/(64 K). Consequently each row
has a convex combination of atoms with signed margin >=
nu=1/(16 K) on the good cells: normalize the linear combination by
K, use opposite signs for negative coefficients, and spend unused
weight equally on the two constants. This argument only proves
existence. All actual atom evaluations use public data and ordinary
comparisons, with polynomial bit precision for the dyadic features
here (use exact rational comparisons for other dictionaries).

## 2. Canonical short ordinary threshold

The following algorithm uses only the supplied answer table B and
the public features. In particular it never uses the c's, k's,
private row spelling, or an earlier set of selected atoms. It is
also a direct issuer for any labeled ordinary Hamming threshold with
a public binary dictionary and an analogous normalized margin.

In each row try s=1,2,4,...,J. For each s use T the first odd integer
>=64 (b+1)/nu^2 rounds, b=log2 J. Start with uniform weights p_j.
Each round choose a public atom A maximizing sum_j p_j h_j, where
h_j=sigma_ij A(i,j); resolve ties by first index. Put lambda=nu/4,

    q_j = p_j (1-lambda h_j),
    p'_j = min(1/s, C q_j),          sum_j p'_j = 1 .

Use the new weights in the next round. The rescaling is obtained by
sorting and saturating the largest entries until the rest rescale
proportionally; for s=J simply keep uniform weights. Everything is
rational. With a common denominator for the p_j, multiply numerators
by the two integer factors 64 K +/- 1. If a entries saturate, use
denominator s times the sum of the remaining new numerators, with
the latter multiplied by s-a in the numerator. Thus bit lengths grow
by O(log(J K)) per round. Keep the T-atom majority with fewest
disagreements, first s on ties.

**Proof.** When s >= 4 b_i/nu the mass of bad cells is <=nu/4,
so some atom has weighted signed average >=nu/2 each round, by
the convex combination. For any distribution v bounded by 1/s,
the relative entropy D(v||p') is at most D(v||q/sum q).
Indeed, log(p'_j/(q_j/sum q)) is constant on unsaturated entries
and no larger on saturated entries, where v_j <= p'_j. Its average
under v is therefore at least its average under p', which is
nonnegative. Using natural logs and -log(1-x)<=x+x^2 for |x|<=1/2,

    D(v||p') - D(v||p)
       <= lambda sum_j v_j h_j + lambda^2 - lambda nu/2 .

If >=s cells are wrong at the end, take v uniform on s of them.
Summed over rounds its signed payoff is nonpositive, contradicting
nonnegativity since the initial entropy is <=log J and
T (lambda nu/2 - lambda^2)>log J. Thus there are <s mistakes.
For b_i=0 take s=1. Otherwise round 4 b_i/nu up to a power of two;
if this exceeds J use the trivial bound J. The chosen majority has
at most 8 b_i/nu mistakes in every case.

This is a **single unwrapped threshold** of the T chosen bits at
each address: equivalently Hamming distance from the all-ones string
at most (T-1)/2. The atom indices are selected by row. It is not a
claim that the two original row vectors have matching unwrapped
thresholds. For b_i=0 there is no repair layer. Otherwise XOR back
the sorted list of actual disagreements with B. All choices,
including corrections, are identical on exactly equal B with the
same public data. In particular equality is for the **whole list**,
not just its average vote. Guessing a random level of the original
unwrapped sum would not have this property.

## 3. Price, use, and limit

For specificity take K=poly(n), sum_i b_i <=2^((1-delta)h) for
fixed delta>0. Reading an atom given its O(poly(n))-bit index must
cost 2^o(n) five-state operations above the address bits, index bits
and public-data lookups of price <=2^(alpha h+o(n)), alpha<1.
The examples above satisfy this with natural binary column order
or a public order table; for a selectable family of orders one must
check the price separately. Subcubes use their ternary strings, not
a dense table of their truth values. The t feature has Q29's public
reader cost; for Q30 include its bucket lookups. Individual Y terms
use a polynomial-size multiplexer and column lookups.

For each of T positions look up the chosen atom index by row,
cost poly(n) I per index bit by concatenated disjoint equality tests.
Read the atom, then use carry-save and parallel final carries for
the majority at O(log n) additional depth. Under the Q29 rightmost-
first five-state whole-product rule this costs
2^(max(alpha,1/2)h+o(n)). Sorted point repairs use disjoint tests
at price poly(n) per point and one final XOR. Thus take any fixed
saving below min(1-alpha,1/2,delta); alpha=1/2 for Q29 and 3/4
for Q30 with the simple dictionary examples. All scans, atom
searches, weight arithmetic, and verification are bounded poly(N).
For small n use the direct convention of Q29.

Totalize on overflow by a fixed dummy based **only** on the
canonical construction and its size. Compute B directly on the
supplied operands before this construction, even on arbitrary
intermediate data. At Q29 Section 4 step 2 the table and features
agree exactly, so beta=0 with this rule. At steps 3-4 evaluate
using the then-current data, with no old atom indices retained.
The dictionary and features there must be computable from that
context; no access to the discarded row representation is allowed.
Only honest endpoint overflow needs a probability charge, as in
(29.7), followed by the usual whole-product verification and taped
fallback. If (2) holds with the stated budgets on every honest tape,
there is no such overflow eventually. The other Q29 comparison terms
are unchanged. No external comparison is proved or evaluated here.

**Unresolved.** The extra content of (2) is approximation substantially
better than a quarter turn on almost all cells using a cheap dictionary
of bounded coefficient cost. Merely subtracting t from z gives
an error near +/-1/4, which does not supply the margin. A dictionary
of individual points always exists but can cost order J in norm,
invalidating the price. I do not have (2) for unrestricted Q29,
or a general construction of the weak modular issuer.
