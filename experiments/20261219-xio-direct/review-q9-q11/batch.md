# Batch audit and a binary alternative across columns

2026-12-20. **Keep, partial.** December B, [plan](../plan.md):10-25.
I checked [batch](../binary-route/batch.md) against [Q17](../rectangle.md),
[Q18](../plain-linear.md) and the [Q9](../common-affine.md) interface.
The conditional batch argument works. I do not have (B7) in general.
Sections 2-4 below give a different, explicit joint publisher: no
carries, programmed axes or new premise. It is exact for a restricted
case, and reduces general use to a public linear span test. In
particular, **private choices of collision-free hashes need not be
published** if their selectors have a suitable common span.

## 1. Internal audit

* **Proved.** Lines 22-63: take Z=[A|y] (not the Q17 matrix called Z).
  Then Z v=e*, and M'=M+v c cancels the entire change of K0.
  Translating E by -e* c fixes P; conditional on the common data
  the old M,E are independent fresh coins. The error and interval
  bounds hold with the stated factors, including signed c and
  half-open boxes. In (B2) the exponent margin is at least
  3l/8-O(n). The claim is for the batch, not arbitrary Q18 calls.
* **Proved.** Lines 76-123: (B3) cancels the changed integer coefficient
  times Delta exactly. The nonsparse refresh charge follows by summing
  over r0 L^2 entries. In (B4), the first difference is
  v[sigma wW + h - (y-w)W] and the second is (r-Vx)w. The map on
  x,y,M0 is triangular and bijective. The 2 v w W term on positive
  insertion must be kept. For signed aggregate steps, deletion is
  the inverse insertion of the opposite sign. Couple the common
  **remainder** of the shares, not the two different totals.
* **Conditional on (B7).** Lines 127-225: the second unmarked draw
  need not preserve r,h, just the inputs to the common table rule.
  It moves them by -C times the two unit vectors, invisible modulo
  2^(8l). Its law costs <=2 L R0/R1 even jointly with the programming
  data. Use the same rule coins. Hence a union bound, not independence
  of the two successes, supplies the differences representing e,f.
  With lambda=0 or 2, lambda Delta vanishes, and
  lambda (Vv)(wW)=lambda C p_s f + lambda e(wW).
  This gives (B8), with both coefficient translations bounded by
  12 C 2^(8l). Choose representatives on success before sampling
  E1,E2; no issuer-side decomposition is needed. Equal image makes
  the entire uniform coset laws equal. For the pivot sampler track
  column operations as a change of variables: if R Phi S is diagonal
  and z is in its kernel, emit S z. Row operations need no undoing.
  On refreshing d,g regenerate the marked transcript, not keeping
  r,h fixed. No independence across answers of the same slot is used.
* **Price and loss.** Lines 153-160, 217-242: r_i<=L^(1/256),
  p=O(L^(1/512)), so 4^(64 log2(p+r1+r2+2)+O(log n)) is at most
  poly(n) L^(1/2). Sum all dot products in parallel. Each factor is
  a lookup on at most one local axis, even the entries of the masked
  tuples. The arithmetic bound is deterministic. In Q17:291-303
  replace 2L L0 eta by zero, r L R0/R1 by 2 r0 L^2 R0/R1, and
  the per-step parentheses by 2 nu + 4 L R0/R1 + (B9); use r0
  for rank. Require nu negligible in N uniformly in the point,
  averaged over the programmed axes and fresh slot/rule coins. The
  numerical terms absorb all the stated polynomial multiplicities.
* **Carries.** Lines 246-287: the lifts in (B10) are exact. For
  instance k=floor((c0 H_low+U/2)/U) componentwise, using signed
  floor, U=2^(8l); the half-way case is excluded. On **supplied**
  operands one can indeed implement k as a short program. Use a
  signed accumulator of 8l+ceil(log2(t+2))+3 bits for the selected
  shifted low rows, the h term and the rounding constant. Arithmetic
  right shift by 8l gives k. With t=1+8l p the same carry-save
  estimate costs poly(n) L^(1/4) above a one-axis lookup, and
  similarly for j. But the selected digits in this program are
  digits of y (or x), changed by (17.9). A bound on the program
  length is not equality of the published instruction choices or
  a common linear basis. I have not used these private programs
  as if they were common. The negative-insertion residual in the
  note has the correct minus signs.

## 2. A binary joint publisher

**Proved for the test below.** Go directly to Q9 (9.1)-(9.2), on
the Q17 dimensions. Write H for the Q9 binary dictionary of height
rho, not the slot basis. In a bucket of B=L^2 rows indexed by (s,t),
let S_j be its L by L flag matrix at outer column j and let

    Y_j(s,t) = S_j(s,t) + sum_a U_a(s,t) H[a,j].

Here and below arithmetic is over F2. These Y are the actual bit
tables to be delivered, not (17.4). Generation may compute them all.
Publicly fix a family of colorings of the B positions, independent
of j. For coloring h and color c let

    A_hc(s,j) = sum_{t: h(s,t)=c} Y_j(s,t),
    D_hc(t,j) = sum_{s: h(s,t)=c} Y_j(s,t).

Publish these projections of **Y**, not of the flags. Let E be a
fixed binary dictionary on j containing the constant one, of height
e0. Augment H by a constant one. Form the public dictionary K of all
pointwise products E_i H_a H_b. Repetitions are fine. Use the
following linear map with coefficient variables X,Z,Q:

    sum_{h,c} [ A_hc(s,j) X_hc(t,j) + Z_hc(s,j) D_hc(t,j) ]
      + sum_w Q_w(s,t) K_w(j).                                      (1)

The test is simply membership of the complete Y in this image,
one system per bucket. Use public deterministic elimination and the
first solution with free variables zero in fixed pivot order. Equally,
one can mask any solution by a uniform kernel element as in (B6).
Everything used to find the canonical solution is a function of Y
and public data. A failed test can emit a common dummy. Thus even
**failure** is identical on (9.2); no comparison need condition on
successful solving. This public system only represents already
available output bits. Neither the old U nor any other private
spelling is a requested solution.

For a sufficient criterion let a_hc,b_hc be the projections of S
in place of Y. Suppose, separately in each bucket, that there exist
selectors lambda_h in the span of E with

    S_j = sum_h lambda_h(j) sum_c a_hc(:,j) b_hc(:,j)^T.             (2)

In particular one can select a coloring separating the support
of S_j: each occupied color then contributes exactly one matrix
unit. The selectors can depend on all flags, and need not agree
across two representations. They are never issued.

To prove membership put R=A+a and T=D+b for each h,c. Every row
of R,T as a function of j is in the span of H, by linearity of
the fixed-color projections of U H. At each j, suppressing indices,

    a b^T = A b^T + R D^T + R T^T.

The first two terms times lambda_h fit the free X,Z fields in
(1), since the coefficient is arbitrary on the **opposite** axis
and j. The last term times lambda_h fits K, with coefficients
depending only on s,t. The original U H is also in K. This proves
the test passes. In particular with one color and E=1 this works
on all columns with zero or one flag. More generally, it suffices
that in each bucket one member of the **already fixed** family
separates all its columns. The working member need not be identified
publicly. Do not choose the family from the flags.

## 3. Price and an explicit allowance for collisions

Let F be total colors summed over the family. The literal A5 price
across buckets is at most

    poly(n) [ (I/B) M L F + (I+M) e0 (rho+1)^2 ].                  (3)

For each h,c the two lookups of a product are parallel on
(bucket,s,j) and (bucket,t,j). For each w, Q uses the full row
and K only j. Precompute K once, not once per bucket. Use balanced
address equalities, constant-cost Boolean products, and linear
parity by conversion to a common double swap and back to the fixed
5-cycle. These are whole products, identity on false, rightmost
first. There is no rho-fold expansion on a projection lookup. All
linear systems have size polynomial in N. For example F=poly(n),
e0<=2^(b/4) and rho<=2^(b/32) leave a fixed saving in log length
relative to IM, since log2 L=Theta(n). More generally take
F<=L^(1-gamma) and e0 (rho+1)^2<=2^((1-gamma')b) for fixed
positive gamma,gamma'. The Q9 decoder still costs 2^o(n).

Here is an unconditional sufficient case beyond singleton columns.
Use a polynomial family of colorings separating **every** set of
<=P=n^2 positions in at least one member. For example pad the m
position bits into coefficients in GF(2^z), with 2^z the least
power of two above P^2(m+1). Color by polynomial evaluation, one
coloring per field point. Distinct positions collide at fewer
than m+1 points, so the pair union bound suffices. Both family
size and color count are polynomial in n.

Suppose in each bucket at most T0 columns have >=2 flags and
none has >P. Use E of height <=1+T0 ceil(log2(2M)): assign
distinct field points to columns in a binary field of that bit
degree, and take every binary coordinate of their powers of
degrees 0 through T0-1, plus one. On any <=T0 columns the span
gives arbitrary binary labels: interpolate there over the field,
then apply a binary linear functional taking 1 to 1. For all
but the first coloring choose selectors giving the desired
one-hot choices on those columns. Set the first selector to one
plus the sum of the others. On every other column **all**
colorings work and the selector sum is one. Thus (2) holds
without exposing the exceptional set. T0=0 needs only E=1.

## 4. Gap for unrestricted Q9

**Unresolved.** Neither (2) within budget nor direct membership
in (1) follows here for general honest Q9. For instance two
flags on opposite corners in a single color give all four
corners in the projection product; low load alone does not
justify that product. For a fixed bucket the Q10 estimate gives
an expected number of multiple-flag columns at most
M binom(B,2) d^2 B^(-8), of order at most M B^(-6) for fixed d.
This estimate alone does not give the needed T0 bound in (3):
even rho can include k=B^8 rows. Nor can one expose a separate
successful hash index for every column as common data.

The precise remaining task for this route is to prove high
probability of the **public** span test for honest Q9, with some
priced family and dictionary, or construct another such map. In
Q9:219-242 the comparison of the two equal tables would then
be exact even on failed solves; simultaneous honest failure
still needs a negligible bound before the final verification and
fallback. No hypothesis about the test or the carries is added.
