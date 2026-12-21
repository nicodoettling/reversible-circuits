# Forget the matching: small unordered tasks at changing times

2026-12-21, role 1 at 146675c. [Q139](../sampled-cut.md),
[audit](q139-audit.md), [checkpoint](time-checkpoint.md),
[Q110](../sorted-mixture.md). **Unconditional sampling and
base algorithms, conditional full transfer.** The score operation
below is not known in general. No premise is proposed.

The sample in Q139 does two jobs at once: it preserves a task
under concatenation and forces a very small final error. Separate
them. Keep only the **unlabeled set** of sampled addresses at
each time, even at the root. The input and output sets have no
prescribed correspondence. Resample in independent learning
rounds, not in the middle of a concatenation. A completion can
forget every original pairing and need only be a weak whole-image
predictor. This allows a different path model in which **all
samples, including the root, have only polynomially many records
in n**, with one free alphabet of unbounded polynomial size.

## 1. Learning from two unordered sets

Let N=2^n, P any permutation on n bits. Let H be a public positive
integer, polynomial in n, and let C be any fixed public class of
at most 2^H permutations, not a list that must be enumerated.
Assume P in C. Set

    h=2048(H+1).

For any probability law mu with max_x mu(x)<=2/sqrt(N), take
h iid draws, deduplicate to an unordered set X, and give the
two sets X and Y=P(X), with **no** other induction constraint.
For large n, with probability >=3/4, simultaneously every Q
in C satisfying Q(X)=Y has

    Pr_mu[Q(x)!=P(x)] <= 1/8.                                  (U1)

In fact there is exponentially small failure in H plus the
probability of a repeated draw. Polynomial h is convenient,
not essential for the counting argument.

Proof. Repetitions cost at most h^2/sqrt(N) over the whole
experiment, not per candidate. For each fixed bad Q let
pi=P^(-1) Q. With probability at most exp(-h/64) fewer than
h/16 draws are moved by pi: the binomial mean exceeds h/8,
and the half-mean lower tail is at most exp(-mean/8). For
example apply Markov to 2^(-count) and use ln(2)<3/4.
On distinct draws, invariance pi(X)=X forces all moved draws
to lie in cycles of length >=2 contained in X. A cycle of
length j has floor(j/2)>=j/3 disjoint directed edges. Hence
there are at least d=floor(h/48) disjoint ordered pairs of
draw positions (i,j) with draw_j=pi(draw_i). For prescribed
pairs this costs at most (2/sqrt(N))^d by independence. This
bound needs no conditioning on distinctness. Sum over at most
h^(2d) choices and all bad Q. Failure is bounded by

    h^2/sqrt(N) + 2^H (exp(-h/64) + (2 h^2/sqrt(N))^d).

This proves (U1). In particular one may select the completion
after inspecting the entire sample and P. The proof does not
count the h! permutations of the labels by a union bound, and
does not treat a setwise interpolation as pointwise fitting.
The cap on mu matters: concentrating on a short cycle could
make the wrong permutation preserve the sampled set.

**Robust form.** The conclusion holds simultaneously for
all Q with |Q(X) minus Y|<=h/128, replacing d by floor(h/64)
in the bound. At least 7h/128 moved draws still map into X
under pi. The directed nonloop edges between draws have in-
and out-degree at most one. A greedy matching takes at least
a third of the edges (choosing one deletes at most three,
also for an opposite pair). The same prescribed-pair bound
applies. Thus a small loss at the root need not be repaid
pointwise.

## 2. A path format with a free bank

Use the [December B](../plan.md) convention, any fixed polynomial
s(n), positive n-wire NOT/CNOT/Toffoli with distinct wires,
rightmost acts first. For large n take a public core of b bits
with q=2^b<=poly(n) and b+3<n. A layer chooses any <=3 other
positions and applies an arbitrary permutation of the core and
these positions, ignoring all other wires. Identities are legal.
The group G of permutations of the core alone is free at both
ends of **every** layer. This is a path with repeated controls:
no interval or read limitation is imposed, and the chosen
positions may be different at each step. Every source fits
T steps, T the least power of two >=max(1,s(n)). For example
take b=floor(log2 n); the core has order n symbols. Use

    B=ceil(3 log2(n+2)) + 8q ceil(log2(8q)) + 2,    H=T B.

There are at most (n+2)^3 choices of the other bits and at
most (8q)! permutations in each. Thus the number of products
at capacity t is <=2^(t B), *including all the refreshed
states*. Each layer has a table of poly(n) entries and prints
in poly(n) gates using transpositions along bit paths with
a dirty spare from the ignored wires, as in Q24 Section 1.
The score and work below do not require enumerating (8q)!.
The extreme b=0 is allowed, giving h=O((s+1) log(n+2)).

A partial task is **two sets** X,Y of equal size <=h, each
of distinct n-bit points. A path need only map X **onto** Y.
For X write X_a for the set of outside strings occurring with
core value a. Set

    K(X) = multiset of the q sets X_a, including empty sets.

This is a complete invariant under G. Equal multisets give
a permutation of all core labels by pairing identical fibers,
which also proves the converse. Form a canonical representative
by sorting the sets and assigning core labels in order.

**Arbitrary base.** For each choice of extra positions in a
single layer, take the invariant above with those positions
joined to the core. Exactly when the two multisets agree the
layer exists. Use the first successful choice and the matching
of equal fibers with fixed ties. This works even for nonuniform
samples, singleton and empty tasks, repeated fiber contents,
and partial occupation of every symbol. No output order or
prescribed crossing permutation within the sets survives.

**Exact split criterion.** If the supplied partial path is V U
in execution order U then V, its middle set Z=U(X) is scored
only by K(Z). Rename by G to the representative Z*. Absorb
the change at the end of U and its inverse at the start of V.
The children are the set tasks X -> Z* and Z* -> Y. Crucially,
one may choose two independent new solutions: their composition
still maps X onto Y even if their labelings are inconsistent
with every pairing in the parent witness. The same applies
at an arbitrary number of replacements. Unlabeled equivalence
of the two private partitions of a numbered sample would not
justify this for Q139's *original* pointwise task.

## 3. Sufficient remaining score operation

For b0=ceil(C0 n/floor(log2(n+2))) with fixed integer C0>=1
ask for bounded poly(N,s) randomized resplitting on any such
valid set path of dyadic capacity t>=2 through T. Output any
two capacity-t/2 children whose product maps X onto Y. For
any two supplied paths on the same pair of sets require overlap
>=2^(-b0) of the laws of K(Z) only. No relation of the original
or new pairings is required. In particular even the full
*partial* bijections need not be equal. It suffices to cover
the tasks reached from the root, closed under the replacements
above. This operation is **not constructed**.

If supplied, the Q139 refresh proof applies with the new base
and invariant: repeat n^2 2^b0 times, use independent recursive
refreshes on normalized child tasks, return only the final
path. For a fixed pair of sets let d_t bound the largest TV
distance of the returned path laws, uniformly over such pairs.
Couple scores first and then each child on a meeting. Every
pair of conditional witnesses is allowed. After meeting the
entire paths use identical coins. Hence

    d_1=0,
    d_t <= (1-2^(-b0)(1-2d_(t/2)))^(n^2 2^b0)
        <= exp(-n^2/2)

eventually. The log call count is O((1+log T)(b0+log n))=O_s(n).
Every operation is exact on its two sets on every tape.

**Time-dependent fingerprint version.** At capacity t even the
collection K can be scored by O(t B + b0) bits, irrespective of
the number of records kept from the root. Choose a fresh uniform
binary linear hash to t B+b0+3 bits on a fixed-length canonical
encoding of K (for instance the membership table of Z*).
Give the hash to the resplitter and require overlap >=2^(-b0)
on the *joint* hash and hashed value. This also suffices,
with b0 increased by one for the repetition count. Indeed for
fixed X before the fresh draw there are <=2^(t B/2) possible
midpoint sets over **all** legal outputs. The chance of even
one collision of distinct possible canonical values is at most
2^(-b0-3) by the union bound. Except there, a matching hash
and value in the coupling imply identical normalized child
tasks. This works for adaptive histories because the bound
is conditional on X before drawing. There is no inversion of
the hash in the algorithm. Hashing a private witness without
the joint overlap does not achieve the condition.

### Spending losses in time instead of printing corrections

For the robust form give each layer a budget c=floor(h/(128 T)).
Require of a capacity-t state W only

    dist(W X,Y) <= tc,       dist(A,B)=|A minus B|

for equal sized sets. At a single layer minimize this distance
over the allowed extra positions by the maximum-weight fiber
matching of [packed alignment](packed-alignment.md) Section 2,
with the enlarged core. This supplies a canonical optimum and
decides feasibility. At a longer interval split into U then V
and put A=U X and D=V^(-1) Y. Any set Z of the same size within
tc/2 of both A,D gives two valid child tasks, with only K(Z)
scored. Such sets always exist: move halfway by successive
exchanges from A to D. The two revised solutions need not meet
exactly on the middle set. After composition the distance to Y
is at most the sum of their budgets by permutation invariance
and the triangle inequality. This maintains validity over
unbounded repetitions, **without accumulating their errors**
and without assuming a length reserve. Section 4 works with
this new operation as well. Require overlap for the allowed
lossy tasks; exact witnesses alone are insufficient. The
fingerprint count above need not hold for these new scores.

One concrete law even for saturated states: choose a uniform
member of the intersection of the two balls. The overlap on
the unrenamed Z for two witnesses is the size of the intersection
of all four balls divided by the larger two-ball intersection
size, a lower bound after renaming. Compute each size by
scanning points, counting subsets by their size and up to four
intersection counts with specified centers. A point is skipped
or included, the latter incrementing the size and the counts
for containing centers. All counts have <=N+1 bits and the
dimension is constant; backtracking by rank samples as well.
Binary rejection capped at n^2 attempts has TV cost <=2^(-n^2)
to this ideal, using a fixed halfway set on exhaustion. When
A=D one can also delete up to tc/2 points and complete
canonically for free in length. No general overlap is proved:
even the normalized balls can be disjoint when two exact
midpoints have disjoint outside projections and tc<|X|.
For instance compare an identity split with canceling flips
of a fixed outside bit on a set where that bit is zero.

## 4. Fresh samples, bounded weights, and exact repair

For each trial draw X from Section 1 with the current public
weights and use Y=P(X). The provided original padded path is
always valid. Apply Section 3, obtaining a path Q. Check its
true weighted error using P and keep it only if <=1/8.
Even an arbitrarily chosen valid completion passes on the
simultaneous event of Section 1. Preallocate n^2 fresh trials
at each of n learning rounds, use the first passing one, and
fail to the exact padded source if none passes.

Initially all N points are active with weight one. Normalize
the active weights to get mu. After each passing Q double the
weight of each incorrectly imaged active point and permanently
remove points of weight >=2^ceil(n/2). Count removed weights
as frozen mass. Total mass after j rounds is at most
N (9/8)^j by the weighted error bound. At all times therefore
the number ever removed is <=

    N (9/8)^n 2^(-ceil(n/2)) <= N^(0.67)

since log2(9/8)<.17. Active mass is >=N-N^(.67) and each
active weight, a power of two, is <=2^(ceil(n/2)-1). This
proves the required cap 2/sqrt(N) for large n. For every
point never removed fewer than n/2 votes are wrong, hence
the bitwise strict majority is its exact n-bit image. Removed
points need no guarantee. The weights and removal decisions
are entirely public functions of the tested words and P.

Draw an integer in the total weight range by binary rejection
with at least 1/2 success per attempt, capped at n^2 attempts,
using fallback on exhaustion. The total failure probability
is negligible in N by the conditional trial bounds and the
polynomial number of draws. To compare, couple the entire
path outputs at each trial on identical histories. A common
failure dummy is used until charging both endpoint fallback
probabilities. The accumulated TV cost is at most poly(n)
times exp(-n^2/2) plus negligible failures. No comparison at
an adaptively selected favorable sample is assumed.

Use [Q110](../sorted-mixture.md) Sections 1-3 with alpha=1/4,
the n literal candidates on the original wires, and a selector
of the first candidate matching all majority bits, default
first if absent. Carry-save addition and binary comparison
give O(log n) binary depth including first choice among n.
Eventually this fits alpha n/16 and n<=N^(alpha/1000).
Each literal word is poly(n,s), below N^(1-alpha), and
N^(.67)<=N^(1-alpha/100). This gives exact same-wire words
of eventual common length 2^floor((1-1/80000)n). Verify and
use Q110's public maximum with s+6, padding by lengths two
and five and its finite conventions (n=0 empty, n=1 parity).
Every tape is exact; conditional on the operation, comparison
is negligible for the full words given both spellings, including
unequal lengths and poly(N) fresh calls. Q110 is an internal
printing dependency; this is not a new unconditional compiler.

## 5. What was removed

The score question here concerns poly(n)-size sets, not sparse
tables of exponential size. The original source fits regardless
of repeated touches of all wires. Only *one* unlabelled multiset
of outside profiles is scored. Score fingerprints can shrink
with time and be chosen afresh at every attempt. The samples
themselves change between learning rounds. They do not change
silently after solving a child whose exact parent constraint
would then be lost. In particular there is no assertion that
the residual operation follows from just the smaller description
bound. Even at b=0 the family of possible subsets reached by
polynomially many gates can exceed any fixed polynomial in N.
The existence of a single common image set for all witnesses
(for example the midpoint of a fixed optimal solution) does
not give a bounded algorithm for finding it.
