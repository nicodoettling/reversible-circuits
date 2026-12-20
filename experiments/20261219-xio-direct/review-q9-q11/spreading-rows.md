# Spreading the active row without spreading the raw switch

20 December 2026. [Midpoint](spreading-rows-checkpoint.md),
[Q98](../slot-amplification.md), [Q99](../slot-batching.md),
[bank](../binary-route/column-handoff.md). **Proved transfer,
not a bound on the remaining numerical comparison.** December B,
rightmost first. No restriction on the common-topology scalar
formulas of [Q29 Section 2](../shift-bit.md).

The new resource is *parallel reuse of one bank inside one common
R*. Give each of several row partitions independent expansion
randomness per cell. A change of variables can then be confined to
just one cell of one partition. The partition need not be good
simultaneously for all possible marked draws. A preliminary linear
row filter can even kill an unknown dense nuisance before isolation.
All these operations are done on the numerical side of the issuer;
the raw change remains exactly one row. The same proof below covers
both column-handoff (1) and a poly-column restriction of (98.10).

## 1. Allowed activations

Use Q99's n,h,I,J,p,Q=p^4,M=p^3,d, with N=2^n, and index the I
rows by binary strings of length log2 I. Put a0=ceil(n/4096),
lambda=2^(-a0), k=n^2 2^a0. Fix the following public budgets:

    L = least power of two >= 8 max(1,t),
    G = least power of two >= 8 L (s+1),   G <= 2^floor(3h/8).

For t=0 one can simply use L=1. In particular G<=I eventually.
Replace the target vector e_a in the **marked** bank by any c
that, modulo p, has the form

    c_i = sigma 1[i=a] + b_i + sum_{z in T} beta_z (-1)^(z.i),  (1)
    sigma in {1,-1},   b_a=0,   |supp b|<=s,   |T|<=t.

The dot in the character is binary. No smallness on the nonzero
residues or knowledge of T, b or the sign is needed in the issuer.
They can vary with the bank subject to the joint qualifications
below. In particular one may shift every row, with arbitrary
constant background, or introduce exponentially many arbitrary
other shifts. For just s extra rows the permitted scale is a
constant times 2^(3h/8). This does not cover unrestricted dense c.

For each of n^2 trials sample q=log2 L independent uniform row
translations v_j, and a fresh iid uniform G-coloring g of all rows.
Use the linear filter

    B = product_j (Id - translation by v_j).

Its absolute row sums are <=L, including with repeated translations.
With probability >=1/2, in the color of a,

    (Bc)_i = sigma 1[i=a] mod p.                                  (2)

Indeed, each character survives only if all q dot products are one,
so any nuisance character survives with probability <=t/L by union
bound. (With no characters this term is zero.) Each nonempty subset
sum of the v_j is uniform. The chance any such sum is zero or sends
a to a point of supp b is <=(L-1)(s+1)/I. Absent these events the
entry at a is unchanged from the signed spike. At most L(s+1)
positions can remain. The chance of a same-color collision with
another remaining position is <=L(s+1)/G. These three bounds sum
to <=3/8. The argument works modulo p, without division by two.
For fixed marked data the probability no trial works is <=2^(-n^2).
No trial is tested or rejected in real generation.

## 2. A common expansion for the two laws

Use the exact bit reindexing of column-handoff (5): X_i now has
r=d ell binary entries, the corresponding rows of A are reduced
powers-of-two multiples of the original public rows modulo p.
For the raw output T and truth f put

    Y_a(j)=T_a(j)-(p/2)f(a,j),
    Y_a(j)-X_a A_j=e_aj+p l_aj,  |e|<=E0=2^(2 n^2), |l|<=r+3.    (3)

Use standard representatives. Take D=p^2, G0=2^(3 n^2),
G1=2^(8 n^2), F*=p^3 G1^2. Boxes are uniform integer half-open
centered intervals of the stated width. All outer products and
matrix arithmetic hereafter are modulo Q unless otherwise stated.

Write a numerical record as (Zbar,Kbar), of shapes I by w and w by m,
with w,m polynomial in n. In the proof at fixed marked generating
values use a representation

    Kbar = U W + H,   u = U e,    Zbar u = M c + eta,              (4)
    |eta_i|<=G0.

Here e is a fixed unit column. H is supported on a public subset
of coordinates (the "top" rows), with entries bounded by p^3.
The top entries of Zbar are bits. The proof uses a public submodule
of allowed columns containing u. For independent G1-box m-columns
alpha use the following property at fixed W, with m0<=m:

    TV(W alpha, W alpha + b e) <= m0/G1,   b=1,p.                 (5)

These are properties of generated records, not an assumption
about any primitive. Neither the representation nor membership in
a good set need be computed. Here are the two instantiations.

* **Short bank.** In column-handoff (1) use the shifted c above
  instead of e_a. Set Zbar=[Z,L_bank], Kbar=[K;W] (vertical
  semicolon), U=[S;Id], H=[H_bank;0], e the last standard basis
  column in dimension d+1.
  Then Zbar U=E+M c v and v e=1. The top block is the Z block;
  allow arbitrary top entries and bottom entries in span(e).
  Property (5) is precisely column-handoff (4), failing on at
  most 2*2^(-n^2) mass with the stated W marginal. In the honest
  c=0 law, Zbar Kbar=E W+Z H_bank has entry lifts bounded by
  poly(n) p^3 G0 on every tape (including the larger unreduced
  bottom entry of W). This uses the binary version.
* **Q98 directly.** Keep just m=2 n^2 m0 columns of (98.10),
  m0=4096 log2 Q. Write Zbar=Z, Kbar=L_bank, U=u a single
  column, W_j=h_j+p l_j a scalar, H=F_bank, e=1, and take all
  coordinates top and unrestricted. Replace the offset of y_i
  by -M c_i. Then (4) has eta equal to minus Q98's box noise.
  In the honest zero law, |lift Zbar Kbar|<=w p^3+
  2^(n^2)(2^(4 n^2)+p D)<=poly(n) p^3 G0 eventually.

  For (5) partition the columns into n^2 blocks per scale b.
  The proof of column-handoff (4) applies with ambient dimension
  one: independently flip the low bit of the box index for h_j
  at scale 1 or l_j at scale p. This preserves the distribution
  and moves W_j by exactly +/-b. In detail the entropy of a fair
  subset sum is <=log2 Q bits, so averaging over an omitted
  column j the mean TV of the omitted sum and its translate by
  W_j is <=sqrt(2 ln(2) log2(Q)/m0), by the binary entropy bound
  there. Triangle with the flipped column and convolution back
  give mean TV for a b shift of the full fair sum less than 1/2.
  Thus, except on <=2*2^(-n^2) mass, both scales have a block
  with overlap. Two overlapping subset offsets give a shift
  vector with entries 0,+/-1 supported on m0 positions. Translating
  the fresh alpha by that vector proves (5). The original boxes
  are fixed, not translated. Only the W marginal is used for
  this probability. In particular this is a pointwise expansion
  of Q98 with a new honest postprocessing, not conditioning its
  original (98.8) proof on the visible L.

## 3. Publication, reading, and fixed-record proof

Draw k independent honest banks before the raw generation. For
each bank use its own n^2 trials of Section 1. For a bank and trial
write Z'=B Zbar. For **each** color prepare independent fresh
uniform w by r matrices P in the allowed column submodule, m by J
arrays alpha of G1-boxes, and w by J arrays F of F*-boxes on top
and zero below. Use the same bank in all its trials and colors.
The numerical output consists of Z' per trial, the color maps,
all color fields C and one common R:

    C = P A + Kbar alpha + F,
    R_i = M X_i + D_i - sum_{bank,trial} Z'_i P_{g(i)}.           (6)

D_i are independent r-rows of D-boxes. Include the raw transcript,
not P, Kbar, alpha or any separate noise fields. No selected row
is used in producing the honest output. Read one on [Q/4,3Q/4) in

    M T_i(j) - R_i A_j - sum_{bank,trial} Z'_i C_{g(i)}[:,j].

The P terms cancel. The non-center error per address has a lift
bounded by

    M E0 + r D p + k n^2 L [m G1 poly(n) p^3 G0 + w F*] = o(Q).

Use Section 2's bound on the unfiltered product and the top bits
for F. This is every honest tape, not just good filter outcomes.
Only one color per trial enters an address.

Fix one marked bank satisfying (1),(4),(5) and arbitrary other
records. Condition on all filters and colors. If (2) holds choose
one successful trial in the proof and its color g(a). Only that
cell's postprocessing changes. First remove H alpha in C by
translating the fresh F, at cost <=w J m p^3 G1/F*. Now the only
use of this alpha is through W alpha. Reindex its independent P by

    P = P0 + sigma u X_a.

This preserves the uniform law in the stated submodule even at
fixed raw data. Only rows of this color see this P. On them,
M p=Q and (2) give exact cancellation of M X_a in R on row a
and no other main shift. Remove -sigma (B eta)_i X_a via D_i at
cost <=I r L G0/D. The only remaining explicit occurrence of X_a
is in this C, now

    P0 A + U (W alpha + sigma e X_a A) + F.

Replace X_a A by Y_a using (3),(5) at cost <=J(E0+r+3)m0/G1.
These are conditional column translations, before emitting any
dependent fields. Every other cell has independent expansion coins
and needs only the fixed bank and public A for its C. In R it needs
no selected source coefficient. In particular, even cells that use
the same Kbar and the same row a do not reuse P or alpha.

Now Q29 (29.3) applies to the complete simulated record: compute
T,A,Y_a also on intermediate inputs by the same total conventions,
use the known common truth row and generate all other raw rows with
their own coins on the received public matrices. The fixed numerical
data including any needed generating values are independent advice,
not obtained from the raw comparison. Undo the changes on the other
spelling. Averaging over the filters, the conditional signed gap at
this bank, uniformly in the other records, has absolute value at most

    b_raw + 2 [w J m p^3 G1/F* + I r L G0/D
                      + J(E0+r+3)m0/G1] + 2^(-n^2).               (7)

The last term simply bounds bad filters by one. Filters can be
visible. All displayed losses other than b_raw are negligible in N.
This argument would fail if separate R's repeated M X, or if
expansion randomness were shared across colors.

## 4. Quantitative consequence and price

Apply Q99 Section 1 with the pointwise extension (repeat one
record deterministically). Include the map draws in g's ordinary
postprocessing, not in the fixed record. Use (7) for alpha and
delta<=2*2^(-n^2) for the exceptional marked mass. There is no
union over the k, G or n^2 choices of a cell in (7). No fresh
column samples from a conditional generator are needed to define
g: (6) is a forward map of the supplied records. It is total also
for arbitrary fixed numerical prefixes, using bounded decoding
and defaults. No bank representation from (4) is needed in g.

Consequently, with the ordinary raw bound negligible at every
enlarged nonuniform poly(N) size, the following is a **sufficient
task**, not assumed: for each a prove a gap <=1-lambda between
the whole honest numerical record and a marked law above at all
those sizes. Equivalently for the transfer it suffices to rule out
Q99's specific one-sided event (99.3). The honest law must be
the same for all a. One can use translated copies of a marked
law at zero when the honest law is invariant and the translations
preserve (1). In Q98 the restricted columns may simply be taken
from a full J-column comparison by projection. For either bank,
the marked description is allowed to be a mixture: it is enough
that good representations exist except on the charged mass. In
particular dependence of c on other bank coins in this argument
does not grant a comparison for such dependence.

For the further reduction to column-handoff (2), a clean sufficient
choice is an independently sampled known c as in (1), used in
both selector laws by replacing -M 1[i=a] by -M c_i. Then
Z u=M c-eta, and the substitution S'=S+u v gives exactly the
same (3) of that note, with E translated by -eta v. Conditional
on c the Q90 selector change just shifts public responses, with
uniform responses still uniform. This last reduction requires
that one can generate the offset and accompanying data without
the selector secret; it is not asserted for general correlated c.
Reserve slack, e.g. 2 lambda in place of lambda at (2), for
the ordinary selector and box losses.

With k lambda=n^2, (99.2) for every fixed z=N^(-A) gives a
negligible-in-N spelling gap. Pay I row switches and the specified
poly(N) fresh calls by telescoping. This is a whole-record result
before deterministic compilation, not a result on marginals.

For a bit of C_{g(i)}[:,j], make **one** row-membership scan and
**one** column-bit scan per color; AND the two whole five-state
outputs by a constant-size commutator construction, then concatenate
over colors since at most one contributes. This costs
G (I+J) poly(n), not G I J. The precomputed Z' and R use normal
row scans. There are k poly(n) terms per address, not k G of
them. Thus by Q99 Section 3, the carry-save depth above lookups
is <=24 log2 k+o(n) including the raw evaluations. Unfolding
and whole-product conversion cost at most

    2^(h/2 + log2 G + 48 a0 + o(n)) < 2^(15h/16)

eventually uniformly: 7/8 + 48*4/4096 = 59/64 < 15/16.
For subpower G the Q99 3h/4 ceiling still works. Public fixed
padding, the direct finite fallback and the all-address checks
are as in Q99. Generation including all precomputed filtered
rows and color tables is bounded poly(N) with fair bits. There
is one raw generation, no column strips or copies of its secrets.

## 5. Scope

A useful variant replaces Zbar everywhere in Section 3 by
T0 Zbar for any fixed public integral row transform T0 with
absolute row sums <=poly(N). Require (1) of T0 c instead of c.
Multiply L in the error charges only by this row norm; this
preserves the rates since G0,G1 and p have the indicated slack.
For example a cyclic first difference allows arbitrary long
constant runs, provided the jump at a is +/-1 and there are at
most s other jumps. Precompute the transform before the scans.
With no extras and no nuisance the identity filter and one color
already suffice. All-zero filter draws, even ones that cancel
every row, affect only the proof choice, never honest correctness.

The new conclusion is an explicit expansion and isolation rule
for general raw formulas. It does **not** show the required
numerical gap for these spread laws or for a single spike. It
does not infer an ordinary comparison on any additional output.
The numerical comparison remains open, as does a complete
December B construction.
