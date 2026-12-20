# Q100. Both axes polynomial, one changed entry

20 December 2026. **Author proof of a quantitative transfer
for unrestricted scalar inputs, not a proof of the remaining
comparison.** [December B](plan.md), [short-bank attachment](
binary-route/column-handoff.md), [amplification](slot-batching.md).
The separate numerical record now has **poly(n) rows as
well as poly(n) columns**, independently of the size h
of the scalar truth table. A single fixed numerical entry is
translated. No circuit, address set, public function table,
secretly selected column scale, or branch of a Boolean formula
is an input to that calculation.

The actual proof change on the I rows takes place **after**
a fresh expansion. Do not copy one row many times: that would
also copy the marked offset many times. Instead omit the first
row in every honest expansion. At a selected address it can be
added at negligible cost before any offset is applied, while
all other address rows and all the column information are
retained. A separate public expansion on the right, with fresh
coefficients still available in the spelling switch, handles
both raw errors and integer carries.

## 1. The small record

Use n, N=2^n, n/4<=h<=n-3, I=2^floor(h/2), J=2^ceil(h/2)
from Q98. All parameters of this section are independent of
h. As in Q90 and the short bank, d=n^C is a fixed sufficiently
large polynomial, ell=2 ceil(n^4/2) and

    p=2^ell, Q=p^4, M=p^3, D=p^2, D'=p^(5/2), F=p^(7/2),
    B=2^(n^2), g=2^(3 n^2), T=2^(8 n^2), g'=2^(16 n^2).
    k=(d+1)4 ell, w=d+1,  b(a)=4096 a (4 ell),
    m=1+n^2 b(k),          l=2+n^2 b(d).

Every fractional power here is an integer power of two. Work
over Z/Q unless taking lifts. A box of width H is uniform on
the integers in [-H/2,H/2). Matrices with box entries below
have independent entries. Write e for the last unit column of
length w and q=(1,p,0,...,0) for a **fixed** row of length l.
Sample independently:

* Z, an m by k matrix of fair bits;
* U, a d by l matrix of uniform entries in [0,p);
* S, uniform k by w over Z/Q;
* E of shape m by w with D-boxes except for g-boxes on
  its last column, and H of shape k by l with D-boxes.

Set W=(U;q), stacking rows. Let b1 be the first unit column
of length m. The two numerical records Pi_c, c=0,1, are

    Z, U,    L=-Z S+E+c M b1 e^T,       K=S W+H.                (100.1)

Thus Pi_1 is Pi_0 with M added to L[1,w] and **nothing else
changed**. Neither S nor a decomposition of any noise is
given out. Every matrix in (100.1) has polynomial dimensions
and bit length in n. Only Pi_0 is used in real generation.
This is a finite description of the residual term in the
bound below. No indistinguishability between these records
is asserted or used as a premise.

## 2. Translation estimates for fresh sums

First an elementary fact extending the subset calculation of
[the short bank, Section 2](binary-route/column-handoff.md).
Take b=b(a) iid vectors x_i of dimension a, independent uniform
standard entries of s bits, where 1<=s<=4 ell. Draw b
independent fair bits c_i. At fixed vectors put Y=sum c_i x_i
in (Z/Q)^a and let P_i be its law omitting c_i x_i. Then

    sum_i I(c_i;Y) <= H(Y) <= a log2 Q,
    TV(P_i,P_i+x_i)^2 <= 2 ln(2) I(c_i;Y).                      (100.2)

The first inequality follows by independence of the input
bits and subadditivity of conditional entropy. For the second,
the mean absolute displacement of the posterior bit probability
from 1/2 is half the indicated TV by the equal mixture law.
Use 1-H2(1/2+z)>=2z^2/ln(2) (second derivative), and Jensen.

Fix **any** coordinate and any bit 0<=r<s. Flip that bit in
x_i alone. The law of the vectors is unchanged, and P_i is
unchanged even pointwise. By the triangle inequality, averaging
over uniform i and all vectors, the distance of P_i to the
translate by 2^r in the chosen coordinate is in mean at most

    2 sqrt(2 ln(2) a log2 Q / b) < 1/2.

Indeed the two shifts x_i before and after the flip differ by
plus or minus that displacement. Convolution restores the
omitted bit without increasing distance. Thus with probability
at least 1/2 over the vectors the subset sum and its translate
have overlapping supports. With n^2 independent blocks, except
on a set of probability <=a s 2^(-n^2), for **every** one of
the a s elementary displacements there is an overlapping block.

For a fixed good list, the overlap gives the displacement as
a difference of two subset offsets. Translating the independent
T-box coefficients on that block costs at most b/T by a union
bound on intervals. Adding the other independent terms cannot
increase the cost. Consequently a fresh T-box sum over the
list admits translation by **any** a-vector of s-bit entries
at total variation cost at most a s b/T, and likewise for the
negative. This is a distributional argument on forward sums.
Generation uses only independent boxes and matrix products.
No witnessing offsets have to be selected by the compiler.
The same list can serve several different translations in
the proof, even for translations chosen after seeing it.

Two applications use disjoint randomness.

* **Left:** with the m-1 rows of Z after its first row use
  a=k,s=1. A fresh sum admits translation by the first
  row at cost k b(k)/T except with probability k 2^(-n^2).
* **Right:** with the l-2 columns of U after its first two
  use a=d,s=ell. Let alpha be a fresh l-column of T-boxes.
  To shift W alpha by e or p e, change coefficient 1 or 2
  by one and compensate its top vector using the remaining
  columns. Thus for **each** of the two translations the
  conditional cost is at most

      tau=(1+d ell b(d))/T,                                   (100.3)

  except for a common set of matrices of probability
  <=d ell 2^(-n^2). This uses the two literal positions
  of q; there are no secret right multipliers. Shifting by
  (x+p y)e costs at most (|x|+|y|) tau for integer x,y.

## 3. Expanding one numerical row change to any logical row

From a record (100.1) generate an I by m matrix R with first
column zero and all other entries fresh independent T-boxes.
Sample an independent I by w matrix E' with D'-boxes, except
g'-boxes on the last column. Form only

    Z' = R Z,    L' = R L + E',      W, K.                        (100.4)

This is the expanded bank. The map uses no private values.
Use c=0 in real generation. The proof map for target a sets
R[a,1]=1 instead of zero, with the same other draws. R itself,
the original small row fields and E' are not separately given
to the postprocessing. Define

    zmax=1+m T,     delta_R=I m T (d D/D' + g/g'),
    delta_L=2 delta_R+k 2^(-n^2)+k b(k)/T.                      (100.5)

For the unmarked small record the two expanded laws differ in
TV by at most delta_L. Indeed in either map remove R E by
translating the fresh E', at cost <=delta_R (m T bounds every
row one-norm). Now L'=-Z' S+E'. Fix all original generating
data, including W,K,S and the whole Z. At a good Z only the
a-th sum in Z' changes by the first row of Z. The other
rows use independent coefficients and are unchanged. Apply
the left estimate of Section 2 and restore the dropped terms.
This conditional proof is before publishing the expanded
law; it does not assert small TV after publishing R.

For the proof map on Pi_1, in contrast, one has literally

    L'=-Z' S+E''+M e_a e^T,   E''=R E+E',   K=S W+H.             (100.6)

Here e_a is the I-dimensional unit column. On every tape
|Z'|<=zmax, |E''|<=2D' on the first d columns and
|E'' e|<=2g' eventually, entrywise lifts. With the M term
deleted these bounds hold also on honest tapes. In particular
(100.6) does not rely on an independence assertion about E''.
For any test of an expanded bank the gap between the honest
and proof laws is at most delta_L plus the actual gap between
(100.1)'s two records at the enlarged size: use the **same**
proof map around either input in that second comparison.

## 4. Scalar computation and pointwise spelling switch

Use the [short-bank calculation, Sections 3-4](
binary-route/column-handoff.md) with the following charges;
in particular Z' no longer consists of bits. The raw comparison
is [Q29 (29.3)](shift-bit.md) for all permitted formulas and
actual enlarged nonuniform sizes. Its only inputs from
cryptographic premises are ordinary dyadic decision terms
at the two stated dimensions. In the raw numerical equation
use the bit expansion of the private source X and corresponding
standard residues for A, so r=d ell, X has binary entries,
and A entries are in [0,p). For every true endpoint

    Y_a(j)=T_a(j)-(p/2)f(a,j),
    Y_a(j)-X_a A_j = error_aj + p carry_aj,                    (100.7)
    |error_aj|<=B^2,            |carry_aj|<=r+3.

Here T_a is the raw public scalar, not the box width T.
The bounds follow from the raw error and X_a A_j<=r(p-1).

Take n0=ceil(n/4096), lambda=2^(-n0), t0=n^2 2^n0
independent expanded banks. Use one raw record. For each
bank b draw independent uniform B_b (1 by r) and P_b (k by r),
an l by J matrix alpha_b of T-boxes and a k by J matrix F_b
of F-boxes, using fresh coins throughout. Draw independent D-boxes
D0 of shape I by r. Issue the raw record and the following:

    each Z'_b,L'_b,       V_b=W_b alpha_b - e B_b A,
                          C_b=K_b alpha_b + P_b A + F_b,
    R0=M X+D0+sum_b (L'_b e B_b - Z'_b P_b).                   (100.8)

Do not retain W,K,alpha or any earlier tapes separately.
Evaluate at one address the interval [Q/4,3Q/4) on the
standard residue of the corresponding entry of

    M T_raw - R0 A - sum_b(L'_b V_b+Z'_b C_b).                 (100.9)

In a single bank L' W+Z' K=E'' W+Z' H plus the possible
marked term M e_a q. All shears cancel. In particular
the second coordinate of q **vanishes** in that marked
term since M p=Q. On either type of tape the absolute error
lift, relative to (Q/2) f, is at most

    M B^2+r D p+t0 [
       l T (2d D' p+2g' p+k zmax D+M) + k zmax F ] < Q/4.

Indeed division by Q leaves at most poly(n) 2^O(n^2+n)
times p^(-1/2), eventually vanishing. This proves honest
exactness independently of (100.3). Every tape gives the
right bit on every address.

**Fix one good marked expanded bank** with a witness (100.6)
and (100.3). All other expanded records can be fixed arbitrarily;
all the attachment coins are still fresh. For the chosen bank
suppress its index and set P'=P+S e B_b, a uniform translate
conditional on B_b. Then its contributions become

    C = S V + P' A + H alpha + F_b,
    L' e B_b-Z' P = -Z' P' + (E'' e + M e_a) B_b.

First translate F_b to drop H alpha. Now use B_b=B_* - X_a
with B_* independently uniform. This removes the a-th raw
source from the M X term of R0. Translate D0 to remove
-(E'' e) X_a. In V translate W alpha, separately on each
fresh column, to replace e X_a A by e Y_a via (100.7).
Always compute C from the new V. Nothing now requires the
selected X_a. The changed procedure is defined by the
common truth row and the supplied public transcript (including
its intermediate versions), the regenerated other rows, and
the indicated fixed context. Apply the raw comparison and undo
on the other endpoint. This proves a pointwise spelling bound

    alpha_* = b_raw + 2 [
       k J l D T/F + 2 I r g'/D + J (B^2+r+3) tau ].            (100.10)

No private decomposition of a bank is needed by generation
or output. For the proof a fixed witness has polynomial-in-N
bit length and can be fixed nonuniformly. The exceptional
mass for this pointwise bound is <=d ell 2^(-n^2) over the
proof map on Pi_1. It is not necessary to recognize good
records. The smoothing and reindexing all occur **after**
the expanded record has been fixed.

**Consequent finite alternative.** Apply [Q99 Section 1](
slot-batching.md) to the expanded bank, with m there replaced
by 2^ceil(log2(n^2)) copies of the *identical* block and
k there by t0. The label is that entire block: conditionally
constant copies are independent. If alpha_*<=z/8, for
0<epsilon<=lambda/8, either the single raw row switch costs
at most max(z,(1-lambda/8)^t0), or there is a test of (100.1)
with acceptance gap at least

    1-lambda/2 - delta_L - d ell 2^(-n^2)
      - exp(-n^2/32) - epsilon.                                  (100.11)

The last step uses (100.5) on the honest side and samples
one expanded record by the proof map for both small inputs.
The test size is polynomial in N,1/z,1/epsilon and the
original size. Use z=N^(-c) for every fixed positive integer
c in the proof, and epsilon=N^(-1) eventually. Thus a proved
upper bound of 1-lambda for (100.1) would suffice. This would
be required against sizes polynomial in **N**, not just n,
despite the small dimensions. I row changes and polynomially
many fresh calls cost polynomial factors. No estimate on
(100.1) is inferred from this alternative.

**Price.** The descriptor per expanded bank in (100.8) has
(I+J) poly(n) bits. Its full evaluation uses only bounded
poly(N) generation, including finite products and checks.
Apply the explicit carry-save and whole-product budget
[Q99 Section 3](slot-batching.md) to (100.9): there are
t0 poly(n) summands over lookups of price <=poly(n)(I+J)
and the raw calculation of depth o(n). The longer row words
are still poly(n) bits. The public length of the five-state
program is <=2^(h/2+48 n0+o(n))<2^(3h/4) eventually, with
the same padding and finite conventions. This is SC, not
yet the physical n-wire handoff.

## 5. Optional change to precisely two columns

For (100.1) the ordinary selector of [Q90 Section 3](
plain-pivot.md) yields a second positive comparison with
one remaining insertion. First produce Z from the prescribed
LWE responses with shift -M on just the first row, so

    Z u = M b1 - eta,    |eta_i|<=B,

where u is the corresponding k-column of gadget powers.
For m samples use b_sel(m) of Q90, i.e. its boxed
ordinary dimension-d comparison at Q with I replaced by
m. Sample U,E,H,S as in (100.1). Compare records

    Z, U,    L=-Z S+E,      K=S W+H+c u q.                     (100.12)

Only K[:,1] and K[:,2] change, by u and p u respectively.
There are no random choice bits on the right. With b_ins
the actual gap in (100.12), the gap in (100.1) is at most

    2 b_sel(m) + m B/g + b_ins                                  (100.13)

at the respective enlarged sizes. For c=0 change Z directly,
with all satellite fields using the supplied bits and no u.
For c=1 reindex S'=S+u e^T. Then K=S' W+H and
L=-Z S'+E+M b1 e^T-eta e^T. Translate only the **last**
column of E. With this translation done, S' is independent
uniform, and the same ordinary comparison restores uniform
bits. This is a joint proof including every polynomial-size
field. With zero offset on Z the same derivation shows the
entire insertion costs <=2 b_sel(m)+m B/g, without a
remaining term, since both sides end at Pi_0. The proof
does not transfer that conclusion to the row with nonzero
offset. No selector premise is needed if working directly
with (100.1).

**What remains.** The missing bound is now on one fixed
entry in a polynomial-dimension problem (or the one coupled
two-column insertion). It has not been proved using the
permitted independent inputs. This is not a new assumption
or a solution of comparison B. The [array](binary-route/array.md)
and [physical](review-q9-q11/outer.md) stages remain separate.

## 6. One prescribed unit column is enough

Combine Section 2's two expansion arguments with the scaled
coefficients of [the alternative handoff, Section 3](
binary-route/scaled-handoff.md). This variant of (100.1)
still has all dimensions polynomial in n. It needs no random
right scale, extra mask row or augmented public W. It is
a **different** comparison, not a deduction for the old law.

* Set q=(1,0,...,0) and keep U as before. In E change only
  the first d columns from D-boxes to p-boxes. In E' change
  only the first d columns to p^(3/2)-boxes. Retain H,D0 of
  width D=p^2 and the last columns of widths g,g'.
* In the attachment replace each alpha by alpha0+p alpha1
  with independently drawn T-box matrices alpha0,alpha1.

In (100.5) use d p/p^(3/2) for d D/D'. In (100.6) the new
bound on the first d columns of E'' is 2p^(3/2). In (100.3)
obtain the unit displacement exactly as before using the
first column and the final l-2 columns for alpha0. Apply
the **same** translation on the independent alpha1 to
obtain p times the unit displacement. The exceptional set,
tau and the complete column charge are unchanged. No
coefficient is given separately to the reader.

In (100.9) the main term M q alpha=M q alpha0 modulo Q.
Every other occurrence of alpha is bounded entrywise by
2p T, so the new all-tape bound is

    M B^2+r D p+t0 [
       2 l p T (2d p^(3/2) p+2g'+k zmax D) + l M T
       + k zmax F ] < Q/4.

In (100.10) replace the first fraction by 2 k J l D p T/F.
The other two are unchanged: in particular the reindexing of
B_b still uses only the last column E'' e. Thus all costs
are still negligible in N apart from the raw terms. The
number of products in (100.9) and the eventual price in
Section 4 are unchanged. Equations (100.11)-(100.13) now
hold with these modified parameters. **Only K[:,1] changes
in (100.12), by u.** Its joint comparison with the other
published fields is still unproved. In particular (100.13)
only bounds the desired gap in terms of it, not conversely.

See also [Q101](direct-small.md) for a polynomial-dimension
transfer for the separate direct law (98.10), which needs
no ordinary selector change.
