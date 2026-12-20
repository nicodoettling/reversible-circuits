# Printing a union of answers, without assigning a winner

20 December 2026. **Proved deterministic Q112 construction on a
semantic class; unrestricted coverage open.** Use [December B](../plan.md),
N=2^n, any fixed polynomial size bound s on positive same-wire
NOT/CNOT/two-control Toffoli words (distinct wires, rightmost acts
first). All choices use only the N known records and fixed
parameters. No external assumptions or experiments.

Two steps are useful separately. First, observations of only one
answer per input can suffice to construct a small **relation**, even
when none of the individual candidate functions is supplied. Second,
a relation can be printed using constant many n-wire permutations
without first finding a cheap consistent coloring of its edges.
In particular an input's choice need not agree with the choices at
any other inputs. These are list results, not a way of ranking the
right answer on a single table.

## 1. Sufficient condition directly on the records

Fix an integer d>=1. In each orientation, write (x,y) for the labeled
records in that orientation. For every set T of at most d output
coordinates and bit pattern a on T, take the following **known**
class of functions of x:

    V_(T,a) = binary span of a public dictionary on n input bits.

Dictionaries may be different for every test and orientation. They
are generated deterministically from the endpoint table in poly(N,s)
work. Include the constant. Require total whole-product five-state
price per dictionary <=N^(1/8), including one copy of each entry.
Use the conventions of [binary-route/row-route](../binary-route/row-route.md)
Section 5; allow arbitrary polynomial factors in n in this bound.
For example take all monomials through degree floor(n/64), since
H_2(1/64)<1/8. A single common dictionary suffices in this example.

At each x call a pattern (T,a) possible if **every** member of V_(T,a)
vanishing on the records where y_T=a is zero at x. Actual patterns
are always possible. The following is sufficient, separately in
each orientation:

    At each x there is a set B_x of at most d n-bit strings
    whose projections include every possible pattern.              (U1)

The B_x are not supplied and need not be the same in reverse.
The condition can even be weakened to the success check below.
Neither rank-one marginals nor positive weight on a distinguished
member of B_x are needed.

**Concrete witness.** In each orientation suppose the true answer
is a pointwise arbitrary choice among d vector-valued maps F_i.
They need not be permutations, need not match in reverse, and
different coordinates can use different formulas. For each T,a
it suffices that the absence indicator

    product_i [1 + product_(j in T) (1 + F_i(x)_j + a_j)]          (U2)

belong to V_(T,a). Indeed it vanishes on all records with that
observed pattern, and is one off the union of the corresponding
projection patterns. This proves (U1).

**Sharper, point by point.** One need not fit the entire absence
indicator. At a particular x where a is absent among the maps,
choose one position j_i in T where F_i(x) differs from a for
each i. The function of a fresh argument u

    product_i (F_i(u)_(j_i) + a_(j_i))                           (U3)

is one at x and vanishes on every record having the observed
pattern, since its true map at u kills the corresponding factor.
Thus degree <=floor(n/(64d)) per bit suffices, not n/(64d^2).
There is no search over these maps. More generally one needs a
distinguishing member for each absent (x,T,a) separately. No
common decomposition into F_i is required. For instance one can
use any known low-price feature dictionary containing the products
of <=d features of a smaller dictionary in whose span the bits lie.

**Result.** With c=ceil(log2 d)+2 the procedure below produces

    q=2^(4c) literal n-wire words,   alpha=2^(-19),

meeting (112.1) for all sufficiently large n on these endpoints.
The list is identical for all spellings. If the criterion is
available on all enlarged inputs needed by [Q112](../list-reduction.md)
this supplies comparison B there. For a restricted application
one must check it also on the actual related permutations requested
by Q112; no closure under P tau P is presumed.

## 2. Finding neighbors, not hidden maps

For each T,a form the span of dictionary evaluation rows on the
observed records with that pattern. Possibility at x is membership
of its row in this span, by binary linear duality. Do this on the
known table. For a short test, take a basis of the annihilator of
the span. Keep at most n+1 linear combinations of that basis which
collectively detect every nonmember on the table: at each step a
uniform combination detects half the still undetected nonmembers
in expectation. Fix each coefficient greedily by conditional
expectation, since a remaining nonconstant parity is fair. Each
test is now an AND of zero checks of n+1 XORs of subsets of the
dictionary, with literal cost poly(n) N^(1/8) by linear-price
parity and balanced conjunction. The empty span causes no issue.

At x list all strings consistent with every test. Here is a short
reader for that list under (U1), avoiding enumeration of the n-bit
answers in a printed program.

* Any consistent string belongs to B_x. Otherwise one differing
  coordinate per member gives an impossible pattern on <=d bits.
* For every pattern on <=d-1 positions try the following candidate.
  For each other position check which of its two extensions is
  possible. Require exactly one, fill all positions in parallel,
  and check all <=d patterns of the resulting candidate. Keep
  only first occurrences. A consistent string has some such
  proposal: choose positions separating it from every other
  member of B_x, at most d-1. Its own extensions are possible
  by consistency; the opposite ones cannot occur by (U1).

There are poly_d(n) proposals. Evaluating all flags, deduplicating
by comparing earlier proposals in parallel, and choosing the first
d by rank costs only depth O_d(log n) above the possibility bits:
for fixed d, counts up to d may use disjunctions over subsets of
at most d indices. Fix public defaults. Thus all output bits and
flags have price poly_d(n) N^(1/8). There is no iteration through
the d-coordinate projections. In fact (U1) can be replaced by
checking that these printed lists of size at most d contain the
actual answer on the known table, truncating if necessary.

Take as edges exactly the pairs in **both** directional lists. This
is a simple bipartite graph G on two copies of the n-cube, of
degree <=d on both sides, containing the true matching. To print
the neighbors of a given vertex, take its own list and test for
the reverse incidence using the opposite reader on each proposal.
After composition this costs poly_d(n) N^(1/4) per bit including
flags and ordering. A bit-controlled instruction can be specialized
to a computed bit by a bounded product of relabeled conditional
cycles and constants, as in Q23; there is just one substitution of
a whole list reader into another. Sorting the surviving constant
number of answers and specializing a constant number of prefix
conditions are polynomial overhead. Reverse neighbors work the
same way. One may use the rest of the proof with **any** explicit
bounded-degree G and such two neighbor readers, discarding the
first two sections' algebraic conditions.

## 3. Routing edges as records

Split G into 2^(2c) tables by the original first c bits of each
endpoint. Work on one table E of edges. Let x',y' be the remaining
n-c bits. In this table they identify their respective vertices.
Each vertex has at most d incident edges. Give an edge its local
rank at each end in lexicographic neighbor order **within E**.
These two ranks can differ. The logical source and destination
of the edge are n-bit labels

    (x', input rank in c bits),   (y', output rank in c bits).

Each endpoint assignment is injective on edges. There are at most
d 2^(n-c)<=N/4 edges. We need implement only this partial matching
of labels; all other labels can end anywhere. No port or padding
bit is initialized.

Use b=floor(n/2^18), M=2^b, m=n-b, eventually b>c+2. Choose m
independent random binary linear forms on x' and similarly on y'
(independent draws, not yet required linearly independent). Start
with the m x-forms as the address, replacing one by the matching
y-form at each step until all m y-forms are used. Adjacent addresses
have m-1 common bits. At every strictly internal position give each
edge a 4b-bit tag of independent random linear forms on (x',y'),
independent of the address choices. At the ends complete each
m-form family to a basis of its n-c bits. Use as tag the b-c
complement bits followed by the c-bit port. These tags, padded
if necessary, are **slot numbers**, not compacted ranks.

All draws can be made deterministically while keeping the following
bounds. At position i let c_a be the load, mu=|E|/2^m<=M/4,
W_i=sum_a (c_a-mu)^2. Let Z_i count ordered distinct edge pairs
with the same address and tag, interior positions only. Then

    E W_i <= (1+2d)|E|,         E Z_i <= O_d(N/M^3).

Indeed pairs differing on both ends collide in address with
probability 2^(-m), which cancels against the centering term.
At most 2d|E| other ordered pairs can share an end. The tag
further costs 2^(-4b) for every distinct pair, and the expected
ordered address collisions are <=|E|^2/2^m+2d|E|. Let R count
nonzero row combinations yielding zero in either endpoint address
matrix; E R<=2^(c+1)/M. Minimize by conditional expectations

    sum_i W_i + M^3 sum_i Z_i + N M^(1/2) R,

using 2^floor(b/2) for the square root. Its expectation is
O_d(n N), so eventually R=0, sum W_i=O_d(n N) and
sum Z_i=O_d(n N/M^3). All collision events and row combinations
can be counted by ordinary binary elimination on the remaining
random coefficients, even enumerating 2^m combinations. Choose
the basis completions only now. Endpoint tags never collide.

Internally keep the first M edges per bucket by tag (ties fixed
by the table), labeling by rank from zero. The number of overflow
edges over all positions is O_d(n N/M): for c_a>M each excess
is <=2(c_a-mu)^2/M. At the ends use actual slot numbers as above.
The end coordinate changes from logical labels to physical
(address,slot) coordinates are affine permutations.

## 4. The actual words

For each step and fixed assignment of old and new names (changed
bit and tag) compute the parity of the edges with these names,
as a function of the unchanged m-1 address bits. At least
(m-1)/2 common bits come from one end. Enumerate the free bits
at that end in its completed basis. There are at most

    2^(n-c-(m-1)/2) <= 2^((n+b+1)/2)

choices, each making that vertex affine in the external bits.
Use its constant neighbor list in E and apply all other address,
tag and name tests. At the first step read from x', at the last
from y', so any required endpoint port is available directly.
Each edge occurs exactly once before the name filters. Linear
price XOR gives a whole-product parity at cost

    B <= poly_d(n) 2^((n+b+1)/2) N^(1/4).

In particular no global traversal following the true matching or
reading the winner is hidden inside a tag test.

Use [row-route](../binary-route/row-route.md) Sections 4-5's
two sorts within each pile of 2M slots, with this one adjustment:
on an outside end the slot of a present name is its literal b-bit
tag, **not** its rank among present names. Otherwise use the same
counts, cutoff M, two reserves and matching by common source keys.
On a pile without name repetitions the parity matrix is exactly
a partial matching on names. For an edge retained at both positions
not meeting a reserve the two sorts therefore carry its slot to
the correct slot. At bad piles the printed sorts still define
permutations; count at most 2M retained source slots per bad pile.
There are <=2 sum Z_i bad piles across the steps, since equality
of names in a pile implies equality of full address and tag.
Overflow was charged separately. Reserves cost O(N/M) per step.
Thus only O_d(n N/M) edges can ever fail to follow their prescribed
trajectory, by taking a union over steps. There is no condition on
the trajectories of unnamed labels.

For clarity the old and new name sets each have <=2 M^4 entries.
The comparison and key calculation above the parities has binary
AND/NOT depth <=4096 b+O_d(log n) by the two carry-save counts
of row-route Section 5. Replacing a count by an endpoint slot
does not increase this. The two insertion sorts require O(M^3)
conditional swap pairs per step; their even branch operations
on actual slots are implemented by triples on the original wires.
Thus including literal copies the word length is bounded by

    poly_d(n) B 2^(8200 b) <= N^(.81)

eventually, since 3/4+8201/2^18<.81. Include the initial affine
change and inverse final change, and order the logical coordinates
back to (port,suffix). Call the resulting permutation word W_E.

Finally, for each fixed prefix pair defining E and each pair of
port values in [0,2^c), use W_E preceded by the XOR taking the
input prefix to that input port and followed by the XOR taking
the output port to the output prefix. These translations are
unconditional positive NOT words. For every successfully routed
edge some word maps its actual input to its actual output. This
proves coverage by 2^(4c) words, including all but O_d(n N/M)
true records. This is <=N^(1-alpha) eventually. Every generated
word itself is exact as a permutation on all inputs. There is
no requirement that the spare slots of different words agree.
All computation, including evaluating the final union, costs
bounded poly(N,s) for fixed d. The same proof tolerates missing
edges in G at <=N^(1-2 alpha) true inputs, by addition.

## 5. Unknown exceptions and different local dictionaries

Here is a robust version with an explicit range. In each orientation
use the full degree floor(n/64) dictionary. Permit the vector-map
condition with degree floor(n/(128d)) to fail on **any** set B of
<=N^(.05) records, with no supplied locations or consistency across
the two orientations. The same compiler works with no special case
for bad inputs.

Put h=floor(n/128) and let Z consist of the points whose degree-h
monomial rows belong to the span from B. For each x outside Z there
exists a degree-h polynomial U zero on B and one at x, by linear
separation. Multiplying (U3) by U now gives a valid vanishing
function on the observed pattern class, including the exceptions,
and still excludes the undesired pattern at x. This product fits
the dictionary. The program does not choose U or use B: the span
test already includes every such function. This argument also
allows different distinguishing functions of degree <=h per
absent pattern at each point, without the global F_i.

For clarity, with D_h=sum_(j<=h) binom(n,j), one has

    |Z| <= |B| N / D_h.

Indeed take any D_h independent evaluation rows from the whole
cube (monomials are independent by evaluation on supports).
Every binary translation of that row set is also independent by
invertibility of affine substitution on the degree filtration.
The average size of intersection with Z is D_h |Z|/N, and each
intersection is at most the rank of the rows from B. Eventually
D_h>=N^(.06) by the binomial mode bound and H_2(1/128)>.06.
Thus |Z|<=N^(.99). Keep at most d answers even on the unresolved
inputs. By bijectivity at most 2 N^(.99) true edges are lost
across the two lists, which fits the preceding spare error budget.

One can also condition this version on an arbitrary fixed patch
of p<=floor(n/32) input bits in each orientation. For each of
the 2^p settings let the d maps on the n-p remaining bits and
the exceptional set be entirely unrelated, using the same bounds
with n replaced by n-p. Take all tests separately by patch. The
reader uses the XOR of their answers gated by the patch equalities.
The cost exponent before composing readers is at most

    p/n + (1-p/n) H_2(1/64) + o(1) < .15.

This variant uses N^(.30) in place of N^(1/4) after composition.
The printed price exponent in Section 4 is then at most
.80+8201/2^18+o(1)<.84, still ample. Total directional misses
are at most 2^p 2^(.99(n-p)), again within budget. The compiler
can try every pair of coordinate subsets in poly(N) work, checking
the final coverage rather than knowing any witnessing map.

## 6. Scope

This gives actual Q112 lists, not an assumption that the candidate
words for a Boolean cover are supplied. For example a completely
arbitrary switch between d low-degree vector maps in each direction
is allowed even if the switch itself has no simple formula. The
two switching partitions do not have to match. Taking identity
and a fixed nonzero translation in each direction already allows
independent choices on every translation pair, with no choice data
needed to cover them. The conclusion there is deliberately only
list coverage, not exact compilation of every such switch.

The remaining step for unrestricted inputs is to supply sufficiently
short local supersets from the endpoint table for every short
permutation, including all related inputs of Q112. I do not have
a proof of (U1) for them or a substitute general neighbor reader.
The existence of a short spelling gives no table-only choice of
the local dictionaries in this proof.
