# Pay for whole transfer paths and expose the remaining balance

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](tail-merge-checkpoint.md), [two-phase merge](
tail-merge.md), [closure](history-rewrite.md), [Q171](
../mixed-tangent.md), [Q172](../log-projection.md).
**Unconditional global move and optimization. No universal
progress bound.** This is separate from changing the radius
law of one deletion. The objects charged are sequences of
local **blocks**. An excess direction present at many bonds
can have just one normalization charge. The potentially
large price of jumps between blocks is retained, not
replaced by the cost of the compatible sequences alone.

## 1. Input to the move

Keep the public positive NCT price search of [signed
powers](signed-powers.md), N=2^n, any fixed polynomial
source bound s, T=max(1,s(n)) slots in execution order
including blanks, distinct controls, rightmost gate first.
Let A be the current amplitude of mass M>0. Perform the
ordinary price exit first. Take any one admissible order
and polynomial alphabet grouping of Q171; write t=1,...,l
for these groups. At each t choose polynomially many
matrix tables

    B_(t,e)(w_t),        e in E_t,

all between common dimensions at consecutive bonds,
<=D including scalar boundary dimensions. A choice
s=(e_1,...,e_l) defines the scalar function

    X_s(w) = product_t B_(t,e_t)(w_t).

Keep a public layered graph with distinguished start
and finish, edges E_t at time t. A **compatible**
sequence r is a path in that graph. Require

    X = sum_(compatible r) X_r   equals A on genuine words.   (P1)

It suffices that X-A belong to the certified vanishing
space. The sum has a polynomial matrix product by
retaining graph vertices as extra banks; no list
of exponentially many paths is constructed.

There is a canonical way to make this input from a
trial oversized matrix product X. At each bond split
its coordinates into groups of <=D, assigning each
group a graph vertex. Each matrix block is a directed
edge from its row group to its column group. Embed
the indices of each vertex into D positions, with
left and right maps whose contraction at that vertex
is the identity. Use these maps on the adjacent edge
tables. Delete zero blocks. The sum in (P1) is the
original tensor contraction. Among trials always
available are X=A z with the normalized price z,
and X=A times a record match, exactly as in Q172
and phase sweep, regardless of the initial width
of A. The embeddings at different vertices need
not be the same. Incompatible sequences can now
have nonzero products as the embedded positions
need not be disjoint.

One can first merge consecutive sites of total
polynomial alphabet size **before** splitting them.
In particular a single large temporary interior
rank can disappear if the adjacent letters are
handled as a single input. Everything left after
the move is an ordinary width-D program in that
order. There is no permanent vertex register.

## 2. A general whole-path price

Take rational positive weights a_(t,e). For a
sequence s set a_s=product_t a_(t,e_t). Draw one
independent uniform phase u_(t,e) per edge and use

    Z = sum_(compatible r) 1/a_r,
    Y = Z product_t (sum_e a_(t,e) u_(t,e) B_(t,e)).          (P2)

If there is no compatible path handle X=0 directly.
Compute Z by the ordinary forward recursion. Its
use is a sufficient rule, not always the smallest
valid normalization.

For any fixed word and sequence s, successive
phase integration gives

    E log max(f,|Y(w)|) >= log max(f,Z a_s |X_s(w)|)          (P3)

for every f>0. At each site integrate the phases
of the **unchosen** edges first, retaining the
chosen edge by the circle inequality. This takes
place in the proof, not in the issuer. The remaining
monomial has constant modulus. Take the maximum
over s on the right, separately at each word.
Since |X(w)|<=Z max_r a_r |X_r(w)|, (P3)
protects every genuine word in expected clipped
log. No assumption of equal signs is used.

The exact cost is

    H = E ||Y||^2 = Z^2 sum_(all s) a_s^2 h_s,
    h_s=||X_s||^2.                                          (P4)

This follows by orthogonality of distinct monomials.
In contrast to Z the second sum is over **all**
sequences. It is the contraction of the matrices

    sum_(e,w_t) a_(t,e)^2 B_(t,e)(w_t) tensor conj(B_(t,e)(w_t)).

It is a polynomial calculation including all mixed
products of all lengths. A trial with rational
H<=(1-gamma)M is an accepted step. If X=A z
then at a missed exit ||X||^2<theta^2 M, so the
relative price H/||X||^2 can be close to
(1-gamma)/theta^2. If ||X||=0 use it directly
instead of dividing.

**Coherent support discount.** Any uniform bound
on sum_(r:X_r(w)!=0) 1/a_r for genuine w can
replace Z. In particular if at most one path
contributes at each such word, take

    Z_unique = max_(compatible r) 1/a_r

by a maximum-product recursion. This case is
available for the record multiplier if each
vertex is a full record label and the old
matrix fits in D, since a fixed record and
word specify a unique sequence of states. More
generally use a partition into a polynomial
number of path classes with at most one
contributing path per class and sum their
individual maxima. Supply the classes by
polynomial graph filters; verify uniqueness
by the deterministic trajectory labels or
certified identities, not by inspecting sampled
words. The unrestricted (P2) test needs no
such proof.

**Repeated directions.** For two whole diagrams
H0 and E0 on a common order take two disjoint
tracks (a parallel edge at a single site is
allowed). There are just two compatible paths. Give the
first track weights of product 1, the second
weights of product p. Then the outer factor is
1+1/p regardless of the number of cuts occupied
by E0. Write beta_t for the second/first weight
at site t. With X_S using the second track
exactly on the subset S of sites, the cost is

    (1+1/p)^2 sum_S ||X_S||^2 product_(t in S) beta_t^2,
    product_t beta_t=p.                                    (P5)

There is no (1+1/p)^l loss. Conversely it is
essential to include all the switched subsets.
For example if every scalar table equals one and
beta_t=1, the mixed sum is 2^l times the word
count. It is not bounded by the two pure terms.
This is a check on the formula, not a necessity
for other layouts.

## 3. The global scaling problem and its dual

Write v_s for the incidence vector on the d edge
coordinates (one 1 at each of l layers), x=log a.
Suppose X!=0, so that some compatible r has h_r>0.
For (P2) the log price is

    G(x) = 2 log sum_r exp(-x.v_r)
             + log sum_s h_s exp(2 x.v_s).                   (P6)

In the first sum take only paths, and in the second
all sequences of positive mass. With Ent the natural
entropy, the minimum on |x_i|<=L is **exactly**

    max_(pi,rho) [ Ent(pi) + E_pi log h_s + 2 Ent(rho)
                   - 2 L ||E_pi v_s - E_rho v_r||_1 ],       (P7)

over laws pi and rho on the second and first supports,
respectively. This formula requires neither contracting
a tensor of log masses nor listing either law.

Indeed log sum_i b_i >= Ent(q)+E_q log b_i by
concavity of log applied to b_i/q_i on the support
of q, with equality at the law proportional to b.
Apply it to both sums and minimize the resulting
linear form on the box for the lower bound. Conversely
at a minimizer take those two proportional laws.
Then grad G = 2(E_pi v_s - E_rho v_r); at this point
the linear form is minimized over the box by the
first-order condition along every line segment.
Both inequalities are equalities. As L tends to
infinity the infimum is the same maximum with
**identical edge marginals** required, dropping
the penalty. Indeed a feasible pair is given by
the point mass on the positive path r. The entropy
and log terms are bounded on these finite supports;
take a convergent subsequence of optimizers whose
marginal discrepancy therefore goes to zero.

With the proven unique-path discount replace
2 Ent(rho) by zero. To see it on each box substitute
2/q times the log sum with x replaced by q x in
the first term of (P6), for positive integers q.
The error relative to twice the maximum is at most
2 log(number of paths)/q, and the same uniform
bound holds for the entropy term in (P7). Take
q to infinity, then the box limit as before.

Thus a high optimal price has a concrete meaning:
an ensemble of sequences (possibly with jumps)
with the same one-edge frequencies as a legal
ensemble, and high total entropy plus log mass.
A scaling of the individual blocks cannot charge
one ensemble without charging the other. The
identity concerns only this sufficient move.

### Polynomial finite search

For (P6), compute each marginal by fixing one edge
in the corresponding recursion or contraction,
then dividing by the total. The Hessian is twice
the path covariance plus four times the sequence
covariance, each of operator norm <=l since
||v_s||^2=l. Thus G is convex, its gradient norm
is <=4 sqrt(l), and its gradient is 6l-Lipschitz.
For polynomial integer L>=1 and inverse-polynomial
0<e<1 one can get within e in log price on the box.

For clarity, start at x=0, compute gradients at
positive dyadic scales with

    ||log a - x|| <= e/(1024 l (1+Ld)),

step against that gradient with multiplier e/(128 l),
clip to the box, and round x inside it with Euclidean
displacement <=e^2/(65536 l (1+Ld)). The scale
approximation uses polynomial-bit Taylor evaluation
as in [phase sweep](phase-sweep.md) Section 5.
At gap >e/2, by convexity and the diameter <=2L sqrt(d),
the computed gradient dotted with x minus an optimizer
is >=e/4. Squared distance drops by >=e^2/(512 l)
before mesh rounding (subtract at most 16 l times the
squared multiplier); rounding loses less than half
this. Hence after more than 2048 l L^2 d/e^2 steps
one iterate had gap <=e/2. Keep the least measured
rational price: measurement changes log cost by <e/8.
For the unique version take q>=8 d/e rounded up
(there are <=2^d paths); run with tolerance e/2
and l replaced in the numerical bounds by q l,
since the first Hessian term grows by q. Compare
the actual rational unique prices at visited points.
This procedure makes no claim that a given box
contains the unrestricted infimum.

## 4. Interference instead of rescaling

For the two tracks in (P5) one can pay for many
switched paths **coherently**. Put one uniform
phase z on every use of the second, and arbitrary
fixed phases c_t of modulus one at its sites. The
constant and degree-l coefficients have moduli
|H0| and p |E0| before scaling, so direct and
reversed circle Jensen still give (P3) for the
two required paths. The actual price is now

    (1+1/p)^2 sum_(j=0)^l ||
         sum_(|S|=j) X_S product_(t in S) c_t beta_t ||^2.    (P8)

Compute each coefficient by carrying the degree
in the planning diagram. No such register is
needed at evaluation. For l identical scalar
factors in each track, beta_t=1 and c_t running
over the l-th roots of unity the polynomial factor
is 1-(-z)^l. The sum inside the price falls from
2^l to 2 times the word count. Dyadic approximations
to the phases via rational points on the unit circle
give arbitrarily close prices (use the half-angle
parameter on either semicircle). At l=2 take 1,-1
exactly. The special example checks that paying
for all switched paths need not mean paying a
positive amount for each separately. For any fixed
beta the price averaged over independent uniform c_t
is (P5); choosing c_t in {1,-1} successively by
conditional expectation also attains at most (P5).
For this last procedure the still random sites
must agree between the two copies in the doubled
contraction, and keep both degree counters.

## 5. Use and limit

Apply the exact rational acceptance test before
sampling, with polynomial bit and size caps. The
rounding and stopping proof of [phase sweep](
phase-sweep.md) Section 7 applies without a change
of parameters: (P3) holds also for the clipped log
of squared modulus using the square root floor and
doubling; all polynomials have a polynomial log
bound on the Lipschitz constant from their factored
descriptions. Polynomially many reused or independent
phases cost polynomially many fair bits. As there,
zero mass, an expensive stop and overflow are not
price exits. This gives bounded poly(N,s) moves
from the shared endpoint and no new assumption.

**First gap.** There is no proof of a choice of
trial diagrams with inverse-polynomial gain at every
failed exit. The entropy formula characterizes the
fixed-block scaling subproblem, not all moves or
the full comparison B.
