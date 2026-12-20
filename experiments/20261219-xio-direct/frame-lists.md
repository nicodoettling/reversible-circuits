# Q42. Listing reversible coordinate systems by two small lists of directions

20 December 2026. **Author proof, restricted and conditional results.**
Direct [December B](plan.md), no outside premise. Extends the independent
[frame search](review-q9-q11/frontiers.md) and
[signal space search](binary-route/meeting.md). This is not a general
bound on the number of frames. The exponent in the **output** can
be any fixed rational strictly between zero and one on the stated
classes. Work is polynomial in N=2^n and the fixed polynomial word
bound s, not necessarily polynomial in n.

## 1. Coordinates and the local problem

Use chronological order for paths. Printed positive n-wire NOT,
CNOT and Toffoli words (distinct wires inside a gate, controls
unordered) act rightmost first. For a permutation F use the frame

    [F] = span(1, F_1,..., F_n)

of functions on the N original inputs, over the binary field. It
represents F up to invertible affine changes of its output bits.
Every valid frame has dimension n+1 and gives a bijection in every
basis modulo 1. Test by explicit evaluation. Use canonical reduced
bases. The fixed start and end are [id] and [P] from the common
table P.

Recall the undirected graph in the two notes above. A move under
affine changes and one Toffoli has form z -> z+v a(z)b(z) in any
basis, with a,b independent affine forms modulo constants and v a
nonzero direction killed by their linear parts. Extend the controls
to coordinates in the annihilator of v and choose a final coordinate
taking linear value one on v. This proves realizability. The
converse follows by writing the changed target in the old basis.
There are <=4 N^3 choices before deduplication. Remove loops for
shortening. Chronological frames of a supplied circuit give a path of
length <=s, with all affine gates absorbed. Conversely a chosen path
lifts deterministically to P: implement the chosen changes of basis
by elimination, the selected Toffolis, and the final affine change
to the exact P. Initial and final basis changes are included. Cost
O((s+1)n^2) positive gates for n>=2. No ancillas. The path does not
have to occur in either original description.

[Q41](shortening.md) applies directly to this graph. In any undirected
graph with listable neighbors, it suffices to shorten **critical
walks** of length <=s+1: both proper flanks are shortest but the
whole walk is not. Minimize by strictly shortening intervals. From
a residual shortest path of length m starting at U, probe each
neighbor W in canonical order by prepending the edge W -> U and
shortening again. Distance m-1 selects exactly the possible first
steps. Use the first and continue. Only endpoints and path lengths
are checked, not equality of chosen frames at intermediate cuts.
The same call bound holds with the maximum degree in place of
alphabet size. Randomized success may be amplified as in Q41.
A shortest path of zero edges gives an affine, not necessarily
identity, endpoint. The inverse issue in Q41 needs only undirected
edges here, not a Cayley graph.

We now give two ways to list candidates for a cut, including cases
where the supplied space exceeds the frame dimension by a **linear**
amount. The key distinction is between a function that is available
as a coordinate and one that could occur in a bijective labeling.

## 2. A deterministic subspace list

Let T be a listed subset of F_2^d containing zero, d<=C n with C
fixed. Seek k-dimensional linear spaces H contained in T. Fix a
constant integer p>=1. For a candidate H define

    a_H(c) = |T intersect c| / 2^k,        c a coset of H.
    M_p(T,H) = sum_c a_H(c)^p.                                    (42.1)

**Lemma.** In poly(N) work one can list a collection consisting only
of valid H and containing **every** H for which

    (2 M_p(T,H))^k <= N^A                                         (42.2)

for any fixed positive integer A. The algorithm does not know H or
the coset densities. In particular any fixed upper bound on this
moment suffices, taking A large enough. A singleton zero space is
automatic.

**Proof.** Enumerate p-1 arbitrary vectors t_j of T, allowing
repetitions. Form

    T' = T intersect (T+t_1) intersect ... intersect (T+t_(p-1)).

For the proof only, take the t_j independent uniform in H. All H
survive for these choices. In a coset c each of the |T intersect c|
original elements survives with probability a_H(c)^(p-1), so the
expected size is 2^k M_p(T,H). Some enumerated tuple therefore has
|T'| at most this bound and preserves H. No factor for simultaneous
success on all H is needed: union the resulting lists.

For each tuple try all subsets of k pivot coordinates, at most
2^d. Some such projection maps H bijectively to F_2^k by linear
independence of the pivot columns. Let L_y be the elements of T'
projecting to y. Skip the projection if some list is empty. Choose
a basis of F_2^k greedily in nondecreasing order of |L_y|. At
least half the patterns have list size at most twice the mean,
and **strictly more than half** do when the mean is positive:
otherwise the larger lists alone exceed the total. These patterns
span, since a proper subspace has at most half the elements.
Thus each chosen list has size <=2 |T'|/2^k. Skip if the product
of their actual sizes exceeds N^A. For the witnessing projection
and tuple this cannot occur. Enumerate one lift per basis vector,
span the lifts and check every element against T. The true lifts
occur. This proves the claim with bounded work, including failed
projections. Taking p=1 uses only the raw density. The actual
product test may succeed even when (42.2) fails.

A useful sufficient bound is a union of k-spaces H_j and an
arbitrary exceptional set E covering T. For any one sought H,

    M_p(T,H)^(1/p) <= M_p(E,H)^(1/p)
             + sum_j 2^(-(1-1/p)(k-dim(H_j intersect H))).       (42.3)

Indeed H_j occupies 2^b cosets at density 2^(-b) when the rank
distance is b. Apply the triangle inequality for finite p-norms
to the coset densities. Thus for p>1 even many other systems do
not matter if there are boundedly many at each distance and the
exceptional moment stays bounded. Merely knowing that some frames
exist does **not** give this cover of T from above.

## 3. Two ways to use the lemma

Suppose a public or locally computed space D contains constants and
has dimension 1+d, n<=d<=C n. Work modulo constants, choosing
representatives h_1,...,h_d once. Let h(x) be their vector.
If the N rows are not distinct no frame lies in D.

* **Output masks.** Take k=n, T containing zero and all masks a for
  which a dot h(x) takes each value N/2 times. An n-space H subset
  T is exactly a frame modulo constants. Indeed for any basis of H
  the indicator of an output value y is the product over coordinates
  of (1+(-1)^(bit+y_i))/2. On averaging, all nonconstant terms
  vanish by the mask test. Every y occurs once. Conversely a
  bijection gives every nonconstant mask balanced.
* **Input differences.** Take k=d-n, T consisting of zero and every
  vector **not** equal to h(x)+h(y) for distinct inputs. H subset T
  is exactly an allowed kernel: projecting modulo H gives N distinct
  points in dimension n and hence a bijection. Convert to the frame
  of masks H^perp in the original coordinates.

Both T are explicit with poly(N) work. Use the union of the two
lists. The same candidate need pass only one test. Each basis or
kernel defines a whole frame, with no need to identify the originally
used basis. Testing only the individual basis functions for balance,
rather than all their nonempty sums, would be incorrect.

**A family with large overshoot.** Let n=2a and take any valid
frame, with coordinates written as two field elements x,y in a
binary field of size 2^a. Enlarge the space by all a coordinate
bits of the field product xy. For a nonzero binary linear form
l on that field, consider
l(xy)+b(x)+c(y) for any binary linear forms b,c. Summing its sign
over y gives zero except when the functional l(x times -) equals
c. The map x -> l(x times -) is a linear bijection, since
multiplication by a nonzero field element is onto. There is one
such x and the full sign sum is plus or minus 2^a, not zero.
Thus the extra bits are independent modulo the frame and **no**
mask involving one or more of them is balanced. The mask list is
exactly the old space, and the procedure finds it deterministically
from any mixed basis. This demonstrates that constant overshoot
is not necessary. It is not a recipe for public spaces for arbitrary
endpoints.

The opposite extreme occurs on adjoining low-complexity controls.
For example if the extra independent functions depend only on u<n
fixed frame bits, every mask involving any of the other n-u bits
is balanced. For each coefficient vector on the extras, at least
1-2^(-(n-u)) of that coset is balanced. Thus (42.1) for the frame
can be exponential even for fixed p>1. This is a limit on the
particular sufficient test, not on the original sampler.

## 4. Consequences and the unresolved bound

**Endpoint version.** From P alone compute poly(N,s) choices of
lengths T<=s, cuts including 0,T with gaps bounded by a fixed
integer g, and lists of poly(N,s) spaces D per interior cut as
above. If for one such scheme a path lies at each cut in some
listed space with (42.2) for the masks or the kernel, there is
an identical complete output on every spelling of P. Form the
lists, fix endpoint frames, try all paths of length equal to the
gap between consecutive cuts from each left candidate, and use
backward reachability to get a first complete path, fixing all
ties including choice of scheme. Cost poly(N,s), since g is
constant. Use the first verified success, not any private witness.
Even for **different** charts at many cuts, there is no product
of their list sizes in the running time. This also extends the
renderer in [the signal-space note, Section 4](binary-route/meeting.md):
use its forward and backward spaces J_i where available, or
use the old constant-excess test or this list test separately at
each cut.

**Local version.** The same construction may instead use spaces
from a supplied path of length m. For example include the sum of
the frames in each contiguous interval of <=n steps (dimension
<=2n+1), and any constant number of product adjunctions there,
as in [the rank search](review-q9-q11/frontiers.md). Try all
shorter lengths, or just m-1,m-2, with a list at every cut.
Union with the old frames, constant-radius balls, and the earlier
rank search. A sufficient condition is that for every critical
path of length <=s+1 some shorter path has this coverage, with
gaps <=g between covered vertices. No other paths need this
property. It does not require the same preferred frame or
matching signal space across any pair of descriptions. The
shortening procedure and first-step probes of Section 1 then
give a canonical path, even if the local search picks unrelated
alternatives or some longer available shortening.

In either case verify the endpoint and pad to a public bound
as in [Q41](shortening.md), increasing the finite length bound
to cover O((s+1)n^2) before the extra six gates. On failure use
the original, preserving exact functionality on all tapes.
The endpoint version has zero gap on its class. The local
criterion would give zero gap universally if proved with the
stated quantifiers; both cover all fresh calls and known inputs.

**Not established.** Neither a universal endpoint scheme nor the
coverage of all critical paths follows from the moment lemma.
In particular, no assertion about the intermediate tables being
independent or random is justified. The calculation in Section 3
shows why dimension alone neither certifies nor rules out this
method. The lemma is a listing procedure for coordinate systems
in a supplied table space, not a source of those spaces.

## 5. Verification

[Finite checks](check_frame_lists.py), [raw counts](frame-lists-results.json).
For every subset containing zero in dimensions through three and
every possible target dimension, compare the listing for p=1,2
and caps 1,2,4,8,16,512 with exhaustive subspace enumeration.
There are 6,492 runs and 5,434 required inclusions; every reported
space is valid. For every set of 2^n distinct rows of length d,
0<=n<=d<=3, compare direct injectivity to both tests (722 checks
on 122 row sets). In the field example with four input bits and
two extra bits, all 16 balanced masks including zero and all four
permitted kernel directions including zero are precisely the
predicted ones.

The shift intersection can be essential for this algorithm at a
fixed enumeration cap. In nine bits take H to be the space of
the low three bits. Include H and for each low pattern include
four other points using distinct nonzero high parts for **all** 32
points. Only the low bits can be pivots for H. Raw cost is 5^3.
Here M_1=5, M_2=1+32/64=3/2. With cap 32 the one-shift procedure
lists H and the unshifted one does not. This is a finite example
for the abstract list, not a claim about special reversible inputs.
