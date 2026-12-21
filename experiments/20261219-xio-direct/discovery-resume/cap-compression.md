# Compressing a capped interval into a priceable family

21 December 2026 on 146675c with the experiment delta.
[Interval search](interval-search.md), [tree pricing](endpoint-search.md),
[transfer](local-load.md). **Unconditional compression
algorithm and improved search alternative. No polynomial
cap guarantee in general.** Use the same December B, n,N,s,
eta,L,B,W, normalized question weights, T,b0,delta and h_l
as in those notes, with W>=2 and b0<0 for the search.

The compression target is the **set of histories on which
some replacement succeeds**, not the set of replacement
permutations. One common word or even one mixture working
for every history is unnecessary. The best member can
depend on the unknown history until the interval reaches
the two physical ends. This requires a way both to test
all members negatively and to carry a *positive* selected
member through an extension. These are different operations.

## 1. Representation

Write K for the common history system, p for a point of
it, and I=[i,j] for a pair of boundary times. Include the
common marginal constraints that make every p_ij(x,x',.,.)
a probability table. A signed partial action A has two
zero-one incidence matrices A^+,A^- on its local input
and output, by sign. Each row or column has at most one
entry in their union. Define

    D_I^s(p)_(z,w) =
        sum_(x,y) (s C_xy-a_x-b_y) p_ij(x,P^(-1)(y),z,w)

for s=+1,-1. Its score F_I(A,p) is the sum of the two
entrywise inner products. This is (I) of interval search.
The total absolute coefficient mass for each D_I^s on
z,w at exact p is bounded by sum_xy (|C_xy|+a_x+b_y),
polynomial. One can strengthen K by imposing the marginal
permutation equalities, e.g. for sums over x' at fixed
x,z,w the result is the one-point marginal for x,z.

A family here has a poly(N,s) unit-box linear description
of a flow v whose projections are the convex hull of
(A^+,A^-) for its actual members. We need an exact
polynomial algorithm maximizing any pair of price tables
and returning an implementing member. Sizes of all
printed members meet the piece bound of local load. A
family may have far more than poly(N) distinct members.

**Endpoint trees.** Use Section 1 of endpoint search,
including the terminal signed depth convention. Here is
the flow explicitly. For each pair of subcubes give its
node one unit of incoming mass at the root and otherwise
the sum of incoming edge masses. Divide among its finite
leaf alternatives (including sign) and its splits. At
a split of mass t put a nonnegative transport matrix on
its input and output ports with every row and column
sum t. Send each entry to that pair of child subcubes.
Project terminal mass by the literal signed leaf graphs.

An actual tree gives a unit-box flow: no particular
nonempty input subcube occurs twice on separate branches,
and dimensions strictly decrease on a branch. Conversely
condition on reaching a node and choose among its outgoing
alternatives in proportion to their masses. For a chosen
split with t>0 decompose the port matrix divided by t
into matchings by the support argument of endpoint
search Section 3. Sample one matching for all children.
Induction down the levels gives each incoming marginal
exactly: distinct ways of reaching a particular node
are mutually exclusive. This constructs a law on genuine
trees with the prescribed projection. In particular no
independence relaxation on the two sides of a matching
is used. Maximization uses the original matching DP,
now with two arbitrary edge scores and zero for off.

Fixed outside positive words on **both** sides of this
tree are free for optimization: pull the two price
tables back through the fixed bijections. Pay for those
words in compilation. One may place the signs after
a nontrivial prefix, by evaluating its bits via Q134
as in endpoint search. A polynomial union is also a
family (one initial flow split).

## 2. A second family: two programmable layers around a fixed middle

This version can put an existing cap word directly
**inside** the new member. Fix arbitrary public tables
of input blocks and output blocks, each a partition.
Choose an action independently on each input block, run
a fixed short bijection J, then choose an action on each
output block. Each action preserves its own block, is
identity off it, and is supplied by a polynomial menu
of literal words. One may include a sign or off value
as a cheap function of the input on each block and
multiply the signs, with zero absorbing. Charge all
literal copies and all tests of sign or off.

For example use <=2^h input and <=2^h output prefix
blocks, h=floor(eta n/16), with polynomial-in-n,s
controlled free-coordinate actions and simple signs,
plus polynomial-in-n,s length J. More generally J
can itself be a selected unsigned endpoint tree of
depth floor(eta n/8). This gives word price <=L,
and flag price <=L 2^o(n) by reading the prefix to
the second decision once per required test via Q134.
Use more elaborate menus only with checked prices.

Join input block u to output block v if J sends any
point of u into v. This graph is independent of every
programmed decision. The contribution for this pair
is a function of just their two choices: sum over
z in u for which J applied to the first chosen image
lands in v and use the second choice there. All
contributions add, even for an arbitrary price. Thus
for a forest use a table on each edge of joint choices
with matching singleton marginals, and optimize by
rooting the trees and taking best replies from leaves
upward. Joint edge marginals are exact: sample the root
choice, then sample each child conditional on its
parent using that edge table. Zero-mass rows never
need sampling.

More generally supply bags forming a tree, covering
every edge, with the bags containing each vertex a
nonempty connected subtree. Let the product of menu
sizes in each bag be polynomial in N,s. Use consistent
joint distributions on bags, assign each edge to one
bag, and apply the same proof with conditioning on
the intersection of adjacent bags. A variable appearing
on both sides of any cut occurs in that intersection,
so no conflicting choices are possible. Conditional
maximization is equally local. All incidence and bag
tests are offline on actual endpoint tables.

The same method works through many successive layers
when each local trajectory payoff is assigned to a bag
containing all choices on which it can depend. One
way to get these dependencies is to propagate each
input's possible states through the allowed menus and
collect every queried decision. Overestimates are safe.
One must verify the bag and member-price conditions,
not assume that arbitrary compositions preserve them.

## 3. Compressing a given list, over all relevant histories

Let R be the capped explicit list on I, h=h_(j-i),
and G a proposed replacement family. The test is

    for every A in R, there is no p in K with
        F_I(A,p) >= h,      max_(Q in G) F_I(Q,p) <= h.        (C)

Each search is linear, with the last inequalities
separated by the family pricing algorithm. Use the
unit-box update of endpoint search Section 3 with
any chosen inverse polynomial tolerance. Exact
infeasibility is enough. An approximate feasible point
is only a failure to certify. One can try the sharper
version imposing additionally that all longer-interval
family maxima are <= their thresholds on this same
p. Again use separation. A true longest success then
always survives, possibly at an even longer interval.
Do not delete those longer families at the same time
without preserving their successes too. Replace one
list at a time; the statement being preserved is that
every previous longest length has a successor at least
as long on every **actual** realization. The identity
seeds can always be retained.

Equality at h on both sides is sufficient for
compression too, but (C) conservatively asks for a
strict new success. To include exact ties, also
accept syntactic containment or endpoint membership
of every old action in G. The latter is a single
price calculation per action: maximize twice the
number of common signed entries minus the number
of new signed entries, and compare to the number
of old entries. The deficit is the size of the
symmetric difference. In particular the off-domain
completion and the old internal syntax need not
be preserved.

**Constructing G.** Besides the unwrapped endpoint
family, try left and right environments from every
cut of every stored program (cross pairs allowed).
For a fixed environment pull all old actions into
its inside coordinates. At each pair of subcubes
include affine extensions learned from those residual
tables by endpoint search Section 1; keep signs
separate. One can include an arbitrary literal old
inner segment as a leaf if it is an available short
word on the free bits sending the free labels as
required. Also try each stored middle word J in
Section 2, using its measured block graph. Include
identity and available local actions learned from
the other stored programs. Use a public bounded pool
and explicitly charge the new description. Simply
keeping all old words as root alternatives is not a
saving. For a polynomial-in-N cap there is no need
to enumerate any of the exponentially many joint
tree choices. One family can reassemble a different
choice of all port matchings or local actions on
each history, including combinations never stored.

## 4. How an implicit positive choice can grow

Negative tests on G are easy by (C). The positive
test max_Q F_I(Q,p)>=h is **not linear** in p. In
particular replacing Q by unknown fractional choices
and multiplying by p is not a linear program. Use the
following outer approximation *only* for finding
candidate extensions.

For a selected family with flow variables v in [0,1]
use the common K variables p in [0,1], and add
coordinates z_ab representing v_a p_b. Include both
sets of constraints, multiply each history constraint
by each v_a and 1-v_a, and each family constraint
by each p_b and 1-p_b. Replace products by z_ab,
including the box constraints. This is an explicit
polynomial-size linear system. The score F_I now
has a linearized version Fhat in p,v,z. At an
actual history and an actual chosen member all these
relations are valid. A returned fractional z is
**not** presumed to factor.

In the longest-interval search try a selected family
in place of a selected word. Require Fhat>=h and
the same lower bounds for the chosen adjacent-letter
extensions, evaluated with the *same* v,z, merely
permuting the two indices of their action as needed.
Require all longer families low on p by ordinary
separation. A concrete witness to a longest success
still fits exactly. On an approximately feasible
point add the **whole family** wrapped by each of
the chosen left, right and joint extensions. Each
has the same flow description with relabeled outputs
and is priceable by pullback. Previously present
identical wraps can be skipped: the selected high
branch could not be a longest true success with
these choices. More generally a containment proof
by (C) for the extended family also allows skipping
this branch. For an implicit old family in (C) use
the lifted positive test; it is conservative in the
same direction.

At the entire interval, always price the actual
family on the **fixed physical endpoints** and return
the actual optimizing program if it passes. There
is no relaxation at that readout. A branch with a
full extension can be rejected immediately if the
entire extension family fails this test. Only the
existence of a true replacement inside the unknown
history justified trying the extension. No fractional
member is printed.

One can now budget **different families and wraps**
instead of individual replacements. For bounded work
set a separate polynomial cap on all discovery, merge,
and extension operations, including unsuccessful
attempts. Do not iterate indefinitely just because
the number of live families shrinks. For example
archive every paid wrapped family, skip repeated
extensions, and allow at most a public polynomial
number of new base descriptions of polynomial size.
A strict compression or exact membership certificate
permits retaining just the new family as a live
representative, keeping the previous success implication.
An archive with later changes to other lists can use
the unconditional (C) or recompute any conditional
skip before relying on it. If no full trial works
and a branch has not been validly skipped, extend
it, or report a cap. A true longest success proves
that these operations cannot simply exhaust all
branches while all full-price trials fail.

## 5. Paying for approximate reassembly only at growth

There is a direct constructive alternative to the lifted
test for many explicit extensions. Define the original
input prices

    r_x = sum_y |C_xy| + a_x + max_y b_y,
    R(k) = sum of the k largest r_x.

At any true history changing the signed partial action on
k local inputs alters (I) by at most 2 R(k), since those
inputs pull back through a permutation and each contributes
at most r_x in absolute value. A sharper option separates
out b: replace r_x by sum_y |C_xy|+a_x and add twice
the sum of the k largest b_y to the bound. The two
actual output maps are permutations, separately. Off
versus off costs nothing. These bounds are on **all true
histories**; an auxiliary flow need not satisfy them unless
they are imposed.

For any explicit A, minimize this mismatch count over a
proposed family by a single pricing call. At each row
give reward one for the same signed outcome (or both
off), zero otherwise. To implement an off reward as
an edge price, subtract that row's off reward from
both on rewards and add the constant back. Thus one
can actually obtain a closest endpoint tree or joint
two-layer assignment with no history search.

Suppose A is the extension from length l to length s>l.
Whenever the loss bound is <=(s-l) delta, include the
new family instead of that individual A. A true
length-l success then implies a length-s success.
For a candidate family already present this even skips
the branch without adding a word. This is safe at
**extension**, not arbitrary repeated compression on
the same interval at the same threshold. To handle
an implicit family one can supply a map of old members
to new ones by an explicit flow on pairs with the
following properties: every old member has a lift to
a pair, and all pair scores for number of mismatches
are bounded. For instance keep the tree splits and
matchings and replace each signed terminal action by
its own closest template on the same pair of subcubes.
Maximize the sum of those errors over old choices by
the matching DP with the leaf prices now equal to the
errors. The mismatches add since the input leaves
are disjoint. This is a uniform test even though
different old members have different repairs.

## 6. Detecting correlations in the lift

The triangular statement of interval search does not
automatically apply to a new **family** just because
its lifted positive test succeeded. Here is a check on
what actually happened. Let p,v,z be the approximate
solution and consider one proposed extended interval J
of length s>l. Let G be the wrapped family. Compute

    u = max_(A in G) F_J(A,p)

by exact pricing. Old families have scores <=h_s+delta/8
there. The new lifted score is >=h_s+7 delta/8.

* If u>=h_s+delta/2, there is an actual priced member
  separated from **all** earlier family members on p
  by >=3 delta/8. Keep its explicit implementation as
  a seed too.
* Otherwise the lifted score exceeds the exact optimum
  on the same p by >3 delta/8. This quantifies a loss
  in treating the fractional selected tree as a fixed
  tree. It cannot happen for a genuine deterministic
  lift. It is not evidence that the earlier families
  already suffice.

A constructive refinement is to branch on any bounded
number of binary choices (a tree alternative, port edge,
bag assignment, or record event) and rerun the system.
For an original integral tree and history the corresponding
branch still exists. More specifically, write the lifted
score as sum_a L_a(z_(a,*)) with linear L_a, including
an always-one alternative for constant terms. At exact
feasibility the product evaluation sum_a v_a L_a(p)
is at most u by the flow projection property. Thus
the second case has a positive excess in at least one
of the terms L_a(z_(a,*))-v_a L_a(p). Fixing that
binary alternative to either 0 or 1 forces its excess
to zero by the box constraints. In the tolerance-based
solver use the direct u comparison for the verdict;
the largest observed individual excess is a branching
heuristic only. This avoids silently assuming exact
factorization at nonintegral points. No bound on how
many such refinements are necessary is asserted.

## 7. A simultaneous compression example

The distinction between angular separation of the
score functions and the size of one usable family is
substantial even on genuine histories. Take **any**
short P and increase the public slot allowance by a
fixed polynomial for this example. Put
d=ceil(2 log2 n), q=2^d and use d controls and
eight target bits. For each q-entry byte table f
the map J_f XORs its byte into the target according
to the controls. It is a single endpoint tree:
match control values identically, then translate on
the free coordinates. It takes poly(n) literal gates
by the spare-bit rule, d<=h' eventually.

Pad a realization of P by J_f followed by its inverse
before the source, with the same two public padded
interval lengths for all f. Take positive uniform
true weights C_(x,P(x))=1/N, no other weights. On
the history for f, the first interval with replacement
J_g has price exactly Pr_a[f(a)=g(a)]. Greedily one
can choose >=2^q tables with pairwise agreement
<1/4: a fixed table excludes at most a fraction
2^q 256^(-q/4)=2^(-q) by the union bound on q/4
coordinates. These words have diagonal price one
and cross-price <1/4, yet **one** family prices and
grows all of them. The argument does not enumerate
the packing. Even the signed thresholds can separate
these scores with B=1,W=2. This only illustrates
compression: it does not force the actual algorithm
to reach a cap, or assert all the longer-interval
failure constraints of a particular run.

**First remaining gap.** Bound the number of different
families and environments needed by the search for
arbitrary short P, or recover an adequate full price
when many families are separated or their lifts show
the second outcome of Section 6. The growth rule,
merging tests and positive-lift check do not prove
such a bound. In particular a generic product of
two arbitrary tree classes is not treated as an
exactly priceable family.
