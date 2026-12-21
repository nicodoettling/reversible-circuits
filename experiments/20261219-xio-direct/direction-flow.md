# Q196. Signed propagation and a missing-direction certificate

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q186](uniform-word.md), [Q193](shared-read.md),
[cut restrictions](constructive-resume/cut-starts.md),
[second moments](discovery-resume/frame-banks.md) Section 4,
[earlier color transport](discovery-resume/color-flow.md).
**Author algorithm and dichotomy. Missing: a bound on the
number of enlargements needed.** No assumption. The fit
keeps arbitrary polynomially many intermediate directions,
not just a list small enough to print. Only a final sample
of whole words is charged to the output.

## 1. Input and goal

Use Q186's fixed beta, n,N,r,d,p and h=H=2^(3r), L,
and its balanced target sign f. Let b be the last-bit sign.
Use the full positive n-wire NOT/CNOT/Toffoli alphabet G
with no-op, distinct wires, chronological steps internally
and rightmost gate first in products. Write P_g for forward
transport of a function by g, an isometry under the uniform
real inner product. In particular S(w)=<f,P_w^T b>.
An unknown true spelling supplies a sequence of unit signs

    s_0=f, s_h=b, s_i=P_(g_i) s_(i-1).                          (196.1)

Set

    M=2^(floor(n/4)-6r),    K=2^(floor(n/2)-10r).

Eventually M>8h. Choose polynomial lists of rational vectors
v_(i,a) of norm <=1 at each cut i. Use just f and b at
the two ends. Neither sign entries nor a short program for
each vector is required. All decisions use the table, never
the supplied spelling. Example initializations include
actual suffix signs, directions of conditional color means,
and rational bases for the cut spaces in the worker notes.
Scale down as needed; the norm cap is for the price analysis.
A basis alone does not control the cost of representing a
vector in that basis.

The algorithm returns either a literal word of length <=L
of signed score at least 1/16, or a family of obstacle
functions and a procedure for finding absent directions
(Section 4). Every exact path then has a violation on at
least one cut. The discovered directions need not themselves
occur on a true path.

## 2. Linear flow with signed emissions

At transition i=1,...,h keep nonnegative masses
lambda_(i,a,g,j,t) where a is a parent, g in G, j a child,
t in {+1,-1}. Require total mass at each transition <=M.
Use mu_(0,1)=1 and let mu_(i,j) be the total incoming
mass at child j, **without signs**. For i=1,...,h define

    r_(i-1,a) = mu_(i-1,a) v_(i-1,a)
          - sum_(g,j,t) t lambda_(i,a,g,j,t) P_g^T v_(i,j).

The cost is the sum of squared norms of all residuals.
Write J for the number of nodes before the last cut.
Try for cost <=1/(64J). This is an affine least-squares
problem over a product of simplices with zero allowed.
The zero cost benchmark includes any instance with a
genuine path of intermediate colors among the menus,
taking unit weight on just that path. A zero need not
come from such a path.

**Unfolding the fit.** From a node of positive incoming
mass mu, extend a partial path with multipliers lambda/mu,
tracking signs t multiplicatively. Halt extension at zero
incoming mass. The resulting total unsigned mass of all
prefixes at any node is <=mu there, by induction. Some
positive lambdas at unreachable states may simply never
be used. The complete paths have absolute mass A<=M
before combining identical labels. Let Y be the signed
sum of the terminal colors pulled back along these paths,
i.e. a signed sum of actual response-bit signs. Then

    ||f-Y|| <= sum_(i,a) ||r_(i,a)|| <= 1/8                     (196.2)

on a successful fit. Indeed substitute the defining equation
at each visited node. The residual is divided by the node
mass, and all visiting prefixes together have at most that
mass; inverse transport preserves norms. The final inequality
is Cauchy. There is no factor per layer from multiplying
the magnitudes of branching coefficients. In particular an
unprinted vector may be a difference of two suffix signs.
The cost M is permitted at **each** layer, not multiplied
over layers, because we track incoming absolute mass too.

**Printing.** Add zero outcomes of mass M-A and normalize
by M. A resulting signed literal sign or zero, denoted V,
has expectation Y/M, and squared norm at most one. For
K independent outcomes, with W=(M/K) sum V_i,

    E ||f-W||^2 <= 1/64 + M^2/K <= 1/64 + 2^(-2r).

Find a deterministic collection attaining at most this
bound. For example after each choice keep the squared
distance from f to the current scaled sum plus the expected
remaining contribution, and add (M/K)^2 per remaining
outcome as a variance allowance. For the next outcome pick
a sign V maximizing its scalar product with f minus the
current sum minus the expected contribution of the *later*
outcomes, or just meeting its expectation. The squared
distance expansion shows this does not increase the bound:
replace Y/K by MV/K; use ||V||^2<=1 and the scalar
inequality. Zero is also available when it has positive
mass. Choose an actual path by conditional expectation,
including its polarity, not by enumerating the full list.

All required sums are ordinary layered linear transfers:
track node, polarity and one address, and also compute
mass sums without an address. Normalizing the distribution
of extensions uses suffix totals since a local sum of
lambda/mu need not be one. For each fixed rational fit
clearing the finitely many edge denominators once suffices
for polynomial bit lengths of the path sums. Every selected
term is an actual length <=h word with last-bit sign, its
negative, or zero. By Q193 Section 4, with the shared
preword empty, an integer threshold of their signed sum has
correlation at least 1-||f-W||^2; the three-bit realization
retains a factor >=1/8. The price is

    2^o(n) K(h+1) <= 2^(floor(n/2)-7r+o(n)) < L.

Thus the 1/16 guarantee holds eventually. The full path
polarity, a fitted direction and the numerical weights
are never supplied as additional inputs to the final word.

## 3. Either a fit or an explicit inequality

All norms on tuples of residuals below sum their component
squared norms. Write z for the current tuple of residuals
and add a zero price z_(h,1)=0. Define

    rho = <z_(0,1),f>,
    sigma_i = max(0, max_(a,g,j)
      ( |<P_g z_(i-1,a),v_(i,j)>| - <z_(i,j),v_(i,j)> )).

For any current z, the minimum scalar product of z with
a feasible residual tuple is

    rho - M sum_i sigma_i.                                       (196.3)

Expand the residual equations. At each layer choose the
single most favorable coefficient and spend M there, or
choose zero. This also constructs a minimizing tuple z'.
If the fit has not passed and (196.3) is >=||z||^2/2,
stop with separation. Otherwise update the masses toward
the minimizer by a fixed small rational fraction. To give
bounds, every feasible residual tuple has norm <=2hM
by the triangle inequality and the mass caps. With
e=1/(64J) and step size e/(32 h^2 M^2), expansion of
||z+step (z'-z)||^2 gives a decrease at least step e/2.
Initialize at zero masses, of cost one. This takes
polynomially many steps in N at fixed parameters. The
denominator grows by at most the step denominator at
each step. For faster finite checks the step 2/(t+2)
is also valid: unless one of the two exits occurs,
the next cost is at most (1-step) times current cost
plus 16 h^2 M^2 step^2. Multiplying by (t+1)(t+2)
and summing gives O(h^2 M^2/(t+1)). Termination is not
conditioned on finding a feasible exact decomposition.

## 4. What to add if the menus fail

On separation rho>=e/2 and sum sigma_i<=rho/M. Put

    H_i(v) = max_a |<z_(i,a),v>|,
    D_i(v) = max_(a,g) |<P_g z_(i-1,a),v>| - H_i(v).

For every listed v at layer i, D_i(v)<=sigma_i. This
also holds on the negative of a listed direction. For
**every true path**, on the other hand,

    sum_i D_i(s_i) >= sum_i (H_(i-1)(s_(i-1))-H_i(s_i)) = rho.

The equality uses the fixed endpoints. Since the final
direction is listed, some interior cut has D_i(s_i)
>=rho/h (otherwise the sum is below rho). This gap
is much larger than the listed bound <=rho/M. It holds
for any genuine spelling even if no individual physical
word can be extracted from the relaxed flow.

This test suggests a concrete enlargement without using
hidden signs. Take any computable rational linear subspace
S_i containing all possible s_i, e.g. the mean-zero space,
or the restrictions implied by the noniterated linear flow
panels of [role 2](constructive-resume/cut-starts.md).
Do not use the range of an arbitrary fitted second moment:
a different genuine path can lie outside it. Let Pi_i
be orthogonal projection onto S_i. Then

    max_(v in S_i, ||v||<=1) D_i(v)
      = max_(a,g) dist(Pi_i P_g z_(i-1,a),
                       conv{+/- Pi_i z_(i,j) : j}).               (196.4)

For a fixed projected vector u, subtract the support
function of the displayed symmetric hull. Every point
q in it bounds the difference by ||u-q||. The unit
direction of u-q at the closest point achieves equality
by the first-order inequality for squared distance
(use zero if u belongs to the hull). Symmetry handles
the absolute value. Maximize over the polynomial menu.

One can add a rational direction with D_i>=rho/(2h)
somewhere. For each u start at q=0 in the hull and
move toward a vertex maximizing <u-q,vertex>. Stop when
the maximum <u-q,vertex-q> is <=rho^2/(64 h^2).
Otherwise a fixed inverse-polynomial step decreases
squared distance by an inverse polynomial, as in
Section 3 using the same diameter bound. For a pair
of true distance >=rho/h, the direction (u-q)/||u-q||
has gap at least ||u-q||-rho^2/(64 h^2 ||u-q||)
by the stopping rule. Round the denominator upwards
to within relative 1/4 by rational bisection. This
gives the claimed margin; test the actual gap exactly.
Projection by elimination is polynomial. Newly added
vectors may also be rounded in the ambient coordinates
to a common inverse-polynomial mesh and reprojected:
projection contracts, and the gap is 4hM-Lipschitz.
For example keep norm error <=e/(1024 h^2 M), scaling
back by one plus that tolerance if needed, and retain
only gaps >=rho/(3h). For a fixed polynomial round cap
use its maximum possible J in setting this mesh. This
prevents repeated coefficient growth. All added vectors
are internal to the next optimization only.

**Limit.** The new direction violates one inequality of
the old pricing, not necessarily every possible pricing
on the expanded system. In particular adding a node adds
a new price vector at the next fit. The Euclidean margin
does not by itself bound the number of enlargements
polynomially in the dimension N. Run a fixed polynomial
number of rounds and use any measured success. A success
probability >=32p on the actual Q186 law suffices for
its average 2p requirement. I do not have this bound.
This tests whether a whole family of cuts can be priced
simultaneously, not just whether a single guessed word
has low probability. No claim about security is inferred
from failure of the search.

## 5. Arithmetic check

[Check](check_direction_flow.py), [record](
direction-flow-results.json), from the root on 146675c plus
drafts, Python 3.14.4, standard library, deterministic:

    python3 -B experiments/20261219-xio-direct/check_direction_flow.py

Three wires, no-op and two CNOTs, two steps. The first
menu separates both true paths. Here the center hull is
zero, so the new directions are available directly.
With M=8 the expanded fit passes after 203 weight updates.
Four paths give squared error below 1/64. A second example
has opposite signs on identical trajectories, total
absolute mass 2 and zero error. This checks the small
linear calculation and unfolding, not the general
enlargement count or end-to-end compiler.
