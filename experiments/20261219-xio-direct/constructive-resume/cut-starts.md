# Trajectory starts from local products, not a suffix refit

Role 2, direct drafts on 146675c. [Q189 check](refit-checkpoint.md),
[Q186](../uniform-word.md), [path panels](word-posterior.md),
[splicing](panel-splice.md), [contract](../plan.md).
**New unconditional search and extraction theorems. Not a
proof of utility on every source.** No assumption. All
criteria below can be evaluated from the input table alone.

N=2^n, 0<beta<=1/128 a fixed rational, r=floor(beta n),
d=floor(r/2^28), p=2^(-d), h=H=2^(3r), L=2^(floor(n/2)-5r).
Chronological letters from the g positive distinct-wire NCT
symbols (unordered controls) including one no-op. Print in
reverse order, dropping no-ops. For a Q186 shear P put

    c(z)=(-1)^last(z),    f(x)=c(P(x)),
    S(w)=E_x f(x) c(w(x)).

The main algorithm uses degree t>=2 fixed and rational linear
algebra of polynomial size in N. Fix all work caps as powers
of N independently of the input spelling. Keep the best
actual response, including the option to pass starts to
Q189 or [panel-vote](panel-vote.md). The goal is a single
literal response, not an algorithm for evaluating a table
on the printed wires.

## 1. One sign per site instead of one context per path

For a genuine path with prefix permutation X_i at time i let

    s_i(z)=f(X_i^(-1)(z)).
    s_0=f,     s_h=c,      s_{i+1}(a z)=s_i(z)                 (1)

for the actual next letter a. Each site is a physical input
pattern at the cut. In particular these are also **suffix**
signs read at fixed sites. There is no need to identify the
trajectory of an original address if we know the signs. This
is the inverse-occupancy idea from panel-splice, with products
at a cut retained instead of just means.

Here is a table-only way to get *necessary linear equations*
on these signs, without treating numerical near-agreement
of empirical estimates as exact. For T a set of <=t sites
let m_T(s)=product_(z in T) s(z), with m_empty=1. Use real
coordinates M_i(T), D_(i,a)(T) obeying

    M_0=m(f),   M_h=m(c),
    sum_a D_(i,a)(T)=M_i(T),
    sum_a D_(i,a)(a^(-1) T)=M_(i+1)(T).                         (2)

The last line transports the same letter on all sites;
the first sum doesn't move them. A true path is a solution:
M_i=m(s_i), D_(i,a)=[next letter=a] M_i. No nonnegativity
is required. Requiring signed solutions is a relaxation only.
If desired use the also necessary equations

    sum_{z in Omega} M_i(T symmetric-difference {z})=0

for |T|<t, Omega the N sites, and the same for each D,
by balance. All vector relations at a cut holding for every
genuine path, including a constant encoded by the empty
coordinate, also hold homogeneously on each letter branch
on that side of the transition.

One can add stronger panels. For example take every ordered
tuple of <=t distinct **original** inputs, and a unit flow
from it to its P-image with variables at every time for
the current tuple of distinct sites and the next letter.
Preserve flows under deletion and reordering of coordinates.
For fixed T in increasing order and fixed a, identify D(T)
with the sum over original tuples of the mass at exactly
that ordered T and letter a times the product of their f
signs. In a true path exactly one original tuple occupies
that ordered list, proving the equations. No factorial,
sampling normalization or conditioning on the letter.
Similarly one may use panels on several cut sites at
different times with a constant bound on the total number.
A true path supplies all of them at once. These additional
linear systems are optional.

Project solutions of (2) and the extra equations to the
linear span of the possible M_i. Equivalently homogenize the
two boundary values with a common scalar before projecting;
the unit-boundary solution exists, so the two spans agree.
Use Gaussian elimination. Take *all* annihilating rows as
zero polynomials on s_i, i.e. a basis of them. At each
cut one may multiply any such equation of degree <t by
a coordinate sign, using s(z)^2=1. Include the results
as equations too. One can take linear combinations before
this step to cancel degree-t terms. Impose all equations
on the corresponding incoming and outgoing D columns as
above. Iterate to no dimension change. This closure is
optional but gives more tests with the same variables.
For bounded bit complexity use the precision guard below.

There is a simpler strengthening **without any iterative
coefficient growth**. Include a polynomial list of panels
testing regular events A of the word, and copies of (2)
on the portions A and not A with common boundary weight
per portion, adding to the original (2). For example take
A fixing one time and letter, a tuple trajectory at one
cut, a specified block of letters or a sequence of checks
by a polynomial-state automaton. In each copy refine the
linear flows with automaton states and enforce acceptance
or rejection. For a trajectory test include that trajectory
as an extra state. This is just the deterministic product
automaton with branch flows split also by state. Each
copy initially has the prescribed initial state, and
terminal support on the prescribed side, with only the
**aggregate** terminal sign moments constrained to the
weighted boundary. All projections, including any shared
features in different panels, are ordinary linear equations
on polynomially many variables. Each true path still
supplies a solution. In particular alternatives with
inconsistent paths between panels need not be rounded to
a common law to use the next step.

**Bit convention.** The noniterated systems have small
integer entries; all exact elimination results have
polynomial bit lengths by minors. For optional iteration
use a fixed polynomial bit cap larger than the direct
system's bound. Accept a new row only if its primitive
integer form fits the cap; stop if no accepted row
changes the solution space or after a polynomial number
of passes. Work in a single ambient system, retaining
accepted bounded rows. Temporary elimination on bounded
rows still has polynomial bit complexity. None of the
guarantees below presupposes successful unbounded
closure or rounding a small nonzero eigenvalue to zero.

## 2. List a cut by multiplication, with room for defects

Restrict attention to any specified set B of sites at
cut i. Keep **all** implied equations on monomials with
support inside B, by projection, not by just dropping
rows touching outside sites. Call the resulting subspace
of possible moment columns V. Set

    R_j=dimension of its projection to degrees <=j.

Our test is on V actually computed, not on the moments of
a chosen genuine word, whose individual rank would be
irrelevant. We seek a list containing every restriction
of a genuine s_i. Extra sign tables in the list are fine.

First suppose R_t=R_(t-1). Every degree-t monomial on a
candidate then equals a computed linear combination of
lower coordinates. On the vector y of all degrees <=t-1,
multiplication by each sign z in B is a known linear map
A_z: in the row T use T symmetric-difference {z}, replacing
degree t by that linear combination. Hence

    y_empty=1,                  A_z y = s_i(z) y.               (3)

Start with the projected subspace for y. For z in a fixed
order split every current subspace by intersection with
the +1 and -1 kernels in (3). Drop zero subspaces or
ones on which y_empty vanishes. The two retained children
are disjoint except for zero and have sum of dimensions
at most the parent's. Thus at every stage there are at
most R_(t-1) live strings. At the end take the surviving
sign tables, checking their actual monomials against V.
No simultaneous diagonalization theorem, commutation on
spurious vectors, positivity of the original moments,
or representing measure is used. At every step a genuine
sign table follows its own nonzero vector. Intersections
can be computed afresh by stacking the original equations
for the chosen signs to avoid coefficient iteration.

If R_t>R_(t-1), choose pivot monomials of degree t extending
the lower coordinates, so b=R_t-R_(t-1) of them suffice.
Suppose a set J of <=C log2 N sites meets all these
pivots, for fixed C. Enumerate the 2^|J| signs on J.
In each case every pivot reduces to a signed lower
monomial on the remaining sites, and thus **all** degree-t
monomials reduce. Apply (3) there with the substituted
equations and check each answer in the original V.
The same proof bounds list size by 2^|J| R_(t-1).
This includes b<=C log2 N by taking one site per pivot,
but even b polynomial is admissible. A cover can be found
within the budget if one exists: pick an uncovered pivot,
branch on its <=t sites, and stop at the size cap. Time
t^(C log2 N) times a polynomial suffices.

These tests allow interior rank as high as a polynomial
in N. They ask whether **multiplication** on possible
features is determined, not whether the cut has a most
likely sign vector, much less whether a single panel has
a heavy atom on an entire word.

## 3. Another list test allowing many top-degree pivots

Give the sites in B any fixed order. Order subsets (also
those larger than t in the proof) as binary numbers, last
site most significant. In increasing order on subsets of
size <=t retain an evaluation coordinate on V if linearly
independent of the preceding coordinates. Call all other
sets forbidden. Each forbidden monomial is a known linear
combination of **earlier** monomials, hence on any initial
site segment containing its support the identity can already
be checked using only that segment. This is a different
order from extending all lower degrees first.

Let A be the family of subsets of B, of arbitrary size,
that contain no forbidden subset. If |A|<=N^C then the
entire list can be produced in bounded poly(N) time.
In fact the number of viable strings on any initial
segment, checking just forbidden-monomial equations
internal to it, is at most |A|.

To prove this fix that segment. On the surviving strings
any monomial on S containing a forbidden T reduces to
earlier monomials. Multiply the identity for T by the
monomial on D=S minus T. A replacement T' earlier than T
gives T' symmetric-difference D earlier than S: their
highest differing bit is in T, not in D. By induction
all monomials on the segment therefore lie in the span
of those indexed by A on that segment. But all monomials
span every function on the surviving sign strings:
products of (1+sigma_z s(z))/2 isolate each string.
This proves the bound, without computing the reductions
at high degrees. Just grow the strings one site at a time
and test the original short identities. Stop at a work
cap, and check V on every complete survivor. One can
also enumerate A itself with this cap by extending
subsets in increasing site order and pruning as soon as
a forbidden subset appears. The family is downward closed.

For t=2 after removing forbidden singleton sites, this
family consists of all cliques of the graph of retained
pairs. For example even a complete bipartite graph on
two large parts permits only the empty set, individual
vertices and cross pairs. Thus a quadratic number of
independent pair coordinates alone need not cause an
exponential search. The actual string cap can succeed
even when this upper bound does not. One can try several
site orders by the same public rule.

## 4. Joining starts across time

Fix ell>=1 with g^ell<=N^C, for instance the largest
such integer. Include the two exact singleton lists at
0 and h. First try Sections 2-3 with B=Omega at every
cut. Where a search exceeds its cap, use no list from
that search. At any pair of listed cuts a distance
<=ell apart, enumerate all literal intervening words v.
Join two listed sign tables sigma,tau by v when

    tau(v z)=sigma(z)                    for all z.

A directed path from f to c immediately prints a word
with S=1 by composition. Conversely, if listed full cuts
including the endpoints have consecutive gaps <=ell,
a path is **guaranteed** by (1). The sign tables can
come from different moment tests and unrelated panels.
A path found using extra tables is just as good. There
is no requirement that states at all times be captured
by one memory or that the word agree on other output
bits. One can include arbitrary additional segment words
from the actual failed panels, even for long intervals;
check the same relation. It is correctness of the sign
transport, not which panel supplied a word, that matters.

This is also an explicit nonuniform start: choose a path
in the graph to the terminal node using completions counted
by backward recursion, for instance uniformly on complete
graph paths. Counts have polynomial bit sizes since path
length and log graph size are polynomial. The vertex
and position in a chosen segment give polynomial memory,
and all words in this start score one. Choosing one by
fixed ties is enough. Thus even a completely diffuse
alphabet marginal at every time is admissible. It is
not necessary to refit this law. More generally one may
join by minimizing the fraction of disagreeing sites in
each comparison, summed along a shortest path. If its
value is b, then S>=1-2b by bijectivity and the union
bound. This version still supplies starts when no exact
join is found. Direct score evaluation is always legal.

### Conditional interval recursion

An additional deterministic search can span gaps much
longer than ell. For any proposed endpoints sigma,tau
of an interval, rerun (2) on **just that interval** with
the two proposed sign boundaries. Omit original-address
conditions not forced by these boundaries. Every actual
connecting word supplies a solution, even if it is not
part of a full genuine spelling. If inconsistent skip the
pair. Use the same full-cut lists and graph there; insert
any literal bridge found into the outer graph. This is
polynomial for a fixed number of nested passes. It already
permits the following condition: at a first collection of
cut times including 0,h there are polynomial lists covering
one true trajectory; between consecutive times a collection
of dense cuts with gaps <=ell passes the list tests **after
fixing just that pair of true boundary signs**. No common
choice of pivots or sign tests across those intervals is
needed. The search tries all pairs and does not have to
know which boundary signs are true.

### Full-depth search: pay along a chain, not across the word

One can remove the fixed nesting limit with a different
accounting. In a call on an interval I and two **fixed**
boundary sign tables, form a polynomial list of proposals
(i,sigma) for an interior cut and its signs. Recompute
the systems and list searches conditional on those two
boundaries. Retain all lists that fit, and optionally
add candidates found by any forward heuristic, including
transport of either boundary through a prefix or suffix
of an actual path of a panel. Assign nonnegative rational
weights q_I(i,sigma) of sum <=1. They may depend on the
given boundaries, depth, and the full history of the call.
Use fixed polynomial-bit precision per call (uniform
weights on an explicit list are fine).

Start the root at weight one. For each proposal multiply
the incoming weight by its q. If the result is below
N^(-A) for a fixed positive integer A, skip this proposal.
Otherwise **give that weight to each of the two subcalls**,
one from the left boundary to sigma and one from sigma
to the right boundary. At lengths <=ell enumerate exactly.
Return the concatenation for any proposal with two
successful subcalls. One may also accept a direct bridge
at any earlier point. Every success is exact by (1).

At a given recursion depth the sum of incoming weights
times interval lengths is <=h. Indeed for any proposal
the two lengths add to the parent length, even for
unbalanced splits. As every nonempty visited interval has
weight >=N^(-A), at most h N^A calls are made per depth
and at most h levels are needed. Products have polynomial
bit lengths over those levels. These are counts even
without merging identical subproblems. Thus full recursion
and per-call polynomial work are permitted.

In particular, suppose just **one** genuine sign trajectory
has a binary decomposition into intervals of leaf length
<=ell such that along every root-to-leaf chain

    sum_internal log2(1/q_I(i,s_i)) <= A n.                     (C)

Then the search succeeds, regardless of what happens on
false guesses. Every required child on that decomposition
is visited unless a different success is already available.
Use induction from the leaves; in particular a successful
left bridge need not be the genuine one for the independent
right bridge to work. A lower bound on the probability
of the **entire** hidden tree under independent guesses
would be unnecessarily strong. For example take a fixed
midpoint and at most b choices there on each true subcall
with b constant. Uniform weights suffice with fixed A
since a chain has at most ceil(log2 h) levels even though
there may be order h ambiguous nodes. Singleton choices
at other nodes cost nothing. Neither full-length lists
at a dense set of cuts nor control of list sizes on all
of the wrong subcalls is required.

For a concrete biased choice independent of any true
spelling, choose the midpoint alone and include the
initial uniform list weighting as one option. As another,
give each candidate its left and right mean squared sign
agreements under two prescribed panel path generators on
the respective subintervals. That is, for a left word v
use the square of the mean of sigma(v z) times the left
boundary at z, and analogously on the right. Compute
each by the two-site contraction and weight by the
product of the two scores, normalized over the list
when nonzero. Use a fixed rational mixture with uniform
weights, or try these two rules in separate searches.
Recompute from bounded-bit generators at each call,
not by repeated normalization of previously multiplied
chain probabilities. This gives a concrete test of (C)
in a proof even if separate one-site panels at the root
have completely mixed marginals. I do not have a general
lower bound on the mass this rule assigns the useful
signs.

Each successful recursion also defines a nonuniform
start with hidden choices. Keep all successful proposals
and draw among them proportionally to their weights,
drawing the two children independently given the
choice. Use fixed successful words at leaves. Even the
whole family has a polynomial positive path generator:
for each actual call in the unmerged recursion tree
place a fork before its alternatives and a join after
them, concatenating the two disjoint child graphs of
a successful alternative. Forget the fork choices at
the join. All care about multiplying widths disappears
because the construction budget counted **calls**, not
just distinct candidate boundaries. All words in this
generator meet the requested sign endpoints. To print,
choose a single successful alternative at each fork by
fixed ties.

## 5. Masked cuts and positive coverage

Full lists are not necessary. At any cut use a public
polynomial menu of masks B, keeping sign assignments only
on B. Use masks with poly(n)-size Boolean membership
formulas, for example affine subcubes or unions of
polynomially many of them. The signs **on** B need not
have small formulas. Make nodes (i,B,sigma). Include full
endpoints f,c. Join by an actual segment v if

    z in B and v z in B'   implies   tau(v z)=sigma(z).          (4)

An edge can be legal even with no overlap. For a graph path
w let A_w be the set of starts whose images at **all chosen
cuts** belong to the respective masks. It is defined by the
word and masks alone. Every x in A_w has c(w(x))=f(x)
by (4). Not a single predicted sign stored at a node needs
to be evaluated on the printed wires.

One computable lower bound is

    |A_w|/N >= 1 - sum_edges |v(B) minus B'|/N.                  (5)

Charge only the first exit, using injectivity. Thus one
can optimize this bound by shortest paths. If an unknown
genuine trajectory has listable restrictions at a sequence
of masks with gaps <=ell and total exit charge <=1-4p,
the search obtains a certificate for at least 4p mass.
The same sites can be left unspecified for a long time
without repeated loss if the masks move with the chosen
segments. The graph path need not be genuine off A_w,
so it is important to charge a physical screen, below.

Here is a stronger construction using a **nonuniform start**
on the graph, with no union bound over time. Take positive
rational weights on the edges, drawing a complete path
with probability proportional to the product. Dead ends
have mass zero. For example take uniform complete paths,
prefer small exit charges using powers of two with
polynomial exponents, or use one fixed path from (5).
Only the last option supplies (5)'s best-path guarantee;
one can try all of them. Let

    a(u)=Pr_(w,t0)[(u,t0) in A_w],   t0 uniform on r bits,
    K=2^(floor(n/2)-13r).

Compute these probabilities by tracking one site through
the weighted DAG, killing it at the first missed mask;
divide by unrestricted path mass. This is an ordinary
positive recursion on polynomially many states. It also
handles a specified pinned t0 or fixed prefix of edge
choices. Polynomially many rational weights with polynomial
bit lengths suffice; clear all edge denominators once
since the graph is acyclic.

**Extraction guarantee.** There is a deterministic literal
Q186 word of length <=L and signed score at least

    E_u [1-(1-a(u))^K].                                         (6)

For instance on a fraction >=8p of u it suffices to have
a(u)>=1/K. Thus many small verified regions can replace
one nearly complete join; nothing has to be represented by
a correct path on the remaining rows. The number in (6)
is computable, not a condition on an inaccessible posterior.

Write f(u,t)=(-1)^(t_last+f0(u)). At pinned t0 on a covered
u one has the actual answer

    f0(u)=t0_last XOR w(u,t0)_last.

Use the first covering path and pin among K choices, with
a constant on uncovered rows. For independent choices the
expected covered fraction is (6). Derandomize: with k draws
remaining, maximize by successive conditioning the sum
of (1-a(u))^(k-1) over still-uncovered u covered by the
current choice. Indeed relative to the remaining k-1
random draws that is exactly the additional expected
coverage. Each conditional mean uses the single-site
recursion, choosing first the pin and then each edge
without lowering the mean. Updating the uncovered rows
and repeating yields the bound. Exponents <=K still
have polynomial bit length in these rational operations.
Use the better constant on any final uncovered rows,
so their signed contribution is nonnegative. Every
decision uses the common table and fixed tie rules.

**Price including screening.** Regard the bits of every
prefix w_[0,i)(u,t0) at its pinned input as external
formula variables. For each of the K chosen paths, AND
the mask tests at its <=h+1 cuts. Use this once as
multiplexer selector, the corrected final bit as true
arm, and the next choice as false arm, ending with the
selected constant. The whole formula has size
S<=poly(n) K(h+1); it is not an unrolled decision tree
with two copies of the continuation. Apply [Q130 Section 1](
../formula-products.md) with eta=beta/2, using its fixed
number of bank bits among the r t wires and target t_last.
Each external conditional addition, repeated across unused
bank settings in the entire r-bit register, is even for
r>=3 and takes O(2^r) conditional triples. By [Q134](
../component-probes.md) a triple on such a prefix bit
at the pinned input costs (h+1) 2^o(n), independent of
the **live** t. Constant bank letters are ordinary CNOTs.
Run the bank program twice with its distinct source wire
complemented between runs and restored afterwards, adding
the formula to t_last on every input. Both passes and
all other costs are bounded by

    O_beta(S^(1+beta/2)) 2^r (h+1) 2^o(n).

Its base-two log is at most

    (1+beta/2)(floor(n/2)-10r) + 4r + o(n)
      < floor(n/2)-5r

eventually. Thus the final response attains (6) on
uniform **n-bit** inputs with no initialized register.
This uses Q130 and Q134 as internal constructive printing
lemmas, not an assumption on any score or search. The
full-cut result in Section 4 needs neither lemma.

### Combining the two savings

The full-depth construction of Section 4 also works with
masked boundaries. Supply a mask and its sign assignment
at each end of a call. In its copy of (2) impose the
empty moment one at both ends, and the known products
on subsets of the respective masks. Keep **all other
moments as variables**. For instance one may also impose
M(T symmetric-difference {z})=sigma(z) M(T) for known
boundary sites z and |T|<t at that boundary. Assigning
arbitrary signs to the unknown boundary sites instead
would lose the true-path guarantee.

Use proposals (i,B,sigma) and the very same weight budget.
At leaves keep all literal bridges satisfying (4), scoring
them by the exit charge in (5). For each internal proposal
add the two children's minimum charges; minimize over
proposals. Infeasibility has infinite charge. At a join
the mask and its assignment are identical on the two
sides. Thus even if no global sign completion is known
for the chosen child paths, their concatenation is correct
on all surviving trajectories, and its charge is additive.
In particular (C) for one true tree of **restrictions**
plus total leaf exit charge <=1-4p suffices. Apply (6) on
the minimum-charge path, since E_u a(u)>=4p there. Or keep
the whole successful fork graph with leaf weights of one's
choice for (6), without requiring small exit charge.
The single-site coverage recursion then uses that graph
as constructed; merging equal masks across unrelated
calls is unnecessary. The same price holds because any
one path still has at most h nonempty segments.

## 6. Choosing a more restrictive search language

An important distinction is between equations on **all**
padded spellings and equations needed to retain just one.
The former can waste a great deal of space on intermediate
changes unconstrained by the final sign. The following
implementation of the latter is unconditional.

First try every physical length l=0,...,h without no-op.
At each length keep only words each of whose consecutive
windows of length <=ell is the least word for its *whole
permutation* in length then lexicographic order. Precompute
this property by evaluating all such windows, using only
poly(N) words. A suffix of length <=ell suffices to check
it incrementally. Refine (2) by the state of this automaton
as in Section 1. Choose one shortest, then lexicographically
first, real word sending f to c, just for the proof.
Replacing a window with a better equal permutation would
contradict that choice. Thus the appropriate search still
contains at least one path. For this choice omit full P
endpoint conditions, or instead use the shortest then
lexicographically first word for P and keep them. The
two tries may be run separately.

Here is a further restriction **depending on the actual
sign field at each window, without having that field**.
Use the first version, i.e. minimal among words sending
f to c. At a cut i with following window v and any better
word v' for that length bound, one must have

    sum_z (1 - s_i(v^(-1) z) s_i((v')^(-1) z)) >= 2.             (7)

Otherwise v' transports the exact current signs to the
same next signs, contradicting minimality. The bound
counts a differing site with weight two; there is no
requirement that the full permutations agree. This
uses only **degree two** on the window-conditioned
panel for [the window equals v]. To exploit the underlying
disjunction with linear *equalities* and possibly signed
weights, proceed as follows:

* For each fixed (i,v,v') add a separate copy of the
  linear panel system split into the complementary
  event and N branches for the event with possible first
  disagreement z. Sum their moments and flows back to
  the common system. It suffices to split only the
  relevant time layers if desired.
* On branch z impose at i the corresponding linear
  sign equalities s_i(v^(-1)y)=s_i((v')^(-1)y) for y
  before z and their negatives at z (opposite signs).
  Impose also each equality multiplied by any monomial
  of degree <=t-1, reducing squares. These are homogeneous
  on the branch moments. For the event use a window
  automaton, with the appropriate acceptance or rejection.
  A genuine minimal path assigns unit mass to the unique
  correct branch, all others zero.

No assertion that a signed decomposition satisfies the
inequality after adding branches is needed. This is a
linear relaxation of a **disjunction**, not a claim that
signed mass can be compared to 2. Every extra system
has polynomial size, and there are polynomially many
windows and alternatives. Both stronger restrictions
may be used before the list tests. Neither restriction
is needed for the emitted graph path; its validity
follows separately by the score calculation.

## 7. Limits and checks

* At a zero-length match the two tables must coincide.
  Use the empty word then. If the true length is <=ell,
  the two boundary lists alone suffice by enumeration.
  The identity and a one-letter flip give these cases.
  At very small n the asymptotic bank construction may
  be unavailable; this is a Q186 asymptotic utility
  search, not a change to the finite fallback of Q185.
* A list of one empty restriction (B empty) never by
  itself earns coverage. In (5) the first full-to-empty
  transition pays one. In (6) any such path is killed.
  If B is always full and edges are exact, a(u)=1.
* The individual field of any one proof path would give
  rank one. The **span** V can include many such fields
  and still more signed columns. Neither the existence
  of a perfect path nor a small-support representation
  of an unrelated posterior bounds the list sizes. The
  same issue applies to the window restrictions: keeping
  a single minimal word in the proof is not an efficient
  rule for singling it out in the relaxed search.

The time, including graphs, powers and tables, is bounded
poly(N) at fixed t, C, menu and precision bounds. All
tie-breaking, searches, paths, masks and printed gates
are functions of the table and public parameters. Equivalent
inputs, even at different lengths, therefore give identical
responses. A score >=4p on at least half the actual Q186
queries for each source and orientation would suffice by
Q186 for the full comparison B contract (including its
whole-word and all-tapes provisions). I have not proved
that frequency. The first open step here is to produce
enough **listable restrictions along one coherent path**
(e.g. at chain price (C) with small exit charge) or
enough total masked coverage (6), without being given
a spelling. In particular high-dimensional interior
systems with no dense chain of small lists are not
handled by a general theorem. This is a positive search
with verified outputs, not an unrestricted solution or
a new comparison premise.
