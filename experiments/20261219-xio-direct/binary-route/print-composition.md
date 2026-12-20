# Narrow partial lists and an odd multiplier

20 December 2026. [Checkpoint](print-composition-checkpoint.md),
[Q103](../one-bit-print.md), [forward table](forward-table.md),
[December B](../plan.md). **Proved transfer, not a complete short
publisher.** The source is unrestricted. Compared with Q103, one can
ask for just **one row** on an arbitrary partial list, with polynomial
modulus independent of I,J and all listed sums within O(1/n^2) turns
of one of two opposite centers. There is one comparison on the whole
row program, at constant gap. Even its off-list behavior may be
arbitrary. There are no printed row-specific filters or exception tables.

The construction uses a special feature of the actual attachment:
we may multiply the whole target by a common odd number. Narrow
promises need not resolve differences of 1/3 turn, for instance.
Rather than deciding between them, multiply by a multiple of 3.
The multiplier below has polynomial **bit length**, but the reader
never pays its value in copies, shifts or candidates.

## 1. Sufficient single-row task

Use the parameters of Q103, except use a=floor(h/2) and replace its
P,b and offset construction. Keep m, k, p, Q, M, D, B and t0=n^2
as there. Let

    d0 = least power of two >= max(32,n^2),
    P  = 16 d0 times the least power of two >= m+1.

The input is one binary row R of length m and a list of polynomially
many in n times J public queries with distinct public indices. A query
consists of m residues y and one offset v, all modulo P. On the list,

    (R y + v)/P mod 1

is within 2/d0 of 1/4 or 3/4. The answer is respectively zero or one.
The output is a common-length L five-state program reading bits of
the public index and/or of the numerical query. Rightmost first,
whole product the fixed cycle on one and identity on zero, on every
tape at listed inputs. No requirement at other inputs. In particular
the index is an original label, not a position after compressing the
list. No oracle input for membership in the list. Use bounded poly(N)
generation and total conventions.

Compare whole programs at one supplied pair R,R' with the identical
list, both in the promise, and |(R-R')y|_P <= m at each listed query.
This implies the same labels. One may also supply the same binary A
with R A = R' A over the integers. As usual the issuer is not given
the other row. Write beta for the actual maximal Boolean gap, allowing
the test both rows and all the public data. It suffices to attain
beta <= 1/4 at every enlarged nonuniform poly(N) size and

    L <= J^(1-c),    any fixed 0<c<1.                             (1)

The scalar length is (I+J)(1+L) 2^o(n), hence a fixed positive saving
under (1). We use only the ordinary Q103 inputs in proving this
implication, not the existence of the short program as a premise.

## 2. A finite arithmetic rule

For brevity put d=d0 locally (not the raw dimension). Define

    H = product of all positive odd integers <= d,
    T = ceil(log2(256 t0 H)),
    e = 1/(64 d^4),       K = 64 d^5,        F = 16 d K.

Thus H is odd, log2 H <= d log2 d = O(n^2 log n), and T,K,F are
polynomial in n. F,P and 2^T divide Q eventually. Use circular
distances on turns. For a grid point g in {0,1/F,...,(F-1)/F}
write a partial sign pattern indexed by 1<=l<=K, 0<=b<d:

    l g + b/d within 1/d of 1/4: 0;
    l g + b/d within 1/d of 3/4: 1;
    otherwise unspecified.                                      (2)

**Separation.** If the patterns of g,g' have no opposite specified
signs at a common index, g-g' is within e of a rational of odd
denominator <=d. Indeed, for x=g-g' no l<=K has l x within 1/(2d)
of 1/2 modulo one: choose b aligning l g' within 1/(2d) of 1/4;
then l g is within 1/d of 3/4 after the same shift.

Two of the d+1 fractional parts of 0,x,...,d x lie in a common one
of d equal half-open intervals. Thus q x = a0 + r with 1<=q<=d,
a0 integral and |r|<=1/d. Cancel common factors of two in q,a0,
dividing r accordingly. Even q would give l=q/2 and the excluded
half turn. For odd q, if |r|>e take s nearest to 1/(2|r|).
Then 1<=s<=64 d^4 and l=s q gives the same exclusion, since
|s |r|-1/2|<=1/(2d). Hence |r|<=e, proving the claim, including
exact odd fractions.

**Composition.** For a turn z take an F-grid rounding w_t within
1/F of 2^t z at each t=0,...,T. Suppose the available Boolean answers
at each scale extend (2) for w_t, with completely arbitrary remaining
entries. Take g_t to be the first grid point whose pattern they extend;
w_t is a candidate. The separation just proved, absorbing the integer
wrap into the rational, gives

    g_t = {2^t z} + a_t + u_t,
    denominator(a_t) odd <= d,        |u_t| <= e+1/F <= 2e.       (3)

No values a_t or u_t are needed by the rule. For t<T take c_t the
nearest rational in [-2,3] of odd denominator <=d^2 to 2g_t-g_(t+1),
using standard grid representatives. The true rational

    floor(2 {2^t z}) + 2 a_t - a_(t+1)

is within 6e and lies in the displayed interval since 2g_t-g_(t+1)
is in (-1,2). Distinct candidates are at least 1/d^4 apart and
12e<1/d^4. Thus it is exactly c_t. Its reduced denominator divides
the lcm of the two denominators in (3), hence divides H, even
though not every integer <=d^2 divides H. Set

    E = Q ((H g_T/2^T + sum_(t<T) (H c_t)/2^(t+1)) mod 1).      (4)

Put v_t = {2^t z} + a_t = g_t - u_t. Then c_t = 2 v_t - v_(t+1),
so the corrections telescope:

    sum_(t<T) c_t/2^(t+1)
      = sum_(t<T) (v_t/2^t - v_(t+1)/2^(t+1))
      = v_0 - v_T/2^T.

Adding g_T/2^T gives z+a_0+u_T/2^T for 0<=z<1. Since H a_0 is
integral, only H u_T/2^T contributes to the circular error.
For integrality, F = 2^10 d^6 and d is a power of two, so
Q/(F 2^T) = 2^(4 ell - 10 - 6 log2 d - T) is an integer eventually:
T + 10 + 6 log2 d = O(n^2 log n) = o(ell). This covers the terminal
grid term, and each H c_t is integral with 2^(t+1) dividing 2^T.
Thus E is an integer and, since 2^T >= 256 t0 H and |u_T| <= 2e < 1,

    |E - Q H z|_Q <= Q/(256 t0).                                (5)

The sign in (4) matters. For a bounded total rule use default g=0
on no match and default correction zero if the chosen rational times
H is nonintegral. Grid matching, distance comparisons and selection
use polynomial-size tables over single grid values or pairs of them,
not tables over all sign strings. For each g take a balanced AND of
its required literals, then pick the first match by parallel prefix
tests. Use the same selection for the precomputed integer corrections
on consecutive pairs. All intermediate bit lengths are polynomial;
parallel summation and dyadic shifts suffice in O(log^2 n) Boolean
depth above the answers. In particular no scan across 2^T occurs.

## 3. Generating the lists and reading them

Use Q103's independent blocks (A,R,Z=R A,x), with R here denoting the
full array. Let round_U take a Q-residue to a residue modulo U by
Q103 Section 2's independent uniform dither of width Q/U. Form

    w_ijt = round_F(2^t (Z x)_ij)/F,
    y_jtl = round_P(l 2^t A x_j),      v_b = P b/d.               (6)

Use one common y_jtl across rows and b. For each i make a single
list of queries (j,t,l,b) with numbers y_jtl,v_b, including just
the indices specified in (2) for w_ijt. Issue one fresh program on
R_i and this list. The identity R_i A=Z_i gives on every tape

    dist( (R_i y_jtl + v_b)/P, l w_ijt + b/d )
       <= m/P + K/F <= 1/(8d).

Thus every included input meets the 2/d promise with the desired
bit. At an unmarked row change matching the integer Z, all lists,
offsets and columns coincide using common tapes; the difference
of the two row sums has only the m coordinate rounding errors in
units of P. This uses fresh rounding at each l,t rather than
multiplying a coarse column by l 2^t.

At an address (i,j) evaluate the row program at **every** (t,l,b)
using the common (6), without list membership. Interpret product
equal to the specified cycle as one and anything else as zero.
This extends (2), so (4) gives an estimate E_ij of H (Z x)_ij.
Neither w nor a list is a separate printed field.

Take the Q103 fields R0,C_s unchanged, writing s for block number.
Use the same interval [Q/4,3Q/4) on

    H (M T_raw - R0 Araw - sum_s Z_s C_s) - sum_s E_s   mod Q.   (7)

After cancellation the signal is H (Q/2) f = (Q/2) f mod Q.
The error on every tape is bounded by

    H (M B^2 + r D p) + Q/256 < Q/4

eventually since log2 H=O(n^2 log n)=o(ell). No simultaneous
accuracy event or concentration hypothesis enters this proof.

## 4. Comparison of all printed fields

Use proof blocks consisting of Z,x,A, the common y, and the I programs;
no separate R. As in Q103, x is used in the final postprocessing only
to form C. The unmarked matching of Z at uniform A costs <1/128 by
[forward table Section 3](forward-table.md). Conditional on a match
fix the supplied pairs and all common data including the filtering
coins, but not the affected issuance coins. All other programs can
be generated identically. Hence there is **one** beta charge for
the entire changed row, not one per scale, query or mask. Generating
everything on a supplied A uses only independent additional draws,
so changing A next costs exactly the same ordinary selector bound
as in Q103. This gives the block bound 1/128+beta+b_sel(m).

At the second comparison, condition on the selector tape and R of
that block but not on x or the rounding tapes. Apply the same S,x
translations of Q103 Section 4. With W as there, changes to Z x
and A x have lifts bounded by m W and W. Coupling every dither in
(6) gives total failure at most

    gamma' = (2^(T+1)-1) (I J F m + m J P K(K+1)/2) W/Q.         (8)

There is no b factor since the columns are shared. All the individual
displacements are below the respective rounding widths eventually;
indeed (8) is <=2^(-ell+O(n^2 log n)) uniformly in h. On success
the complete lists, common numbers and full programs use identical
coins even off the lists. After the translation the other scalar
fields are simulated precisely as in Q103; multiplying their reader
terms by H needs no new field. Thus the signed-mean cost there is
b_raw + 2(I r m B/D + gamma'). The raw comparison uses only total
postprocessing, not correctness of intermediate inputs. The prefix
argument of [forward table Section 5](forward-table.md) now applies
unchanged for beta<=1/4, giving negligible-in-N gap under the stated
ordinary inputs after all I changes and poly(N) fresh calls.

## 5. Physical price and boundary

The row program may choose its input bits locally. At any instruction
position, look up its input label and both permutation choices by i.
For each fixed t,l,b the allowable variables are only poly(n) index
and numerical bits, each a constant or a lookup on j. Select by the
row label in logarithmic depth, then issue the resulting element
using the constant A5 control of [Q10 Section 6](../point-slot.md).
This costs (I+J) poly(n) per letter, not I J. The public columns are
those of (6) **also outside** the private lists.

For arbitrary off-list products V a constant-size wrapper tests
V=pi, the fixed true cycle. For each g!=pi the word V g^(-1) is
identity at g and nonidentity at pi. A bounded product of conjugates
and their inverses sends the latter value to pi by simplicity of A5.
Combine these 59 tests with the usual commutator AND: it returns
identity if either input is identity regardless of its partner,
and pi on two true inputs. Thus the wrapper works on every V.
All copies and inverses cost a constant factor. The polynomially many
invocations and the o(n) depth above them in (4),(7) give the price
claimed in Section 1 by the Q103 whole-product conversion. Generation
and exhaustive checks take poly(N), with the Q103 fixed padding and
finite convention. The issue coins are not resampled on repeated
evaluations.

**Equivalent binary queries.** One can instead use a Hamming predicate
on 2P(m+2) bits, period 2P. Append a final one to the row and append
v to y. For each coordinate place P copies of the pair (R_i,R_i)
in the row string (here i indexes a coordinate); place y_i pairs 00
then P-y_i pairs 01 in the query. The distance is
2 R_i y_i + P-y_i per coordinate. Use 2P extra zero row bits and
that many query bits with weight -sum_i(P-y_i) mod 2P, in fixed order.
The normalized distance modulo the period is exactly the original
turn, with changed distances within 2m period units. All query bits
remain common j lookups. This version still needs the same **one**
partial-list issuance, not an array of individual query releases.

**First open step.** A literal list of listed answers indexed by the
original labels achieves identical publication but costs J poly(n)
per row. Direct short arithmetic on a given row computes the answers;
the complete-program comparison for a short issuer is not proved.
The advance is the explicit multiscale attachment to a polynomial
modulus, narrow-center single-row problem without supplying an online
membership table. It does not settle comparison B.
