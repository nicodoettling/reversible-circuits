# Table-only pools from both ends of a computation

20 December 2026. **Keep, unconditional restricted results,
internal proof.** [Checkpoint](pools-checkpoint.md), [December
B](../plan.md), [earlier pool transfer](menu-directions.md).
Positive n-wire NOT/CNOT/Toffoli with the usual distinct wires
and rightmost-first convention. Put N=2^n, fix the polynomial
source bound s(n). This note uses only the supplied endpoint
table P, formed by evaluating the source. It gives an actual
pool construction for a class of large steps, and a way to
link them over many more cuts. No cryptographic input.

## 1. One large step, with no bound on crossing directions

Fix a rational 0<delta<=1/3. A bank is a subset of wires; a
bank layer is a product of arbitrary permutations on disjoint
banks partitioning the wires. Consider **any** endpoint

    P = output bank layer  o  invertible affine map  o  input bank layer
                                                                    (1)

where each bank in each layer has at most (1-delta)n bits.
Neither partition, the middle map, nor any of the bank maps
is given. Partitions can be different. The affine map can
mix all the bits. Arbitrary permutations in the banks need
not have small formulas, polynomial gate count, low degree,
or a prescribed action on any internal directions.

**Theorem.** There is deterministic bounded poly(N,s)
compilation of P into at most

    poly(n) (sum_i 2^a_i + sum_j 2^b_j)                              (2)

positive gates for *given* partitions of widths a_i,b_j.
Without given partitions the eventual upper bound is
poly(n) 2^((1-delta)n). All input spellings of a qualifying
endpoint produce the identical complete word after public
padding. The code only needs the existence of (1). Sections
4-5 enlarge the class at a 2^o(n) overhead. Section 6 handles
chains of large steps.

For partition search one can always group banks on each
side into just two banks of sizes between delta n and
(1-delta)n: take one of size at least delta n if available;
otherwise accumulate up to the first size at least delta n.
This last total is <2 delta n. Grouping preserves (1).
Thus N^2 pairs of bipartitions suffice. This observation is
specific to (1); for the extension we will try a fixed
constant number of banks or use listed partitions. To retain
the sharper bound for (1), try the constant-direction version
over all its candidate partitions first. For the given-partition
price (2) do this with just those partitions.

The order in (1) matters. The direct product in arbitrary
affine coordinates in [the other bank note](../binary-route/banks.md)
Section 5 puts affine maps *outside* a product. Here the
mixing is inside two unrelated nonlinear products. For
example the graph rank across a chosen two-bank partition
need not be small: even the equal-size bank exchange has
rank N on paired local input/output indices. This is not a
claim that every possible partition of that example has
large rank.

## 2. Turning partial permutations into a common numbering

Write X_i and Y_j for the alphabets of the two ends of the
step, and P_j for output bank j. For every i,j and input
symbol u of i, construct the actual set

    D_ij(u) = { P_j(x) : x_i=u }.

For u,v in that same input alphabet, make the relation
R_ij(u,v) from D_ij(u) to D_ij(v) by varying only x_i from
u to v, over all settings of the other inputs. In this
section check that the D sets at fixed i,j are identical
or disjoint and that each R is a well-defined bijection on
its domain. Reject a partition if a check fails. Never
extend a partial map arbitrarily outside its domain.

Call the index of the set D_ij(u) the tag c_ij(u). Number
the tags in fixed order by fixed-length strings, checking
that their counts are powers of two. This tag is visible
from Y_j alone. The following two arrays carry the very same
bits in different order:

    c_i = (c_ij)_j,                       d_j = (c_ij)_i .

Let X_i(c_i) be the input fiber. Let Y_j(d_j) be the
intersection of the indicated D sets in output j. Check
that all tag tuples occur and that these fibers have
respective constant sizes 2^r_i, 2^l_j. Then

    r = sum_i r_i = sum_j l_j.

Empty tag strings and singleton fibers are permitted throughout.

For each fixed output j choose a representative input symbol
u_ij(t) for each value t of its one tag from bank i. It need
not be the representative used for a different output bank.
Take zero tags as reference. On the reference fiber Y_j(0),
restrict all maps R_ij(u,v) where u,v have tag zero at j.
Use **only** maps from that fiber to itself. Generate their
group, with cap 2^l_j, checking it is elementary abelian
and regular there. For each d_j transport the reference
fiber onto Y_j(d_j) by composing in fixed order

    R_ij(u_ij(0),u_ij(c_ij))             over i.

Check domains and resulting bijection. Choose an origin and
a binary basis of the regular reference action by enumeration.
Pull each symbol back by the inverse transport and give it
the displacement from that origin in this basis. This defines
a local permutation

    Y_j -> (d_j, z_j),               z_j in F_2^l_j.

This is the actual translation pool: it is computed from
P on a *smaller* fiber, includes all its translations,
and is transported to every other fiber. Extending the same
translations over all tags by these transports and adding
the tag translations in these coordinates gives an explicit
full regular action on Y_j. Across j take the direct product.
Equivalently this lists all N conjugated translations of
the resulting output chart on the N original records. No
choice of one unlabeled extension for each missing point
is involved. Enumerating all tags, all pairs of symbols,
their relations and the capped groups is poly(N) work.

### Why the tests pass in (1)

In the existence proof only, give output j the vector-space
coordinates V_j from before its last bank permutation, and
write its value as

    sum_i a_ji(x_i),       a_ji(u)=A_ji f_i(u).

Here f_i is the first permutation in bank i, A is the linear
part of the affine map, and we absorb any fixed offset into
the output coordinates. Set

    U_i=im A_ji,    W_i=sum_(h!=i) U_h,    L_j=intersection_i W_i.

All three depend on j. The other inputs range independently,
so D_ij(u) in these coordinates is exactly a_ji(u)+W_i.
The map R_ij(u,v) is translation by a_ji(u)+a_ji(v) between
the indicated cosets. This proves the domain checks. The
joint quotient map V_j -> product_i V_j/W_i is onto: each
U_i surjects on its own quotient and is zero on all others.
Its kernel is L_j. Across output banks all these tags jointly
range independently because A is invertible. On input i the
tag vector is a linear surjection of f_i(u) before arbitrary
per-tag numbering. Thus the product and size checks hold at
both ends, even when individual A_ji have deficient rank.

The translations of the reference fiber contributed by i
are exactly U_i intersect W_i. Their sum is L_j: each lies
in every W_h, and decomposing any l in L_j as sum of u_i
in U_i shows u_i in W_i by subtracting the other terms.
This proves regularity, including the case L_j=0. In vector
coordinates all the transports are translations by sums of
single-tag terms. Consequently the compiler's final z_j is
an affine coordinate on L_j applied to the old value minus
these terms. More explicitly subtract the reference origin
and one offset per c_ij, then use a fixed linear isomorphism
L_j -> F_2^l_j. No linearity of the **tag numbering** is
required.

## 3. Recombining the steps

Evaluate the z_j on the endpoint table and concatenate them
to Z(x) of length r. By Section 2 all contributions are
additive by input bank. Choose a fixed base input x^0 and set

    Z0=Z(x^0),
    p_i(u)=Z(x^0 with bank i replaced by u)+Z0.

Check Z(x)=Z0+sum_i p_i(x_i) on every record. For each tag
vector c of input i check that the values of p_i on X_i(c)
are distinct and form an affine flat o_i(c)+D_i(c) of
dimension r_i. Compute the offset from a fixed representative
and a fixed ordered basis matrix B_i(c) for the direction
space by elimination. In (1) these are affine images of the
fiber of f_i after projecting out the tags. The directions
do not depend on c since the linear map is fixed. Distinctness
follows also from injectivity of P with other inputs held fixed.

Make the local input permutation

    u -> (c,t_i),     p_i(u)=o_i(c)+B_i(c)t_i.

For every joint c the juxtaposed matrix B(c) of the B_i(c_i)
is invertible. Otherwise two different residual inputs with
these tags would give the same Z and all the same output tags.
One can check this directly. Move the tags into their output
positions by a wire permutation. In (1) apply the single
constant linear map B to the r remaining bits. Add Z0 and
the o_i(c_i) to this register. Undo the local output charts.
This realizes the actual table. For (1) the basis choice for
a space uses its reduced space, independent of generators.

**Price.** A local permutation on an a-bit bank takes
<=2^a string swaps times poly(n) gates using an outside
borrowed bit. A string swap follows a single-bit path and
reverses all but its last step. Each step is a mixed-pattern
controlled flip with a spare. Use the positive recursion of
[Q21 Section 2](../balanced-pool.md). The same rule implements
each offset by enumerating the values of just c_i, with at
least one spare eventually since a_i<= (1-delta)n. The
constant matrix and wire moves take O(n^2) gates. This proves
(2), including every input and output numbering. In the
extreme r=0 this only transposes tags. If no tag is present
the construction is just the regular actions and a linear
map. Nothing assumes existence of a single input bank that
can run through an entire output alphabet.

## 4. A larger step with a varying linear map

**Extension.** The actual table tests of Sections 2-3 suffice
even if B_i(c_i) varies arbitrarily with c_i. The price now
multiplies (2) by at most 2^O(log^2 n). Here is an explicit
class where the tests succeed, without requiring the middle
to be affine. In unknown local permutations of the input
and output banks let the tags be transposed as above and

    z_j = sum_i ( b_ji(c_i) + M_ji(c_i) t_i ).                     (3)

Require joint matrix invertibility for every c. Additionally
for every j,i and fixed c require the images of M_jh(c_h)
for h!=i to span the whole residual output space at j. In
this statement enumerate supplied partitions or try all
partitions into at most a fixed number of banks per side.
Do not need a bound on the number of tags or on their total
length below n except the bank widths.

Indeed D_ij(u) consists of all output symbols with the
specified one tag: the other tags may be chosen at will
and the complementary span fills the remaining bits.
Replacing u by v therefore just changes that one tag and
adds a vector determined by u,v to the displayed z_j.
The reference loops include all translations from the
images of M_ji(0), by taking all input tags zero and varying
t_i. These generate all translations at j. The transports
again add a sum of single-tag functions in these coordinates,
and the reference numbering is affine. Thus Z is additive
by input bank and, at fixed local tags, each bank contributes
an affine flat of full claimed dimension. Section 3 applies.
The complementary-span condition is sufficient for (3),
**not** an extra condition on (1). Failure of that condition
does not reject a table passing the actual tests.

## 5. Paying for the varying basis without a joint tag table

For r>=3, plan a fixed schedule of poly(n) elementary additions
and swaps of residual bits. Its binary decisions depend on
the tags alone. Each has a Boolean calculation of fan-in two
depth O(log^2 n) above single B_i(c_i) entry lookups.
Here is one implementation.

For k=1,...,r find the greedy row basis of the first k columns
of B by testing which row prefixes increase rank. These bases
are nested: independence of a row from all earlier rows on k
columns persists on k+1 columns. Exactly one new row is added
at every k, as all columns are independent. In this order
the row-permuted matrix A=Q B has every leading principal
minor equal to one. Hence A=L U with L unit lower and U unit
upper triangular over F2, by elimination without swaps. Write
[j] for the first j indices. The entries are

    L_ij = det A[[j-1] union {i}, [j]],          i>=j,
    U_ij = det A[[i], [i-1] union {j}],          i<=j.

Restrict the triangular product to the indicated columns or
rows: only the initial j or i intermediate indices contribute
and the respective other factor has determinant one. Compute
all the ranks and determinants in bounded fan-in depth
O(log^2 n) by [the internal rank calculation](../binary-route/project.md)
Section 2, using full rank for a square determinant over F2.
This is a constant number of parallel stages, not r sequential
eliminations in the reader.

Apply U by adding higher bits to each target in increasing
target order (higher sources still unchanged), then L in
decreasing target order. Undo Q by insertion-sorting its list
of original row numbers, moving the payload along. For each
successive original list position i the leftmost position
reached in its sorted prefix is one plus the number of
earlier smaller entries in the original list. Thus the
exchange decisions for the entire schedule are computed
in parallel by comparisons and counts, not recursively
by evaluating the preceding swaps. A swap takes three CNOTs.

For each decision use the five-state whole-product rule
as in [Q35](../local-matrix.md):
Boolean composition of depth h costs O(4^h) leaf uses by
AND commutators and NOT complementation, after constant-depth
conversion of each gate to AND/NOT. Indeed for a=(12345)
and b=(13542), a b a^(-1) b^(-1)=(14352); relabel the five
locations for any desired output cycle. Use the two child
programs for a and b (identity on false), and complement
a program for a by multiplying its inverse by a.
An entry lookup costs poly(n) 2^a_i
by concatenating the disjoint equality hits on c_i, each
using a balanced AND. Every gate used in the decision must
be instantiated; total cost is bounded by the stated
2^O(log^2 n) multiple of (2). For the selected addition
on two residual bits include any third residual bit.
The desired CNOT on the three bits is even, hence a constant
product of five-cycles on these eight locations. For example
use (132)=(12345)(12543) on any five locations and
factor the two disjoint swaps into triples. Relabel the
whole-product programs onto these locations. Each instruction
is unconditional on three bits, or controlled by one tag bit
on four bits, even in the latter case. On three bits adjacent
transpositions use mixed Toffolis; on four use Q24's sparse
even rule. The third residual bit is restored for every
initial value. All tags remain controls only.

If r=0 or r=1 no variable linear operation is necessary.
If r=2 and a single bank supplies both columns, enumerate
its tag values and use ordinary controlled additions with
an outside spare bit. If two banks supply one column each,
the two sets of possible nonzero columns are disjoint by
invertibility for **every** pair of tag values. There are
only three nonzero columns, so one set is a singleton.
Again only one bank's tags need be used. This avoids
assuming a spare bit when jointly controlling a two-bit
swap. All additive offsets can still be applied separately
as in Section 3.

## 6. Two-ended propagation at many cuts

Here is a table-only supply of full pools for **other**
paths than the supplied spelling. Regard x and y=P(x) as
labels of the same N records. Choose subsets A of input
wires and B of output wires. Form the bipartite graph
with an edge (x_A,y_B) for every record, and number its
connected components. Its label Z_AB is the finest common
partition visible both from x_A and y_B: every common
value is equal at both ends of each edge and therefore
constant on a component. This construction uses the
entire table, ignoring spelling. In particular no public
visibility of an *affine* combination of these ends is
necessary.

Choose any fixed number l0 of such subset pairs per
candidate cut, trying all choices in N^O(l0) work. For a
pair, give each component a symbol in a k-bit alphabet,
using all symbols. Require the total k over pairs to be n,
and the tuple to be bijective on the records. The following
options keep the list polynomial:

* Use the component numbers directly when their count is
  2^k, with a fixed numbering. In particular k can be
  linear in n with no enumeration of permutations on
  that alphabet.
* For a bounded number of extra distinctions use all
  partitions of the components into 2^k nonempty parts
  with canonical names. With p components this costs
  at most p^(2(p-2^k)) choices by successively merging
  pairs. Enforce total sum (p-2^k) log2(max(2,p))<=C' n
  at one cut for a fixed C'. This bound is per cut, not
  cumulative along the path.

For every retained numbering F give a separate pool H(F)
of N tables as in [menu-directions](menu-directions.md).
The naming of F itself is also retained: an arbitrary
nonlinear renaming of a channel changes its translation
group, but is harmless in the **bank interface** below.
No combined size cap over all these distinct pools is
needed. Use id and P as the two end charts.

On all ordered chart pairs F,G try the construction of
Sections 1-5 on the **known** transition G F^(-1), allowing
the constant-bank partitions and the stated width cap.
Keep successes after checking that each local word equals
its intended transition. Dynamic programming in the chart
graph uses arbitrary changes of cut, skips and timing up
to s+1 steps, with fixed ties and a total gate cap. Only
the edge words on the final path are printed. Since the
ideal permutations telescope, no separate circuit for an
internal F is ever required. All vertex and edge counts,
including partition choices and growth of the partial-map
relations, are polynomial in N,s at fixed constants.

**Coverage guarantee.** Suppose some path has <=s+1 large
steps. At each internal cut suppose its register is split
into <=l0 channels. Each channel value is determined by
some x_A and also by some y_B; the corresponding component
counts meet one of the two rules above. At each incident
step the channel partition refines its local bank partition
on that side. Require each step to be of type (1), or (3)
with the stated conditions and available partitions.
Then the table search succeeds. Indeed the common labels
can be merged to the true channel partition by the finest
partition property. The compiler's naming differs from
the actual value by a bijection of that channel alone.
Absorb these independent changes into the appropriate
local permutations of each incident step. This works even
if a channel is grouped with different other channels on
the two sides. No compatibility of the internal choices
of tags, bases or orders between two steps is needed.
Only the selected cuts, not the contents of the large
steps, need the common-label property. A word consisting
of a single (1) step has no such obligations at all.

The graph can also include individual ordinary gates on
named wires, identity, and the table test of Section 4 of
menu-directions for a fixed piecewise affine codimension.
For these optional edges check the actual named change of
chart; do not assume stability under arbitrary nonlinear
bank renamings.

## 7. A wiring criterion and a nonlinear example

Consider a layered network of bijective bank gates, with
wires used once between layers (wire reordering allowed).
Pass-throughs count as gates. At a selected cut take any
bundle e of k wires. Let A be its input ancestors and B its
output descendants, treating a gate as connecting each
incoming wire to every outgoing wire. The symbol on e is
determined by x_A, and also by y_B by running the network
backwards. This conclusion needs bijectivity of the gates,
not any knowledge of their tables by the compiler.

**Separation rule.** If deleting the wires of e interrupts
every directed path from A to B, the graph in Section 6
has exactly 2^k components, one for each symbol on e.
Indeed, fixing the values of e leaves y_B a function only of
the remaining inputs outside A and those fixed values: trace
the computation of B backwards stopping at the deleted wires.
For any two A assignments with the same symbol choose the
same setting outside A. They then have a common neighbor y_B.
Conversely the symbol is constant on components, and every
symbol occurs since the map to the cut is bijective. More
generally if deleting t additional wires suffices, fixing
one outside setting and grouping A assignments by the values
of all k+t deleted wires gives at most 2^(k+t) components.
The actual count, not the number of bypass wires, is what
must meet the merging budget.

**Application.** Let there be three layers of arbitrary
nonlinear banks, a bounded number per layer, each width
at most (1-delta)n, with arbitrary inter-layer wiring.
For each middle bank t write I_t for the input banks
supplying it and J_t for the output banks it supplies.
Suppose the rectangles I_t times J_t are pairwise disjoint.
Then the table alone suffices. At the first cut group
all wires from i to t as one channel. Its ancestors are
the input wires of i and descendants the output wires in
J_t. A bypass would need another middle bank incident to
i and to some j in J_t. Disjointness rules this out. At
the second cut the channel from t to j works in reverse,
using I_t and j. Omit empty bundles. Both cuts have a
bounded number of channels. Each of the three steps is
of type (1) with just wire permutations in the middle.
Every incident bank is a union of whole channels, up to
wire ordering, so Section 6 applies. This permits e.g.
three successive layers acting along different axes of
a three-dimensional array of equal-width bundles. No
knowledge of the wiring or bank maps is required.

The same criterion works for any number of selected cuts
within the path bound. There need not be a bound on the
number of channels per cut when the lists of triples
(A,B,k) for the *whole cut* are jointly enumerable in
poly(N,s) from public parameters or the table, e.g. for
a fixed wiring pattern. Use those lists in Section 6 and
keep the same per-cut merge allowance. There is no charge
for trying every possible channel permutation since all
names are canonical and absorbed at incident banks.

## 8. Eliminating extra components by balance

The merge budget in Section 6 can charge **dimension rather
than the number of components**. At a cut take the channels
in a proposed order. Suppose a tuple T of previously named
channels is available, initially empty. For the next channel
of k bits put K=2^k. Let C be its component label from
Section 6, with p possible values. Over the rationals compute
the following vector space of functions h on those p labels:

    sum_{records with T=t} h(C)    is independent of t.             (4)

Require the partial tuple T to be uniform on its full alphabet.
On the branch following a genuine path, the channel symbol
Z and T are independent uniform since a cut is a bijection.
Thus every function of Z belongs to (4), including the K
indicator columns, which are linearly independent. This uses
the actual joint table of C and T; independence of C and T
is neither expected nor required.

Let D be the dimension in (4). Reject if D<K. Choose D
component positions on which restriction is injective for
this space, by selecting independent rows of a basis matrix.
Each true indicator must hit at least one of these positions,
else it is the zero vector. Enumerate partitions of the D
positions into K nonempty parts, with fixed names. Each
choice determines at most one full indicator tuple by linear
extension. Test that all extended rows are unit vectors and
the enlarged tuple is uniform. Carry every success forward.
When D=K this gives the actual partition without branching.
In general the count is <=D^(2(D-K)) by the same merging
argument, so impose the per-cut cap

    sum (D-K) log2(max(2,D)) <= C' n.

Since D<=p this subsumes the previous count for any given
order. Try all orders for boundedly many channels; otherwise
include the order in a polynomial list of whole-cut patterns.
Prune a branch before generating any over-budget partition
list. At each level the product of branching bounds along
any surviving path is at most 2^(2 C' n), so the total nodes
are at most this times the number of levels plus one (split
unit mass uniformly at each branch). Use rational elimination
on integer count differences of magnitude <=N and unit-vector
data, with polynomial bit cost by determinant bounds. Linear
extensions are used only to assign discrete labels; no
rational coefficients pass to the next problem or the reader.
This proves the Section 6 guarantee with the new cap. The
condition need hold only for the true partial tuples; their
renaming does not change the dimension.

**Example of the gain for a specified cut.** Let i have k
bits and T have m>=k+1 bits. Choose K distinct nonzero
binary linear forms b_i on T. Use records with inputs
(i,z,u), where z is one bit and u has m-1 bits. Let the
output be (i,T), with (z,u) an invertible linear numbering
of T depending on i, first bit z=b_i(T). Extra unchanged
wires may be appended, for instance to keep this operation
within one proper bank. At the cut use T first (all inputs
and output T) and target i next, using input (i,z) and
output (i,T). The latter components are exactly (i,z), so
p=2K. Yet (4) says that

    sum_i h(i,b_i(T))

is constant in T, ignoring the common multiplicity from extra
wires. Write each summand as a constant plus a multiple of
(-1)^b_i(T). The characters are orthogonal by summing a
nonzero linear form's sign over T. Thus each multiple is
zero and D=K. The excess p-K can be exponential in n. This
illustrates the improved count on these projections, not a
claim that the example requires them.

For a listed wiring one can also propagate equalities in both
directions **before** (4). Start each wire bundle with the
equivalence of equal component labels, using actual input or
output equality on boundary bundles. For every bank, identify
two records on every outgoing bundle whenever they are
already identified on all incoming bundles. Make the reverse
update as well. Close under equivalence and iterate until
stable. Every identification is valid for the true symbol,
inductively by the bank bijection. There are fewer than N
strict merges per bundle. Use the resulting classes in place
of C. This can only restrict (4) while retaining all true
indicators. This optional update requires the wiring of the
constraints being applied, not the bank tables.

## 9. Contract and remaining step

Fix all search constants and ties publicly. The main path
of Sections 1-8 costs at most

    (s+1) 2^((1-delta)n + O(log^2 n))

printed positive gates. This includes the local permutations,
transports via the compiled numberings, variable gates and
every repeated lookup. No enumeration work is printed.
Use public length max(s(n),2^floor((1-delta/2)n))+6
eventually. Verify the entire product on the table and
require at least six padding places, falling back to the
source on failure. Pad by NOT pairs and, for odd surplus,
execute Toffoli(a,b;t), NOT(a), Toffoli(a,b;t), NOT(a),
CNOT(b;t), an identity. Each accepted edge is realized on
the original n wires, so parity is automatic; no separate
implementation of an arbitrary chart is invoked. Before a
fixed finite cutoff use canonical shortest enumeration
with public padding as in [Q32 Section 4](../fixed-subcubes.md).
At n=2 an odd identity of length five is obtained by
conjugating a control NOT by CNOT and cancelling the resulting
two NOTs. At n=1 use the unavoidable endpoint parity convention
and at n=0 emit empty.

The bounded compiler is always correct and gives identical
complete outputs on equivalent sources in the indicated
classes, including polynomially many calls. The existence
of *any* successful path suffices; no alignment with the
source is required. **Unresolved:** a guarantee for all
polynomial-size endpoints. For instance, on taking both
full ends as each projection the initial components are
singleton records. With no previously named peers (4)
has dimension N, not the desired small alphabet size.
Neither bijectivity nor the availability of polynomially
many ordinary gate steps proves the required per-cut
dimension bound. No claim is made for comparisons that
use the source fallback.
