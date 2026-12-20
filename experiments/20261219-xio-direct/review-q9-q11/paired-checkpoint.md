# Q73: address, correlation and packing checks

20 December 2026. **Keep, conditional** on the explicitly missing
issuer and stated ordinary terms of [Q73](../paired-probes.md),
[December B](../plan.md), N=2^n, rightmost first. No blocking
issue found in Sections 2, 5 or 6. This is an internal proof check,
not certification of an issuer or of an external premise.

* **Lines 78-110.** The fraction above delta/2 is at least
  delta/(8-delta). Uniform deviations delta/8 cost at most
  2M exp(-125 n^2) by range five. On the good event every
  retained address has mean at least delta/4. The rescaled
  statistic costs five times the one-call gap, and replacing
  the four right streams is legitimate after marking, since
  the statistic uses just the equality bits. Hardwire m, with
  the same negligible bound at every m. Thus delta/8 for the
  marked conditional difference is conservative. Conditional
  on this independently drawn D, each copy has miss probability
  <=J/|D| per name. The power n^2 uses **independent maps given
  D**, not just pairwise independence within one map. Selection
  of a representative never conditions the comparison.
* **Lines 217-264.** Hold the boundary values, names and offline
  choices fixed in the ideal law, not d or bank coins. At an
  unequal shared comparison the product of the bits is zero, so
  the centered correlation is -p/(1-p)=-1/4. B0 is independent
  even though its left key recurs: its right ideal colors are
  independent and a fixed left color gives the same marginal.
  Given the columns the conditional means are the very same
  function F_m, since none of the calls gets its role, gates or
  maps as extra input. Independent pads and coins give the cross
  moment. The diagonal Fourier formula uses independence of
  **pairs across positions given U**, not independence of the
  two bits within a pair. This also covers a response depending
  on every other address.
* The singleton mass is >=(4/25)(delta/8)^2=delta^2/400.
  For every other nonempty set charge any one other position
  conditional on m in U, then sum by Parseval. The worst margin
  before multiplying by 1/H is at least
  delta^2(1/1600-1/4096)>delta^2/4000. The independent trial
  bound has exponent at least 31.25 n^2. In fact conditioning
  on the count of active trials allows just
  K=ceil(2*10^9 H n^2/delta^4): the count falls below K/(2H)
  with probability <=exp(-K/(8H)); given the active indices,
  Hoeffding costs <=exp(-K delta^4/(64*10^6 H)). Their sum is
  <=exp(-30 n^2) eventually. Only this accuracy bound uses
  conditioning on active indices.
* **Lines 273-320.** Use the row choices at E_T for boundary
  zero; the same representatives must be used on both incident
  letters. With all colors present, equality of rows is exactly
  equality of the current colors. Testing all pairs, finding first
  occurrences, taking the first five in order and checking that
  there are exactly five use parallel counts/thresholds of depth
  O(log(V+2)). The product is conjugate. No hidden boundary value
  is needed in the transferred failure test. The uniform-law
  color and score bounds are unioned, not multiplied. One a_*
  per row-copy is sufficient; 4+2+4 independent probe slots
  per trial, not twelve. Rounding is negligible.
* Precompose each allowed control, including address tests and U,
  with one total representative lookup per copy (dummy if unused).
  Apply the copy selector **after** the full reader for that copy.
  An arbitrary test on its A5 product costs constant copies by
  [the whole-product rule](../binary-route/plain.md), Section 4.
  No row-dependent lookup or M-fold expansion. All option counts
  and reader copies together cost (I+J) M^(1-gamma) 2^o(n).
  log M=b+o(n) and all auxiliary multiplicities are 2^o(n);
  the stated saving, verification and endpoint fallback follow.

Next: eliminate the sparse selector and private permutations by
using identical ordinary streams, with a different issuer task.
