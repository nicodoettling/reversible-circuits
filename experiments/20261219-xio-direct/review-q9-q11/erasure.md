# Q58 audit and one layer for an actual disclosed carry

20 December 2026. **Keep, internal proof; application conditional.**
[December B](../plan.md), N=2^n, rightmost acts first. Reviewed
[Q58](../erasure-comparison.md) (SHA256
97207210788106f4340de5fdee360e0acf52b6c7f6fe643e4bdafacce6c7281a).
For [Q59](../erasure-counters.md) (SHA256
58c0ec8e5eaa9485d2b7e2d4d778e637d18b6db4e5c083e9e10a8aa4b0b609a9)
there is a simpler **one-layer** alternative. It needs no grid of
suffixes, even if m grows. It allows average error a small fixed
constant times the single-call gap complement delta, instead of
delta^(1+xi). It does not construct an issuer. No new assumption,
experiment or external theorem on primitives.

## 1. Review of the fixed-m result

**No blocking issue found.** Use Q58:12-32's generative order.
Conditional on a label and its mode the channel uses fresh coins
and no root or edge data. In particular, given Z_1=z and the
remaining modes, the conditional law of the incident root and
decoration depends only on X_1, even on one-sided support.
The fresh simulations used by C must be independent of the actual
evaluation conditional on z. For r coordinates, trial count
>=r/(zeta lambda^2) and Bernoulli variance <=1/4 suffice before
rounding. All predicates on the resulting R categories can be
hardwired for fixed m. This gives TV<=beta on the randomized
category laws, by maximizing over a single subset, not by adding
R individual gaps. The minimum common mass construction also
works at beta=0,1 by omitting the unused branch.

At Q58:92-127 use the larger of the two masses p as advice for
each retained category. Given actual A, the first hit has the
conditional first-edge/record law at that A and category, and
is independent of the remaining channels given A. The desired
root density relative to the original root is h/p; the obtained
subdensity is 1-(1-h)^Q. In fact

    h-p(1-(1-h)^Q)=(h-p)(1-(1-h)^Q)+h(1-h)^Q.

This holds also at h=0. Thus the loss is at most
(rho+1/(Q+1))/p<=2 lambda. Estimation loses <=2 lambda+zeta/p
in the advised conditional mean. On the other side only the
unconditional error and R eta discarded mass are used. The sum
at line 135 fits, and induction averages over categories rather
than summing their approximation errors. Continuations need no
posterior oracle. Fresh flags may be fixed first only when
independent of the labels and mode draws as used in Q59. The
proof is linear in test size, but R=(1+1/lambda)^(2^(m-1))
is expensive. Section 4 gives a general alternative.

## 2. A direct carry lemma for growing m

**Proved.** Use exactly Q58's star, samplers and (58.1), m>=3.
Let 0<delta<=1. Require single-record gaps <=1-delta. Choose
independent fair bits b_i, independently of the star's public
data, and put

    a = sum_i b_i mod 2,      w = (sum_i b_i-a)/2.

Use the two conditional laws given a=0,1. The test sees the
entire star and **w**, plus common randomized postprocessing,
not the b_i or a separately. Independent public flips of the
channel modes can be fixed throughout and undone in the proof.
For 0<eta<=1/2 the acceptance gap is at most

    2 eta + sqrt(2/(m delta) + rho/delta^2).                        (1)

It suffices to take the single-record guarantee at the cost of

    T = ceil(2 eta^(-2) ln(4/(eta delta)))

copies of the given test and fresh conditional star samplers,
plus polynomial-in-T counting and a hardwired subset of T+1
possible counts. For size S and total auxiliary cost A_cost
per star draw, e.g. O(T (S+A_cost+1)+T^3) suffices. No product
of these budgets over the m positions is needed.

### Local categories

Encode the test by D in {-1,+1}. Its Boolean gap equals
|E[(-1)^a D]| under the unconditioned fair bits. Put

    M_i = {sum_(j!=i) b_j even}.

This event has probability 1/2 independently of (b_i,Z_i).
On M_i we have a=b_i and w=sum_(j!=i) b_j/2, so the carry
can be supplied without knowing b_i. Define

    r_i(z) = E[D | Z_i=z, M_i].

The same expression applies at either fixed b_i giving z
positive mass. Indeed sample the root and i-decoration from
X_i, draw the other bits uniformly subject to even parity
(one completing bit), then draw their edges, records and the
postprocessing. This is precisely the conditional law; the
actual carry has been retained. It is not a law conditioned
on the success of any other estimate.

Given z, make T **fresh** independent such trials and let
C_i be their number of positive outcomes, rhat_i=2 C_i/T-1.
Use independent coins for these trials at every i, disjoint
from the real star conditional on the supplied record. By the
single-record bound applied to a hardwired subset of counts,
the two count distributions have common mass at least delta.
Take any common submeasure of mass exactly delta. For analysis
alone retain a record by a flag H_i in {0,1} with probability
at its count equal to the submeasure divided by the probability
of that count in its actual mode (zero on unused support).
Only this proof flag depends on b_i, not the count test.
This needs no implementation or common sampler. We have

    E[H_i | b_i=t]=delta,        E[(-1)^b_i H_i rhat_i]=0.

Conditional on each z, the probability of estimation error
>eta is <=2 exp(-T eta^2/2). Thus, **without** conditioning
the estimate on the retention event,

    |E[(-1)^b_i H_i r_i(Z_i)]|
       <= E[H_i |r_i-rhat_i|] <= eta delta+4 exp(-T eta^2/2)
       <= 2 eta delta.                                               (2)

### Counting opportunities with a common root

Let W=sum_i H_i 1_(M_i), mu=E W=m delta/2. Conditional
independence of the fresh trials from the actual context
given b_i,Z_i, and the definition of M_i, give exactly

    E[(-1)^a D H_i 1_(M_i)] = E[(-1)^b_i H_i r_i(Z_i)]/2.

So |E[(-1)^a D W]|<=2 eta mu. No joint simulation of
conditional stars from several given endpoints is involved.

For t=0,1 write h_it(A)=Pr[H_i=1 | A,b_i=t]. The flag,
averaged over the own-channel fields and fresh estimation
coins, is a [0,1] function of X_i for each t. Hence
E|h_it(A)-delta|<=rho by (58.1). For i!=j, given A and the
bits, these flags are independent. This is exactly where
reusing the incident edges in two category computations would
be invalid. The two events M_i,M_j require b_i=b_j=t and
parity t among the remaining m-2 independent bits. Thus

    E[H_i H_j 1_(M_i) 1_(M_j)]
       = (1/8) sum_(t=0,1) E[h_it(A) h_jt(A)]
       <= (delta^2+rho)/4.

It follows that Var W<=mu+m(m-1)rho/4. Replacing W/mu by 1
inside the signed expectation loses <=sqrt(Var W)/mu, giving
(1). This works with arbitrary dependencies of D on the full
edge information. At m=2 the parity of the remaining zero
bits is fixed, so the 1/8 identity is not asserted. For m=1
there is no extra comparison to amplify. At delta=1 the
disclosed carry still matters; (1) does not claim zero gap.

For small m delta the same calculation with W instead of W/mu
gives the alternative bound

    gap <= 1-(1-2 eta) mu + m(m-1)(delta^2+rho)/4,                  (3)

since |1-W|=1-W+2(W-1)_+ and 2(W-1)_+<=W(W-1).
Thus the leading complement m delta/2 for sparse blanks is
available without a many-category comparison.

## 3. Application: replace all added layers in Q59

**Conditional implication.** Keep Q55 levels 0,...,d and use
**one** more level of dimension 4 D_d and width
H_next=H_d 2^B, B=ceil(n^(4/3)), with E* from Q59. For
example choose delta=2^(-ceil(sqrt(n))); more generally take
delta=2^(-a0) with a0>=0 any efficiently specified integer o(n).
With C0 from Q55, set

    K0=2^20 C0^2,   m=ceil(K0/delta),   eta=1/(256 C0).

Seek the stated Q59 leaf syntax and price at this new dimension
and width, with full gap <=1-delta and average failure at E*
at most **delta/(4 K0)**. Use Q59 Section 2 once with K=m,
J0=1. Uniform bits conditional on parity a are exactly that
counter sampler. Under comparison, reparameterize with the
supplied u,theta,e and independent v_i; in particular

    r0=u-sum_i v_i+2 w theta.

Use Q59:73-90's box substitution and its displayed inverse
formulas at j=0. Reconstruct the public h_box as a full
residue, rho and V from the neutral records, without a mode.
All sibling programs and shared bank uses are regenerated on
their actual data. Public flags f_i can be fixed first. The
parent test, including the displayed residual, can therefore
be used in (1). In a local trial M_i fixes the way w is
computed, not its value. No extra input bit is needed even
at the endpoints w=0 or w=floor(m/2).

With rho<=2^(-D_d) from Q54, the parent gap is at most

    2 eta + sqrt(2/K0+rho/delta^2) + 4 m L 2^(-B)
       < 1/(16 C0)

eventually. The last term covers both sides and all m box
changes. The Q59 ordinary marginals still hold for each
fixed bit before the fresh flip; no joint correctness of
the child programs is assumed. The union error is at most
(K0+1)/(4K0)<1/3 and the radius is at most
m(E*+H_next)<=2m E*<E_d eventually. Thus these are exactly
the Q55 bottom rates. This proof uses neither the larger
fixed J0 layer nor the small-gap iteration of Q59 Section 4.

For a0=o(n) this adds 2^o(n) nodes and storage factors, a
single additional lift and O(log(m+2)+log n) arithmetic depth
above parallel readings and dot products. The carry is an
integer with O(log(m+2)) bits. The proof uses T=O_C0(1+a0)
copies at just one descent, composing with Q55's poly(N)
test budgets. The usual fixed public controls are indexed
by the actual node, reusing public tables, not recomputing
every possible control at each gate. The Q55 price remains
2^o(n)(L^(1-gamma)+L^(1/4)).

**Optional larger m.** Even a0=ceil(alpha n), alpha>0 fixed,
works with a length debit. A conservative sufficient condition
is 129 alpha < ell min(gamma,3/4), where log2 L>=ell n
eventually uniformly over the Q17 range, and gamma must hold
for this leaf algorithm. Indeed a carry-save reduction of m
summands with parallel final carries fits fan-in-two AND/NOT
depth <=64 log2(m+2)+O(log n) as in Q10 Section 6: each
three-to-two stage takes <=10 levels, and the excess number
of summands above two shrinks by a factor <=2/3. Products
by the carry and per-trial corrections are parallel leaves.
Allowing even an extra m for all children, the whole-product
debit is at most (m+2)^129 poly(n). The data of the added
public banks grow linearly in m; a fixed position still uses
one scheduled whole-row lookup. The resulting price absorbs
into a smaller fixed saving. All other estimates above,
including H_next<=E*, 2m E*<E_d, the single-record sizes
and bounded generation, still fit since log m=O(n).

**Scope.** Keep Q55's shared-preprocessing convention, Q18,
Q17 and all separate downstream inputs, verification, exact
fallback, finite prefix and fresh calls. This changes a
sufficient publication task, not the independent premises.
The first missing step here is a short leaf meeting both
rates at once; no construction of that leaf is claimed.

## 4. General Q58 without a grid of suffixes

**Proved alternative bound.** For arbitrary m>=1 the same
conclusion (58.2), simultaneous in b for one D, follows with

    rho <= eps/(16m),    size (C m/eps)^(C m) (S+A_cost+1),          (4)

for an absolute sufficiently large C, taking A_cost to include
a full auxiliary draw, field lengths and mode indices. This is
still exponential in m, unlike the specific comparison (1).
Work with a scalar signed mixture instead of approximating
all suffix expectations at once.

For real weights x on k-bit strings write

    R_k(x)=max_(0<=g<=1) sum_b x_b E g(E_beta(b)).

It is homogeneous for nonnegative scaling and subadditive.
Split by the first bit into x0,x1 and put x+=x0+x1. Since the
three possible first erasure outputs admit separate tests,

    R_k(x)=beta(R_(k-1)(x0)+R_(k-1)(x1))+(1-beta) R_(k-1)(x+).

We prove that the x-weighted acceptance of any admissible
test on k remaining channels is at most

    R_k(x) + k eps/m ||x||_1.                                       (5)

At k=0 use constant acceptance. Normalize ||x||_1=1 for the
step (zero is trivial). For v on suffixes put

    c(v)=R_(k-1)(v)+(k-1) eps/m ||v||_1,
    c0=c(x0),   c1=c(x1),   c+=c(x+),   d=c0+c1-c+ >=0.

Let P_s denote the first-record law in mode s. Given z, let
F_v(z) be the sum with weights v of the suffix-mode conditional
acceptance probabilities using a fresh incident root, as in
Q58:58-64. In particular F_+=F_0+F_1 in the obvious notation.
The quantity to bound is E_0 F_0 + E_1 F_1.

### A continuation inequality without small probabilities

Put t=eps/(16m), Q=ceil(1/t). For any of the three v above
and either s, let H be a selection event computed from z and
fresh auxiliary coins alone at the cost allowed below. Then

    E_s[1_H (F_v-c(v))] <= rho+1/(Q+1).                             (6)

Indeed let p be its probability and h(A) its probability at
the root. Run the Q58 first-hit continuation with Q trials in
mode s, and H as its event. For each suffix setting, weight
its acceptance by p. This differs from the original joint
acceptance with H by at most

    E|h-p(1-(1-h)^Q)| <= rho+1/(Q+1).

The comparison uses new coins to form H, so the selected
test on the remaining experiment does not know any suffix
mode. Combine with weights v (norm <=1) and apply induction
to that one continuation test. The result is (6), without
division by p, even when p=0.

### Only one scalar estimate

Form Y estimating F_0(z) to expected absolute error <=t at
each z. Average ceil(1/t^2) independent trials in [-1,1].
In one trial choose suffix u with mass |x0(u)|, contribute
the sign of x0(u) times the conditional test bit, and use
zero on leftover mass. All draws use new incident edges.
Arbitrary real weights require no efficient sampler: this is
a mixture over hardwired tuples of indices and signs, each
of bounded description size. All circuit inequalities apply
to each fixed advice/coin string and thus to their mixture.
For (6) use independent draws of this mixture in the Q
trials. In particular no tuple depends on the actual root.

Let U=clip(c0-Y,0,d). We have E_1 U-E_0 U<=beta d by
the first-record gap: for d>0 write U/d as a mixture of
thresholds on the finite integer counts, with cutoffs as
advice. For d=0 the bound is immediate. Pointwise,

    F_0+U-c0 <= 1_{Y>c0}(F_0-c0) + |Y-F_0|,
    F_1-U-(c1-d) <= 1_{Y<c0-d}(F_1-c1)
                    + 1_{Y>=c0-d}(F_+-c+) + |Y-F_0|.

For the second inequality U=d below the cutoff and
U>=c0-Y above it. Use (6) on the first event in mode 0
and on the other two in mode 1. Adding gives

    E_0 F_0+E_1 F_1
      <= c0+c1-(1-beta)d + 3(rho+1/(Q+1))+2t.

The first three terms c0+c1-(1-beta)d are at most
R_k(x)+(k-1) eps/m by the erasure recursion and the triangle
inequality for the weights. The rest is <=8t. This proves
(5). Each step makes at most a polynomial in 1/t copies of
the previous test and samplers with polynomial overhead in
1/t times field lengths, hence (4). It never lists all
suffixes or all possible conditional probabilities.

Finally the erasure acceptance vectors for 0<=g<=1 form a
compact convex set whose support function is R_m. Adding
the closed sup-norm eps ball adds eps ||x||_1 to that support
function. Inequality (5) for every signed x puts the original
acceptance vector in this sum by finite-dimensional separation.
This proves the existence of **one** g_D for all b, not one
function per signed mixture. As in Q58 this is an expectation
comparison only, with no simulator for a whole collection of
tests asserted.
