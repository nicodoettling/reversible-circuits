# Factored port selection: align first, cover second

21 December 2026. Role 2, base 146675c. [Contract](../plan.md),
[Q137](../rectangle-union.md), [Q138](../rectangle-charts.md).
Author proofs, not independent review. **Keep, restricted unconditional
constructions; unrestricted comparison B unresolved.** All proofs below
are constructive. No hardness premise or security testing.

I got two uses of a factorization **around** the union renderer:

* Solve for an intermediate port on every edge simultaneously by
  linear equations. The system can have many solutions. Discover
  overlapping rectangles in regions where the resulting relabelings
  agree, with a bound in terms of hidden covers and the components
  of the observable routing problem. No middle alphabet or order
  of distinct ports need be supplied.
* If the middle table is available, even only up to a common port
  renaming in a particular group, find the two surrounding maps by
  a deterministic string matching procedure. This gives another
  possible issuer output, and a way to dispense with the issuer
  on identifiable middle tables. Even exponentially many choices
  for each surrounding map need not be enumerated.

These are not a search through a prescribed polynomial list of
charts. The algorithms use the supplied endpoint on **both** sides
of the factorization. They do not compare two private lists of
factors by printing the lists.

## 1. Target and common notation

Use the positive n-wire NOT/CNOT/Toffoli alphabet (distinct wires,
unordered controls), rightmost first. N=2^n, any fixed polynomial
source bound s(n). Read the permutation table P in bounded poly(N,s)
time. The output must be exact on every tape, on those n wires.
For comparison B include both equivalent sources, even of different
lengths, all public data and polynomially many fresh full words in
nonuniform poly(N) tests. On the endpoint-only passing classes below
the words are identical. Nothing here is sampling in a fiber.

Split into X and Y with a and b bits, R=2^a, S=2^b, RS=N. The
notation P(x,y)=(u,v) uses X,Y in that order on each end. Fixed
input/output wire reorderings are harmless. Look for

    P = B^(-1) C A,        A(x,y)=(x,A_x y),   B(u,v)=(u,B_u v),
    C(x,t)=(M_t(x),t).                                          (1)

Here every M_t permutes X. Equivalently, on every record of P,

    A_x y = B_u v = t,              M_t(x)=u.                    (2)

The crucial distinction is between the *full port* t and its
use for *selecting an action*. Many t may have the same M_t.
Even two distinct M_t may coincide on an arbitrary subset of X.

The central incidence graph is

    (x,u) --- t    if M_t(x)=u.                                  (3)

It has N edges. A nonempty rectangle L times J in this graph
specifies the partial bijection in L on X, active on all t in J,
and leaves Y unchanged. This is precisely Q137 with the right
shore (t,t). Rectangles need not be disjoint; different rectangles
at the same t need not use the same partial map. They must agree
where they overlap. A union of charge W=sum(|L|+|J|) is rendered
by Q137 Sections 3-5. Its intermediate copy space, conjugated
translations, discrepancy repairs and [Q24 Section 2](../orbit-copies.md)
assembly are dependencies of **this** rendering. We use its
synthesis from a cover, not a discovery claim at arbitrary
incidence. In particular with fixed rational 0<lambda<=1/8 and
W<=poly(n) N 2^(-lambda n), the central price has the Q137
saving. An arbitrary C need not have a *polynomial* source:
the synthesis proof uses only the permutation and cover, and
its evenness is needed at final assembly. See below.

A convenient fully concrete choice throughout is a=floor(n/2),
b=n-a, prefix length l=floor(b/2), tail length m=b-l,
lambda=1/16. More generally use a>=lambda n, m>=lambda n with
a,m linear in n. We require an extra spare in the controlled
gates below; for large n the tail has at least three bits.

## 2. First construction: a linear search for new charts

Write y=(p,z), with l prefix bits and m tail bits. The following
families are sufficient; they can be different at the two ends.
Use triangular maps on the prefix and a translation of the tail:

    p'_j = p_j + H_(x,j)(p_1,...,p_(j-1)),
    z'   = z   + K_x(p).                                        (4)

All additions in this section are over F2. Use **original** inputs
on the right. Every H and K table entry is a free bit. Extra
linear equations or restrictions to public linear dictionaries
are possible when the hidden maps obey them. For the simplest
component proof use all entries free.

Build (2)'s first equality for all N records as a binary linear
system in entries of the two collections of tables. Each bit
is a two-variable equation with a known right side, even at a
repeated value of u or x. Solve with fixed pivots and deterministic
free-variable choices. A solution is necessarily a collection of
permutations by triangularity. It gives

    C' = B' P (A')^(-1).

This fixes its second input pointwise on the output; bijectivity
then makes every slice a permutation of X. The cost of this test
and synthesis from a table is poly(N); **no** promise of a unique
solution, or test for uniqueness of hidden gates, is used.

Print the tail updates first, then prefix bits in reverse order.
For every x and appropriate original prefix, a set table bit is a
mixed-polarity controlled flip, with spare wires. Use the positive
borrowed-bit implementation of Q24 Section 1. Both outer maps
combined cost at most

    poly(n) R 2^l = poly(n) N/2^m.                              (5)

The inverse just reverses a word. The graph of P in literal
coordinates need never be covered.

### 2.1 Coordinate agreement for different solutions

For any p' of length l make a bipartite graph D_(p') on two
copies of X. For every x and every z', insert the edge x--u
where C'(x,p',z')=(u,p',z'). Use all components, not just
a largest one. Every component has the same number of left
and right vertices, since each z' gives a perfect matching.

**Lemma.** On input ports (p',z') and one component D, *all*
other solutions have the same change of port throughout D.
Explicitly, compare with A,B in (1). For every x in the left
shore of D and u in its right shore there is one pair
(p_D,c_D) with

    A_x (A'_x)^(-1)(p',z') = B_u (B'_u)^(-1)(p',z')
                            = (p_D,z'+c_D)                     (6)

for every z'. Although only one z' might induce a particular
edge, the assertion holds for all of them.

Indeed (4) is closed under composition and inverse. At fixed
p' both the output prefix and the added vector are independent
of z'. Equality at one edge of D gives equality of these two
parameters, not just the value at that point. Propagate along
paths. This also proves the statement when D is a single
matching edge. For each x the map p' -> hidden prefix p_D is
a bijection. The symmetric argument starting at the hidden
solution shows that the pairs (prefix, component) correspond
bijectively in the two descriptions, with the same shores:
an extra edge connecting out on the hidden side would pull
back, by the inverse of the local translation at its endpoint,
to an edge connecting out in D_(p').

### 2.2 Cover accounting and deterministic discovery

In the chosen solution process separately every (p',D).
The left vertices of its incidence graph are pairs (x,u)
in the corresponding shores and the right vertices are z'.
A local cover is also a valid global cover: use (p',z') as
the full right label. Only **after merging all lists** apply
Q137 once on the entire C'. We do not synthesize and pay a
separate N-sized assembly at every component.

By (6) each graph searched is literally a restriction of the
hidden central incidence graph up to a bijection of its right
vertices. Thus any witness consisting of *local* covers with
total charge W_loc transfers with the same total charge.
For a certificate that the compiler can find them use either:

* in each hidden local graph a cover of the stated price with
  both vertex incidences bounded by fixed constants, or
* in each local graph at most N^c maximal nonempty rectangles
  for a fixed c, with no bound on incidences in the cheap covers.

In the first case enumerate intersections up to the Q137
set-pairs bound; in the second use the capped intersection
queue of Q137 Section 2. Include singletons. Apply minimum-degree
deletion and greedy covering on each local graph, with deterministic
ties. These procedures give

    W_found <= 2(1+ln N) W_loc.                                 (7)

This uses that all maximal rectangles of each *local* graph
are considered, not that every optimal subrectangle was enumerated.
The number of graphs, vertices, iteration steps and candidates
is polynomial in N at fixed caps. One can try both searches;
always verify the actual emitted covers. The assertions are
sufficient, not necessary tests.

Here is a useful bound starting from one hidden global union.
For a rectangle L times J of (3) and each represented prefix p
write J_p for the corresponding tail list. Let k_p(L) count the
components of the hidden D_p containing at least one pair in L.
All pairs in L lie inside components because J_p is nonempty.
Split L by these components and use J_p at every nonempty part.
The exact resulting charge for this rectangle is

    #{p:J_p nonempty} |L| + sum_(p:J_p nonempty) k_p(L) |J_p|.  (8)

At any one local graph a rectangle contributes at most one
piece, so a bounded-incidence witness stays bounded-incidence.
If each D_p has <=K components then W_loc<=max(2^l,K) W.
The more precise (8) often avoids this worst case. The new
charge measures a *sequence* of cheap maps, not a claim that
the union of the original endpoint edges is cheap.

For instance l=0 allows completely arbitrary row translations
on all b bits. With the transition graph connected, the
discovered center differs from the hidden one only by a single
right-shore translation, so there is no cover loss at all.
With many components, small k_p(L) for the actual useful
rectangles suffices. For l>0, if every D_p is connected then
(6) gives a common permutation on **all** t. Search the one
unsplit central graph too; it inherits any hidden global
cover and its discovery certificate at no loss. The stronger
connectivity requirement is not needed for (7).

### 2.3 More general dependence and overlapping search regions

The following variant uses a feature of the linear system not
captured by counting connected components. Admit a prescribed
list of Boolean functions of the earlier inputs for each target,
and affine parameters multiplying those functions. Require every
choice to be triangular and cheaply implementable. For example
allow **an arbitrary unit lower triangular affine transformation
of the m tail bits per (x,p)** in (4). A controlled linear term
uses at most one extra control and has a spare, so (5) remains
valid. The corresponding terms in (2) are still linear in
unknowns. Equation (6) does not follow from a single edge now.

After choosing a solution, compute a basis of differences of
solutions by ordinary elimination. For each x,t record the vector

    sig(x,t) = ( delta A_x ((A'_x)^(-1) t) )_(delta in basis).

Here delta A denotes the difference of the two bit *outputs*
at the given input, not a group quotient. At a fixed t the
chosen outputs coincide. Hence sig(x,t)=sig(x',t) if and only
if the two changes of port agree there for **every** solution.
These signatures are deterministic functions of P and the fixed
dictionary; the empty basis is allowed.

A window consists of any X0 subset of X and T0 subset of Y
where for each t in T0 the signature is independent of x in
X0. This test is polynomial time. For nonempty X0 its right
vertices have a common injection into hidden ports, namely the
restriction of the change at one x. The graph on
(x,u) in X0 times X versus t in T0 is exactly the corresponding
hidden restriction up to that injection. It is not necessary
that the *same* injection apply on two windows or that the
windows be disjoint.

For example, enumerate every prefix cylinder T0 and partition
X by signature strings restricted to this cylinder. Also one
can enumerate all X0 generated by a fixed number of named
rows, taking their full agreement set on Y and adding all rows
agreeing on it. A polynomial list of any verified windows works.
For each, add the locally discovered maximal rectangles to a
**common** list of candidates, and include global singletons.
Greedy deletion and covering on the global graph now achieve
the same harmonic factor times the best cover by subrectangles
of these candidates. To prove this, if m0 uncovered edges remain,
charge them to one occurrence each in that best cover. Some
candidate contains a subrectangle of uncovered-edge density
>=m0/W_best. Its deletion sweep achieves half this density
as in Q137. The proof does not sum local optima over all the
windows. A valid witness may use very few of the searched
windows and may cover a pair several times. This is one use of
Boolean union that would not follow from a parity rendering.

## 3. Alternative: synthesize around an issued center

Here is a different way to remove the unknown outer charts.
We need just the center permutation table in a **common port
coordinate**, rather than a description of its surrounding maps.
There is no requirement that M_t and M_t' differ at every x.

For concreteness let G be (4) at one x with the optional
unit lower triangular tail action in Section 2.3. G is a
group: prefix automorphisms compose, and conditional tail maps
compose in the same triangular affine group, reindexing prefix
addresses by a permutation. It preserves the binary prefix
tree on Y. Generators may be taken to be the individual
prefix flips conditioned on an earlier prefix, and the tail
NOTs and lower CNOTs conditioned on a complete prefix.
For the latter, lower elementary matrices generate all unit
lower triangular matrices by elimination. All counts including
expanding a recovered G element are within (5) for R copies:
read its prefix action from the table, and its tail constants
and coefficients at zero and the m unit vectors at each prefix.
Apply the original-prefix operations in the order specified
above (descending target index for direct triangular formulas).
No word in subgroup generators returned by a search has to be
expanded. A product at a given x may have many equivalent
spellings.

### 3.1 Finding the charts by simultaneous matching

Given P and a proposed C, solve exactly whether (1) holds with
A_x,B_u in G, and produce such maps if it does. Act on graph
records (x,y,u,v) by

    (x,y,u,v) -> (x,A_x y,u,B_u v).

The group is the direct product of 2R copies of G. On the N^2
records take the Boolean colors [P(x,y)=(u,v)] and
[C(x,y)=(u,v)]. Find a group element carrying the first coloring
to the second. The resulting equality is C A = B P. This uses
the full graph, not separate consistency on a few chosen fibers.

Here is a self-contained polynomial procedure for this matching.
Represent the group faithfully on the 2R disjoint marked copies
of the binary prefix tree on Y; only leaves need permutation
arrays. On records with fixed (x,u) it also preserves the
prefix tree in the order y then v. Use a fixed order extending
the parent-before-child order of nodes.

* Lists of generators of any subgroup can be shortened to at
  most the number of internal nodes of the faithful forest.
  At a node record the interchange bit of its two child subtrees.
  An element zero at all earlier nodes fixes that node. With
  two elements whose first nonzero is there, multiplication
  clears this bit and preserves the earlier zeroes. Process
  each generator against the stored first-nonzero pivots until
  it vanishes or occupies a new pivot. Replacing a generator
  by its product with a retained one preserves the generated
  subgroup. This reduction compresses a generating list; it
  does not purport to decide membership using just the pivots.
* For an invariant record set and coset gH, seek the subcoset
  satisfying the color conditions there. A nonempty answer is
  a coset of the subgroup of H preserving the first colors
  there: two successful elements differ on the right by such
  a permutation and conversely. Work through fixed (x,u) blocks
  one at a time, keeping that coset. Empty and one-record
  invariant sets are trivial.
* Within a block split at the next binary digit. At the current
  node H preserves the parent set. The subgroup H0 fixing both
  children has index one or two, since the child action is a
  homomorphism to a two-element group. With a swapping generator
  s, use representatives 1,s and for every original generator
  h and its inverse and each representative r form
  r h rep(r h)^(-1). Here rep chooses by child action.
  These generate H0 by inserting the successive representatives
  along a word with final representative 1. Compress the list.
  For each resulting coset of H0, solve the two children in
  sequence, updating the coset after the first child. Every
  subgroup so obtained preserves both child sets.
* If two branches succeed with representatives g1,g2, keep
  g1 and combine their subgroup generators and g1^(-1)g2.
  They all preserve the first colors there and generate the
  full required subgroup since the union of the two answers
  is exactly the set of successes. Empty branches add nothing.

Each split has at most four recursive child calls, to depth
2b; even 4^(2b) is polynomial in N. The generator lists,
the number of blocks and the work per node are polynomial as
well. No large permutation group search oracle or general graph
isomorphism algorithm is being invoked.

### 3.2 Which part of a candidate issuance must compare?

Suppose a private procedure on a source finds (1) with these
outer groups and a center whose graph (3) admits the Q137
discovery and price bounds. It can discard both outer factors
and all cover choices. Even the indexing t of the center can
be normalized up to a common element of G as follows.

Compute a canonical coloring of the binary port tree with leaf
colors equal to the full tables M_t. For unrestricted prefix
flips and **translations only** on the tail, minimize the ordered
list at each tail block over the S/2^l possible translations,
then recursively sort the two children at each prefix node.
These operations realize exactly the available independent
choices, with fixed ties. For unit lower triangular affine tails,
use the following general version instead. Starting with the
full group, compute a canonical list and the coset of choices
attaining it. At each binary split branch on the child action
as in Section 3.1; within each branch canonize the two children
in sequence, restricting to the retained coset after each child.
Choose the lexicographically smaller resulting concatenation,
merging the successful cosets on a tie by the same stabilizer
rule. More explicitly the list at ordered positions z is
color(g z) for g in the candidate coset, so two minimizers
differ on the right by a permutation preserving the resulting
list. Induct on the depth. This uses at most 4^b calls and
returns the same list on a G-orbit. Applying a single common
H to the ports conjugates C by (x,t)->(x,H(t)) and preserves
(1) by replacing both A and B on the left by this action. It
also just relabels the right shore of (3).

From the normalized table, use Section 3.1 on the actual endpoint,
obtain deterministic outer maps, and discover and synthesize the
center. Therefore **only the ordered canonical list** needs to
be compared (plus any other released fields). The private
witnesses, the unnormalized list and the original source need
not be supplied as public data to execute the word. This is a
postprocessing statement, not an indistinguishability assumption.
It allows, for example, different source algorithms returning
different G-reindexings of one list on every tape. Those give
identical words. It gives no comparison if the normalized lists
still vary arbitrarily with the spelling.

There is also a variant useful when a cheap **product** of
centers, not their product table, is available. Label each t
by the tuple of all slice permutations in their fixed time
order and canonize once, not separately per layer. Match the
table product against P, and use deterministic Q137 discovery
on each layer. The sum of the printed lengths counts; evenness
of individual layers can be handled as in Section 7. The proof
compares the canonical **tuple** here, not just the composite
permutation. This is a genuine relaxation of the output format,
not a reason why a hidden path already has a comparable law.

## 4. Finding a center from the endpoint

### 4.1 A common anchor reveals a selector

Fix any x0. Under (1) the observed row y -> first(P(x0,y))
is t -> M_t(x0) reindexed by A_(x0). Assume, for instance,
that the middle actions are drawn from a known collection
where **evaluation at x0 distinguishes the actions**. We may
instead try any polynomial list of such decoders with fixed ties.
For each y the observation names the entire action, not the
port. Construct the resulting center table and run Section 3.1.
On the true decoder this succeeds: changing t everywhere by
A_(x0)^(-1) makes that outer map the identity, and still puts
all outer maps in G. The compiler does not need the reindexing.

One example is M_t(x)=x+f(t), with f an arbitrary table into
X and no injectivity or frequency promise. There need not be
few distinct actions here. For each t use equality on t to
control the required NOTs on X, price poly(n) S. More generally
allow M_t=J_(f(t)) for a list of specified positive words on
X with distinct anchor outputs. Control each gate by the entire
t-test, using a spare of X at a>=5, at cost poly(n) times the
sum of the selected word lengths over t. This permits many
products chosen by the same hidden address. Discovery is by
the anchor, not by recognizing a spelling of an individual
permutation. The selected words come from the public decoder.
Alternatively use the discovery and cost checks for (3).

### 4.2 No known actions, partial coincidences allowed

Here is a test with no supplied list of middle actions. Split Y
into anchor classes by first(P(x0,y)). Discard the empty classes
and let the rest be T_1,...,T_q. For each x,u form the observed
set

    D_(x,u) = { y : first(P(x,y))=u }.

Fix a constant c>=1. Consider unions of <=c different T_i,
including empty. For a given D_(x,u), if exactly one such union
is equivalent under G to D_(x,u), use it as the set of ports
where the proposed center sends x to u. Test equivalence by the
one-tree version of Section 3.1 on membership bits. Require
consistent partitions and a permutation on X at every port.
Finally verify by Section 3.1 on the full table. Runtime is
poly_c(N). No validity is inferred from individual orbit tests.

A sufficient hypothesis for success is (1), with the following
properties of its hidden center:

* The nonempty classes of t by M_t(x0) distinguish the actions.
* For every x,u the set of t giving that pair is a union of
  <=c classes, and this union is the only one of that size
  bound in its G-orbit among the candidate unions.

Indeed change the common naming by A_(x0)^(-1) as before.
Each D_(x,u) is then the corresponding union transported by
a row element of G. The tests identify it exactly. In particular
the unknown M_t need not be described in the input, or be
locally computable from a prescribed action library. The direct
central charge using one full X-list per anchor class is
q R + S. Use a power-saving bound on this expression, an
actually successful cheaper rendering, or Section 5 below.

A simple sufficient subcase is that the nonempty anchor classes
have different sizes and distinct actions have disjoint graphs
on X. Then c=1 suffices and q(q+1)/2<=S. This already permits
q exponential in n, an unbounded number of occurrences of the
same action, and arbitrary unknown actions with this property.
More generally, unique subset sums through c imply the required
orbit uniqueness, since the maps preserve size. The orbit test
can resolve some equal-size cases too.

### 4.3 Many cheap factors

For an example with a literal time-ordered sequence, let the
anchor value be a codeword w and let a public decoder send w
to a list of l0 permutations of X with product J_w. Only the
product needs distinctive anchor outputs. The input need not
supply any intermediate port maps. Given the recovered w(t),
one can implement each j-th layer by **grouping all t with
equal j-th action**. With q_j different actions, a full cover
costs q_j R+S at that layer, even if the number of different
complete paths is large. The action tables are enough. Every
factor preserves t and the charts are used exactly once on
either exterior end. If q_j R+S is too big, the factor itself
may admit a cheaper union or the partial version below. The
decoder's running time, number of identifiers and available
representations are charged; there is no assumption that an
arbitrary word reveals such a code.

## 5. A different issuer output: prioritized partial layers

This extension applies also without a port factorization.
Use a *fixed common pair of coordinate cuts*, as in Q137,
or just the cut of (3). For simplicity use matched banks in
this statement. Assume both banks have at least lambda n-O(1)
bits and take the short prefix inside the first bank. Let a
desired even permutation be specified in the **inverse**
direction by a list of L layers:

* A layer is any partial bijection from sources to outputs,
  presented by a union of product rectangles of Q137 with
  consistent edges *within that layer*. Overlaps are arbitrary.
* At each output choose the source in the **first** layer
  reaching it. A later source for that output need not be
  correct. Assume the resulting total map really is the
  desired inverse (verify on the table). Identity may be used
  as a last layer of cost R+S in the matched cut.

For L=poly(n) and total charge W<=poly(n) N 2^(-lambda n),
this still gives the Q137 price. In particular there is no
need to cover the fixed points at all when covering the moved
edges of a permutation. Nor must the difference of two output
domains admit a cheap cover. This is not the usual Boolean
union of conflicting edges.

### 5.1 Copy-only flags

Use Q137 Sections 3-4 at an output prefix i. The aligned
copy region has B=the least power of two >=4n+12 prefix
labels (enlarge by a constant factor for extra named helpers).
All ideal copy actions are independent for each suffix y.
For each layer we first need a triple on three *copy* labels
at y gated by whether (i,y) is in its output domain, including
sources that will be discarded. For each rectangle restrict
its output to prefix i, project to the suffix, and test that
product of the two output lists. No input filter is made.
Operate a cycle of length p on copy labels at this suffix
when the product test is true. This costs poly(n) times the
two list lengths, not their product: the individual membership
tests are disjoint-point sums (one cycle per matching literal
value), and their conjunction controls a triple by the
one-point-intersection commutator. More explicitly use the
two tests on triples (a,b,c) and (a,d,e) to get (a,b,d);
by renaming, every copy triple is available. If desired avoid
odd copy cycles by implementing two identical p-cycles on
disjoint labels, an even permutation expressible by O(p)
triples (pair the transpositions). Thus only constantly more
copy labels than Q137 are needed. A literal equality with
specified copy positions can use the omitted-fully-controlled
convention of Q137, with polynomially many discrepancies per
unit of cost. The untested bank supplies spares on the two
individual membership tests. Empty restrictions are skipped.

Sweeping gives the incidence count modulo p. To test its
residue t, conjugate (a,b,c) with a on the first cycle and
b,c outside it; commute with (a_t,d,e), with a_t the t-th
successor of a. Use fresh fixed b,c,d,e off the two cycles.
There is one shared point exactly at residue t, and the result
is a known triple there, identity otherwise. Relabel to a
common triple. Use all nonzero residues and p=2,...,2n+2 as
in Q137: discard redundant rectangles *within* a layer first,
so there are at most N and the lcm exceeds N. This supplies
a copy-only hit flag on the **full** output domain. Fixed
copy permutations act on the prefix alone. NOT is inverse
and a constant triple; AND uses a commutator, and OR uses
the two flags minus their product in the exponent of the same
triple. Balanced trees therefore give, for each index j,

    choose_j = hit_j AND (AND_(k<j) NOT hit_k),

by a polynomial number of copies of the sweeps for L=poly(n).
The same construction works for any prescribed fan-in-two
depth-O(log n) Boolean selection formulas on domain flags,
if exactly one valid layer is selected at every output.

### 5.2 Gate a transport, not its individual occurrences

Now build the ordinary Q137 transport V_j for the j-th layer
at prefix i, with one common region for all layers at i.
For this transport only, drop sources in the region. Reserve
a primary copy c and two spare copies a,b that V_j never
touches. In the ideal implementation V_j sends c_y to the
source s_j(y) if present outside the region, and leaves c_y
fixed otherwise. The per-layer partial matching property
suffices for this statement. The sweeps are **not** concatenated
on the raw conflicting sources.

Conjugate the copy triple (c,a,b) gated by choose_j by V_j.
It is identity off that selection and equals (s_j(y),a_y,b_y)
on chosen outputs with a retained source. At a selected but
discarded source it is (c_y,a_y,b_y). Thus on all retained
outputs the product of the conjugates sends primary a_y to
the selected source, orienting the triple by inversion if
necessary. Ideal selected sources are distinct by the final
permutation test; distinct suffixes use distinct copy sets.
Unselected uses of the same source have canceled **before**
these conjugates are multiplied.

Use Q137's m0=floor(lambda n/3) prefix bits. Choose the aligned
region by minimizing discarded **selected** sources separately
for each output prefix. Their total is <=B N/2^m0. There is no
need to pay for all sources of all the rejected layers. Hamming
errors and gate count over all transports and copy tests are
at most poly(n,L) 2^m0 W, by two-sided invariance of permutation
disagreement, also for the recomputed guards and inverses.
Conjugating suffix flips, repairing the even discrepancies,
and Q24 assembly now apply exactly as in Q137 Section 5.
For clarity, the transported conjugated flip for a suffix bit
has at most 4 B N/2^m0 + poly(n,L) 2^m0 W discrepancies.
Each true conjugate on the large dimensions is even. Sparse
repair gives exact inputs to that assembly, not merely a
collection of approximate trials.

### 5.3 An explicit overlap pattern

On X=(j,b0) with b0 one bit, give every j an arbitrary subset
D_j of [k], and every port t a subset E_t. Flip b0 iff
D_j intersects E_t. The active partial graph is a union of
the k rectangles

    { ((j,b0),(j,b0+1)) : l in D_j }  times  { t : l in E_t }.

Here b0 ranges over both values; the sum of charges is <=k(R+S).
Identity is the fallback. No disjointization by a first common
element is needed. The flip is once even if two or more elements
are common. For a given central table this can also be found
without sets D,E under Q137's local discovery conditions on
the moved graph; alternatively its actual lists can be computed
by a public decoder. For products use a fresh representation of
each controlled permutation and account for all occurrences.
For comparisons one cannot simply publish arbitrary private
D,E choices: either rediscover the lists from the canonical
data or prove comparison of what is actually printed.

### 5.4 Discovering an exception layer from the endpoint

In (3), count the t's for each (x,u). When there is a strict
majority u for each x, these choices form a permutation J of X:
two different x cannot each use the same u on more than half
the ports since a common t would exist. The counts can in fact
be computed before changing the charts, since A_x just permutes
the incoming ports and B_u leaves u fixed. Take the exceptional
partial layer consisting of all edges with u!=J(x). Run the
cover search on these edges only and follow by the full product
J times identity on Y, of charge R+S. The partial layer is a
restriction of the true map and not required to be surjective.

The alignment lemma and (8) apply to the **exceptional** cover:
use the components of the *full* graphs D_p, then restrict to
the exceptional incidence edges for discovery. In particular
this never asks for a decomposition of the complement of the
exceptions. These assertions also work with any prescribed
or deterministically tried J if there is no majority; only
the inference of J used the majority. Verify the resulting
prioritized map at every port before assembly.

## 6. Consequences for constructive issuers

There are two distinct relaxations here.

1. For (1), an issuer can produce **a proposed ordered middle
   action up to a common port renaming**, or a tuple as in
   Section 3.2. The compiler canonizes that object, reconstructs
   the exterior action from P, and finds the central covers.
   If a private construction generates witnesses with one
   canonical object across spellings, the witnesses and all
   disagreements inside the orbit disappear. Equivalently a
   proved comparison of the canonical data suffices, not one
   of every conditional row permutation. This does not allow
   publishing the original private list in parallel.
2. More generally, suppose a proved comparable procedure gives
   a cheap **proposal word** U, not necessarily even close in
   the number of incorrect point images. Compute the residual
   P U^(-1) from the endpoint and U. It suffices to find a
   cheap cover of just its **moved edges**; print that layer
   over identity by Section 5, followed in time order after U.
   Or use any other deterministic successful prioritized
   construction of that residual. Equivalently, given a common
   proposed central action, use the same procedure inside (1).
   The repair can touch a constant fraction of the table or
   more. Its cost is measured by the discovered lists, not by
   Hamming distance. A bad-cover flag, the residual, all chart
   choices, corrections and padding are functions of the
   endpoint and the comparable record. In particular the
   comparison need not be conditioned on discovery succeeding.

As an example of the latter distinction, let there be two
nonempty large subsets J_1,J_2 of the ports with nonempty
intersection, and one fixed involution of X. A proposal missing
that involution on J_1 union J_2 can require changes at order N
points but two active rectangles suffice (restrict the involution
to the moved x). The complement need not be given. More general
examples use Section 5.3 with different tests for different j.

These relaxations are **not** by themselves a repair of
[the earlier publication](error-attachment.md). Equation (6)
there compares the programmed laws, not an honest proposal
independent of the selected slot. To use the second relaxation
one first needs an actually comparable proposal, including its
public data; to use the first one needs a factored permutation
and a proof that its canonical middle actions compare. In
particular, arithmetic errors of small magnitude are not an
output-domain selection rule. No premise about a sampler has
been introduced.

## 7. Cost, checks and open step

Use a fixed polynomial number of central layers, or a separately
verified bound on their *total* actual rendered length. For
each polynomial list of prioritized layers Section 5 uses at
most a polynomial number of filter copies. At charge
<=poly(n) N 2^(-lambda n), m0=floor(lambda n/3) and
d0=floor(m0/100), Q137 and Q24 give the unpadded bound

    poly(n) ( N/2^d0 + 2^(28 d0) N/2^floor(m0/2) ).

The second exponent also saves more than lambda n/1000 for
large n, as does (5). With n>=4 every input permutation and
both exterior words are even, hence so is their single central
product. If individual known center layers are odd, first
postcompose each odd one by a fixed transposition of two points.
For a prioritized layer graph this merely changes the answers
at two output labels: add their two true new singleton edges
as a higher-priority layer. Now render even maps. Their product
differs from the requested central product at no more than twice
the number of odd layers by two-sided invariance. Compute this
residual, which is even, and repair it exactly by Q24 paired
swaps and triples. This costs poly(n) per layer without adding
a wire. The same maneuver works with a complete cover as the
lower-priority list. Parity correction is not an implicit use
of a single odd operation on n wires.

For fixed schedules and bounds the search and all verifications
use poly(N,s) work. Fix every ordering, tie, branch cap and
start-up convention. Test the final word against P on every
point. With eps=lambda/1000 use public gate length
max(s(n)+6,2^floor((1-eps)n)) eventually and reserve at least
six surplus symbols. Explicitly charge 2+3 ceil(log2(n+1))
bits per positive label. For a bit-count target divide the
exponential gate budget by this quantity and floor before
the maximum; slack persists. Use the five-gate odd identity
X_a CX_ab X_a CX_ab X_b (control a), and doubled NOTs. For
bounded small n>=2 enumerate a canonical shortest word and pad
to s(n)+6; for n=0 use empty, for n=1 use empty or NOT by
endpoint (the ordinary parity exception). On any failed
verification outside the covered class use the padded source
for correctness only. For a proposed general probabilistic
issuer the probability of such fallback must be negligible
on every spelling, or its entire law must be compared separately.
The deterministic passing regimes have no such event.
A proof of one-call comparison at all enlarged poly(N) sizes
passes to polynomially many independent calls by replacing
one full record at a time, keeping both sources. Endpoint-only
results give equality even for unequal lengths. No public seed
or residual is free advice.

**Boundary checks by construction.** Identity has a valid empty
exception layer. With repeated hits the unfiltered first sweep
can return the starting point; the modular tests are therefore
needed. With two layers even a conflicting second occurrence
at an already chosen output contributes the identity after
gating. With a one-edge port component, (6) of Section 2.1
uses equality at a single tail value, so the extension there
to affine tails must use signatures, not translations. With
one anchor class there need not be any constraint on the
order of its ports. The transporter accepts a coset of choices
and requires no trivial stabilizer. All of these are analytic
checks, not security tests.

**First remaining step.** Extract sufficiently cheap central
actions or comparable canonical data for arbitrary short sources.
The linear search is complete for (4)'s alignment equations;
it does not force the resulting incidence graph to have a
cheap union. The transporter is complete *given* a center and
the stated groups; arbitrary products of alternating maps do
not supply that center, a distinguishing anchor, or a small
list of such candidates. Q138 concerns a single chart in a
fixed family. Here even the independent per-row translations
give S^R possible exterior maps; we solve simultaneous
constraints instead of assuming the witness appears in a
fixed list. This distinction is not a coverage proof for all
short endpoints, including those in Q138.

## 8. Many stages with different intermediate names

There is a further distinction between a *path* rendering and
the single-center use of (1). The matching algorithm in Section
3.1 actually works with **any** named permutation Q instead of
a port-preserving C. The two exterior groups may be different
subgroups of the specified form, with different wire cuts and
even different port lengths. In that case the record split
order is the exterior input port bits followed by the exterior
output port bits (fix the two exterior bank names first). The
depth is <=2n. We give two rules for using this observation.

Fix L=poly(n) and a schedule of cuts. Let L_i be the true
successive permutations, so P=L_L ... L_1. Suppose the
algorithm can deterministically render each *normalized*
transition by discovery, a public decoder or priority layers.
One sufficient source of such transitions is the Q137 cover
criterion on each one, under actions that relabel the two
banks separately at each end. Such actions just permute the
two vertex lists of the graph and preserve its incidences.
Different transitions can use different cuts. A group at an
intermediate boundary may preserve the required banks of
both neighboring cuts; otherwise check the rendering after
normalization. In the statements below the group elements
need only be cheap to manipulate as permutation tables; only
the two exterior corrections must themselves be printed.
Use prefix-tree groups with polynomially listed generators.
Products on disjoint banks preserve a prefix order by putting
one bank before the other.

**Coherent intermediate names.** Let H_i act on the labels
at boundary i. Take a single group variable h_i per boundary.
Canonize all record colorings

    [ L_i(x)=y ]  on (i,x,y)

under (i,x,y) -> (i,h_(i-1)(x),h_i(y)). Use the minimum-list
recursion of Section 3.2, processing the L blocks in fixed
order and retaining the minimizing coset between blocks.
Faithful generators use L+1 disjoint marked forests. Within
a block each side has its own fixed bit order respected by
that boundary's group. This takes polynomial work even
when L grows. Indeed the recursion tree estimate is **added**
over the L blocks because the entire tied set of choices is
passed to the next block as one coset.

The resulting normalized maps Q_i have the form
h_i L_i h_(i-1)^(-1) for a simultaneous choice (inverting
the minimizing group element if needed). Thus their product
is h_L P h_0^(-1). Section 3.1 can find matching exterior
maps without releasing any h_i. If h_0,h_L are trivial no
matching is needed. A private publisher can discard the
intermediate names before computing any gates. It suffices
to compare the canonical **layered record**. This construction
does not allow normalizing different edges of the path with
different copies of the *same* boundary variable.

**Independent names under a transport condition.** Now allow
the more substantial freedom to canonize each transition
separately. Let the independent normalizations satisfy

    Q_i = b_i L_i a_i^(-1),

where a_i and b_i are in specified input and output groups
of that transition. At join i put J_i equal to the group
generated by the allowed a_(i+1) and b_i. No assumption
that this generated group is small is necessary. Write

    R_i = Q_i ... Q_1,      S_i = Q_L ... Q_(i+1),     Q = R_L.

Use two efficiently matched and printable exterior groups
E_in,E_out as in Section 3.1, with a_1 in E_in and b_L
in E_out. Suppose there is a cut k between 0 and L-1 such
that

    R_i^(-1) J_i R_i <= E_in        for 1<=i<=k,
    S_i J_i S_i^(-1) <= E_out       for k<i<L.                   (9)

This is a sufficient condition for printing only the Q_i and
two **newly discovered** exterior maps. In fact

    P = b_L^(-1) Q_L j_(L-1) Q_(L-1) ... j_1 Q_1 a_1,
    j_i = a_(i+1) b_i^(-1).

Move joins L-1 down to k+1 to the left of Q, in their original
order, and joins 1 up to k to the right, retaining the original
order there too. Their new factors are respectively
S_i j_i S_i^(-1) and R_i^(-1) j_i R_i. Equation (9) yields
P in E_out Q E_in. This proof uses neither commutativity nor
a promise that individually minimizing charts match at a
join. It is enough for the *actual* joins to obey these
inclusions as elements, or simply for the two-sided matching
test to succeed. The algorithm can test that last condition
directly. It need not verify subgroup hypotheses or receive
the join elements.

This gives a deterministic recognition rule too. Try a
polynomial public list of sequences of normalized templates,
with the templates themselves represented as known table
algorithms. For each, multiply the tables, match the two
ends against P, and use the rendered path on success. A family
of hidden factors in the respective local orbits of one such
sequence with (9) is covered, regardless of length of the
private spelling within s(n). All tie decisions are functions
of P. In particular the template product need not admit a
useful single-cover description. The search can also take
the templates from Section 4.3 when its observed selectors
determine them. The case L=1 has no join conditions. At L=2
one may put the single join on either side. An empty path
uses the identity.

With (9) the issuer output can instead be the **separate
orbit representatives** of the transitions, in the stated
order. Matching, rendering, parity adjustment and verification
depend only on those representatives and P. This version
allows a source-dependent pair of charts at *each* join without
having to compare its joint law. A proof comparing the actual
ordered representatives (or finding them from P) is still
needed. Without (9), successful matching or a coherent
canonical tuple, the product of separately canonized layers
need not equal P even up to cheap exterior charts.

**Why this is not the unrestricted path algorithm.** Taking
the hidden path of single gates gives cheap transitions but
can leave a different normalized schedule or incompatible
joins. Normalizing every gate to a common simple map is not
sufficient either: the products of the transported mismatches
must still be accounted for. The unresolved step for this
version is to produce a short comparable list with a valid
join rule, or a deterministic endpoint construction with
the same guarantee.
