# All-record closures without carrying the input through the word

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](cyclic-zero-checkpoint.md), [Q174](../zero-fold.md),
[path slots](path-slots.md), [price](signed-powers.md).
**Unconditional motion, exact pricing and optimization rules.
No guarantee that the optimized gain is positive.**

## 1. Put the zero condition in the arcs, not the matrix entries

Use the [December B](../plan.md) model, N=2^n, any fixed
polynomial bound s, positive distinct-wire n-bit NCT
gates and internal blanks, supplied endpoint P, execution
order in the matrix products, rightmost gate first in
function notation. Keep a chronological grouping of
T=max(1,s(n)) slots into l>=2 sites, each with polynomial
alphabet (at l=1 try all assignments). Write g_t for
the permutation of the letter at site t. Take any
current head A=product A_t(w_t), mass M=||A||^2>0,
permanent bond cap D, counting measure. First try
the price exit of [history rewrite](history-rewrite.md)
(R4). No actual spelling is used in the plans.

At layers 0 through l-1 put just N vertices each.
For a fixed word use the following directed arcs:

    t<l:   (t-1,a) -> (t,g_t(a))        for every a;
    t=l:   (l-1,a) -> (0,x)             if P^{-1}(g_l(a)) < x.

Use any fixed total order of the N states. Give every
vertex an independent uniform circle variable u_v.
For each arc e choose **any** public matrix B_(t,e)(w_t)
of the same size as A_t(w_t). In particular the closing
matrices have just one column. Keep the product

    Y_t = A_t + W_t,    W_t = sum_(e:v->v') (u_v'/u_v) B_(t,e),
    Y = product_t Y_t.                                         (C1)

Here u_v' means the variable at v'. Use conjugates for
the inverses. A vertex at layer zero is not a permanent
channel; its phases are shared between the first and
last sites. Only the planning calculation needs to
remember anything about that layer.

For each genuine w and every floor f>0,

    E log max(f,|Y(w)|^2) >= log max(f,|A(w)|^2).               (C2)

Indeed let x be the input reaching a given vertex at
time t and assign that vertex grade l rank(x) + t,
starting ranks at zero. Along the ordinary arcs the
increase is 1. Since Q_w=P, the closing arc increases
the start rank by at least 1, so its grade also rises
by at least 1. Rotate u_v by z to the power of its
grade. At each fixed z on the circle the law is the
same, and as a polynomial of z only the all-head
product contributes to degree zero. Apply the clipped
circle inequality. This is the Q174 grading argument
on a **closed** graph. No right-unitary invariance or
prescribed matrix bonds for the auxiliary terms are
required.

Counting arcs at each internal layer does not require
an (input,current state) pair. There are N ordinary
arcs per letter and at most N(N-1)/2 closing arcs.
In particular there is no separate bank of phases
per input. This is a saving in the description of
the move, not by itself a bound on the switch price.

## 2. A full-size compatible correction on every price miss

Integration of (C1) gives A+F where

    F(w)=sum_(x: pi_w(x)<x) B_(1,e1) ... B_(l,el),
    pi_w=P^{-1} Q_w.                                          (C3)

Follow x through its trajectory and close back to x
to obtain the indicated arcs. Indeed a phase monomial
with exponent zero everywhere must balance its flows
at every vertex. Since at most one arc per site is
chosen, it either chooses none or takes precisely
one closed path. Thus F vanishes on every genuine word.
In fact every false permutation admits a closing path:
pi_w(x)>=x for every x would force equality by summing
ranks. No assumption on finding one input missed by
many current words is needed.

For the signed price C, positive mass mu and
z(w)=sum_x C_(x,Q_w(x))/mu from (R1), write

    d_(x,j)=(C_(x,P(x))-C_(x,P(j)))/mu >=0  for j!=x.

Choose any invertible D by D matrices G_(t,a) at the
ordinary interior vertices, padding the head when
necessary. Use scalar identity at layer zero and set

    B_(t,a->b)=G_(t-1,a)^(-1) A_t G_(t,b)            (t<l),
    B_(l,a->x)=-d_(x,j) G_(l-1,a)^(-1) A_l,   j=P^(-1)(g_l(a)).

Then F is -A times the sum of d_(x,pi_w(x)) on the
allowed drops. The telescoping occurs **only** on
the matched terms. Try also the reversed order, with
its corresponding closing arcs. The two compatible
corrections sum to -A(1-z). At least one therefore
satisfies

    -Re <A,F> >= (1-theta) M / 2                              (C4)

on a missed (R4), by Cauchy-Schwarz, with the original
theta=2/2^floor((1-3 eta)n/2), fixed 0<eta<=1/32 and
large enough n. Evaluate both prices separately.
One must not simply put both kinds of arcs in (C1):
their union can cycle on a genuine word. No estimate
on the *total* price follows just from (C4).

## 3. Exact switches and a joint solve

For S a subset of sites let Y_S use W_t on S and
A_t elsewhere. Put c_S=E ||Y_S||^2, so c_empty=M.
Set b=-Re <A,F>. With real positive strengths a_t on
the W_t, the entire second moment is

    H = M - 2 b product_t a_t
          + sum_(nonempty S) c_S product_(t in S) a_t^2.       (C5)

Indeed between two subsets the **total** exponent
difference on layer t is the difference of the two
occupation differences at t and t+1, with cyclic
indices. Equal phase characters require the difference
of occupancies to be constant along the cycle. Distinct
sets can pair only if one is full and the other empty.
The full-set term c_all includes unclosed assignments
as well as ||F||^2. Within a fixed S do not replace
coherent sums by a sum of squares without checking
their characters.

Contract two copies on each common letter, one conjugated.
At each layer retain in each copy the arriving vertex
or a null mark for an absent arc. When selecting the
next arcs require the signed difference of arriving
unit vectors to equal the signed difference of departing
unit vectors, with null vector zero. Impose this also
at layer zero by looping over the initial pair of marks
and closing the recursion. This costs poly(N,s,D);
the old bond indices are simply doubled. To sum the
nonempty c_S terms in (C5) require equal occupancies
at every site and at least one active site. One can
also require occupation at any specified site or omit
a specified site. One-copy balancing computes F
paired with A. All contractions are rational for
rational complex inputs.

Fix every B except at a single site i. Absorb the
strengths into the B's. Write v for the real and
imaginary parts of **all** free entries at i, over
all arcs and letters there. The exact price has form

    M + R - 2 d^tr v + v^tr G v,                              (C6)

where R is the sum of c_S for nonempty S avoiding i,
G is positive semidefinite from all S containing i,
and d^tr v=b. Use the same contractions by polarization.
Since the full term is included, a vector of zero
quadratic cost has zero compatible response, so G h=d
is consistent. The minimum, attained at h, is

    M + R - d^tr h.                                            (C7)

Thus d^tr h >= R + gamma M is an **exact** sufficient
test for the optimal one-site solve, including the
price of every partial passage. This allows changing
the compatible correction itself; after a fit there
need not be any factorization by the displayed G_(t,a).
Another consequence is that multiplying the non-pivot
sites by arbitrary strengths and using an optimal pivot
never needs to be judged from the norm of F alone.
Try polynomially many passes, capping bit sizes after
each and retaining only verified fits.

## 4. All site strengths jointly, including the total strength

For fixed shape, write x=log a. To reach H<=(1-gamma)M,
divide the excess over the target by product_t a_t.
The exact condition becomes

    Phi(x)=sum_(S subset [l]) q_S exp(sigma_S . x) <= 2 b,     (C8)
    sigma_S(t)=2 [t in S]-1,  q_empty=gamma M,
    q_S=c_S otherwise.

When b<=0 the test fails. For b>0 both extreme terms
are positive. This is a positive exponential sum even
though the full original expression has a negative
term. It optimizes *absolute* gain, not the cost at
some predetermined full transfer strength.

On |x_i|<=L, log Phi has gradient the mean of sigma
under its weighted terms and Hessian their covariance,
bounded in norm by sqrt(l) and l respectively. Obtain
the marginals by the occupied-site contractions above.
Thus the polynomial inverse-accuracy search of [path
slots](path-slots.md) Section 3 applies directly with
d=l. Compare (C5) at rational strengths. As there the
unbounded infimum of log Phi is exactly

    max_p { Ent(p) + E_p log q_S :
                 Pr_p[t in S]=1/2 for every t },               (C9)

on subsets of positive q_S. On a box remove the
constraints and subtract L ||E_p sigma_S||_1 inside
the maximum. The proof is the log-sum inequality
with equality at the Gibbs distribution of a minimizer
on the box; the first-order condition minimizes the
remaining linear form. The half-empty half-full
mixture is feasible for the limit. No tail width
appears in this dual. It measures the mass of balanced
switches **for a particular matrix shape**, not a
bound uniform over all shapes. One can alternate this
convex solve and (C7), not assert joint convexity.

## 5. A necessary precaution and the gap

At any word where even one site W_i is a scalar
random multiple of A_i, the unclipped expected log
of |Y(w)| cannot go below log |A(w)|. For A(w)!=0
factor out that scalar plus one. Its expected log
modulus is nonnegative by rotating just its destination
layer. On the remaining factors the arc graph has
one entire layer of edges removed and is acyclic
even at a false word. Apply the same positive grading
to those factors, with A_i in place at i. The two
logs add without needing independence. The case
A(w)=0 is vacuous, and the clipped bound follows
by also using the floor. In particular with scalar
rescalings throughout there can be **no** expected
mass gain, nor even a log-mass gain (apply concavity
of log to the ratios |Y(w)/A(w)|^2 weighted by
|A(w)|^2/M). Just fitting a single new site while
leaving another scalar site everywhere cannot fix
this. A non-scalar initialization is important.
One polynomial menu uses coordinate permutations
and elementary rational shears as the G_(t,a) in
Section 2. Check the actual prices, not (C4).

Use the fair-bit approximation, precision reset,
stopping rule and fallback of [phase sweep](
phase-sweep.md) Section 7 for accepted (C5) plans.
All sites have polynomially many terms of degree
two in phase variables and their conjugates, with
polynomial bit caps, hence polynomial log Lipschitz
bounds by product telescoping as required there.
The log proof (C2) is also suitable for the proposed
Q175 normalized log price; (C6)-(C9) specifically
price the second moment. **First gap:** no proof
of affordable switches for any general choice of
the initial matrices or the subsequent fits. The
compatible response (C4) is not unrestricted
discovery or comparison B.
