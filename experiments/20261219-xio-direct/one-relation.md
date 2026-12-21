# Q165. One common correction, no balance expansion

21 December 2026 on 146675c with the direct drafts.
[Q164](rank-shift.md), [binary omission](constructive-resume/omission.md)
Section 2, [Q160](fair-tiles.md) and [Q159](balanced-quotient.md).
**Alternative actual joint issuer and partial proof. Not B.**
The modular version needs a signed difference, not XOR of
coefficient vectors. The whole change across all possible
designations now has just **one** direction on the coefficient
side. Moreover its small integer remainder is the product sum
for *all* packets with the same sign. The comparison is for
one fixed designation at a time; it does not supply all simulated
publications at once.

## 1. Input and output of a group

Keep Q164's exact B quantifiers, revised dimensions, last-cycle
law and ordinary inputs. One group contains T real records
numbered 1 through T. Generate **one** further packet at 0,
independently with the same D as in Q160. A packet j consists
of the full Q160 tape including the two ports. Per tile use

    d1=R2+2n^2,      Y_j = A_j B_j + D z_j      over F2,

with z_j the concatenated supplied port columns; this is the
actual answer before taking any quotient, on the whole M.
Here A_j incorporates its switches and the product is formed
tilewise. Use the single shared bit control

    U = XOR_(0<=j<=T) Y_j.

In Real use every input to compute this control. In Sim on
target i, use the supplied M-bit answer there, arbitrary if
necessary, and the actual answers elsewhere. Sim generates
the same additional genuine packet 0. Neither the distribution
nor the computation of U needs an extra pad-switch comparison.

Real omits 0. Sim omits i. In the fixed T+1 positions draw
one modular track per position by Q164 Section 2 at inner
width d1. An omitted track has fresh uniform matrices and
uniform responses, and **no use** of an omitted key, factor
or error. All other tracks are populated with their actual
factors. As in Q164 let H=[D | U], take Y0 of (164.1) with
j=(T+1)d1(d0+1), and write b_U for the formal coefficient
of the last H column. For a populated j the contraction of
(164.2), now with H coefficient (z_j,0), gives a private h_j
such that

    Y0 h_j = Delta Y_j - e_j f_j    mod q.                    (165.1)

There is no first-pivot normalization, no external correction
and no private coefficient using the given answer at an
omitted position.

Use (164.4) with these T coefficient rows:

* Real: h_j at every real j.
* Sim: unchanged rows for j!=i, and for j=i use

      h'_i = b_U - sum_(j!=i, 0<=j<=T) h_j.                   (165.2)

Use the signed integer sum **without** reducing the final row
mod q before the stated algebra. The issued S times that row
is insensitive to that choice. The reading on the changed row
before the outer error is Delta Y_i plus the sum of all the
other product errors, mod q. Indeed Delta U minus Delta times
the integer sum of the other bits is Delta Y_i mod q even
when several bits are one. Thus this reading is correct even
for an arbitrary supplied Y_i. The inner bound in Q164 Section
3 increases only to (T+1) d1 B0^2. The same strict margin holds
for every tape. The number of terms in a tile decreases from
O(poly(n) T^2) to O(poly(n) T) before any auxiliary list.
Q164 Section 5 still pays for every position and every group.
There is no comparison claim based just on this correctness.

## 2. A designation-independent middle law

In the comparison all real inputs are provided, including i.
Install the helper track at 0 in Real, do the middle change,
and erase the track at i. The two inactive steps cost in total

    4 Ebox(m W d1,B0).

Indeed in the first step h_0 is unused and in the last step
(165.2) needs no h_i. All public processing uses the supplied
matrices and responses. No coefficient from a track being
changed enters the upper steps. The simulator may use all
the other actual tapes. At a stopped branch those tapes
are exactly the supplied data; at a completed branch the
designated packet is needed only via its answer. Other groups
and all uses of D are generated as in Q164.

Between these steps all T+1 tracks are honest, with no side
choices or orientation bits. Set

    v* = b_U - sum_(j=0)^T h_j,      E* = sum_(j=0)^T e_j f_j.

Then, simultaneously for every possible designation,

    h'_i-h_i = v*,         Y0 v* = E*    mod q.                (165.3)

The last identity uses Delta times an even vector, not
cancellation of integer carries. In particular E* has an
explicit integer factorization of width (T+1)d1 on each tile.
The actual law of the tracks, the public map, the true list
of packets and the tuple (v*,E*) here are independent of
which designation will be requested. Nothing in that law
requires resampling a private tape from a supplied answer.

One consequence is that a **single** proof witness t with
R t=E* mod q, ||t||_infty<=H1 in an admissible public
dictionary R suffices for every designation. Apply Q164
Section 3 using the centered lift v of v* modulo q. The
outer change uses S v=S v* mod Z, so the bound 2q required
there is automatic. In a proof that programs several rows
at once, the same response can instead be offset by S times
an arbitrary prescribed binary vector a, yielding

    H0 -> H0 + a (v*)^tr.

In (164.6) replace the single S of the low translation by
|a| S. The other charges need no repetition, since the
unknown ordinary column is used only once. The middle
comparison here only needs a=unit_i. The multiple change
is an algebraic permission, **not** a simulator omitting
several inputs: (165.2) would then require missing peers.

## 3. What one extra control would buy

A useful accounting fact is that a single arbitrary M-entry
integer control of norm <=H1 fits the group price even with
poly(n)-bit entries. Use it as R with one column, expand by
bits and handle it separately from both long sums of Q164,
in both the high and low reads. The earlier total stays
unchanged up to poly(n). If that control could always be E*
on the two-honest endpoint, t=1 would suffice. But E* itself
uses a missing error at either inactive step. Its length
is not the issue. Directly printing it in the middle and
using a fresh independent value at the inactive endpoint
is **not** justified by the ordinary proof. The public
controls in this argument must be generable through both
inactive steps, or those steps must be replaced with actual
new comparisons.

Thus the target may also be posed for one sum, one supplied
answer, one honest helper and one common direction, not a
separate hidden direction at each of T unrelated pairs. A
proof of that middle change with all fields and within
1/(128*2^100) would suffice via Q164's stated dependencies;
none of the comparison tasks here is a new premise. This
note proves neither the required change nor a compact way
to issue that aggregate correction.

The [first review](discovery-resume/q165-audit.md) and
[second review](constructive-resume/live-factors.md)
Section 1 check the single-omission sign and inactive steps.
[Q166](cross-masks.md) uses the small congruence without
requiring the aggregate as a separately issued control. It
has its own outstanding comparison.
