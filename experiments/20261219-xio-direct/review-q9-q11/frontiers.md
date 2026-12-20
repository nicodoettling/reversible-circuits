# Moving cuts and one-coordinate repairs

20 December 2026. **Keep, partial; internal proof.**
[Q40](../window-cosets.md) audit and a direct construction for
[December B](../plan.md). This is a deterministic comparison of
whole descriptions, not uniform sampling. No assumptions. The
new sufficient conditions concern arbitrary whole paths, not a
variation estimate summed along Q35 moves. I have not established
them for every polynomial-size endpoint.

## 1. Q40 check

**No blocking issue.** For whole-window moves the coset invariant,
the m+1 sweep and the deterministic selector all check out. With C
the committed prefix and D the current window product, D H_i is
C^(-1) P_i H_i, since the current last factor S_i belongs to H_i.
Thus possible committed spellings agree; there is no need to identify
the temporary last factor. Empty private intervals and m=0 cause
no exception. For translated menus the new private product between
two overlaps is V_i B_i U_(i+1), in that order. Keep the original
spelling labels under this change of coordinates.

Section 3 also checks out. At a cut splitting the inverse pair the
literal prefix quotient contains the single D_0(U). Closure permits
programs far longer than the original L inside the counting proof:
no claim is needed that each such program itself occurred in a root.
The address indicators have disjoint support, hence genuinely give
2^(2^h) choices. The union bound uses only the elementary insertions,
not this many products. The constraints there concern one common
schedule, no preprocessing, and success of the component test.

## 2. A smaller whole-pair objective than state meeting

Here is the observation I use in place of [Q39](../meeting-lists.md).
Encode states as paths of a common length s, with a fixed starting
vertex and endpoint. Order the possible next vertices, with at most
poly(N) choices from any vertex. At a stage with i steps frozen,
suppose we can find, for a given current path, the least continuation
in a search family containing this path. Only an improved **next**
vertex is actually needed. The family can depend on the current
path. It must cost bounded poly(N,s) to search; it may implicitly
have exponentially more members than can be individually listed.

At this stage replace the path by the found continuation whenever
its next vertex strictly decreases. Otherwise freeze that vertex
and go on. This takes at most s times the branching bound in strict
improvements, regardless of changes anywhere later in the path.
We do not descend an exponentially long lexicographic order on
whole paths. The following is sufficient:

    For any two current paths with the same frozen part but different
    next vertices, at least one admits a strict decrease of its next
    vertex in its own search family, preserving the frozen part.    (F)

It suffices on paths reached at the tests, including their iterations.
In particular one can prove it on all paths of length s to this
endpoint. Indeed if the two runs freeze different next vertices,
apply (F) to their two stopping paths. This contradiction proves
equality inductively. There is no need for the new vertices to
agree, no bound on the number of unrelated suffix changes, and no
particular executable path from one original to the other.

This trades Q39's common successor for **ordered progress**, not
just intersection of next-symbol lists. Intersection at a symbol
worse than both current symbols would not prove (F).

## 3. Direct states with all affine frame changes free

Use the positive n-wire NOT, CNOT and two-control Toffoli symbols
with distinct wires, rightmost acts first. Take execution order in
this note: if F is the current permutation a new gate g gives g F.
Compute all tables explicitly. Work over F2 with Boolean functions
on the original n bits. For a permutation F put

    V(F) = span(1,F_1,...,F_n).

This has dimension n+1 and determines F up to an invertible affine
output change. Conversely a subspace of dimension n+1 containing 1
is a valid vertex if and only if a basis completing 1 gives a
permutation. Check this directly; all such bases differ affinely.
Use canonical reduced bases for identification and ordering.

Use a stay and all edges that cost one Toffoli in arbitrary affine
coordinates. The exact neighbor list of X is obtained as follows:

* Choose a nonzero binary linear functional l on X annihilating 1.
  Choose a,b in ker l independent modulo constants, and c in X
  with l(c)=1. Use

      X' = ker l + span(c + a b).                                (A)

Indeed take a basis of ker l starting with 1,a,b, append c, use
that coordinate system, and add ab into c. This works from any
representative of X. Conversely the unchanged coordinates and 1
span such a kernel for every Toffoli step. The choice of c within
its coset is immaterial. The product ab is not affine in those
coordinates, by evaluating the two independent controls. Thus
adjacent distinct vertices have intersection of codimension one.
There are at most 1+2^(3n+2) choices including the stay, even
though listing all invertible affine changes would be too costly.
Order the stay first at every vertex, then the other neighbors in
canonical order. Thus the globally least path of length s uses the
minimum possible number of Toffolis: any stays can be moved to the
front, and a longer initial string of stays wins. This observation
defines a reference path, not an algorithm to find it in general.

Fix the polynomial gate bound s=s(n). An original projects to a
path from V(id) to V(P) in s steps by retaining the Toffolis and
padding with stays. Paths are themselves the states: no original
affine data need survive. Every such path lifts deterministically
to P with O((s+1)n^2) positive gates: pick the first certificates
for (A), change basis by binary elimination (swaps by three CNOTs,
translations by NOTs), perform the Toffoli and change to the next
canonical basis. At the end apply the affine correction to the
actual table P. Start from the literal input coordinates. Neither
the existence of the projection nor the lift asks for extra wires.
This proves closure under arbitrary legal length-s path repairs,
even if the lifted word exceeds s. The algorithm acts on paths,
not on successive re-parsings of their lifts.

For n>=3 pad for example to 2^floor(n/2)+6 eventually, with an
even neutral pair and the length-five identity obtained by toggling
one Toffoli control before and after the second of two Toffolis
and cancelling the resulting CNOT. More explicitly, on controls
a,b and target c, run T, NOT(a), T, NOT(a), CNOT(b,c). Increase
the public bound to cover the lift plus six for the finite small
prefix; use the [Q32](../fixed-subcubes.md) finite conventions,
including the parity exception at n=1. These give correctness on
all inputs. On any pair that reaches the same path the entire
word is identical, also for repeated calls. This application has
no scalar or shuffle dependency.

## 4. A source-dependent search, with arbitrary changes of cut

Build a dictionary of poly(N,s) vertices from the current path
containing all its vertices. For example take every path vertex
and all vertices at graph distance <=d from it for a fixed d.
Take the **induced graph**, not a union of prescribed schedules.
Keep the frozen part. From the endpoint mark all possible suffix
starts by backward reachability for each remaining length, using
(A). From the frozen end choose the least marked successor, and
continue similarly. This implements Section 2 in bounded poly(N,s)
time. It searches over all timings, returns, and changes of frame
at once. It needs no enumeration of the paths. The cap s does not
grow, and dictionaries are discarded and rebuilt after improvements.

One sufficient witness for (F) is a splice on **just one** side:
before some later vertex of that path, give a segment of the same
length from the frozen end to that vertex, starting lower and lying
in the dictionary. The rest can be retained literally. Alternatively
use any later return into the old suffix with enough remaining
steps to finish; stays absorb slack. In particular, if the path
with the smaller next vertex can be followed for a while in the
other dictionary and rejoin the other suffix on time, this suffices.
There is no requirement on how far apart the two paths get after
the rejoining point. Even the intermediate visits to the dictionary
need not respect the order of the supplying cuts.

**A one-pass pair guarantee, without a closure test.** Begin the
algorithm by taking the least whole path in the initial dictionary
(including tie-breaking the suffix even if the first letter stays).
If both original dictionaries contain the globally least length-s
path to this endpoint, both runs are then identical and can never
improve. Merely containing *some* shared path would not prove this.
This version requires the inclusion on just these inputs; the
iterated (F) version needs no inclusion of the global minimizer
in either initial dictionary.

## 5. Rank rather than distance in a spelling

The following larger dictionary can be built with no new inputs.
For two valid vertices put

    r(X,Y) = n+1 - dim(X intersect Y).

By (A) it is a lower bound on the number of non-stays in a segment
between them. Fix constants b,d>=0. For every ordered pair X,Y of
current vertices form the list of spaces starting from X+Y and
adjoining at most b products of two already present functions,
one product per step. Include the starting space. Each space has
dimension <=2n+1+b, so there are at most

    (b+1) 2^(2b(2n+1+b))

choices per pair. For each such space L and **each** current
vertex Z, list the valid vertices U contained in L with
r(U,Z)<=d. For instance enumerate subspaces of Z of codimension
<=d as kernels of <=d linear forms, then extend them by at most d
elements of L. Check containment, dimension and permutation
validity. This is 2^O(n) choices at fixed b,d. Duplicates are
irrelevant. Include all old vertices and the Section 4 dictionary.

**Proved coverage.** Consider any candidate segment between X,Y
whose vertices together span at most b dimensions beyond X+Y.
In particular <=r(X,Y)+b non-stays suffice, but arbitrarily many
steps reusing the same space are fine. The span of *all* its
vertices, including the two ends, is one of the enumerated L's.
Indeed, growing from X along the segment, every step adds at most
one dimension by (A). Hence the stated non-stay bound implies
dimension at most n+1+r(X,Y)+b, and X+Y accounts for n+1+r(X,Y).
Now start instead with X+Y and follow the same steps. Whenever
a dimension is new, adjoin ab from (A), whose factors are
already available. This gives exactly the same final span, with
at most b additions. This argument bounds **dimension in excess
of X+Y**, not degree, depth, or the number of available linear
forms on an actual wire at one time.

Consequently the segment lies in the dictionary if each of its
vertices has rank distance <=d to *some* current vertex. These
witnessing current vertices need not lie between X,Y. The extra d
coordinates need not have short formulas, nor is a gate-distance
bound between the nearby vertices required. Importantly, the
constants are **per segment**, not per word: one can concatenate
any number of such segments with endpoints among the current
vertices, in any order, and (subject to the length cap) the search
covers the entire result. No certificate needs to be printed.

In particular, for the globally least path cut at any set of shared
vertices with those segment and rank bounds relative to each
original, Section 4 gives agreement on the entire pair. The cuts,
ambient spaces and nearby charts may be different on the two sides.
For (F) only an improving prefix splice needs these bounds. This
also covers the following concrete perturbations of a preferred
path: insert arbitrary closed excursions within the padded budget;
inside each near-minimal segment replace portions by different
routes retaining rank-d coverage of the old intermediate charts;
perform arbitrary affine frame changes throughout. The excursions
need no rank bounds. The claim is about the preferred path being
covered, not about recognizing or undoing each perturbation.

For clarity, rank proximity alone would not have justified the
enumeration. Even keeping n-1 literal inputs, the last coordinate
can be x_n plus an arbitrary function on those n-1 bits. It is the
ambient-space argument that avoids listing those possibilities.
At b=0 no products have to be guessed at all. For d=0 the ordered
path can still differ by arbitrarily many excursions.

**Gap.** I do not have a proof that every pair of stopping paths
admits an improving splice on one side at fixed b,d, or that the
preferred path always has the stated coverage. In particular a
small rank lower bound on the *whole endpoint* does not imply a
small excess for its short descriptions. The proven progress is a
whole-pair criterion and an explicit reusable search that can
change its constraints, including its local ambient spaces, at
arbitrarily many independently chosen cuts. It is not a general
solution of B.
