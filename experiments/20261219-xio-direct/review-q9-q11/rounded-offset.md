# Q92: joint comparison and a compact common pad

20 December 2026. [Q92](../rounded-offset.md), [checkpoint](
rounded-offset-checkpoint.md), [December B](../plan.md).
**Keep the reduction.** No blocking issue found. The short issuer
remains open. The extension below removes the I L pad table, and
the same uniform task over the stated range of n,h then gives
price 2^((1-gamma/2)h+o(n)), including literal lookups. This
recovers the Q91 exponent without Q91's numerical comparisons.
All beta terms denote actual gaps, not postulated premises.

## 1. Audit of the submitted reduction

**Utility (lines 90-147).** Condition on the original raw variables
before adding the pads. For each c separately the map from the
entire list R to A_c is a translation, followed by the common
address permutation. Neither fixing the augmented publication
nor treating different blocks as a product would be justified.
The uniform XOR shift sends each fixed t to a uniform address
independent of the presented A_c. The pair (x_ic,x_ic+b_c) has
the independent product law before computing U_c, not conditional
on its value. This gives exactly the average in Section 1. The
top-bit identity with q/2 is exact, apart from the band of width
E about the two endpoints. Conditional on an odd-entry query,
the scalar before adding the error is uniform; the unconditioned
all-even charge is 2^(-d). No independence of the error, band
event and prediction is needed. The sign loss is at most 2 nu.

**Whole context (lines 149-171).** Change a single row's programs
one block at a time. At each step generate the original raw
publication with all secrets and the random renaming independently
of the supplied (A,x,x'). Undo the renaming on A, subtract the
original block rows and use the resulting R in *every* block
and for *every* row label, sampling label errors independently.
This is the actual joint draw by the preceding bijection. Set
b_c=x'-x, x_ic=x and retain K_ic=alpha_i-x on either side.
Other rows in c have fresh queries but share this offset; earlier
blocks of i use their own b and switched queries. All other rows
are in mode zero, even those whose raw spelling already changed.
Public schedules and all choices are regenerated except for the
one supplied program. The test receives both keys, so there is
no conditioning of the comparison on any fixed key or matrix.
The cost is C beta.

**Raw change (lines 173-213).** Given all earlier raw and pad
variables, (b_c,x_ic) -> (b_c+alpha_i,x_ic+b_c) is a product-law
bijection independently per block. Do not additionally condition
on K or U. The first new variable b0_c gives K_ic=b0_c-x'_ic.
The pre-cut argument in (92.4) is A_c b_c - e'_ic. For each
fixed odd-entry row, uniform b_c gives a uniform residue modulo
g, so the cost is at most (2 E+2)/g, plus 2^(-d) averaged over
the row. This works also for b=1. With the same coins on the two
sides, agreement of all J cuts retains every use of U, including
the other rows' full programs and the printed schedule. There
is no extra I inside this union bound. The resulting map needs
only the augmented raw data, common truth row, other rows' known
data and fresh randomness. It is total on the intermediate raw
laws. Restore the genuine offset only on a genuine endpoint.
This proves (92.5); there is no mode-one accuracy requirement.

**Price and scope.** The designated bit at a given position is
a (c,t) scan and the choices are (i,c) scans. The deterministic
public schedule may vary by block, never by row or mode. Apply
[Q10 Section 6](../point-slot.md) with full five-state products,
rightmost first. Thus (I C+J)L^(1-gamma) has exponent at most
(1-gamma/4)h+O(1); I L has exponent 3h/4+O(1). The independent
votes must resample the *whole* record. Eventually the mean sign
is >=delta/2, so m votes give failure <=exp(-m delta^2/8) per
address. The stated odd m, union bound, verification and two
endpoint fallback charges follow. Majority and arithmetic add
only 2^o(n) including inverse copies. As in Q91, use a computable
lower bound for delta and a common padded length.

The last paragraph (lines 249-250) appears to omit "for L rather"
before "than I addresses". Q92 uses the same law for the reading
and the comparison, but an explicit mode, the rounded data and
negligible beta. There is no transfer of the Q56 tolerance or a
need for the Q19 phase transform. Unlike Q91 Section 6 there is
no additional direction or programmed matrix law in (92.2).

## 2. Compact pad: exact issuer context, statistical raw change

**Proved extension.** First take any L dividing J of the stated
dyadic form with the task available at that width. Use Q92's
q,d and W=2^(n^2). Put u=d ell, k=u+4 n^2. Let G be the d by u
binary gadget, G bits(z)=z on standard representatives. All matrix
arithmetic is over Z/q. Replace R,D generation by the following
honest, bounded, fair-bit sampler:

    B uniform d by k,       S fair bits k by u,
    H = [B | G-B S],
    lambda_i = H^T alpha_i + epsilon_i      (fresh W-box entries).

For each t independently draw a k-column r_t of W-boxes and a
uniform u-bit column c_t, and use

    h_t = (r_t+S c_t ; c_t),
    R_t^T = H h_t = B r_t + G c_t,       D_it = lambda_i^T h_t.

Only H, lambda_i and h_t are needed in addition to the original
raw publication to evaluate these operands. Do not release S
or the original r_t separately. Never tabulate D. In particular
S has no use outside H,h. Keep all of (92.3) unchanged.

Conditional on the original raw variables, B,S and all r_t,
the R_t are exactly iid uniform, by the bit bijection. The
additional error is epsilon_i^T h_t, bounded in absolute value
by W(k(W+u)+u) using the indicated small integer lifts. Hence set

    E* = 2^(2 n^2) + W(k(W+u)+u) <= 2^(2 n^2+O(log n)).

Use nu*, kappa* from Q92 with E* replacing E. Even at the largest
cut, g>=2^(4 n^2). Neither utility nor rounding used independence
of the pad errors across t.

**Exact regeneration for (92.2).** As in Section 1 obtain desired
unrenamed pad rows R_t by subtracting the original block rows
from the supplied uniform A. Generate B,S,r_t as above and set

    c_t = bits(R_t^T - B r_t).

This is precisely the inverse of the honest bijection on freshly
generated coins. It gives the full correct law of H,h,lambda,
all other blocks and all other programs. The test knows the
original raw secrets at this step. No approximation per issuer
call is needed. Now make (92.4) on the honest law as before.

**Only at the raw switch**, compare the resulting total map to
one generated with independent h_t=(r_t;c_t) and uniform H:

1. Conditional on B,S,c, translate the k L independent boxes by
   at most u each to remove S c_t. This costs tau_h <= k L u/W.
   Recompute all uses, including R,D and (92.4). Do not fix R
   or the supplied issuer context for this different comparison.
2. S is now used only in H. For a uniform bit column s, distinct
   bit strings have a unit difference in some coordinate; thus
   their images under uniform B coincide with probability q^(-d).
   The expected collision probability of the conditional law of
   B s given B is <=q^(-d)+2^(-k). Cauchy-Schwarz bounds its
   mean TV from uniform by sqrt(q^d/2^k)/2. Given B the columns
   use independent bits, so telescope u columns then average.
   Subtraction from G preserves TV. Keeping B but not S costs
   tau_H <= u 2^(-2 n^2)/2. Generate lambda on the resulting H
   and recompute the rest by the same map.

Now H is independent uniform and the extra labels are exactly
ordinary outgoing source labels, with independent h. Apply
[Q29 (29.3)](../shift-bit.md) with source width increased by
k+u only, generating all other rows on the supplied H. No
selected alpha_i is needed in this map. The original source
comparison never has to provide S or either pad representation.
Reverse the two statistical changes at the other endpoint.
Writing b_raw(w) for the bound with w extra source columns,
the resulting one-record bound is

    I (2 C beta + 2 J kappa* + 2(tau_h+tau_H) + b_raw(k+u)).

All extra statistical terms remain negligible in N after the
stated repetitions. This uses exactly Q92's ordinary raw inputs.
No changed-offset comparison at a statistically perturbed or
fixed public matrix is required.

## 3. One block from the original parameter range

The new lookups for lambda and h have I and L entries respectively;
the products above them have poly(n) terms and O(log^2 n) Boolean
depth by carry-save summation and parallel carries. Thus the
price outside the issuer is (I C+J+I+L) 2^o(n), with no I L
term. For L=J this gives total (I+J) J^(1-gamma) 2^o(n).

There is no need to enlarge the prescribed task if the issuer
is uniform over Q92's full range. Internally take

    n' = 2 n,      h' = 4 ceil(h/2),      N' = N^2.

Indeed n'/4 <= h' <= 2n-4 <= n'-3; its prescribed local width
is 2^floor(ceil(h'/2)/2)=J exactly, including odd h. Use the
arithmetic, cuts, bias bound, boxes and ordinary inputs at n'
throughout, but keep the *actual* I,J and scalar formula. Q29
Section 2 is a local formula calculation: the actual depth
bound at n is also within the same asymptotic bound at 2n,
the enlarged d,ell remain polynomial in n, and all its error
and unfolding estimates apply directly. No fictitious outer
table of h' bits is printed or issued. The Q92 call only sees
its prescribed A,U,mode,key and public parameters.

Thus C=1, and the total exponent is (1-gamma/2)h+o(n). Retain
strict slack, e.g. gamma/4, after padding and verification.
All poly(N') costs are poly(N), negligible-in-N' bounds suffice
at every enlarged nonuniform size, and 2^o(n') is 2^o(n).
If a rule is supplied only at isolated parameter pairs, only
the compact-pad statement at those widths follows. The first
unresolved step remains implementation of both properties of
Q92 Section 1 by the same short rule, not a new hypothesis.
