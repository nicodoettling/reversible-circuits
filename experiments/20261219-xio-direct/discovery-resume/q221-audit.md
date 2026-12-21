# Q221 short independent audit

21 December 2026, 146675c with direct drafts. [Q221](../pair-speed.md),
[Q219](../marker-window.md), [Q218 review](q218-audit.md).
**Verdict: main claims survive. The arithmetic repair below
is now in the revised Section 1; the revision checks out.**
The kernel here is Q217's ideal uniform adjacent pair resampling,
on the indicated component before expansion. No new experiment.

At t<=d^2/(8 log(2M)), (221.1) as initially displayed gives
1/sqrt(2M), not 1/(2 sqrt(2M)). One can keep the smaller claim:
use U=2K-I. It is symmetric with spectrum in [-1,1] by PSD
of K. It need not be stochastic. For independent fair signs
with sum S_(2k) the scalar identity

    ((1+cos v)/2)^k = cos(v/2)^(2k) = E cos(v S_(2k)/2)

gives K^k=E T_(|S_(2k)|/2)(U). The index is integral and
a degree <d polynomial in U cannot connect the starts.
The same tail estimate now gives K^k(x,y)<=2 exp(-d^2/k).
Thus the common mass is <=sqrt(2M) exp(-d^2/(4t)) by the
stated Cauchy-Schwarz argument, at most (2M)^(-3/2) at the
advertised time. The original weaker displayed inequality
and negligible-time conclusion were fine.

For (221.2), the component is connected, d>1 and the gap
lies in (0,1). The uniform eigenprojection has entry 1/M;
the normalized degree d-1 polynomial vanishes at (x,y) as
a matrix entry and suppresses the rest by the stated
factor since cosh(2 atanh w)=(1+w^2)/(1-w^2). This proves
the gap bound without any lower estimate of M.

For (221.3) the displayed deficit times R sum c_j equals
a/4 exactly. The relaxed Q219 argument gives the claimed
lower bound after division by L. With a<=b^5 and b<=L,
R<=16 L^7, so this is >=1/(68 L^8). The contradiction
is uniform since L^10 n^2/N^2=O(N^(-1/3) n^2) eventually.
A failing window has an exterior-fixed summand witnessing
it because the operator is block diagonal, including when
its kernel is multidimensional. Extra blanks can be slid
to the unused side, and the same frozen exterior and local
pairs form an isomorphic summand with the same window
coefficients when aligned at the relevant end. This does
not transfer the bound to the arc issuer or full triple
heat bath.
