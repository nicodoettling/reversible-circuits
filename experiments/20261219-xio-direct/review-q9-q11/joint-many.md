# Many changes, one completion block and a weak phase estimate

20 December 2026. [Checkpoint](joint-many-checkpoint.md),
[joint bases](joint-bases.md), [Q98](../slot-amplification.md),
[Q29 Section 2](../shift-bit.md), [December B](../plan.md).

**Partial, unrestricted transfer.** The following deals with all
I rows together. There is no invocation that prints a missing
J-entry row as part of the proof. Instead each free block supplies
one estimate, with an independent offset on its source. In *any
nonempty subset* of locally changed blocks one can carry out the
full spelling comparison using just the ordinary source inputs.
This is the new step beyond the fixed pivot in joint-bases. One
does not have to prove a comparison for correlated completions.

As a consequence, a one-bit estimator can suffice with a constant
average phase correlation on independent plaintext lists and an
inverse-polynomial-in-n comparison gap on a separate pair of
lists. A higher precision option needs only a constant comparison
gap below 1/2. Neither rate pair is proved for a short estimator.
The numerical comparison below is a target for an algorithm, not
a cryptographic premise. In particular this is not yet a full
all-row publisher of the required length.

## 1. Single free-block task

Use N=2^n, n/4<=h<=n-3, I=2^floor(h/2), J=2^ceil(h/2),
q=2^ell, ell=2 ceil(n^4/2), Delta=q/2, B=2^(n^2), d=n^C as
in Q29. A box of width W is uniform integer on [-W/2,W/2).
Use Z/q with ordinary small lifts for boxes and bits. Set

    r=(d+1)ell,   k=r+4 n^2,   w=k+r,   chi(y)=exp(2 pi i y/q).

Write [G;g] for the binary gadget with d+1 output coordinates:
G acts on the first d ell bits and g on the last ell. All draws
are independent except where specified. Take m even, polynomial
in n, with m<=4 n log2(n+2) eventually; free positions are
s=1,...,m. Put W_s=B^(6+4s), so W_m=o(q) with ample slack.

One common bounded poly(N) printer gets **only**

    L: I by w residues,    h_j=(z_j;c_j),  j=1,...,J,

where z_j has k box coordinates of width B and c_j is r bits.
It prints b whole-product bit programs on (i,j), encoding
v_ij in [0,2^b) and hence the phase F_ij=exp(2 pi i v_ij/2^b).
For b=1 this is simply a sign. Use a public total length cap Pn,
valid five-state products (identity or a fixed 5-cycle, rightmost
first) on every honest tape, and bounded total conventions. We
only need b=1 or b=O(log n). Standard constants and literal
address tests are counted. The printer gets no second input or
mode, V, x, H or numerical openings.

**Utility:** take L iid uniform, all z_j fresh boxes, all c_j
iid fair bits, and i,j uniform. The requested score is

    | E chi(L_i h_j) conjugate(F_ij) | >= delta.                (1)

This is one complex mean, not a rowwise guarantee. Its phase need
not be known. The same printer is used at every free position.

**Comparison:** independently draw uniform x of size I by d and
H of size d by w, and E of size I by w with B-boxes on the
first k entries per row and B^4-boxes on the rest. In the first
law use h as for utility and L=x H+E. In the second, for one
fixed row a and one s, make just the following changes:

    L_a <- L_a + [0 | g-x_a G],
    g c_j <- x_a G c_j + xi_j,           xi_j a W_s-box.       (2)

The second line means fill the last ell bits by the standard
decomposition, keeping the top d ell bits. In *each* law set
V_j=H h_j with that law's columns. Compare

    (x, V, complete printer output).                            (3)

In particular V is not held numerically fixed under this
description of the draws. The gap beta_s is the actual Boolean
gap at enlarged nonuniform poly(N) sizes, uniform over a. Neither
the h list nor L is given out separately. This distinction is
necessary: unlike an erasure estimate on individual responses,
the gap here is for the simultaneous printed object.

Here are two sufficient regimes under the ordinary Q29 inputs.
All asymptotic bounds are uniform at the enlarged sizes.

* b=1, delta a known positive constant and beta_s<=n^(-c) for
  some fixed c>0. Take m even of order n/sqrt(log(n+2)).
* b=O(log n), delta>=1-O(1/log^2(n+2)) and beta_s<=1/2-c
  for a fixed c>0. Take m even of order n log(n+2).

In either case the resulting scalar length is at most

    (I+J+Pn) 2^o(n).                                           (4)

Thus a fixed positive saving on the whole free-block printer
would suffice. The second regime is for phases, not signs.

## 2. The joint construction before voting

Use the Q29 raw record with public A_j,T_i(j), private uniform
source rows X_i, and

    T_i(j)=X_i A_j+Delta f(i,j)+e_ij,   |e_ij|<=B^2.

For the proof use the following exact free-block sampler at each
position s. Suppress s in its fields. Draw x as above and

    U uniform d by k,   S iid bits k by r,
    H=[U | G-U S],      h_j=(z_j+S c_j ; c_j),
    V_j=H h_j=U z_j+G c_j,     L=x H+E.                       (5)

Use free boxes z_j and bits c_j. The front entries of h_j in
this sampler can be outside the B-box; take the printer total
on these inputs, with a fixed default if necessary. Here and
below bit-product validity on any exceptional input can also be
enforced by a bounded check and a fixed default before use.

In a changed free block at a take b0=x_a U+E_(a,front), fill the
bottom bits as in (2), and replace only its selected label by

    L_a = [b0 | g-b0 S + E_(a,tail)].                          (6)

Use a fresh uniform XOR renaming of rows and columns just inside
each print call, and undo it on the addresses of its products.
This takes only literal substitutions. For the proof return
only (3), with the renamed program specialized back. The
comparison bound for renaming follows by conditioning on the
renaming, using the corresponding target row and reindexing x,V.

For either law the difference from the corresponding experiment
in Section 1 before renaming costs at most

    tau = k J r/B + (r/2) 2^(-2n^2) + r k B/B^4.                (7)

In (6) first remove -E_(a,front) S by translating the independent
tail boxes conditional on the other coins. This gives exactly
the L of (2) as a function of H,x,E. In both laws translate z
to remove S c in the front; c does not use z, even in (2).
Always recompute V from H,h. Now S occurs only in H. As in
joint-bases Section 3, at fixed U the mean collision probability
for one binary projection, averaged over U, is <=q^(-d)+2^(-k)
because each nonzero difference has a unit entry. Cauchy-Schwarz
and telescoping the r columns give the displayed middle loss.
Thus the free records have gap <=beta_s+2 tau. This comparison
does not need any raw input.

Use independent free records, and let sigma_s alternate +1,-1.
The following is postprocessing of just those records and fresh
raw and auxiliary coins. Put

    o_s = X-x_s,       V_0j = A_j - sum_{s>=1} sigma_s V_sj.

Generate one more block, numbered zero, as (5) with x_0=X,
but force G c_0j=V_0j-U_0 z_0j, keeping its last ell bits free.
Take sigma_0=1 and o_0=0. Use the actual L_0,h_0 of this block
directly without a printer. Issue the raw record, the free
programs, their V_s and o_s, and L_0,h_0. Do **not** give out
x_s. The scalar calculation uses the angle

    Z_ij = T_i(j)-L_i0 h_0j-sum_{s>=1} sigma_s o_is V_sj.       (8)

Here L_is and o_is denote row i of block s. The next two sections
prove the spelling comparison and utility separately.

## 3. Every nonempty activation pattern works

Fix a target a and a nonempty set of changed positions in the
independent free product. Take t the **largest changed index**.
The following is a bound on the signed spelling gap on the
complete issue, not conditional on any printed output. In this
argument return to the exact laws (5),(6), not their statistical
approximations.

First generate all o_s independently uniform instead of x_s,
and set x_s=X-o_s. At fixed raw coins this is the same product
law. Conditional on the U,z data, the top d ell bits in all
blocks are uniform subject to one sum constraint

    sum_{s>=0} sigma_s (U_s z_sj+G c_sj) = A_j.

Any one block completes the constraint uniquely, since its sign
is a unit. Thus use t instead of 0 as the dependent one. Sample
bottom bits only after this step, using their respective laws.
In particular all other changed positions have **independent
uniform** D_sj=G c_sj from the free top choices, conditional on
the original raw data and independent of their U_s.

At a real endpoint write Y_j=T_a(j)-Delta f(a,j) and, for s!=t,

    K_sj = L_as h_sj + o_as V_sj = X_a V_sj + e_sj.

The following are bounds on integer lifts:

    |e_sj| <= C0=(k+r) B^4(B+r)              if unchanged,
    |e_sj| <= C0 + W_s                       if changed.

Indeed (6) cancels b0 S c, leaving b0 z + g c + E_tail c.
Only one bottom-bit draw is now changed in law per column,
namely at t. In place of the old bottom residue of (2) use

    sigma_t (Y_j - sum_{s!=t} sigma_s K_sj)
                  - o_at V_tj - b0_t z_tj + xi_tj.             (9)

The top constraint and the formula for b0 show that the
displacement from x_at G c_tj+xi_tj is

    sigma_t (e_aj - sum_{s!=t} sigma_s e_sj) - E_at,front z_tj.

It does not use xi_tj. In particular V_tj needs only the top
bits and z_tj. Translating those fresh boxes costs at most

    rho_t = J ( B^2 + (m+1) C0 + sum_{s<t} W_s ) / W_t.         (10)

All columns, programs, and other uses of the chosen block are
recomputed with the new bottom bits. The largest-index rule is
important: (10) would not be a small bound for many preceding
changed blocks of the same width. Here rho_t is negligible in N
uniformly, since C0<=poly(n) B^5 and W_(s+1)/W_s=B^4.

Now there is an ordinary source simulation of the **whole**
modified issue. Here are the details to keep the required
independences explicit:

* In every unchanged block, including 0, the bits are now free.
  Drop S_s c_sj and replace H_s by a uniform matrix as in (7).
  There is no tail change in these blocks. The dependent top
  equation and (9) use the resulting V_sj=H_s h_sj and K_sj,
  not old copies of the generating data. This costs <=(m+1)tau.
* For an unchanged block the columns of H_s are additional
  independent public columns for the selected raw source. Use
  its ordinary noisy labels, subtract o_as H_s, and use fresh
  extra tail noise to get the B^4 width as detailed below.
* For every changed block keep S_s. The columns U_s are fresh
  ordinary columns. Their source labels minus o_as U_s are
  exactly b0_s. No ordinary column supplies a product involving
  S_s; the printed tail is computed from b0_s by (6).
* For changed s!=t also take the J independent uniform D_sj as
  ordinary public columns. Their bits are exactly the free top
  digits. Their noisy source labels minus o_as D_sj give the
  bottom residues after enlarging the noise to W_s. At t neither
  D_tj nor such an additional source response is needed; compute
  the top constraint and (9) directly. There is no circle of
  dependencies in these instructions.

Enlarge a B-box label to width W by adding a fresh W-box;
compared with just a W-box this costs <=B/W in TV. Thus all
additional charges per endpoint here are bounded by

    eta = (m+1) r B/B^4 + m J B/W_1.

Use Q29 (29.3) with at most (m+1)(w+J) extra source columns.
In particular at the first vertex comparison concatenate these
columns with the original outgoing columns and use only their
supplied responses plus the known shifts; after replacement
they are just fresh uniforms. The intermediate steps evaluate
Y_j from the current raw data and common truth. Regenerate
other rows on the supplied matrices with their known coins.
Nothing else in this simulation needs the selected X_a, and
no comparison is invoked after conditioning on a noise event.
Undo at the other endpoint. The uniform bound for every such
mixed product is therefore

    alpha = b_raw(extra) + 2 [ max_t rho_t + (m+1)tau + eta ].   (11)

Take the maximum ordinary charge over the displayed sample
budget and the enlarged nonuniform poly(N) sizes. This includes
the whole output computation, not a product of marginal bounds.

## 4. Comparison for the actual all-honest product

The inputs to the postprocessing (8) are **independent** laws of
the form (3) at the point where Q98 is used. The correlation
through X, the offsets and V_0 is produced later. The free records
do not include any old endpoint masks, unissued data or coins of
the completion. This is why a comparison with x,V retained is
the useful one. Retaining those two arrays for the proof is not
the same as publishing x in the final program.

For clarity, let mu_s,nu_s be the exact free laws (5),(6) with
the prescribed print and return convention. Put

    r0 = 2 max_s (beta_s+2 tau).

For t<=m use the signed product of mu_s-nu_s at the first t
places, and honest laws elsewhere. Q98 (98.2)-(98.3) applies
also to distinct factors: take a separate signed approximant
of mass norm <=r0 for each factor, telescope over positions,
and fix the other strings as nonuniform advice. Each signed
factor has total absolute mass <=2. Take postprocessing total
on all strings with the fixed shape. For tolerance e>0 and
the corresponding enlarged test sizes, the all-honest gap is
bounded by

    (2^t-1) alpha + 2 r0^t
        + 2 e sum_{j=0}^{t-1} 2^j r0^(t-1-j).                  (12)

Indeed every term of the expansion other than the all-honest
one has (11). The final two terms use the signed product bound
once per spelling. This is not exponentiation of an ordinary
computational gap without the signed approximation argument.

For the first regime use t=m. Then 2^t=N^o(1) and r0^t is at
most exp(-Omega(n sqrt(log n))). In the second regime use
t=ceil(C_A n)<=m for each desired exponent A, choosing C_A so
that r0^t<=N^(-A-2) eventually. In both cases choose dyadic
e<=N^(-A-2)/(t 2^t) with 1/e polynomial in N for that A.
The ordinary charges are negligible in N at each of these
sizes. There is no 2^m loss in the second regime. This proves
negligibility for one row under the respective printer bound.

**Average over scales suffices.** In both regimes one can
replace the bound on every beta_s by the same bound on their
arithmetic mean. Take the t smallest gaps at the enlarged
size, instead of the first t, in the proof only. For each
such s use r_s=min(2,2 beta_s+4 tau) in Q98. Replace r0^t in
(12) by the product of those r_s, at most
(2 avg_s beta_s+4 tau)^t by AM-GM. The tolerance charge
is <=2 e t 2^(t-1) since every mass norm is <=2. Section 3
uses the largest *index* actually changed in each pattern,
not the order of the gaps. A test given uniform s and the
target row chosen as a function of s can combine worst-case
tests with their signs fixed separately using polynomially
many advice bits in N. The algorithm need not compute any
gaps or selection.

## 5. From weak observations to exact output

First consider the exact honest free draw (5). For one fixed
original address define

    mu = E chi(x_i V_j) conjugate(F_ij),

including the independent XOR renaming and its undoing. Its law
and mean do not depend on the address: before renaming the rows
and columns are exchangeable, and the presented address is
uniform independently of the renamed array. The magnitude of
mu is at least delta minus a negligible term. To verify this:

1. Replacing x_i V_j by L_i h_j costs at most 2 pi C0/q on
   each tape by the phase Lipschitz bound.
2. With this latter score, neither x nor V is used outside
   L and h. Pay <=2 tau for the free-block change of law in
   Section 2. Now H is iid uniform, independent of h.
3. Use the ordinary d-dimensional comparison separately for
   each x_i on H, with w columns and B-boxes. Regenerate the
   other rows on the supplied H and add wide tail boxes with
   the same error accounting as before, also for the uniform
   branch where addition preserves uniformity. This gives
   independent uniform L with error in the complex mean at
   most

       4 I (E_d(w;B)+r B/B^4) + negl(N).

   For instance take the two real components separately,
   map to [0,1] and approximate the phases to 2^(-n^2).
   This only invokes the ordinary bound on a known score;
   no estimate on a conditional population is needed. It
   gives exactly (1) at the uniform end. The absence of x
   and V in this utility step must not be copied into (3).

On the honest record form a randomized sign with conditional
mean approximating

    Re [ chi(Z_ij) product_s exp(-2 pi i sigma_s v_sij/2^b) ].  (13)

By (8), Z_ij equals Delta f(i,j)+sum_s sigma_s x_is V_sj
up to error of magnitude <=B^2+C0. This bound holds even
though the completion is dependent. Discarding that phase
error costs <=2 pi (B^2+C0)/q. The remaining factors in (13)
are independent across s, with half the means mu and half
its conjugate. The expected sign times (-1)^f is therefore
at least |mu|^m minus the indicated error and approximation
loss. This is why a single unknown phase, or a negative
individual correlation, needs no calibration data in print.

Take a known lower bound delta as in Section 1. In both regimes
delta^m>=2^(-o(n)). Use a dyadic lower bound v<=delta^m/4
of the same order. For (13) use the residue

    Z_ij - (q/2^b) sum_s sigma_s v_sij

and retain O(log(n+2)+log(1/v)) leading bits with enough fixed
slack for cosine error <=v/4. Use a dyadic probability table for
the sign with additional mean error <=v/4, using one uniform
threshold tape per complete record, shared across the addresses.
The table has size 2^o(n). It can for instance be generated by
bounded rational Taylor approximation on [-2 pi,2 pi] with
polynomially many terms and bits, using the arctangent series
in Machin's identity for pi. Clip to the probability interval.
The same method gives the precision used for the proof scores.
Thus each address has mean gain >=v eventually. This use of
negligible errors is valid also after taking the power m since
both means have magnitude <=1 and m is polynomial.

Use an odd number >=16 n^2/v^2 of independent complete records
and take majority. The error at any one address is <=exp(-8 n^2)
by the bounded-sign tail bound; union over <=N addresses.
No independence between addresses is needed. Compile and check
the full five-state outputs at every address, using Q29's
direct exact formula conversion on any failure, with public
fixed padding. Only the two actual endpoint failures are
charged in comparison, not failures on intermediate records.
Before this fallback the test takes the complete outputs, not
just their bit predictions. Telescope (12) over I row changes
and the independent complete repetitions and calls.

All nonprinter tables in a record have (I+J) 2^o(n) bits,
including the offset rows o_s read by direct scans. Arithmetic,
phase rounding and the summations of polynomially many terms
use polylog(n) depth above the scans and printer products.
The small cosine table is a disjoint scan using 2^o(n) copies
of computed bits. Majority of 2^o(n) results uses o(n) depth
by parallel carry-save addition and final comparison. Counting
all inverse copies, literal address tests and Q29's raw depth
gives (4). Generation is bounded poly(N) including all checks.

## 6. What this does and does not provide

There is a direct long implementation: print all rounded L_i h_j
phases, using independent uniform rounding dithers in a bin of
width q/2^b. In a sign implementation take the leading bit with
a common public quarter-turn offset if desired. The one-bit
utility needs a fixed phase convention: without an offset the
mean sign at a uniform phase is the triangular interpolation of
+1 at zero and -1 at a half turn. Its first complex coefficient
is 4/pi^2 (integrate the two straight segments), up to O(1/q)
on the integer grid. The same bound in (1) loses at most
2^(1-k-r) from all-even h, since otherwise the dot with a
uniform row is uniform. In the higher precision case circular
error <=2^(-b) gives real part >=1-2 pi^2 2^(-2b).

For the comparison of this long implementation, in either law
the contraction differs from x_i V_j by a lift of size at most
C0+W_m, by (2). Replace the dithered table by the same rounding
of x V at cost <=I J 2^b (C0+W_m)/q per endpoint. Also (x,V)
has negligible gap to independent uniform values in both laws:
in the exact free generation it is precisely that law since the
top bits are free and V=U z+G c. Apply (7). No high-dimensional
primitive or extra comparison is used for this example. Its
literal price is still I J times polynomial overhead.

The short implementation remains open. What has changed is that
the private correction may occur in **many** blocks, with a
proved joint simulation in every nonempty case, and the price
question can be asked for a single approximate sign on average
rather than an accurate table of all missing contractions. There
is no general method here to turn the erased marginal alone into
that short sign program.
