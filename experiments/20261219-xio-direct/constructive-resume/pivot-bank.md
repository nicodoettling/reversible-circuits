# Targeting the right row, then removing the circuit from its comparison

Role 2 on 146675c with shared drafts. [Checkpoint](pivot-bank-checkpoint.md),
[Q178](../span-noise.md), [zero-switch](zero-switch.md),
[bank-shear](bank-shear.md), [Q167](../direct-cross.md),
[contract](../plan.md). **Partial.** There is an exact way to
target the right row into a public span and to absorb the tag-error
part of (Z7) by a whole-pair pivot. A further construction removes
the left tags entirely. The remaining estimate concerns only
one column of noise on an independent ordinary-shaped matrix:
no evaluated track, secret-dependent program, second key, or public
circuit appears in that estimate. I do not have its proof. It is
not an assumption.

B means every fixed polynomial source bound on n wires, positive
NOT/CNOT/Toffoli words (distinct wires, unordered controls,
rightmost first), bounded poly(N=2^n) generation, exact same
permutation on every tape, same n wires, common public length
Theta(N^(1-eps)), constant eps>0. Compare all public data and
the entire words given both equivalent spellings even at unequal
lengths under nonuniform poly(N) tests and poly(N) fresh calls
with negligible-in-N gap.

## 1. What a full-pair pivot can absorb

Recall the full read operator on a coefficient matrix Lf and a
table K, with all entries taken together:

    F(Lf,K)=Lf Y^tr - V K.

Its real image is the sum of matrices whose rows belong to
col_R(Y) and matrices whose columns belong to col_R(V). This is
literal addition of two vector spaces. In particular for **any**
real column d, the dyad d z^tr is in this image if z belongs
to col_R(Y). Applying Q178 Section 1 to the flattened integer
map is permitted: the rank is at most the number of variables
Tw+A M with V of width A, and the entries are bounded by the
largest input entry. Only the sampled noisy coefficient pair
is used, not the large pivot computation. A lift of size
Z/poly(N) alone is not the span condition.

For the bank in (Z7) one can target the **full**, not residue,
right rows as follows. In this paragraph use the parameters
of zero-switch. For each of its r columns u of U and independently
even before knowing u, draw a w-column a0 of uniform residues
in [0,q), e a J-box M-column and h a B-box M-column. Publish
one signed table

    f=Y a0-e+q h,          z=Y a0-f=e-q h.                    (P1)

Use z^tr in the corresponding bank row. Append f to Y, padding
all track coefficient columns by zeros. These r tables still
cost M poly(n), not T M. To warm, let Y u=E+q C as in (Z4),
a0'=a0+u-q b with canonical residues, and set

    e'=e+E,         h'=h-C+Y b.

Then f is exactly unchanged and z'=z+Y u, as required in the
warming proof. Here ||b||<=7, ||Y b||<=7w, so the high charge
per column is at most M(13w+1)/B, and the low charge at most
4 M L^3/J. No knowledge of u is needed to draw (P1) on an
inactive track. The r private rows are fresh and independent
conditional on the original Y. Their marginal widths are as
in (Z3), with a harmless sign on the high part.

In this variant one may replace the two separate additive
coefficient noises by a single Q178 draw on F with the enlarged
Y. Use modulus Z, X=Z/L, zeta=2^(-n^2). The map has entry bound
H0=w q+J+q B+1 and rank at most R=T(w+r)+A M. Its tape contribution
is at most R(X+H0)=o(Z); use this instead of (w+A)Z/L in (Z3).
Every formerly small *coefficient* translation also has to be
checked at the image. For example the xi U^tr translation of rho
uses only the original w binary columns and has image bound
6 w r B q. The V0-block N0 translation of the middle change
uses binary V0 and has image bound a S ell L^3. These are
integer products before reduction, automatically in the real
image. Their respective TV charges are at most R times these
bounds divided by X, plus 2 zeta per use. These are negligible
even after the T changes. The public V,b and enlarged Y do not
move during the translated-coin couplings, so the pivot law is
the same one on both sides.

Now (Z7), added to K, has read change

    -(S G+eta) z_bank   mod Z,

where z_bank is the stack of the z^tr in (P1). The term
-eta z_bank has **integer** lift of norm <=r L(J+q B) in the
real image by (P1). To use this assertion on actual coefficient
translations, let D be the (w+r) by r matrix with columns
(a0;-unit) for the corresponding tables. Then
Y_enlarged D=z_bank^tr exactly. The change (Z7) differs from
the coefficient translation

    delta Lf = -S G D^tr,       delta K = 0

by a translation with just that -eta z_bank image modulo Z.
By Q178 it costs <=R r L(J+q B)/X + 2 zeta to make this
replacement. This moves the remaining obligation out of K
without any independent assumption on a product.

The residual read lift -S G e_bank is small because S q=Z,
but uses the **low** rows e, not the full z. The real span
argument above does not give membership of those low rows.
This is why the calculation does not pay all of (Z7).
For h=0 at one address there is no high correction there,
but the span is a simultaneous claim over all M addresses.

## 2. A shorter issuer without either left tag

Here is the better use I found for right targeting. It returns
to the one-column bit expansion of Q167 and uses **one** shared
auxiliary table f, not one per power or designation. Use

    n/4<=h<=n-3,    T=2^floor(h/7),    M=2^h/T,   d=n^c, c>=3,
    l0=2 ceil(n^4/2),   Z=2^l0,       ell largest odd <=floor(l0/6),
    q=2^ell,           S=Z/q,         lambda=n ceil(log2(log2(n+4))),
    L=2^lambda,        B=L^2,         J=L^4,    zeta=2^(-n^2),
    Xout=Z/L,          Xin=Z/L^4.

Take the original Q167 paired tracks per row with B-box input
errors, common fixed depth D0=floor(n/ceil(log2(n+2))^6), and
evaluator depth d1=O(D0+log n). As in programmed-cross Section 1
expand only each selected output column into bits. Write Y for
this M by w binary matrix, w=2 T(d+1)ell, and H for the T by w
matrix of active decryption coefficients. Then for two genuine
tracks on row i, if v is the centered new minus old coefficient
column on that row,

    Y v=E+q C,         ||E||<=L^3,       ||C||<=w+1.            (P2)

Each genuine error is bounded by B((d+1)ell+1)^d1 <= L^3/2
eventually. The signal cancels at every address. No representation
of E in the real span is required.

In addition to the genuine public tracks draw these independent
coins:

    W uniform M by d mod q (canonical lifts),  s uniform d-column mod q,
    a uniform w-column mod q (canonical lifts),
    e J-box M-column,                         b B-box M-column.

With brackets denoting canonical residues define

    f0 = [W s-e]_q + q b,                f = Y a + f0,
    F0 = [ W | f0 ],                     F = [ Y | W | f ].

Here f is an **integer sum, not reduced mod q**. This lift is
essential for Section 3. W and f are public signed tables with
poly(n)-bit entries. Do not separately output s,a,b,e,f0. Put
p=d+1 and m=w+p. Draw independent coefficient columns R_j
by Q178 Section 1 on F at modulus Z, width Xout, error zeta,
one per requesting row. Besides the public tracks and tables
release only the coefficients

    L_j = S (H[j,:]^tr ; 0_p) + R_j   mod Z.                   (P3)

All scalar programs are deterministic postprocessing. Read the
entry of F L_j by the strict interval (Z/4,3Z/4). The entry
bound of F is at most Hout=(w+B+2)q. Every genuine tape has
lift error about Z/2 times the answer at most

    S L^3 + m (Xout+Hout) < Z/8

eventually, by the rank bound m and Q178. Neither an ordinary
program nor a good-span event enters this guarantee.

## 3. A circuit-independent remaining calculation

Define **only for measuring the outstanding gap** the following
two laws with the same independent W,s,e,b and F0 as in Section 2.
Let R0 be the Q178 sampler on F0 with modulus Z, width Xin, error
zeta and the same deterministic rules. For j'=0,1 take

    W, f0,    R0 + j' S (s;-1) mod Z.                          (P4)

Denote the actual Boolean gap at enlarged size by omega. This
is a single auxiliary coefficient column of length d+1, on d+1
public integer columns. Neither a source word, a pair of tracks,
a marked Y column, a second public product, nor the ordinary
secret or error as side information is involved. It is not
the ordinary input: the last output and the signed lift matter.
No comparison of (P4) is taken as a premise.

**Forward insertion.** At the designated row, insert the shift

    S (a;s;-1)                                                 (P5)

in (P3) for the full selected-track law. This costs at most

    omega + 2 tauP,
    tauP = m p (Xin+Hin)/Xout + 2 zeta,       Hin=(B+2)q.       (P6)

Indeed given (P4), choose a and form all other public data
normally. Map its last column by the integer matrix J0 acting as

    J0(x;t)=(-a t;x;t),           F J0 = F0    over the integers.

Add this to the designated L_i in (P3), drawing every outer
noise independently. The conditional image of J0 R0 has
a lift in col_R(F) bounded by p(Xin+Hin). To check membership
as well as size, use the actual formula (178.4): its lift is
the pivot interpolation of the small box **minus the rounding
term in the pivot columns**. Both terms belong to col_R(F0).
The q of that formula is Z here. The remaining whole multiples
of Z are integers by (178.3), including for the bounded finite
draws. The same conclusion holds at rank zero with lift zero.
Since col_R(F0) is contained in col_R(F), the outer pivot
absorbs J0 R0 at cost tauP at either endpoint, conditional on
all other coins including R0. It is not necessary to compute
R0 from the shifted sample. And J0(s;-1)=(a;s;-1) exactly.
This proves (P6). Reducing f after summing would only give a
modular identity and would not prove this containment.

**Selected-row change once (P5) is present.** Use (P2) and set

    a'=a-v+q l in [0,q)^w,          e'=e-E,
    [W s-e']_q=[W s-e]_q+E-q t,   b'=b+C-Y l+t.

The integer vectors l,t have max norm <=1 eventually, so
||C-Y l+t||<=2w+2. Then

    Y a' + [W s-e']_q + q b' = Y a + [W s-e]_q + q b.

Indeed the variation in Y a is -E-q C+q Y l and the other
two variations cancel this exactly. The public signed f,
not just its residue, thus stays fixed. Also the selected-row
translation S v cancels S(a'-a) mod Z. Keep **all** the R_j
unchanged since F is identical. Conditional on the genuine
tracks, a' is uniform. Translate the high b box conditional
on the original a,e and then translate the low e box; the
total charge is at most

    M L^3/J + M(2w+2)/B.                                       (P7)

The conditional translations do not require any error of an
ordinary challenge. The old and new selected sources only
need to give the same answer on the row, not equal errors.
Remove (P5) by the reverse use of (P6).

## 4. Cost and qualifications

Combining the two ordinary changes for an unselected track
with (P6)-(P7) gives the scalar bound

    T [ 2 Ebox(u0 m0,B) + 2 omega + 4 tauP
        + M/L + M(2w+2)/B ],                 m0=(d+1)ell,      (P8)

where u0 is Q167's fixed description width. The Ebox term is
[tracks (1)](tracks.md) at the enlarged nonuniform sizes:
Rbase=(d+1)l0+4 n^2, and

    Ebox(k,B)=eta0 + k 2^(-2 n^2) + 10 Rbase exp(-pi n^4/2)
                       + k Rbase d n^2/B.

Here eta0 is the ordinary comparison of uniform d by Rbase matrix
mod Z with uniform secret and independent integer errors of weights
exp(-pi z^2/d^2), versus independent uniform responses. The reduction
to q, independent binary combinations and box translations are as
in that note. On the two track changes Y is computable on the
given arrays and the challenged track is unselected, so the entire
law including f and every pivot is available. The private fair
assignment of the two equivalent descriptions at the changed row
makes both real endpoints correct. The factors T and the two uses
of the insertion are both included. Unlike the T=1 application
in Q178, here M unrestricted table entries **are** used, but only
poly(n) times, not once per row. All explicit statistical terms
of (P8) are negligible in N since log L/n diverges and Hout
is at most q times a polynomial in N and L.

The public tracks, W,f and the final L_j are all charged in the
literal compiler. Split the dot product into the w binary Y terms
and p ordinary table terms **before** expanding the total. The
first costs T^(28/5) 2^o(n) by Q167 Section 4 with the bit-column
expansion. The second costs (T+M) poly(n) including every table
bit, the coefficient selections, integer products and parallel
addition. Signed values use fixed canonical residues for the
reader; the pivot computation at generation uses the integer
lifts specified here. The final addition and comparison add a
polynomial factor. The whole cost 2^(6h/7+o(n)) still fits the
common padding to 2^floor(7h/8) eventually. No pivot state,
unmasked response, extra index or M by T answer field is printed.
The sampler and transformations are bounded poly(N) by the
determinant and precision bounds of Q178; all genuine draws use
bounded fair bits. Use the same fixed tie and finite startup
conventions as Q167. The stated upper transfers of Q167 would
give xi0=1/8, alpha=1/65 and eps=1/9360 subject to their own
dependencies and negligible ordinary and remaining gaps. The
polynomial fresh-call hybrid still multiplies the actual bound.

Boundary checks: E=0 may leave C nonzero in (P7); the b
translation is still needed. If [W s-e]_q=q-1 and E=1 then
t=1, explaining the positive t in b'. If e=0 identically,
(P4) alone has zero read shift modulo Z; that example cannot
replace the box needed in (P7). For a rank-deficient F0 the
span inclusion and rank upper bounds in (P6) are unchanged.

**First remaining step.** Prove the insertion of (P5), e.g.
via a negligible bound on the actual (P4), or bypass it. A
specific limitation of this argument is that F0(s;-1) is e
only modulo q. The target shift has small lift S e, whose real
membership has not been proved. A fresh ordinary challenge for
W s-e alone does not give the last field of (P4). The matrix
and the lift are retained there, not treated as an additional
ordinary input. This note proves neither that comparison nor B.
