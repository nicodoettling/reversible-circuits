# Q177. Simultaneous changes of all visible log weights

21 December 2026 on 146675c with the direct drafts.
[Q175](log-price.md), [batch tilt](discovery-resume/batch-tilt.md),
[history rewrite](discovery-resume/history-rewrite.md).
**Unconditional optimization and a dual at a reached state.
No general success guarantee.** This is an alternative to
finding one shared partition of each realized program. One
can optimize across all sites at once, with *linear history
identities among the totals*, not agreement at any one site.
There is no product of the widths in permanent storage.

## 1. Input and spaces that can be computed

Use Q175 at any non-exit state of the December [B task](plan.md):
N=2^n, any fixed polynomial bound on n-wire positive
NOT/CNOT/Toffoli words (distinct wires), functions rightmost
first, execution order in the diagram, blanks included. The
endpoint P is public. A genuine description w has Q_w=P.
The current amplitude A on descriptions has counting mass
M=||A||^2>1/4. Use **table-only** algorithms throughout.
All dimensions, bit lengths and loop caps below are bounded
polynomials in N and the source bound with fixed exponents.

Take a batch Y_1,...,Y_m, m a power of two including one.
As in (T1) of batch tilt require, on every genuine w,

    E mean_i h_g(Y_i(w)) >= h_g(A(w)) - 1/(64J),
    h_g(a)=log max(g,|a|),        ||Y_i||^2/M <= 2^H0.          (177.1)

H0>=1 is a public integer. The floor g will be fixed before
sampling. J is from Q175 with H=H0+5. These can be the
already rounded outputs of Q174 or any other trial meeting
(177.1). They need not individually have low price. Take
arbitrary dependence inside the batch. All outputs have
admissible Q175 layouts. Use the actual rational outputs
for every subsequent calculation.

Give each nonzero transition e of program i a rational
vector a_ie of dimension d. A path p spells w using one
transition at each site; its weight y_ip is the product
of its complex entries, and u_ip=sum_(e in p) a_ie.
An assignment with zero entries is omitted. Require an
integer U>=1 bounding the Euclidean norm of every u_ip,
e.g. by summing the maximum site 1-norms. One option is
one coordinate for **each transition of each program**.
Use common coordinates or signed entries to restrict
the allowed changes. The following subspace V of R^d
can be computed *after* observing the batch:

* Within each program, for any two paths p,q with the
  same spelling, (u_ip-u_iq) dot x=0 for x in V.
* When w is genuine and all Y_i(w) are nonzero, the
  sum of the common values u_ip dot x over the m programs
  is zero for x in V.

The second condition uses a sufficient certificate below;
we do not assume a method of deciding identities on the
genuine descriptions. For the first condition compute the
positive semidefinite matrix sum of (u_ip-u_iq)(u_ip-u_iq)^tr
over all ordered path pairs matched on the letters, summed
over i. Use a doubled counting contraction with unit weight
per nonzero transition. In each state keep the count C,
sum s of differences so far and sum D of outer products.
Extending by difference a gives

    (C, s+C a, D+s a^tr+a s^tr+C a a^tr).

Add these triples on merging states; take the kernel of
the terminal matrix. This is exact even when the path
weights cancel. The logarithm of the number of paths is
polynomial. This test permits site and context-dependent
changes, not just scalings indexed by a single letter.

To impose the second condition let

    D_i(x)(w)=sum_(p spelling w) y_ip (u_ip dot x).

These derivatives are linear in x and are obtained by a
single marked transition, summed over sites. For constant
m in a common order include the linear constraint

    sum_i D_i(x) product_(j!=i) Y_j in I,                      (177.2)

where I is any specified polynomial span of certified
zeros on genuine words, e.g. the history identities (R3)
times chosen multipliers. Indeed at a genuine w with all
values nonzero we can divide by the product. If other
orders are used, require a common polynomial contraction
or restrict (177.2) to compatible groups. For unbounded m
one alternative is to give each i a polynomial list of
public functions and solve simultaneously for F_i in their
real spans with

    D_i(x) = Y_i F_i on all words,     sum_i F_i in I.          (177.3)

Use common-order diagrams for each equality, including
the sum, with polynomial temporary widths. For example
the F_i can just be local letter counters or designated
public trajectory indicators. Every equality here is
linear: take the Gram matrix of its columns by ordinary
matched-letter contractions, impose kernel membership on
the real variables, and eliminate the extra variables.
Use both real and imaginary parts. All required bit sizes
are polynomial by rational elimination. The resulting
V is a rational subspace. This construction may miss
admissible directions. It needs no new assumption and
no recognition of the genuine paths.

## 2. A convex price and its exact rival

Write v_i(w) for the orthogonal projection onto V of
any u_ip on w. Only w with Y_i(w)!=0 are needed. Add a
symbol * with v_i(*)=0 to each program. The weights are

    p_i(w)=|Y_i(w)|^2/M,         p_i(*)=tau>0.

They are not probabilities. Choose a polynomial integer
radius R>=1. For x in V of norm at most R put

    Z_i(x)=sum_j p_i(j) exp(v_i(j) dot x),
    F(x)=mean_i log Z_i(x).                                    (177.4)

Here j runs over nonzero words and *. Multiplying each
transition by exp(a_ie dot x / 2) gives exactly the
non-star mass Z_i(x)-tau. All paths on a word change
by the same factor; even a word of amplitude zero stays
zero. This is why the kernel test uses path pairs, not
just the derivative of the final scalar.

F is convex and U-Lipschitz. Indeed define rho_i^x by
normalizing the positive summands in Z_i(x). The gradient
is the mean of their expected v_i, and the Hessian is
the average covariance. In particular 0 <= Hess <= U^2 I.
The exact optimum satisfies

    min F = max_(rho_i) [
        mean_i sum_j rho_i(j) log(p_i(j)/rho_i(j))
        - R ||mean_i E_(rho_i) v_i||_2 ].                      (177.5)

Here the rho_i are probability laws on the respective
supports, with zero terms omitted. For the upper bound
on the right use concavity of log on the summands divided
by rho_i, then minimize the remaining linear function
over the ball. At a minimizer x* use rho_i^(x*). There
is equality in the log inequality, and x* minimizes the
linear function defined by the gradient, by the first
order condition on the ball. This proves equality without
a minimax oracle.

Equivalently the achievable drop F(0)-min F is the
minimum of

    mean_i KL(rho_i || rho_i^0)
            + R ||mean_i E_(rho_i) v_i||_2.                    (177.6)

Thus failure to pay a prescribed cost with these features
is witnessed by laws close in average relative entropy
to the originals, whose **aggregate visible moment** is
small. They need not put positive mass on any genuine w.
One must not infer discovery from the existence of the
dual laws. Conversely for b=||grad F(0)||_2, taking
x=-grad F(0)/U^2 is feasible and saves at least b^2/(2U^2).
These are statements about fixed realized batches.

## 3. Implementation to inverse-polynomial accuracy

For rational 0<e<=1/16 inverse polynomial and delta=2^(-c)
from Q175, set

    b=m (H0+2+ceil(log2(1/(e delta)))),     tau=2^(-b),
    L=b+H0+4+4 R U,         g=2^(-1-m L).

The constants H0,R,U,m are fixed before the draws,
independent of precision. The actual choice of feature
vectors after drawing is subject to those caps, and
the local entry vectors also have polynomial norm bounds.
In (177.1) the ideal clip-preserving trials may be
rounded with absolute output norm error g/(64J),
since h_g is 1/g-Lipschitz. This uses only polynomial
precision, independently of the size of the realized
subspace. See Q175 Section 3 on pre-step bounds.

Here is an explicit optimizer. Write B=2R, h=e/(8(U+1)^2),
k=ceil(4 B^2/(h e))+1. Start at x_1=0. At x_t approximate
F by f_t within e/32, and its V-gradient by a rational
d_t in V to Euclidean error e/(32 B). Project x_t-h d_t
onto the closed radius R ball in V; implement this to
distance h e/(32 B) by a rational point still in the ball
and V. One method is to round the projected vector finely
in ambient coordinates, reproject onto V by the rational
orthogonal projector, and multiply by a rational factor
slightly below one to cover the rounding error. For
example with tolerance a=h e/(32 B), approximate to a/4
before reprojecting, then multiply by R/(R+a/4).
The only nonrational operation of the exact ball projection
is a square root and reciprocal on norms >=R, computable
by bisection. The fresh grid prevents recursive growth of
rational denominators.

For every feasible x the supporting inequality and
diameter give

    F(x) >= f_t + d_t dot (x-x_t) - e/16.

The squared-distance calculation of Q176 applies to the
ball too: projection onto a ball cannot increase distance
to any point inside, as is also immediate by resolving
along the radial unit vector. Summing over k iterates,

    mean_t d_t dot (x_t-x)
       <= B^2/(2 h k) + h (U+1)^2/2 + e/32 <= e/4.

Thus an interval for min F is

    [ mean_t (f_t - d_t dot x_t) - R ||mean_t d_t|| - e/16,
      min_t f_t + e/32 ].                                      (177.7)

Its width is <e/2, by using the minimizer of the mean
linear function in the last bound. Round out by <=e/32
if necessary. The iterate attaining min f_t has true
value <=min F+e. This calculation never rounds a point
out of V in the mathematical description of the trial.

No sum over full spellings is needed. Compute the mass
and its gradient by a doubled contraction of the rescaled
program, differentiating one transition at a time and
projecting the gradient onto V. The component in V is
the derivative of (177.4) even if an off-subspace
derivative has a different interpretation. The imaginary
parts in differentiating a squared norm cancel; use the
real part. Add tau before applying log or dividing.
For a uniform precision bound, bound the absolute sum
of path products at each word by the number of paths
times the product of maximum absolute entries per site,
using exp(R ||a_ie||/2) for the local rescaling. Pay
the full word count in summing squares and twice the
sum of maximum site vector norms for a derivative.
All these bounds have polynomial logarithm by the
explicit caps and polynomial bit length of the input.
Entry errors in absolute norm cost at most the same
product estimate with maxima enlarged by one and an
extra factor of the number of sites, by telescoping.
The denominators Z_i are >=tau, with log reciprocal
at most b log 2; M>1/4. These bounds suffice to choose
polynomial working precision even for cancelling sums.
Use Q176's elementary exponential approximation and
Q175's log approximation. One can contract the dyadic
approximations exactly. The orthogonal projection has
operator norm <=1. This proves bounded polynomial cost
of (177.7).

## 4. Paying a single clipped price, not m of them

For the selected feasible x use program i with probability
1/m. In addition to the local transition changes multiply
its answer by exp((F(x)-log Z_i(x))/2). Thus the ideal
normalized mass of **each** answer is <=exp(F(x)).
The geometric mean of the extra multipliers is one.
In particular at x=0 the smoothing does not force a
large charge: with r_i=||Y_i||^2/M,

    exp(F(0)) <= (product_i r_i)^(1/m) + e delta.               (177.8)

To see this take s=min_i r_i. For s>0 the ratio of
the original geometric mean to the smoothed one is
at least s/(s+tau). The smoothed mean is at most
(s+tau)^(1/m) 2^((H0+1)(m-1)/m). The difference
is therefore <=tau^(1/m) 2^((H0+1)(m-1)/m), which
also covers s=0 and is <=e delta. In particular
F(x)<=F(0)+e implies exp(F(x))<=2^(H0+2).
The running bound H of Q175 need not grow with the
trial radius or the pre-equalization row masses.

At every genuine spelling having no zero in the batch
the full ideal log multipliers

    q_i=(v_i(w) dot x + F(x)-log Z_i(x))/2

sum to zero. Each has |q_i|<=L log 2 since
tau<=Z_i(x)<=tau+2^H0 exp(RU). If there are zeros,
define q_i on the nonzero entries as before and assign
one zero the negative sum, all other zeros zero. This
changes no ideal output, and |q_i|<=m L log 2 in
every case. Thus for f=1/2 we have

    h_f(exp(q_i) Y_i(w)) >= q_i + h_g(Y_i(w))

because exp(q_i) g<=f. Averaging over the uniform
choice, then applying (177.1), protects h_f(A(w))
up to 1/(64J) when |A(w)|>f. Otherwise the floor
already suffices. This argument allows the optimizer
and the entire feature space to depend on the batch.

Only now round the ideal output and reset its storage.
Use total absolute counting norm error at most

    min(1/(128J), e delta / 2^(H0+6)).

This is possible by the same telescoping estimates as
in Section 3, including the final scalar with logarithm
bounded by L, and the Q175 reset. In particular there
is no requirement that rounding preserve exact equality
of the log weights. The 2-Lipschitz floor costs at most
another 1/(64J). The change in normalized mass is at
most e delta by the preceding bound, M>1/4 and the
difference of squares formula. Consequently the actual
output Y satisfies (175.1), the upper bound 2^H and

    log max(delta, ||Y||^2/M) <= max(log delta,min F)+2e.       (177.9)

If the expectation of the right side is <=-2 gamma,
the operation qualifies in Q175 with accurate diagnostics.
Use fresh batches for actual updates. No choice of a
particular favorable row after looking at its entries
is permitted. Taking only the trivial subspace recovers
the geometric mean procedure up to smoothing and rounding.
The method is a **sufficient price test**. For arbitrary
endpoints, it is still open how to force a negative drift
in this test or extract a response when it fails.

## 5. A joint saving and checks

Use four formal words 00,01,10,11 and protect the first
three. Take A=(2,2,2,5/2), M=73/4. The two batch rows
are the tensor squares of (2,1) and (1,2). Their pointwise
product is 4. Thus (177.1) holds at the protected entries,
and opposite signed letter features always cancel there.

Ignore the star for a moment. The initial geometric mass
is 25. For the label at just one position the two rows of
squared masses are (20,5) and (5,20), so the minimum
geometric mass under arbitrary reciprocal scalings on
this label is 20 by Cauchy-Schwarz, with equality at the
balanced marginals. The other position is identical.
Scaling both positions gives 16: multiply the first
row by 1/sqrt(2) at each 0 and sqrt(2) at each 1, and
the second by the reciprocals. Both outputs are constant
2 and Cauchy-Schwarz on the words proves optimality.
The resulting ratios to M are 100/73, 80/73, 64/73.
These local changes use opposite signed features with
absolute coordinate one and x=(log 2, log 2), of norm
less than one. The equal masses imply the same balance
with the star. The strict improvement survives sufficiently
fine rounding. This compares to **one** single-position
operation, not to an arbitrary partition or a sequence
of refits. It is not a family of circuits solving B.

[Check](check_joint_tilt.py), [output](joint-tilt-results.json).
The script compares the path-pair recursion to enumeration
on 256 zero patterns, checks the ratios exactly, and
checks smoothing and balancing numerically on 1,965
batches including zero weights. For the word with path
weights 1,-2,1 and features 0,1,2, the value and first
derivative vanish at zero but rescaling by powers of
two gives value one. The path-pair rule excludes this
false use of a first-derivative test.
