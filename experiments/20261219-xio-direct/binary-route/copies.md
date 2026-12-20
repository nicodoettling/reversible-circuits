# Inside a component: align a free group action and batch equal shifts

20 December 2026. **Keep, partial. Author proof and independent
check.** Use [December B](../plan.md), N=2^n, literal positive
NOT, CNOT and two-control Toffoli with the usual distinct wires,
rightmost acts first. The object compared is the complete word
on the original wires for equal endpoint tables, not a uniform
word in a fiber. All decisions below use only the table and
public sizes. No security premise.

I find no blocking error in [Q24](../orbit-copies.md) (checked
SHA-256 19bdc7b5a00fb69a821492ff106129a48b83775a77197ab1eb305ca5fe3231a3)
or its D2.1 interface. The new result in Sections 2-5 charges
a type on u vertices **u divided by the power-of-two part of its
automorphism count**, instead of u, with a tradeoff in the number
of aligned input bits. It works even for a single large component.
It gives a constant-seed criterion with no maximum-component
factor in the type charge, but not a proof that a seed always
passes at the proposed Toffoli bound.

## 1. Checks on Q24 and D2.1

The old campaign inputs here are direct/orbits-v1.md (D2)
Sections 2-7 and direct/orbits-v2.md (D2.1), uncommitted in
campaign/xio-pairing-free-20261219 at base
1172f728be6dc00b0588a6f7540a22a2a9962d60, source directory in
the plan. Both rechecked digests agree with Q24 Section 2:

    3f1e63071ad744a2b9a65b4af16959ebdde7fece58c6053a8d34f06ec31afe14
    ad335878dd065a27d0e727c1314f495bdf8e1775463fc24ea79fac42fabf45a2

* Q24 (24.3) uses equality of the individual edge labels.
  Translating an entire row shows the offset does not depend on
  its inner coordinate. Changing the basis replaces each color
  by a common word in the old colors, and vice versa. Deleting
  colors splits each representative in the same way on every
  copy; even if some new types coincide, their one-copy sum
  only decreases.
* Decreasing block widths give the required aligned starts.
  During the offset step a flip of one inner bit ignores at
  least one other. During the outer permutation all inner bits
  are spare. A swap omitting j>=1 bits is exactly 2^j swaps,
  even though its path of elementary operations may temporarily
  visit other groups. Thus the remaining matching has even sign
  on the **combined** leftover set. The all-ones construction
  of a triple works for n=4 as well (two controls per flip);
  the two supports intersect only at the common point, while
  all other constituent swaps commute. An empty outer register
  needs no row permutation.
* For b_i independent, C(t)=P^(-1) T_(sum t_i b_i) P has no
  fixed point for t!=0. The least index c satisfies
  c(C(t)x)=c(x)+t. With L_in the aligned output basis and J0
  the per-suffix phase shift, R=P^(-1) L_in J0, so recovering
  P uses L_in J0 R^(-1). J0 needs a spare prefix bit, hence
  d>=2. No normalizer for any individual C_i is being assumed.
* In the pinned probe, the balanced output bit of the actual
  permutation Z defines a set of N/2 moved points. For a fixed
  one its partner is uniform on the other N/2-1; a color class
  has at most N/K-1 other points for K=2^floor(k/2). This gives
  the stated <=2N/K bad-context bound. At a good context no
  moved partner is in that color, even in a bad context. If
  the tested point a is fixed, the two commutators are
  (a Vb u) and (u a v) in D2 Section 3 notation; if moved
  they are trivial there. The final multiplication selects
  the moved case. At most sixteen points per bad context
  need be charged, including displaced partners. Pinning the
  other local bits uses the single-intersection commutator,
  not initialized wires. The phase comparisons use a balanced
  AND over D-1 alternatives, then disjoint concatenation over
  at most D indices, giving the D^3 factor.
* For bin size J=D^6, D2 Section 5's collision variance summed
  over thresholds is <=DN. Cauchy-Schwarz over <=DN/J terms
  gives DN/sqrt(J). In the inverse insertion sort the position
  is v+C_v, and C_v<=J-1-v, so the test from slot zero cannot
  wrap. Removing the at most two scheduled swaps at j=1 costs
  four points per bin. The remaining partner (0 1) commutes
  past every swap at j>=2 and cancels the j=0 operation, for
  at most two further points. Each threshold uses O(J^2)
  comparisons after expansion over local triples, and there
  are O(J^2) thresholds, as charged. Matching the missing
  block addresses in D2 Section 6 gives Q within the stated
  E=DN/sqrt(J)+6N/J of A=U R.
* In D2.1 let F_(i,a)=Q_(a+e_i) Q_a^(-1). In the ideal
  adjustment the rightmost block exchange takes a+e_i to
  e_i; the conjugated exchange then applies
  F_(i,a) F_(i,0)^(-1) on return. It applies the inverse
  on the reference block. After relabeling, this corrects
  the earlier suffix action F_(i,0) on exactly the desired
  nonzero destination. By induction the resulting suffix
  map is Q at each successive prefix, apart from block zero.
  The suffix controls have another prefix bit spare. Each
  adjustment uses W_i and its inverse, each within 2E of
  ideal. Bi-invariance charges 4E per adjustment even when
  block membership has changed. Include N/D for the reference
  block and E for Q versus A. The final residual for R is
  even since R and the emitted approximation are even; Q
  itself need not be even.

In particular with k=floor(lambda n), d=floor(k/100), D=2^d,
J=D^6, the total bound is

    poly(n) (N/D + D^28 N / 2^floor(k/2)).

Here E=O(N/D^2), d D E=O(d N/D) and floor(k/2)>=50d.
There is a linear exponent margin to 2^floor((1-lambda/200)n)
for fixed positive lambda. The completion from D2 Section 6
is used even though the old anchor assembly is not. All
checks and choices can be deterministic, including padding.

## 2. A type charge for internal repetition

Fix C=P^(-1) T_b P, b!=0. Color by C and a basis of a specified
ell-space L of input translations, and optionally by polynomially
many in N other specified permutations. Include inverse edges
when needed. Isomorphisms preserve each color. For each unrooted
component type U let G_U be its color automorphism group. Define

    a_U = largest power of two dividing |G_U|,
    W   = sum_U |U| / a_U.                                       (C1)

The action on U is free: a color isomorphism fixing a root fixes
all reachable points. Hence |G_U| divides |U|. Computing G_U
requires only trying each possible root image and following the
colors as in Q24, giving at most N permutations. In particular
W is a table statistic. The ordinary rooted count has denominator
|G_U| instead of a_U; (C1) does not assume the odd part is cheap.

**Lemma.** For integers k>=2 and ell>=3k there is deterministic
poly(N) generation of a word for C of length at most

    poly(n) (N/2^k + 2^k W).                                     (C2)

One can discard whole components of total size E0 in computing
W and add E0 to the price inside the parentheses. Thus W<=N/2^(2k)
and E0<=N/2^k suffice for the exact D2.1 interface with parameter
k. The two tests (24.4) and (C2) can be tried separately; neither
needs to be implied by the other at the same parameters.

**Counting fact.** Suppose a binary translation group of order
2^(n-r) in *some* coordinates commutes with every color. Then

    W <= 2^r.                                                    (C3)

For each representative U this group permutes the components,
and the stabilizer of U injects into G_U, since its action on
points is free. Its order is at most a_U. Thus at least
2^(n-r)/a_U copies of U occur. Multiply by |U| and sum. This
works for any free action of a group of power-of-two order.
The compiler does not need the common group or these coordinates.
In particular (C3) handles the case of few pointed classes
because of repetition **within** a component, with no bound
on the size of that component.

## 3. Proof of the lemma

Write R=2^k for this section. First combine the two kinds of
repetition. In G_U construct a subgroup Q_U of order
q_U=min(R,a_U). This is elementary with the explicit group
table. Starting with a 2-subgroup B of smaller size, let B act
by left multiplication on the left cosets gB. Their count is
even; non-singleton orbits have even size, and the fixed cosets
are exactly the normalizer cosets. Their number is therefore
even. In this quotient by B some nonidentity element is its
own inverse, by pairing inverse elements. Scan the group for
g outside B normalizing B with g^2 in B; B union gB doubles
the order. Iterate. Neither commutativity nor a special group
presentation is needed.

Process a type in bundles of R/q_U isomorphic copies. Using
the fixed color isomorphisms to a representative, Q_U acts
simultaneously on every copy and a binary translation group
acts on the copy index. Their direct product Q acts freely,
commutes with every color on the bundle, and has order R.
When q_U=R there are no leftovers. Otherwise the leftover
copies have total size <R |U|/a_U. Over all types set aside
at most R W+E0 points. They form complete rows and components.
There are at most N/2^ell processed bundles, since a component
contains a full L-row.

### Align Q at low cost

Choose input coordinates (z,v) with the ell low bits v giving L.
Elements of Q map rows by offsets as in Q24 (24.3). The
coordinate changes below are actual permutations; Q itself
is used only to compute tables, not invoked by an instruction.

In one Q-orbit of rows choose a base row. The stabilizer B
of that row injects into translations of v by evaluating at
v=0 (a fixed vertex forces identity). Write |B|=2^j. Use one
coset representative q_i per row, i on k-j bits. Globally
reorder the outer rows so each such orbit has an aligned block
of 2^(k-j) rows in this order; treat leftover rows as singletons.
Decreasing block sizes suffice. At each row remove the offset
of q_i from the base row. Use a linear change of v carrying the
image of B to the last j bits, the same change for this block.
The result is that points indexed by group elements q_i b_t
and by a free string w on ell-j bits have coordinates

    (block prefix, i, w, t),

where t is the j-bit translation of b_t in B. In particular
they are q_i b_t applied to the base point with labels (w,0)
in these coordinates. Left action on q_i b_t is regular and
independent of w. Now send (i,t) to the fixed k-bit name of
q_i b_t in Q, the **same naming for all row orbits of this
bundle**. Swap wires within the addressed block to put that
name in the last k positions. The other positions index the
Q-orbit of points. This is possible even for j=0 or j=k:
the ell-j bits w provide room, and no clean bits are needed.

The outer reordering and row offsets and linear changes use
poly(n) N/2^ell gates. For an addressed linear change use
elementary CNOTs and wire swaps controlled by the outer bits,
with another inner bit spare. Each addressed name permutation
is on k bits with ell-j other free bits; at most R string swaps
with the block prefix fixed suffice. Addressed wire swaps have
spares as well. Total alignment including its inverse therefore
costs at most poly(n) R N/2^ell. These bounds use only the
positive borrowed flip and path rules of Q24. An intermediate
control is on the block prefix, not on a wire being reordered.

### Batch the same right shift

Now on one bundle C maps a point orbit i to a point orbit i'
by

    (i,q) -> (i',q h_i),   q in Q,

because C commutes with the left action. The index map is an
involution; h_(i')=h_i^(-1). Orient each pair of distinct rows
by the smaller quotient index, and treat a fixed row separately.
Here a row means a Q-orbit on points, with k free low bits.
Group pairs by the bundle and the shift h on the first row;
group fixed rows separately by their shift. There are at most
2R groups per bundle. The local matching for each occurrence
of a group is the same table on R or 2R positions.

Reorder the outer n-k bits at cost poly(n) N/R, including
undoing. As in Q24, split the occurrence count of each group
into powers of two. For 2^p occurrences allocate one aligned
block of that many quotient rows per side of the matching,
in the same occurrence order on both sides. The unused rows
are singletons for this allocation. Every point set aside
earlier belongs to a complete k-bit row because the aligned
blocks of original rows were disjoint and no change was made
inside leftover rows. Thus the allocation fills the register.

For p>=1 each of the <=R transpositions in the matching is
one string swap omitting the p occurrence bits, which provide
a spare and repeat the whole action. For p=0 charge all <=2R
points to the residual. With at most n+1 powers per group
the cost and this additional residual size are bounded by

    poly(n) R^2 (number of bundles) <= poly(n) R^2 N/2^ell.

The combined residual matching is even because C is even and
all implemented replicated swaps have even sign. Implement it
by sparse even correction and undo the coordinate changes.
Since ell>=3k, the last display fits poly(n) N/R. This proves
(C2), with no efficiency claim about multiplication in Q and
no table of per-vertex arbitrary reindexings charged as free.
Every grouping, action, expansion and check is polynomial time
in N. All offsets, stabilizers, names and tables can be ordered
deterministically.

**Stronger corollary for few rooted types inside a component.**
In (C2) one can omit from W all terms with a_U>=R, because
each copy of such a type is already a whole bundle. In fact
it suffices that each nondiscarded component U have

    p_U = number of rooted types in U <= 2^(ell-k).

Indeed |U|=p_U |G_U| by the free automorphism action, and
2^ell divides |U| by the original L-rows. The power of two
dividing p_U is at most 2^(ell-k), so a_U>=2^k. Consequently
the cost is poly(n) (N/2^k+E0), with **no** other bound on
the number of different components, their sizes, or the odd
parts of their automorphism orders. Even without counting
automorphisms, one may just count the rooted types separately
in each component for this sufficient test. At equality the
divisibility still gives the full bundle. This is stronger
than bounding the total number of rooted types when many
large components have unrelated colors.

## 4. Fewer conditions on a constant seed

Use the seed graph, rooted relation and diagonal pair partition
of [orbits.md](orbits.md), Section 2. In particular H is the
computable space of translations preserving the rooted relation
and permuting its diagonal orbit classes. Write W0 for (C1)
on this seed, m for its maximum component size and h=dim H.
The seed includes C. For a space L<=H of dimension ell, call a
seed component free if no nonzero translation of L returns it
to itself. H acts on the set of components, so the union of
free components remains invariant after adjoining L.

**Transfer with the new charge.** After adding the L colors,
the free part has

    W_new <= 2^ell W0.                                           (C4)

In fact, for free seed components U,V every color isomorphism
U -> V extends to an isomorphism of their enlarged components.
Take a root x of U and its image y. The diagonal pair argument
in orbits.md gives equality of the two new rooted languages:
each loop has translation sum zero by freeness, so its terminal
pair lies in the same diagonal seed orbit as (x,y). Hence the
new isomorphism exists, and uniqueness forces it to restrict
to the specified map on U. In particular Aut(U) injects as
a group into the enlarged automorphism group by this extension:
products restrict correctly and extensions are unique. Each
enlarged component has size 2^ell |U|. Distinct enlarged types
cannot use the same free seed type. Combining these facts proves
(C4). Keep the seed colors through synthesis; they need not be
implemented as gates. Only C is being emitted.

Take ell=3k. A sufficient, directly checked seed criterion is

    W0 <= 2^(n-5k),      h >= log2(m)+4k.                          (C5)

Use Section 3 of orbits.md to select L by conditional expectation
of the sum of nonzero shift collision counts. The total nonfree
mass is at most

    N (2^(3k)-1)(m-1)/(2^h-1) <= N/2^k.

The inequality uses (2^(3k)-1)/(2^h-1)<=2^(3k-h).
Then (C4) gives W_new<=2^(n-2k) on the other components.
Apply (C2) with the nonfree part set aside. One can use the
actual mean collision count in place of m-1, or use the exact
stabilizer test (8) in orbits.md instead of a mass allowance.
Every selection, including the decision to accept an individual
b, takes poly(N) for a fixed number of seed colors. This is a
constant-seed algorithm, not an enumeration of ell-tuples.

**Asymmetric example of the numerical range.** Fix

    k=floor(n/50),    d=floor(k/100),    c=1/10000.

For a witness with <=(1+c)n Toffolis fill the outside pieces
up to t1<=floor(.06n) and t3<=floor((n-d)/2). This leaves
t2<=.4402n+O(1). The input translation dimension g can be
at least .88n; the output one is at least d. For a seed of
any fixed number of the allowed translations and conjugates
from the split in orbits.md Section 1, the common commuting
translation group in the middle coordinates gives, by (C3),

    W0<=2^(2t2)<=2^(.8804n+O(1)),
    m<=2^(t2+O(1))<=2^(.4402n+O(1)).

Thus h>=.53n suffices for (C5) eventually. This is the only
extra property of these seeds required here. In particular,
neither a lower bound on their component sizes nor equality
between rooted classes and cosets of the common group is used.
The old estimate using a product of the rooted count and m
would give exponent .8804+.4402 even **before** adjoining any
colors. The improvement applies as well if a seed with (C5)
is found directly without this split. More generally with the
same maximal third piece, t2<=n/2-t1+d/2+cn+O(1) when the
first piece is filled. The W0 budget therefore only needs
2t1>=5k+d+2cn+O(1) with sufficient rounding slack.

If a suitable ell-space is itself on a public list, (C3)
directly on the final graph only needs 2t2<=n-2k, without
the 3k transfer charge. These calculations are not a proof
that a large H follows from large g. In particular many
available translations in the middle coordinates need not
preserve the two observed seed partitions.

## 5. A connected example and limits

For k=floor(n/50), ell=3k, write x=(z,v) with v of length
ell and z of length m0=n-ell. Use L all translations of v.
Let g(v) have m0 coordinates: 1, the ell input bits, and
enough distinct squarefree quadratic monomials to fill the
remaining positions. This is possible for all sufficiently
large n. The vectors g(v) are nonzero and distinct and span
the z space: the monomials are linearly independent as functions,
by triangular evaluation on subset indicators. Set

    C0(z,v)=(z+g(v),v),
    F(z,v)=(z,v+f(z)),   f(z)=e_1 if z=0 and zero otherwise,
    C=F C0 F.

This really is a translation conjugate of a short reversible
map. For P0 keep v and z_1 fixed and add z_1 g_i(v) to z_i
for every i>=2. Then P0 is its own inverse and conjugates
the z_1 flip to C0. Use P=P0 F. Multi-controlled flips have
spares here and polynomial length. No particular linear
Toffoli budget for this example is claimed.

The graph for C0 is connected: translations can select any
v before a z step and restore the old v afterwards. F commutes
with all L translations, so the graph for C is also connected.
Thus S(C,L)=N. Yet in the first coordinates all z translations
are color automorphisms, giving W<=2^ell for C by conjugation
and (C3). In contrast no nonzero *ordinary* translation
(a,b) commutes with C. Its z displacement g(v+f(z)) would
have to be invariant under that translation, forcing
b=f(z+a)+f(z) at every z by injectivity. For a!=0 the right
side is nonconstant since m0>=2, and for a=0 it forces b=0.
This illustrates internal repetition at the same L, not a
separation from all other choices of L or all other methods.

**Conclusion.** The Q24 review, (C1)-(C5) and this restricted
algorithm are proved at author scope. Scan independent b as in
Q24, permitting different successful trials and different L.
With d passing independent b the exact words satisfy Section 1's
interface and hence the same eventual public length, no extra
wires, exact functionality on every tape and zero gap on the
passing class. Use Q24's verification, fallback and padding,
including the n=0,1 exceptions and d>=2, 6d+3<=n main branch.
Nothing about a spelling is used in choosing the successful
trial. **Unresolved:** prove a fixed-size seed meeting (C5)
or a comparable table condition for enough b from the split
alone. In particular (C2) still needs many aligned translation
bits to pay for the first row reindexing. A constant number
of colors with few rooted types by itself would not justify
charging that operation as short.
