# Q101. A single translated response with two short dimensions

20 December 2026. **Author proof of a quantitative transfer,
not a bound on the remaining term.** [December B](plan.md),
[Q98](slot-amplification.md), [Q99](slot-batching.md),
[Q100](small-bank.md), [direct columns](review-q9-q11/spreading-rows.md).
This is a different law from Q100. It uses precisely a restriction
of (98.10) to polynomially many rows and columns in n. No circuit,
formula, address or further bank is an input to the comparison.
The issuer still handles the full raw scalar input class.

A first attempt would use one distinguished bit row and all
other rows to cover its translation as in Q100. These rows
are exchangeable in the zero law, not uniformly random bits.
The elementary symmetry estimate for that attempt gives only
inverse polynomial in n. Instead, before taking bits, add the
same designated response to one fresh row in each of n^2
groups. Use a single linear constraint across the groups.
An overlap in **any one** group is enough. Conditional on the
secret, the shared response in the unmarked case can be removed
up to a small charge **before** applying the overlap bound.
This gives negligible cost while still changing only one entry
of the original numerical input.

## 1. Numerical input

Use [Q100](small-bank.md) for all parameters not reset here:
N=2^n, n/4<=h<=n-3, I=2^floor(h/2), J=2^ceil(h/2), d=n^C,
ell=2 ceil(n^4/2), p=2^ell, Q=p^4, M=p^3, D=p^2, F=p^(7/2),
B=2^(n^2), g=B^3, T=B^8 and k=(d+1) log2 Q. Write

    s=n^2, m0=2 k log2 Q, m=1+s m0, l0=4096 log2 Q, l=2 s l0.

Columns and rows below are over Z/Q unless lifted. A box of
width W is the uniform integer on [-W/2,W/2); all boxes are
drawn independently. Take t a uniform d-column, a_i independent
uniform d-rows (i=0,...,m-1), eta_i B-boxes. Let G decode
binary decompositions of d+1 residues so bits(x) G^T=x. For
c=0 or 1 set

    y_i=a_i t+eta_i-c M 1[i=0],   Z_i=bits(a_i,y_i),
    u=G^T (t;-1),    v_j=h_j+p z_j,      L=u v+H,                (101.1)

with h_j of width B^4, z_j of width D for j=1,...,l, and H
a k by l array of p^3-boxes. The two records are just (Z,L).
Their coupling shifts y_0 alone by -M, leaving L unchanged.
The public bits and the residues (a_i,y_i) are interconvertible.
This is (98.10) with I,J there replaced by m,l. In particular
one can project the old problem onto this one for large n.
All dimensions and the description length of the joint
numerical input are polynomial in n. The **entire** joint
comparison is unresolved; no premise is made about it.

## 2. Public expansion and the unmarked coupling

Partition i>0 into s consecutive groups of m0 and let d_b
be the first index in group b. Write w_i=1 at those s
indices and zero elsewhere. For each i>0 add a fresh g-box
xi_i. There are two maps of the supplied record.

* Honest map (applied to c=0): form rows
  A_i=bits(a_i, y_i+xi_i).
* Proof map for logical address a: form
  A_i=bits(a_i+w_i a_0, y_i+w_i y_0+xi_i).

For each map draw an I by (m-1) coefficient array R as follows.
Apart from column d_s all entries are fresh T-boxes. Force
the sum of the distinguished columns to be zero in the
honest map, and e_a in the proof map. Concretely, in the
proof map put

    R[:,d_s] = e_a - sum_{b<s} R[:,d_b],                        (101.2)

and omit e_a in the honest one. Return only (Z',L)=(R A,L).
The bit rows A, R, the original Z and the boxes are not
retained. In particular no secret decomposition is needed.

**Unmarked input, same law up to a negligible charge.** In
the proof map at c=0 condition on t, a_0, eta_0 and the L
generation. The vectors a_i+w_i a_0 are still independent
uniform, with independent eta_i. The new response errors are
eta_i+xi_i+w_i eta_0. Remove w_i eta_0 by translation of xi_i
at cost <=s B/g. All rows now have exactly the honest joint
law at fixed t,L data. The only remaining difference is the
one coefficient constraint.

At any fixed list of m0 rows in one group let Y be their sum
with independent fair bit coefficients, in (Z/Q)^k. Call a
position essential if the sets of sums for bit 0 and bit 1
there are disjoint. The sum then determines that bit. If r
positions are essential, all r independent bits are determined
simultaneously. Hence r<=H(Y)<=k log2 Q. Conditional on t
and the earlier fixed data the rows after the translation
are exchangeable within a group, so its first position is
essential with probability at most 1/2. The groups are
independent at this conditioning point. The probability
that every first position is essential is at most 2^(-s).
No independence claim about unadjusted rows is used.

Fix a good list. In one group a difference b of two subset
patterns has b A=0, b[d_j]=1 at its first position, and
vanishes on the other groups. Thus b w=1. Add b to row a
of the honest coefficient array. The product R A does not
change; the new constraint is exactly (101.2). The change
on the free entries costs at most m0/T by translation of
boxes; the dependent coefficient is then forced, even if
the chosen group was the last. This is only an existence
argument for the conditional laws and uses no search. In all,

    TV(honest map at 0, proof map at 0)
         <= delta = s B/g + 2^(-s) + m0/T.                        (101.3)

**Marked input, pointwise identity.** At c=1 on the proof map,

    A u = M w - (eta_i + w_i eta_0 + xi_i)_{i>0},
    Z' u = M e_a - rho,    |rho_i|<=2 zmax g,    |Z'|<=zmax,      (101.4)
    zmax=1+2m T.

Indeed zmax bounds every absolute row sum of R. The honest
law satisfies the same bounds with e_a removed and without
the eta_0 contribution. These are all-tape bounds, using
no good event of (101.3). The proof map applied to either
numerical input uses only the supplied bits and fresh coins.
Thus any gap after the two maps costs at most delta plus
the gap on (101.1) at enlarged size, by inserting the proof
map at c=0. The comparison never receives s shifted examples.

**Optional smaller row count (review observation).** It also
suffices to take m0=4 k b, b=ceil(log2(4k)). Because the
rows are binary, each coordinate of the unweighted fair
subset sum has at most m0+1 possibilities before reduction.
Thus H(Y)<=k log2(m0+1)<=2 k b=m0/2. Indeed
4 k b+1<=2^b b+1<=2^(2b) for b>=2. The same proof now uses
O(n^2 k log k) rows. Neither option requires sampling an
entropy witness.

## 3. Columns and the actual reader

For a fresh l-column alpha of T-boxes we need a pointwise
bound at fixed v. By [the direct expansion, Section 2](
review-q9-q11/spreading-rows.md), outside probability
2*2^(-s) over v, simultaneously for b=1,p,

    TV(v alpha, v alpha+b) <= l0/T.                               (101.5)

For clarity, split v into s independent groups of l0 per
scale. For one group of a specified scale flip the low bit
of a single centered box index for h or z respectively.
This preserves the law and displaces the entry by +/-b.
At fixed entries the sum of squared omitted-bit distances
in (100.2) is at most 2 ln(2) log2 Q. Triangle with the
flipped entry, averaging over a uniform omitted position,
and convolution back give a mean distance to translation by
b at most 2 sqrt(2 ln(2) log2 Q/l0)<1/2 for the fair subset
sum. Thus a group has overlapping supports with probability
at least 1/2. A difference of subset patterns gives (101.5)
by the same translation of fresh boxes as in Q100. This
uses only the v marginal; it does not condition (101.5) on
a visible L chosen by an external procedure.

Use the Q100 raw record with r=d ell, X binary and (100.7),
denoting the public r by J raw array by Araw. Use t0=n^2/lambda
independent honest expanded banks, lambda=2^(-ceil(n/4096)).
For each bank b draw an independent uniform k by r matrix P_b,
an l by J matrix alpha_b of T-boxes, and a k by J matrix F_b
of F-boxes. Draw D0 of I by r independent D-boxes. Publish the
raw record and

    each Z'_b,    C_b=L_b alpha_b + P_b Araw + F_b,
    R0=M X + D0 - sum_b Z'_b P_b.                                (101.6)

Do not publish L separately. Read [Q/4,3Q/4) in the standard
residue at the address of

    M T_raw - R0 Araw - sum_b Z'_b C_b.                           (101.7)

All P terms cancel. By (101.4), M p=Q and the raw error bound,
the error from (Q/2) f has a lift of magnitude at most

    M B^2 + r D p + t0 [
       l T (M B^4 + 2 zmax g (B^4+p D) + k zmax p^3)
       + k zmax F ] < Q/4

eventually, on honest or marked generating tapes. Indeed every
term divided by Q is <=poly(n) 2^O(n^2+n) p^(-1/2). No entropy
or statistical event is used to get exact reading.

## 4. Fixed-bank switch and consequence

At a fixed marked bank with (101.4),(101.5), keep all the other
expanded banks fixed arbitrarily. Use any fixed witnessing
generation as independent nonuniform advice, with the fresh
attachment coins still to be drawn. First in C of this bank
drop H alpha by translation of F_b. Set P_b=P_*+u X_a with
P_* uniform. This cancels M X_a in R0, leaving the extra
rho X_a removed by translation of D0. The changed C is

    u (v alpha+X_a Araw) + P_* Araw + F_b.

In each column use (100.7),(101.5) to replace X_a Araw by
Y_a=T_a-(p/2) f_a. No other use of this alpha remains. The
result uses only the common truth row, raw transcript, other
rows' generation and independent context. Use [Q29 (29.3)](
shift-bit.md) with its total evaluation conventions and undo
on the other spelling. With b_raw denoting only its ordinary
raw costs, the pointwise two-sided bound is

    alpha_* = b_raw + 2 [
       k J l p^3 T/F + 2 I r zmax g/D + J (B^2+r+3) l0/T ].        (101.8)

Since X is binary the middle charge does not include p.
This is negligible in N under those raw comparisons at the
actual enlarged nonuniform sizes. An exceptional set of
marked expanded records without such a witness has mass
<=2*2^(-s); no efficient recognition of that set is needed.

Apply [Q99 Section 1](slot-batching.md) to the expanded
record with deterministic repeated views, as in Q100.
For 0<epsilon<=lambda/8 and dyadic z>0 with alpha_*<=z/8,
either the one-row spelling gap is at most
max(z,(1-lambda/8)^t0), or a test of (101.1) has gap at least

    1-lambda/2 - delta - 2*2^(-s) - exp(-s/32) - epsilon.           (101.9)

Use the proof map on both inputs after (101.3) and average
over its tape (fixing it if necessary). Sizes are polynomial
in N, 1/z, 1/epsilon and the original size. Taking z=N^(-c)
for each fixed positive integer c and epsilon=1/N eventually,
a proof of gap <=1-lambda for the **small** pair at every
enlarged nonuniform poly(N) size would suffice. The I switches
and fresh calls cost polynomial factors. This alternative
does not give the missing upper bound.

As in Q100, the printed descriptor needs (I+J) poly(n) bits
per bank and no coefficient table R. The product count and
word widths fit [Q99 Section 3](slot-batching.md): the
five-state length is at most 2^(h/2+48 ceil(n/4096)+o(n)),
strictly below 2^(3h/4) eventually, with public padding and
the common finite convention. Bounded generation and all
address checks take poly(N). This is a general scalar
transfer only. The numerical comparison is not an allowed
new assumption, and unrestricted comparison B is open.
