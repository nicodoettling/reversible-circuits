# Q168. A one-matrix interface for the joint change

21 December 2026 on 146675c with the direct drafts.
[Q166](cross-masks.md), [Q167](direct-cross.md), [contract](plan.md).
**Proved algebra and forward simulation.** The needed comparison
remains open. This is a way to build the *joint* distribution
from an additive matrix source. The source need not supply
openings or allow any individual secret or error to be used in
the proof. No new assumption is made.

## 1. Synthesis of both fields

Work over Z/(2^l0) with modulus Z as in Q166. Use the Q167
dimensions T,M,a,b', heights and boxes. In particular V is T by
a, R is b' by M. Write F_j=F-j S e_i e_1^tr. Consider the
following **source outputs only**, one source per bit j:

    V, R, W = F_j R + V N0.                                  (168.1)

All coins have the original law, and no new coin is supplied.
Let delta denote the Boolean gap of this pair at the enlarged
size below. There is a bounded polynomial-in-N forward simulation
giving

    beta_h <= delta + 2^(a-T) + 2^(b'-M).                    (168.2)

The last two terms may be capped at one jointly. They are
negligible in N for Q167, since h>=n/4 and a,b'=poly(n).
The key point is not merely that the common uniform term
cancels, but that one can restore the two correlated fields.

**Proof.** On the event that the two matrices have full column
and full row rank respectively mod 2, form L0,J0 with

    L0 V = I_a,     R J0 = I_b'.

For example select the first independent rows and columns in
order by elimination mod 2. Invert the corresponding square
minor over the ring and extend the inverse with zero columns
or rows. The minor has odd determinant. An inverse B mod 2^k
can be lifted to precision 2k by B(2I-AB) for minor A, since
I-AB(2I-AB)=(I-AB)^2. Reduce after every step. This requires
only polynomial work and no primality or optimality subroutine.

Generate the fields by

    C0 = W J0,                D1 = -L0 (W-C0 R),
    C  = C0 + V U,            D0 = D1 + U R,                  (168.3)

for a fresh uniform a by b' matrix U over the ring. Indeed
W-C0 R=V N0(I-J0 R) is in the image of V. Substitution gives
C0 R - V D1 = W. More explicitly the output has the form

    C  = F_j + V (N0 J0 + U),
    D0 = (N0 J0 + U) R - N0.

Even conditional on all source coins, N0 J0 + U is fresh
uniform. This proves equality of the joint laws on the event,
without ever requesting F, N0 or either of their products
separately. Equivalently all solutions of C R - V D0 = W form
one translate of {(V U,U R)}: a difference with c R=V d has
c=V d J0 and then d=(d J0) R by left inversion. In particular
the simulator is independent of the choices of inverses.

On failure return fixed dummy fields. This is *only* a comparison
algorithm. The genuine issuer still uses Q166 directly on every
tape. The event has exactly the same probability and the same
failed V,R marginal on both sides. Thus the loss in the difference
of acceptance probabilities is at most the single failure mass,
not a conditional estimate. For any nonzero binary column u of
length a, V u vanishes mod 2 with probability 2^(-T). The analogous
row event for R has probability 2^(-M) because the independent
low boxes have even width and q is even. A union bound gives
(168.2). All costs, even an explicit T by M matrix in this
comparison, are polynomial in N. No such matrix is written into
the physical program.

## 2. A more general sufficient input for Q167

There is freedom to synthesize W without **any** repeated
underlying F,N0. This distinction can matter for a positive
construction. Here is a sufficient condition with the required
translation made explicit. Use the unchanged public scales
q,S,Z, Y,H and independent X,P,rho of (166.3). Suppose that:

* A bounded sampler of V,R,W at j=0 has left and right inverses
  as above and W-C0 R in the image of V on every tape. Require
  a lift of W of norm at most Z/16 on every tape. Use (168.3)
  and (166.3) to generate the public data. A separately specified
  bounded **comparison** sampler at j=1 need only meet the same
  algebraic conditions, without the norm bound. Both are
  independent of the tracks. All computations are polynomial
  in N and a,b' remain polynomial in n.
* For every fully populated track instance in the middle change
  write H'=H+e_i v^tr modulo q as in Q167. Let D=e_1 v^tr,
  G=D Y^tr. For a j=1 output, keep V fixed and produce R'=R-G
  and a T by w matrix B0. Require that

      W' = W + (S e_i v^tr + B0) Y^tr                         (168.4)

  gives a joint (V,R',W') within statistical distance tau0 of
  the same j=1 source, and that B0 has a bounded lift of norm
  <=b0 independent of X,P,U,rho. Also require

      C0 D + Q0 in im V,    Q0 = S e_i v^tr + B0

  column by column. The transformation may use the
  source coins for this step. Require full rank and compatibility
  at the transformed point as well. If these conditions hold only
  outside a specified exceptional event, add its probability.

Then with delta the actual source gap the Q167 bound becomes

    T [ 2 Ebox(u m0,B) + 2 delta + tau0 + T w b0/q^4 ].        (168.5)

**Proof.** On real tapes the reader expression is
S H Y^tr + rho Y^tr - W. The Z/16 bound and Q167 bounds on
the two small errors imply exact decoding eventually. The
inactive steps use only the public tracks and the selected H.
For the middle, take the two ordinary changes of source on
either side. Between them define Q0=S e_i v^tr+B0. We need
the following change, not just agreement of the final read:

    C' = C,                   D0' = D0 - E0 Y^tr,
    X' = X + D,               P'  = P - E0,
    rho' = rho + B0,          V E0 = C D + Q0.                (168.6)

For (168.6), C D + Q0 is in the image of V by the condition
on C0 D + Q0, independent of U.
One can take E0=L0(C D+Q0). Then
C R' - V D0' = W + Q0 Y^tr. The map on pairs in (168.6)
is a bijection of affine fibers since C is fixed and determines
D0 uniquely on each fiber. More explicitly C ranges over
C0+im V before the change, and every such C is compatible
after it, so the two equally sized translates coincide.
Consequently the pair stays conditionally uniform. P and X
stay independent uniform even given the change of pair.
The translation of rho costs at most T w b0/q^4.
Substitution shows literal equality of O,K,L and of both
remaining public fields. The proof pays tau0 only once.
All other arguments and the fixed physical layout are as
in Q167. No rank or norm exception is permissible for real
utility. For the original law use (168.2) with the unchanged
all-tape Q166 algorithm, not a resampling rule.

In Q166 the witness in (168.4) is simply B0=-F D. Indeed
W'=W-F_j D Y^tr, and C D + Q0=V A D. The two components of
the R translation cost exactly the first two terms of (166.5).
Thus the abstract condition keeps track of which part of the
coupling must hold **before** multiplication by Y^tr.
Merely comparing the decoded bits would not suffice.

## 3. Scope

For the unmodified Q167 source, (168.2) substituted in (167.2)
is the direct result. The gap for (168.1) is still to be proved
negligible under the allowed ordinary inputs, or avoided.
Section 2 describes possible replacements and is not an
extra premise. All complete-word requirements, assumptions
of the upper transfers, and physical lengths remain as in
[Q167 Section 5](direct-cross.md). No conclusion on the
difficulty of any assumption follows from this calculation.

## 4. Finite checks

Run from the root of commit 146675c with the drafts, Python
3.14.4, standard library and deterministic inputs:

    python3 -B experiments/20261219-xio-direct/check_joint_lift.py

[Output](joint-lift-results.json): at Z=4, T=M=2, a=b'=1
the sets in (168.3) agree on 36,864 combinations of V,R,F_j,N0
with the required inverses. Each uniform draw maps bijectively
onto the set. There are 112 excluded public pairs out of 256.
At Z=16 the program checks 4,096 changes of affine fibers
with 61,440 nontrivial changes of the second field. These
are deterministic identities, not estimates of any gap.
