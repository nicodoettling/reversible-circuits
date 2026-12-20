# Q57 arithmetic checkpoint

20 December 2026. **Keep, conditional.** [Q57](../window-bit.md)
to [Q56 Section 1](../counter-bit.md), December B. I find no
blocking arithmetic or comparison error. No assessment of a premise.

* The leading bit of window j is bit p-1-j, including the last
  zero-padded window. At the stated parameters k<p, log r <=
  (log L)/512+O(log n), and the turn error on the honest input
  costs <=2 pi (r+1+w)/m < 1/16. The ordinary bank h is not an
  extra input to the one-bit leaf. Each Y is uniform even given h.
* For the optional 13/16 high-bit example, the displayed 1/2-o(1)
  lower bound alone gives 1/8-o(1), not strict slack. For
  t=sin^2 use sqrt(t)>=t+t(1-t)/2. On any translate of the
  q-point grid (q>4) the second and fourth sine moments are 1/2
  and 3/8 by summing the nonconstant harmonics. So the mean
  absolute sine is >=9/16. Apply also on the m-grid for a=1.
  The selected odd block loses at most 2 pi p/m and the key
  exception at most 2^(-D_d). Thus 13/16 gives >=3/16-o(1).
* In the comparison the bit differences are centered, independent
  with second moment 1/2 conditional on A, not conditional on y.
  The signed lift in Section 3 is integral by subtraction of the
  two unrounded expansions. The last two terms have total magnitude
  <=2 since m H_d/q=o(1). The bound L(r+8) follows from
  (s+t)^2<=2s^2+2t^2. The normalized tent square root has exactly
  2w unit steps before scaling. Tensorization plus Jensen therefore
  charges <=sqrt(3L(r+8))/w per side even with full operands,
  at most sqrt(27) beta/1024 for r>=1.
* In the replaced law draw the parent e independently of the
  supplied x,x',B,z, take theta=u-u' modulo q and reconstruct
  h=z-Delta modulo m. This retains the complete h,Y without
  using a sign. Use residue fields and never the raw sampling
  tape. Cumulative endpoints rounded down cost <=2 L w 2^(-n^2).
  Fixed row controls, bank reuse and the per-position charge
  follow [the Q55 audit](counters.md) Section 3.

These are checks of the conditional reduction. The algorithm for
issuing the short one-bit program remains open here.
