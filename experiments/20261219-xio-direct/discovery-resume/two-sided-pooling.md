# Two programmable sides and a moving middle

21 December 2026 on 146675c with the experiment delta.
[Pooled search](pooled-search.md), [transport](pooled-transport.md),
[matched trees](endpoint-search.md), [older two-layer
compression](cap-compression.md). **Unconditional pricing algorithm
and bound, not a proof of universal success.** This is a separate
endpoint-only route for the original December B. No assumptions
and no distributional comparison of intermediate programs.

The new objective uses the cell determined by **both** the
entering and leaving tree decisions. Even for a fixed pair of
tree leaves, its mass can change with every letter of the
middle path. The earlier equiprobable-state-label calculation
does not apply. There are two useful facts here:

1. A variable-mass cell admits a conditional squared reward
   using two simultaneous record executions. A different
   observation of the path may inform each cell. The
   observations are discarded, and the final program uses
   one actual spelling in the middle.
2. The resulting rewards are nonnegative on **interactions**.
   One can optimize a whole tree on one side at a time
   with a quantitative guarantee against the *joint*
   optimum. There is no treewidth hypothesis on the
   interaction graph, even if both tree structures vary.

## 1. Actions, cells and prices

Use the notation of pooled search Sections 2-4 at a current
positive price: C has entrywise absolute mass one, b>0,
e=1/(256r), and K0=K/(2 ceil(sqrt(n+1))). Take

    h=floor(eta n/16),        H=2^h,
    tau=4 (b+e)^2/K0^2.

The following search tries to construct an actual score
of energy at least tau. It can always use any smaller
one that passes the direct gain check (S2).

Before the middle use an arbitrary unsigned matched tree
of depth <=h as in endpoint search Section 1, with
polynomial-in-N,s public leaf menus of poly(n,s) literal
cost. After the middle allow an **independent** tree
of the same kind. A leaf i on the first side is a
bijection from a subcube A_i onto a subcube B_i; a leaf
j on the second side takes C_j to D_j. Here C_j denotes
a subcube, not a slice of the price matrix C. Denote the
leaf actions by f_i,g_j. Use distinct indices for
alternative actions, including on the same pair of
subcubes. All potential leaves, including their two
subcubes and the menu index, can be listed in polynomial
time. Only one selected tree per side is printed.

The middle word J is drawn in the proof from a public
acyclic rational path law of polynomial size, with every
path implementing a permutation of length at most
poly(n,s) H. In particular it may use all s(n) individual
source slots with every allowed letter and blank. It may
also concatenate earlier public proposals within the
price. For a fixed J define

    A_ij(J) = { x in A_i : J(f_i(x)) in C_j },
    d_ij(J) = |A_ij(J)|/N,
    c_ij(J) = sum_(x in A_ij(J)) C_(x,g_j(J(f_i(x)))).

These are defined even before choosing the trees. They
depend on no other decisions of the two trees. For an
actual pair of trees F,G the sets on their leaf pairs
partition the original inputs, and

    E(F,J,G) = sum_(i in F,j in G) c_ij(J)_+^2/d_ij(J)          (D1)

is exactly the energy (S3) on this partition. Interpret
a term of mass zero as zero. For example even if the two
trees have uniform depth, arbitrary J can make some
intersections empty and others a whole input leaf;
using the product of the nominal leaf densities in
(D1) would be unjustified.

**Price of an actual response.** Given the trees and J,
form the real endpoint Q by running F,J,G in that order.
The indicator of a cell is the test of A_i on x and
of C_j on the state after the first two programs.
Charge Q134 to that actual prefix on the original
injected input, never to a noninjective subcube
restriction of a point. A superlevel is a union of
<=H^2 such predicates, a disjoint sum implementable
by XOR. Its price including all copies is at most
H^3 2^o(n), since the prefix length is poly(n,s) H.
Thus Q and each superlevel meet L and (L+1)2^o(n)
eventually. This is why the tree sizes were specified
on **both** sides. Empty cells receive coefficient zero.

## 2. A two-execution lower price with variable mass

For each potential pair i,j take a finite public menu of
observations O of a middle path. Each observation takes
polynomially many values and is computed by a polynomial-
state automaton following that path. It may track one
additional input through J, e.g. its state at any
chosen cut, its terminal state, or its entire trajectory
tested against a sequence of prescribed sets with the
first exit time returned. The observed input and the
observation may be chosen **separately for every pair**
from all N inputs and all cuts. Include a constant.

For each observation value o compute the two unnormalized
moments

    u_o = E_J 1[O=o] c_ij(J),
    v_o = E_J 1[O=o] d_ij(J).

For v_o>0 let z_o=(u_o)_+/v_o; otherwise use zero.
This division is by an offline **first moment**, not
by the unknown size at a future word. It has polynomial
bit cost. Indeed |c_ij|<=N d_ij, so z_o<=N. For
nonnegative z and positive d,

    c_+^2/d >= 2 z c - z^2 d.

This holds at d=0 too, as c=0. Maximizing the
expectation of the right side over all nonnegative
z depending on O gives

    R_ij(O) = sum_(o:v_o>0) (u_o)_+^2/v_o.                    (D2)

The inequality is equality if the positive rate c_+/d
is a function of O on the positive-mass paths. Refining
an observation never hurts. For example if the same
cell has d=1/2 and c=+1/2 or -1/2 equally often, the
constant gives zero, while a single observed choice
separating the cases gives 1/4. The example uses a
valid algebraic range; the sign is not presumed to
be an available observation. If a positive contribution
has tiny mass, (D2) **still charges its probability**;
there is no appeal to uniform sampling of useful words.

To compute both moments, for each x in A_i run the
record f_i(x) and the observation automaton with common
letter transitions. At an end state y in C_j add
C_(x,g_j(y)) and 1/N respectively to the two totals,
weighted by that state's mass and binned by o. This
is two synchronized executions even in the term with
z_o squared: the two z's use the *same* observation.
No independent copy of the path is introduced. Take
R_ij=max_O R_ij(O) and store a maximizing choice and
its table of z values. On a given pair of actual
trees the expected lower price sums to exactly
sum_(i in F,j in G) R_ij. Correlations of different
observations on the same J cause no cross terms.

## 3. Dense interactions without simultaneous assignments

Write R(F,G) for that last sum and OPT for the maximum
over both trees. For every attainable first leaf i,
optimize the entire other tree on rewards R_ij.
This is the additive column of leaf values in the
matching DP, with no first tree supplied. Complete any
first tree containing i; one can use the same DP with
reward one at i and zero elsewhere to test attainability
and produce the completion. Having fixed G one can
improve F by reoptimizing **all** its leaves on
sum_(j in G) R_ij. Do the transpose search too, keeping
the best pair.

If F*,G* optimize jointly, some i in F* contributes
at least OPT/|F*| against G*. Optimizing its opposite
tree attains at least that amount, and **nonnegativity**
keeps it intact under arbitrary completion. Therefore
the output pair has

    R(F,G) >= OPT / min(|F*|,|G*|) >= OPT/H.                   (D3)

If one of the two optimizing trees is a single leaf
there is no loss. The proof would not work with
possibly negative additive interaction prices. The
factor is in energy, i.e. a square-root factor in the
attainable normalized gain.

There is a useful stronger bound when a portfolio is
available. For any public polynomial list of full
first trees with probabilities pi, let p_i be their
leaf inclusion probabilities. Optimize the second
tree against sum_i p_i R_ij. Then optimize the first
against this actual second tree. The resulting value
is at least

    max_G sum_(j in G) sum_i p_i R_ij.                         (D4)

This follows by averaging before the last maximization.
For example, if in F* every leaf is present with
probability >=p, the guarantee is >=p OPT. No single
portfolio member has to agree with most decisions
of F*. One can price a portfolio by the exact tree
algorithm: assign nonnegative weights on all
attainable leaves, normalize and find a tree of
largest covered weight. If its weight is below a
requested p, those weights rule out a distribution
with all marginals >=p. Otherwise update leaf gains
1[i present]-p by pooled search Section 3 and repeat
to within any inverse-polynomial tolerance. The
empirical portfolio then attains all those marginals
up to tolerance. Also try this on public subsets of
leaves; the omitted contributions in (D4) still
have nonnegative sign.

## 4. A single physical middle and a failure check

Keep the chosen F,G and the chosen observations fixed.
At each next letter of J maximize the conditional
expectation of

    sum_(i in F,j in G) [2 z_(O) c_ij(J) - z_(O)^2 d_ij(J)],   (D5)

using each pair's own z and O. Recompute the same
two-execution moments with the current prefix fixed.
The previous expectation is the average, so this
produces **one actual word J**, with (D1) at least
R(F,G). It is incorrect to compose the separately
best middle for each pair. The auxiliary functions
z are now discarded. Use the actual intersection
prices, masses and the grid fit of pooled search
Section 4 on the returned word. No diagonal filter,
path label or lookup table of the conditional
expectations is printed.

Apply in each positive round, including to a pilot
with every true-description slot and all literal
choices supported. One may optimize fresh trees
and observations after a prefix choice as long as
the old continuation bound is still an option.
Finite polynomial menus and public caps suffice.
If the gain check fails, the recorded per-pair
moments and the two matching computations imply

    OPT < H tau,        every tried (D4) < tau.                (D6)

This is a simultaneous bound on all tree pairs for
the chosen menu, not a numerical estimate on random
tree samples. If the middle is fixed, even the
constant observation gives the exact (D1) reward
per interaction, so in that case (D6) bounds the
actual joint energy. For a random middle it bounds
the fitted objectives only.

## 5. Selecting an exceptional class first

The observation inside (D2) changes the *cell rate*.
There is a different use of observations: select a
**common class of middle paths** before choosing the
trees. In this application no probability factor for
that class is necessary.

Fix a public polynomial-state observer A with polynomial
output range. For every attainable output k repeat
Sections 2-4 with the law conditioned on A=k, trying
the best actual response. Implement this by a backward
sum on the product graph of pilot and observer, not by
rejection. Give each node z the probability p_z of
ending in the selected class, computed by the literal
terminal test and the weighted sum of successor values.
Where p_z>0 replace each transition probability p to
z' by p p_(z')/p_z; remove zero-probability branches.
The product telescopes and gives precisely the conditional
law. Skip an output if the starting p_z is zero. The
acyclic rational sum has polynomial bit size by using
the product of all edge denominators. In particular
the reciprocal of p_start need not be polynomial for
this to work. All subsequent moments still use two
executions on this enlarged graph. Alternatively
compute each joint numerator directly with the
additional observer. This is purely a path search on
the endpoint, not conditioning any comparison premise.

One can refit the entire policy separately in every
class: thus (D6) holds also for the **maximum conditional
OPT** over all such tried classes if the round fails.
Conditioning each pair on a *different* class while
retaining this assertion would be wrong. The separate
O's of (D2) are still allowed inside a common class.

A concrete all-slot menu: at a public cut take A to
be the ordered pair of states of two specified distinct
records, and try every record pair and cut, also trying
final pairs, or keep those two trajectories to the end
and additionally prescribe agreement for both. Each
observer and its output set have polynomial size even
when the temporal span is the entire source bound.
The observers need not be subwords to be printed.
In particular one can fit both sides after imposing
rare agreements without being supplied any intermediate
state. The menus may also include all specifications
of O(n/log(n+2)) individual letters. For any one
observer use the entire class, not an expectation over
k. At a fixed arbitrary realization its actual k is
among the trials, but this does not imply its class has
high conditional energy.

For a precise sufficient case suppose in some class
there are trees F,G such that for each selected leaf
pair an allowed observation separates the values of
c_+/d on all positive-mass paths there. Then a conditional
mean of (D1) >=H tau in this class suffices for the
round by equality in (D2) and (D3), regardless of the
class probability. More generally the deficit between
the mean of (D1) and the fitted value for those trees
is exactly a sum of the following conditional expectations
at the fitted z, over positive-mass cells:

    d (z-c_+/d)^2 + 2 z (-c)_+ .

This follows by expanding the square; the second term
cannot be discarded at negative prices. Thus it
suffices that the conditional mean exceed H tau by
this total deficit. The criterion tolerates different
quality of fit on different interactions.

**Scope.** This allows an unrestricted pattern of
contacts between the two programmed sides and uses
full-depth paths between them. The witness for an
arbitrary short endpoint still yields E=mu^2 with
identity sides and a single cell, where mu is the
true-question mass. This is larger even than H tau
eventually, but for a pilot covering that word it
does not give a lower bound of this size on (D2).
The remaining discovery problem is to exploit more
than support of the middle, or furnish a public
middle with sufficiently good surrounding trees.
Neither (D3) nor the conditional observation fit
proves this for every promised P.
