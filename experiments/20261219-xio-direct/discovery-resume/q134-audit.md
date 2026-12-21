# Q134 independent role audit

2026-12-20. Role 1, checkout 146675c. Requested audit of the
uncommitted [Q134](../component-probes.md), SHA-256
`4728912d91ea5d45c631d4e2d8ce81a68ded5480f2f0014a966994f95941f284`.
Line references here are for this version only. The December user
contract and [plan](../plan.md) govern. Single referee, no additional
agents; this is a direct proof read, not blind certification.

## Frozen claim T0

Q134 lines 9-31, with parameters and algorithm of lines 40-257:
for each n>=3, every supplied positive n-wire NOT/CNOT/Toffoli word
Z of length L=poly(2^n), distinct wires, rightmost acts first, any
3<=r<=n, pin setting, one selected output bit, specified triple
of distinct r-bit labels and optional fixed affine injection of
the other n-r bits, deterministically print on the same wires
the triple iff the bit of Z at that injected or pinned input is
one, fixing everything else for every initial register value.
Bounded poly(2^n,L) work and (L+1)2^O(sqrt(n) log(n+2)) gates
including all literal substitutions; nested single-word consequence
at depth o(sqrt(n)/log(n+2)) with the stated polynomial extras.
For n<3 no instance. Random choices in the proof are for existence
and deterministic conditional fixing, not output error. No claim
that different spellings give comparable words. Not an audit of
any construction using this lemma as a subroutine.

## Verdict

**Keep T0. No blocking errors found.** The proof survives at the
stated constructive scope. This is a provisional single-referee
verdict, not final multi-referee certification. In particular,
simultaneous interpolation does **not** require killing all smaller
images. A proper subgroup can even have the same marked kernel as
a winning tuple on a different component. Requiring all losers to
produce identities would be false in that case. Q134 correctly
requires only that they cannot win.

| Claim | Depends on | Finding for T0 |
|---|---|---|
| A: pin reduction and local controls, 42-53, 121-126 | [Q24 Section 1](../orbit-copies.md) | survives, including r=n |
| B: forest coloring and marks, 55-95 | elementary linear equations, [incidence review](../review-q9-q11/probes.md) | survives; no independent-edge assumption on cycles |
| C: sparse trial error (134.2), 97-126 | A, B | survives before powering |
| D: components, majority and generating leaf, 128-164 | B, C | survives even for noninvariant raw restrictions |
| E: simultaneous word interpolation, 166-197 | simplicity, [finite-word review](../binary-route/probes.md) | survives across different orders for generating inputs |
| F: leaf prescriptions and merge invariant, 199-238 | D, E | survives, including joint generation by two losers |
| T0: literal size, bounded work and nesting, 240-257 | A-F | survives with absolute exponents |

### A. Literal implementation

Completing an affine injection means extending its independent
columns to a basis and choosing the bias so the pinned setting has
the desired offset. For r>3 leave the remaining r-3 bits in the
context; the second triple meets the desired copy only, at one
point when active, and is disjoint from all other copies even if
they are active. For triples meeting only at x,

    [P,Q]=(x P(x) Q(x)).

Thus obtain one known triple at the desired setting or identity.
Affine relabeling on the register conjugates the *completed* action;
the original predicate need not be invariant under that relabeling.
Any ordered triples are related this way by independent differences.

For completeness, on d>=4 wires send the triple to all ones and
two one-bit neighbors. Partition the wires into two groups of size
at least two separating the two named bits. Flip each named bit
controlled on all opposite bits being one. The two supports intersect
only at all ones, so the commutator of these involutions gives a
triple there (choose order for orientation). Each has a spare bit.
To flip with many controls split the controls nearly equally, toggle
a spare on the first part, toggle the target on the spare and the
second part, repeat both. The initial spare cancels and is restored.
Each recursive call has a spare; split off the larger part first
for an odd number of controls. Above two controls the sizes shrink
with logarithmic depth, four copies per level. Three wires suffice
for cube-edge swaps by Toffoli conjugation, hence arbitrary triples.
These constructions act identically over omitted wires. For binary
formula controls, NOT uses unconditional triple and inverse, AND
uses the one-point commutator, and literal leaves append the tested
bit to the patterns. Five local labels suffice; eight are available.
This justifies the polynomial local factors without clean bits.

### B-C. From the coloring to deviations

The N/2 moved points of V each have N/2-1 equiprobable partners as
t varies. Thus the expected number of internal moved points is at
most (N/2)(s-1)/(N/2-1) <=4s for s=8. Exclude whole such rows
from the color operations, not from V, and correct each locally.

An endpoint mark has size <=4 and lies in its closed neighborhood.
With row degree <=8, a given marked row belongs to O(J) possible
defect marks. The possible-defect graph thus has O(NJ) vertices
and maximum degree O(J). Connected B-sets can be enumerated by
walks of length 2B-2 around spanning trees, for
N 2^O(B log(B+1)) work apart from polynomial checks. Do **not**
enumerate N^B possibilities for growing B.

For each fixed forbidden set the random variables are independent
uniform coefficients per trial and color bit. Evaluation on the
<=2B endpoints in that trial is onto: for each endpoint multiply
one separating literal per other endpoint and multilinearize.
Equality constraints on a forest have rank its edge count by
leaf removal, so the joint probability is exactly 2^(-pB).
Edges in cycles need not be independent. With pB>=2n the expected
number of forbidden sets is <=2^(-n+O(B log(B+1)))<1 eventually.
At each coefficient prefix every event is an affine linear system
in the remaining uniform bits. Its probability is zero or two to
minus its residual rank. Sum over events and choose the better next
bit by the average of its two conditional values. Thus no posterior
product estimate is used. Even the total coin count
J p (n+1)^O(B) is polynomial in N; exact dyadic arithmetic and
all prefix scans fit. One can test the initial bound and use
literal tables at the finitely many failures.

In each nontrivial trial component the retained forest covers all
its endpoints and the retained marks are connected by endpoint
incidences. Their union equals the old union, also when a mark
includes an excluded row. This preserves connections across
trials. A cluster with >=B retained edges would have a connected
B-subset of them, still a forest in each trial. Hence <B retained
edges, <=2(B-1) row-trial endpoint incidences, <=8(B-1) marked
rows and at most B-1 faulty trial indices on a nonsingleton
cluster. Singleton clusters not in any mark have no faults.

For a defect-free participant R in one color, R union V(R) is
disjoint from the analogous sets of all other participants:
an intersection implies a cross-pair by bijectivity and
involutivity. When a moves, none of V(a),V(b),V(c) can hit
a,u,v there. When fixed, the two commutators are (a V(b) u)
then (u a v), canceling the unconditional factor. External
points are restored in either case. After factoring out these
participants, the remaining net operation and its ideal action
are supported on at most the six named points and three listed
images per defective endpoint, within its mark. Entire color
products preserve clusters; their internal gates need not.
On the cluster, telescoping products by bi-invariance of Hamming
distance costs <=9 per endpoint occurrence. This proves (134.2)
and, separately, >J/2 trials correct as whole permutations there.

### D. Source rows, components and votes

The components are unions of rows and of **supports of the
individual conjugated triples**. They refine the clusters because
each A_i preserves the cluster. Each tuple entry is therefore a
product of triples internal to the respective components. It is
even there without restricting A_i itself. On a correct trial the
commutator is identity for a false row and [(a b c),(a d e)]
=(a b d) for a true row. The cluster majority restricts to a
majority of the resulting M_i on each component, not a majority
of putative restrictions of the A_i.

For any component in a cluster C, a conjugated triple meeting the
component came from some row of C, potentially **outside that
component**. Injectivity on C, not just the component, isolates
this source by its hash value. Rows in other clusters with that
value cannot contribute. For a fresh binary linear map with
u=ceil(log2(4H^2)) output bits, each distinct pair collides with
probability 2^(-u), so the expected pair count on any cluster is
<=1/8. Conditional fixing on the current list as above leaves at
most 1/8 of that list unseparated. This is deterministic shrinkage
of a count, not a product of marginal probabilities. Use at least
one hash, including in the all-singleton case.

The separated tuple now gives every row triple and every relevant
conjugated triple individually on the component. Starting from a
row, add intersecting triples until the component is exhausted.
If a new triple has two old points, conjugation by the alternating
group on the old set (size >=8, transitive on ordered pairs) and
inversion provide all triples involving the new point. If it has
one old point, commute it with an old triple there to first add
one new point by the two-old-point case, then the other. This proves
generation on the entire component, including the single-row case.

### E-F. Simultaneous interpolation and propagation

View each generating tuple as an epimorphism from the same free
group. For m>=8 simplicity follows directly as in [Q108 Section
4](../exact-probes.md): commute a nontrivial element of a normal
subgroup with a triple whose support it changes to retain a
nonidentity element moving <=6 points. A further commutator at
one moved and two fixed points gives a triple. All triples are
conjugate by even permutations (adjust parity on two unused
points) and generate by pairing transpositions.

For epimorphisms phi,psi with distinct kernels, phi(ker psi) is
normal and not trivial. Otherwise phi factors through the simple
image of psi, so the induced surjection is an isomorphism, contrary
to distinct kernels. Thus BFS in the generated pair subgroup
reaches (any triple,1) in <=(M!)^2 states. Failure for one fixed
nonidentity triple detects equality of kernels among the generating
inputs. Equal kernels mean isomorphic marked groups; different
degrees here have different orders. Keep one representative.

For any target triple on a representative, recursively prescribe
commutators of triples down a balanced tree with a leaf for each
rival representative. A leaf need only kill its own rival; one
identity child kills each successive commutator. With one
representative use single BFS, and with none the empty word.
Splitting an even permutation into O(M) triples and multiplying
over representatives gives length O(M U^3 (M!)^2) for U>=1,
since a balanced tree uses O(U^2) leaf copies. No group constants
appear in these words. Computation is polynomial in k,U,M! for
arity k, including duplicate detection. No enumeration of the
entire product group is needed.

The generator pair rule is equivariant if BFS visits formal letters
in fixed order, keeping the first word for each element, and pairs
are tested in fixed word order, not permutation-label order.
The stated cycle pairs generate by their overlapping conjugate
triples. Majority uses equality of fixed word evaluations, so it
too respects every marked isomorphism. The same applies to the
merge's first-pair generation tests. Hence interpolation propagates
from representatives to every generating evaluation.

On a nongenerating input the output lies in its proper subgroup.
If one child pair generates, the six entries necessarily generate
and a winning child is selected with the correct third coordinate.
If neither generates but all six do, the prescription is explicitly
three identities. If the six do not generate, their word values
cannot generate either. Thus a first-pair win propagates exactly
by OR even when two losing children together generate. All node
words are evaluated on the same components. The final rowwise
affine conjugation sends the simultaneous (a b d) cycles to the
specified cycles without changing contexts.

### Size

At a leaf there are 2^u=O(B^2) hash values and O(B^3) tuple
coordinates. A cluster has <=H=8B rows and <=M=64B points.
Record truth bits and u-bit hash labels in cluster order. Give
the <=18(B-1) exceptional triples (trial, local point, image);
each costs O(log(B+1)) bits, since trials and points are O(B).
This recovers every A_i on the **cluster**, hence also the
restrictions of all conjugated hash entries, even if a component
does not determine its own sources. A component subset and ordering
cost <=O(M log(M+1)) additional bits. Thus after literal local
deduplication U<=2^O(B log(B+1)); this is a count, not the
cost of recomputing a color from a global row number. At a merge
the six permutations give U<=M(M!)^6 directly. Precomputing the
actual table restrictions and deduplicating may cost poly(N,L)
but adds no factor N in the printed word.

Each color test has depth O(B log(n+2)), including XOR via fixed
Boolean gates, exclusions and p-bit equality. Hash equality uses
depth O(log(n+2)). The raw trials cost
(L+1)2^O(p+B log(n+2)) each. Per leaf and merge, the bound in E
and M!<=M^M give at most 2^O(B log(B+1)) literal copies of the
maximum preceding length per coordinate, including inversions.
There are O(log(n+2)) balanced levels including the leaves. With
B=Theta(sqrt(n)/log(n+2)) eventually, p=O(sqrt(n) log(n+2)),
the log multiplier is

    O(p+B log(n+2)+B log(B+1) log(n+2)) = O(sqrt(n) log(n+2)).

The pin adjustments cost a constant number of copies and polynomial
extras. Reversal implements negative occurrences. Every intermediate
word and all bounded BFS, coloring, hashing and table calculations
are polynomial in N,L. At d nested single-word calls including
polynomial extras, replace L by L+1 to absorb the additions.
The log multiplier is O(d sqrt(n) log(n+2)), which is o(n) at
the stated depth; this does not cover unpriced fan-out.

## Regressions

Standard library Python 3.14.4, deterministic exhaustive or fixed
tests, no seed. From the repo root at the base above:

    python3 -B experiments/20261219-xio-direct/check_component_probes.py
    python3 -B experiments/20261219-xio-direct/discovery-resume/check_q134.py

The first reproduced [Q134's output](../component-probes-results.json)
including 48 noninvariant restrictions and its mixed-group example.
The [independent script](check_q134.py) and [raw results](q134-results.json)
add the following regressions:

* All 64 simple graphs on four rows and all binary colorings:
  rank of edge equalities equals the retained forest edge count.
  All 4,096 pairs of such graphs preserve the marked partition with
  the script's extra endpoint marks.
* 20,449 two-row partial matchings of up to three cross-pairs, with
  arbitrary label alignment, including 13,418 faulty trials.
* A three-row bad trial moves the D source of row 2 into the component
  of rows 0,1. Distinguishing 0 from 1 alone is not enough to isolate
  that source. All eight truth vectors retain the correct majority.
* Simultaneous explicit merge words at degrees 8 and 16, including
  odd relabelings, jointly generating losers, and the degree-8 winner
  embedded into degree 16 fixing the other points. The embedding has
  the same kernel and receives the embedded winning values, not the
  identity, but cannot win. The script constructs special separating
  commutators and explores ordered triples, not a giant product BFS.

No staged conditional probability multiplication or cached sampling
occurs in T0. These finite checks are not a proof of general
interpolation or a comparison experiment. No repair to Q134 was
needed. The remaining limitation is external to T0: efficient
conversion of a *supplied* spelling gives no general discovery or
comparison guarantee for that spelling.
