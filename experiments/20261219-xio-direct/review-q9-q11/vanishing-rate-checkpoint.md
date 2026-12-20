# Q86 checkpoint: parameter and count check

20 December 2026. **Keep, conditional at internal proof level.**
[Q86](../vanishing-rate.md), [December B](../plan.md), N=2^n,
rightmost first, same wires, complete comparisons and enlarged
nonuniform poly(N) sizes. I check the positive implication,
not the premises themselves.

* (86.1): at fixed 0<kappa<1/2, M and N are polynomial in k,
  r=(6+o(1))p and [X | W] has k^2+2k+2 columns. The marked
  proxy error 2t vanishes; width slack is 1-2 kappa. The two
  example rates work at these parameters.
* With g=c/(n^2 r), the threshold satisfies L^2/n =
  min(sqrt(n),g^(1/4)) -> infinity, and L^2 sqrt(r/c)
  <= g^(-1/4). Thus the binomial tails are negligible in N,
  not merely o(1). The actual mean at fixed weights differs
  from Mc by at most 2 L sqrt(Br).
* The PGF ratio has the stated direction: the two count masses
  at j equal their tilted masses times their respective PGFs
  and the common factor z^(-j). The largest-atom bound needs
  only the B-w2 summands, with variance asymptotic to Mc after
  tilting. Their spare variance being omitted does not warrant
  equality of laws, but suffices for the one-sided bound.
* At fixed count the full permutation makes the pattern uniform.
  The conditional affine matrix map is bijective, and the gate
  uses only the count. The common zero on rejection transfers
  the signed gap of the central submeasure divided by A0, not
  the gap of a conditional test. No omitted conditioning cost.

Next: subsample outside the protected part to accommodate c=r
itself and give a protected confidence release with a larger
number of predetermined classes. The general leaf remains open.
