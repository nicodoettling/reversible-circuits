# Charge the common marginals once and drop both one-sided filters

21 December 2026 on 146675c with direct drafts.
[Grid](grid-headers.md), [Q230](../uniform-headers.md).
**Unconditional forward joint publisher with a remaining local
comparison.** Same fair-case dimensions, contract, availability
and full-context joint change as the grid note. Not a single
independently callable encoder. This version uses the T-address
budget. It needs one p by p interpolator per tile and neither
of the two banks of one-sided maps in (G2). The three-axis
version fits even after the second-order restoration is expanded.

## 1. Two axes

Use the adjusted Y_j of Section 1 of the grid note. A marginal
is a **sum**, not an average. Put all T row and T column marginal
tables of the Y's into the common group bank. One redundant
table can be omitted. This is poly(n) T group occurrences in
the Q228 interface. If the literal T bits of the illustrative
layout are preferred, use the three-axis version below.
Let D1 be the span of these tables and all columns of E.
Let Q1 project modulo D1 by fixed pivots. On the true comparison
the row and column sums X_a,Yb_b of the actual packet products
are in D1, whether or not the issuer has those packets:
they differ from the common sums by E times the corresponding
header sums. So is W0 by (G1).

Use only V G U=Id on the supplied packets, drawn uniformly as
in (G2). At simultaneous G, under arbitrary shifts v_a u,w_b u
of the two banks of aggregate headers the uncalibrated product is

    X_a[:,J] G Yb_b[I,:] + v_a Yb_b + w_b X_a + v_a w_b W0
      = P_ab + v_a Yb_b + w_b X_a + v_a w_b W0.              (M1)

The symbols on the right refer to the unshifted products. This
follows on each packet by expanding (r_a+v_a)(c_b+w_b).
Thus Q1 of (M1) is constant. In particular use v,w zero in
Real and the two unit vectors in Omit. The same respective
formulas hold at their own endpoint G: every term involving
the missing packet is then absent from both selected strips.
Instead of calibrating the products with R,L, just use Q1
in the two projections (G6). Restore with one common section
on D1 using the adjusted Y_j and the final projected product.
Each stored marginal is used with its own row-specific flag.
The reader never needs the missing packet or W0.

## 2. Three axes and one local table

Partition the 2 log2 T index bits into three parts as evenly
as possible. Let the corresponding side sizes be n1,n2,n3,
with product l=T^2 and sum s<=6 T^(2/3). Use the same packet
assignment to this relabeled grid. In particular s<T eventually.
For a nonempty set S of axes and one fixed index on each of
them, write P_S for the sum of permanent actual packets at
these indices, Y_S for the sum of the adjusted answers there.
Use **only** the s single-axis Y tables as group controls. The
pair and triple Y tables are known for private arithmetic but
not available to the decoder as controls. Put

    D1=span(E, all single Y),    D2=span(D1, all pair Y).

Use fixed projections Q1,Q2 modulo D1,D2 respectively, even
in case of dependencies. Only the s single-axis headers are
needed initially. Two are redundant by the three equal totals;
the remaining s-2 are independent fair under unconditioned iid
headers since the only linear dependencies are equal totals
(vary one index at a time in a vanishing sum of three functions).
No conditional independence given E is asserted.

On each tile draw the same G as in Section 1. For a selected
single-axis position j let Z_j be its supplied product sum:
subtract E times its aggregate header from the corresponding
single Y table. For each pair and triple in increasing axis
order form respectively

    F_jk  = Z_j[:,J] G Z_k[I,:],
    F_jkm = Z_j[:,J] G Z_k[I,J] G Z_m[I,:].                 (M2)

Use the same G twice. The full-stack identity V G U=Id says
that these products select equal packet indices through the
entire expression. Therefore when the header for each j
is shifted by v_j u from Real, v_j arbitrary binary, the
result at simultaneous G for either selected tuple S is

    F_S = sum_(A subset S) (product_(j in S minus A) v_j) P_A,
    P_empty := W0.                                           (M3)

Here identify each selected index with its axis. In the empty
term all packets contribute, including the star; in every
nonempty term the star has zero permanent incidence. Each
nonempty P_A differs from Y_A by a column combination of E.
Consequently

    Q1 F_jk = Q1 Y_jk,           Q2 F_jkm = Q2 Y_jkm.         (M4)

These are simultaneous identities for the whole binary box.
Omit changes precisely three single-axis headers. At that
corner the missing packet has zero coefficient in every
single-axis sum: its incidence equals the three change flags.
At the zero corner the star has zero coefficient instead.
Thus each actual endpoint can use the G conditioned only on
its supplied packets. No computation outside the genuine
comparison needs an omitted header or a test of (G1).

## 3. Projection and literal restoration

Lift all single headers together to one record z of monomials
through degree three, including 1. On a tile lift G to g of its
entries and all pair products. Pad the two parts by fixed orders.
Expand (M2) with the common single Y strips and E; the values
are now separately linear in z and the g's. Call the map in
(M4), with both families of projected outputs stacked, A_g z.
Project the supplied z along ker A_g by the first independent
columns, obtaining z'. At fixed z' similarly project the joint
list of g's using the same stacked outputs, obtaining g'.
No rank-one assertion about the resulting records is needed.
Only z',g' are issued. At simultaneous G the first projected
record is identical throughout (M3) by (M4), and then so is
the second. If z' agrees along an end change, the second
projection likewise agrees since (M4) holds at both ends.

Write F' for the expanded, **unprojected output values** of
(M2) at z',g'. Let H1 denote the matrix of E and single Y
columns and H2 the matrix of just the pair Y columns. By (M4)
and the kernel sweeps one can compute fixed section coefficients
on the issued data and known Y tables, in matrix notation

    H2   = F'2 + H1 C2,
    Y123 = F'3 + H1 C3 + H2 C32.

Here F'2 contains every pair result and F'3 every triple result.
Perform the substitution **before** compiling any controls:

    Y123 = F'3 + F'2 C32 + H1 (C3 + C2 C32).                  (M5)

Thus no full pair table is read or printed. Each individual
output uses the single-axis bank only once up to constant
program factors, not once per intermediate product. All
coefficients and any folded copies are identical whenever
z',g' agree. On any off-law failure to fit, boundedly use the
clear/dummy conventions of the grid note. Real fits exactly
on its rank event even without the opposite tape: at the
zero corner it computes the actual unshifted products.

## 4. Price and first gap

For each fixed set of strip indices there are at most three
addressed affine factors. Expand the E terms via the group
matrix of (230.3) into D and U coordinates privately on the
lifted coefficients. For each subset of the three positions
contributing D, take the parity of the corresponding products
of fixed D entries and coefficient bits **first**, then
multiply by the selected U or single-answer strips at other
positions. There are a constant number of such patterns.
This costs poly(n)(q^3+M/W) global alternatives for each
fixed tuple of indices including the selected g' coefficient.
The middle strip in a triple is a corner costing m' choices;
it uses no full lookup. The formula uses bounded product
depth; it does not multiply the strip lookup cost by q^3.

There are O(s^2) pairs and l triples. Even charging l copies
of every intermediate computation and all layout fields gives
a global bound

    poly(n) [l (s^2+l) p^4 (q^3+M/W) + M/T] <= poly(n) M/T.

Indeed p<=T^4, q^3<=2^(3b/4+O(1)), W>=T^1024, T<=2^(b/65536).
The lifted sizes O((s q+1)^3) and O(m' p^4), and the section
arrays in (M5), fit. This overcount concerns global choices
only. In the actual schedule each physical row selects its own
coefficients in (M5); evaluate the flattened H1 part once
per reading row. E contributes one U control by (230.3),
and the remaining s single Y terms are shared. Thus the
batch charge is poly(n)(1+s) per group. Include the same
reserve, clear, D0 restoration and correction costs as the
grid note. The scalar bound remains 2^(h-floor(b/65536)+o(n)).
Dense private linear algebra is polynomial in N.

The only local input law still to compare is uniform G on
the real stack versus on the all-packet stack, and similarly
on the omit stack, **after** the two projections and all
printed data. Couple exactly as in Section 3 of the grid
note but without any left/right filter draws. The same
2m' 2^(2d-p) rank charge and sufficient 1/(2048 C) per end
apply. This achieves the common-address saving and eliminates
the entire global change at the middle. It does not show
that z' is stable under the local refreshes. That is the
first gap, not an additional hypothesis or a complete B proof.
