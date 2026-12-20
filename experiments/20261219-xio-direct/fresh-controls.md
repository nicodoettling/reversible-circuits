# Q122. Recovering hidden translations from a parity of the endpoint

20 December 2026. **Author proof of a restricted unconditional
construction, including a gate distribution theorem.** [December B](
plan.md), [two charts, Q26](two-charts.md), [mask search](
binary-route/count.md). This is a direct construction, not a
responder hypothesis for Q121. The new ingredient is a proof
of when the mask search *must* find the hidden directions.
The compiler does not need the intermediate circuit, the split,
the changes of basis or the distribution.

## 1. Statement

Use N=2^n, any fixed polynomial input bound s on positive
n-wire NOT/CNOT/Toffoli words (distinct wires, rightmost acts
first). Fix rationals 0<lambda'<lambda<1, put k=floor(lambda n).
For an endpoint P consider an existential description

    P = R^(-1) M L.                                               (122.1)

Thus L and R both run **inward** from their respective ends.
M sends some k-dimensional space of translations to translations:
for each c in that space, M(z+c)+M(z) is constant in z. All
three maps are bijections of n-bit strings.

Each exterior F=L,R is a sequence of the following updates
in chronological order, followed by any invertible affine map
with linear part H:

    z -> z + V_i f_i(D_i z + e_i).                               (122.2)

The full-row-rank binary D_i has r_i rows and the full-column-rank
V_i has p_i columns, with D_i V_i=0. Thus the update is an
involution. For every nonzero p_i-bit mask l, the boolean
function l f_i has **no nonzero constant-difference direction**:
for each nonzero r_i-bit d, its difference at shift d is
nonconstant. Require r_i>=2, p_i>=1. The controls are fresh:
all rows of all D_i in this exterior are linearly independent
jointly, and their number is <=n-k. They need not be coordinate
vectors. Actual inputs to a later f_i can depend on all earlier
updates. This is not a parallel-layer requirement.

Draw the acyclic graph on exterior updates with i -> j for
i<j and D_j V_i nonzero. Call a vertex with no outgoing edge
a sink. For the left exterior, require an output parity l on P
such that for some linear row m and constant b,

    l (R^(-1) M)(z) = m z + b,
    m H V_i != 0 for each sink of L.                              (122.3)

Require the corresponding property for R, interchanging L and
R and using M^(-1), i.e. a parity of P^(-1). Empty exteriors
need no observation, and their shift space is the full space.
A fixed constant number of such parities jointly seeing all
sinks on a side is equally sufficient. The two sides need
not use the same masks or the same number of them.

**Conclusion.** Bounded deterministic poly(N,s) compilation
gives exact functionality on the original n wires, eventual
common length 2^floor((1-lambda')n), and **identical full words**
for all equivalent descriptions of every such endpoint, even
at unequal lengths. This includes both input spellings given
and arbitrarily many fresh calls. On other endpoints only
correctness and length are guaranteed. The two ordinary gate
and larger block ensembles below qualify with probability
1-2^(-Omega(n)) over the choice of a *witness*, not a random
tape of the compiler. This is not a worst-case theorem for
every short circuit.

## 2. Why one bit can recover a whole space

For one exterior let X be the initial input. Write u_i for
the actual r_i-bit input to f_i. The sequence satisfies

    u_i = D_i X + e_i + sum_(j<i) D_i V_j f_j(u_j).

As X ranges over the cube the tuple of u_i ranges over the
full product, with equal multiplicity. Indeed the tuple of
D_i X is surjective by freshness, and the displayed triangular
map is invertible. This observation is for the proof, not a
procedure for obtaining the u_i.

Fix a shift a on X. Put d_i=u_i(X+a)+u_i(X) and
h_i=f_i(u_i+d_i)+f_i(u_i). Then

    d_i = D_i a + sum_(j<i) D_i V_j h_j.                         (122.4)

This depends only on u_1,...,u_(i-1). Call i active when d_i
is not identically zero. At an active i, for **every** nonzero
row l_i the function l_i h_i is nonconstant in u_i for some
prefix. Choose a prefix making d_i nonzero and use the defining
difference property of f_i. In particular any sum of the
l_i h_i with a nonzero coefficient at an active index is
nonconstant: take the *last* such index and vary its u_i at
the chosen prefix. Later inactive terms vanish and later zero
coefficients contribute nothing. Earlier terms cannot change.
No independence assertion about the h_i is needed.

It follows from (122.4) that activity propagates along every
edge. If i is active and D_j V_i!=0, choose a row of (122.4)
for j with that coefficient nonzero. The sum in this row is
nonconstant by the preceding argument even in the presence
of the other predecessors. Thus j is active. Every nonempty
active set consequently contains a sink.

Now put g(X)=l P(X) for (122.3) on the left. Its difference
at shift a is

    m H a + sum_i m H V_i h_i.

If there is any active index this difference is nonconstant,
by a visible sink and the last-index argument. Otherwise
(122.4) gives D_i a=0 for all i. Conversely a shift satisfying
all these equations has no active index, by induction. Hence

    {a : g(X+a)+g(X) is constant} = intersection_i ker D_i.       (122.5)

For several masks take the intersection of their computed
spaces: any active sink is seen by at least one of them.
Equation (122.5) holds on the other side using P^(-1).
Every shift in the recovered space passes through F as
translation by H a. In particular the space has dimension
>=k. The proof does not assume that the masks see any
particular *non-sink* target.

## 3. Finding and printing the answer

Use only the shared truth table and its inverse. For each
side enumerate the N scalar masks, computing their exact
constant-difference spaces by table scans. Each is a linear
space by telescoping differences. Include the whole space and
the intersections of up to the fixed allowed number of
spaces. For each result of dimension >=k take a canonical
k-subspace by elimination. For each pair A,B form the colored
graph with labels T_a and P^(-1) T_b P for corresponding
basis elements, T_v denoting translation by v. Count its
rooted types by simultaneous labeled traversal from each
pair of roots as in [the orbit calculation](binary-route/orbits.md).
All loops, not just small-radius neighborhoods, enter this
count. Accept the first pair with at most N/2^k types.

For the pair guaranteed by (122.5), in L coordinates the
colors are translations and M^(-1) T_(H_R b) M. They all
commute with translations in the k-space of M, since M
takes each such translation to a translation. Each root
is thus equivalent to 2^k roots including itself. The test
must pass, although the first pair accepted may not be the
one from this proof.

Apply the additive form (26.4) in [Q26 Section 4](two-charts.md)
with E0=0 and [the two-action accounting](binary-route/rooted.md),
Sections 2-4 and 6. This is the existing whole-word synthesis
on the table using the two actual chosen actions, of length
poly(n) N/2^k, including sparse even repair. P is even for
n>=4 by the gate convention. No parity assumption on the
individual hidden factors is needed. Verify, use deterministic
padding and the small-size rules of [Q41](shortening.md):
maximum with s(n)+6 for n>=2, canonical finite enumeration
through the bound in the fixed small prefix, empty at n=0,
shortest with the one-wire parity convention at n=1. Use
the padded input on failure outside the successful class.
The fixed exponent slack absorbs all polynomial factors
eventually. All decisions on successful endpoints use only
the public parameters and table; the number of mask choices
and every graph computation is polynomial in N.

## 4. A gate-count theorem for random bases

Set t=floor((n-k)/2). Use three blocks, each of **at most t**
two-control Toffolis, interspersed with arbitrary affine
changes. In normalized coordinates each Toffoli takes (122.2)
with r_i=2, p_i=1, f_i(a,b)=ab, D_i two independent rows
and V_i=v_i a nonzero vector in their common kernel.
The no-constant-difference property holds since the difference
at (c,d) is d a + c b + c d.

Use the following distribution. Choose independent uniform
affine coordinate changes conjugating each of the Toffolis,
independently in each block. Also allow fixed or independent
affine maps between blocks, on either end, and shifts e_i.
For the version with a further independent uniform affine
product at the end of each block, one equivalently uses
uniform independent affine maps before, between and after
ordinary fixed Toffolis. Commute the maps to the end and
use the cumulative affine maps as conjugators. In this case
the successive cumulative products and the final product
are independent uniform since the change
of variables is bijective. Reverse an exterior if needed
before normalizing. In the conjugated model the normalized
D_i are uniform ordered independent pairs of rows and the v_i
are marginally uniform nonzero vectors. This follows by
extending the given coordinates to bases; independence
*within* a gate is not needed. Reversing a sequence of
independent conjugated involutions preserves the same laws.
For an affine map at the start of an exterior, absorbing it
into the conjugators just applies a common fixed coordinate
change conditional on that map.

The middle carries a space of dimension >=n-2t through as
translations: kill the predicted controls as in Q26 (or
intersect the kernels of the normalized rows). For each
exterior the failure probability of joint row independence
is at most 2^(1-k) eventually. Indeed, while revealing
individual rows, the chance of hitting the previous span
at step j+1 is at most 2^j/(N-2), and we sum over j<2t.

For the observation (122.3), the remainder after an exterior
is an affine map plus a sum of at most 2t fixed target vectors
with arbitrary boolean coefficients. To see this, propagate
each target through just the subsequent linear parts and
keep the actual gate predicate as its coefficient. This also
holds in the reverse orientation. Thus there is a subspace W
in the exterior's final output coordinates of dimension <=2t
such that every m annihilating W is available in (122.3):
if the remainder is A z+b plus terms in a space U, take
W=A^(-1) U and l=m A^(-1). This space is independent of
the normalized exterior gates.

Let q0=min(exterior gate count,floor(k/2)). With probability
>=1-n 2^(-2 floor(k/2)) all sinks lie among the last q0
gates: for each earlier i, conditional on v_i, each of the
last q0 independent control pairs misses v_i with probability
<1/4. There is nothing to check when every gate is in the
suffix. Independently of needing this event, expose the last
q0 target vectors after applying H. Conditional on W and H
they are independent uniform nonzero. The chance of any
dependence modulo W is at most

    sum_(j<q0) 2^(n-k+j)/(N-1) <= 2^(1+q0-k).

If independent, one m annihilating W can take value one on
all those vectors. That proves (122.3). No independence
between the sink, target and row events has been used.
Union bound over both exteriors gives overall failure
2^(-Omega_lambda(n)).

Thus the Q26 existence count of **3 floor((n-k)/2)** with
unrestricted affine interleaving is attained by an actual
table-only compiler with high probability in this random
basis model. No limit of O(n) on the number of CNOTs is
being imposed. Moreover every spelling of a passing endpoint
is covered, regardless of which distribution or computation
produced that spelling. The failure probability over endpoints
is not the comparison gap: it need not be negligible in N.
On a passing endpoint the gap is exactly zero.

## 5. Polynomial-size nonlinear updates

One can put a polynomial amount of actual computation in the
blocks while keeping the same exponent and probability estimate.
Here is a precise example. Fix an integer p=p(n)>=1 of order
log n with a computable O(log n) bound, r=2p. Identify p-bit
strings with the field of size 2^p. In each of three blocks
take at most t'=floor((n-k)/(2p)) independently conjugated
updates on three disjoint p-bit registers s,t,u:

    u <- u + f(s,t),           f(s,t)=s t + psi(t),              (122.6)

where psi is any function on p-bit strings, chosen separately
at each update. This is a gate *description*, not an enlargement
of the printed alphabet. The choices of psi may be arbitrary:
the qualifying events below only involve the coordinate changes.
Use the same affine conventions as Section 4. In the two
exteriors and the middle normalize each update to (122.2).
A shift (a,b) changes f by

    s b + a t + a b + psi(t+b)+psi(t).

For b nonzero, varying s covers the entire output field for
fixed t. For b zero and a nonzero, varying t does the same.
Thus every nonzero scalar mask of f has nonconstant difference
at every nonzero shift. The field can be constructed as in
[Q115](implicit-folds.md).

The multiplication uses at most p^3 ordinary Toffolis in a
polynomial basis by expanding each output bit bilinearly.
Use equality-controlled flips on the p t-bits for the truth
table of psi, at cost poly(n) 2^p with dirty spares available
for the controls. Explicitly, toggle a spare u by the AND
of the first r-1 bits, toggle the target by the product of u
and the last bit, and repeat both. This restores u and has
the requested effect, using the last bit or the main target
as a spare in the recursive calls. With NOTs for zero tests
and the two-control base case this costs O(2^r) gates for r
controls; here r=p=O(log n). No bits start initialized.
Affine changes need O(n^2) NOT/CNOTs. This gives polynomial
size at any fixed p/log n bound; e.g. p=floor(C log2 n)
permits arbitrary tables on about n^C entries per update.
There can be order n/log n successive nonlinear layers.
The compilation claim is for every fixed source bound as
in Section 1, whether or not these particular descriptions
fit that bound. It asserts no lower bound on minimal size.

The middle carries at least n-2pt'>=k dimensions through.
The total rank of the two remaining blocks' propagated targets
is <=2pt'<=n-k in each orientation. Within each exterior
there are <=n-k control rows. At exposure j+1 the conditional
chance of falling in their previous span is at most
2^j/(N-2^(2p-1)), using independence of frames across updates.
Thus freshness fails with probability <=2^(1-k) eventually.
Now take just the first column of every V_i. They are
independent uniform nonzero vectors across updates. Since
t'=o(n), they are independent modulo W after applying H
except with probability at most 2^(1+t'-k). One m as in
Section 4 then sees **every** update, so no sink argument is
needed. The two orientations pass with probability
1-2^(-Omega_lambda(n)). All probabilities are over changes
of coordinates. Internal truth tables can even be chosen
after observing the bases because the sufficient events
are uniform in those tables.

## 6. Boundaries

* A gate whose chosen mask vanishes can still be detected
  through a later gate. For example, take controls (1,2)
  targeting 3 and then controls (3,4) targeting 5. Using
  only the final bit 5, its nonlinear part is
  (x_3+x_1 x_2)x_4. Its constant-difference directions
  kill all the first four coordinates.
* Freshness matters for the argument. Repeating a Toffoli
  twice is the identity even though a mask on its target
  sees both sinks. Equation (122.5) would fail. A nonzero
  shift with a constant difference in one of the block
  functions can cause the same problem with a single block.
  These are limitations of the recovery argument, not
  failures of compilation for those particular permutations.
* Invertible affine relabelings of the external coordinates
  preserve (122.5) after transformation. But no probability
  assertion here applies to adversarially chosen relabelings
  *between* all gates that spoil freshness or visibility.
  For an arbitrary polynomial-length source there need not
  be any evident split with these properties. Extending the
  construction without them remains open.

## 7. Arbitrary polynomial-size cores with one cubic update

There is another high-probability family, not requiring a
fresh wire at each layer or any bound on the number of
controls inside the active part of an exterior. This is a
**source distribution**, not a change the compiler is allowed
to make to the requested permutation.

Fix a constant lambda and k as above. Write Aff_F for an
invertible affine map with linear part H_F. On each exterior
use a rank d_F linear map D_F with d_F<=n-k and d_F>=delta n
for some fixed delta>0. Let v_F be a nonzero vector in its
kernel. Use an arbitrary *fixed* core

    x -> x + a_F(D_F x),

assumed bijective and available in polynomial size. The
displacements a_F(t) and v_F lie in a fixed subspace U_F.
Set

    F(x) = Aff_F(x + a_F(D_F x) + v_F h_F(D_F x)),   F=L,R,       (122.7)

where h_F is a uniform Boolean multilinear polynomial of
degree <=3 on d_F bits. In particular this can be realized
by adding v_F h_F(D_F x) **before** the core: the extra term
does not change D_F x. In coordinates starting with D_F x
and with target direction v_F a separate coordinate, each
cubic monomial needs just a triply controlled toggle and
linear and quadratic terms need ordinary gates. A triply
controlled toggle with inputs a,b,c and target t uses one
distinct arbitrary bit u: apply u+=ab, t+=uc, u+=ab, t+=uc.
This restores u and changes t by abc. There is such a bit
eventually. Thus the extra update takes polynomial size,
even when the linear forms are dense.

Use any fixed middle M carrying a k-space through as in
Section 1, with M(z) equal to Aff_M(z) plus a displacement
in a fixed subspace S. Assume for some constant gamma>0,

    dim S + max(dim U_L,dim U_R) <= (1-gamma)n.

Choose H_L,H_R independently uniform invertible, and both
polynomials independently of these and each other; constants
in the affine maps may be fixed. The following argument also
works for fixed external H_L,H_R satisfying the two vector
conditions below.

The inverse R^(-1)(y) differs from Aff_R^(-1)(y) by a member
of U_R, by writing out (122.7) at the preimage. Consequently
in (122.3) on the left one may use any m annihilating

    W_L = H_M^(-1) (S + H_R U_R).

Indeed the linear part of the affine remainder is H_R^(-1) H_M,
and its displacement is in H_R^(-1) S + U_R. Analogously
M^(-1) has displacement in H_M^(-1) S relative to its inverse
affine map. For the right side one may therefore use any m
annihilating

    W_R = S + H_M H_L U_L.

Indeed L^(-1) M^(-1) has affine linear part H_L^(-1) H_M^(-1)
and displacement in H_L^(-1) H_M^(-1) S + U_L. Pull this back
by H_M H_L. In particular one cannot omit H_M on H_L U_L
even though doing so leaves the dimension bound unchanged.

For F=L,R the bad event H_F v_F in W_F has probability
<=2^(1-gamma n), since the subspace depends only on the other
linear map. Use the union bound. Otherwise fix a witnessing
m on each side with m H_F v_F=1 before choosing either h_F.
The corresponding scalar observation of the endpoint or its
inverse is an affine function plus

    g_F(D_F x) + h_F(D_F x),      g_F(t)=m H_F a_F(t).

For any fixed nonzero shift e in d=d_F bits, taking differences
of the uniform polynomial h_F at e gives a uniform multilinear
polynomial of degree <=2 on the d-1 quotient coordinates.
To see it, change basis to make e the first unit vector.
The space of degree <=3 functions is invariant by substitution
and binary square reduction in both directions. The difference
takes exactly the coefficient of the first variable, a
surjective linear map to those polynomials. Thus the probability
that the difference of g_F+h_F at this e is constant is at most

    2^(-(d-1)-binom(d-1,2)),

including the case that the prescribed difference modulo
constants is not quadratic. Union bound over all nonzero shifts
gives <=2^(1-binom(d-1,2)). With the complement probability
the recovered space is exactly ker D_F. Every member passes
through F as a translation by (122.7). The mask search in
Section 3 thus succeeds on this ensemble except with probability

    2^(2-gamma n) + sum_(F=L,R) 2^(1-binom(d_F-1,2)).

This argument is independent of the core's degree and gate
structure, but the cores must be fixed independently of the
cubic choices. It also supplies a deterministic version for
any fixed choice of the polynomials satisfying the two actual
constant-difference conditions.

For example, take d_L=d_R=n-k and arbitrary polynomial-size
permutations on those active bits, in arbitrary input bases.
In adapted coordinates the core fixes the other k bits;
allow the extra toggle on one of them. Then dim U_F<=n-k+1.
Take the middle to be any polynomial-size permutation on
floor(k/3) bits fixing the rest in some basis, with affine
changes at either end. Require floor(k/3)<=n-k, e.g.
lambda=1/10. The dimension condition holds eventually with
gamma=lambda/2, and the middle carries at least k translation
directions through. The fixed bases need not appear in any
list tried by the compiler. This allows two unrelated cores
each acting on about 90 percent of the wires, with *arbitrary*
polynomial-size computations there, as well as a nontrivial
middle. It does not give a procedure for inserting such cubic
updates into an arbitrary existing spelling without changing
its endpoint.
