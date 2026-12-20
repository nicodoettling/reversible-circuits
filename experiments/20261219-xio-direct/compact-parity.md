# Q117. Short public questions for the average parity transfer

20 December 2026. **Author proof of a general transfer, not of
the remaining weak predictor.** [December B](plan.md), [random
parities, Q116](random-parity.md). Replace the J-bit vector
in (116.1) by O(n log n) bits for an inverse-polynomial-in-n
correlation target. No extra wires and no initialization. The
answer is still a single ordinary bit evaluated by a supplied
word (not a list). This is a different task from Q116, not a
claim that the two mask distributions are indistinguishable.

## 1. Sufficient task and conclusion

Use Q116 Section 1 with all of its source and comparison conventions.
Keep alpha,r,J,a,E,D,L. Replace rho by (n+1)^(-c) for any fixed
positive integer c. Put

    l=ceil(log2(2^22 (n+1) rho^(-4))),    q=2^l,
    K=GF(q),   delta=rho/(128 l).

Use a fixed polynomial basis as in Q115 Section 1; take lambda
uniform in the nonzero binary linear forms on K, and Z uniform in
K^r, independently. Identify the slots i with the binary cube in
K^r. After each affine phi the query on row u is the single bit

    lambda(F_u(Z)),    F_u(Z) =
       sum_i f(phi^(-1)(u,i)) product_b (1 + Z_b + i_b).          (117.1)

Indeed F_u(i) is the original bit at slot i. The variables of
this polynomial are the *slot* bits, not the live row variables.
In particular f itself need not have low degree in any basis.
The public mask entries can be evaluated individually in poly(n)
time, and the query at any depth has O_alpha,c(n^2) extra bits.
Evaluation of the sum can still require exponential time in n,
allowed here. The query law uses independent phi,Z,lambda at
each stage. No additional public reference values are given.

Use the Q116 uniform absolute score and complete response
comparison on this new random query law. For each original,
orientation and output bit require, at each length 0<=j<D,

    Pr_prefix[expected score of next response <rho]
         <= (delta/2)^(D+1).                                     (117.2)

The expectation includes the fresh extension and response.
The length-zero prefix is empty. The stronger formulation with
no exceptional prefixes suffices too. Output ordinary positive
n-wire words of length <=L with a designated bit, or blank.
As there, neither a prescribed test set nor a private correlation
condition after training is part of the task.

**Conclusion if supplied:** the same poly(N,s), exact, same-wire
comparison-B conclusion as Q116 including its common length and
negligible-in-N complete-output gap for polynomially many calls.
The rates may be small but do not vanish in the final exponent.
Below is a self-contained list and selection calculation; the
algorithm need not find a factorization of a polynomial in two
variables.

## 2. A trial and the hidden reference location

Define viability as in Q116 but allow probability <=delta of
a nonviable child. Then b_D=0 and
b_j<=(delta/2)^(D+1)+b_(j+1)/delta, so the root is viable.

Take any smooth w as in Q116. Draw phi and one uniform point Z
in K^r. The shared true reference on row u is the entire field
element F_u(Z). To print its bits later take l child histories
with this phi,Z and a uniform ordered basis of binary linear forms
on K. A basis is sampled by capped rejection as for affine maps.
Each of the l queries individually has the ordinary extension
law. Invert that public basis on the returned bits. Child coins
are independent given their queries. As before, during training
use true references and charge the printed discrepancies later.

For each slot i and each s in K nonzero use the point

    Z_s = i + s (Z-i).

At that point request a fresh response for **every** nonzero
binary form lambda. For the preallocated positions, randomize
their order by a uniform nonzero field scalar multiplying the
argument of all forms in the fixed enumeration, independently
of Z. Each position now has the ordinary random form law: the
action is free since a nonzero form cannot vanish on a nonzero
multiple of the whole field. One can use fresh such scalars
per point. Keep the actual labels. Each Z_s is uniform since
s!=0, even for the rare case Z=i; request the responses in that
case as well. Orient each by its uniform correlation and give
blanks independent fair constant bits. Evaluate on all n wires
as in Q116, at (u,(i,z)+c_s) where z denotes the ignored input
bits and a fresh uniform shift is used **per response**. All
shifts, orientation choices and forms are available to the
compiler. The response algorithm sees only its own query and
the usual original data.

If Z=i abstain at this slot. Otherwise normalize the direction
V of Z-i to have first nonzero coordinate one, and write
Z=i+t_* V. Reindex the supplied readings by t=s t_*. Conditional
on the line V, t_* is uniform nonzero. The readings indexed
by t and by actual form have a law **independent of t_***: at
each such pair the query is exactly the one at i+tV with that
form, the response and shift use independent fresh randomness,
and no ordering information is sent. Uniform orientation also
uses only that query. Keep every point including t_*=t. Do not
condition on which child computations succeed in this argument.

For a fixed address consider

    p(T)=F_u(i+T V),   deg p<=r.

The desired bit is p(0) and the true reference is p(t_*).
At a nonzero t let b_(t,lambda) be the oriented readings and set

    C_t(y)=average_(lambda!=0) (-1)^(b_(t,lambda)+lambda(y)).
    L_t={y in K : C_t(y)>=rho/4}.

Each list has size <=32/rho^2: expanding the square and summing
over y gives sum_y C_t(y)^2=q/(q-1) by cancellation of distinct
characters. If the mean of C_t(p(t)) over nonzero t is >=rho/2
then at least a rho/4 fraction of the q-1 lists contain p(t).
No independence between the positions of one respondent across
rows is used.

## 3. Interpolate, then select at the reference

Put W=floor(rho q/64). Use a nonzero bivariate polynomial

    Q(T,Y) with monomials T^a Y^b satisfying a+r b<=W,

zero on every (t,y) with y in L_t. Choose one minimizing the
maximum weight a+r b, with fixed ties. There are enough monomials:
at least (W+1)^2/(2r) by summing W+1-r b for b<=floor(W/r),
more than 32 q/rho^2. The lists may be empty. Choose by
homogeneous linear equations over K. **Do not use the reference
or its location to choose Q.**

Under the mean-correlation condition in Section 2,
Q(T,p(T)) has more than W roots and hence vanishes identically.
Then Y-p(T) divides Q by division in Y. It occurs **only once**:
dividing out one copy from a repeated factor leaves a nonzero
polynomial still vanishing on all prescribed pairs, with maximum
weight reduced by r. Weighted degrees add because the leading
weighted forms multiply in a polynomial domain. This contradicts
minimality. Thus Q_Y(T,p(T)), the formal derivative in Y evaluated
on the curve, is a nonzero polynomial of degree <=W. This
argument works in characteristic two.

To predict at this address use the actual reference y_*=p(t_*).
If Q(t_*,y_*)!=0 or Q_Y(t_*,y_*)=0, abstain. Otherwise lift
the simple root in powers of X=T-t_* through order r, recovering
a polynomial g(T) of degree <=r. Test all of

    g(t_*)=y_*,     Q(T,g(T)) identically zero,     g(0) in {0,1}.

Return g(0) if they pass and abstain otherwise. Abstention
means one fresh fair constant bit per trial shared across addresses,
independent of all decisions to abstain.

Here is the lifting calculation explicitly. Start with y_* modulo
X. If Q(t_*+X,g)=0 modulo X^b, replace g by

    g - Q(t_*+X,g) / Q_Y(t_*+X,g)     modulo X^min(2b,r+1).

The denominator is a unit by its constant term. Expanding in the
correction shows that the linear term cancels the numerator and
all higher terms vanish at the new precision. Uniqueness follows
successively by degree since the next coefficient is multiplied
by Q_Y(t_*,y_*). Thus when the true p is a factor and its
derivative is nonzero at t_*, this returns the actual p.

For **any** observed lists Q has at most floor(W/r) distinct
polynomial roots in K[T] of degree <=r, by viewing it over the
rational function field. If p is not one of them, a wrong
nonabstaining answer requires a coincidence with p at t_*.
This happens at <=W possible locations, by the degree bound
on differences. If p is one of them the simple-root check
prevents an incorrect answer. With the high mean in Section 2,
failure to return p is possible at <=W derivative zeros.
These counts give probabilities <=W/(q-1) because of the
conditional independence proved in Section 2. In particular
on low-correlation lines we do not need to guess whether an
apparent curve is the correct one.

## 4. Weights and recovery

First average the signs against the true lambda(F_u(Z_s))
over forms and nonzero s, counting the Z=i case for the
moment. For fixed phi and slot, every Z_s is uniform; shifts
average over the ignored wires. As in (116.2), the expectation
at any address depends only on u. Sampling x with w and also
averaging over phi gives expected mean >=7 rho/8. Discarding
Z=i costs at most q^(-r). By boundedness the probability of
Z!=i and a line mean >=rho/2 is >=rho/4 eventually. The
computations above use this **pointwise line mean**, not just
a mean conditional on Z. It is fixed when conditioning on the
line and the reindexed readings for this slot alone before
t_* is revealed, not sibling slots, the original ordering,
the reference data or any success decision.

The expected signed correctness of a trial using true references
is therefore at least rho/4-2W/(q-1), including abstentions.
Discard the event of any nonviable child, at cost <=l delta.
Thus the expected w-correlation times the indicator of all
children viable exceeds rho/8 eventually. The chance of all
children viable and w-correlation >=rho/16 is >=rho/16.
Correlations need not stay positive when conditioned arbitrarily
on the anchor information; the subtraction was made afterwards.

Use Q116 Section 3 with rho'=rho/8 in place of its training
parameter rho (so the acceptance threshold is rho/16), and
K_tries=ceil(32(n+1)^2/rho'). Each viable child's failure
probability is negligible by induction, so the l children
simultaneously succeed with probability >=1/2 conditional on
their viable histories and all parent trial data. Sample child
coins freshly, independently of the trial answers. The per-try
success probability is >=rho/32. Reject just that try if a child
fails. Ideal majority has <E errors as before. The realized error
bound becomes B_D=0, B_j=E+T_rounds l B_(j+1). In particular
B_0<=poly(n) E<=N^(1-alpha/32) eventually. Even if one wrong
field element spoils the entire interpolation at a given address,
that address was already counted among the errors of at least
one child on a bijective precomposition. No slot factor appears.

## 5. Printed price

The lists are obtained by counts of polynomial length and public
binary forms. All interpolation matrices have polynomial size in n.
Here are details on constructing the fixed Q in small depth. Expand
field equations in a binary basis. Include a row of zeros for any
potential constraint not selected by its test. Test for a nonzero
kernel at each possible weight in parallel by rank. For each
coordinate try prescribing it to be one and test solvability by
augmented rank. Choose the first feasible weight and coordinate.
Select the first independent columns by ranks of prefixes,
then find the unique coefficients on those columns expressing
the right hand side: a coefficient is one just if removal from
that basis destroys membership. Fill other coordinates by zero.
These tests can be done in constantly many layers of parallel
binary ranks and first-index decisions. The determinant proof
of [parallel rank](binary-route/project.md) Section 2 gives
polylogarithmic depth in n including characteristic two. The
field and truncated series operations use binary addition,
bilinear multiplication, and balanced powering and convolution.
A series inverse is its constant inverse times the geometric sum
through the requested precision of a series with constant zero.
O(log n) sequential lifts thus still cost polylogarithmic depth.
Inactive branches may always substitute a unit denominator.
Final polynomial identities are coefficient checks.

**Select the slot before decoding.** For each reindexed reading
bit first XOR the J versions gated by slot equality, and likewise
supply t_* and the Z=i flag from the public slot data. Only then
feed these bits, and the l child predictions evaluated on the
common (phi(v),z), into a single Boolean calculation. This
ensures the descendant price is not multiplied by J. All raw
words are probed on affine injections by Q108 as in Q116. The
resulting recurrence for one output bit is

    C_D <= poly(n) 2^(n-Dr),
    C_j <= 2^polylog(n) [J 2^(alpha n/8)(L+1) + C_(j+1)].

It includes the polynomially many children and trials and all
repetitions through Boolean formulas. With D constant this
gives C_0<=N^(1/2-alpha/2) eventually. The Q116 Section 4
exact routing, correction and deterministic padding apply.

## 6. Random-query comparison

Use the preallocated tree of Q116 Section 5 with all l children
and all J(q-1)^2 trial readings. A fixed path of child queries
has independent uniform extensions: at any step the named basis
form is uniform nonzero. A fixed response at its last step has
a uniform point by the affine change Z -> i+s(Z-i) and a uniform
nonzero form by the scalar permutation. Slot, s and enumeration
position are fixed before all coins. In a single-query switch
use the challenge path as follows.

* At each ancestor fill the rest of the basis uniformly given
  the specified form by choosing successive vectors outside
  the current span in fixed order. Equivalently reject dependent
  completions of that one vector. The path supplies phi and Z.
* At the last extension recover Z from the supplied point by
  undoing the affine change. Find the unique multiplier sending
  the named initial form to the supplied form (enumerate q-1
  choices). All sibling requests are now sampled at the correctly
  correlated points and forms.

Use bounded rejection as in Q116, with negligible total charge,
and fresh response coins everywhere. This simulates the conditional
public tree, **not** a conditional response to a chosen mask.
Selection and verification are common postprocessing. Polynomial
time, full-output comparison and all failure and fresh-call
charges follow as in Q116.

**Open step.** Produce the one-bit response with (117.2) and
comparison on the random questions. The masks have very short
descriptions and the ordinary uniform score is measured on the
ignored bits too. It is not shown that the parity of the subcube
can itself be computed by a polynomial-size circuit, or that its
short predictors are available from the table alone.
