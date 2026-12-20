# Q18 plain slot: independent internal review, 2026-12-20

**Keep, conditional.** Reviewed the supplied specification and
[Q18](../plain-linear.md) (SHA-256
`811dc21b5cad67053e95168b5d85f90659f0e65ac8815b132e846c9b2fe6b763`) against
[Q17](../rectangle.md):20-76,155-185,213-297, [Q11](../positive-slot.md):108-207
and [Q10](../point-slot.md):281-315 for [December B](../plan.md):10-25.
No new premise is needed. In fact the honest marginal is **exactly**
uniform without another outside comparison. The draft's (18.5) and
(18.6) are valid; both admit the improvements below. The open task is still
to construct short Base lists and prove their accuracy and comparison.
The *Base experiment* has no point; its use in simulating Q17 still
generates the point in the surrounding context.

## Interface and honest law

Use Q17 dimensions, q=2C^2, C=2^(n^4), l=n^2, R0=2^l, R1=2^(3l).
Write H=C 2^(7l), E=C 2^(8l), F=C 2^(10l) for public noise width,
Base and Lin error tolerances respectively. All boxes are centered
half-open, independent entrywise. Work eventually; use Q17's finite
convention otherwise. One Base call on A,y,u,a reads Au+a y for a
private bit a. Use simultaneous honest correctness failure eta0 on
independent uniform A,y,u for each fixed a, with every product valid
on all five states. For comparison draw independent uniform A,theta*,u
and H-box e*, put y=A theta*+e*, and retain A,y,theta*,e*,u in the
comparison of the full lists at (u,0) and (u-theta*,1). Denote its
gap at enlarged nonuniform sizes by beta0. Only the issuer inputs,
not this witness, are used in issuance.

Index the proposed counters' bits by i=(j,r), mu_i=2^(j+r).
There are T=(3l+2)l calls per Lin, with independent u_i and Base
tapes per call. Prepare each rho_i,h_i,y_i once per bucket **and
axis**, with y_i=mu_i Vlast+A rho_i+h_i; permit all three to be
public. The counters and keys are fresh per Lin, not shared.
For z=(x,b), adding the affine residual to the ideal Base answers gives

    A x0 + Vlast d + sum_i (A u_i + a_i y_i)
       = V z + sum_i a_i h_i.

Thus T(E+H/2)<F eventually. Q17:182 becomes
r_rank C R1 + P(2F+2 C R1+R1^2) < q/4. No change to the small
slot boxes, rectangular reindexing or rounding.

**Improvement to Q18:101-119.** Every mu_i divides both q and H: the largest
exponent is n^4+l. For honest uniform Vlast, mu_i Vlast is uniform
on the subgroup of multiples of mu_i, independently per entry. A
uniform interval of H integers hits every residue modulo mu_i equally
often. Adding h_i therefore makes the sum exactly uniform modulo q,
also after adding A rho_i conditional on A,rho_i. Thus for each
fixed counter bit the marginal input to Base is honest and
eta_Lin <= T eta0. This does not condition on Vlast,h_i, other
public tables, residuals or earlier calls succeeding. Reuse across
slots requires only a union bound. This removes the proposed larger
box correctness comparison, not Q17's outside comparisons.

## Shift and full simulation

Fix a Q17 position s and exponent j. Put lambda=2^j,
Vlast=A theta+C e_s+e and v=(-theta,1). Couple z to z+lambda v
by incrementing just counter j modulo 2^l. This is a permutation;
charge wrap with probability 2^(-l), without resampling. With
c_i=a'_i-a_i and theta_i=mu_i theta+rho_i, use

    u'_i = u_i - c_i theta_i.

These keys remain independent uniform conditional on the counters
and setup. Off wrap sum_i c_i mu_i=lambda. The change in u_i+a_i rho_i
is -c_i mu_i theta, hence d and x0 are unchanged exactly. Keep the
original residual throughout the inner telescope. Intermediate lists
need not correspond to a third honest Lin input.

Write t_i for the centered modular lift of mu_i(C e_s+e). For
j<=3l, mu_i<=2^(4l-1), so ||t_i||_infty <= C 2^(4l) eventually.
For j=n^4+1, mu_i C=q 2^r: the entire point term vanishes, and
||t_i||_infty <= C 2^r R0 < C 2^(2l). Thus

    y_i = A theta_i + h_i + t_i mod q,
    delta_box <= L max_i ||t_i||_infty/H <= L 2^(-3l).

Use a single Base challenge to switch a changed bit. Fix the counter
pair first, independently of the challenge. Sample Q17's theta,e,z
independently, form Vlast, set rho_i=theta*-mu_i theta and
h_i=e*-t_i, and use the supplied y as y_i. The joint rho law is
exact by translation. The signed h assignment changes the joint law
by at most delta_box **per endpoint**, before exposing any of it.
Totalize rare out-of-range signed encodings consistently; do not
reject or condition. Generate the other preprocessing normally.
Use the challenge's u as original u_i if c_i=1, and u-theta* if
c_i=-1, reversing the comparison in the latter case. Form d,x0
from the original keys, and generate the other lists on the assigned
sides with fresh coins. No challenged issuer tape is needed.

At Q18:171 "supplied outer key" means z at the Lin interface.
The reduction from (18.2) samples z independently; Plain does not
supply it. This supplies the witness, initial key and complete current Lin
description for Q17:225-253. Reconstruct the changed share pair as
there and regenerate every other call using the **same** preprocessing
on that axis. In the outside programming and undo steps the tables
are generated directly from V (or W^T) without any witness. This
is a shared-preprocessing extension of Q17:50-51: the extra y_i row
bits are not functions of V[l,:] alone. Include them in the compared
law and price them as Q10 section 6 inputs, not private per-key tables.
Count programming and undo on each axis (four outside charges total).

After charging wrap once, averaging changed-bit telescopes gives

    beta_Lin <= 2^(-l) + 2 (beta0 + 2 delta_box).

Indeed bit r flips on increment only when all r lower bits are ones,
probability 2^(-r). Sum these probabilities before discarding wrap;
no conditional normalization. The looser l in place of 2 also works.
Insert these Lin rates in Q17:288-290 and then Q9 (9.4), including
all other calls in the nonuniform test budget. The box and wrap
terms are negligible in N even after the indicated polynomial losses.

## Price and fewer counters

With Base length L^(1-gamma) for all 2 n^4+1 bits together, the
parallel affine residual dot product on D+1 terms costs
poly(n)(D+2)^128 <= poly(n) L^(1/4) by Q10's carry-save estimate,
since D<=L^(1/512). It does not sit above the Base programs. Addition
of T+1 readings has O(log n) depth. Use fixed schedules and rightmost
first whole products. Thus Q17:268 becomes at most

    poly(n) ((I/B) M L + I) (L^(1-gamma) + L^(1/4)).

The T public row tables, shared rho_i and literal residuals fit.
Q18:195-196 counts incremental shared fields, excluding the existing
L by (D+1) matrices. The rank arm is unchanged. The log saving is
min(gamma,3/4) m/2 up to o(n); for a literal Lin length bound
use Q18:206's gamma_eff=min(gamma,3/4)/2 in Q17.
All issuance, comparison simulations and final verification are
bounded poly(N); no verification branch enters an intermediate law.

**Optional simplification.** Use just one uniform 4l-bit low counter
with weights 2^r, and one independent l-bit high counter with weights
2C 2^r. For a low step add 2^j modulo 2^(4l) to the low counter;
for the high step increment the high counter. The low wrap probability
is 2^(j-4l)<=2^(-l), and the unchanged lower j bits cost nothing.
The same geometric bound applies to the upper bits, and both maximum
weights, modular lift estimates and exact honest marginals are
unchanged. This reduces T to 5l with no extra comparison. It is not
necessary to cover the intervening powers up to n^4 in a single
counter.
