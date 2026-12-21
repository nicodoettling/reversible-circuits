# Summing partial matches and learning two views with unknown errors

21 December 2026 on 146675c with the experiment delta.
[Parity clients](parity-clients.md), [implicit pairs](implicit-pairs.md).
**Unconditional algorithms and sufficient test. Unrestricted
success open.** Use the same December B conventions, parameters
and deterministic charts as those notes. No outside premise.

The algorithm can use two quite different cells of partial
words. Neither cell has to produce even one correct endpoint,
or predict a useful fraction of the label bits by itself. The
test below is on their **sum after projection**. We can learn
both functions even with unknown corruptions. No distribution
on the words or lower bound on witness frequencies is required.

## 1. Folding a whole cell at the client

Work in the actual chart coordinates a=A x and v=D y.
The unknown word for D P A^(-1) is still a positive short
word: invertible affine changes cost O(n^2) NOTs and CNOTs
by binary row operations, including swaps of rows. Increase
the public slot bound accordingly and allow blanks. This
use of the promise does not require the two endpoints to
have the same coordinates.

Fix one raw parity client j. In its context u there is
**one** supplied bit per live main index: the v bit on a
prefix or the a bit on the suffix, excluding the moving
index; at an end use all main bits of one side. Use the
pin convention in the parity note; any additional pins
are fixed. Let S be any subset of at least l of these
indices. Partition S into a constant number of colors.
Consider an entire binary relation Q(a,v) invariant under
simultaneous permutations within the colors on the two
strings. No restrictions on the other n-|S| indices.
Refine colors by:

1. supplied side;
2. the coefficients of both a_i and v_i in every tested
   affine name bit at t=0.

There are O_alpha(1) such bits by the tie cap. The
remaining predicates use slots and the moving index,
not in S. End queries of individual coarse name bits
also have this form. Thus the raw parity sigma_j(Q)
depends **only** on

    pi(u) = (u off S, number of ones on each refined color).    (O1)

Indeed the group still acts transitively on the contexts
of each such class. Relabeling the lifted pair is a
bijection of its preimages preserving the test. There
are <=2^(n-|S|) (n+1)^O_alpha(1) classes. The same
proof works for 2^o(n) overhead if the number c of
refined classes has c log(n+1)=o(n).

**Concrete aggregated cells.** A pattern may fix arbitrary
gates and slot constraints away from S, leave arbitrarily
long unrestricted intervals, and impose color-invariant
relations at specified cuts. For example fix a prefix of
slots on named wires, require each of q=O(1) marked
trajectories to have the specified endpoint, or match
partial prefix and reverse-suffix states on specified
colors. Mark the input and endpoint bits of the q
trajectories in the colors (at most 4^q subdivisions).
Use cuts with ordinary state masks on a running trajectory,
or retain a fixed number of states for comparisons.
The same applies with trajectory-dependent tests of the
query pair, provided they are equivariant. For arbitrary
partial matching allow a mask of the two states at a cut
instead of equality. These are simultaneous constraints
on the **same letters** for all marked trajectories.

For each fixed (a,v) take the parity of all satisfying
completions of letters and intermediate states. This
defines Q, including multiplicity. For a cut with partial
equality, one scans a prefix forward from a and a suffix
backward from v (the letters are involutions), and joins
the counts by the cut mask. Marked paths require full
matching if they are constrained to be true trajectories.
For multiple cuts with local masks one can multiply
transition and mask matrices on the joint state. Use
only bounded polynomial state spaces, e.g. N^O(q+1)
times a polynomial-size deterministic cell recognizer
and any fixed number of stored snapshots. These counts
have polynomial bit length as well if ordinary integer
counts are wanted. Thus the relation is constructible
in poly(N,s) without generating the paths. The graph
of each complete word need not be invariant: simultaneous
relabeling bijects the **whole counted set**. This works
with nonlinear gates and arbitrary slot count. An individual
assignment to a named wire of S can destroy the symmetry;
exclude or recolor such wires and charge the actual profile.

Consequently one can print the sum of all these paths
at **one (O1) table price**, even when the contributing
words have no short common prefix or suffix. Evaluate
the classes offline by summing on the actual chart,
not by reducing counts modulo group size. The parity of
an even-sized orbit can vanish; no division is used.
The same price applies to any function of counts invariant
under the relabeling, and to any linear combination of cells
sharing the same profile. This includes complete and partial
word matches with different hidden states.

## 2. Two views, unknown labels and unknown exceptional contexts

There is a useful stronger public test than selecting cells
and asking whether their fixed parities are good. For each
j separately choose two profiles pi_1, pi_2 as in (O1).
One may try **all pairs of subsets** and all colorings by
a fixed number of colors: this is polynomial in N. More
generally allow any polynomial-in-N public menu of pairs
of maps taking a total of <=N 2^(-l/2+o(n)) distinct
names. Require each name equality test at u to cost
2^o(n) in the literal triple model. This covers the above
profiles by balanced addition and equality tests, even
after a public affine change of the address. It also
covers profiles of different actual short words on the
context when the evaluation injections of Q134 apply.
The two maps need not come from the same partition.

Subtract any chosen already cheap contribution in (C1)
from the target context bits; call the resulting table f.
Find *arbitrary* binary functions g,h on the two sets of
names. Let k be the least possible number of exceptions to

    f(u) = g(pi_1(u)) XOR h(pi_2(u)).                          (O2)

**Theorem.** With m0 contexts and v0 observed names on
the two sides together, there is a deterministic polynomial
time algorithm finding g,h with at most

    6 (1+ln(max(1,v0))) k

exceptions, with exact fit at k=0. Thus if some two
aggregates of the kind above satisfy (C1) with <=N 2^(-l/2)
exceptions, the algorithm need not find their spelling
patterns, the marked paths, their constraints, their
weights, or the exception set. It need only try the two
profiles. More generally (O2) itself suffices. The resulting
tables are directly admissible parity programs and need
not correspond to realizable words or cells at all.

Print one toggle per selected left and right name, then
one per actual remaining error context. Sum before the
singleton logic, as in (C1). The logarithmic loss is O(n),
so the total price remains N 2^(-l/2+o(n)) per client,
including the corrections, with the same final
2^floor((1-alpha/256)n) length, verification, small-n
conventions and fallback as the parity note. This is
table-only and deterministic. It does not expose a path
chosen by the supplied spelling. On failure verify and
pad the source; no comparison claim on failure.

## 3. Proof of the repair theorem

Make a bipartite graph on names, one edge per u labeled
f(u). Allow parallel edges even with opposite labels.
Write m=m0 in this proof only. An assignment of vertex
bits satisfies an edge when their XOR is its label.
A cycle with XOR one needs a violated edge. Conversely
if there is no such cycle, propagation along a spanning
forest is exact. Handle this case, including m=0, first.

**Fractional lengths without an optimization oracle.**
Initially w_e=1. Use the two-sheet graph with copies
(v,0),(v,1) of each vertex and edges from (v,i) to
(z,i XOR f(e)) of length w_e for e=vz. The shortest
distance lambda over vertices to their opposite copy
is the length of a shortest inconsistent cycle. Indeed
an inconsistent closed walk lifts between opposite copies,
and splitting any repeated-vertex walk yields a shorter
inconsistent piece if it is not simple. Positive lengths
exclude repeated edges; two parallel edges are valid.
Double w_e on this cycle, repeating for

    R=8 m ceil(log2(2m))

rounds. Retain the pre-update weights minimizing W/lambda,
W=sum w_e. At some round W/lambda<=2k: otherwise W grows
each round by a factor <1+1/(2k), but the sum of doubling
counts on the k edges of an optimal violation set is at
least R. Hence

    2^(R/k) <= W_final <= m exp(R/(2k)),

impossible since k<=m and ln(2)-1/2>1/8. This algorithm
needs no input k. Weights have at most R+1 bits. Divide
the retained lengths by lambda, obtaining lengths d_e
whose sum is <=2k and for which opposite copies always
have distance >=1 (possibly infinite).

**Rounding.** Choose a common radius uniformly in (0,1/3)
and a random ordering of the base vertices as centers.
Each vertex v chooses the first center c for which (v,0)
is within that radius of either copy of c. There is one
since v qualifies. At most one copy qualifies by the
distance between opposite copies. Give v the bit of that
copy. By symmetry (v,1) would choose the same center and
opposite bit.

For an edge of length delta<1/3 compare (v,0) and
(z,f(e)). If they choose the same center their chosen
copies must agree since 2 radius + delta <1, so the
edge is satisfied. For each base center take its smaller
distance to these two lifted endpoints, minimizing over
copies, and sort these minima increasingly. The two
distances to the center's fiber differ by at most delta
when finite. The i-th center can separate the two only
on an interval of radii of length at most delta, and
then it must be first among at least i qualifying
centers in the union. Thus the violation probability
is <=3 delta sum_(i<=v0) 1/i. Centers infinitely far
from both do not contribute. The bound also holds when
delta>=1/3 by triviality. Summing proves the claim.

To derandomize, try one rational interior radius in each
interval between the finitely many distance breakpoints.
For each radius build the order greedily by conditional
expectation. For each edge with one or both choices not
yet fixed, its expected loss under the remaining random
order is computable by considering the earliest center
in the union of the unresolved qualifying sets. If it
sets just one endpoint, the other choice is uniform
over its qualifying set. There are polynomially many
such cases. Exact rational arithmetic has polynomial
bit length (all denominators are bounded or products of
polynomially many bounded factors). Keep the best actual
order and radius. This proves the theorem.

## 4. Choosing both views locally, not just at a global cut

The following search allows exponentially many different
pairs of cells even within one j, **selected by the data**.
Take an ordered pool of O(n) public Boolean probes on the
context, including individual address bits. Each has
2^o(n) price. One can try several such pools separately,
including bits from chosen reversible paths on injections.
A decision can ask for any not yet fixed probe, with both
answers allowed; no initial order is prescribed. At each
leaf use any single pair of available maps, with separate
unknown tables and exceptions. Restrict its observed names
to the leaf. The maps here may have as many as poly(N)
names globally; only local names count. A fixed previously
chosen cheap contribution may have been subtracted at
the root. The following resource counts at the leaves:

    price = sum (1 + #observed left names + #observed right names
                    + #incorrect contexts).

Also allow a direct table leaf at price one plus its size.
Empty children cost zero. At each partial assignment of
pool bits compute the best of:

* direct and all available fitted leaf prices, using the
  repair theorem only on the contexts actually present;
* the sum of child prices for any one untested probe.

These are at most 3^O(n) subproblems and all the local
menus and graph operations are polynomial time in N.
Menus may depend on the partial assignment as a set, not
on the order by which it was reached. The tree found has
price at most 6(1+ln(2N)) times the optimal such tree:
compare at each leaf of the optimal tree to the same pair
and apply induction up the splits. The count of observed
names is at most 2N. Print the chosen tree by gating each
leaf term on its partial assignment, a conjunction of
O(n) cheap tests. Trees can drop empty branches; nonempty
leaves are disjoint, so expansion into physical terms is
within 2^o(n) of the stated price. Use the same
N 2^(-l/2+o(n)) budget. Thus unknown fits, exception
sets, locations to split, depth, and the two different
views at each leaf are learned simultaneously.

For example restrict splits to raw coordinates. If each
nondirect leaf with q free bits has two suitable profiles
on sets of >=l **still free** indices, its name cost
is <=2^(q-l+o(n)) by (O1). Summing 2^q over these
leaves costs at most N. It is enough that total repairs
and direct-table contexts are <=N 2^(-l/2). No index
need be anonymous on two different leaves. Relabelings
used to justify (O1) must preserve the leaf restriction,
which they do for these sets. For general probe splits
one may just count the observed names directly; there
is no automatic symmetry claim after conditioning.

## 5. Limits

Opposite parallel labels force a repair even on a single
pair of names. At the other extreme take disjoint nonempty
sets S_1,S_2 of main context bits, each of size l, with
an unrefined weight profile on each. Let f be the XOR
of the first bit of each set. Either profile alone loses
on a constant fraction: within a fixed weight the bit
is one with probability weight/l, and weights between
l/4 and 3l/4 have probability 1-o(1) by the variance
l/4. The two together fit exactly using the outside
bits, with no extra names. This is a check on the model,
not a general guarantee on routing tables.

**First gap.** The short word exists in the charted
alphabet but may individualize all wires, and need not
leave any large color class. Folding a large cell costs
little but can lose the desired parity. I have no proof
that a tree of affordable profiles or its combination
with the other (C1) proposals gives the required small
repair count for every short endpoint. The repair theorem
removes the need to identify the two hidden aggregates
or to locate their mistakes in advance. It does not
infer the requisite structure merely from word length.
