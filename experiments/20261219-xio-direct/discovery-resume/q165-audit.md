# Q165: one direction for all single omissions

21 December 2026 on 146675c with the direct drafts.
[Q165](../one-relation.md), [Q164](../rank-shift.md)
Sections 2-5, [previous arithmetic check](q164-audit.md),
[Q160](../fair-tiles.md) Sections 3-4.
**Keep the partial result.** No blocking algebra or price
error found. This is a forward calculation with the stated
ordinary bounds as black boxes. Not a proof of the compact
middle change, the upper transfer or comparison B.

## Reading and simultaneous identities

Write Ymap for the matrix called Y0 in (164.1), to
distinguish it from the packet at index 0. Take the
shared column coefficient b_U with zero tile entries,
zero D entries and a final one. Its image is Delta U.
One track has d1=R2+2n^2 inner terms per tile, including
switches incorporated on the left. With that track
populated, the prescribed contraction is, in order,

    (p A_j+e_j)(-f_j) + p A_j(p B_j+f_j)
       = Delta A_j B_j - e_j f_j.

Adding Delta D z_j gives (165.1) modulo q because
Delta=q/2 and the discrepancy in passing from the
integer sum to the binary answer is even. This step
does not involve the U coefficient. In particular no
peer needs a pivot coefficient computed using an
omitted packet.

For any supplied bit vector Y_i, using it in U, one has

    Ymap (b_U - sum_(j!=i) h_j)
        = Delta (U - sum_(j!=i) Y_j) + sum_(j!=i) e_j f_j
        = Delta Y_i + sum_(j!=i) e_j f_j             mod q.

The sums include packet 0. Nothing requires Y_i to
have a factorization. The sign of the last sum is
positive; an unchanged row has a negative error.
For example if three packets contribute ones and the
omitted one is among them, the signed bit difference
is -1 instead of +1, giving the same signal. At T=1
the omitted read uses just b_U-h_0. All products may
also be zero. After multiplying by S the largest
normalized inner error is at most T d1 B0^2/q; even
the stated (T+1) bound tends to zero. The other
uniform bounds of Q164 apply unchanged. No external
binary restoration is needed for this actual Y_i.

When **all** tracks are populated using genuine inputs,
choose one integer lift of each h_j. Then for every i

    h'_i - h_i = b_U - sum_(0<=j<=T) h_j = v*        over Z,
    Ymap v* = sum_(0<=j<=T) e_j f_j = E*             mod q.

Only the first is an integer identity. The integer
matrix [e_0 | ... | e_T] times the vertical stack
of the f_j has width (T+1)d1 and entries of magnitude
at most (T+1)d1 B0^2. Even M times this bound is
below H1=2^(3n^2) eventually. This is a factorization
of the specified E*, not of every lift of Ymap v*.
The common-law statement is for fixed genuine input
data in the middle; it need not hold on replacing
arbitrary supplied answers at different indices.

## Lift, outer change and counts

Center v* coordinatewise modulo q to v. Then S v
and S v* agree modulo Z since S q=Z. Given an
eligible t, recompute the Q164 integer correction
for **x=(v,-t)**, not for the unreduced v*. Indeed
H1<q eventually and x is in the modular kernel, so
x=Cplus b' over the integers with the stated bound
w' q+2. With the same lifts as in Rhi this gives

    Ymap v = R t + q Rhi b' = Rbar (t, q b')        over Z.

Centering *after* forming this identity and keeping
the old right side would not be justified. It is
the integer identity that leaves K0 unchanged.

For a prescribed binary column a of length T, use
one ordinary response column y with offset j' S a,
j'=0,1. Fix a, the witness rule and any exceptions
before this fresh input and the masks. In the uniform
case the translation preserves the law; in the
ordinary case the mask shifts are as in (164.6).
The high offset is zero modulo Z. Only the low
translation term in the bracket becomes

    k0 (T Bb + |a| S) H1/Jl.

The |a| term counts nonzero entries, not distinct
ordinary comparisons. Even |a|=T is allowed by the
exponents. This gives the stated matrix update;
it does not implement a simulator with several
missing peers.

For install at 0 the issued rows use no h_0. For
erase at i they use no h_i. In each step recompute
all public functions of the tracks, including the
high preprocessing and K0, using the supplied
matrices and responses. The fixed positions need
no random orientation. One left and one right array
per step give the total 4 Ebox(m W d1,B0), subject
to the Q164 interface on public computations. In
particular U is computed from the packet answers,
not the modular tracks.

The new inner length j=(T+1)d1(d0+1) is poly(n) T.
Even with the optional T^8 tile lists the replicated
cost is at most poly(n)(M/W) T^(184/5); W>=T^1024.
The D sum still pays at most poly(n) 2^(23b/30).
A single additional arbitrary integer column of
the advertised size has poly(n) bit planes shared
per group. Keep it separate in both products; use
the same signed lift reduced modulo Z q in the high
part, combining the totals before the exact shift.
This does not require T separate length-M controls.

**First gap.** The price would permit one such
column equal to E*, but its availability in the
all-populated calculation does not give a public
construction across the two inactive steps. The
middle change with admissible public fields remains
open. No auxiliary comparison is assumed here.
