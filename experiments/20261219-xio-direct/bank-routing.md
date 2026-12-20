# Q31. Rendering a low-rank graph without squaring it first

20 December 2026. **Author proof, unconditional, restricted.**
Use the [December B](plan.md) model. No auxiliary wires and no
inputs fixed to zero. This builds on the two-bank argument in
[chunks](review-q9-q11/chunks.md). Two changes are independent:

* A partial disjoint list of swaps with rank r can be implemented
  up to sparse repair at cost poly(n) ((A+B) r^2 + r^4), on banks
  with A and B states each. One uses the **total** number of
  occurrences of basis labels incident on a vertex.
* For a permutation itself, move small groups of points temporarily
  to reserved regions of the same register. This uses the rank of
  the **original graph** in the preceding construction. It avoids
  factoring the whole conjugated matching through two copies of that
  graph before synthesis.

In particular for a fixed partition into a and c bits, a+c=n,
the earlier sufficient communication condition 6t+k<=min(a,c)
becomes **2t+k<=min(a,c)** when both final bank sizes are the initial
ones. For the direct rank test no protocol, spelling, or matching
decomposition needs to be given to the compiler.

## 1. Statement

Fix rational 0<lambda<=1/8, k=floor(lambda n), m=floor(k/2).
Write A=2^a, B=2^c. For a table P of an n-bit permutation consider
the binary matrix

    M[(x,u),(y,v)] = [ P(x,y)=(u,v) ].

Inputs x,y and outputs u,v come from the respective banks. Any
specified subset of a input bits can be the first bank, independently
of which a output bits are first. Initial and final wire changes put
these bits in the indicated order, using three CNOTs per wire swap.
All ranks in this note are **over F2**. A sufficient condition for the
endpoint is that, for some partition pair and r=rank M,

    r^2 2^k <= min(A,B).                                            (31.1)

Every admissible polynomial input bound is allowed. There is a
deterministic table compiler, taking bounded poly(N,s) time, giving
identical complete words on equivalent descriptions with such an
endpoint, even if neither description has the structure. The eventual
public gate count is 2^floor((1-lambda/400)n). We use the finite
conventions of [Q24 Section 2](orbit-copies.md) and its fallback for
all other endpoints. There is no comparison claim outside the class.

## 2. A directed list of disjoint swaps

For now M is the graph of any list (x,y) -> (u,v) of directed edges
on the register with no repeated endpoint, even across directions.
Each edge denotes one swap. No orientation copies are added. We can
also use this construction for the whole graph of an involution by
separating opposite directions as described in Section 5.
For a list of rank r>0 choose in fixed order r independent rows S
and columns T of M. Put

    L=M[:,T],    R=M[S,:],    J=M[S,T]^(-1),     M=L J R.         (31.2)

The restrictions of independent columns to a row basis remain
independent, proving the inverse exists. Interpolating each column
in L verifies the equation. For zero rank just return identity.

Project to the local directed edges e=(x,u) with nonzero row of M,
including loops. Assign to e the nonempty list of positions of ones
in L[e,:], with length w(e). Use R[:,f] and z(f) for the other bank.
For a fixed label j on the first bank, the edges carrying that label
occur in one column of M, i.e. at one fixed pair (y,v). No two such
edges have the same source x by functionality, or the same target u
by injectivity. In particular at any string x,

    sum_{e incident on x} w(e) <= 2r                               (31.3)

counting a loop just once. The same proof applies to z. This uses
occurrences, not merely the number of different neighbors. No
sparsity of the inverse J is needed.

Bucket edges on the X side by w in [d,2d), d a power of two <=r.
Within a bucket the maximum incidence degree is <=2r/d. Greedily
edge-color with at most 4r/d+1 colors, avoiding all earlier colors
on either endpoint, and split loops from nonloops. This also covers
opposite directed edges sharing endpoints. Each color is now a local
matching of one kind. Pad the label lists in this bucket to 2d by
one special null label, extending J with zero row and column. The
**sum over local colors of their padded lengths** is O(r log(r+1)).
Do the same on Y.

Fix one color on each side. Each product of local edges e,f specifies
one possible swap of their ordered first and second endpoints on the
joint space. Two loops require nothing. For all other choices these
possible swaps are disjoint, since different local edges of a single
color share no vertex. At each pair of padded positions perform the
swap precisely where J at the corresponding two labels is one. On the
ideal register these choices commute and repeated swaps cancel, so
(31.2) implements exactly the indicated entries. **Finish all list
positions before moving to another color pair.** Distinct colors
need not commute during this expansion. Once completed, only the true
swaps remain and they are disjoint by hypothesis.

## 3. Price of one pair of positions

Relabel X strings by the current label of the local edge, putting
all pairs with the same label into consecutive slots of the form
(2i,2i+1), in their directed order. Put grouped loops at consecutive
single indices instead in a loop color. Complete the remaining
permutation in fixed order. Do the same on Y. Such arbitrary local
relabelings and their inverses cost poly(n)(A+B) literal gates:
use at most A+B local string swaps per direction, with a borrowed
bit in the other bank for the mixed-control implementation of
[Q24 Section 1](orbit-copies.md). No operation changes the borrowed
bit at the end of the swap.

There are at most (r+1)^2 label pairs to consider. For a one of J
decompose each of the two consecutive ranges of indices into at most
2n+2 aligned binary intervals, using the usual maximal dyadic pieces
(at most two per scale, otherwise siblings merge). A pair of pieces
is recognized by the two fixed prefixes of the indices. With one
nonloop toggle its orientation bit on these prefixes. With two
nonloops swap 00 and 11 on the two orientation bits, fixing the
other two strings: exchange along 00,01,11 and retrace except for
the last edge. Undo both relabelings. The choices use only the two
indices, not initialized ancillas. This is the reason for gathering
**all** occurrences of a label, rather than relabeling each of the
r^2 possible label pairs separately.

Whenever a mixed-control flip has at least one unused position, use
the positive implementation of Q24. Omit a flip with no spare in
the actual word: it changes only two points. The resulting unnormalized
Hamming error is bounded by the sum of omitted supports, since left
and right composition by permutations preserve that distance.
These omissions are permitted even in a temporary matching with
odd sign. The comparison to the ideal word, including its cancellations,
does not require the erroneous factors themselves to commute.

The cost per pair of positions is poly(n)(A+B+r^2), with at most
poly(n) r^2 disagreements. By (31.3) the number of such pairs over
all color pairs is O(r^2 log^2(r+1)). Since r<=N^2, this proves

    gates <= poly(n) ((A+B)r^2 + r^4),
    disagreements <= poly(n) r^4.                                 (31.4)

All counts are literal, not a cost per black-box lookup. When the
desired matching is even, compute the residual table and pair its
swaps as in Q24, for an exact repair within the same bound. Odd
temporary matchings below do not need that step.

## 4. Using the rank of P only once

Assume (31.1). Partition the **output** register by the first m
bits into D=2^m sets Y_i of size N/D. For each i put Z_i=P^(-1)(Y_i).
We use a different temporary region for each step if necessary.
Choose a prefix region R_i of size N/D minimizing |Z_i intersect R_i|
among the D prefix regions. Ties are fixed. Then

    sum_i |Z_i intersect R_i| <= N/D.                             (31.5)

Let L_i translate the first m positions to take Y_i onto R_i.
Create the directed partial list

    x -> L_i P(x),           x in Z_i minus R_i.                    (31.6)

Here x denotes a whole n-bit string. All sources are outside R_i,
all targets inside, and targets are distinct. Its matrix in the
original partition has rank at most **2r**. Indeed restricting the
output to Y_i multiplies by a product of an indicator in each bank,
and translating the output merely permutes each bank's output labels.
Excluding inputs in R_i multiplies by one plus a product of two
indicators over F2. These operations apply to (31.2) term by term;
no computation of the inverse graph enters the factorization.
Use (31.4) to obtain the even word V_i for the swap list S_i, with
possible errors. By (31.1) the cost and error per list are at most
poly(n) N/2^k, including the factor 2 in the rank.

For any coordinate b **outside** the prefix let T_(i,b) flip b only
in R_i. This costs poly(n) positive gates as n-m>=2 eventually.
The ideal conjugate S_i^(-1) T_(i,b) S_i flips the pulled-back pairs
with output in Y_i, up to collisions. Precisely, compare the two
D-region actions by their maps from the N/D labels of R_i:

    actual preimage z -> S_i^(-1)(z),
    desired preimage z -> P^(-1) L_i^(-1)(z).

The maps agree except at |Z_i intersect R_i| labels, by (31.6).
The desired action swaps the images of every b-pair under its map
and fixes all other points. Each pair containing an exceptional
label contributes at most four points to the discrepancy. Replacing
both S_i occurrences by V_i, V_i^(-1) costs twice the (31.4) error.
Across the D regions add the discrepancies by bi-invariance; no
disjointness of the temporary regions is required. The ideal desired
actions multiply to C_b=P^(-1) T_b P. Consequently the concatenation
costs poly(n) D N/2^k and differs at most at

    4 N/D + poly(n) D N/2^k

points. The desired matching and printed word are both even for
n>=4. Repair the sparse even residual **once**, at the end, obtaining
the exact C_b at cost poly(n) N/2^m since 2m<=k. This also works
for a perfect block permutation and for the identity P.

There are n-m independent directions available. Use any
floor(m/100) of them in [Q24 Section 2](orbit-copies.md) with m
in place of its k. Its cited deterministic D2 and D2.1 assembly
requires only these actual words; every subset product costs
poly(n) N/2^m. The full length is poly(n) N/2^floor(m/100),
leaving strict room under the announced exponent. Undo the initial
and final coordinate changes, verify the whole table, and pad
deterministically. For n>=2 choose a common public bound at least
s(n)+6 before the eventual formula (or take its maximum with that
formula). Before the fixed dimension cutoffs enumerate shortest
spellings in lexicographic order, as in Q24. At n=0 emit empty,
at n=1 use empty or NOT per endpoint; a common length for these two
parities is impossible. Emit the padded supplied description if the
test fails or verification/length fails. The latter failures cannot
occur eventually on qualifying tables. Scanning every partition pair,
all factorizations, all labels and the whole verification costs
poly(N,s) since there are at most N^2 pairs. All choices on a
qualifying endpoint, including padding, use only its table and public
parameters. This proves the claimed zero gap and all-tapes exactness.

## 5. Consequences and limits

* If a two-party protocol computes the whole permutation with t bits,
  the initial and final bank sizes matching, its at most 2^t transcripts
  give that many binary outer products as in [chunks Section 3](
  review-q9-q11/chunks.md). So 2t+k<=min(a,c) suffices. Internal gates
  are unlimited. A crossing NCT letter costs one bit. The same proof
  applies if output wires are permuted into the specified sizes.
* Consequently in any wire order total span
  <=(1/8-epsilon)n^2, for fixed 0<epsilon<1/8, suffices with
  lambda=epsilon (take rational epsilon or a smaller positive rational).
  For if every prefix split failed,
  2 sum_j t_j > floor(n^2/4) - (n-1)k, contradicting that bound
  eventually. This is **three times** the previous leading span
  coefficient. For gates on consecutive triples, at most
  (1/16-epsilon)n^2 non-NOT gates suffice, for 0<epsilon<1/16.
* When only a whole conjugate C_b has an accessible low-rank graph,
  apply (31.4) directly with its rank. The graph contains both
  orientations. Split by which local edge is the first nonloop
  (first bank, else second), retaining only the increasing direction
  there. This is a union of two factorwise masks, rank at most twice
  that of C_b, and one directed edge per swap. Thus the original
  rank-cubed test of chunks becomes a rank-squared test. In particular
  for its unknown-suffix version Q=G H the condition 4t+k<=min(a,c)
  suffices for the required directions. The original, stronger 2t
  version above needs a qualifying partition of the graph itself,
  not just the two-step bound on C_b.
* If the input and output sizes of a protocol do not match, transferring
  |a-a'| output bits explicitly gives the first criterion with
  t+|a-a'|. Alternatively use the conjugate criterion for 4t even
  with unequal allocations, by tensor composition. These are sufficient
  bounds only.

**Unresolved.** No proof that all polynomial-size spellings admit a
suitable partition. Neither a low-rank graph nor the temporary storage
construction alone is a general sampler. Nothing here changes the
ordinary-comparison dependencies on the separate Q29 route.
