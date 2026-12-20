# Q90: audit, deterministic corrections and a two-sided pivot

20 December 2026. [Checkpoint](plain-pivot-checkpoint.md),
[Q90](../plain-pivot.md), [December B](../plan.md). **Keep:
exact functionality and partial comparisons.** I find no blocking
error in the stated positive results. The missing comparison is not
used as an input below. Sections 3-5 give a different publication:
it can place the rank-one term on either side of the pairing of
ordinary numerical matrices, with a precise comparison for moving
it. In particular a public set of s spelling changes no longer
requires an I by s selector block. The independent J by s fields
are still a problem for s=I. No group operations.

Use the Q90 public shapes and moduli p=2^ell, Q=p^4, M=F=p^3,
D=p^2, B=2^(n^2), H=2^(4n^2), and the same ordinary quantitative
inputs at their stated enlarged nonuniform poly(N) sizes. T,A are
computed from the unencoded raw transcript P. X_i is private and
all lifts from the first ring are standard. Let f_i denote the
common truth row when changing spelling. Independent publications
telescope; all statements include the other rows, supplied
descriptions, public matrices and the full emitted fields.

## 1. Audit of the two different endpoints

* Q90 lines 21-75: (90.1) is the dyadic raw result of [Q29
  Section 2](../shift-bit.md). At the additional modulus, distinct
  binary columns still differ in a unit coordinate. For a uniform
  a by m0 matrix the one-column mean variation from uniform is
  <=sqrt(Q^a/2^m0)/2 by the collision bound, a<=d+1. Telescope
  products given the matrix before averaging. In the real branch
  discard the projected primitive error only by translating the
  fresh boxes conditional on the original samples and the binary
  projection. Outside the charged tail the shift per position is
  <=m0 d n^2. The two half-bounds give the stated b_sel; this is
  a separate ordinary comparison at Q, not a modulus implication.
* Lines 77-119: M times any multiple of p is zero modulo Q.
  R_i A_j and Z_i C_j have opposite Z_i S A_j terms. Dividing
  the honest lift estimate by Q gives (E0+d+k)/p=o(1).
  There is strict slack even before the factor two from centered
  boxes. The two leading bits differ precisely on [Q/4,3Q/4).
  All private labels are fixed-width numerical records. Parallel
  multiplication and addition at these widths cost O(log^2 n)
  depth above bit selections. The public raw circuit and these
  operations have depth o(n), so unfolding and the whole-product
  conversion followed by mutually exclusive lookup scans give
  2^(h/2+o(n)) letters. A fixed finite fallback outside the
  asymptotic range is needed as stated.
* Lines 121-135: the change is comparison to **L_a**. Subtract
  M at the target after receiving the responses. Uniform responses
  stay uniform. The remaining fields can be computed without t.
  This does not yet produce the extra u r of (90.5).
* Lines 139-189: the sign in (90.7) is positive on eta_i X_a.
  Conditional on the original coins, S0+u X_a is a translation
  of a uniform matrix. The row cost is bounded by I d B p/D.
  With the indicated lifts X_a A_j is in [0,d(p-1)^2];
  |T_a-(p/2)f_a|<=p and E0<p eventually. Thus |c_j|<=d p+3
  suffices, including negative carries. Compare the independent
  boxes shifted by (e_aj,c_j) *before* applying u. The modified
  mapping is defined on inconsistent raw labels as well. Use
  the supplied matrices to generate other rows with known coins,
  recompute T,A and use the same common truth row on both sides.
  Only true endpoints cost box translations. This proves (90.6)
  for **L_a^+**, not for L_a.
* Lines 191-255: (90.9) follows by replacing S by S+u v and
  compensating the row shifts, conditioning as specified. In
  the simultaneous version a single response slot is selected
  at each named row. All other residues contribute only eta
  times their corrections. The additional lift divided by Q
  is <=H/p+s B(H+p D)/Q=o(1) even at s=I; the new k/p is
  also o(1). The independent J by s cost is real. If the set
  is empty this is just a functionality statement.

## 2. A deterministic correction for actual selected rows

**Proved.** For a fixed selected set use Q90's simultaneous
construction directly, but for each named row b choose

    r_b(j)=T_b(j)-(p/2) f_b(j)-X_b A_j                         (P1)

as an integer. It is the issuer's own truth row and its own
tape. It is not printed. Its magnitude is <=d p^2+p and its
residue modulo p is e_bj. At any address the selected signal
error M e_ij is canceled exactly if i is selected, since
M r_i(j)=M e_ij modulo Q. Other added terms have total lift
<=s B (d p^2+p), still o(Q). No independent column boxes h,l
are needed for this part. F can remain as in Q90.

When changing a, reindex S=S0+u_a X_a. The entire a contribution
in the columns is exactly u_a(T_a-(p/2) f_a). All other r_b are
regenerable. Translate the row boxes as in Q90. The gap for a
single spelling change is now at most

    b_raw + 2 I d B p/D.

This is a **redesign**, not an assertion that deterministic
and random corrections are interchangeable in L_a. It does
not make the corrections public or remove their column price.

## 3. A numerical companion with an exact rank-one move

The following format needs only a single additional column string
and a single additional row coefficient for one direction. Use
G,Z as in (90.2), k=(d+1)4ell. Draw independently a uniform
d-row b over Q, h_j from H-boxes and l_j from D-boxes, and put

    r_j=h_j+p l_j,     Y_j=b A_j-r_j,
    W_j=(A_j;Y_j),     v=(b,-1),      v W_j=r_j.

The public string is Y, not b,v or r. Draw S uniform k by (d+1),
ordinary D_i,F_j as in Q90, and independent centered G0-boxes
gamma_i, G0=2^(3 n^2). Write bar(x)=(x,0). For an integer vector
lambda of length I define N(lambda) by drawing **uniform** Z
as in Q90 and issuing just

    P, Y, Z,   R_i=M bar(X_i)-Z_i S+bar(D_i)+theta_i v,
               C_j=S W_j+F_j,       theta_i=gamma_i+M lambda_i. (P2)

In particular there is **no D-box on the Y coordinate**.
Read M T_i-R_i W_j-Z_i C_j by the same interval. The only extra
error is -theta_i r_j. For |lambda_i|<=H, using M p=Q its lift
is at most G0(H+p D)+M H^2=o(Q). The dimensions and bit cost
are as in Q90 up to one more coordinate. This also handles
random lambda independent of the other coins within those bounds.

For any specified vector c of small integer offsets, define
AUG(lambda,c) by taking Z_i from responses a_i t+eta_i-M c_i,
with u=G^T(t;-1), and changing C_j to S W_j+F_j+u r_j.
Thus Z_i u=M c_i-eta_i. Only the same one extra direction
is present even for a dense c. There is a joint comparison

    AUG(lambda,c)  versus  N(lambda+c)
       at cost <= b_sel + I B/G0.                               (P3)

Indeed set S'=S+u v. The changed columns are exactly S' W_j+F_j
and the row coefficient of v becomes

    theta_i+Z_i u = gamma_i-eta_i+M(lambda_i+c_i).

Translate gamma by the small eta conditionally, then use b_sel
to restore uniform Z. In this last step S' is independently
uniform, Y and v are generated together from known coins, and
there is no remaining use of t or eta. The challenge receives
only standard postprocessing. Neither a uniform-law claim for
r given Y nor independence of Y and v has been used.

Two consequences distinguish actual insertions from an open one:

1. With lambda=0 and c=0, (P3) inserts a full private rank-one
   field along a noisy **zero** selector in the actual N(0).
2. With lambda sampled iid from H-boxes, call the issuer wide.
   For any fixed |c_i|<=1 the wide N and wide AUG are within
   b_sel+I B/G0+sum_i |c_i|/H by translating lambda. Hence even
   a single pivot, or any fixed subset with the same correction
   r, can be inserted for this issuer at negligible cost. At
   the output the new term is -(M c_i-eta_i) r_j; its lift is
   <=M H+B(H+p D). This is a genuine insertion with correlated
   side data, since the *same* private r occurs in Y.

## 4. Selected spelling and the endpoint distinction

**Proved.** For the narrow law N(e_a) there is a direct spelling
switch with no selector comparison. Take b=b0-X_a with b0 fresh
uniform, let v0=(b0,-1). Now

    Y_j=b0 A_j-(X_a A_j+r_j),
    R_i=M 1[i!=a] bar(X_i)-Z_i S+bar(D_i-gamma_i X_a)
         +(gamma_i+M 1[i=a]) v0.                               (P4)

Translate the D_i boxes to remove -gamma_i X_a. Translate h,l
as in Q90 to substitute the common T_a-(p/2) f_a for X_a A in
Y. Recompute W and C from the translated Y, not from an old
copy. Nothing now needs X_a. The cost on the two spellings is

    b_raw + 2 ( I d G0 p/D + J (E0/H+(d p+3)/D) ).              (P5)

The same proof with (P1) instead of r removes the J term for
that redesigned law. The raw comparison includes all other
records on the same public parameters. No primitive ever has
to supply v together with an extra value of its own secret.

In particular (P3) proves a spelling comparison for narrow
AUG(0,e_a) via N(e_a). But the wide insertion does **not** give
this for a wide AUG: in (P4) a further M lambda_i X_a would
occur on the other rows. It is not charged to the D-boxes.
Equivalently, on the narrow side the only change between N(0)
and N(e_a) is **one row addition M v** in (P2), with no pivot
in the column algorithm, no change to Z and no change anywhere
else. I have not proved this last change. No bound on it is
assumed. This is a different pair of endpoints than Q90.

## 5. Removing the dense selector block for a prescribed set

**Proved compressed version.** For s distinct specified rows
b_1,...,b_s take independent v_t=(b^(t),-e_t^T) of length d+s
with uniform first d coordinates. Use W=(A;Y) with s extra rows
Y_t=b^(t) A-r_t, each r_t from (P1) at b_t. Let S have k by
d+s entries, with k unchanged, and use

    R_i=M bar(X_i)-Z_i S+bar(D_i)+sum_t 1[i=b_t] M v_t,
    C=S W+F.

Here bars append s zeros. The gamma terms can be **omitted**
because there is no need to perform (P3) for this fixed set.
All selected read errors M e_ij cancel exactly. In (P4) for
target b_t the gamma term is now absent, Y_t is exactly
b0 A-T_(b_t)+(p/2) f_(b_t), and all other Y rows use their own
known tapes. Thus this comparison costs just b_raw, without
box translations. There is no need for the other rows to be
selected or to share a spelling. The set must be fixed before
publication, not chosen after seeing it.

Do not store the I by s right part of R literally. It equals
-Z S_right minus the public scaled incidence matrix; publish
S_right and that fixed row map instead. Recompute the right
part when needed. This is valid in (P4) because S is **not**
translated at all in this switch. No such release of S_right
is used in (P3). One can simplify further: set S_right=0,
so only the addressed Y_t is required in the read, with
zero on rows outside the set. In fact for each selected row
the first d residual coordinates use M b0 instead of M X_i;
the Y_t term implements its exact compensating value.

Total extra storage is O((I+J+s J) poly(n)) bits, without an
I s block. The reader can select Y_t by a fixed scan over
the s J pairs of addresses, gated by mutually exclusive
equality tests. The remaining lookups and arithmetic have
the Q90 price, giving (I+J+s J) 2^o(n) whole-product letters.
For balanced I,J this is a layout and proof simplification,
not an exponent improvement over printing the selected truth
rows. It is valid also at s=0. Taking s=I would still exceed
the intended price. The wide comparison in Section 3 instead
moves one shared correction for arbitrarily many named rows
at (I+J)2^o(n) cost, but does not permit independent spelling
changes at all those rows.

**Verdict.** Q90's two positive endpoints and their separation
check out. The exact rank-one move, deterministic lift and
compressed fixed-set variant above are constructive partial
steps only. There is no unrestricted comparison B conclusion.
