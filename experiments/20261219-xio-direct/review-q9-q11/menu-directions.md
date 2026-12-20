# Rebase an entire computation from an unordered pool of translations

20 December 2026. **Keep, partial; internal proof.**
[Checkpoint](menu-checkpoint.md). [December B](../plan.md), N=2^n,
positive n-wire NOT/CNOT/Toffoli, distinct wires in a gate, rightmost
acts first. Prefixes and paths below use execution order. No premise,
extra wire, comparison oracle or uniform-fiber claim.

The new transfer uses a table of **individual permutations of the
input records**, without cut indices, frame coordinates, a basis,
or a prescribed time order. It may omit even a large constant
fraction of the directions of every intermediate coordinate system.
I give a deterministic way to turn it into new coordinates, compose
different choices at successive cuts, and pay for the actual changes
of coordinates. The expensive internal labels are not printed.

This is different from [Q42](../frame-lists.md): the ambient group
of record permutations is not a vector space of dimension O(n);
the algorithm uses commutation and transitivity, not enumeration
of the input/output signal span. In contrast to [Q39](../meeting-lists.md)
one version needs no hypotheses on any subsequent compilations.
I have no unrestricted way to generate a suitable **common** pool.

## 1. Statement

Use the full table of the endpoint P. For any numbering F of the
N input records by n-bit strings put

    H(F) = { F^(-1) T_v F : v in F_2^n },     T_v(z)=z+v.

This is a regular elementary abelian group: for any two points
there is exactly one element sending the first to the second.
It is the affine frame of [relays](relays.md), with arbitrary
affine changes on the output of F immaterial. We count individual
tables in its intersection with a set, not just independent ones.

Fix constants alpha in (0,1] rational, C>0 and let

    |M| <= N S,        1 <= S <= 2^(C sqrt(n)).

M is a set of fully specified point permutations. In particular
S may be any polynomial in n. Assume it can be generated from P
alone in poly(N,s) work for the endpoint version. Separate pools,
each meeting this bound, can be tried in parallel for different
cuts: allow poly(N,s) pools in all. No assignment to cuts is needed.

**Transfer.** Suppose some path F_0=id,...,F_l=P has l<=s(n)
for the fixed polynomial source bound. A step may be one original
gate or, more generally, any permutation affine on the members of
a partition into affine spaces of codimension <=c, c a fixed
constant. For each interior i require, in some available pool,

    |M intersect H(F_i)| >= alpha N.                               (1)

Then deterministic poly(N,s) compilation gives an O_(alpha,c)(s+1)
times poly(n) positive same-wire word, chosen from the endpoint
alone. In particular a public 2^floor(n/2)+6 length works eventually.
All equivalent spellings give identical full words on this class.
There is **no** bound on dimension of the span of signals along
the path and no assumption on how often a direction is replaced.

For general input words, taking the union of H(F_i) over their
own prefixes always supplies a pool of size <=(s+1)N with alpha=1.
This proves universal **renderability** of the representation,
not universal agreement of that representation. Section 5 gives
a source-dependent comparison and Section 6 allows partial data.

## 2. A deterministic filter

Fix a target H=H(F) satisfying (1) for the proof only. There is
a subgroup K of H of codimension at most

    d=floor(log_(3/2)(1/alpha)),        beta=alpha 2^(-d)

such that A=M intersect K has >=beta N members and no proper
subgroup of K contains more than 3/4 of A. Start at H. If a
hyperplane contains more than 3/4 of the surviving entries,
pass to it; density inside the group multiplies by more than
3/2. Every proper subgroup lies in a hyperplane. This proves
the bound and in particular A generates K. We never enumerate
subgroups of the original H.

We will list poly(N) sets J of permutations, one satisfying

    A subset J subset Cent(K).                                     (2)

Here Cent denotes point permutations commuting with every element
of the indicated group. For every x not in Cent(K), the elements
of K commuting with x form a proper subgroup, so at least |A|/4
of A do not commute with x.

Fix an origin o. Group M by the image of o. Do not use bins of
size >32 S/beta for the following sampling step only. At most
beta N/32 bins are lost; each bin contains at most one element
of H. Let B be the remaining images for A, b=|B|/N>=31 beta/32.
For a bad x in M outside Cent(K), let B_x consist of the images
in B whose A elements commute with x. Then

    |B_x| <= 3 |A|/4 <= (24/31) |B| < (4/5) |B|.

Sample a short list of images y. At each image guess **one entry
from its small bin**. Retain all members of the original M
commuting with all guessed permutations, obtaining M'. For the
right choices all of A survives and at most beta N/16 bad entries
survive. Now keep in J the members of M' failing to commute with
at most beta N/8 members of M'. All of A pass and every bad
entry fails. This second filter is essential: it gives exact
centralization, not just a small proportion of unwanted tables.

### Enumerating the samples within the budget

Independent uniform images would work with sufficiently many
tries. Here is a deterministic implementation so no rare success
or simultaneous coverage assumption is needed. Take a symmetric
stochastic matrix R on the N images with uniform stationary
probabilities, at most poly(n) choices of equal mass per row,
and norm <=lambda=beta/64 on mean-zero functions.

For clarity one explicit construction is by XOR with one of t
shifts, allowing repetitions. For a nonzero binary mask a the
character chi_a(x)=(-1)^(a dot x) has eigenvalue the mean of
chi_a on the shifts. These characters and the constant are an
orthogonal basis by cancellation. Set z=1+lambda. For independent
uniform shifts the expected sum over all nonzero a of
z^(sum chi_a) + z^(-sum chi_a) is

    2(N-1) ((z+1/z)/2)^t < z^(lambda t)

for t=ceil(8(n+1)/lambda^2): use log z>=3 lambda/4 and
log((z+1/z)/2)<=lambda^2/2 (natural logs). Fix the shifts by
conditional expectations, trying all N choices with the same
factor to the power of the remaining count. Exact rational
arithmetic takes polynomial work and bit lengths. The resulting
maximum absolute nontrivial eigenvalue is <lambda.

Use a uniform start and a walk of u vertices, u odd. For a
set of density p the chance of staying inside it throughout is
at most p(p+lambda)^(u-1); if p>lambda it is at least
p(p-lambda)^(u-1). Indeed restrict R by the set's diagonal
indicator on both sides. Its norm is <=p+lambda by splitting
off the constant projection, and its Rayleigh quotient on the
normalized indicator is >=p-lambda. The chance is p times the
corresponding matrix moment of order u-1. For the lower bound
apply convexity of the **even** power in the spectral expansion.

Conditional on staying in B, the chance of staying in any fixed
B_x is therefore at most

    ((.8 b+lambda)/(b-lambda))^(u-1) <= (5/6)^(u-1).

Take the least odd u>=3 making S(5/6)^(u-1)<=beta/16.
The conditional mean bad count is at most beta N/16. Some walk
and choice of the true A entries thus have the required property.
This conditioning is an existence calculation only. Try every
walk and choice, at most

    N t^(u-1) (32 S/beta)^u = 2^O_(alpha,C)(n)

since u=O_alpha(1+log S). A bin with no available entry gives
no guess. Repeated images need no special case. Apply the filter
to every attempted tuple. Work per tuple is poly(N) on explicit
tables. No entry outside the supplied set is queried.

## 3. From an ungrouped filter to actual new coordinates

For each J, draw the graph of its actions and inverses on the N
points with individual colors. In each connected component U,
list its color-preserving automorphisms by trying the image of a
root, following all colors, checking consistency and bijectivity.
There are at most |U| since the action is transitive there. No
choice of an isomorphism between two different components is needed.
Take all elements of the **center of this automorphism group**
whose square is identity. They form an elementary abelian group
Z_U. A nonidentity automorphism fixes no point, by propagation.

Under (2), K preserves each U since it is generated by A.
Its restrictions are automorphisms since J centralizes K. They
also commute with every automorphism of U since every such
automorphism commutes with the generators A. Thus

    K|_U subset Z_U,       |Z_U|>=|K|>=N/2^d.

In particular there is no need to identify the original K or
synchronize its basis between components. The **second** use of
commutation, to put K in the center, matters: the automorphism
group itself need not be abelian.

Pick deterministic binary bases of the Z_U and origins of their
orbits. Allocate each orbit a contiguous aligned block of size
|Z_U| in the n-bit space, largest first with fixed ties. Earlier
allocations are multiples of the next size. Within an orbit use
the translation vector from its origin as the low bits. This
defines a table C_J on the input records. All groups, bases and
orbits use direct scans and multiplication of known tables.

On each K-orbit the map C_J F^(-1) is affine in the F coordinates:
the K action there is by ordinary translations and the inclusion
into Z_U is an injective homomorphism, hence a linear map on
the direction space. The K-orbit is an affine flat of codimension
<=d in F coordinates; its image is an affine flat of the same
size. Different orbit maps and directions are allowed. Thus
for every successful original cut at least one of the proposed
new labelings differs from it by a piecewise affine bijection
of codimension <=d. The compiler does not print that bijection
or the original labeling. A filter not satisfying (2) is harmless:
its table is still a bijection and edge tests below are explicit.

## 4. Joining without printing the intermediate permutations

Use id and P as extra end labels. Between any two proposed
numberings C,C' test whether C' C^(-1) is affine on a partition
into flats of codimension <=q=2d+c. This test passes between
the successful new labels at consecutive original cuts. Indeed
the inverse of an affine-on-pieces bijection has the same bound
on its image pieces. On composing two such maps, intersect the
old pieces with the affine preimages of the next pieces there:
the codimensions add at most. Use the two changes at the cuts
and the original step. An ordinary gate has c<=2, by fixing
its controls, with affine steps even cheaper.

List all flats by at most q linear equations with constants.
Enumerate partitions by at most 2^q of these flats, testing
disjointness, coverage and affine restriction by table scans.
This costs N^O_q(1). The bound q is fixed. Find a path of at
most s steps among all proposed labels by ordinary reachability
with fixed ties, using the least acceptable length, not fixed
cut times. No paths themselves are enumerated. The path of
successful new labels proves existence under (1).

**Printing an edge.** Suppose a permutation maps a partition
of at most 2^q affine pieces of codimensions q_i<=q affinely
to the image pieces. Arrange both sides into the same contiguous
aligned blocks of sizes 2^(n-q_i), in decreasing size. Here is
an inexpensive alignment that is itself affine **on each
piece**. On the input side intersect all the direction spaces
and choose coordinates making the intersection the low n-r
bits, r<=q 2^q. Each piece is a union of whole low-bit rows,
with row indices forming a flat of dimension r-q_i. Assign that
flat affinely and bijectively to the row indices of its assigned
block (also a flat). Together these choices permute at most
2^r row indices. Realize this permutation on the r high bits
with low bits untouched using string swaps and a borrowed bit.
The coordinate change uses affine elimination. Do the same on
the output side, possibly with a different r. In aligned
coordinates apply an invertible affine map on the n-q_i
variable bits in each block, controlled on its q_i fixed bits,
then undo the output alignment.

By the positive borrowed-bit rule in [Q24 Section 1](../orbit-copies.md)
and [Q21 Section 2](../balanced-pool.md), mixed controls and
the swaps cost poly(n) per elementary operation, without
initialized wires. Eventually n>q 2^q+3, so even after adding
the block controls to an elementary affine operation there is
an unused bit. The price is poly(n) times O(2^(q 2^q)+2^q),
which is polynomial in n at fixed q. All choices use only
the transition table and public parameters. No odd full-space
transposition is called. In particular these piecewise affine
edges really are even in this eventual range; a tiny-dimensional
odd exception is not covered by this argument.

The edge products telescope, even though no separate cheap word
is obtained for C. This proves Section 1. All finite work has
fixed polynomial caps in N,s. Verify the whole output and use
the original on failure, pad to max(s,2^floor(n/2))+6 eventually
by NOT pairs and the five-letter identity of Q32 (for example
execute Toffoli, flip its first control, Toffoli, undo the flip,
then CNOT from the second control to the target). Use Q32's
finite prefix conventions, including finite canonical tables,
empty at n=0 and the length parity exception at n=1. On success
the gap is zero on complete descriptions, even given both
sources and polynomially many fresh calls.

## 5. A source-dependent rule with no iteration on outputs

There is a useful exact variant when the threshold in (1) is
alpha>1/2. For this variant take a **single pool per source**.
One can list **all** regular elementary abelian groups H with
|H intersect M|>=alpha N, regardless of how M was produced.

In fact in Section 2 take K=H. An outsider commutes with at
most half the members of H: its commuting subgroup in H is
proper, since the centralizer of the regular abelian H is H
itself. To see the latter, the image of the origin determines
any commuting permutation by transitivity, and H already gives
every image. Thus at least (alpha-1/2)N true pool entries
exclude each outsider. Put b0=alpha-1/2. Discard bins larger
than 8S/b0 for sampling, lose at most b0 N/8 true entries,
use lambda=b0/16. Now b>=1/2+7 b0/8, b_x<=1/2. Replace 5/6 in
the choice of u by (1/2+lambda)/(1/2+7 b0/8-lambda)<1,
and beta/16 by b0/4. The same calculation gives M' with
<=b0 N/4 outsiders. Keeping at most b0 N/2 conflicts now
leaves **exactly** M intersect H because every member of H
commutes with all the sampled true elements. This set generates
H, being larger than a hyperplane. Close under multiplication
with cap N, check regularity, commutation, exponent two and
coverage. Reject anything failing. The list depends only on
the qualifying H, not on how the filter obtained them.

On the original ungrouped pool of a word take all prefix
translation groups as contributors, discarding repeats, times
and grouping. The complete listed collection contains all the
original frames. Use id,P and the canonical orbit chart of
each listed group in the Section 4 search (q=2 suffices).
This always gives short output for arbitrary input words.
The following are sufficient for **identical final words**
on a pair, even with unequal original lengths:

* The qualifying collections coincide. For example, the
  pools can differ on at most h tables if every regular group
  has count either >=alpha N+h or <alpha N-h on the first
  pool. The comparison needs no supplied correspondence of
  the differing entries. More generally the reachable parts
  supporting complete paths within the cap can coincide.
* It also suffices that each side's chosen path is available
  in the other side's diagram. Indeed order complete paths
  by length, then lexicographically by **actual chart tables**,
  not by list indices. Each chosen path beats or ties the
  other in the same order. No hypothesis is needed on the
  other paths or on reapplying the compiler to either output.

This is a deterministic meeting rule, not a proof that
arbitrary intersecting one-shot lists can be amplified. For
example if the two histories visit the same set of affine
frames, the rule forgets all order, timing, affinely absorbed
gates and multiplicities of visits. Even a frame never visited
can become available: three groups can each supply different
codimension-two subspaces of its directions. In a common
3-dimensional quotient take three distinct lines; their union
alone has density 1/2, **not** more than half. Take four
distinct lines instead to get 5/8. Explicitly, in that frame
take a Toffoli with controls a basis of the annihilator of
the line in the quotient and target direction along the line,
realized in affine coordinates. Its new translation group
contains precisely the old directions in the inverse image
of that line among the old translations: the difference of
the product of the two independent controls is constant only
when both control differences vanish. Thus four other such
cuts supply the old frame at threshold 5/8. They need not be
consecutive. This is recombination of directions, not time
alignment with a particular other prefix.

For comparison, a progressively saturated version can keep
adjoining all products in every newly listed H until stable,
subject to the same pool cap. If the two original pools each
lie in the other's uncapped saturation and one saturation fits,
monotonicity gives identical saturations. At most N S strict
additions need be performed. This alternative **does** need
the width bound through saturation. The preceding one-shot
rules do not.

## 6. Partial permutations, slack and qualifications

There are three different charges.

1. **Missing whole direction tables:** (1) permits the missing
   fraction 1-alpha without any repair charge or requirement
   that the missing directions be identified. With point holes
   inside each candidate, if <=h inputs have unknown images
   and the rest are injective, enumerate all h! assignments
   of the unused outputs. This multiplies the pool-size bound
   by at most h!, not by N^h. Thus h log(h+2)=O(sqrt(n))
   is affordable. Point holes are specified here. No such
   enumeration bound is asserted for arbitrary unknown errors.
2. **Partial chart transitions:** an injective partial map
   on all but e points can be completed in sorted order
   in poly(N) table work. This alone says nothing about a
   short circuit. If some completion is affine on pieces
   as in Section 4, or even agrees with such a permutation
   except on f additional points, take e+f<2^(n-q)/8.
   The following direct procedure gives a word differing
   from the sorted completion on <=e+f points. Try each
   candidate flat U. For each y in U form the most frequent
   value, with fixed ties, of

       R(y+u)+R(y+v)+R(y+u+v)

   over u,v in its direction space, where R is the sorted
   completion. For a true piece each summand is evaluated
   at a uniform point in U. Fewer than 3/8 of pairs can use
   even one incorrect value; the others give the true affine
   answer. Check affinity, and enumerate partitions with
   these corrected maps, checking the union is bijective.
   Take the least discrepancy with R with fixed ties. This
   does not purport to identify the originally intended
   assignment on every hole. It pays the Section 4 edge
   price, plus the point discrepancies at the final repair.
   All scans are polynomial at fixed q. For a partial
   matching of whole parallel 2^k-rows with prescribed
   within-row translations, complete just the outer row
   permutation in sorted order and give unassigned rows
   zero offsets. This special completion costs
   poly(n) N/2^k gates for k>=2 by Q24, even if a large
   number of rows were unspecified. It is not a bound for
   arbitrary actions on the missing points.
3. **Errors of the proposed cut labels:** in Section 1 allow
   (1) for H(F'_i) instead of H(F_i), where F'_i is any
   bijection differing on e_i records from F_i. Require
   e_0=e_l=0. Allow also f_i point discrepancies from the
   specified piecewise affine step at step i. For successful
   rebasings the true table between the new labels agrees
   with a permutation of the Section 4 form except on
   <=e_i+e_(i+1)+f_i points. This follows by composing
   C_(i+1) (F'_(i+1))^(-1), the old ideal step, and
   F'_i C_i^(-1); disagreement is invariant under left
   and right multiplication by permutations. Thus the
   preceding decoder with no holes gives at most that
   discrepancy, measured on the **actual** edge table.

For case 3 require 2 sum e_i + sum f_i <= E=floor(N^(1-tau))
for fixed rational 0<tau<1. Use the actual discrepancy as an
edge weight and minimize the sum among paths of <=s steps by
bounded dynamic programming. E<2^(n-q)/8 eventually. The
printed product differs from P on <=E points by telescoping
and the triangle inequality. Both are even for n>=4. Correct
the even residual once by the sparse triple construction of
Q24 Section 1 at poly(n) E cost. This also accounts for odd
intermediate labelings without calling an odd n-bit gate.
Total price poly_(alpha,c)(n)(s+1+E) fits e.g. public
2^floor((1-tau/2)n)+6 eventually. The common table argument
or mutual chosen-path test uses identical tie rules including
these corrections. Verification, finite cases and padding
are unchanged. There are no independent per-layer comparison
losses, and arbitrary many fresh outputs on a successful
pair still agree.

**Remaining unrestricted step.** One sufficient task is to
produce on P alone poly(N,s) pools of size <=N 2^O(sqrt(n))
so that for some witnessing path each cut has a constant
fraction of its individual conjugated translations in some
pool, allowing the preceding total point slack. This task
does not ask for a spanning basis, time positions, grouping,
or a single compatible extension of candidate partial maps
across different cuts. The unrestricted source itself always
provides a suitable *private* pool. I cannot show that its
qualifying labels or preferred path persist across arbitrary
equivalent sources, nor that the saturations stay small.
The filter, rebasings and emission estimates solve the
recombination step, not the general comparison.
