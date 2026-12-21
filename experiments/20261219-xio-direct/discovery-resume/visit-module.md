# A common public space of weights, with private triangular lifts

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](visit-module-checkpoint.md), [Q179](
../private-spans.md), [Q178](../span-noise.md),
[path credits](path-credits.md).
**Unconditional forward identity and bounded column
generation. The all-input matching bound is open.**
The private generators below use only the selected
side. In particular there is no use of the other
description in their construction.

## 1. Visit coordinates and public lowering operators

Keep the [December B](../plan.md) scope and all Q179
parameters: N=2^n, any fixed polynomial bound on
positive n-wire distinct-wire NCT words, rightmost
first; for this scalar n/4<=h<=n-3, M=2^h and
the fixed AND/NOT occurrence tree of depth d1
with d1 log n=o(n). Use the genuine ordered track
arrays and uniform dummies exactly as in Q178.

Number the occurrences in left-to-right leaf order.
The basic positions v are the **encrypted** leaves.
Use the same numbering on both tracks. Let rho_jv(z)
be the genuine Boolean visit to v on side j. As in
(P1)-(P2), if a=(i,b) indexes the encrypted input
bit i and one coordinate b of its initial error
row, there are public integer rows r_ja(z) with

    r_ja,v(z) = [v uses i] (q_jv(z))_b,
    g_j = sum_a e_ja F_j(r_ja),
    F_j(w)(z) = sum_v rho_jv(z) w_v(z).                        (V1)

The e_ja are the actual scalar initial errors,
constant over the address. Repeated occurrences
are kept in one row. On dummies compute only the
public expressions. Do not assign them genuine
visits or errors.

For each v construct this **fixed additional formula**
for its visit. List all left siblings of right turns
on the root-to-v path, in that order. Starting at
the true constant, AND the subtrees into the running
product, with the old product on the **left**:

    R_0=1,   R_i=R_(i-1) AND sibling_i.

Use the original subtree syntax and existing track
inputs. Its true final bit is rho_jv. Its depth
is <=2 d1+1. Evaluate on both public tracks, using
the original fixed encrypted operations. Let y_jv
be the **first column of the first gadget block**
of its result, not the high column used for
issuing the final answer. For the genuine key k_j,

    k_j y_jv = rho_jv + eta_jv   mod q,
    |eta_jv| <= B(m0+1)^(2 d1+1) <= 2^(2 n^2)                 (V2)

eventually. The signal is exactly one times the bit.

**Triangular identity.** There are public integers
C_ja(u,v;z), zero unless u<v, such that

    eta_jv(z)= sum_a e_ja sum_(u<v) rho_ju(z) C_ja(u,v;z).     (V3)

Indeed the listed subtrees are disjoint, and the
encrypted leaves inside them occur strictly before v.
For a leaf u of sibling i, its visit in this auxiliary
formula requires truth of siblings 1 through i-1 and
the ordinary internal left conditions of u within
sibling i. Those are **precisely** the original
conditions for visiting u. Later siblings impose
no condition since the running product is on the
left. This last assertion would not follow from
arbitrary rebalancing of the ANDs. Apply (P1) with
the low selected column in the auxiliary formula;
use its sign and public matrix products, and set
the coefficient to zero for a different input
index. This proves (V3) for the actual integer
lift. The signs in this computation belong to
the auxiliary formula, not necessarily those
of the root. Empty sibling lists introduce no
errors.

Write T_ja w for pointwise multiplication of
the column of weights w by this matrix C_ja:

    (T_ja w)_u(z)=sum_(v>u) C_ja(u,v;z) w_v(z).

Here a row of weights across occurrences is
stacked as a column for the operator. All T_ja
are strictly upper triangular in the **same**
occurrence order at every address. The integer
entries have log height O(1+d1 log m0). Each
bit has fan-in-two depth o(n) as in Q178, using
ordered products of public binary matrices.

## 2. Exact private space without a list of noise coordinates

Let W be a public real linear space of weight arrays
on addresses and occurrences, containing all r_ja
and invariant under every T_ja, on **both** public
positions. Use a basis of small integer arrays
w, with cheap bits; Section 3 gives one algorithm.
Keep Q178's public answer digits. For each basis
member w and track j add as binary columns to Y
the canonical digits of the following public vector
at z:

    Y_jw(z) = sum_v w_v(z) y_jv(z)  mod q.                     (V4)

This is just one vector of d0+1 residues per
member per track. Do **not** release the visit
predicates, the key, or any of the following
integer generators.

On the active position j use, for each such w,

    G_j(w)=sum_v w_v (rho_jv+eta_jv).                          (V5)

Its Q179 witness puts the corresponding powers
of two times k_j on the digits of (V4). This
follows from (V2) and is an exact congruence;
it needs no inversion. The actual lift in (V5)
is computed from the selected description and
its own genuine coins. For the signed unit
weights below its height is at most
2^d1 (1+2^(2 n^2)), eventually <2^(3 n^2).
The default (179.8) of Q179 Section 4 is permitted as well.

For this fixed selected side, with U=col_R(Y),
the **exact resulting space** is

    V_j = U + F_j(W).                                          (V6)

In fact, by (V3), G_j(w)=F_j((I+T_j)w) with
T_j=sum_a e_ja T_ja. Since T_j preserves W and
is nilpotent of index at most the number of
occurrences, I+T_j maps W onto W. Its finite
inverse is used only in this proof; no rational
coefficient of the inverse has to be represented
by a short modular witness. The list (V5) on
the basis therefore spans exactly F_j(W).
Adding 2g_j does not enlarge this space by (V1).
The empty encrypted list is handled with W=0.

This removes a possible circularity in trying
to add the true prefix indicators: their low
gadget columns contain errors of auxiliary
evaluations that would also have to match.
Here all such terms stay in the space already
being generated. In particular (V6) does not
rely on the two error arrays being equal, on
extracting them from public data, or on a common
integer basis.

It now suffices in the two-genuine experiment
to have

    U + F_0(W) = U + F_1(W).                                   (V7)

Unlike the track-by-track version of (178.7),
no membership of either visit image in U is
required. The **maps** F_j may also be different.
For example it suffices to have linear changes
of weights W->W in both directions intertwining
F_0,F_1 modulo U. They need only exist in the
proof. A discrepancy in one direction with no
reverse inclusion is not sufficient.

## 3. Generating actual small representatives

The following version avoids both unbounded
integer products and printing a row-reduced
basis of arbitrary real functions.

Split every r_ja into signed bit planes: keep
positive and negative bits separately, retaining
the sign as a constant coefficient. Likewise
split the matrices C_ja into signed bit planes,
and then by positive offset v-u. Each resulting
matrix is a masked shift: at u its application
reads at most one coordinate v=u+offset and
multiplies it by a public bit. Here and below a
zero position gives zero. The original seed
and matrix are linear combinations of the split
pieces with constant integer coefficients.

Generate W from the split seeds under **all**
split operators, processing each independent
new array once. For an independence check use
the flattened M by number-of-occurrences table
as a vector. Keep independent *candidates*
themselves, not the corresponding elimination
rows. By linearity this process gives the least
invariant space for these split choices, possibly
larger than required by Section 2. It works in
bounded poly(N) time: there are at most M times
the number of occurrences independent vectors,
and polynomially many operators. All candidate
tables are binary. Minors bound the elimination
cost. One can stop as soon as the printing cap
is exceeded.

An expression for a retained entry is a product
of at most 2^d1 public bits. Its sequence of
indices is fixed by the offsets before looking
at z. The circuit uses a balanced AND of depth
O(d1+1) on the o(n)-depth tests, **not** a
sequential multiplication of 2^d1 matrices.
The sum in (V4) has only 2^d1 terms with
polynomially many bits. Parallel triples and
final carries add O(d1+log n) depth. Hence the
total bit cost of (V4) is 2^o(n), including
computation of y_jv. One optional optimization
is to use an arbitrary fixed partition into
matrices with at most one prescribed input
index per output row instead of offsets. The
same argument works if the routing of those
indices is independent of z and strictly
increases them.

Let m0=(d0+1)ell as in Q178. With no other
optional columns require exactly

    2 m0 (1+dim W) <= 2^floor(h/8).                            (V8)

Charge any other public bank separately. This
retains the Q178 literal bound including the
summand count. Use deterministic padding and a
public fallback to the original digits and
(179.8) if an attempted closure exceeds the
cap. No hypothesis about closure on a dummy
is needed for utility. A fixed portfolio of
different split rules can be tried; select a
fitting one by a public rule, not by (V7).
With Q179's H,X,zeta and comparison hypotheses,
in (179.10) it suffices to charge the probability
that there was no fitted bank or that the
selected bank failed (V7). This is an upper
bound on the needed exceptional probability,
not an estimate that it is small.

## 4. Many expressions of the same bit

There is a literal interpretation as equal-function
differences, even for one aggregate weight row across
many occurrences. Denote the evaluated flag matrix
in (V2) by A_jv, the first gadget block's high
column index by l, and the original full evaluated
matrix by C_j. For a binary row w form the public
matrix

    C'_jw = C_j + sum_v A_jv Bits(w_v E_(1,l))  mod q.         (V9)

The auxiliary matrix w_v E_(1,l) is an encoding
of zero with a known error only in column l:
the first key coordinate is one. Its canonical
binary matrix has just the optional entry in the
**low** position of the first gadget block at
column l. Hence (V9) merely adds (V4) to that
column. Each product is the usual encrypted AND
with a zero bit. The addition is a linear addition
of zero signals; no rule for adding two nonzero
Boolean bits is being assumed. The true answer is
the same, and the exact difference of its high
column errors is G_j(w). These are deterministic
public expressions from the original arrays, not
new random encryptions with a specified input error
law. One can keep (V4) only. If instead including
the digits of both high columns, subtract the two
coefficient witnesses; use the actual U of that
choice.

**A portfolio.** Include any ordered list of
2^o(n) fixed formula rewrites of the original
evaluator computing the same f, with common
depth bound d'=o(n/log n); individual AND swaps
are an example. Use the same encrypted bits
throughout a position. Take disjoint copies of
their occurrence orders, plus after each copy
a formal exit position with visit equal to f.
Its flag formula is the entire expression itself.
Its low error satisfies (V3) by (P2) with the
low selected column; all its terms are earlier
within that copy. Thus the same strictly triangular
argument applies with block diagonal operators,
and with the same e_ja across copies.

Use the output seeds of the first expression as
before. Optionally add the **difference** of the
high error rows r_ja for any two expressions in
that position, with their entries placed in their
respective coordinate blocks and opposite signs.
Their image after summing with coefficients e_ja
is the difference of the two genuine errors.
No new key or public reading of either error is
required. Even when using the split generation
rule one may keep an aggregate signed seed together
by splitting magnitudes into bit planes and retaining
the sign at each coordinate. Subsequent masked shifts
preserve {-1,0,1} entries, still computed by one
chain of public indices plus a sign. For (V9)
subtract the terms of negative weight instead of
forming Bits of a negative unit. The height bound
with 2^o(n) positions and the literal exponents
are unchanged.

For any public Boolean functions p of the same
bit cost one may seed a row supported solely on
an exit with value p. Then the common space

    U + span_R { p f : those seeds p }

is contained in **both** V_j on equivalent
descriptions, despite f not being used in public
column generation. All new lower rows from
closure must still be counted and matched. More
generally a useful certificate for (V7) is
that every weight basis member w has a partner
v in W with

    F_1(w) - F_0(v) in U + span_R { p f },                     (V10)

and conversely. This permits matching one linear
combination of visit predicates to another across
different expressions, not necessarily matching
the same occurrence or the same error. One
example of the algebra is a pair of rows whose
visits partition a common exit event: the second
visit can be replaced by f minus the first, with
the same weight p provided the corresponding
exit row is included. This alone does not match
the rest of a portfolio.

## 5. Charge only the observed public rank

There is a useful exact relaxation of (V8).
Complete the polynomial closure, still using
bounded-bit evaluable representatives. Form the
entire proposed binary digit matrix Y_full, including
the original two tracks. It can have more columns
than allowed on the output; all are computed in
generation. Put r=rank_Q(Y_full). It suffices that

    r <= 2^floor(h/8).                                          (V11)

Here it matters that q is a power of two. There
is a subset of r of these actual columns spanning
the whole real image and **also** allowing every
old modular coefficient identity to be written in
the new columns.

Choose any independent rows, and any r columns
giving a nonsingular integer minor A there.
For each other column y compute the interpolation
coefficients x=A^(-1)y_restricted. They hold on
the entire table since restriction is injective
on the image. If a reduced denominator of x_i is
even, replace column i by y. The determinant
is multiplied by x_i. Its exponent of two
strictly decreases, remains nonnegative and
starts at most log2(r!) for binary data. Repeat
with fixed public ties. All interpolations at
termination have **odd** denominators. Clearing
each odd denominator and reducing modulo q proves
the modular identities by inverting that odd
integer. The powers used in the witnesses are
therefore transformed by a public linear map.
At rank zero keep a zero column if required.
All solves and entry sizes are polynomial by
the same minor bounds as Q178.

Use the selected bits themselves and pad with
zeros; do not print their interpolation formulas.
This keeps U exactly and each prescribed lift
with its same small integer representative. Apply
Q179 to this *new* public layout from the start,
not by projecting a previously sampled coefficient
law. The visible programs still have the indicated
bit cost. The number of private columns can exceed
the printed width. When deciding among layouts,
measure (V11) on public data only.

## 6. Start the private closure at the unpaid boundary only

There is a different application of Q179 **Sections
1-3**, going back to (179.2) before the decision
to include (179.8). It directly combines the public
continuation construction with the private module.
Use the public bank of [path credits](path-credits.md)
Section 2, its integer k and any one public policy
per track. The original high columns for reading
the answer are still present. The following
construction need **not** seed W with the r_ja.

Fix an encrypted occurrence v using description bit
i. Write a_v(b) for the successor selected by b
and d_v for the policy successor. Use the channel
payoffs of path credits Section 5, with a separate
channel for each repeated-input error coordinate
and each output bank function at either exit. For
track j, channel c and a specified intervention J
of size <=k, let H_jcJ(u) be the total channel
payoff along the **public** run from u with those
overrides. Add to the seeds of W the rows

    w_v = [v uses i] ( H_jcJ(a_v(b)) - H_jcJ(d_v) )            (V12)

indexed by i, b in {0,1}, j, c and J, with the
display giving every entry v. These are functions
of z, including the possibly address-dependent
d_v. Use both choices of b and every assignment
of the intervened bits. Height and circuit bounds
for their signed planes follow from (P8)'s payoff
bound: there are at most L terms per run and the
coordinate bits have depth o(n). The number of
seeds is polynomial in N. Use the same closure,
printing and measurement of (V11), including the
public path-credit columns in Y_full. In (V5) use
only the basis of **this** W. In this variant
**omit** the private generators 2g_j unless their
membership in the intended space is separately
proved. Equations (V2)-(V6) still apply: the
only use of the original r_ja was to include
the extra high-column generators.

For any one common pair of exit bank combinations
T_0,T_1, in the proof of (P5)-(P6), the whole
boundary D_j belongs to F_j(W). Indeed decompose
the kth coefficient by (P4). Each override set
uses the genuine constants at its specified
occurrences; these are among the public choices.
The same expansion works for **all** downstream
starts. At a visited encrypted leaf the successor
is a_v(b) for the actual constant of its bit i,
so (V12) summed with those choices and the
payoff coefficients gives exactly D_j after
applying F_j. At a public leaf the defect is
zero. This argument uses no claim that any
individual true visit belongs to U.

In particular

    g_j + T_(f_j) = U_start,j + D_j in U + F_j(W).             (V13)

Here U_start,j is the truncated value from (P5),
in the public column space. One sharper option
is to **prescribe the exit charges first** and
to omit individual channels in (V12) whenever
their combined contribution is already represented
in the chosen space. Precisely, for *any* public
invariant W and with (V5) alone, it suffices to
prove

    U + F_0(W) = U + F_1(W) = V,
    D_1 - D_0 in V.                                            (V14)

This follows immediately from (P6) and (179.2).
For this option one may seed an arbitrary portion
of (V12), use (P7) for changes of policy, and
require cancellation of the omitted increments
between the two actual paths. The two-genuine
proof is allowed to choose the common T's
afterwards. None of these choices is needed to
construct a private lift or decide the public
layout. The price of this variant is the
probability of a failed public size cap or of
failure of the **joint** requirements (V14), in
place of p_space in (179.10). No claim that
matching the spaces alone implies the second
condition for an arbitrary subset of seeds.

For clarity, with **all** (V12) included, zero
terminal charges are also covered, so in that
case g_j already belongs and (179.8) is harmless.
The genuine difference-only option arises when
using a smaller bank. Adding 2g_j blindly could
then destroy equality of the enlarged spaces.

### Affine portfolios

For any public list of a polynomial number of
evaluations per position with identical semantic
bit f, include their high digits at the actual
price. On each side take one base coefficient and
put **all differences from the base** on the
private list; their lifts are g_jt-g_j1 of height
<=2E with the corresponding difference witnesses.
Let W_j be the span of U and any other private
generators used (for instance the visit generators).
In this version there is no automatic doubling.
Then Q179 (179.2) holds if and only if

    W_0 + aff_R{g_0t} = W_1 + aff_R{g_1t}.                    (V15)

Indeed the direction spaces are exactly the V_j
of these lists, and the two affine sets are their
translates by their respective base errors.
Consequently one can first match the direction
spaces and then use any **one** pair of expressions
for the boundary proof, or even any two linear
combinations with coefficients summing to one on
each side. Their choice can depend on both genuine
tracks in the proof. Only the respective base
coefficient and locally known differences are
used by the sampler. Equal bits alone do not prove
the affine equality.

## 7. Boundary and first remaining problem

For an encrypted first leaf with no conditioning
ancestors the flag is 1 and there is no correction.
For a single AND of encrypted leaves the second
flag is the first bit; its error correction is
that earlier leaf's low error times the constant
first visit. A public first leaf instead gives a
public flag and zero correction. At an exit of
an equivalent pair the common f is available
only after the closure accounting above. On
different descriptions internal flags can differ
even when the two exits agree. Ignoring the
new internal spaces would invalidate (V7).

**First gap.** The construction has no guarantee
of both (V11) and (V7) uniformly for all equivalent
descriptions. Even a low printed rank alone does
not prove equality of images; a formal operator
intertwiner on the two known terminal bits alone
is insufficient. No bound on p_space or complete
comparison B conclusion is claimed.
