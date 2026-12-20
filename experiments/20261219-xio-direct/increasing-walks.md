# Q97. Match increasing walks, not simple cycles

20 December 2026. **Author proof: unconditional restricted
compiler and separate sufficient condition on records.**
[Plan](plan.md), [reference rows](row-certificates.md),
[hidden dictionaries](hidden-edges.md). This removes (96.2)
entirely in both applications of Q96. No change of the
honest distribution and no new security premise.

The change in the **compiler** is small. A reference row can
occur twice in an equation, at two different column addresses.
The target row must still occur exactly once. Allowing repeated
references lets us subtract two paths, even when they overlap.
Use walks increasing in the actual order of the greedy scan:
after cancelling a common tail, the largest edge is unique.
That one edge is the row we know how to read. The separate
[difference solution](binary-route/hidden-edges.md) uses simple
cycles and reconstructs from directional differences. The
argument here needs neither derivatives nor binary-valued
dictionary entries.

## 1. Ordered walks with a label budget

Consider a finite loopless undirected multigraph on V vertices
with m edges in a strict total order. A walk can revisit a
vertex, use either direction and use parallel edges. Its edge
sequence must be strictly increasing; in particular each edge
is used at most once in this walk. Fix an integer l>=1.

**Counting lemma.** If the walks of length l are distinguished
by their start vertex, final vertex and one of M labels, then

    m <= 4 l V (M V)^(1/l).                                      (97.1)

Assume V,m>0 and m>=4 l V, since otherwise the result holds
immediately. Set q=floor(m/(2 l V))>=m/(4 l V). In each of
l-1 rounds, **simultaneously** mark at every vertex the q
least remaining incident edges or all if fewer. Delete the
union of the marks. At most q V edges disappear per round,
so at least m/2 edges survive.

Use either orientation of any survivor for the last step. Work
backwards through the rounds from l-1 to 1. The current first
edge of the partial walk survived the round being considered.
Its starting vertex therefore marked q strictly earlier edges
at that round. Prepend any one, oriented into this vertex. This
is a valid induction: the prepended edge was present at the
start of the round, hence survived every preceding round.
Each choice sequence gives a different ordered walk. Consequently

    m (m/(4 l V))^(l-1) <= m q^(l-1) <= M V^2.

This proves (97.1), including l=1. It does not assert that a
positive proportion of all walks are paths with distinct vertices.

## 2. Why the walks have different labels

Keep Q96 (96.1), including the V<=I^(1-gamma) names and
I^(1-gamma) exceptions, with **arbitrary** u_i,v_i and
R_i in an abelian group. The compiler tests all equations on a
new row i and a list of at most 2l-1 earlier reference occurrences,
including all shifts and signs. Earlier indices need only occur
at most twice each. The sole requisite is that the compiler can
produce a verified reading if the signed sum, normalized with
target coefficient +1 and target shift zero, reduces to at most
2l signed shifted corrections g. This is proved for two specific
applications below. Other successes are allowed. The compiler
is not told the graph or asked to test the hypothesis on g.

Make a graph of the nonexceptional rows actually **stored**
as full references, ordered by insertion. Label edge i by
h_i=u_i+v_i using binary addresses. Label a walk by the sum of
these edge labels, so M=J. At a starting address j, traverse an
edge from x to y using its row at j+u_i and give it sign +1.
The dictionary part is B_y(j+h_i)-A_x(j). For a reverse step
use j+v_i with sign -1, giving A_x(j+h_i)-B_y(j). Carry the
new address j+h_i to the next edge. The dictionary terms in a
walk telescope to the final entry at the shifted address minus
the starting entry. All row arguments are j plus fixed shifts.

Suppose two different increasing length-l walks have the same
two ordered endpoints and the same label. Strip their maximal
common suffix. At each removal the two last edges have the
same orientation because the final vertex is the same. The
shorter walks still have equal endpoints and equal labels.
They are nonempty and their last edges differ. Thus the
largest remaining edge i occurs **once** across both walks:
it is the larger of the two last edges, and all other edges
precede it in the scan. Subtract the signed walk sums. Both
dictionary endpoints cancel at every j. Even when an earlier
edge is visited by both walks, keep its two occurrences with
their actual signs and shifts. Multiply through by -1 if
necessary and translate all arguments by the target shift.
This yields exactly one of the equations tested when i was
scanned. At that time all other required rows were already
stored. The reading would have succeeded, contradicting the
insertion of i.

Apply (97.1), then add back the exceptions. With r=max(1,|C|),

    r <= 1 + I^(1-gamma) + 4 l V (J V)^(1/l)
      = O_l(I^(1-rho)),      rho=gamma-(2-gamma)/l.               (97.2)

Here J<=2I. Take any fixed l>(2-gamma)/gamma, for example
l=ceil(4/gamma), giving rho>=gamma/2. If there are no good
edges the bound is immediate. The proof does not need a girth
bound, an alignment condition or a choice of basis at a vertex.
In particular the proof counts walks on the **completed** set
of references without changing the order used to build it.

## 3. Price of repeated references

The same row occurring twice occupies two slots in (95.3).
It may not be dropped on the basis of its index alone. For
d=2l fixed there are <=sum_(k=0)^(d-1) (2 I J)^k trials per
row after normalization. This is polynomial in N=2^n, for
fixed l and h<=n, and the truth table is available for every
check. The number of trials is not the printed length.

Use the [suffix grouping observation](review-q9-q11/row-certificates.md#2-a-direct-suffix-grouping-lemma).
For one reference table F of J entries requested by s<=I
different row addresses with their own shifts, take
t=floor(log2(s)/2) suffix bits. For each corrected prefix p of
length b-t and each low shift y of length t, scan the requested
rows having low shift y. Each scan entry tests the actual row
and the prescribed corrected prefix of j. AND the scan with
one lookup F(p,x+y) on the suffix x of j. XOR these mutually
exclusive answers. Per p there are only s row tests **across**
the scans and <=2^t tables of <=2^t entries. The cost is

    poly(n) (J/2^t) (s + 2^(2t)) <= poly(n) J sqrt(s).

This includes s=1. By Cauchy-Schwarz, in a slot of (95.3)
the sum of sqrt(s) is <=sqrt(I r). A single common column
table uses just r=1 for its slot. Use the Q93 whole-program
operations, including constant copies for AND and linear
total price for XOR. Thus (95.4) improves to

    poly_d(n) [ I(1+D) + J sqrt(I r) ],                           (97.3)

and (95.5) improves to 2^o(n) J sqrt(I r) for the stated
shared calculation with fixed bounded-fan-in depth o(n).
The circuit above the lookups is not replicated per row.
The more efficient lookup also applies to Q96's recursive
search: at the level with m live bits the one shared table
has 2^(m-t) entries and 2^t requesters, m>=2t. Hence its
length is <=poly(n) 2^(m-t/2) for the recursion's own t.
With constant recursion depth this gives D<=poly_k(n) 2^(b-t/2)
by the same induction, since 2^t recursive answers each cost
at most poly_k(n) 2^(m-t-t/2). No enumeration is inside the
printed program.

## 4. Consequences and first open step

**Bits.** Apply this to R_i=f_i over F2 with Q96 Section 2's
corrections, each the XOR of <=k0 functions with >=delta b
independent periods apiece. Put k=2l k0, t=floor(delta b/(k+1)).
After dictionary cancellation there are at most k translated
summands, including both occurrences of a repeated edge.
Each keeps its original periods. Thus Q96's deterministic
routine on the *actual* shifted parity supplies a checked
program at price D from Section 3, with no information about
the g's. On every accepted equation read the target by XOR
with all other occurrences as in (95.3). The price is

    poly_(k,l)(n) I J [ 2^(-t/2) + I^(-rho/2) ].                  (97.4)

This gives any fixed rational scalar saving

    0 < theta < min(delta/(4(k+1)), rho/4).

If all corrections vanish, just test for zero and drop the
first term in the minimum. With l a sufficiently large
constant, any fixed theta<gamma/4 is then available. Only
the analysis needs existence of the dictionaries; generation
can use first successes in fixed order.

Apply [Q96 Section 3](hidden-edges.md) with this theta and
eta=theta/4. The public length for sufficiently large n is
2^floor((1-eta/64)n) positive NOT/CNOT/Toffoli gates acting
rightmost first on the same n wires. The hypothesis on the
scalar slices of the permutation and its inverse now has no
agreement condition on the two shifts. The sum over n output
bits and all 2^(n-z) cosets on each side at z=floor(n/3) is
<=poly(n) 2^(n-theta z), within [Q32 (32.1)](fixed-subcubes.md)
eventually. All generation and checks take bounded poly(N,s)
time for fixed constants and fixed polynomial input bound s.
Finite sizes, checks, positive padding and exact fallback are
as in Q32. On qualifying inputs the complete word depends only
on the common permutation table. This is zero comparison gap
for all equivalent pairs in the class, even given both input
words of possibly different lengths and any number of fresh
calls. Outside the price guarantee we do not claim comparison.

**Residuals instead of bits.** Separately take R_i=w_i in
Q95 Section 4, with (96.1), no (96.2), and |lift g_i|<=B0.
Every colliding walk pair gives a signed equation with
|lift sum|<=2l B0, counting repeated rows twice. Use d=2l,
B=d B0=2^o(n), p>4(B+d+2). Use the signs, with each occurrence
included separately, in the public product of the shifted
labels. The signed payload sum q0 is still in [-d,d] and
its parity is still the XOR of all occurrences. Q95's public
bit predicate therefore works unchanged. Only its returned
bits and the common known truth table are used to verify
equations, not the numerical residuals. The shared cost from
Section 3 gives any scalar saving theta<rho/4. If the property
holds with probability >=N^(-A) for a fixed A, Q95's checked
repetition and postprocessing apply, with the original joint
record comparison at the enlarged sizes. This is **not**
a proof of the required residual structure for Q89, a claim
about hardness, or a full same-wire handoff for that route.

**Scope of the count.** The walk argument itself also works
if the two endpoint address maps of each edge are elements
of any finite group of M permutations. Carry the input at
one endpoint through the inverse map there and then the
forward map at the other endpoint. The label is the ordered
composition of these transports. Right or left cancellation
as appropriate removes a common suffix, and normalizing at
the target means precomposing all arguments with the inverse
of its argument map. In (97.1) only the number of possible
length-l labels matters. For an actual compiler one must
still enumerate the needed maps within budget, check the
corrections after those substitutions, and prove a cheap
controlled lookup. The shift proof does not give these costs
for arbitrary actions.

**Remaining issue.** For the unrestricted goal we have no
such decomposition on all required slices, nor a joint
construction supplying it for residuals. Short words in the
input model do not come with a bound on the number of these
dictionary entries.
