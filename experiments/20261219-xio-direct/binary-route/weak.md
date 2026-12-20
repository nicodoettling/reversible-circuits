# Weak line readings by sampled checks and repeated nullspace masks

2026-12-19. Independent author argument under the [December plan](../plan.md).
**Keep, partial.** Target: the honest binary affine step of
[Q15](../resilient-shares.md), using [Q14](../vanishing-cover.md)
and [Q12](../square-switch.md). This changes the coefficient release
itself. There is no cover call in the main construction.

* **Proved:** short bounded issuance with o(1) total variation for
  the entire programmed-square switch, including the actual inner
  array and the public matrices. This uses the given representations
  on the respective sides, not access to both at issuance.
* **Proved:** a low-cost reader combines views even if only one
  determines a requested bit. Its accuracy reduces to a question
  about spans of public feature columns on honest data. An
  exponentially small chance of spanning per view can suffice.
* **Unresolved:** sufficient span coverage on the actual unrestricted
  template family. Section 5 gives a restricted theorem, not a
  claim that the general Q15 family satisfies it.

## 1. Parameters and two supplied expansions

Use N=2^n, n/4 <= h <= n, a=floor(h/2), b=h-a, I=2^a. Use
Q15's original fixed locality d, m=floor(b/(512(d+1))), k=2^(8m),
Q=2^floor(m/2), B=Q^2 rows per square, J=I/B, P=floor(m/2^20)
parties. M=2^(b+o(n)) counts outer columns and M' is the padded
power-of-two number of inner columns, at most M 2^(12P+O(log n)).
Use D=64, R=127. Work eventually with Q>=R. The honest and
programmed distributions are unchanged. Fix the party inputs
*before* issuer coins. All claims below are uniform in those inputs.

In the selected square denote its inner encoded bits by G_ij. The
common dictionary H has r=O_d(k^d) rows, including the B relative
pad blocks. Write the supplied binary representation as

    G_ij = u_i H_j + E_ij.

On the ordinary side use Q9's actual coefficients and flags without
list truncation. On the programmed alternate side, the appropriate
pad coefficients (theta_i,1) and flags Z_ij give exactly the same G
by (12.2). All operations below use the current side's own tuple.
Use bounded direct bit arrays for these inputs at the compiler;
in particular there is no flag-dependent cap or abort in this step.

One view uses the R line partitions of [the binary report](report.md)
Sections 1-2, on the square F_Q^2. The slopes can be randomly chosen,
independently of **all** data, without replacement. For a bounded
dyadic rule one can, for example, uniformly translate a public list
of R distinct slopes by a single field element. Use the same rule
on both sides. Publish the XORs C of the true G along each line
for every column. For row i let C_iv(j) be its incident XOR at
slope v, and a_iv the sum of the coefficient rows on that line.
The same expansion as (1) of the report gives

    T_i(j) = u_i H_j + Maj_v(C_iv(j)+a_iv H_j)
           = G_ij + F_i(j),
    F_i(j) = Maj_v XOR_{w != i on the v line through i} E_wj.       (W1)

The other points are disjoint between directions; the target's
own flag complements all votes together. Majority of 127 bits
is their degree-64 elementary symmetric polynomial in F2, since
binom(s,64) mod 2 is the 64's bit of s for 0<=s<128. With
phi_i(j) the public column of all squarefree products of total
degree <=64 in H_j and the R incident C bits, expand the *supplied*
formula to obtain w_i with T_i(j)=w_i phi_i(j). No selected
representation is computed from its readings.

At a fixed inner column, conditional on the common ordinary seed
matrix A0, the ordinary flags in different rows are independent
and each has probability <=d k^(-1/2), because a public dependency
set must contain a perturbed light input. Use raw flags; do not
condition on H,G,V or on success in any other column. For the
alternate use the actual independent Z draws. In either case,
even for any fixed chosen slopes,

    Pr[F_i(j)=1] <= p0 = binom(127,64) ((Q-1)d k^(-1/2))^64
                         <= C_d 2^(-224m).                         (W2)

This uses independence only between disjoint groups of other rows
at a single column. There is no product bound across columns.

## 2. New release and complete comparison

Choose independently in each square

    V0=2^floor(m/256) views,    s0=2^(220m) checks per view,
    L0=n^2 independent masks per coefficient row per view.

In each view draw s0 inner column indices uniformly with replacement,
independently of the data and slopes, shared by all rows in that
square. Write A for this list. Repeated indices are harmless. For
each i publish L0 independent vectors, with w_i from (W1):

    w_i + z,     z uniform on {z : z phi_i(j)=0 for j in A}.       (W3)

Only a homogeneous kernel is computed, using elimination on public
columns and independent fair bits on a basis. In particular there
is no procedure for fitting a private tuple, selecting a likely
representation, or testing security. Only the **check** positions
constrain the nullspace, not the entire table. This is the change
from (2) of the earlier report. The output need not print A, new
random seeds, the original coefficients, or any pass/fail flag.
The comparison below holds even with A and the slopes. If the
slopes vary per square, the line-identifier bit circuit can either
use a common slope per view across squares or evaluate y+vx with
v from a square lookup. For the price below use **common slopes**
per view across squares, fresh per party. All slope choices are
independent of the descriptions. All remaining tapes are independent
between squares.

**Proved.** Couple the two programmed laws by the actual draw of
Q12 (12.2), retaining (A0,W,V,G), the same slopes and check addresses,
and any other square and later computation. In either representation,
the probability of one or more bad checks on the selected square
is at most B V0 s0 p0 by (W2). If neither has a bad check, their
two w_i give exactly the same readings G on A. Consequently their
difference belongs to the kernel in (W3). Translating each mask
by this difference is a bijection of the entire product of uniform
kernel laws, even conditional on all operands and check choices.
The actual line tables coincide. The whole observation, including
every copy and every subsequent public operation, can therefore
be coupled with discrepancy at most

    delta <= 2 B V0 s0 p0 <= 2 C_d 2^(-(3-1/256)m) = o(1).          (W4)

There is **no factor L0**, no union over M' and no union over J.
The good event is used only in the coupling, not as an issuance
test. The other squares use ordinary data under the same public
matrices and can be coupled identically. Common slopes can also
be averaged last. This is a statistical statement at the middle
step, not just a marginal bound on answers.

Use the ordinary release on uniform pads for R, still ordinary on
the selected programmed pads for B0, and the alternate release there
for C0. The first change uses only the submitted G and the pads,
not any programming coins. After (W4) no selected private operand
is needed besides G and freshly chosen programming coins. Thus the
surrounding Q14 Section 5 comparisons apply as written, with
alpha <= B eps_L and beta <= B(eps_L+eps_G) at the enlarged sizes,
using the same independent premises as there solely as black boxes.
For arbitrary supplied G the alternate formula, expansion, masks
and reader are all defined. The simulator uses the inner garbling
simulator on the party output symbols and generates the programmed
pads itself. No additional assumption on these publications is used.

## 3. Reading without a span-membership table

At query (i,j), evaluate every vector (W3) on phi_i(j). For a view
return the AND of its L0 bits. Return the OR of the V0 answers.
Equivalently a one is accepted from a view only by unanimous ones.
Write

    U_i(A) = span_F2 {phi_i(j') : j' in A}.

If phi_i(j) is in U_i(A), all L0 products give T_i(j). If it is
outside, a linear functional separating it from U_i(A) exists
by extending a basis. Translation by that functional pairs the
two possible evaluations of z. The L0 output bits in that view
are therefore independent fair bits conditional on the complete
data, check sets and slopes, and its false-one probability is
2^(-L0). This reasoning uses only the issuer's fresh masks.
There is no table telling the reader which view is useful.

On honest data define p_ij to be the conditional probability of
phi_i(j) in U_i(A) in **one** view, given the unmasked data H,G,
over the fresh slopes and sample. The column map itself uses that
view's slopes. Independence between views holds conditional on H,G.
For a fixed address the unconditional error is bounded by

    E[(1-p_ij)^V0] + V0 (p0 + 2^(-L0)).                            (W5)

Indeed, if at least one view spans, every spanned value agrees with
G unless there is a residual in some view at that very coordinate.
Unspanned views cannot hurt except by a false one. Union bound the
residuals unconditionally, **not** conditional on span membership.
For zero target bits the first term is unnecessary. The same proof
works for an arbitrary public distribution of view layouts for
which (W2) and the stated checking and evaluation prices hold.

One sufficient target on honest data, not a premise, is

    Pr[p_ij < 2^(-m/512)] <= 2^(-m/16)                             (W6)

uniformly at the actual addresses. This makes the first term of
(W5) at most 2^(-m/16)+exp(-2^(m/512-1)). One Q15 field reading
uses at most 2^(12P+O(log n)) inner bits. Hence (W6) would give
eta=o(1) uniformly in (15.1), with no union over the entire square.
Only one spanned view is needed per inner bit; they need not be the
same view across offsets or parties.

## 4. Actual five-state price

The public basis for each reading has O_d((r+1)^64) positions;
all views have the same ordering for the monomials. As in the
earlier report (6), group by the subset of line bits first, XOR
the coefficient times H-monomial terms, then multiply by those
line bits **once**. This is possible even for an arbitrary translated
vector (W3), not only the original structured expansion. For each
fixed subset the line identifier depends linearly on the row bits
with slopes fixed within the view. There are at most 2^127 subsets.
One bit program therefore costs

    poly_d(n) [(I+M') O_d(k^(64d)) + IM'/Q].

This includes all address tests. The check lists and dense kernel
matrices are **not** arguments to the reader. Each elementary bit
program is identity or the prescribed 5-cycle on all five states,
rightmost acting first, by the parity and commutator rules of the
earlier report. The unanimity test has O(log n) depth, and the OR
over views has <=3 floor(m/256) AND/NOT layers by De Morgan. Even
charging both the number of views and the full 4^depth expansion
costs at most a factor 2^(7m/256+O(log n)), including the L0
copies. Every tape is legal, even an inaccurate reading.

The rank arm saves b-512dm>=512m before the width and wrapper
costs. Using Q15 Section 4's conservative 1024P for the enlarged
width, both decoders and the field correction, the total unpadded
scalar log length is bounded by

    log2(IM) - m/2 + 7m/256 + 1024P + o(n) <= h - m/3 + o(n).

Thus the Q15 xi=1/(8192(d+1)) and its final xi/2 padding still
fit. The generation of every sampled column, matrix and mask,
including O(s0) checks even in a single view, uses bounded
poly(N) work for fixed parameters. This price is unconditional;
using the Q15 verification and fallback **with its stated privacy**
still needs the accuracy step. Use the same deterministic finite
cutoff and canonical small-size convention as Q15.

## 5. Restricted positive result and a weaker accuracy target

Here is an optional repair that converts an **average** coverage
bound per row to uniform symbol accuracy. No list of private
errors is used. Compute at the compiler, from H,G and the already
chosen views, the set

    D_i = {j : in every view phi_i(j) is outside U_i(A)}.

Use ordinary rank tests on the public feature matrices only. If
|D_i| <= T0=ceil(M' 2^(-m/2)), append a sorted list of its addresses
and true bits from G_i with live flags, and override the reader
there. On excess use an empty list. Use a fixed padded format in
both cases. This adds poly(n) I(T0+1) five-state instructions:
compute the disjoint offset matches by row lookup and equality,
then select the override by its live match. Both the choice of
positions and values are common functions of the coupled context
in (W4), including when a cap is exceeded. The comparison is
unchanged. This is a supplementary repair of the sampled subspace
release, not a way of locating high private loads.

**Proved.** For the repaired variant a uniform o(1) bound on

    Pr_honest[ |D_i| > T0 ]                                        (W7)

per fixed row is sufficient in place of (W6). All the inner bits
of a field symbol have this same row. Charge the row event once,
then 2^(12P+O(log n)) V0 (p0+2^(-L0)) for the remaining bit
errors, by (W5)'s proof. No union over other rows is required.
For example a sufficient numerical condition is

    (1/M') sum_j E[(1-p_ij)^V0] = o(2^(-m/2)),

by linearity of expectation and Markov. This permits locations
that are never spanned at all.

**Restricted theorem.** Already with one view, if the expected
rank of the entire public feature matrix at each fixed row is
<=2^(219m) on honest inputs, the repaired procedure meets (W7)
with probability of excess <=2^(-m/2). No restriction on the
ranks of the programmed alternate is needed. To see this,
condition on H,G and the slopes. Draw s0+1 iid uniform column
indices. The last column is outside the span of its predecessors
with probability equal to the expected unspanned fraction after
s0 draws. By exchangeability the same probability applies to
each column being outside the span of *all the rest*. Such
indispensable columns are linearly independent: a nonzero relation
would express one by the others. Their number is bounded by the
full rank, so the expected fraction is at most rank/(s0+1).
Average and apply Markov at T0/M'. This proves the claimed bound.
Further views can only shrink D_i. The statement even allows a
large formal feature count when the columns repeat or have low
effective rank. It applies for instance if there are at most
2^(219m) distinct feature columns in each row. This is a sufficient
restricted calculation, **not** a rank claim about the full Q15
distribution. At a zero kernel the sampled span is already full;
even at a single uncovered address the mask pairing in Section 3
is valid if the kernel is nontrivial. Duplicate checks confer no
extra span and were allowed throughout.

## 6. Status

The short syntax and (W4) discharge the statistical comparison for
this new issuer without needing a private cover. For the unrestricted
honest inputs the first open step is **accuracy**, for instance
(W7) with these or other explicit parity views preserving (W2)
and the grouped price. The available bound on the number of
features is O_d(2^(512dm)), not 2^(219m), so the restricted rank
argument does not establish (W7). Even a low error probability for
(W1) alone does not control readings after the kernel translation.
No claim of a general weak issuer follows.

If that accuracy step were proved, (W4), the stated alpha and beta,
and the resulting eta would enter Q15 Section 3 with independent
party coins. The linear exposure and error thresholds there, not
an assumption of independence across addresses or a union bound
over all weak outputs, yield the final negligible terms and the
fresh-call telescope. No new security premise, recovery step, or
experiment is involved here.
