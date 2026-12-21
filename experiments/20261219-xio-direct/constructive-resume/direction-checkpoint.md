# Q196 audit and bounded prices

Role 2, direct drafts on 146675c. [Q196](../direction-flow.md),
[Q193](../shared-read.md), [Q186](../uniform-word.md),
[contract](../plan.md). **Keep Q196 Sections 1-4 as a
dichotomy. New variant: a much stronger separation normalized
independently of the menu size.** No premise. This checkpoint
does not bound the number of menu enlargements. Proof only.

Use n physical bits, N=2^n, 0<beta<=1/128 a fixed rational,
r=floor(beta n), d=floor(r/2^28), p=2^(-d), h=2^(3r),
M=2^(floor(n/4)-6r), K=2^(floor(n/2)-10r),
L=2^(floor(n/2)-5r). All inequalities eventual. Chronological
positive distinct-wire NCT letters G with unordered controls
including no-op, removed on printing in rightmost-first order.
Use Q196's normalized real inner products, forward operators
P_g, balanced signs f and b (target and last coordinate),
true path s_0=f,...,s_h=b, lists of norm-at-most-one rational
vectors, masses, residuals r_(i,a), and J. All parameters,
lists and choices are table-only of polynomial size in N.

## 1. Checks

The direction of P_g^T in the local residuals is correct:
at a genuine edge it pulls s_i back to s_(i-1). The node
mass in Q196 is absolute incoming, not signed net incoming.
If the reached magnitude at a parent is <=mu then the
propagated magnitude down an edge is <=lambda. Ignoring
unreached labels and zero denominators can only decrease
the reached magnitude. Hence the error of unfolding into
real words is bounded by the **sum of norms** of the
residuals, even for emission totals greater than one at a
node. The extra zero mass in printing is global, after
computing the complete path masses, not added to each
local transition. The conditional expectation expansion,
one-site transfer with suffix totals, and the Q193
threshold and price apply as stated. In particular there
is a factor of >=1/8 for the final three-bit conversion.

For separation the change in scalar product contributed
by a unit mass is
<z_(i,j),v_(i,j)> - t <P_g z_(i-1,a),v_(i,j)>.
The second term can use either polarity. Thus (196.3)
and the chosen simplex vertex are valid. Q196's diameter
bound follows by summing the norm contributions of the
two copies of each edge mass, with only one copy at the
last layer and initial norm one. The decrease at its
fixed step is at least step times e/2. For the last cut
D_h(s_h)<=rho/M<rho/h, so equality of the telescope's
lower bound would still force an interior cut. The
support-function subtraction in (196.4) is distance
to the **symmetric** projected hull; the first-order
projection argument, zero option and inverse-polynomial
precision all suffice at a fixed polynomial round cap.
This is not a bound on the number of cuts needed, and
a proof assuming the old price tuple is fixed on
reoptimization would be invalid.

## 2. A different fit that does not dilute the price

Use exactly the same primal simplices. Against the linear
map r(lambda) use the product of **individual** unit balls
for z, including z_h=0. Find lambda,z such that

    sum_(i,a) ||r_(i,a)(lambda)||
        <= rho - M sum_i sigma_i + p,                            (A)

where rho and sigma are as in (196.3), for this z.
It need not be the residual tuple. To see the guarantee
without invoking a real optimization oracle, start z=0.
Choose a minimizing simplex vertex lambda_t by (196.3),
then project each component of z+eta r(lambda_t) onto
its own unit ball. Write D=2hM, eta=p/(4D^2),
T=ceil(4J/(eta p)). Against any feasible z* the inequality
for squared distances gives average regret at most

    J/(2 eta T) + eta D^2/2

in the maximization. For example, projection onto a ball
is radial outside; the difference from the projected
point to any point inside makes a nonpositive inner
product with the removed outward step. This proves
nonexpansion toward z*. The initial squared distance
is <=J. An approximate projection lying inside the
product with norm error xi increases squared distance
by at most 4 sqrt(J) xi + xi^2 per step. Take
xi=eta p/(64(J+1)), so total average regret stays <p.
Compute the projection by rational bisection and round
each coordinate toward zero on a sufficiently fine
common dyadic grid, allowing error xi/(2J) per physical
coordinate for the inward radial approximation and
again for rounding. This keeps bit sizes polynomial
independently of T. Take the average of all pre-update
z and the average of lambda_t. Maximizing over z*
yields the left side in (A); the averaged minima are at
most the minimum for the averaged z, giving (A).
The support computation on that right side is rational.

Use this exact decision:

* If rho - M sum sigma <= 1-65p, unfold the averaged
  fit. Its total error is <=1-64p. Q196's deterministic
  K-voter choice gives squared error at most
  (1-64p)^2 + M^2/K <= 1-32p. Here M^2/K<=2^(-2r).
  Q193 Section 4 then gives signed score >=4p in length
  <=2^o(n) K(h+1)<L. Only that literal word is emitted.
* Otherwise, simultaneously,

      ||z_(i,a)|| <= 1,
      rho > 1-65p,     sum_i sigma_i < 65p/M,
      ||z_(0,1)-f||^2 < 130p.                                   (B)

  Indeed rho<=1, and expanding the last square gives
  the claim. In particular the total slack **also**
  falls with p. This conclusion is independent of J.
  One may use the same dichotomy with any smaller
  polynomial lists and any other fixed rational cap
  with the corresponding printing variance allowance.

For any interior cuts with nonempty lists let
H_i(v)=max_a |<z_(i,a),v>| and H_h=0. Define D_i as
in Q196. Every genuine path satisfies

    sum_i D_i(s_i) >= rho,      D_i(v_(i,j)) <= sigma_i.

In (B) D_i is now 2-Lipschitz. Even more, for a true
unit sign s_i and a listed v of norm <=1 at distance
delta in either polarity,

    H_(i-1)(s_(i-1)) <= H_i(s_i)+sigma_i+2 delta.

So a near-closed chain of lists also has quantitative
force. This simple inequality by itself charges **all**
the distances, which can still be too costly. The
important outputs of (B) are the bounded prices, the
root alignment and the extremely small total one-sided
slack, not a claim that a near hit at the root supplies
the intermediate tables.
