# Pricing endpoints, with a second search along all short realizations

21 December 2026 on 146675c with the experiment delta.
[Local load](local-load.md), [earlier upper-price search](adaptive-price.md).
**Exact pricing and an unconditional discovery alternative.
The cap event in Section 5 is not ruled out.** No assumption.
Use the December B contract, N,s,eta,m,D,L,B,W of the
local-load theorem. Matrices here are chronological: XU
means X followed by U, i.e. (XU)(x)=U(X(x)).

There are two different kinds of decision. Inside one
candidate, match whole input subcubes to output subcubes
adaptively. Across many consecutive candidates, use lower
bounds on the price still attainable. A lower bound need
not itself be the score matrix of a short circuit. It can
be discovered from the endpoint and certified against
fractional permutations. This lets one actually emit a
word by following the certificates; no unrealizable
fractional path is rounded gate by gate.

## 1. An exact endpoint oracle

Set h=floor(eta n/8). Define a class of permutation trees.
The state is a pair of coordinate subcubes A,B0, both of
codimension j<=h, together with a remaining depth bound
h-j. The root is the pair of full spaces. At a node:

1. Select the same positive number p<=h-j of free
   coordinates on each side, in any two sets. Partition
   each cube by their 2^p possible values. Pair those
   values by an **arbitrary bijection**. Solve each
   resulting child independently. Neither the order nor
   the groupings of future coordinates are fixed.
2. Or finish by a bijection of the ordered free coordinates
   from a polynomial-in-N public menu of short actions for
   this pair. Give the entire leaf sign +1, -1 or zero.
   Zero switches off its domain but still completes the
   permutation. Unsigned full trees have all signs +1.

For specificity the leaf menu can contain every translation,
all words on the free coordinates up to floor(n/log2(n+2))
gates, and **fitted** maps from the endpoint. Here is a
concrete latter rule. For points of A arriving in B0
take their paired free strings from P. Fit all affine
equations mapping those inputs to those outputs with a
single invertible linear part and a translation. Empty
data uses the identity. Otherwise subtract one pair and
eliminate on the differences, requiring a well-defined
map with equal input and output ranks. Complete bases on
the two sides for an invertible extension. Include the
result with public ties when feasible. Do this also on
public subsets of the data, e.g. every further coordinate
restriction of either side; charge every fit offline.
This discovers arbitrary dense affine changes, not just
members of the enumerated word menu. More generally use
any deterministic polynomial list of available reversible
programs of poly(n,s) length on the free bits.

For rational prices C_xy and loads a_x,b_y the payoff
is the local-load (3):

    sum_active x [ sign(x) C_(x,Q(x)) - a_x - b_(Q(x)) ].

Take the best leaf directly. At each split compute all
child values for all pairs, then use a maximum-weight
perfect matching. For completeness, from an optimal
cardinality-k matching augment by a cheapest alternating
path with negative weights on forward edges and positive
weights on reversed matched edges. No improving directed
cycle exists by optimality. The difference with any
cardinality-(k+1) optimum contains an augmenting path,
and the remaining components together preserve cardinality
and cannot improve the k optimum. This proves induction;
finite shortest simple paths use polynomial relaxation
rounds. There are at most 9^n states and 4^n coordinate
set pairs at a state. Child values add because the two
partitions are disjoint and matched bijectively. This is
an exact oracle, including signed and inactive regions.
It also recognizes membership from a full permutation
by maximizing unsigned agreement and asking for N.

**Implementation.** At a node the output-side pinned
positions already have their final bits. The remaining
physical bits carry the input-side free bits in sorted
order. Permute the free positions so the p selected
inputs occupy the p selected output positions, with
the remaining positions in the required sorted order.
Apply the matching permutation there. Control both
operations on the current output pins. Each of at most
2^p transpositions can be implemented by walking a
cube-edge path and back except for its last step. Its
controlled edge flips use at most j+p-1 controls. A
controlled wire exchange is three controlled additions.
Leaf gates can be controlled on the pins with at most
h+2 controls. Thus Q24's borrowed-bit implementation
applies eventually and fixes all points outside the
controlled region. Descendants stay in their matched
region. The total of 2^p over internal nodes is the
number of tree edges, O(2^h), and the word costs
poly(n,s) 2^h. Its sign and activation are read by
testing input subcubes of the leaves.

Call the unsigned full actions U. Allow any fixed
polynomial T>=max(1,s(n)) such actions, then one
signed tree applied on the resulting state. The terminal
sign and activation can be read on the original input
by applying Q134 to the prefix word, but care is needed
not to pay the whole prefix per leaf. For this reason
in **terminal signed trees only** restrict the depth to
h'=floor(eta n/16) (one may also use that depth throughout).
The terminal flags cost at most

    poly(n,s) 2^(h+h') 2^o(n) <= L 2^o(n).

The whole permutation has length <=L eventually. All
individual NCT gates and the identity occur in U. Thus
this larger class has a true full-domain witness on
**every** promised P, at arbitrary polynomial depth,
not only a single adaptive routing tree. The next issue
is to find useful members, possibly with other endpoints.

## 2. Pricing a continuation by a matrix on prefixes

Fix one pricing round, with its question weights normalized
to sum one. At an intermediate stage the actual prefix
permutation X maps original x to current z. Use the
inner product on all matrix entries. For a terminal
signed tree A define the matrix

    R_A(x,z) = active(z) [sign(z) C_(x,A(z)) - a_x - b_(A(z))].

The payoff after X is <X,R_A>. For any doubly stochastic
X, not just a permutation, maximize it by Section 1 with
prices X^tr C, X^tr a, b. Similarly, given a future
matrix G, optimize <X,U G> by unsigned Section 1 with
edge values sum_x X_xz G_(x,w) for z sent to w.
Both are **linear price** calls on whole endpoint actions.

At stage i represent a lower bound by a finite envelope

    L_i(X) = max_F [c_i(F)+<X,F>].

For i=T a fresh exact piece R_A with constant zero is
valid. For i<T a fresh piece U G with constant c_(i+1)(G)
is valid if G is a next-stage piece. Include the zero
piece (abstention) everywhere. Here and below a piece
of an envelope is an affine function, not an active
local-load trial.

**More general learned pieces.** Given any proposed F,
set c_i(F) to a certified lower estimate of

    min_(X doubly stochastic) [ J_i(X) - <X,F> ],               (4)

where J_T=max_A <X,R_A> and
J_i=max_(U,G) [c_(i+1)(G)+<X,U G>] otherwise. Use only
already completed deeper stages. Implementing (4) below
also recovers witnesses for the estimate. At a real
prefix, to realize any bound L_i(X) simply maximize
J_i(X) and continue with the chosen action. This costs
one unsigned oracle per next piece, or one signed oracle
at the terminal stage. Induction proves the returned
trial has value >=L_i(X). The selected successor may
depend on the **whole prefix**. There is no need to
synthesize F itself, and mistakes are not multiplied
by the number of paths. In contrast with an upper
relaxation, any single successful bound is actionable.

For instance try F made from R of the target itself
pulled back through tentative remaining endpoints
P^j, P^(-1), feature-conditioned matches of Section 1
or compositions of a fixed number of those found so
far. At a proposed remaining endpoint V use
F(x,z)=C_(x,V(z))-a_x-b_(V(z)). These tables are for
certification, not a call to P on the printed wires.
One can add all proposals before the enrichment below.
Use bounded polynomial lists and entries; skip pieces
with excessively negative intercept (e.g. below minus
N times the maximum absolute entry, since zero dominates).

## 3. Implementing the game

Equation (4) is a zero-sum game. A minimizing pure
choice is a prefix permutation X and a maximizing one
is a continuation piece (G',c') of J_i, with payoff

    c'+<X,G'-F>.

One can use distributions on permutation matrices in
place of doubly stochastic matrices: on the positive
support of such a matrix, any set of rows has at least
as many neighbors by summing masses. An augmenting-path
search gives a perfect matching (otherwise the alternating
reachable rows have too few neighbors). Subtract its
smallest entry along the matching; the residual has
equal row and column sums and at least one fewer positive
entry. Iterate, separating the zero residual. The
minimizing reply against a mixture is thus one matching.
The maximizing reply against a mixture is Section 2.

Here is an elementary bounded algorithm to additive
epsilon=1/poly(N,s) without a general game solver. Use
the entrywise Euclidean norm. Maintain X in the unit
box, with penalties for failing the row and column
equalities handled as follows. Equivalently minimize
the maximum of the affine scores of the game **and**
the tests for doubly stochasticity via threshold trials.
For a candidate threshold v require

    row and column sums = 1,
    c'+<X,G'-F> <= v       for all continuation pieces.

Start at zero. With tolerance e, if a constraint
is violated by >e take its outward normal H and
move by -e H/K, clipping entries to the unit interval,
where K>=1 bounds all squared normal lengths. All
required checks use the maximizing reply. If there
were an exactly feasible point the squared distance
to it would decrease by >=e^2/K on every update.
After >N^2 K/e^2 updates reject the threshold as
exactly infeasible. A rejection therefore certifies
v itself as a lower bound, which suffices for (4).

For completeness an accepted threshold also gives
an approximate upper bound. Delete excess mass
from each overfull row and then column. At most 2Ne
is deleted. Fill row and column deficits by matching
their missing masses, at most 3Ne total. This produces
a doubly stochastic matrix within entrywise l1
distance 5Ne. If |(G'-F)_xz|<=M0, the game value is
<=v+e(1+5NM0). Choose e<=epsilon/(4(1+5NM0)) and
bisect an enclosing interval to width epsilon/2,
raising the lower endpoint on rejection and reducing
the trial upper endpoint on acceptance. The upper
endpoint plus epsilon/4 remains an upper bound;
the lower one is certified within epsilon. Alternatively
use a fixed fine grid. Use dyadic enclosing bounds,
fixed dyadic precision and outward lower rounding when
necessary. The affine coefficients and increment
denominators have polynomial bit lengths and there
are polynomially many updates. Throughout the games
use coefficient magnitude bounds polynomial in N,s.
To realize a lower estimate use the maximizing reply
at the actual prefix, not any fractional permutation
used by the game solver.

## 4. Finding missing continuations without knowing the path

The following enrichment is aimed specifically at the
unrestricted promise. It only uses the literal NCT and
blank members of U as **mandatory** transitions in the
search for holes. Section 2's much larger class supplies
the responses. Take W>=2 here; leave the W=1 case to
the exact single-price oracle when available.

Let mu,nu,l be the total normalized question weights
on true entries, wrong entries and both load lists.
In local-load Section 2 the constant term in weighted
gain is

    b0 = (l - mu/W + nu/(16W))/B.

With b0>=0 abstain. Otherwise l<mu/W, nu<16mu so
mu>=1/18. The unknown true full word with all signs
positive has **gain**

    b0 + mu - l >= mu(1-1/W) >= 1/36.

Indeed subtracting (mu/W-l-nu/(16W))/B costs at most
mu/W-l. Thus the relevant slack before searching is
constant, not 1/W. Set

    delta=1/(128(T+1)),     tau_i=-b0+i delta.

For each depth i choose a public polytope K_i of prefix
matrices including every i-prefix of every T-slot
realization of P, with auxiliary coordinates allowed.
Use bounded polynomially many unit-box variables, bounded
polynomial magnitude rational linear tests of polynomial
bit length, with K_0={I} and K_T={P}. Only **these**
sets may use the promise of eventual arrival at P.
Never restrict the minimization in (4) to K_i: a chosen
response from J_i need not permit exact completion to P.

One choice is doubly stochastic matrices with both-end
support restrictions: for each x,z admit X_xz>0 only
when x can reach z in i literal steps and z can reach
P(x) in T-i steps. Strengthen this as follows for any
fixed tuple order q. For each ordered tuple of <=q
distinct inputs use a unit flow of joint states from
that tuple to its P-image, through all T slots. Include
the letter on each transition and require marginal flows
under deletion and reordering of coordinates to agree,
including the common one-letter marginals. Require X to
be the one-point marginals at time i. Deterministic
realizations give unit-path witnesses, with distinctness
preserved. There are polynomially many coordinates and
linear constraints. The argument does not infer a
joint path distribution from these flows. Other valid
linear restrictions on all actual prefixes may be added.

Initialize L_T with zero and R_id for the fully active
positive identity. Then L_T(P)>=tau_T. Work backwards
one level at a time, keeping deeper levels fixed.
At level i start with zero and any proposed certificates
from Sections 1-3. For each literal or blank U and
each next piece (G,c) search for a point with

    X in K_i,
    c+<X,U G> >= tau_(i+1),
    L_i(X) <= tau_i.                                           (5)

The last line is one inequality per current piece.
Use the unit-box feasibility procedure in Section 3
on this entire linear system with tolerance delta/8,
including any auxiliary variables. It either rules out
exact feasibility or supplies simultaneous approximate
inequalities. On an approximate answer append the
piece (U G,c) to L_i. It is valid at **every** actual
prefix by composition, even if X was fictitious. In
addition one may optimize J_i at that approximate point
after repairing its matrix, and add the resulting
continuation too. Restart (5) with the larger envelope.
An earlier exact infeasibility remains valid.

Stop when all (5) are infeasible, or after a chosen
polynomial-in-N,s number M of additions from (5) at
one level. In the first case if X is an actual prefix
of a true path and its actual next letter U satisfies
L_(i+1)(XU)>=tau_(i+1), the successful next piece would
witness (5) if L_i(X)<=tau_i. Therefore L_i(X)>tau_i.
Induction from P proves L_0(I)>=-b0, and Section 2
produces the required nonnegative gain. At any earlier
point a successful directly priced trial works too. T
levels with polynomial caps and polynomially many pricing
rounds cost bounded poly(N,s) work for fixed exponents.

This direction differs from [the upper search](adaptive-price.md).
The only place a true continuation is used is to show a
**hole** would still exist if the search stopped too early.
Every lower piece pays for a constructive response at
all states, and a response can immediately leave the
possible-true-prefix sets. No actual source spelling
or weight on such a spelling is consulted.

## 5. Exact output of a capped search

Fix the menu, q, M and public ties. Either all pricing
rounds finish and local-load applies, or one obtains
a single public price C,a,b and depth i<T with M pairs
of a fractional state X_j and certified affine score
function f_j, and simultaneous checks

    X_j satisfies K_i to delta/8 in the unit box,
    f_j(X_j) >= tau_i+7 delta/8,
    f_k(X_j) <= tau_i+delta/8       for all k<j.                 (6)

This includes all earlier optional lower pieces at
that level in the last test. Auxiliary variables and
the specific certificates are available. The score
separation is 3 delta/4, independent of B,W. Each f_j
has literal first step and a certified continuation
obtainable at a real prefix. These checks are consequences
of the **actual** pricing run, not a proposal to deduce
unrestricted success merely from the size of the margin.
They do not require corresponding statements on the
transpose array of cross-scores.

Boundary checks: the empty response contributes gain
b0 even with no covered points. At a full positive
identity target the identity suffices in every round
where a positive response is required. With one layer
and K_0 fixed, direct maximization over literal first
steps and terminal optimizers already captures the
promised trial. Without caps, adding every transported
terminal identity score backwards plainly includes the
true one; this last operation need not be polynomial.

**First gap.** I do not have a polynomial bound on
the additions in (5) or a universal method to replace
a large list in (6) by a smaller set of lower pieces.
The true spelling gives the constant slack uniformly
but not a public small collection of intermediate
scores. Sections 1-5 supply an unrestricted search and
an explicit remaining obligation, not a solution of
unrestricted comparison B.
