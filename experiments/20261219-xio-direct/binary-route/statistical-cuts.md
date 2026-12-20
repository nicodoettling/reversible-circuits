# Statistical compilation from two-sided wire dependencies

20 December 2026. [Checkpoint](statistical-cuts-checkpoint.md),
[December B](../plan.md). **Proved, restricted, unconditional.**
The first result uses the supplied spelling. The second removes the
spelling promise in a different regime. No uniformity within a word
fiber is asserted. Both work directly on n wires, N=2^n, for any
fixed polynomial source length. Use positive NOT, CNOT and two-control
Toffoli with the usual distinct wires, rightmost acts first.

## 1. Randomize the cuts, not the gates

Fix a public polynomial number T of layers. A source must be split
by the compiler into F_1,...,F_T in execution order; write U_i for
its prefix through i. Allow identity choices and arbitrary internal
spellings. Public schedules and bounds must agree across the compared
inputs. For example check a given word against a sequence of allowed
layer supports by dynamic programming over all contiguous substrings,
using the first successful splitting. One may check semantic dependence
on the full tables rather than the gate syntax.

For a preorder R on wires write R(j) for the predecessors of j,
including j. Let G(R) be the permutations whose output j depends
only on R(j). This is a group: closure under composition follows
by transitivity, and inverses by finiteness. Intersection of groups
corresponds to intersection of preorders since a function depending
on either of two sets separately depends only on their intersection.

Prescribe a preorder R_i at each internal cut. Require for equivalent
admitted sources that

    D_i = U'_i U_i^(-1) belongs to G(R_i).                         (1)

Set end masks to identity. Draw independent uniform H_i in G(R_i)
at internal cuts. Issue representations of the **tables**

    W_i = H_i F_i H_(i-1)^(-1).                                  (2)

No separate H_i, splitting or source data. The product telescopes.
Couple by H'_i=H_i D_i^(-1): these have the correct joint law and
H'_i U'_i=H_i U_i at every cut including the ends. Thus all W_i
agree simultaneously. This is a full-output coupling, without a
factor for the number of differences between the spellings.

**Computing (1) from schedules.** Let each layer have public Boolean
dependency bounds B_i for its forward table and C_i for its inverse,
output indexing rows and input indexing columns. Products of bounds
are Boolean matrix products. Compute an upper bound on dependencies
of each D_i by intersecting

    B_i ... B_1 C_1 ... C_i   and   C_(i+1) ... C_T B_T ... B_(i+1).

Indeed D_i also equals the inverse of the second spelling's suffix
composed with the first suffix. One can further intersect at each i
with B_i M_(i-1) C_i and C_(i+1) M_(i+1) B_(i+1), using current
bounds M and fixed identity ends. Iterate until no deletion, at most
T n^2 deletions. The identities follow from (2) with the relative
changes in place of masks and F'_i in place of W_i. Take reflexive
transitive closure **after** intersecting. These computations use
no search across spellings. In particular neither original prefix
nor suffix has to respect the small final preorder.

**Price.** A sufficient condition is for each transition to have a
preorder containing the two incident internal R's and the layer
dependencies, with all predecessor sets of size <=w< n. End masks
need only the diagonal. More generally use any deterministic short
renderer on the tables (2); Section 3 gives a two-factor one.

For a preorder, collapse equivalent wires to blocks. For each block
B and assignment of all its strict predecessors, an element of G
acts on B by a permutation. Indeed on a downward closed set the
restricted map is bijective by surjectivity of the full map, and
the same holds on its strict predecessors. Conversely arbitrary
such choices give a bijection by evaluation in reverse topological
order in place, while predecessors still have their old values.
Thus uniform independent permutations give the required uniform mask.
Use fixed order throughout. Sorting independent n^3-bit keys with
deterministic ties per permutation costs at most poly(N) 2^(-n^3)
total variation by a union bound, also with polynomially many fresh
words. On every tape the maps are permutations. The ideal coupling
therefore gives negligible-in-N full statistical distance.

Render each W_i by the same block decomposition computed from the
table alone. Per predecessor assignment use <=2^|B| transpositions
on B controlled by that assignment. Follow a single-bit path and
reverse all but the last step; each mixed flip has a spare wire
since the closed predecessor set has size <=w<n. Use the positive
borrowed-wire implementation of [Q24 Section 2](../orbit-copies.md).
Total price poly(n,T) 2^w, generation poly(N,T,s). With w<=
(1-lambda)n for fixed rational lambda>0 use common length
2^floor((1-lambda/2)n) eventually, padding by the two- and five-gate
identities and using the finite conventions of [Q32](../fixed-subcubes.md)
including the one-wire parity exception. Verify and use the padded
original on failure outside the promised class. No comparison to an
unadmitted spelling is claimed for this version.

## 2. A full-reach example

Use 2M bundles of w0 wires indexed by (b,x), b=0,1 and x modulo
M=2^(T-1), T>=2, n=2M w0. In layer i pair (0,x) with (1,x+c_i)
for every x. Allow **arbitrary reversible computations** on each
pair, independently, with unrelated internal numbers of gates.
Fix c_1=0 and take c_i-c_(i+1), i<T, to be 1,2,...,2^(T-2)
in powers of two, in any public order. A path can go to either
bundle of its current pair. The final index is

    x_T = x_0 + b_T c_T - b_0 c_1 + sum_(i<T) b_i(c_i-c_(i+1)).

Thus every input bundle has exactly one path to every output bundle:
the intermediate b's give a complete binary expansion modulo M.
For distinct bundles at a cut, sharing both an input ancestor and
an output descendant would give two such paths. Consequently the
two Boolean bounds in Section 1 intersect only within single bundles.
Use arbitrary bundle masks. Each W_i is still a product on the
prescribed pairs. The price is poly(n) 2^(2w0). More generally this
argument works for any schedule of disjoint local blocks with at
most one bundle path between each input and output.

For example order the differences with 1 first and 2 last (T>=4).
Even the first two matchings form a connected graph on all bundles:
alternating them steps by 1. The last two give just two components
by stepping by 2. Counting the union of wires or using static past
and future connected components misses the single-bundle bound.
T may grow, and the local gates may be nonlinear throughout.
For actual all-to-all bit dependence take even w0>=4. Split bundles
into two-bit fields and in each matched pair act on corresponding
fields by (u,v) -> (u+v,u+C v), with C(a,b)=(b,a+b) over F2.
This is invertible since I+C is invertible. Every input field reaches
the corresponding field in each output bundle by exactly one path,
with invertible coefficient (a product of I and C). Thus toggling a
single input bit adds a fixed nonzero vector supported on two bits
in each output bundle. Finally transpose zero and all ones separately
in every output bundle, inside the last pair layer. For each such
vector the indicator of these two exceptional values has nonconstant
derivative: its support and its translate are disjoint, and their
union is proper. This indicator is added to **every** bit, so each
output bit depends on every input bit. All the indicated maps cost
poly(n) gates using elimination and the same borrowed-wire swaps.

**All spellings of these endpoints.** In the unique-path case one
can even dispense with the supplied splitting. For a bundle B at a
cut, let S be its input ancestors and T' its output descendants.
On the records (x,y=P(x)), form components generated by equality
of x_S or equality of y_T'. In the witnessing intermediate string
z, the value z_B is constant in each component, since it is a
function of x_S by the forward computation and of y_T' by the
reverse computation. Conversely x_S depends only on the z bundles
sharing an input ancestor with B, by running the prefix backwards.
Likewise y_T' depends only on those sharing an output descendant.
The two sets meet only at B. Thus any two z strings agreeing at B
can be joined through a string taking the first one's values on the
first set and the second one's on the second set. Every such string
is a valid intermediate state. This proves that the components are
exactly the fibers of z_B.

Number components by least input and use their binary numbers as
the new bundle values. Do this separately for all interior bundles;
the resulting intermediate permutations differ from the witnesses
only by separate bundle relabelings. Hence the successive transitions
still act separately on the prescribed local blocks. Verify all
counts, bijections, block conditions and the endpoint, then render
as above. This deterministic table compiler works with the same
price for **every** spelling of any endpoint with such a witness.
One can try a poly(N) public list of schedules, including all orders
of the powers in this example since T<=log2 n. No absolute preorder
bound on the two halves is used here.

## 3. A table-only variant for absolute cuts

For two preorders L,R suppose P=V U with U in G(L), V in G(R).
There is a canonical such factorization from P alone. Write y=P(x)
and consider the equivalence on records generated by either equality
of x on L(j) or equality of y on R(j). In coordinates z=U(x) these
two equalities are exactly equality on the respective z subsets,
by invariance of downward closed sets under the groups and their
inverses. Their generated equivalence is equality on the intersection:
two agreeing records can be joined using an intermediate string
matching the first on L(j) and the second on R(j).

For the preorder L intersect R process blocks in topological order.
Inside each fixed tuple of already named strict predecessors, the
record classes for any j in the block B are exactly the 2^|B| values
of z_B. Number them by least input record and assign the resulting
binary names. Induction shows this changes z only by a permutation
in G(L intersect R). Hence the resulting U0 and P U0^(-1) are
valid factors. Compute components on explicit records, reject bad
counts, and verify both maps. This works even for large L,R. If
both have width <=w it gives a two-factor renderer with the same
asymptotic price, even when their join has width n.

For a spelling-independent consequence, enumerate any poly(N) public
list of absolute cut pairs (L,R), retaining the resulting U0's and
the two ends. Join two retained vertices if their transition lies
in a preorder of width <=w (close its actual dependence transitively).
Take the first shortest path of length <=T. It suffices that **some**
factorization has, at each interior cut, prefix and suffix in the
respective groups of a listed pair, and at each step a width-w
preorder covering that step and the incident intersections. Indeed
each canonical vertex differs from its witness by an allowed boundary
change, so those vertices give a path. This searches cuts individually,
not all sequences. All spellings of a qualifying endpoint now give
identical words. This variant needs absolute constraints, unlike (1).

**Limit.** For arbitrary polynomial words both temporal bounds can
fill the square at an interior cut. The proof does not give small
relative groups with short printable transitions there. Nor does
the statistical version justify choosing different private schedules
and then releasing their formatted transitions. Unrestricted B remains
open.
