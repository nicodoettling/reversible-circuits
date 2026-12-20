# Sparse aggregate tables from crossing gates

20 December 2026. [Checkpoint](from-source-checkpoint.md),
[December B](../plan.md), [Q121](../universal-graph.md),
[Q106](../bank-charts.md). **Unconditional, restricted; author proof.**
This solves the *routing purpose* of Q121 on a class of polynomial
sources. It does not compute the responses for Q121's dense formal
chart law. Change the grouping and weights: take the exact literal
queries in the separately mixed charts of Q106. The same sparse
dictionary answers **all** of them. No predictor is hypothesized.

The main point is to pay the *support*, not the number of rectangles
times a full local address table. The existence of sparse factors
in a particular spelling would not suffice: Sections 2-3 actually
construct substitutes using just the endpoint. Section 4 gives gate
conditions, including a one-sided version with an unrestricted
opposite ambiguity and a total crossing count above n. Neither a
protocol nor the partition needs to be supplied.

## 1. Claim and literal price of a sparse dictionary

Use N=2^n, any fixed polynomial length bound s(n) on positive n-wire
NOT, CNOT and two-control Toffoli words (distinct wires, rightmost
acts first). Split the input into two parts and the output into two
parts; take all four lengths at least lambda n for fixed rational
0<lambda<1/4. The splits may differ. Form the bipartite graph

    u=(x_L,y_L),    v=(x_R,y_R),    F(u,v)=[y=P(x)].

It has exactly N edges. Keep only incident vertices U,V, with
neighborhoods Gamma(u), Gamma(v). A witness is a **disjoint** union
of nonempty rectangles L_i times R_i (disjoint as edge sets), with

    sum_i (|L_i| + |R_i|) <= N^(1-lambda).                       (1)

The degree in this *cover* means number of incident rectangles, not
number of individual edges. Either of the following suffices:

* **One side.** Every left vertex has cover degree <=2; no bound
  on the right. Even allow the union to differ from F at up to
  N^(1-lambda) pairs. The witnessing vertices can then also include
  pairs outside U,V. Interchanging left and right is allowed.
* **Both sides.** For any fixed integer d>=1, every vertex on both
  sides has cover degree <=d. The rectangle union may differ from
  F at up to N^(1-lambda) pairs in total, counting both missing
  and spurious pairs.

Set eta=lambda/4 in the first case. In the second put

    C=1+d+...+d^d,    h=lambda/(16 d C),    eta=h/2.

**Conclusion.** In bounded poly(N,s) work there is a deterministic
same-wire compiler with eventual common length
2^floor((1-eta^2/128)n), exact on every input, and identical whole
words on *every* pair for which the endpoint qualifies. The gap is
zero also given both inputs and at any fresh multiplicity. A compiler
for both clauses can use the smaller eta. This is not a comparison
claim on all endpoints.

Here is the interface to routing. We construct an **XOR** of
rectangles equal to F everywhere, including corrections, with sum
of side sizes at most N^(1-eta) eventually. The printed rectangles
need not be disjoint or individually reversible. Take Q106 Sections
2-5 with two parts, binary field and parameter eta. For a fixed
query after the disjoint deletion split, write the local conditions
as A(u,z_L) and B(v,z_R), where z denotes the variable address.
For a printed rectangle S times T its parity contribution is

    (XOR_{u in S} A(u,z_L)) AND (XOR_{v in T} B(v,z_R)).          (2)

At each listed pair the local test is just constants and equality
to fixed address bits. Left and right affine changes stay internal
to their respective parts. Tags, pile tests, pinned bits, singleton
patterns and the separate endpoint queries work unchanged. The two
long XORs have linear price in their input lengths, one product
has constant multiplicative cost, and the final XOR over rectangles
is again linear by Q106 Section 4. Thus a Boolean parity costs
poly(n) N^(1-eta), **without replicating a local table per term**.
All intersections and row choices below are made offline; (2)
prints just lists of local pairs, not a nested dictionary interpreter.

The only use of Q106's rank expansion is replaced by (2). The chart
discrepancy and constant loads there are for the true permutation,
independently of its representation. With b=floor(eta n/16),
M=2^b, l=b+ceil(b/2), the total prepadding cost is at most

    poly(n) (N 2^(-eta b/2) + (M^5 + M 2^l) N^(1-eta)).

This includes sparse even repair and leaves slack for the stated
length. Scan the <=4^n split pairs and both orientations of the
parts in fixed order; verify equality on the whole graph and the
budget. Use Q106's verification, finite conventions and padded
original on failure: canonical finite enumeration through s,
empty at n=0, respect length parity at n=1, and for n>=2 take
the maximum with s(n)+6 and pad by the two- and five-letter
identities. All choices of successful outputs use only P.

## 2. One side: short cycles with a support budget

This is a weighted version of the short-cycle idea of
[Q96 Section 1](../hidden-edges.md). All additions here are XORs
of sets. Group the actual left rows by dyadic degree D:

    D <= |Gamma(u)| < 2D.

In this section put S=2^floor(lambda n/3), ell=ceil(4/lambda).
Scan a class in fixed order. Keep a row as a reference only if
it is not within Hamming distance 6 ell D/S of an XOR of at most
2 ell-1 earlier **references**, allowing the empty XOR. Test all
choices by the table. Otherwise use the first such expression
and list the exact differences as singleton edges.

To print, give each reference the left list of all rows using
it, including itself, and the right list of its actual neighbors.
Use also the singleton corrections. The total left cost excluding
corrections is <=2 ell |U|, and |U|<=2 N^(1-lambda) by (1) and
the error allowance. The singleton price is <=12 ell N/S.

For the right cost, write e_u for the row distance to the witness.
All references with e_u>D/S together cost <=2 S N^(1-lambda).
In every other row, drop the witness terms with |R_i|<D/S.
What remains differs from the actual row in <=3D/S places.
There are at most two remaining terms, at least one eventually
since S>3. The possible names in this class number at most
S N^(1-lambda)/D by (1), regardless of the right cover degrees.

Make a graph on these names and a zero name. Each such reference
is an edge joining its two terms (use zero for a missing second).
There are no loops. A cycle of length <=2 ell, including two
parallel edges, is impossible: XOR cancels every name, leaving
distance <=6 ell D/S, and the last edge would not have been kept.
The earlier references in this argument are the actual rows, not
approximations. For v0 vertices there are at most
v0 (1+v0^(1/ell)) edges: with m0 edges peel degrees <m0/v0
and grow the nonbacktracking tree of depth ell in the remaining
graph if m0/v0>=2. Without a short cycle all those paths from
the root have different endpoints. The smaller case is immediate.
For nonempty classes of these references v0<=2 S N^(1-lambda)/D
and also v0<=N+1 from (1). Thus all their right lists together
over the O(n) classes cost

    O_lambda(n S N^(1-lambda+1/ell)).

Since 1/ell<=lambda/4, the entire cost fits N^(1-eta) eventually.
The proof tolerates missing or spurious pairs in the witness;
it never asks the algorithm to identify the erroneous rows.

## 3. Both sides: a sparse dictionary of neighborhood intersections

Here d is fixed. Restrict the witness to U,V and write Gamma*
for its neighborhoods and e_v for the number of discrepancies
in column v, so sum e_v<=N^(1-lambda). Group right vertices by
their actual degrees E<=|Gamma(v)|<2E, dyadic E. Work within
one such class V_E, restricting all right lists to it. Ignore
empty rectangles. Use S=2^floor(h n).

**Short intersections.** For the witness, any intersection of a
nonempty family of left neighborhoods equals one using <=C of them.
Think of a vertex
as a set of <=d rectangle names. Adjacent means the sets intersect.
To test whether a right set meets every set of the given family,
start with no named hits. Pick a family member disjoint from the
names chosen so far, record it, and branch on one of its <=d names
as a required hit. Stop when every member is met, or at d named
hits after recording any still unmet member. The tree has <=C
recorded nodes. A right set meeting every recorded member can
follow a branch using its own names. It cannot reach a recorded
unmet member after d hits since it has size <=d. Thus it meets
the original family. The reverse inclusion is automatic. The
same assertion holds on the other side. The tree proves existence
only; the compiler enumerates short tuples of actual vertices.

**A common sample of rows.** Call a column dirty if e_v>=E or
if the sample W subset U meets a discrepancy in that column.
There is a sample in the enumerable family below with:

1. every v in V_E having at most 8 S^3 actual neighbors in W;
2. W hitting every set of size >=E/S^2 of the form L_i or
   L_i minus Gamma*(v), v in V_E;
3. E times the number of dirty columns <=8 S^3 sum_{v in V_E} e_v.

Use p=min(1,S^3/E) and 2j-wise independent row selections with
j=ceil(5/h). Assign distinct elements of GF(2^n) to the rows,
evaluate a uniform polynomial of degree <2j and accept a fixed
p fraction of field values. This fraction is exact since E is a
power of two <=N. Interpolation gives the claimed independence.
Use Q121 Section 1's field convention. Enumerate all N^(2j) seeds.

For p=1 the conditions are immediate. Otherwise each set in (2)
has mean sample size mu>=S, and each actual neighborhood in (1)
has mean between S^3 and 2 S^3. The 2j-th centered moment of a
count is O_j(mu^j): an index occurring once cancels by independence;
at most j distinct indices remain, each contributing at most p
in absolute expectation since its multiplicity is >=2. Thus either
kind of failure per set has probability O_j(S^(-j)). There are
O(N^2) sets by (1) of Section 1, so the total failure is o(1).
The expected E-weight of dirty columns is at most
(1+Ep) sum e_v on the class by a union bound, giving (3) with
probability >=3/4, also if there are no discrepancies. The
algorithm checks just the observable cap (1) here and uses the
minimum actual fitting error among passing samples, per class.

**Fit the rows.** Use as basic sets the intersections of 1 through
C sampled left neighborhoods, restricted to V_E. For every u
choose a union of <=d basic sets, possibly empty, minimizing the
number of wrong entries in its row. Enumerate these constant-size
choices and fix ties. For the proof use a sample as above. Keep
rectangles with E/S<=|L_i|<=3E. Pick a **nonempty** subset
W_i of W intersect L_i, size <=C, defining the same intersection
of witness neighborhoods as the full W intersect L_i. This exists
by (2) and the short-intersection lemma. Use in every row of L_i
the basic set B_i given by intersecting the **actual**
neighborhoods of W_i. Take the union for each row.

On a clean column v, every sampled entry agrees with the witness.
So B_i contains all clean columns of R_i, and for clean v in B_i
we have |L_i minus Gamma*(v)|<E/S^2 by (2). The witness degree
at a clean column is <3E, so oversized rectangles never contribute
there. The small ones omitted cost <=d E/S edges. For false
positives, each i with v in B_i has >=E/(2S) witness neighbors
of v in L_i. Each belongs to <=d rectangles, giving <=6d S such
i. Thus at most 6d E/S false positives occur there relative to the
witness. Charge e_v more to compare to the actual column.

On a dirty column v even a spurious B_i hit needs some sampled
actual neighbor of v in L_i, since W_i is nonempty. There are
<=8d S^3 such i by (1) here, each with <=3E rows. The number of
errors is <=2E+24d S^3 E. This is why we discard oversized
rectangles in the proof. By (3), summing both kinds of errors over
all classes costs O_d(N/S + S^6 N^(1-lambda)). The best row choices
and best observable sample do at least as well. Print all errors
as singleton corrections.

**Share the sets.** A union of <=d basic sets expands over F2 by
inclusion-exclusion into <=2^d intersections, each specified by
at most d C sampled rows. Group equal index sets into one rectangle
with the using left rows as its left list, reducing repeats mod 2.
This costs O_d(n |U|) left entries over all degree classes. A
right vertex occurs only for index sets drawn from its <=8 S^3
sampled neighbors. Thus its total right charge is
O_d((8 S^3)^(d C)), even when many rows use the same test.
Both |U| and |V| are <=2 N^(1-lambda). Total cost is at most

    poly_d(n) N^(1-lambda+3 h d C) + O_d(N/S) <= N^(1-eta)

eventually since d C>=2. All tuple enumerations have constant exponents for
fixed d. In particular this is a construction, not a request for
a sparse factorization algorithm.

## 4. What the gates guarantee

Fix two physical banks of a and c=n-a wires, with arbitrary local
NCT words. At a crossing gate the other bank sends the AND of its
controls to the target bank (the bit itself for one control).
The receiver applies the remaining local control, if any. This
defines a binary transcript with a fixed speaking order. A fixed
transcript restricts the two local inputs separately, since each
test of what was sent uses only earlier messages and the speaker's
input. Both outputs are then local functions, so the graph of that
transcript is a rectangle on **local input-output pairs**. Different
transcripts partition the graph. The algorithm never uses this
particular spelling, even to choose its partition.

Let t_L,t_R be the numbers of bits sent by the respective banks.
For fixed left input all messages sent from the left are determined
by the incoming t_R bits. Consequently

    sum_i |L_i| <= 2^(a+t_R),      sum_i |R_i| <= 2^(c+t_L).      (3)

In particular (1) holds eventually if t_L<=a-2 lambda n and
t_R<=c-2 lambda n. More generally one can count just the possible
incoming strings on each side on a retained set of transcripts,
charging all records of discarded transcripts as errors in either proof.

Here is a **gate condition** ensuring the remaining ambiguity bound.
On the left, except for e incoming messages, require that:

* the crossing flip has no local control, so it adds exactly the
  transmitted bit;
* its target is not targeted again in the left bank through the
  end of the interaction, except for an arbitrary common final
  local permutation. It can be a control without limit.

Earlier local changes to this target are unrestricted. For fixed
local input and output and the e exceptional bits, the transcript
is unique: in the proof remove the common final permutation and
compare any two histories at the first differing message. All
local data agree up to that message. An outgoing message is forced;
a differing nonexceptional incoming one makes the final target
different. This proves cover degree <=2^e without any reconstruction
of a history by the compiler. Thus **one exception on one bank,
with no target restrictions on the other bank**, suffices in
Section 2. Any fixed number of exceptions on each bank suffices
in Section 3. There is no bound on local computation or the number
of alternations. Input and output wire reorderings are harmless.

The same bounds hold if the designated targets are transported
by affine layers instead of left untouched: on the receiving bank
with only local affine gates during the interaction and no local
controls on incoming flips, let the transported incoming target
vectors be the ordinary target vectors multiplied by all later
local linear parts. If their matrix has nullity e, the local
output before final local processing is an affine function of
the local input plus that matrix times the incoming string.
Each local pair is consistent with at most 2^e incoming strings.
All outgoing bits are forced for each such string. This is again
a gate condition, not a matrix the compiler needs to know.

**Price versus graph rank.** For n=2m take j=floor(.95 m)
independent pairs. Add the first j left bits to the corresponding
right bits, then add the updated right bits back to the left.
Each transcript has a nonempty rectangle and each local pair
fixes its transcript on either side. Thus the binary rank at
this split is 2^(2j), by picking one representative on each
side per transcript. Even arbitrary separate local permutations
before and after preserve this calculation. The rank times
full-table price at this split misses the budget, whereas (3)
uses <=2^(1+m+j). This is a distinction at the specified split,
not a separation from every other compiler.

**More than n crossing gates, no independence across blocks.**
For n=2m take lambda=1/10000. Allow floor(.95 m) right-to-left
crossings satisfying the left condition with one exception. In
the other direction take three blocks each of r=floor(.36 m)
Toffolis with two left controls on disjoint pairs within a block.
Leave the left bank unchanged inside each such block. Right
targets and intervening right local operations are arbitrary.
Between blocks allow arbitrary local computations and the stated
right-to-left gates subject to the left condition. There are
1.015 n+O(1) crossings. This example does not need an ambiguity
bound on the right.

On a uniform true input the state at each fixed block start is
uniform by reversibility. Its r sent bits are independent of
one another within this block, each one with probability 1/4.
Retain only transcripts of weight <=.30 r in each such block.
For one block the upper tail is <=exp(-2(.05)^2 r) by the
Bernoulli exponential moment bound (the tilted log moment has
second derivative <=1/4). The union costs <=3 exp(-.005 r)
of the records, below N^(-lambda) eventually. No conditioning on
earlier block successes is used. Each retained block has at most
2^(r H_2(.30)) possible strings by the binomial bound, with
H_2(.30)<.89. Hence the two side sums in (3) for retained
transcripts are bounded by 2^(m+.95m) and 2^(m+3 r*.89).
Their sum is below N^(1-lambda) eventually. The discarded
records meet the Section 2 error allowance. All actual query
answers remain exact after that section's correction.

**Unresolved.** For arbitrary polynomial sources neither the
sum of local transcript supports nor the two ambiguity conditions
follow from the stated size bound here. Large local multiplicity
on both sides would in particular invalidate the fixed-depth
intersection count. This gives actual coverage for the gate
families above, not universal coverage of Q121 or December B.
