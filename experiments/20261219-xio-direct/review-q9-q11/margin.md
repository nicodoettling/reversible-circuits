# Composing whole permutations over incomplete index pairs

20 December 2026. **Keep, unconditional restricted theorem and general
handoff.** [Audit of Q51-Q52](margin-checkpoint.md). [December B](../plan.md),
positive NOT/CNOT/Toffoli on n wires, product rightmost first,
N=2^n, any fixed polynomial source bound s(n). This is a deterministic
table construction. No cryptographic input or test. I do not have a
proof that all short endpoints meet the path bound below.

The change from [Q52](../tuple-margin.md) is to put two public
indices on a **whole change of coordinates**, rather than on a bit
of the final function. In particular a pair can select two arbitrary
permutations of a linear-size bank; the answer is their ordered
composition. No small real margin for bits of that composition is
necessary. The order of updates, maps selected from the public bank,
and intermediate charts can vary. Their control prices **add** even
on long sequences. A deterministic walk construction makes the
two-index rule work also with errors on individual points, not only
with wholly correct permutations on every represented pair.

## 1. Statement

Fix rational 0<delta<1/8. Put g=floor(delta n), E=N/2^g, and
H=2^floor(g/8). Work at sufficiently large n. From the endpoint
table P alone and public parameters generate in poly(N,s) work a
dictionary of poly(N,s) charts A: x -> n bits, including id and P.
Each chart is just an array on the N original input records; its bits
need no short implementation. Keep only charts missing <=E different
outputs. For example take every n-subset of a list of C n known
signals in fixed order, for any constant C, including input and
output coordinates. More lists and individual charts are allowed.

For each trial ordered pair A,B of charts, choose m common coordinates
as context, with k=n-m>=1 symbol wires. After wire reordering write

    A(x)=(c(x),u(x)),             B(x)=(c(x),v(x)).

It suffices that the two context maps are equal on the table.
Try subsets in a public common list order or any poly(N,s) bank of
alignments; optionally allow specified affine changes before and after.
Write M=2^m, Q=2^k. Require m>=g. The following two criteria are
alternatives.

**Product rule.** Allow poly(N,s) public pairs of index maps a,b
of the m context bits. Every index bit has a given whole-product
five-state program of length poly(n). For each pair require total
range size D<=M/2^g, with the two sets treated as disjoint. It
suffices that for some pair and some permutation tables U,V on the
Q symbols,

    v(x) = V_(b(c(x))) U_(a(c(x))) u(x)                           (1)

on all but <=E records. This is application of permutations, not
matrix multiplication over a field. In (1) U and V need not be
given. No bounds on distinct compositions, cycle lengths, or the
complexity of either action within a symbol are required. Repeated
indices, absent pairs, and noncommutation are allowed.

**Margin rule.** Alternatively form the canonical switch tables of
Section 3 directly for this change. For each switch position separately
use Q52 (52.3) on the M contexts with D as above and inverse-poly(n)
tau. The bank may differ for every switch. Here M>=2^g so a bank
of poly(N,s) is polynomial in M. This rule charges for the switches
of a layer, not a program for evaluating a chain of layers.

**Conclusion.** If the table dictionary admits a path of <=H steps
from id to P using these criteria, the compiler prints the identical
complete word on all spellings, of public eventual length
2^floor((1-delta/4)n), exact on every tape, with no extra wire.
Time and space are bounded poly(N,s). Thus comparison has gap zero
on this class, including both spellings and any number of fresh
words. The usual finite conventions and verified fallback outside
the class are as in [Q32](../fixed-subcubes.md). The path and
product description in (1) are sufficient conditions, not advice
needed for the compiler.

## 2. A robust two-index calculation

For one alignment assign a permutation S_c on each context by a
table scan. Greedily take a maximal matching of distinct symbol
pairs u -> v actually occurring at c, in public order, then complete
the unmatched symbols in order. With exact charts this just takes
the actual change. If (1) holds, let S*_c denote the right side's
permutation. Write d_H for number of points of disagreement. Then

    sum_c d_H(S_c,S*_c) <= 4E.                                    (2)

Indeed there are <=E absent input slots and <=E further slots with
no correct record. At most E wrong matching edges were selected;
each blocks at most two correct edges. Every unblocked present
correct edge was selected by maximality. This count works for
arbitrarily concentrated record errors.

Here is the useful construction for an arbitrary list S_c, with
no promise used in running it. Make the undirected bipartite graph
with one edge e per context, oriented a(c) -> b(c), retaining all
parallel instances. Its forward action is S_c, backward S_c^(-1).
There is a deterministic poly(N,s) way to print tables J_z on the
vertices such that, **for every comparison family** K_z of symbol
permutations,

    sum_e d_H(S_e, J_b J_a^(-1))
       <= poly(n) sum_e d_H(S_e, K_b K_a^(-1)).                  (3)

In particular take K_a=U_a^(-1), K_b=V_b. For exact data, ordinary
products along a spanning tree work. On approximate data a single
bad tree edge could affect many uses. The next argument avoids
assuming any quality of a particular tree. It works for actions
on the full symbol set, not just for signs.

### A route for any positive edge lengths

Assign integer lengths lambda_e in [1,M+1] to graph edges. Work
componentwise, using the original incidence graph metric. We construct
a rooted tree of clusters per component, each cluster represented
by a graph vertex. Along each parent-child link use a shortest
walk between representatives in the original graph. A graph edge e
is routed from its first singleton leaf up to the least common
ancestor and down to its second leaf, using those walks. If L_f
counts total uses of graph edge f across all routes, with multiplicity,
the construction guarantees

    sum_f lambda_f L_f <= K0 sum_e lambda_e,       K0=O((1+log M)^2).
                                                                    (4)

Here and below isolated vertices can be discarded. Take levels
i=0,...,h with h=ceil(log2(D(M+1)+1)). At scale i use a uniform
integer radius in [2^i,2^(i+1)-1] and a uniform order of all possible
centers. Assign each vertex to the first center in its component
within that radius. The coarsest scale puts each component together.
Refine by taking intersections of the partitions from h down to i,
with a last refinement into singletons. A level-i cluster has
diameter <4*2^i even if it is disconnected in its induced graph.
Use the first member for its representative. A leaf-to-leaf
route has length at most

    32 (1 + sum_i 2^i [the two ends separated at scale i]).

In fact if i is the largest separating scale the common ancestor
is at i+1, and summing twice the geometric series of parent
diameters suffices. If there is no split before singletons the
scale-zero bound suffices.

For edge e order the centers in its component by increasing
minimum distance to its two ends, breaking ties consistently.
A center at rank j can first separate the ends only for at most
lambda_e radius choices by the triangle inequality. At any such
radius at least the first j centers cover at least one end, so
this center is first among eligible centers with probability
<=1/j. The separation probability is at most
lambda_e (1+ln D)/2^i. Sum over scales and edges to obtain (4)
in expectation, for example with K0=32(1+(h+1)(1+ceil(log2 D))).
To make the auxiliary bound deterministic minimize the number
of separated edges separately at each scale by conditional
expectations. Enumerate the radius; for each edge the separation
probability is the symmetric difference size of the two center
sets divided by their union size. When fixing the order one
position at a time this probability stays the same until an
eligible center has been fixed, then is zero or one. All scans
and exact rational comparisons are polynomial. Use fixed shortest
path ties. The crude load cap L_f<=B0=2M(h+2)(D+1) follows
by counting links and simple paths.

### Balancing the routes

Start weights w_f=1, W=sum_f w_f. For each of B0 times
(1+ceil(log2 M)) rounds use lambda_f=ceil(M w_f/W) (sum <=2M).
Then (4) gives sum_f w_f L_f <=2 K0 W. Update

    w_f <- w_f (1+L_f/B0).

For R rounds total, W_final<=M exp(2 K0 R/B0), whereas
w_f,final>=exp(sum_rounds L_f/(2B0)) since L_f<=B0.
Thus each f has average load <=4 K0+2. The rational numerators
and denominators have polynomial bit length.

For each round form J_z by composing the indicated actions along
the tree from its root to z, taking identity at the root. The
product J_b J_a^(-1) cancels the shared initial segment exactly,
including on imperfect data. It therefore uses the walk counted
in (4). On replacing every edge action by K_b K_a^(-1) the walk
telescopes. Hamming distance is invariant under left and right
composition by permutations and under inversion. Therefore each
route's discrepancy against this comparison action is bounded
by the sum of its edge errors. Averaging over rounds and adding
the original single-edge errors gives (3) with factor 4 K0+3
by choosing the round minimizing the **observed** left side.
No reference family is needed for that choice.

For use on the input records, any set of d disagreeing symbol
slots has at most d+E preimages under A, because the total excess
multiplicity over occupied slots equals the number of absent slots.
Together (1)-(3) give O((K0+1) E) discrepancies on actual records
for J_b J_a^(-1). The algorithm tries each bank pair and measures
the resulting discrepancy against B on the actual records.

## 3. Converting any chart change to switch flags

For each symbol permutation on k bits use a common network of
<=k 2^k two-location switches. Here is a deterministic construction.
Pair input ports differing in the first bit and likewise output
ports. Draw an edge for each routed symbol between its input pair
and output pair. This bipartite multigraph has degree two, hence
is a union of even cycles. Alternate the two colors on each cycle
with fixed ties. A first switch per input pair sends the two colors
to the corresponding halves, and a last switch per output pair
receives them; recurse on k-1 bits in each half. At one bit use
the single switch. This proves the claimed size, and every switch
position has two fixed symbol locations and one Boolean setting.

In (3) use two such networks in order for J_a^(-1) then J_b.
The settings of a switch are single lookups on a(c) or b(c) of
price D poly(n) in the five-state whole-product model: compare
index bits with fixed values, then XOR disjoint hits. The full
rank or size of the tables of symbol permutations does not enter
these settings except in the number of switch positions.

For the margin rule compute this network directly on each S_c
from Section 2. Its setting at a fixed switch position is now
a known bit table on the contexts. Apply Q52 Section 5 with
public maps of c, then verify every bit, taking a fixed failure
decision if a step cannot be performed. Every setting has price
<=poly(n) M/2^g. In particular this works if the permutation S_c
is any function of two index-dependent labels and one label
has only poly(n) possible values: use its unit vector and the
vector of answers against all those values on the other side.
No restriction on the size of the other label is necessary.
Different switches can use different maps and witnesses. This
rule alone does not require the group-product hypothesis.

## 4. Paying for a conditional transposition on the same wires

This detail is useful even for a single n-1 control table. A swap
at two symbol strings conditioned on a computed flag need not be
even. Take l=floor(g/2) context bits, large enough that k+l>=4.
Use the other m-l bits only as controls. For each fixed pattern p
of the l bits, specialize those bits in the five-state flag
program. When the flag holds, request on the k+l state bits the
transposition T_p at the specified two locations with prefix p
**times** the transposition T_0 with zero prefix at the same two
locations. At p=0 this product is identity.

This request costs poly(n) times the flag length. Indeed the
even product on at most four locations can be expressed with
constantly many 5-cycles on five locations (A5 is generated by
its 5-cycles). Embed the five states by those strings, relabeling
the program to the desired cycles. Each instruction is an even
permutation on these states, unconditional or selected on one
remaining control bit. Realize its constantly many 3-cycles on
the state bits or those bits plus that control by the sparse
construction of [Q24 Section 1](../orbit-copies.md). It works
on four or more bits without an initialized wire and acts
independently of all other wires. This is full permutation
evaluation, not a test of one starting state.

For fixed remaining control bits all the T_p commute. The only
possible discrepancy for this switch is T_0, on at most two
points. Thus for **any** complete list of controlled switches
with flags of length <=poly(n) M/2^g the total costs for one
or two networks are

    length <= poly(n) Q 2^l M/2^g = poly(n) N 2^(l-g),
    differing points <= poly(n) Q M/2^l = poly(n) N 2^(-l).

Disagreements add by permutation invariance, not by assuming
the switches commute across positions. Reorder wires with
three CNOTs per exchange. For the margin rule an exact network
has record discrepancy <=4E. In either chart a slot with multiplicity
t>=2 contributes t<=2(t-1) records and the total excess is <=E.
Thus all but at most 4E records have both endpoints of multiplicity
one, and their edges are necessarily selected. Repeated slots after a literal switch
approximation cost at most E more records as in Section 2.

## 5. Composition and the unrestricted handoff

For every ordered chart pair and alignment retain the least-cost
successful transition, with fixed ties and explicit caps on length
and actual record discrepancies, say 2^floor((1-7 delta/16)n) each.
The estimates above have exponent 1-delta/2+o(1), so they fit
both caps eventually. Search the resulting
finite directed graph for a shortest path up to H edges with fixed
ties. For a selected transition W the test is on W(A(x)) versus
B(x). Consequently, starting at id and executing the path, the
number of erroneous records increases by at most the next edge's
discrepancy, even when intermediate charts are not invertible.
All emitted gates and P are even for n>=4. Correct the final
even residual once by the sparse 3-cycle rule. The cumulative
price is at most poly(n) 2^((1-7 delta/16+delta/8)n).
The resulting exponent 1-5 delta/16+o(1) leaves
room for the public length and at least six padding gates.
Verify by the complete table. For n>=2 pad with NOT pairs and
the five-letter identity for odd surplus; at small dimensions
use the Q32 conventions including n=0,1. Off the promise use
the padded original if no path fits or verification fails.
All graph, routing, score and verification loops have polynomial
bounds in N,s at fixed constants. Only the endpoint and public
parameters enter successful tie choices.

**One application.** Partition the wires into blocks and change
each block once, in any order, by any context-controlled product
(1) or the margin rule, with all other currently present wires
as context. Try all mixed subsets of original and final bits as
charts: an intermediate register consists precisely of final
bits on completed blocks and original bits elsewhere. Neither
the order nor the blocks nor either stage of a product is needed.
The update may be two extremely long reversible computations on
the same block, the first selected by one cheap nonlinear view
of the other wires and the second by an unrelated view. Even
when both actions have superpolynomially many different values,
the product rule needs no small sign margin for their composition.
Blocks can have linearly many wires or a single wire. Long chains
are charged by addition, not by substitution through their
preceding gates. Projected indices need not omit any individual
bit. The input bound remains polynomial; no shortness of every
abstract table in this example is asserted.

**General case.** For any permutation, without a mixed-chart promise,
one may also apply the switching network in Section 3 on all n
bits. Each of its 2n-1 layers is a toggle on one target (reorder
wires for the recursion) with a completely known (n-1)-bit flag
table computed from the endpoint. Treat the layers as k=1
transitions, adding their canonical intermediate charts. Section 4
shows it suffices to obtain sublinear-by-a-power whole-product
cost for those flags, even with N^(1-Omega(1)) wrong entries
per layer, using only the table. The bank conditions are one
sufficient method. Missing step: derive such costs for general
short endpoints, for this routing or another table-selected
path. No such deduction from the polynomial word bound is proved.
