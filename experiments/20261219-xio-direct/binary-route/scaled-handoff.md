# Nonzero insertion except at one unit column

20 December 2026. [Checkpoint](scaled-handoff-checkpoint.md),
[previous bank](column-handoff.md), [Q90](../plain-pivot.md),
[Q99](../slot-batching.md), [December B](../plan.md).
**Keep, partial.** Numerical arithmetic over Z/Q unless indicated,
rightmost-first whole five-state programs, N=2^n.

**Proved.** In a modified bank, with the *nonzero* Q90 offset at
any prescribed row, insert the desired terms jointly on every
scale-p column and all but one scale-1 column, paying only box
translations. The outstanding change is one signed copy of u at
one prescribed position. No column-by-column hybrid loss occurs.
The original W has its old marginal, including independent fair
bits at both scales. There is one extra row in W, one extra column
in the row mask, and different widths. The extra row is visible
to the bank comparison. This is not a bound for the old (2).

The scalar issuer works for arbitrary Q90 raw tables and is exact
on all honest tapes. It needs no bank activation to read. A proof
of the one remaining change with the Q99 margin would give the
scalar comparison. I have not proved that part. The two key steps
below are to put the wide row noise **off** the coordinate used
for spelling, and to generate carry translations by scaling fresh
coefficients rather than requiring another exceptional column.

## 1. Bank laws

Use the previous bank's n/4<=h<=n-3, I=2^floor(h/2), J=2^ceil(h/2),
d=n^C, ell=2 ceil(n^4/2), with

    p=2^ell, Q=p^4, M=p^3, D=p^2, B=2^(n^2),
    G0=2^(3 n^2), G1=2^(8 n^2), F'=p^3 G1^2, k=(d+1)4 ell.

Boxes are independent, centered half-open integer boxes of the
specified width. Take m1 unit and m2 carry columns, m=m1+m2,
with m1 as in Section 3 and e.g. m2=m1. Denote the fixed scale
of column j by b_j in {1,p}. Fix a unit column * in advance.
Draw the old right variables t,U_j with standard lifts from
uniform d-vectors modulo p, and iid fair bits q_j. Set

    d_j = b_j q_j,    sigma=2q_*-1,
    r_j = d_j for j != *,      r_* = 1-q_*,
    W_j = (U_j; t U_j+d_j; r_j),          v=(-t,1,0).

Here d_j denotes a scalar, not the dimension d. In particular
v W_j=d_j and d_j-r_j=sigma 1[j=*]. Write e and f for the
penultimate and last unit columns in dimension d+2. The last
row r is part of W; no hiding of the q_j is required. Use the
integer lift of t U_j, not its reduction modulo p.

Draw S uniform k by (d+2), H a k by m matrix of D-boxes, and
an I by (d+2) error matrix E with

    first d entries per row: p G0-boxes,
    E e: G0-boxes,       E f = M lambda0 + epsilon0,

where lambda0,epsilon0 are independent I-columns of G0-boxes.
These draws and the right variables are independent of the left
selection. The ordinary and marked banks have uniform bit matrix
Z of size I by k and publish only

    Z, W, L=-Z S+E+M c v,       K=S W+H.                        (A)

Use c=0 in the actual generator and c=e_a in the marked one.
Here e_a is the I-column supported just at a.

## 2. The implemented change

For comparison only, take Z from Q90 (90.4) at row a. That is,
bit-decompose the rows (a_i,a_i t_L+eta_i-M 1[i=a]) over Q,
with independent uniform left matrix and secret and B-box eta.
Then u=G^T(t_L;-1) satisfies Z u=M e_a-eta. For a row x on
the m columns denote by B(x) the full law

    Z, W, L=-Z S+E,       K=S W+H+u x.                          (B)

The only uses here are x determined by the right coins. Write
dvec=(d_j), r=(r_j) and s=dvec-r, so that s has just one
nonzero entry, sigma at *. Then for **any** such x,

    TV(B(x+r),B(x)) <= 1/G0 + I B/G0.                           (C)

Indeed in B(x+r) put S'=S+u f^T. The column field is exactly
S' W+H+u x, including at the exceptional column. The row field
is -Z S'+E+(M e_a-eta) f^T. The last error coordinate has
precisely the two independent boxes needed: translate lambda0
by e_a and epsilon0 by -eta. This proves (C) conditionally on
the initially drawn left and right coins, since the change of
S is a bijection for each such draw. Neither box is separately
published. In particular B(0) to B(r) implements all the stated
insertions, and B(s) to B(dvec) implements the same change with
the outstanding column already present. At * the inserted
value in B(r) is u(1-q_*), not u q_*.

Thus it suffices to compare B(0) to B(s). The latter differs
only in K_* by sigma u. This is a question about the complete
bank, not just the marginal of K_*. For a literal variant with
no first change at * and remaining shift always +u, fix q_*=1
at generation. The proof in Section 3 allows that variant too.

**Endpoint accounting.** Denote the actual Boolean gap of that
single-column comparison by beta at enlarged sizes, without
assuming a bound. The gap of (A) at the same row is at most

    beta + 2 b_sel + (1+I B)/G0 + I(d+1) B/G0.                 (D)

First use Q90's ordinary selector comparison to go from the
unmarked (A) to B(0); all surrounding fields use only Z.
After the outstanding change and (C), reindex B(dvec) by
S'=S+u v. Now K=S' W+H and

    L=-Z S'+E+M e_a v-eta v.

Since |t_j|<p, the first d columns of E absorb those errors at
cost <=I d B/G0, and E e at cost <=I B/G0. There is no f
component. Restore uniform Z by the ordinary selector comparison,
now without using u or eta. This proves (D). Equivalently the
two reindexings together use the single row v-f^T, whose product
with W is s. The separate form makes explicit which nonzero
insertions are already proved. Only the two b_sel terms use
the ordinary comparison at Q.

## 3. Why the extra coordinate still permits spelling

For a fixed W, draw a fresh column

    alpha=h0+p l0,

where h0,l0 are independent m-columns of G1-boxes. Write mu_W
for the law of W alpha. Except on marked mass at most

    delta <= 4 ln(2) (d+1) log2(Q) / m1,                        (E)

one has both

    TV(mu_W, mu_W+e) <= m1/G1,
    TV(mu_W, mu_W+p e) <= m1/G1.                               (F)

**Proof.** On the unit positions alone consider the shorter
columns A'_j=(U_j;r_j), omitting the penultimate coordinate.
They are iid, since the distinguished fair bit was complemented.
For fixed columns use fresh independent fair bits x and form
Y=sum_j x_j A'_j modulo Q. Let P_j be its law omitting j.
By the entropy calculation in [the previous bank, Section 2](
column-handoff.md), the sum of TV(P_j,P_j+A'_j)^2 is bounded
by 2 ln(2) times H(Y) in bits, hence by
2 ln(2) (d+1) log2 Q. Indeed the conditional mutual informations
at fixed columns sum to at most H(Y), and the entropy deficit
of the posterior bit bounds the square of its mean bias.
Average over the iid columns and use exchangeability at the
fixed distinguished index. Its mean **squared** TV is at most
2 ln(2) (d+1) log2(Q)/m1. Disjoint supports would give squared
distance one. Conditioning on q_*=1 costs at most the extra
factor two in (E).

At overlap, two subset sums, one using * and one not, agree
on the retained coordinates. In the full W their difference
is exactly sigma e up to sign: the t U terms agree and on
the unit positions d_j=r_j except for the discrepancy sigma.
This is a distributional argument, not a search in generation.
Translating the h0 boxes by the difference of the two bit
patterns costs <=m1/G1 and shifts W alpha by e with the
appropriate sign. Translating l0 instead gives p e at the
**same** cost. This proves (F), also in the presence of the
other independent coefficient draws. By telescoping, integer
shifts (h'+p l')e cost at most (|h'|+|l'|)m1/G1.

There is a reason for scaling the fresh coefficients here:
the last two coordinates obey (v-f^T) W=s. Both translations
can now use the same one unit position. No second position of
discrepancy p is needed. The carry columns can also be dropped
entirely, with m2=0, without changing this argument.

**Optional zero-exception version.** If the old iid marginal
is not wanted, pair * with a second unit column having identical
U and opposite q. Their last coordinates are then identical
and their difference is sigma e. This gives (F) on every
tape with 2/G1 in place of m1/G1. Equations (A)-(D) still
apply with that joint right law. No comparison for the paired
law is inferred from one for the iid law.

## 4. Scalar issuer and costs

Use exactly [bank (5)-(7)](column-handoff.md) with e as here,
T0 independent copies of (A), and fresh alpha columns as in
Section 3. In detail let r0=d ell, X the binary row expansion,
A the corresponding public shifted coefficients modulo p and
T the raw public evaluations. For each bank draw a uniform
r0-row B_l and a uniform k by r0 matrix P_l over Q; use fresh
F'-box k by J matrices F_l and one common D-box I by r0
matrix D0. Issue the raw record and

    Z_l,L_l,    V_l=W_l alpha_l - e B_l A,
                C_l=K_l alpha_l + P_l A + F_l,
    R=M X+D0+sum_l (L_l e B_l - Z_l P_l).

Read [Q/4,3Q/4) on M T-R A-sum_l(L_l V_l+Z_l C_l).
The pre-expansion W_l,K_l and the coefficient tapes are not
separate final outputs. The expression apart from the bit
center is the raw error times M, minus D0 A and the sum of

    (E_l W_l + M c_l v_l W_l + Z_l H_l) alpha_l + Z_l F_l.

For a single bank use |alpha_ij|<=2p G1. The large part of
E f times r_j alpha_j is just M lambda0 r_j h0_j modulo Q
on unit positions and zero on carry positions. The same
cancellation holds for M c d_j alpha_j. All other terms
use their ordinary integer lifts. With E0=2^(2 n^2), a
bound on the total error is

    M E0 + r0 D p + T0 [ k F' + m (
      2p G1 ( d p^2 G0 + (d+1)p^2 G0 + p G0 + k D )
        + M (G0+1) G1 ) ] < Q/4.                               (G)

Indeed m,T0<=poly(N), while G0 G1/p and G1^2/p are
2^(-Omega(n^4)). No overlap, selector or comparison event
is needed for honest reading, including if all coins are zero.

**Fixed marked record.** For any one fixed marked bank having
(F), with all other banks fixed arbitrarily, use the same
uniform reindexing P'=P_l+S e B_l as before. The contributions
become S V_l+P' A+H alpha_l+F_l and
-Z P'+(E e+M e_a) B_l. Only the narrow E e occurs here.
Remove H alpha_l with the fresh F_l, set B_l=B0-X_a and
remove -(E e) X_a with D0. In V_l replace e X_a A by
e (T_a-(p/2)truth_a), using (F) on each fresh column:
the integer difference is the raw error plus p times a carry
bounded by r0+3 by binary expansion. Compute C_l from the
changed V_l. Exactly as in the previous fixed-bank proof,
the remaining simulation uses no selected source outside
the unencoded raw record. The two-sided cost is at most

    b_raw + 2 [ 2 k J m p D G1/F' + I r0 G0/D
                         + J (E0+r0+3) m1/G1 ].                (H)

The first fraction before polynomial factors is 1/G1. All
charges are negligible in N at the stated enlarged sizes
under the ordinary raw comparisons of Q29. The fixed-bank
coins used for this argument can be advice independent of
the raw generation. They are never inferred from a bank.

## 5. Handoff and verdict

For Q99 take lambda=2^(-ceil(n/4096)), T0=n^2/lambda, and

    m1=ceil(64 (d+1) log2(Q) / lambda).

Then (E) is <lambda/16. With m2=m1 or zero these are
poly(N) generation bounds. For constant lambda the bank has
only poly(n) columns. At the inverse-power rate m need not
be poly(n), but neither m nor alpha occurs in the printed
reader's summation dimension. Each printed copy uses at most
(I+J) poly(n) bits. As in Q99 Section 3, carry-save summation
of T0 poly(n) terms and whole five-state conversion give
2^(h/2+48 ceil(n/4096)+o(n)) < 2^(3h/4) letters eventually.
For constant lambda the length is 2^(h/2+o(n)). Use common
padding and the finite convention of Q90, bounded fair-bit
generation and exhaustive deterministic verification.

If beta in (D) were proved <=1-2 lambda at every enlarged
poly(N) size, then the gap of (A) would be <=1-lambda
eventually. Apply Q99 Section 1 with repeated identical
views, the bank itself as label and (H) on good labels.
Although (E) need not be negligible, (99.3) would give a
gap at least 1-lambda/2-delta-o(lambda)>1-lambda, a
contradiction. Thus (99.2) holds for each inverse power
threshold and the scalar gap is negligible. The I row
changes and independent fresh calls cost polynomial factors.
This uses only ordinary Q90 selector and Q29 raw terms in
the proved parts; the displayed beta target is not a premise.

**Scope.** The extra coordinate in (A) masks simultaneous
nonzero insertions on the specified slots at negligible cost;
it does not mask the final unit discrepancy. In particular
the proof is not an insertion for the original unaugmented
law, and the number of already inserted slots gives no
probability estimate on the remaining one. The first open
step is a joint proof for B(0) versus B(s), or another issuer
providing that last change. No unrestricted comparison B
conclusion follows yet.
