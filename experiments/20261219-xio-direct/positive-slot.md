# Q11. Removing the coefficient and the negative sign

19 December 2026. **Author reduction and explicit outer algorithm.**
This implements both signs in [Q10](point-slot.md) using only a single
positive comparison with **no free private coefficient on z**. Public
preprocessing costs are shared. There is still an open short local
publication algorithm, specified below. Neither its comparison nor
any implication between experiments is taken as an assumption.

## 1. Smaller task

Keep the Q10 parameters, taking its small-width option D=2^floor(m/1024)
throughout, and use the following widths:

    L=n^2,   H=2^L,    J0=2^(3L),   J1=2^(5L),    J2=2^(6L).

A box of width W uses consecutive signed integers [-W/2,W/2).
Keep q=2^(n^4), Delta=q/2 and arithmetic in R=Z/qZ. Use H for (10.2)
and retain the Q10 width J0 for the public Y error. Enlarge the total
per-slot error allowance to J2. This changes Q10's reader bound to
r J0 + P J2 < q/4 eventually; it does not change the matrix reindexing.

Seek a public-rule algorithm S given A, a public column w and a private
vector u in R^D. It also receives either no position or a single t.
The requested outputs as functions of the row address are

    unmarked:   A u,
    marked:     A u + w + Delta e_t.                                (11.1)

Use Q10 Section 6 shared-input whole-product lists for all ell bits,
fixed layout, bounded poly(N) generation, total length B^(1-gamma)
for some constant 0<gamma<1. Correctness is simultaneous up to circular
error J1, for independent uniform A,w,u for each fixed mode and
position, except with probability eta. When testing correctness require
the whole five-state outputs to be valid bits as well. Given the
private input, a fixed check computes (11.1) at all addresses in
poly(N) time. No check result is disclosed in the hybrids. No access
to extra private scalar coefficients is permitted.

Only the following comparison is needed. Draw A uniform, theta* uniform,
e* independently from the J0-box on each of B coordinates, and let

    w = A theta* + Delta e_t + e*.

For u uniform independent, compare all published lists for

    unmarked u    versus    marked (u-theta*, t).                   (11.2)

The enlarged observer is given A,w,theta*,e*,u,t. A bound beta
on the gap is required at every position, averaging the other choices.
No claim of such a short construction is made. The positive result
is an explicit reduction of the full Q10 slot comparison and its
context to this problem. In particular S is not required to hide
negative displacements, powers of two, a mark moved to a different
position, or even a change between two unmarked keys.

## 2. Shared preprocessing and emission

In each Q10 bucket use its existing A,z. Fix once and for all an
address t0, say the first one. Independently for j=0,...,L choose
rho_j uniform in R^D and eta_j with independent J0-box coordinates.
Define s_j=2^j and form

    w_0 = z + A rho_0 + eta_0,
    w_j = s_j z + A rho_j + eta_j + Delta e_t0      (j>=1).          (11.3)

The tables A,z,rho_j,eta_j,w_j are allowed to be public. Generate
them once per bucket, independently of all private inputs and reuse
them for every slot and every column there. In particular one is not
printing B new entries per slot. The approval of this joint release
in the proof below matters: marginal correctness of w_j by itself
would not justify a joint privacy comparison.

For a Q10 slot with input x,b0 and mark either empty or t, set
a_0=1 for a mark and 0 otherwise. Choose L independent fair bits
a_1,...,a_L. Independently draw uniform u_j in R^D for 0<=j<=L.
Emit the residual pair

    d0 = b0 - sum_j a_j s_j,
    x0 = x - sum_j (u_j + a_j rho_j).                               (11.4)

Issue S(A,w_j) on u_j, unmarked when a_j=0. When a_j=1 mark t
for j=0, and t0 for all higher j. Only the programs, not a_j or
u_j, are emitted in this step. The reader adds their values and
the explicit affine term A x0 + d0 z. On success the result is

    A x + b0 z + Delta e_mark + sum_j a_j eta_j + local errors.    (11.5)

Indeed every higher marked contribution contains Delta e_t0 twice,
which vanishes in R. The total circular error is at most
(L+1)(J0/2+J1)<J2 eventually. Nothing is rounded at a binary carry.

For honest independent uniform A,z, the j=0 pair A,w_0 is uniform.
For j>0 the probability of an S correctness failure on its marginal
inputs is at most eta + eps_w, where eps_w is Q10 Section 2's ordinary
LWE box comparison with width J0 in place of H. In that comparison
sample z independently and add s_j z + Delta e_t0 to the challenge
vector. Run S and the full local correctness test on A,w_j,u_j only,
fixing or drawing the mark independently. A reduction here does
**not** have to output the other preprocessing fields or x0. This
is a bound on a marginal event, not a hybrid of published objects.
It is applicable to the real Q10 table since the marks, placements
and private shares there are drawn independently of A,z and the
fresh preprocessing data. By a union bound the per-slot failure
charge is at most (L+1)(eta+eps_w). This holds for repeated use of
the same public tables. If numerical failures ever occur, use Q9's
final complete-domain verification and direct fallback.

## 3. Coupling the signs

Consider (10.3) with v=(-theta,1), and couple an empty input (x,b0)
to (x-sigma theta,b0+sigma,t), sigma=+1 or -1. Here the original z
is programmed at t with H-box e, as in (10.2). Let

    a = sum_{j=1}^L a_j 2^(j-1).

For sigma=+1 keep a. For sigma=-1 take a'=a-1 modulo 2^L.
Either way the new high bits have their correct uniform law. Set
a'_0=1. Except when sigma=-1 and a=0, of probability 2^(-L),

    sum_j (a'_j-a_j) s_j = sigma.                                   (11.6)

Translate the private vector of each layer by

    u'_j = u_j - (a'_j-a_j) theta_j,    theta_j = s_j theta + rho_j.

These are still independent uniform vectors conditional on the
other coins and the bit strings. In (11.4) the change in each
u_j+a_j rho_j is -(a'_j-a_j) s_j theta. Consequently x0 and d0
are unchanged **exactly** by (11.6), not just up to smudging.
A coupling failure here costs one exceptional probability, not a
claim that the public residual is independent of the mode.

Under the original programming each w_j satisfies

    w_j = A theta_j + Delta e_{t_j} + e_j,
    t_j = t if j=0 and t0 otherwise,     e_j=s_j e+eta_j.            (11.7)

For j>0 we used that s_j is even. Each changed bit is therefore
exactly one application of (11.2) or its reverse, apart from the
law of e_j. The comparison must retain every preprocessing field,
including eta_j and rho_j, and all other layers of the slot.

## 4. Simulating the full context of one layer

Telescope over the changed layers with (11.4) fixed at its empty-side
value. Intermediate lists need not be honestly generated programs for
a third private input. Condition on the original gate data fixing t,
on the sign and on the coupled bits, independently of A and the
preprocessing. Work off the wrap event. For the selected layer j:

* Given A,w,theta*,e*,u from (11.2), sample the original theta,e
  independently and form z as in (10.2). Set rho_j=theta*-s_j theta
  and eta_j=e*-s_j e, retaining w_j=w. This is consistent with (11.3)
  and (11.7) including both public noise vectors. Sample the other
  preprocessing entries by the real rule. All arithmetic for
  published residues uses reduction modulo q. If signed representatives
  of eta_j are supplied, use their signed translation before reduction.
* The uniform rho_j has exactly its required conditional distribution.
  The changed joint law of e* is within
  B s_j H / J0 <= B 2^(-L) of the required conditional translate by a
  union bound on boxes. Applying the deterministic assignment to eta_j
  and the other fields does not increase this bound. This charges
  the change once per endpoint. There is no conditioning of an
  LWE comparison on a secret-dependent event.
* For insertion set the original u_j=u. For deletion set the original
  u_j=u-theta*, using the reverse of (11.2). Draw all other original
  layer keys independently and compute their required translated
  copies. Construct (11.4) using the original keys, and supply all
  other layers on their indicated sides using fresh S coins.
  Also regenerate every other slot using the very same preprocessing
  fields. The earlier Q10 reduction provides the surrounding context
  given the empty input and relation witness. No unknown S coins
  are needed and the two complete lists at the selected step are
  exactly the two uses of the supplied challenge.

The coupling gives the Q10 average comparison, including the shared
preprocessing, with

    beta_slot <= 2^(-L) + (L+1)(beta + 2 B 2^(-L)).                 (11.8)

Averaging fixed bits or placement choices costs no extra factor.
In the initial and final Q10 ordinary decision comparisons (before
the witness becomes available), (11.3) is generated directly from
A,z and fresh coins without theta or e. Enlarge the nonuniform test
size once to include all complete table generations, challenge
processing, inputs, printed words and other samples. All work is
poly(N) and D lies between N^Omega(1) and N^O(1) uniformly over h. This is the
same independent ordinary assumption as for Q10. All extra losses
in (11.8) are negligible even after (10.6) and (9.4).

## 5. Printed length

There are L+1 calls per slot. In Q10 Section 6, the new public row bits
of w_j have the same lookup arity a as the bits of z, and are reused
across the entire bucket. Their aggregate storage is (L+1) I ell bits,
not (L+1) I M ell bits. Residual x0,d0 use only a bucket and column
lookup for each slot, of arity a-m+c. Above these and the public
coordinates of A,z, a dot product of D+1 terms has depth at most
64 log2(D+2)+O(log(n+2)) by the carry-save calculation in Q10.
This is B^(1/8) poly(n) whole-product expansion at the chosen width.
The final slot sum adds only O(log(n+2)) depth above each argument,
since every operand has ell bits and the number of layers is polynomial
in n. Thus the slot contribution, including the public lookups, is at
most

    poly(n) ((I/B) M + I) (B^(1-gamma) + B^(1/8)).

There is still a positive constant saving. If needed, use any smaller
fixed saving than min(gamma,7/8) in Q10. Lists and schedules have the
same dimensions in both modes. Keep finite public branches for small
parameters; L>=1 and q>2^(L+1) suffice for the integer carry analysis.
Wrap is a comparison exception, not an honest correctness failure.

**Current gap.** Construct S with the positive comparison (11.2), both
modes using only the public row lookups, the single supplied input and
private coins. The relation witness is not an issuer input. This
reduction by itself grants no privacy to S. In particular issuing the
private u or an explicit indication of the mode is not the algorithm
sought.
