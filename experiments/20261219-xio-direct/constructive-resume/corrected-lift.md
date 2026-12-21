# Q206: full old corrections at unit leakage price

Role 2 on 146675c with direct drafts. [Q206](../corrected-tests.md),
[audit](corrected-checkpoint.md), [cut selection](corrected-cuts.md),
[contract](../plan.md). **Unconditional extension of the progress
and proposal calculations. No all-residual guarantee yet.**

The correction need not be closed under the next power.
One extra coordinate in a direct sum can account for the
unrepresentable part, at its **actual norm**, not that norm
divided by tau^k. Its pairing with the target must also be
included, with sign. This works even for shifts outside the
old ideal. Only compact fresh generators are stored.

## 1. A two-copy fit

Use exactly the setting and caps of the audit: n positive
distinct-wire NOT/CNOT/Toffoli wires, N=2^n, rightmost gate
first, arbitrary fixed polynomial h>=1, chronological paths
of h letters including internal blank, counting inner product
on their space H of real functions. On the Q206 opposite
matching (J=2^floor(63n/64)), T is multiplication by S^k,
lambda=tau^k, tau=2^(-ceil(15n/32)), k fixed. At a nonzero
residual Y=1-P_I 1 with I=I_(2k)(B), choose an optional
fixed batch C0 of eligible fresh tests and put

    I0=I_(2k)(B union C0),     P=P_(I0).

Use the empty C0 to allow only already stored zero terms.
For any polynomial list of **temporary** matrix products
with polynomial width and bit sizes let D be their span.
Include I in D. Neither D nor the following functions
must meet the iterated generator width bound. Put

    d(t) = -(Id-P)(1-T)t,       Z = {(t,d(t)):t in D},
    y = (Y,Y) in H direct-sum H.                                (L1)

For t in I, d(t)=(Id-P)Tt is precisely the old spill after
one power. Those t with zero spill include the whole original
reserve. The minus sign in the general definition matters.

For a proposed fresh batch C, take L=span(B,C0,C) and project

    a = P_(Z + (L,0)) y = (v,d),   v=g+t,   g in L,  d=d(t).

Use independent columns of the summed space and retain
coefficients to obtain one such decomposition. No uniqueness
is required. It suffices that

    ||a|| >= 2 lambda ||Y||.                                    (L2)

Equivalently it suffices to find any g,t with positive
denominator such that

    |<Y, g+t+d(t)>| / sqrt(||g+t||^2 + ||d(t)||^2)
                                  >= 2 lambda ||Y||.           (L3)

A zero-spill fit recovers the Q206 guarantee, including
joint projection over all old generators. Use the actual
measured energy option too. One can optimize (L3) without
knowing which t to use. It is not a requirement on each
chosen generator separately. For a fixed final batch this
is a sufficient test, not a way to beat measuring the actual
energy decrease on that same batch. Its extra use is during
selection, while only a prefix has been chosen (Section 3).

**Proof.** Test the first coordinate v for (206.6), or test
the whole available first-coordinate space in advance. On
a hit extract the usual literal word. On a miss
||Tv||<=lambda ||v||, including v=0. Form

    A = (1-T)g + P(1-T)t = v - Tv + d.                            (L4)

This is in I_(2k)(B union C0 union C) by the geometric
sum on g and the definition of P on the other term. In
particular, **no multiplication of the old projected t
is charged as a new stored generator**. Since a is an
orthogonal projection, <Y,v+d>=||a||^2. Therefore

    <Y,A> >= ||a||^2 - lambda ||Y|| ||v|| >= ||a||^2/2,
    ||A|| <= (sqrt(2)+lambda) ||a|| <= 2 ||a||

eventually. Adding C0 and C lowers the squared energy by
at least ||a||^2/16 >= lambda^2 ||Y||^2/4, using the
orthogonal denominator ||(Id-P_I)A||^2 as in the audit.
This includes the case v=0 without trying to extract on
a zero denominator. If a batch adds nothing, (L2) forces
a score exit. All original round bounds are unchanged.

If only the norm of the spill were charged while pairing
against (Y,0), the missing <Y,d> could be unfavorable on
exactly the scale of the main term. For instance with
I0=I, g=1 and t=-P_I 1, we have v=Y and
d=-(Id-P_I)(1-T)Y, since 1-T belongs to I. Thus
<Y,v+d>=<Y,TY>. This explains why simply replacing U by
all of I in Q206 does not prove a large useful projection.

## 2. A second use: recycling the leakage

On a fixed proposal round one may include in D the following
old shifts. For z in a basis of I put z_0=z and set

    z_(j+1)=(Id-P)T z_j,     t_j=sum_(i=0 to j-1) z_i.

Then d(t_j)=z_j for j>=1 by telescoping. Thus each additional
temporary multiplication passes the old spill into v and
only its **next** remainder is separately charged. The
calculation includes the component along Y; there is no
assertion it has a favorable sign. Any fixed number of
these stages is polynomial and may be offered jointly,
with independent coefficients per basis direction. More
generally take a fixed polynomial bank of temporary shifts
and apply the **compressed** recurrence, projecting each
z_(j+1) onto that bank by an exact Gram calculation. All
resulting sums are already in the bank if z_0 is included.
In this case use the true d(t) of (L1), not just the last
compressed vector. The Gram solve in (L2) includes all
such sums without explicitly iterating. This does not
license unbounded powers via unbounded tensor products.

A useful check on the whole construction is to write a
failed projection as a normal equation. Let r=y-a=(r1,r2).
Then

    r1 perpendicular to L,
    r1-(1-T)(Id-P)r2 perpendicular to D.                        (L5)

Here the order of the operators follows by transposition.
If (L2) failed both r1 and r2 are within 2 lambda ||Y||
of Y. Thus a miss constrains the *same* two nearby
vectors on the entire fresh and temporary spaces.

## 3. Apply this before each cut, not only after fitting

Use the prefix construction in [corrected-cuts](corrected-cuts.md),
with the following changes. Replace Y,W by y,Z. Place
every variable prefix-suffix function in the **first**
coordinate only. The space after boundary i is now

    K_i= Z + (L_i,0),    q_i=P_(K_i) y,   F_i=||q_i||^2.

One may include the fixed (span(B,C0),0) as part of Z
throughout. At initialization L_0=H, so
||Y||^2<=F_0<=2||Y||^2. We no longer assume y or q_i
perpendicular to Z. Use (R3) verbatim for the direct sum,
with the prefix projection zero on the second coordinate.
The retained product >=4 lambda^2 still suffices since
F_0>=||Y||^2. C0 is fixed in advance of this chain, with
no circular anticipation of later choices. After the chain
one can also redo (L1)-(L2) with the full accepted-candidate
zero space as I0, testing the result separately.

Here are the changes in the estimates. At the start of a
boundary the empty prefix choice keeps Z, so the initial
error is **at most** F, not necessarily F. The inner
residual R=q-P_K q is still perpendicular to Z, since
Z is always included. Use (p v,0) in (R5)-(R7), allow
arbitrary z in Z in (R6), and take the distance in the
direct sum to Z. The induction begins with this smaller
initial error, the gains sum to at most F r_i, and the
last error is still F(1-r_i). Thus (R8)-(R10) hold with
no change. For the arbitrary-direction version take M
from the **first** coordinate of R. If M=0 then R is
orthogonal to the preceding space, and hence is zero.
The rest of the contraction and rounding proof is unchanged.

This is a way to receive credit for cancellation by every
old zero on a tentative prefix, even at the last available
power. The charge includes the actual defect. If a tentative
prefix is later dropped no new equality from that choice
is assumed. The only fresh tests actually paid are C0
and the final bounded prefix chains with last-block indicators.

## 4. Costs and open step

All fits here are rational Gram calculations. Compute P,
the d(t) columns and the direct-sum projection anew, using
common denominators per layer and independent Gram sublists.
Each direct-sum inner product is a sum of two contractions,
not a new path alphabet. A fixed number of temporary powers
and projections costs polynomial bits by the audit; for the
bank variant no powers outside that fixed cap are required.
Temporarily taking T v for extraction uses the same fixed
number convention. None of v,d,t,A, the Gram solutions or
the projected q_i are carried as next-round input cores.
Thus for any fixed temporary and fresh caps and fixed k
the work is bounded poly(N) at any fixed source polynomial.
A circuit exit is still an h-letter path up to internal
blanks, charged as such in the two-class transfer. Use
the exact sign and table checks of Q206; a failed projection
is not an output circuit.

**First open step.** Establish (L2), a score exit or the
measured decrease on enough of the actual histories to
supply the per-call success floor. The full correction is
available on every residual, but controlling the signed
leakage and the cost of the retained first-coordinate
chain is unresolved. I do not have a general B proof.
