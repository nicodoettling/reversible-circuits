# Three-index issuance by public reference edges

20 December 2026. **Keep, proved subcase; general issuer unresolved.**
[Checkpoint and Q53 review](three-checkpoint.md). [December B](../plan.md),
not uniform words. Use the Q48/Q53 whole-product interface on an
address, rightmost acts first. This is a table construction. No
cryptographic assumption is used in the theorem below.

The point of the construction is to handle three lists even when
**all three pair projections have linear size**. One need not fit
any vertex labels or have a supplied partition of the answers into
three streams. The references are selected publicly. Their answers
are row data, so they must also be paid for.

## 1. Result

Use M=2^(b+o(n)), b=Theta(n), N=2^n as in [Q53](../triple-translation.md).
A public list of at most M addresses specifies a triple (a,b',c)
per address in three sets of size K<=M^(1/2+o(1)) each. Use b'
for a vertex, not the address length. Call a table of signs T
realizable if

    T_(a,b',c) = f(alpha_a, beta_b', chi_c)                    (1)

for some labels in fixed finite alphabets and one fixed sign
predicate. The labels can be arbitrary, repeated, correlated,
different between compiler rows, and are **not inputs** to the
construction. A fixed finite number of public predicate types is
allowed by splitting the list. Use one canonical representative
per repeated triple within a type. The ordinary signs are then
constant on all copies. On arbitrary input tables use the same
representatives even if the copies disagree.

**Theorem.** From just T and the public schedule there is bounded
poly(N) randomized issuance of a padded program of price at most

    M^(1-1/65536) 2^o(n).

On each fixed realizable T the probability of *any* wrong answer
is exp(-Omega(n^2)). Equal requested tables always give identical
laws of the entire instructions, including all public fields.
This includes failures and holds without realizability. Private
operations are row-specific, all large address controls used below
have a fixed common schedule and can be shared across I rows.

Consequently this is an actual Q53-format issuer **when the
ordinary H tables have (1)**: use signs of H(s)+eW on both branches.
The comparison is exact on every programmed pair and ordinary
utility holds even for fixed inputs in the class. In particular
if each Z bit is an arbitrary function on three public vertex
indices with constant-sized input blocks, combine the three streams'
blocks at each vertex into one product alphabet, and let f take
the parity of the three results. The same proof works with
different predicates per address from a finite public list. This
is a restriction on the table template, **not** a claim that the
generator of Q53 has such a template. It also gives an unconditional
result at [Q51 Section 2](../erased-translation.md) for all ternary
lists, even with arbitrary finite vertex alphabets.

For example take all K^2 triples (a,b',a+b' mod K). Each projection
to two parts is injective, so [Q52](../tuple-margin.md)'s direct
balanced split counts K^2 on one side. The proof here applies to
this list unchanged, as well as to completely irregular lists.
This is a comparison of sufficient counts, not a lower bound.

## 2. Public preparation

Let L=2^floor((log2 M)/65536), p=2^(-ceil((log2 M)/16)).
Thresholds below can be rounded up. All tie choices are public.
First remove the following two easy portions of the list:

1. For each c form the simple bipartite graph of its (a,b')
   pairs. Take all edges at vertices of degree >M^(1/8), assigning
   an edge only once. There are at most 2M^(7/8) such vertex-c
   pairs in total. For a heavy left endpoint use (a,c) versus
   b' as the two indices, symmetrically for a heavy right endpoint.
   The corresponding labels in (1) witness the two-lookup margin
   of Q52 Section 1 with constant squared norms. Apply its exact
   table issuer separately to these two portions.
2. Among the remaining graphs remove every c with residual edge
   count <M^(3/8). Tabulate all these addresses explicitly, at
   most K ceil(M^(3/8))=M^(7/8+o(1)) triples. Public representative
   indices handle copies.

Write m_c for a nonempty surviving graph's size. Its maximum
degree is <=ceil(M^(1/8)). In each of L independent rounds select
subsets S_A,S_B by independent inclusion with probability p on
each side. Use the **same** subsets for all c and all compiler
rows. Cap each at ceil(4 K p)+n^2, using a fixed failure output
on overflow. Equivalently enlarge K by dummy vertices to at least
ceil(sqrt(M)); then the binomial tail even after L rounds is
exp(-M^Omega(1)). For each c take a uniform reference edge
(a',b'') among the edges induced by the two subsets, or a null
symbol if empty. For a bounded dyadic choice use n^2+ceil(log2 M)
bits and multiply-and-floor. The loss of any event per draw
is <=2^(-n^2). These choices use only the incidence list.

**Coverage calculation.** Temporarily ignore caps and dyadic
rounding. Any one edge survives with probability p^2. Given its
survival, the expected number of induced edges is at most

    1 + 2 ceil(M^(1/8)) p + m_c p^2 <= 3 m_c p^2

eventually. Indeed incident edges need one new endpoint, all
other edges need two, and m_c p^2 >= M^(1/4)/4. By convexity
of the reciprocal the probability of using this particular
edge is >=1/(3m_c). Partition the m_c edges **in the proof only**
by their two endpoint labels (alpha_a,beta_b'). For any type
with t edges, the expected number of its edges lacking any
reference of the same type after L rounds is at most

    t exp(-L t/(3m_c)) <= 3m_c/L.

Thus with A0 the fixed product of the first two alphabet sizes,
at most s=ceil(24 A0 M/L) edges are uncovered with probability
at least 7/8, up to negligible cap and rounding loss. This is
for an arbitrary fixed realization, without any randomness of
labels. It is not a requirement that every type has large mass.

## 3. Scoring from the requested signs

At a surviving edge i=(a,b',c) in round l let the two public
indices be

    u=(l,a,a'_lc),        v=(l,b',b''_lc),

in disjoint lists. A null reference omits the summand. Let
q_lc=T_(a'_lc,b''_lc,c) be the reference sign. It is available
from T and is generally **not public**. The total list dimension
for the two sides satisfies

    D <= 2 L K (ceil(4 K p)+n^2) = L M^(15/16+o(1)).

In the proof, assign to u a scalar one if its two labels agree,
zero otherwise; do likewise for v. With X the Gram matrix of
all these scalars, the score

    g_i(X) = T_i sum_l q_lc X_uv                                 (2)

is exactly the number of matching references: a nonzero product
forces the two signs to be equal by (1). Thus a positive
semidefinite X of diagonal <=1 and a vector z in [0,1]^(#edges)
exist with

    g_i(X)+z_i >= 1,               sum_i z_i <= s                (3)

on the coverage event. Use one slack unit on each uncovered edge.
No labels, matching indicators or locations of the uncovered
edges have to be supplied. The matrix in (3) is only a witness
for the following arithmetic construction.

**A direct approximate score algorithm.** Skip an empty residual
list. Here are details to handle the growing number of summands,
private signs in the coefficients, and unknown exceptions, as
opposed to a single pair test in Q52. Start with symmetric Y=0
and w=0. Seek

    Y_jj<=2, Y+I positive semidefinite,
    g_i(Y)+w_i>=1/2,       0<=w_i<=1,         sum_i w_i<=2s.

Let H=M+D+L+2. Keep the box by clipping. For any failed other
test there is a rational direction in the product of Frobenius
and Euclidean spaces, of norm <=1 and inner product >=1/(2H)
with (X-Y,z-w):

* use a negative coordinate on a large diagonal;
* use the projector onto a rational negative direction of Y+I;
* use the linear functional of the failed edge including its
  slack coordinate, divided by H (an off-diagonal coefficient is
  split in half over its two symmetric positions);
* for excess total slack, use minus the vector of ones divided
  by H in the slack coordinates.

The third norm bound follows from at most L terms of modulus
one, and the last inner product is at least s/H since s>=1.
Use first failure, fixed ties. Step 1/(2H) in that direction,
round symmetrically on the grid 1/(1024 H^4), and clip. Before
rounding the squared distance to the witness drops by at least
1/(4H^2). Its initial distance is <=D+sqrt(M)<=H. Rounding error
in norm is <=H/(1024 H^4), so the squared decrease is still
>=1/(8H^2); clipping cannot hurt it. Cap at 8H^4 steps and one
final check. The rational negative-direction computation by
positive pivots and back substitution is as in Q52 Section 2;
the same determinant bound applies since grid denominators and
all entries in a capped run are polynomially bounded. All steps
use only public incidence and the requested signs. A failed
check yields a padded default, never an unbounded search.

At success all but <=8s edges have w_i<=1/4, hence signed score
>=1/4. The shift by I does not change any pair value. Factor
Y+I by rational symmetric pivots and square roots, rounding each
factor coordinate to dyadic error <=1/(256(D+1)L), with the
fixed rational-squaring bisection rule of Q52. Each row vector
now has squared norm <=4, and each dot product changes by
<=1/(8L) by Cauchy-Schwarz. Consequently each good edge has
rounded signed score >=1/8. We never have to identify the good
set from label data.

## 4. Actual program

For each vote take Q=2^16 L^2 independent uniform sign directions
in the D-dimensional factor space, padding if needed. For each
direction store one dyadic dot product per index. At i use the
sign of

    sum_(l with a reference) q_lc sum_(h=1)^Q dot_(u,h) dot_(v,h)

with arbitrary fixed ties. Use 2n^2+1 independent votes and take
majority. To check a vote, one direction gives the intended
unsigned score in expectation. Each individual product has
second moment <=48 by the fourth moment of a sign sum and
Cauchy-Schwarz as in Q52 Section 3. Therefore one direction's
whole sum has second moment <=48 L^2, without any independence
between summands. On a good edge a vote errs with probability
<=48 L^2 * 64/Q < 1/8 by the variance bound. Majority and a
union bound give simultaneous correctness on good edges except
with probability exp(-Omega(n^2)).

At generation evaluate the majority on **all** representatives
and compare to T. If at most 8s differ, XOR the indicator of
these differing positions back in. Store a sorted padded list,
with flags, of their public representative numbers. No material
about the proof's labels is retained. A fixed T in the class
therefore has an exact candidate with probability >=3/4 per
trial eventually. Repeat the whole construction n^2 times; take
the first verified success, using a fixed padded default if
none. Keep the public controls of all trials at their prescribed
positions; selecting the successful trial uses a row flag per
trial followed by disjoint XOR. For any requested table, even
outside (1), every decision including failures is common given
T and the same coins. This proves the claimed full comparison.

**Price.** The reference indices and null flags are public.
Supply q_lc by a lookup on c separately for each l; do **not**
ask for row-dependent column preprocessing. At a fixed index
list, a lookup of a bit costs its size times poly(n): use balanced
index equality and parity of disjoint hits. The projected dyadics
use O(n) bits each, including common scale. Signed products and
exact sums need only O(n) bits even including L Q summands. By
parallel partial products, three-to-two full adders, then prefix
carries, the binary fan-in depth above the lookups for the vote
and majority is at most 64 log2(L+1)+O(log n). For example use
O(n L Q) initial rows of shifted partial products per vote, using
sign extension modulo the chosen width. At most
2 log2(O(n L Q))+O(1) carry-save stages of depth at most eight
reduce to two rows; the last addition and majority of poly(n)
votes cost O(log n) depth. Round-off occurs only at generation.
Reversals, complements, AND commutators and conversions to the
fixed 5-cycle give the usual whole-product implementation; a
binary AND/NOT tree of depth t costs O(4^t) times the largest
leaf price. Long XOR uses a common double transposition and
converts back once.

Thus even the loose upper bound

    poly(n) (D+LK+1) L^512 + M^(7/8+o(1)) + s poly(n)

suffices, including trial and type selection. The last term
is **outside** the vote computation. Its indicator tests the
representative number against each live repair separately and
combines disjoint hits. The first exponent is at most
15/16+513/65536+o(1); the last is 1-1/65536+o(1).
All large controls can be supplied as address flags in a fixed
layout; the public list of index bits per lookup costs at most
another poly(n) factor. Each packed position costs (I+J) poly(n)
by Q45 at a fixed offset. This counts actual printed labels.
Generation, checking, sampling and padding use bounded poly(N)
resources. Finite small M can use full tables.

## 5. Scope and checks

The same statement holds if the input parts of any fixed-arity
predicate can be grouped into three sets whose **observed**
projected tuple counts are each <=M^(1/2+o(1)). Treat each
projected tuple as a single vertex and take product alphabets.
No independence within or across projected tuples is needed.
Every r-part list on parts of size
M^(1/(2 ceil(r/3))+o(1)) thus qualifies. This can include the
boundary missed by a two-block count, for instance r=7 and
part size M^(1/6) does not improve the two-block exponent, but
r=3 and part size M^(1/2) does. The criterion on the observed
projections, rather than a bound on the raw part sizes, is
the more general statement.

Empty portions, repeated indices and stars need no reference
argument: empty programs use padding, copies use their common
number, and stars with large degree go to the heavy lists.
In particular there is no witness-dependent remapping of the
public address bits. The coverage estimate requires only one
fixed realization for each row; no simultaneous guarantee over
all labelings of one public bank is used. A union bound over
the actual polynomially many rows is valid.

**Verdict.** This is a joint-control construction with both
utility and comparison in the stated class. I have no proof of
the three-index size bound or of another short issuer for the
unrestricted Q53 schedule. The generator and downstream claims
remain exactly conditional as in Q53. No property of any
cryptographic instance or assumption has been assessed here.
