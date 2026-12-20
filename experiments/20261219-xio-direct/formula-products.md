# Q130. Almost linear reversible printing of a Boolean formula

20 December 2026. **Internal constructive lemma.** [Q129](
path-products.md) Sections 2 and 4, [formula motivating this
question](binary-route/all-sweeps.md). No restricted formula
depth and no clean temporary bits. This is a compilation result
for given formulas, not a way to find the formulas.

## 1. Statement

Fix rational eta>0. A Boolean formula with S nodes, constants,
input literals, arbitrary binary Boolean gates, NOT, and ternary
multiplexers (one copy each of selector and two arms) can be
printed with O_eta(S^(1+eta)) letters. A letter adds one bank
bit into a distinct bank bit, unconditionally or on one external
input bit. For designated different p,q the product is

    p += q times (formula value),

with every other bit fixed on every starting bank value. The
number of bank bits is a **constant depending on eta**, not S.
Generation takes polynomial time in the formula representation
for fixed eta. In the slot implementation of Q129 Section 4 this
gives literal price poly(n) S^(1+eta), also after affine
substitutions of the external inputs. It uses no additional
wires once the local slot register is sufficiently large.

More generally, use an acyclic directed multigraph with edges
weighted by constants or raw input bits. Seek the parity of
the weighted paths between two distinct terminals, as in Q129.
Suppose given a tree of S bags, each containing at most w
vertices. Each vertex occurs in a nonempty connected subtree,
and each edge is assigned to one bag containing both ends.
Assume bounded w and bounded number of assigned edges per bag.
The same price applies with constants also depending on those
bounds. Isolated vertices without an assigned incidence cause
no difficulty. Bag-tree degree need not be bounded.

## 2. Formula to graph

Give each formula node two fresh terminals, with its graph
between them. Keep graphs of children disjoint and connect by
unit edges. A leaf has a single edge. Addition is parallel
composition and multiplication is series composition over F2.
Complement is addition of one. A binary operation with
polynomial a+bX+cY+dXY is affine when d=0; otherwise it is

    (X+c)(Y+b)+a+bc.

Thus each child graph occurs at most once. Unit edges parallel
to a child can add its constant term without new terminals.
Unused child graphs can be left disconnected.

For a multiplexer with selector s and arms A,B, feed the
source into the selector, its terminal into both arm starts,
and the source directly into the start of B as well. Join
the arm ends to the sink. Its path sum is s A+(1+s) B.
The selector graph occurs **once**. This use of distributivity
is distinct from substituting a complete program twice.

Use the formula tree itself with one bag per node containing
the two terminals of that node and both terminals of each
child. This has w<=8 and a bounded number of local connector
edges per bag, assigned where added. A terminal occurs only at
its node and possibly its parent, verifying connectedness.

## 3. Separating a tree into many small pieces

Choose a large constant k>=2. For a current connected tree of
t>k bags, mark bags bottom up whenever their residual subtree
size exceeds t/k. Pass zero to the parent after marking, and
otherwise pass the residual size including the node. Fewer
than k bags are marked, since the charged bag sets are
disjoint and each has size >t/k. Every component left after
their removal has size <=t/k.

Also mark every branching point (degree >=3) of the smallest
subtree connecting the marks, retaining all original marks.
This less than doubles the bound k up to rounding, by the
degree sum of a tree. Call the resulting set R; |R|<=2k.
Every remaining component touches at most two removed bags.
Indeed, three distinct adjacent removed bags would have
their three-way junction inside the component, a branching
point of that same connecting subtree. With one initial mark
there are no additional marks and the property holds directly.

## 4. Compressing paths without multiplying boundaries

Let B be all vertices of bags in R plus the two requested
terminals. Make a smaller graph on B. Keep all edges assigned
to removed bags. For each remaining component C, consider
every ordered pair of distinct B vertices occurring in its
bags. There are at most

    a(a-1) pairs per component,     a=2w+2,

since each vertex also appearing in a removed bag occurs in
a neighboring removed bag by connected support, with up to
two extra query terminals. Use one edge for each such pair
in strict topological order, with weight equal to the sum
of nonempty paths in that component between the pair having
no internal vertex in B. Keep parallel edges distinct. For
this child request retain only edges assigned to the component
and delete edges incident to boundary vertices other than the
two specified endpoints. The endpoints cannot recur internally
in an acyclic graph. The component's restricted tree is itself
a valid bag representation: intersections of connected subtrees
of a tree are connected when nonempty.

Every source-to-sink path splits uniquely at consecutive visits
to B. Each segment is a single removed-bag edge, or uses edges
assigned entirely to one remaining component: two consecutive
edges sharing a vertex outside B cannot cross components by
connectedness. Conversely the segments of any compressed path
concatenate to a path, with no possible repetitions by the
original topological order. Distributing products over sums
therefore gives exactly the desired path sum. In particular,
a path is not counted twice merely because an endpoint occurs
in more than one component.

## 5. Printed price

Use Q129 Section 2 on the compressed graph. It needs <=2kw+4
bank bits, sufficient also for trees of <=k bags handled
directly. A child edge is implemented by the same construction
with the same bank, renaming the two designated coordinates.
All other bits are restored at its boundary. The graph may
have many parallel edges, but the cost contribution of each
component uses at most 4a(a-1) recursive calls. With T(t)>=1
an upper bound for t bags and t_i the component sizes, we can
use

    T(t) <= O(k+1) + A sum_i T(t_i),       A=4a(a-1).

The additive term covers the removed-bag edges and commutator
letters. Choose k with k^eta>2A. Since t_i<=t/k and
sum t_i<=t, we have

    A sum_i t_i^(1+eta) <= (A/k^eta) t^(1+eta).

Induction with a sufficiently large leading constant proves
Section 1. The underlying trees shrink by a constant factor;
constructing, restricting and traversing them separately for
each printed instance needs only polynomial time. This
argument does not rely on an additive price for unbalanced
Boolean conjunctions of expensive predicates.

**Consequence.** In any of the row applications requiring a
literal price below 2^((1-alpha)m), an ordinary formula price
poly(n) 2^((1-alpha-beta)m) with fixed beta>0 and m linear in
n suffices by choosing eta small enough. In particular the
earlier 1.9^m mux formula gives an actual strict saving, not
just the special case with few non-raw selectors. Q129 gives
a better bound in that particular triangular setting. General
circuits with shared intermediate values are not formulas;
one needs an affordable expansion or a separate construction
to use this result there.

## 6. Consequence for the unrestricted question

Use [Q121 Section 1](universal-graph.md) with its exact parameters
and joint comparison requirement. Keep alpha fixed in (0,1/8],
k=floor(n/3), H=2^k, and *do not change the question law*.
A new sufficient task is to output an ordinary formula from
Section 1 of size <=H^(1-alpha-beta) or blank, for fixed
0<beta<1-alpha, in bounded poly(N,s) work. Allow a supplied
bounded-bag representation as well. Require Q121's expected
absolute signed correlation at least (n+1)^(-c) over the
questions and coins, measured on the uniform row index. Require
the same negligible-in-N comparison of the public question and
the **entire formula or representation**, including failures,
given both equivalent inputs even at unequal lengths and against
all nonuniform poly(N) tests. Table-only construction is sufficient
for this latter requirement. No identification of the true row
rule, everywhere correctness, or shallow depth is required.

Choose eta so (1+eta)(1-alpha-beta)<1-alpha. After the affine
substitutions of Q121 the literal conditional price in Section
1 is <=2^floor((1-alpha)k) eventually, including rounding,
polynomial factors, localization on the actual pile, and all
repeated gates. Here the available pile index has linearly
many bits for fixed alpha; the program acts on those bits only,
leaving the external address unchanged. The bit question need
not use any of the unused suffix of Q121's predictor input.
Thus this is a direct conditional response in Q121 Section 4.
Compilation is deterministic postprocessing of the response
and question, so the joint comparison passes unchanged.
Q121 gives the full comparison B conclusion under the stated
algorithmic task, not under a new hardness assumption.

One other admissible response is a supplied forward triangular
calculation on the k row bits, with m steps of degree <=D and
one degree-D readout. By Q129 the required price holds whenever
m log2(c_D)<=(1-alpha-beta)k for a fixed 1+x_D<c_D<2. The same
joint comparison obligation applies to these **whole** rules.
In particular, for D=2, c_D=1.63 and alpha=1/16, even
m=floor(1.3k) fits for small fixed beta (e.g. 1/100). This is
a budget for the predictor, not for the input circuit. There
is no algorithm here that obtains such predictors for every
polynomial-size input. That remains the general gap.
