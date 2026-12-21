# Q139. Keep only a sparse set of execution records

21 December 2026. **Author result.** A new unconditional partial
factorization algorithm and a conditional transfer for all polynomial
bounds in [December B](plan.md). The residual operation in Section 4
is not proved. This changes [the full-cut transfer](
binary-route/recursive-cut.md): even the two child products need
only specify **partial injections**. All steps use the same sampled
records, so no error accumulates over the repeated refreshes.
The missing comparison now concerns partial states, not just
spelled paths to the same full permutation.

## 1. Paths and the sample size

Use N=2^n, positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost first), any fixed polynomial bound s(n), and P the
endpoint. Use two banks of sizes m=2^floor(n/2), k=2^ceil(n/2).
Write G for independent permutations of these two alphabets, and
p for exchanging just their low bits. One step is G p G or G
(with an identity exchange). A state of capacity t has t steps;
merge neighboring G factors by table products. Move the at most
three wires of any gate to the larger bank by at most three such
exchanges with free within-bank permutations, act locally, and
reverse. Use T the least power of two >=max(1,6s). Work throughout
at sufficiently large n.

Fix rational 0<eta<1/8; let

    h = 2^ceil((1/2+eta)n),      E = 2^ceil((1-eta/2)n).

Draw h independent uniform original addresses including repetitions;
remove repetitions and keep the resulting set D in sorted order.
A partial task is two ordered lists X,Y of distinct points each,
on the same indices as D. A valid state maps X to Y entrywise.
Initially X=D, Y=P(D). All child tasks retain the indices, not
necessarily the addresses or their order as points.

**Uniform sample lemma.** Except with probability exp(-Omega(
2^((1/2+eta/2)n))), any two capacity-T products agreeing on D
differ on <=E points in the entire domain. Indeed their number
individually is <=2^T (m! k!)^(T+1), with log at most
poly(n) sqrt(N); each fixed pair differing on >E points survives
with probability <=exp(-h E/N). This is simultaneous, so the
products can be chosen **after** all the samples and refreshes.
The same proof with 2T allows agreement on a transported sample
A(D) for A of capacity <=T: use the pair composed with A, and
invariance of Hamming distance under a bijection. In particular
this works for the children of any partial tree embedded in a
capacity-T path. There is no assumption that A(D) is uniform
conditional on the history. The root statement alone suffices.
One can also take h=sqrt(N) times any fixed positive power of N
below sqrt(N), with error tradeoff as in this calculation.

## 2. Unconditional base: one exchange on an arbitrary partial map

For *any* even alphabet sizes m,k>=2 and any partial injection,
decide and canonically construct a completion in G p G in bounded
poly(m k) time. For G alone just extend the two forced partial
bijections if consistent. Try in a fixed order. The empty
constraint set and unobserved labels cause no exception.

Write an observed record as (l,r) -> (c,d), with l,c on the
left and r,d on the right. Use four distinct copies of the
alphabets L,R,C,Dout. A witness has high names and binary colors:

    l -> (a_l, p_l),       r -> (b_r, q_r),
    c -> (a'_c, q'_c),     d -> (b'_d, p'_d).

Each line uses bijections, the second line being the inverse
of the outgoing local factor. Every record must satisfy

    a_l=a'_c,  b_r=b'_d,   p_l=p'_d,  q_r=q'_c.                (139.1)

These constraints plus bijectivity suffice; all rules below use
only the records, and any tie is broken in public order.

Build the two bipartite graphs L--C and R--Dout from observed
pairs. In each, a common high name must group two vertices on
each shore. Work on one graph at a time for the high names.
The connected components with at least one edge must fit in
2-by-2 groups; reject larger ones. In any component with two
vertices on a shore their colors must be opposite. A 2-by-2
component is full. A 2-by-1 or 1-by-2 component must use an
isolated vertex for its missing position: any nonisolated
addition would require also adding its neighbor on the full
shore. Reserve the isolated vertices now and reject shortage.
Each reserved vertex can later get the required color freely.
A vertex isolated on its high-name graph occurs in **no**
record, so there is no hidden color constraint there.

What remains in each graph consists of s0 single-edge components
and b isolated vertices on **each** shore (the counts are equal
after the reservations). There are s0+b vertices per shore left,
an even number. Denote the four counts of the color pairs on
these edges by A,B,C0,D0 in order 00,01,10,11. Two single edges
fit together exactly for complementary color pairs. After taking
as many such pairs as possible, the minimum number of unmatched
edges is

    u = |A-D0| + |B-C0|
      = max(|A+B-C0-D0|, |A+C0-B-D0|).                          (139.2)

The equality uses |x|+|y|=max(|x+y|,|x-y|). Each unmatched edge
needs one isolated vertex on both shores. Thus feasibility means
both *individual* signed color imbalances in (139.2) are at most
b in absolute value. This suffices: assign the unmatched edges
their missing vertices of the opposite colors, then group the
remaining b-u vertices per shore by twos (b-u is even).
Unobserved cross entries of a group are not forbidden edges.

To find colors simultaneously, take the binary equality constraints
across the two graphs in (139.1) and the opposite-color constraints
above. Propagate parities in their combined graph, rejecting
inconsistency. Each connected component now has two orientations.
For one orientation compute four signed sums (0 contributes +1,
1 contributes -1), one per shore, **only on single-edge vertices**.
The other orientation gives their negatives. Start a table at
(0,0,0,0); for each component add either vector, retaining one
predecessor per reachable total. This uses at most
(2m+1)^2 (2k+1)^2 states per stage. Test the final four totals
against the two bounds b. Recover orientations, finish both
groupings, assign high names in order and form the four bijections.
Equations (139.1) prove correctness. Every reservation and test
was necessary, so failure also decides nonexistence. A separate
table check is cheap.

## 3. Partial midpoint normalization

At a split of a partial task write U,V for the child witnesses
in execution order. They have capacity t/2 and need only satisfy
V U(X)=Y. Let Z=U(X). Score the two equivalence relations on the
record indices given by equality in the two banks of Z. No two
indices agree in both, but many pairs of classes can have
**empty** intersection. Number each shore's occupied classes by
first index, assigning distinct names in order. This specifies a
canonical list Z* of distinct points. For each bank the partial
renaming is injective, so fill unused names bijectively in order.
The resulting H in G gives children H U and V H^(-1), with tasks
X -> Z* and Z* -> Y, without spending any exchanges. This construction
does not identify the unsampled values of either child or require
that the products of the two supplied paths agree off X.

## 4. A sufficient operation and the precise unproved step

For b0=ceil(C n/floor(log2(n+2))) with fixed integer C>=1, require
a bounded poly(N,s) randomized operation on a supplied valid state,
X,Y, and dyadic capacity t=2,...,T. It returns U,V as in Section 3.
It may fall back on the supplied split. For every two valid states
on that task the **laws of the scores only** must have overlap
sum_z min(mu(z),nu(z)) >= 2^(-b0). One may require this for all
tasks with at most h records. It also suffices to have it only
for all tasks occurring as intervals of valid root paths on a
common good D of probability 1-negl(N) for each P. Here a valid
root path need only agree with P on D. This formulation includes
changed paths after refresh: replacing an interval while preserving
its partial task leaves a valid path in the same class. Use all
legal G changes at interval boundaries in defining intervals.

The operation is **not** known. In particular a guarantee on
full equal endpoints would not suffice: the supplied states can
now differ outside the sample. Conversely, unlike the full-cut
task, the returned U,V can change that entire unseen product.
The distinction is important even when the sampled equivalences
happen to use every bank label.

At capacity one return the Section 2 completion. At capacity t>1
start with the given state and perform n^2 2^b0 rounds. Each round
uses the operation, normalizes, recursively refreshes both children
independently, and concatenates the new states merging the common
G factors. Return only the last state. Exactly all sampled records
are preserved (no requirement on the others). Conditional on a
fixed good D, maximal coupling of the scores allows a meeting of
both child tasks. Even for different conditional witnesses the
child states then both meet with probability >=1-2 d_(t/2),
where d_t is the maximum output TV distance for two witnesses
of a common allowed task. Use identical randomness after meeting.
Thus

    d_1 = 0,     d_t <= (1-2^(-b0) (1-2 d_(t/2)))^(n^2 2^b0)
                        <= exp(-n^2/2)

eventually by induction. For the interval version, embed each
witness separately in a root path; replacing the interval by
either valid state preserves the embedding on the sampled records.
The number of calls is at most (2 n^2 2^b0+1)^(log2 T+1), polynomial
in N for any fixed polynomial source bound. This is a mathematical
coupling only, with no search for another input spelling.

## 5. Exact output and comparison

Render the final path W by local string swaps with an unused
borrowed bit from the other bank and ordinary CNOT exchanges,
as in [the full-cut base](binary-route/recursive-cut.md). The cost
is poly(n) (T+1) sqrt(N) gates. If W differs from P in at most E
places, left-compose the exact residual P W^(-1), using the
deterministic sparse even repair of [Q24](orbit-copies.md) at
poly(n) E cost. Both permutations are even for n>=4: the local
maps repeat an even number of times, exchanges are wire swaps
and the original gates are even. The moved set has size exactly
the disagreement count, without a multiplier for the number of
refreshes. The repair depends just on the final state and common P,
not any discarded errors. The complement of the sample lemma costs
negligible probability even for an adaptive output. No exceptional
set of *inputs* remains in the returned permutation.

Verify, and pad as in [Q32](fixed-subcubes.md) with the two- and
five-letter identities, to 2^floor((1-eta/4)n) eventually, e.g.
using its maximum with s(n)+6 for n>=2. Use padded source on
failure (including too many disagreements), and the same finite
conventions: canonical enumeration at fixed small sizes, n=0
empty, n=1 unavoidable parity convention. This gives bounded
poly(N,s) work and all-tapes exactness. Compare the entire
unrepaired states first, charging bad samples, then deterministically
render and repair, with a common dummy before actual fallback.
The TV cost of the two fallbacks is negligible by the sample lemma.
Thus, **if** Section 4 is provided, the complete words have negligible
gap, including unequal source lengths, known sources and polynomially
many fresh calls. This statement does not assert uniformity on
equivalent programs.

## 6. Check and limitation

From checkout 146675c with the experiment delta, standard library
Python 3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_sampled_cut.py

[Script](check_sampled_cut.py), [raw counts](sampled-cut-results.json).
For the strict one-exchange case compare existence against direct
enumeration of all four local permutations, and actually reconstruct
and evaluate each positive answer. Check all partial injections
on 2-by-2 alphabets, sizes 0,1,2,3,8 on 2-by-4, and size 2 on
4-by-4: 89,778 cases. The orientation table needed a choice other
than the first in 1,448 cases. Separately check (139.2) at all
28,561 count quadruples from 0 to 12 in each coordinate. These
are finite identities, not evidence for the unconstructed update.
