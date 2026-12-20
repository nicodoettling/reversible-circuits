# An independent short bank for the selected-column change

20 December 2026. [Checkpoint](column-handoff-checkpoint.md).
[December B](../plan.md), [Q90](../plain-pivot.md),
[two-sided P2-P5](../review-q9-q11/plain-pivot.md).
Rightmost instruction first; N=2^n. **Keep, partial.**

**Proved transfer.** It suffices to do a column insertion on a
numerical bank with only poly(n) columns, independent of **all**
raw data. In each column the multiplier of the private left
direction is just a fair bit times a prescribed 1 or p. Moreover
the gap on this bank need only be bounded away from **one**, not
negligible. For instance 0.99 suffices. The construction below
prints an exact reader without relying on this gap bound. Its
whole-record comparison follows if the remaining insertion is
proved with that much margin. I do not have that last proof;
the bound is a construction target, not a new premise.

The key is a fresh expansion *after* obtaining a bank. A fixed
marked bank, except for a negligible set, permits the raw switch
even with every other bank fixed arbitrarily. This pointwise
statement lets us amplify without multiplying the ordinary raw
gap by an exponential signed expansion, or conditioning a
primitive on a recognition event.

## 1. Parameters and the independent bank

As in Q90 take n/4<=h<=n-3, I=2^floor(h/2), J=2^ceil(h/2),
d=n^C sufficiently large, ell=2 ceil(n^4/2), and

    p=2^ell, Q=p^4, M=p^3, D=p^2, F=p^3, B=2^(n^2),
    G0=2^(3 n^2),  G1=2^(8 n^2),  k=(d+1)4 ell.

All numerical records use Z/Q; boxes are uniform integers
[-width/2,width/2). Auxiliary sizes in this version are

    w=d+1,  m0=4096 w (4 ell),  m=2 n^2 m0.

There are n^2 blocks of m0 columns at each scale b=1,p.
Let e be the last unit column of size w. Generate a bank:

* Draw a uniform d-row t modulo p. In each column independently
  draw a uniform d-column U_j modulo p and a fair bit q_j.
  With the standard lifts and integer product, put

      W_j=(U_j; t U_j + b_j q_j),   v=(-t,1),  v W_j=b_j q_j.

  Here b_j is the fixed scale of the block. The last coordinate
  is **not** reduced modulo p. Its magnitude is <=(d+1)p^2.
* Draw iid uniform bits Z of size I by k, an independent uniform
  k by w matrix S over Q, and independent noise matrices E,H.
  Use D-boxes throughout E except for G0-boxes in its last
  column. Use D-boxes throughout H. The bank record is

      Z, W, L=-Z S+E+M c v,     K=S W+H.                        (1)

  Here c=0 in the unmarked generator U0, and c=e_a, the I-column
  with a single one at a, in the proof generator U1(a).
  There are no separate fields for the coins or c.

These are explicit numerical distributions. The only task left
in the transfer can be put in column rather than row form:

**Independent column step.** In both laws generate W,S,E,H as
above. Use the Q90 (90.4) selection at a, independent of them:
write Z_i for the bit decomposition of (a_i,y_i), with uniform
a_i and y_i=a_i t_L+eta_i-M 1[i=a], independent uniform t_L
and B-box eta_i. The corresponding column u satisfies
Z u=M e_a-eta. Compare the records

    Z, W, L=-Z S+E,    K_j=S W_j+H_j+[mode] u b_j q_j           (2)

for mode 0 and 1. The left secret, t, and the bits q are not
additional outputs. Neither law involves a raw formula, A, X,
a truth row, J extra queries or a raw error. The desired bound
is gap <=1-lambda for some fixed positive lambda, uniformly
at every enlarged nonuniform poly(N) size. A known dyadic
lambda>=2^(-o(n)) works too, with the prices below.

**Proved comparison accounting.** The gap of (1) is bounded
by the actual gap of (2) plus

    2 b_sel + I d B p/D + I B/G0.                               (3)

Here b_sel is exactly Q90 Section 1 at Q and dimension d.
In mode zero the ordinary comparison sets Z. In mode one
put S'=S+u v. This is conditionally uniform and independent
of the selectors. K becomes S' W+H and L becomes

    -Z S'+E+M e_a v-eta v.

Translate E, paying the last two terms of (3); the last
coordinate of v is one. Now the ordinary comparison restores
uniform Z without using u or eta. The known right fields are
generated independently in this change. In particular (3)
does not apply the left comparison while retaining a function
of its secret. The same calculation with **zero** offset on
the left proves the insertion (2) outright in that case, since
both ends then have c=0 after reindexing. The nonzero offset
is the remaining issue.

## 2. A public expansion with pointwise smoothing

For a fixed W and a fresh m-column alpha of independent G1-box
entries write mu_W for the law of W alpha modulo Q. Except on
probability <=2*2^(-n^2) over W, both shifts satisfy

    TV(mu_W, mu_W + b e) <= m0/G1,              b=1,p.           (4)

This is a fact about forward sums of independent public columns.
No witness or procedure for finding a representation is needed.

**Proof.** Work in a single block of scale b, at fixed t.
For its columns w_j let x be m0 independent fair bits and
Y=sum_j x_j w_j. Write P_j for the law omitting column j.
At fixed columns, the sum of the mutual informations in bits
I(x_j;Y) is <=H(Y)<=w log2 Q: use independence before
conditioning and subadditivity of conditional entropy. Also

    TV(P_j, P_j+w_j)^2 <= 2 ln(2) I(x_j;Y).

Indeed the posterior bit probability differs from 1/2 by
TV(P_j,P_j+w_j)/2 on average in absolute value, and
1-H2(1/2+x)>=2 x^2/ln(2) by the second derivative.
Thus the mean distance for a uniform j, also averaged over
the columns, is <=sqrt(2 ln(2) w log2(Q)/m0).

Redraw just the bit q_j by **flipping** it, coupling two laws
of the same block. P_j is unchanged; the two columns differ
by plus or minus b e. By the triangle inequality the mean
of TV(P_j,P_j+b e) is at most twice the preceding bound.
Restoring the omitted fair bit by convolution cannot increase
that distance. Hence the full fair-subset-sum law of this
block overlaps its translate with probability >1/2 over the
block draws (in fact its mean TV is <1/2). Conditional on t
the blocks are independent. Failure of all n^2 blocks at
either scale has the claimed union bound.

For a block with overlap, translates of its fair-subset-sum
law by 0 and b e have a common atom. At any common atom, the
two subset offsets differ by b e and their coefficient vectors
differ by at most one per position. Translating fresh G1-box
coefficients by that difference costs <=m0/G1. This proves
(4) by data processing, including independent other blocks.
Only the fresh box sampling is implemented. In particular the
compiler never needs to select a good block, check overlap or
condition on it.

Consequently, for each such fixed W and any fixed signed
integers h0,c0 the cost for (h0+p c0)e is at most
(|h0|+|c0|)m0/G1. This separate treatment of carries will
matter even though the bank itself uses only binary q_j.

## 3. Attaching arbitrary raw tables

Use the Q90 raw relation T_i(j)=X_i A_j+(p/2) f(i,j)+e_ij
mod p with |e_ij|<=E0=2^(2 n^2). First replace X_i by its
binary digits of length r=d ell, and A_j by the standard
residues of the corresponding powers of two times its entries
mod p. Keep the same symbols. This is an exact reindexing;
T,A use P alone, not the source coefficients. Now in integers

    Y_a(j)=T_a(j)-(p/2)f(a,j),
    Y_a(j)-X_a A_j=e_aj+p c_aj,         |c_aj|<=r+3.            (5)

This follows from 0<=X_a A_j<=r(p-1) and E0<p eventually.
No rounding of the formula values is required. The construction
below works on arbitrary data with this relation; the spelling
bound additionally uses Q90's unencoded raw comparison b_raw.

Take T0 independent U0 banks, where T0=1 is allowed for now.
Index them by l. Freshly and independently for every l draw
a uniform r-row B_l and a uniform k by r matrix P_l over Q,
an m by J matrix alpha_l of G1-boxes and k by J matrix F_l
of F-boxes. Draw one independent I by r matrix D0 of D-boxes.
Use the last unit vector e from Section 1. Issue P, the raw
record, and the following numerical arrays only:

    Z_l, L_l,      V_l=W_l alpha_l - e B_l A,
                   C_l=K_l alpha_l + P_l A + F_l,
    R=M X+D0+sum_l (L_l e B_l - Z_l P_l).                       (6)

Neither W_l nor K_l nor any alpha_l is retained separately.
In particular (6) is a common deterministic operation on the
bank records and independent additional coins. It needs no
bank opening. Use the interval [Q/4,3Q/4) on the entries of

    M T - R A - sum_l (L_l V_l + Z_l C_l).                      (7)

All shear terms cancel. Apart from the bit center the error is

    M e_raw - D0 A
       - sum_l [ (E_l W_l + M c_l v_l W_l + Z_l H_l) alpha_l
                     + Z_l F_l ].

In the honest issuer every c_l is zero. In either mode the
marked term from scale p vanishes modulo Q since M p=Q.
Thus a uniform bound on the magnitude of an error lift is

    M E0 + r D p + T0 [
      m G1 (d D p + G0 (d+1)p^2 + M + k D) + k F ] < Q/4       (8)

eventually for T0=2^o(n). This proves exact reading for every
address on every honest tape, without conditioning on (4).

## 4. The fixed-bank spelling argument

Fix **one** marked record of (1) having (4), and fix arbitrary
other records. Compare postprocessing (6) across an equal-truth
row-a switch. Uniformly at the enlarged sizes the cost is <=

    epsilon_* = b_raw + 2 [
        k J m D G1/F + I r G0/D + J (E0+r+3) m0/G1 ].          (9)

Here and in this argument we may reason at any generating
values of the fixed marked record. They are not computed by
the issuer. Suppress its bank index. Put P'=P_l+S e B_l.
The change preserves independent uniformity. For this bank
the contributions become

    C = S V + P' A + H alpha + F_l,
    L e B_l-Z P_l = -Z P' + (E e + M e_a) B_l.

Translate the fresh F_l to remove H alpha using the first
charge of (9). Now alpha occurs **only** via W alpha in V.
Write B_l=B0-X_a with B0 fresh uniform. The marked contribution
cancels M X_a in R exactly. Translate D0 to remove
-(E e) X_a, using the last-column width G0 and bit entries
of X_a. For V one now has

    V = W alpha - e B0 A + e X_a A.

By (4)-(5), replace the last term by e Y_a at the J charge
in (9), before forming C from V. This is an ordinary translation
of the *fresh* conditional column law. In particular a public
record may have strongly correlated numerical entries: there
is no translation of any coin used to draw that fixed record.

At this point the simulation uses P, the common truth row,
known other-row coins on the received public matrices, fixed
bank data and fresh randomness only. Recompute T,A,Y_a also
on intermediate raw inputs by the same total conventions.
Apply b_raw from Q29 (29.3), then undo the endpoint charges.
Equivalently any needed fixed S and E can be nonuniform advice
for this bound; the raw comparison is uniform over this advice
at the enlarged sizes. Other banks do not need openings and
their contributions in (6) do not use X_a. This proves (9)
for any number of other **fixed** banks within the price bound,
not just on average when the other draws are honest.

## 5. A gap below one suffices

Suppose the actual gap in (2) is <=1-lambda as specified in
Section 1. The following implication uses no statistical
overlap inferred from computational comparison. Take

    T0=ceil(256 n^2/lambda).

Fix a final test, one row switch and all public descriptions.
Let g(x_1,...,x_T0) be its signed acceptance difference using
the indicated bank records, averaging the raw laws and fresh
postprocessing separately on each side. It is in [-1,1].
At any coordinate occupied by a good marked draw, (9) gives
|g|<=epsilon_* pointwise in all other coordinates.

Let g_j be its conditional mean at a prefix of j records with
independent U0 suffix. Thus g_0 is the desired signed gap.
For any fixed inverse power z=N^(-A) and every fixed prefix of
length j-1, eventually

    Pr_(x from U0)[ |g_j(prefix,x)| <= 2 z ] >= lambda/2.       (10)

Indeed a bounded postprocessing of the next record uses
independent forward draws of the suffix and the two given
issuers to average their signed test outcomes. Accuracy z/2
except with probability <=lambda/16 takes poly(N) draws by
bounded variance. Use cutoff z on its absolute value. At a
marked record the cutoff passes with probability at least
1-lambda/16-2*2^(-n^2), by (4),(9), since epsilon_*<z/2
eventually. Apply (3) and the stated comparison for (2),
then remove the sampling error on the unmarked side. This
gives (10). The prefix is advice of polynomial size; the
same bound holds uniformly, including for prefixes of tiny
probability. These averages are for the proof, not an extra
step performed by the issuer.

At a fixed prefix let x0=g_(j-1). If |x0|>=4z the conditional
variance of g_j is at least lambda x0^2/8 by (10); otherwise
use zero. Writing a_j=E[g_j^2] over the unmarked prefixes gives

    a_j >= (1+lambda/8) a_(j-1) - (lambda/8) 16 z^2.

Iterate backwards using a_T0<=1:

    |g_0|^2 <= 16 z^2 + (1+lambda/8)^(-T0).

The second term is <=exp(-16 n^2) for 0<lambda<=1.
Since A is arbitrary, this proves negligible gap in N.
No inverse power is fixed in the issued length. In particular
we do not pay a factor exponential in T0 times b_raw. The
ordinary terms must be negligible in N at each polynomial
size, since the averaging size can depend on A.

## 6. Alternative with fully independent honest columns

There is a second option if independence of the honest fields
is more useful than binary multipliers in (2). Keep (6)-(7)
unchanged. In the **honest** U0 draw the top d entries of W_j
uniform modulo p with standard lifts, and independently the
bottom entry as a standard uniform residue modulo p plus p
times a D-box. Use independent bits Z as before. No t or
prescribed relation is used to prepare W. In the marked bank
and in **both** modes of (2) use instead

    W_j=(U_j; t U_j + h_j + p l_j),   v=(-t,1),
    h_j from H0-boxes,    l_j from D-boxes,    H0=2^(4 n^2).

Use u(h_j+p l_j) in mode one of (2). This is the original
Q90 multiplier law but on only m independent positions and
with the indicated additional public context W. In particular
we do not infer a comparison in this context from a comparison
omitting W.

**Proved extra change.** On the unmarked side, bringing W from
independent to the displayed correlated law costs at most

    E_d(m;H0) + m (d p+2)/D.                                    (11)

Use the ordinary Q29 Section 2 comparison at modulus p with
m samples and fresh H0-boxes as there. Add the independent
p l_j to the standard lift of the supplied response. The
unmarked L,K need only W, so both they and every later field
are simulable without t. On restarting the correlated law the
integer carry in t U_j+h_j has magnitude <=d p+2. Translating
l_j absorbs it at the second charge. Thus (3) just acquires
(11) for this alternative. The two ordinary changes use
different samples; neither has to supply its own secret.

In the expansion proof, flip the low bit of the box index
of h_j on scale 1 or of l_j on scale p. This preserves the
conditional law, fixes the other columns and changes the
entry by exactly plus or minus the desired scale. Hence (4)
and the fixed-bank proof are unchanged. In (8) replace
(d+1)p^2 by (d+2)p^3, and the M inside the parentheses by
M H0. The marked contribution involving p l_j is still zero
modulo Q. The resulting bound is o(Q) including the factors
G0,G1 and T0. For the independent honest bank this follows
directly without a comparison, since c=0. Section 5 works
with the enlarged gap accounting. This variant obtains a
second ordinary change on the path to insertion; it does
not perform the nonzero-offset insertion itself.

## 7. Price, scope and boundary

Each bank actually used in (6) costs (I+J) poly(n) bits.
Generation, including all matrix products and the raw record,
is bounded poly(N) with fair bits. In (7) the additions outside
the raw evaluation have T0 poly(n) polynomial-bit terms per
address. Parallel partial products, carry-save sums and the
final carries give bounded fan-in depth O(log T0+log^2 n)
above the numerical lookups. The raw depth is o(n). Unfolding,
whole-product five-state conversion and the Q90 lookup scans
therefore cost 2^(h/2+o(n)) letters for T0=2^o(n). Use a
common padded length and the direct finite convention of Q90.
The comparison applies before deterministic compilation; the
I row changes and polynomially many fresh calls telescope
with polynomial losses. This is a scalar handoff only.

All the arithmetic and expansion estimates hold without any
cryptographic input. The only ordinary terms in the transfer
are Q29's unencoded row comparison, Q90's selector term and,
optionally, (11), at the explicit moduli and enlarged sizes.
A different
forward construction proving the weak (1) comparison directly
would not need (3) or the selector term. Conversely the
pointwise argument needs only that U1 produces good marked
records with probability exceeding the bank gap by the
stated margin. It would not follow just from a raw switch
averaged over U1.

Checks on the boundaries: zero h0 or c0 in (5) costs nothing
in its direction, negative shifts use the same TV, and
repeated columns or even failure of every block never affect
the honest reading bound. One bank alone gives the direct
triangle bound twice its U0/U1 gap plus (9) and the exceptional
probability; that is not enough for a constant gap. The
independent copies and pointwise bound are used specifically
to remove that requirement.

**First open step.** Construct the weak nonzero-offset
insertion for (2), or implement alternative bank generators
with the same fixed-record handoff and a proved positive
comparison margin. This note does not assume either statement,
prove Q90's original rho small, or conclude December B.
