# Q221. Probability overlap on the old pair walk and the window decision

21 December, 146675c with direct drafts. [Contract](plan.md),
[Q217](marker-bath.md), [Q218](rewrite-balls.md) with its
[review](discovery-resume/q218-audit.md), [Q219](marker-window.md).
**Author proof.** This closes the question whether the particular
longer-window certificate in Q219 can pass for Q217. It cannot.
There is no superpolynomial lower bound in N here. The proof does
not apply to the nonadjacent issuer of [Q220](arc-balls.md).

## 1. A direct overlap bound

Use the full uniform two-letter Q217 rule on the padded line,
N=2^n, n>=12, rightmost acts first, the distinct positive gates
and other letters exactly as specified there. Use the Q218 pair
of length-five identity spellings, in the conjugated layout
with the outside T held fixed. For any line length

    l >= 48(n+1)

the two starts x,y are in the same component of size M and
have graph distance at least d=N/8. The connecting path only
needs the indicated space. Work on this component. Put K for
one **random adjacent position** and uniform same-product
resampling there. The kernel is symmetric and positive
semidefinite, since it is an average of uniform block
projections. For every integer t>=1 their common mass satisfies

    1-TV(K^t(x,.),K^t(y,.)) <= sqrt(2M) exp(-d^2/(4t)).       (221.1)

Here and below cap upper bounds at one. This is a statement
about the line before any noninjective printing, not about
disadvantage or indistinguishability for the compiled words.

For a proof put T_j(cos u)=cos(ju); the addition identity gives
T_0=1, T_1=z and T_(j+1)=2z T_j-T_(j-1), so these are degree j
polynomials bounded by one on [-1,1]. Put U=2K-I. It has
spectrum in [-1,1] because K is positive semidefinite.
For S_j a sum of j independent fair signs use
((1+cos u)/2)^k=cos(u/2)^(2k)=E cos(u S_(2k)/2):

    K^k = E T_(|S_(2k)|/2)(U).

This follows entrywise by orthogonal diagonalization. Any degree
<d polynomial in K has zero (x,y) entry by distance. The others
in the expectation have operator norm <=1. Since
E exp(u S_(2k))=(cosh u)^(2k)<=exp(k u^2) by the power
series, putting u=d/k gives

    K^k(x,y) <= Pr(|S_(2k)|>=2d) <= 2 exp(-d^2/k).

Finally square the sum of the pointwise minima of the two
time-t laws. Cauchy-Schwarz bounds it by M times the sum of
their pointwise products, which is M K^(2t)(x,y). This proves
(221.1). In particular, at

    t <= d^2 / (8 log(2M))

the common mass is at most (2M)^(-3/2); for a negligible
upper bound in N one may replace log(2M) by log(2M)+n^2.
The number of letters A is <=N^5, so log M <=5 l log N.
At l=48(n+1) this gives negligible overlap up to c N^2/n^2
steps for a sufficiently small absolute c>0. It is the
combination of a long path requirement with reversibility
and the state count that upgrades the linear time threshold.
The PSD improvement and the corrected numeric specialization
follow the [independent review](discovery-resume/q221-audit.md).

## 2. A small global gap, certified without any stationary-mass guess

Write gamma for the gap of K. If gamma=1 then K is the uniform
projection, impossible since d>1. Otherwise use the polynomial

    p(z)=T_(d-1)(2z/(1-gamma)-1) /
         T_(d-1)((1+gamma)/(1-gamma)).

It has p(1)=1 and p(K)(x,y)=0. On [0,1-gamma] its absolute value
is at most 2 exp(-2(d-1) sqrt(gamma)): use T_j(cosh u)=cosh(ju)
by the same recurrence, with u=2 atanh(sqrt(gamma)) for the
denominator. Subtract the uniform projection. Its (x,y) entry
has magnitude 1/M; the norm is at most that same exponential
bound. Hence

    gamma <= (log(2M)/(2(d-1)))^2 = O(l^2 n^2 / N^2).          (221.2)

## 3. No fixed longer window will fix this certificate

For any integer b>=2 choose L=max(48(n+1),b), l=L+1. Use
Q219's weights c_j=j(b+1-j) on j=1,...,b, zero elsewhere,
a=sum c_j c_(j+1), R=4a(L+b)^2. In some window of this
component, including the two families of end truncations,
the operator W_s from Q219 has a **positive** eigenvalue below

    1 - 1/(16 (L+b)^2 sum_j c_j)                              (221.3)

for all sufficiently large n, uniformly for b<=N^(1/6).
Otherwise Q219 (219.1) with its stated relaxation at equality
would give

    gamma >= 1/(4 L (R+1)) >= c0 / L^8

for an absolute c0>0, using a<=b^5. This contradicts (221.2)
as L^10 n^2/N^2 tends to zero uniformly in this range. The
positive eigenvalue conclusion follows by the spectral theorem,
not by assuming the local ground space is one dimensional.

This failure is local to a **reachable** configuration. Each
window operator fixes all exterior letters. A failing local
component can be embedded into any longer padded version of
the same example: follow the shorter path to the configuration
on a segment, leaving the extra blanks outside. Align the
segment at the end in question for a truncated window, sliding
the initial line there by legal blank exchanges if needed.
For a full window use either alignment. Every local move and
its probabilities are unchanged because the window is still
the same pair refresh on the same local letters. Thus testing
only the longer lines does not evade the conclusion.

In particular no fixed b (nor any b polynomial in n) passes
the proposed test for every sufficiently large n. This does
not contradict Q219's sufficient inequality or its three-site
calculation. Do not spend further effort checking b=4,5,...
for this alphabet and this criterion. A weaker lower bound
allowed to be polynomially small in N, or an update that moves
more than eight lifted points, remains entirely possible.
For instance a single nonadjacent center flip in Q220 can pay
the whole lifted discrepancy at once.
