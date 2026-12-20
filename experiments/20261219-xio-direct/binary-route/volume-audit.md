# Q71: audit and stronger exponent

20 December 2026. **Keep, no blocking issue found.** [Checkpoint](volume-audit-checkpoint.md).
[Q71](../volume-votes.md), December B, accepting [Q70](../abstaining-votes.md)
Sections 3-4 and [Q32](../fixed-subcubes.md) as interfaces.

**Improvement, same (71.1).** Even unchanged the displayed charges
allow eta=tau/8. For **eta=7 tau/8** retain the loss cutoff but use

    good volume <= D 2^d/(16 n^2),    nu = 2^(ceil(log2(4 n^2))-2d).

Bad problems now cost, before polynomial table factors,

    N 2^(-4d) + 16 n^3 N 2^(tau n/8-d).

The coefficient mass on a good problem is <=1/(16 n^2 r theta).
Weighted margin >=1/2 gives an active term of gain >=8 n^2 r theta,
hence after multiplying by r/theta gain >=8 n^2 r^2 >= nu.
Conversely nu>=4 n^2 r^2 so the rounded gain in original weights is
>=(theta/r) nu/(8 n^2)>=r theta/2. All estimates below still hold.
Use the poly(n) 2^(h-d) cap, **not** the optional 2^(h-d/2):
even on a bad problem reaching all weighted gain checks Q70 gives
that first bound. Otherwise use a literal table. Including program
counts the total is poly(n) N 2^(-7 tau n/8), as d>=tau n-1.

**Checks on the proof.**

* Q71:57-101. Eventually h/n>=1/3, so the Markov exponent per
  omitted position is <=1/8-(1-exp(-1))/3 < -1/32. Multiplication
  by 2^(tau n/8) and all polynomial factors still beats 2^(-6d).
  Pinning preserves both sums, even for intersecting omissions.
  At cap 1/(rD), good weighted loss <=r. The original volume cutoff
  gives normalized gain >=2^(-5d/4)/2 as claimed.
* Q71:103-128. The two index lists are tagged separately even for
  coincident maps. The symmetric weighted test has Frobenius norm
  <=sum w'<=1, independent of collisions. In [Q52](../tuple-margin.md)
  Sections 2,5 the step nu/2 saves nu^2/4 before rounding; grid
  nu^2/(256 m^2) costs <=2m epsilon+epsilon^2<nu^2/8 for
  epsilon=nu^2/(256m). Initial squared distance <=m^2. Adding I
  does not alter cross entries. Coordinate error <=nu/(384m)
  changes each dot by <nu/16. Both inverse gains are poly(N);
  the Q70 weights need only rational, not dyadic, arithmetic.
* Q71:132-166. Each even moment is <=(8n)^n by pairing.
  With m<=2^(1+ceil(z/2)), 8m^2(8/n)^n=o(nu) in both versions.
  Conditional moments up to 2n use polynomial-bit rational sums.
  A coordinate of magnitude >=n costs >=8m against a first term
  <=4m. Independent threshold intervals thus achieve nu/(8 n^2);
  the original nu also exceeds 4 n^2 r^2 eventually.
* Q71:170-198. Activity is exactly 2^z. The tables plus membership
  cost poly(n) 2^ceil(z/2); gamma=1/3 gives tau<a gamma/10000
  and gamma z>2564d+Omega(n). Thus Q70's first term fits below
  2^(h-d); its exceptions cost poly(n) 2^(h-d). Mask conditioning
  fixes individual inclusion bits; for one point and side the
  remaining masks use disjoint coins, regardless of dependence
  between points. Common denominator (4B)^(H R0) suffices for
  their count law and the initial union estimate is <1. Full
  enumeration, convolution and verification are bounded poly(N).
  The selected h fits Q32 in both directions. No extension beyond
  the stated endpoint class is asserted.
