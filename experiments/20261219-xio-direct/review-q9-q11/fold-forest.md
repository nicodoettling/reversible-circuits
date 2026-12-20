# Exponential fold lists and empirical completion of slices

20 December 2026. **Proved transfer and deterministic list
construction; unrestricted coverage not established.** Use
[December B](../plan.md), N=2^n, any fixed polynomial bound s,
same-wire positive NOT/CNOT/Toffoli, distinct wires, rightmost
acts first. No additional premises or experiments.

There are two changes. Use a forest of *one* chosen child per
parent, not a shallow formula for the Boolean product in Q113.
This permits list size a small fixed power of the domain. Spend
that width on actual slices of the folded answers: learn missing
entries of a table from a few of its rows and columns. The
guarantee below permits exponentially many hidden patches with
different coordinate changes, different operations and arbitrary
assignments to patches. There is no requirement of low degree,
an available basis for the patch functions, or even a globally
consistent operation for completing different rectangles.

## 1. Literal fold decoder

Let the domain at the leaf have size D=2^z, z<=n. The values at
all levels have n bits. Choose h<=z binary folds, using the
matrix rule of [Q113](../folded-lists.md) Section 2 or the scalar
choice of [Q115](../implicit-folds.md). At level l the lists are
of width <=q and each bit can be obtained as a conditional triple
of local patterns at literal price B on the required external
addresses. Pad by copies and allow an arbitrary default. We need
this also after fixing additional external bits, and for sibling
queries. Q108 works for actual word readings under affine injections;
explicit whole-product formulas, as in Section 3 below, work even
for noninjective affine address substitutions. Write B to include
the true root lookup of price poly(n) D/2^h and constants.

**Claim.** For any designated leaf bit (or bit of the selected
leaf index) there is a conditional triple at price

    poly(n) q^12 B.                                                (1)

The construction requires at least three local wires and
(h+1)q+O(1)<=2^n labels. It can act on the original local register
even when it has far fewer than q labels. The resulting bit is a
deterministic function of the logical query, including on failure
to match. On good addresses as in Q113 it gives the true leaf bit.

For a fixed address use vertices (l,p) for indices p=1,...,q
at all levels. Put an edge from a new start to the first root
index matching the true root, default first. For l>0 at vertex
(l,p) find the lexicographically first pair (c,b) of child and
sibling indices meeting the equality in Q113 Section 3 at the
actual address. Point to (l-1,c), default first. At level zero
point to one of two terminals according to the bit to be read.
These choices use only comparisons of neighboring lists. True
continuations exist and all have the correct child *value* at
a good address. Taking the first pair loses nothing. A parent
index reached on one query need not be the same as on another.

All nonterminals have one outgoing edge to a strictly lower
level, so the undirected graph is a forest rooted at the terminals.
For instance, on a cycle a highest vertex would need two outgoing
edges. In any fixed order the product U of selected edge swaps
is one cycle per tree: each next edge merges cycles of previously
different components. This is the finite forest observation of
[binary-route/array](../binary-route/array.md) Section 3. Pair each
swap with a swap on the same two spare labels, making the entire
controlled letter even. Use four further anchors a,b,c,d, all
distinct and outside the vertices and spares. For start s0 and
true terminal T, test for each j from zero to one less than the
vertex count whether U^j(s0)=T. Commute

    U^j (s0 a b) U^(-j)   with   (T c d).

Only the indicated equality gives a common point, yielding the
known triple (T a c). Otherwise it gives identity. Use OR, not
XOR: the cycle may be short. Relabel triples by conjugation as
needed. This is an action on all local states, not a walk requiring
the actual register to hold s0. All edge-control computations
restore the other labels; inverse words use reversal. For Boolean
AND commute triples meeting at one point, and for NOT multiply
the unconditional triple by the inverse child. These rules and
the spare-swap implementation use only positive words as in
[the Q108 review](probes.md).

Here are loose prices. An equality for one pair costs poly(n) B.
To say it is the first uses a balanced AND of <=q^2 tests and
their complements, at cost poly(n) q^4 B. There are O(n q^3)
possible edges counting separate pair tests, so U costs
poly(n) q^7 B; include analogous tests for the root and terminals.
Powers up to O(nq) and the balanced OR add a factor poly(n) q^3.
If the local register is too small, temporarily specialize enough
additional external bits to reach the required count of labels,
one word for each of the <=poly(n) q settings. In that word the
conditions use the fixed setting, and the final triple is relabeled
to the three desired states **within that setting**. The resulting
product restores all specialized bits and acts correctly on every
pattern. This gives (1) with slack. No membership lookup in
exponentially many execution histories appears.

If each list misses at most E leaf addresses after lifting, the
number of errors is bounded by

    h q^4 D/N + (2h+1) E.                                        (2)

The expected collision count per fold is <=q^4 D/N by Q113,
and deterministic selection keeps that bound. The factor two
for looking up children is on actual lower bits as in Q113.
For correction with explicit input formulas, compare the selected
bit on the actual table, then XOR an equality lookup of erroneous
addresses. Charge this **after** the forest is implemented on
the original register. Its price is poly(n) times the number of
errors, with no q multiplier, even after affine substitution:
each equality is on the logical z bits, not an enumeration of
the preimages. The triple for the forest bit can act on any
specified triple of labels, so the double-swap XOR rule applies.

## 2. Unrestricted change to the Q113 task

In the original Q113 interface, z=n, h=floor(alpha n/8),
E=N^(1-alpha), replace its list cap by

    q=2^floor(alpha n/10^6).

The same transfer works. Use B<=poly(n) N^(1-alpha/8) from
the root and Q108 at eta=alpha/16. For comparing two selected
indices read their binary bits by (1), then compare with fixed
ties in O(log n) Boolean depth. Total comparison price is
<=N^(1-alpha/16) eventually. The selected index is the same
across the bit computations, since the nonterminal edge choices
above the leaf level do not depend on the terminal test. The
Q113 error, Q110 sorting, and q bounds at beta=alpha/16 still
hold: 12/10^6<1/16, q<=N^(beta/1000), and (2) is
<=N^(1-alpha/2) eventually. Use Q113's identical preallocation,
verification and comparison argument on whole lists. Its one-draw
variant now allows pointwise probability 1/sqrt(q) with this
fixed power of N. This is a general relaxation, not the supply
of those ordinary permutation lists.

## 3. New supply of lists: learn from cross-sections

Here we use the more permissive two-orientation scalar renderer
of Q114, locally on the Q32 cosets. Fix positive integer r. Write

    z=floor(n/3), D=2^z, h=floor(z/4), lambda=1/256,
    q=2^floor(lambda z), k=r+1, a=lambda/(4 k^2).

On each coset of a fixed z-dimensional coordinate space make
the n-bit folded tables in order. At a given cut put the true
table G of the z-l live bits in a rectangular array, using two
balanced parts of those bits. The compiler can try all partitions
separately for every proposal. It may also use any deterministic
poly(N,s) bank of bijective grid charts computed on this **actual**
table, each having two coordinates of at most ceil(z/2) bits,
with bit readers of price <=poly(n) D^(.03). They are index
functions, not physical wire permutations. Grid sampling is
uniform counting after the bijective change. In particular the
charts need not have common fibers across proposals.

For each chart try all choices of r anchor rows and r anchor
columns, repetitions allowed. At a query (i,j), form a k by k
array of G values on these and the query row and column, with
(i,j) as the **missing corner**. Everything else is literally
available from at most 2r one-coordinate lookup tables and r^2
constants. One such bit costs poly(n) D^(.53): scan at most
2^ceil(z/2) entries using equality on chart bits and linear
price parity. No table of missing corners is printed.

Try any fixed poly(N,s) library of deterministic completion rules
mapping the other values and indices to a proposed n-bit corner.
Require price <=D^(.55) per bit including all substitutions,
eventually. E.g. any fixed polylog(n) Boolean depth on the above
values fits by whole-product unfolding. These operations need not
be field polynomials. Choose the **single** proposal covering
the most as yet unserved cells by direct comparison on the table.
Remove those cells and repeat up to q proposals or until at most
D^(-a) of the live domain as a fraction is left. Greedy choice
does not entail printing a selector or a served-cell mask. The
list is evaluated everywhere. A failure is declared only on the
verified coverage test. For fixed r, even full enumeration of
the anchor tuples and all coverage scans costs poly(N,s).

### A guarantee with unobserved, incompatible patches

At any cut in the actual procedure assume that except on a fraction
<=D^(-a)/2, the cells can be assigned at most D^a colors. Each
color can have its own available chart. Require that in every ordered
k by k grid entirely of that color, at least one entry is obtainable
from the others by some completion rule, with that entry moved to
the distinguished corner by permutations of rows and columns. One
can close the library under the constantly many permutations of the
other rows and columns. Neither the rule nor the position need be
consistent between grids. Repeated row/column indices may always
be handled by copying. This requirement concerns grids **inside
a color**, not an extension of a whole layer through unknown cells.

Suppose the uncovered fraction exceeds D^(-a). Some color on
those unserved cells has density mu>=D^(-2a)/2 in its own chart.
A uniform k by k grid with replacement lies in this set with
probability >=mu^(k^2): conditional on the rows the probability
is the kth power of their common neighbor fraction. By convexity
its expectation is at least the kth power of the expected common
fraction, itself at least mu^k by averaging over a column. By
symmetry the chance that the grid lies in the set and allows
completion at the designated corner is >=mu^(k^2)/k^2.

For this probability to give the claimed rate, bound the number
of tried **answers per fixed grid**. In the guarantee take a
common sublibrary of <=poly(n) rules per color (unknown and a
subset of the tried library), including reorders. One of those
rules and one fixed anchor tuple therefore serve at least

    D^(-2 a k^2) / [2^(k^2) k^2 poly(n)]

of the full grid of cells among the unserved. This is a lower
bound on the greedy step. Multiplication by q tends to infinity
since 2 a k^2=lambda/2. Hence the coverage test passes. More
generally a sublibrary of <=D^(lambda/4) works, so even the
successful rules within one color can vary exponentially. No
distribution on colors, global margin or supplied labels are
needed. This proof works independently at adaptively obtained
folds; it suffices to have the property for all scalar prefixes
that can arise.

### Examples of genuine completion rules

* Suppose on the cells of a color the values are entries of
  some matrix of rank <=r over GF(2^n) in the Q115 basis. This
  is **rank in the table layout**, not degree in its input bits.
  Take any monochromatic k-square. At its actual rank j<=r,
  choose a nonsingular j-minor. There is a row and a column
  outside that minor. Their crossing is determined by the row
  and column on the minor by the ordinary matrix product with
  the inverse minor in between. At j=0 answer zero. The library
  tries all such minors not using the query row or column,
  with defaults on singular choices. It never uses the missing
  entry. A constant number of field operations and division fit
  by Q115 Section 2. No factor spaces are supplied.
* For r=1 use any public group on n-bit labels with cheap product
  and inverse. A patch of entries G(i,j)=U_i V_j in arbitrary
  order of the hidden row and column factors has completion
  G(i,j0) G(i0,j0)^(-1) G(i0,j). The U_i and V_j can be arbitrary
  tables and the group need not be commutative. For example split
  labels into two u-bit and one (n-2u)-bit fields, u=floor(n/3),
  and multiply by adding the coordinates over F2 with the extra
  product of the first left and second right field XORed (zero
  extended) into the third. Bilinearity gives associativity and
  the inverse uses the same cross term. This is a group on all
  labels, not an extra source of wires.
* To see a sufficient condition independent of multiplier choices,
  at every cut take the **whole** vector profile indexed by the
  folded-away fillings as in Q114. Suppose each color there has
  profile U_i+V_j over the binary vector space, in its own chart,
  with unknown vector tables of any complexity. The linear fold
  preserves this representation on that color. This also covers
  a sum of functions on the two halves of the original live wires
  plus an arbitrary correction selected by a short residual state:
  for each state and each filling require only a sum of the two
  half-table functions. No complexity restriction on which cell
  takes which state at this cut. Hidden tables need not be
  consistent from one cut to the next.

## 4. Exact same-wire handoff

For each orientation use the common z-space of Q32, allowing
independent fixed bit orders for folding within each coset. Try
the deterministic procedure above. Use the Q113 choice of the
next matrix on the already selected actual lists. Mark exceptions
by actual table comparison. The root costs poly(n) D^(.75).
On a passing coset the price of an uncorrected bit under any
required affine substitution is <=poly(n) D^(.75+12 lambda)
by (1). From (2) the errors number <=poly(n) D^(1-a), including
the collision term since N>=D^3. Correct it on the original local
register as in Section 1. Thus the literal price per exact bit
is <=poly(n) D^(1-a). A fraction <=D^(-a) of the cosets may
instead fail completely and use full lookup.

We use [Q32](../fixed-subcubes.md) Sections 2-4 at eta=a/8.
Here (32.1) is a price for conditional answers **after** the
affine substitutions, not a claim that the large forest itself
is a five-state program. The only required interface is a
conditional triple on requested local labels fixing the rest
for every supplied address. This is provided by Section 1,
including its specialization over temporary pins. In a P7
endpoint comparison first pin the usual three extra bits;
any further temporary pins for the forest are taken from the
remaining external variables and restored before counter logic.
Each primitive acts on the whole register, so relabeling, AND
and XOR on requested local states are still valid, with all
repeated copies charged. No later substitution into an expanded
gate list is needed. The total price per orientation summed over
cosets and bits is <=poly(n) N D^(-a) <=poly(n) N^(1-eta).
The Q32 parity, occupancy, sorting and sparse even correction
therefore apply, with no change to the routing proof. This gives
the eventual length 2^floor((1-eta/64)n), exact functionality
on the original n wires and identical entire words on all
spellings of a passing table. Use Q32 verification, deterministic
padding and finite conventions. Generation including a bounded
failure fallback costs poly(N,s) for fixed parameters.

**Remaining step.** The forest works for general binary fold lists
and the empirical completion rule can always be run on arbitrary
tables. I have not established the quantitative coverage of its
greedy proposals on every folded table of a polynomial-size
endpoint. In particular the fact that the source evaluates any
specified grid does not provide a small list of common completion
rules for its missing cell. Unrestricted December B remains open
in this argument.
