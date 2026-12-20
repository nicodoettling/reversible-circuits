# Mixing short permutation paths by partial matches

20 December 2026. **Keep, constructive partial result.** [December
B](../plan.md), [checkpoint](mix-checkpoint.md). Positive n-wire
NOT, CNOT and two-control Toffoli with the usual distinct wires,
rightmost acts first. N=2^n, source length bound s(n) polynomial.
All proofs concern supplied Boolean paths and explicit tables.
No external premise. The table P is known throughout.

## 1. A direct compiler for mixtures

Suppose we have q>=1 paths Q_i, **ordinary permutations on the
same n bits**, given by positive words. Write M=q+sum |Q_i|.
A selector on x may use x and all bits of all Q_i(x). It gives
one bit per path, exactly one true, by binary AND/NOT formulas
of depth h over these inputs. Require one-hot on all possible
data after a fixed tie/default rule, charged in h.
It produces a table

    x -> Q_(selected path at x)(x).

Allow e mistakes relative to P. The mixed table need not even
be injective on the mistakes. There is **no** condition on how
two paths compute their outputs, on their intermediate tables
or on agreement outside the regions assigned to them. No
selector or path on the inverse is needed.

**Theorem.** For any fixed rational 0<lambda<1/10, the following
is a bounded deterministic compiler of the given data to an
exact word for P of length at most

    poly(n) (2^(100 lambda n) (2^h sqrt(q) M sqrt(N) + e)
             + N 2^(-lambda n)).                                  (1)

Use M,4^h,e<=poly(N), including an effective size bound on the
unfolded formulas. The work bound is polynomial in N,s and
those parameters. In particular if

    2^h sqrt(q) M sqrt(N) + e <= N^(1-sigma)                       (2)

for a fixed rational 0<sigma<1/2, take lambda=sigma/200.
In particular one can mix polynomially many polynomial-length
paths with polylogarithmic-depth selectors (in n) and a
power-saving number of exceptions. The numerical
condition (2) also allows exponentially many paths in n with
small enough exponents. The result is not just controlled
evaluation of a word on n wires plus a clean bit.

For comparison B, use paths and choices computed from the
endpoint alone, or the common-law procedure of Section 6.
Applying (1) to paths that depend on the source unconditionally
gives **correct synthesis**, not a comparison of the printed
words. Section 6 removes the need to have a common choice of
which paths work on which inputs. Section 7 explains the gap
for unrestricted B.

## 2. A small fixed region for reading arbitrary full paths

Split into 16 large lanes by the first four bits; a row is
the other n-4 bits. For each ordered input/output lane pair
(a,b) we want the following representation of the corresponding
partial injection f on rows: P(a,x)=(b,f(x)) on its domain.
On three specified distinct copy lanes A,B,C print

    E(f) = product_(x in dom f) (A_x, B_(f(x)), C_x) .              (3)

The triples commute. Copies are **regions of the same space**,
not extra registers. A lane permutation and its inverse move
any representation to any other three lanes for poly(n) gates.
Ordinary swaps of equal prefix regions and permutations on a
proper subset of wires use the borrowed-bit construction in
[Q21 Section 2](../balanced-pool.md), via single-bit paths
between strings. A single specified triple of whole n-bit
strings costs poly(n) by [Q24 Section 1](../orbit-copies.md):
affinely align the center and two neighbors, then commute
flips of the two distinguished bits controlled on opposite
parts of a balanced split separating the bits. Their supports
intersect only at the center. All small-register uses below
have a spare outside the register or target even permutations.

Take r=floor((n-log2(q)-2h)/2) and reserve a region H of prefix length r
(cardinality 2^(n-r)), in a large lane other than a,b,A,B,C.
The reserve can differ by lane pair. Split H into 16 ports of
u=n-r-4 low bits each. Use the same size aligned batches of
inputs in a. Work with r>=4, u>=2, automatic eventually under
(2). If r<4 in the unrestricted price bound, the first term
of (1) already pays for arbitrary even table synthesis up to
a constant factor by Q24. Small n is handled separately.

Modify each gate in each candidate word to skip just those
swaps touching H. If its target bit is outside the prefix,
omit the gate on H. If it is in the prefix, omit it whenever
the *other* prefix bits match H. This condition is independent
of the target. Implement by the original gate and the same
flip with the additional equalities, simplifying inconsistent
controls. There is an unused bit for the borrowed-bit rule.
Write Q'_i for the resulting word of cost poly(n)|Q_i|. It
fixes H pointwise. At each original gate at most 2|H| positions
change their transition. Bijection of prefixes and a union
bound show that on all but <=2M|H| records every Q'_i(x)
equals Q_i(x). This is a charge on **inputs**, not on the
number of later syntactic copies of a word.

Here is an exact simultaneous test of a bit of Q'_i on one
batch x_t, t in the u-bit row set. Use five ports denoted
a',b',c',d',e', unrelated to the two large lane indices.
For clarity write their points as a_t,b_t,c_t,d_t,e_t.
Write [U,V]=U V U^(-1) V^(-1). Conjugating the exchange
of the batch and the first port by Q'_i gives

    J = product_t (a_t, Q'_i(x_t)).

Take T to flip one low bit outside the prefix, different
from the tested bit, exactly on points outside H with tested
bit one. This costs poly(n) by the same controlled rule.
Then D=J T J fixes the other ports and

    D(a_t)=a_t  iff  the tested bit of Q'_i(x_t) is zero.

It is **not** valid to assume that a moved a_t goes outside
the first port. The following equality test handles all
crossings. For S the rows with a designated index bit equal
to a prescribed value, form

    W = D (product_(t in S) (a_t,b_t)) D^(-1),
    U = product_(t in S) (a_t,c_t),          V=[W,U].

An intersection occurs precisely for t,t' in S with
D(a_t)=a_(t'). It contributes the triple
(a_(t'),b_t,c_(t')); all other supports cancel. Thus V takes
b_t outside the b port on those hits and fixes it otherwise.
Consequently

    [ V (product_t (b_t,d_t)) V^(-1), product_t (b_t,e_t) ]

is exactly the product of (b_t,d_t,e_t) on **nonhits**, with
no other action. Indeed the moved b points go to the c port.
The individual batch and half-batch exchanges above use
prefix operations with at least one unused low bit. Taking
the OR of the hits for the two values of an index bit tests
remaining in the port with that same bit. AND over all u
bits tests equality, and negation gives the requested bit.
This only uses logarithmic Boolean depth above the tests.

For clarity, a batch predicate in the rest of the proof means
the product of one fixed triple in each true row, identity
otherwise. Relabel ports by conjugation. Two such triples
on port sets intersecting in just their first port give a
prescribed triple on the AND by commutation and relabeling:
[(a b c),(a d e)]=(a b d). Multiply an inverse by the
unconditional triple for NOT. Thus depth h above leaf words
of price L costs at most poly(n) 4^h (L+1), counting every
copy and constant. Literal input bits need only conditional
port cycles. Exclusively within these macros all of H is
ordinary addressed space. No initial values are assumed.
The bit calculation just proved costs poly(n)(|Q_i|+1).

## 3. Exact partial matches, including the bad records

Compute the selector on the modified data. From the full
table mark as exceptional each x where the selected answer
differs from P(x). There are <=e+2M|H| such x over the
entire input for this reserve. Partition these exceptions
by their unique selected index on the modified data. In one
batch, for each i, take the unconditional port triple minus
the triples at just its own listed exceptions. Cost poly(n)
times one plus their number, by Q24. Take the AND of that
predicate, the selector bit for i, and the output lane test
b on Q'_i(x). This gives a product on three ports.

Conjugate that product to place its triples as in (3).
In execution order the conjugating permutation first
exchanges the second port with the actual Q'_i images via
J (using this port), additionally relabeling b to B on its
image side by a lane exchange fixing H. More precisely use
J conjugated by that exchange. Next exchange the first
and third ports with the corresponding batches in A,C.
For a selected true row the second point has landed in B
and is untouched by either later exchange. No assertion
about the destination of a false row is necessary: the
conjugated product has support only on images of true
triples. This explains why the order is important.

Across all i and batches, true triples are disjoint by
selection and injectivity of P. Add the true triple for
each exceptional x in this lane pair explicitly from P.
Even when a=b this produces a partial injection represented
on three **distinct** lanes. The exceptional set need not
be common for different (a,b), as the representation is
exact after each repair.

There are 2^r batches per pair, only 256 pairs, and only
constantly many copies of each exclusion (place its test
at the top of the AND). The price of the initial representations
is therefore

    L_0 <= poly(n) (2^r q 4^h M + M N/2^r + e)
        <= poly(n) (2^h sqrt(q) M sqrt(N) + e).                    (4)

In particular there is no factor q or sqrt(N) on the charge for
the exceptional set. After (4) the reserve is no longer
needed. Subsequent steps have a constant number of lanes,
not sqrt(N) batches.

## 4. Shrinking a residual without multiplying the batch cost

The following operations on (3) have constant copy cost.
Index letters here refer to distinct lanes.

* **Compose.** Take U with triples (A_x,B_y,C_x) for y=f(x)
  and V with triples (B_y,D_z,F_y) for z=g(y). Distinct
  such triples can intersect only on the common B point.
  At each match [U,V] has the triple (B_y,C_x,D_z).
  Conjugating by U yields (C_x,A_x,D_z), exactly the
  required (A_x,D_z,C_x). This uses four U and two V.
* **Invert.** Use U as above and V with (B_y,D_y,F_y)
  for all y. Then [U^(-1),V] has (B_y,A_x,D_y) on the
  range. Taking inverse partial maps is thus also cheap.
  Compose to make the identity on the domain or the range.
  Complement a partial identity by its inverse times the
  full identity representation. This is a complement of
  a *predicate*, not the inverse of the empty map.
* **Restrict and unite.** Compose with partial identities at
  either end. A one-bit affine condition on lane and row
  takes poly(n) gates: within each fixed lane it is constant
  or a single row bit after an affine change on the row
  coordinates. For unions of partial injections with disjoint
  domains and disjoint images concatenate their representations
  on the same lanes.

Call the current residual R, initially P, given by its exact
table and all 256 representations. For a two-coloring c by a
binary affine form on the n bits, select every edge

    x -> R(x)      with c(x)=0, c(R(x))=1.

These are disjoint pairs, also across lane pairs. Every moved
point has probability 1/4 of selection under an independent
uniform affine form (include a constant term); loops never
qualify. Use affine forms and take the best by scanning 2N
possibilities with fixed ties. Let S be the ideal permutation
swapping all the selected pairs. Put R_new=S R. Every previously
fixed point is still fixed, and each selected source becomes
fixed. The number moved drops by a factor at most 3/4, also
for two-cycles. This uses only the actual residual table.

Compute the selected partial maps f_ab by restricting each
R_ab with the two predicates. Represent S by the union of
these f_ab, their inverse partial maps and the identity on
the complement of all endpoints. For the latter use the
domain and range identities of the selected maps in each
lane. Compute each (R_new)_ab as the union over 16 intermediate
lanes j of S_jb after R_aj. These are disjoint partial maps
as required because both complete maps are permutations.
The signs of S and R_new are irrelevant to (3).

Here are loose uniform copy counts to fix the exponent.
Measure the maximum cost of a lane-pair representation plus
a sufficiently large polynomial in n paying for all fixed
relabellings and affine predicates, calling this L. A composition
or inverse of representations of cost <=L takes <=8L with
these overheads. A twice restricted pair costs <=64L. Its
inverse and domain and range identities each cost <=8^3
times that restricted price (even allowing a second inverse).
One S lane pair needs at most 32 such identities, one
complement, a forward map and a reversed map. Its cost is
<2^22 L. Taking the 16 compositions, sums and the additive
polynomial gives a next bound <=2^30 L. The same charge
covers the selected maps kept for printing in that round.
After t=ceil(3 lambda n) rounds at most

    N (3/4)^t <= N 2^(-lambda n)

points are left. All representation lengths are bounded by
2^(30t) times (4) enlarged by an additive polynomial in n.
All representations are used as *literal* words on demand.

## 5. Physical swaps and parity

Representing S as in (3) does not by itself print S. Here
is a separate conversion with a power-saving error, used
only for printing, **never** fed back into Section 4.

For a selected map f between two distinct physical lanes A,B
use new lanes C,D. With E(f) in the order (A_x,B_y,C_x)
and a domain identity in order (A_x,C_x,D_x), multiply the
inverse of the former by the latter. The result on each
selected row is

    (A_x C_x B_y)(A_x C_x D_x) = (A_x B_y)(C_x D_x).

Remove all but a small part of the second factor as follows.
Split the row x=(p,w) at a prefix of l=ceil(lambda n) bits.
For each fixed p!=0 realize, for every selected x with that p,

    (C_(p,w) D_(p,w)) (C_(0,w) D_(0,w)).

Indeed restrict the domain identity to the desired prefix,
using the ordinary equality-controlled lane triple (spare
low row bits exist). Use two triples as above to make the
double exchange first on four distinct lanes C,D,G,J at
the same x. By conjugating, send the G,J batches to the
C,D zero-prefix batches by two prefix swaps. This fixes
the two nonzero-prefix batches. The net unwanted support
is now confined to two zero-prefix batches, including any
originally selected zero-prefix rows. There is no need to
count the parity of the selected set or to synthesize a lone
odd transposition. The cost is poly(n) 2^l times the selected
representation price and at most 2 N/2^l discrepancies.

For a selected matching x -> y inside one lane A, take
another lane B. Conjugate the exchange (A_y B_y) on the
range by the exchange (A_x B_y) on the partial map, across
all matches. This gives (A_x A_y) since selected source
and range are disjoint. Both constituent exchanges are of
the distinct-lane kind, the former using a range identity.
Sum the discrepancies of the three calls, regardless of
overlaps among their temporary regions. The same summation
works across the 256 lane pairs and t rounds by invariance
of discrepancy under left and right permutation composition.

The ideal product S_1 ... S_t equals P up to the last
residual on the right, since R_j=S_j R_(j-1). The actual
even product therefore differs from P in at most
poly(n) N 2^(-lambda n) points. Both are even for n>=4.
Compute and implement the single even residual exactly by
pairing transpositions in its cycle decomposition and using
at most two triples per pair, at poly(n) price per point.
All earlier parity errors are included. The length bound
now follows from 30t+l<=91 lambda n+31, proving (1).
All counts apply to full gate lists, not to circuits with
unit-priced calls to the candidate paths.

## 6. Which mixtures give comparison?

### A common sampler and free completions

Take a public experiment producing an ordinary short path
or an abstaining path (two short words, voting their common
image exactly on inputs where the words agree). A sample
may include a public random cut. Count the lengths of both
words. Suppose for all but e inputs and each y!=P(x),

    Pr[vote P(x) on x] - Pr[vote y on x] >= tau.                 (5)

No correctness on a particular sampled set is needed, no
simultaneous correctness event over x, and tau may be an
inverse polynomial in N. Use T=ceil(64(n+1)^2/tau^2)
independent paths. Except with probability exp(-Omega(n^2))
the plurality at every such input gives P(x). For a fixed
rival, g=1[true vote]-1[rival vote] lies in {-1,0,1}.
For eta=tau/4, E exp(-eta g)<=1-eta tau+eta^2 by the
power series. Apply Markov to the product and union over
at most N^2 comparisons. These are simultaneous statements
about the *same* printed mixture.

Use the first path of maximal vote count, counting equality
of its image with each active vote, defaulting to the first
path if needed. This is a one-hot selector: even an abstaining
path tied for a positive maximum has an image of maximum
count. It is enough to use q<=2T words, and

    h <= 1024 log2(q+2) + O(log(n+2)).

Indeed pairwise image equality and activation need balanced
ANDs of bit comparisons. For each proposed image sum the
matching active bits by repeatedly replacing triples of
binary numbers by two (bitwise parity plus shifted majority).
At most 3 ceil(log2(q+2)) stages suffice, with at most
20 AND/NOT levels per stage. Ripple-add the last two,
compare every pair and test first maximum by balanced
conjunctions, within the displayed bound. The depth
accounting includes all unfolded copies in (1). Supplied
extra words used just for activation can be excluded from
selection by hardwired zero flags.

For comparison, it suffices to sample from the endpoint
and public sizes. More generally one needs a comparison
of the **entire data used to choose and print the words**.
One way to use the original source for a partial chart is
as follows. Draw public cut data J. An arbitrary procedure
using the source may fill both assigned and free regions.
Project to the assigned chart record only. Suppose, for
each J, one common record (possibly an erasure) is more
probable than every other record by >=rho=1/poly(N),
for every source of P. Its probability need not exceed
1/2. With projected lengths padded to d=poly(N), take
ceil(64(d+n^2+1)/rho^2) independent proposals at this J and
select the modal record. The same bound as above, now over
2^d alternatives, gives error exp(-Omega(n^2)). This
works also with a negligible exceptional mass of J. Use
only that record, J, P and fresh common coins to construct
the two completions. All observable data, including J if
released, then couple to the same ideal experiment. The
amplification coins and discarded proposals are internal.
This variant needs (5) for the *ideal* experiment; the
modal property alone says nothing about coverage.

### Eliminating even the common partial assignments

Here is a version allowing **completely different distributions**
on the useful partial charts from different spellings. Only
their possible *formats* and local operations are public.
It supplies an explicit compiler, with no modal hypothesis.

List poly(N) cuts from P alone. In one cut take any two
known cheap permutations U,V as input/output coordinate
changes. Give both sides 2^j blocks of equal size 2^(n-j)
by the first j bits. On each ordered block pair (a,b)
give a poly(N) list of allowed permutations D of the
remaining bits, individually realizable conditioned on a
block. Include, for example, all translations (enumerable
independently for each pair). An assignment is an arbitrary
partial matching of whole blocks with one such D on each
matched pair, voting

    x -> V^(-1)(b,D(z))    where U(x)=(a,z).

Abstain on unmatched blocks. Require j<=n-2 eventually for
the following gate bounds. For example D may itself be
given as a positive word whose gates leave at least one
other local wire unused. Adding the block controls then
uses the positive borrowed-bit rule, with no clean bit.

**Claim.** If *any distribution* on these assignments
over the cuts satisfies (5) for all x, then the compiler
can build a deterministic correct plurality of
O((n+1)/tau^2) partial paths. No distribution or common
assignments need be given; the distribution may be witnessed
using the supplied sources in any manner. In particular
different witnesses may partition the records into different
disjoint regions and use unrelated paths on those regions.

Initialize weights w(x,y)=1 on every x,y!=P(x). Score an
assignment by sum w g with g from (5). Some assignment has
score >=tau times total weight by averaging. Compute a
half-approximation as follows. In each cut, maximize the
score of each block pair separately over its D list using
the actual records; contributions are additive by input
block even when selected votes can be wrong. Discard
nonpositive pairs. Repeatedly take the largest remaining
score and erase incident pairs. Each choice erases at most
two pairs of an optimal positive matching, each of weight
at most the chosen score, including the case the optimum
also used that pair. Take the best cut's resulting matching.
Thus each round obtains sum w g >= (tau/2) sum w. This
does not enumerate all simultaneous assignments.

Multiply each weight by 1-eta g with eta=tau/4. Use dyadic
tau (round down by less than a factor two if needed).
After T=ceil(64(n+1)/tau^2) rounds total weight is at most
N^2 exp(-T eta tau/2). Each weight is at least
exp(-eta sum g - T eta^2) by log(1-z)>=-z-z^2 for
|z|<=1/4. Hence sum g>0 on every comparison. All arithmetic
is rational with polynomial bit length for the stipulated
inverse-polynomial tau. This proves the claim. Alternatively
one need only verify the displayed weighted-score inequality
on the T actual rounds.

**Completing the paths.** Fill unmatched block pairs in
fixed order. On originally free blocks use identity in
the first word and a nonzero translation in the second.
Thus comparison of the two images implements abstention
exactly. Apply the local Ds on the original blocks and
permute block indices, then change back through V^(-1).
There is never an isolated transposition of full n-bit
points. The two words cost

    poly(n)(1+|U|+|V|+2^j+sum_selected |D|)

for the indicated gate format. Only these completions, not
the source's behavior on any free blocks, enter (4).

**Unknown exceptional inputs.** Suppose the existential
distribution has (5) outside an unspecified set of <=e0
inputs (e0>=1 given). The deterministic optimizer can
still be used. Before each choice remove any input with
weight summed over rivals greater than beta=tau/(4e0)
times the *current* total, recalculating the total and
repeating until none qualify. Omit their scores permanently.
On the remaining distribution of weights, at most tau/4
of the mass is exceptional. The witnessing average is
therefore at least tau(1-tau/4)-tau/4 >= tau/2 per unit
of weight. The greedy assignment achieves tau/4. Use
eta=tau/8 and T=ceil(256(n+1)/tau^2). The same two log
bounds, with total weight exponent -T eta tau/4, show
strict victory on each surviving input.

Each removal multiplies total weight by at most 1-beta,
and update rounds do not increase it. While even one input
survives there is total weight >=(1-eta)^T>=exp(-2 eta T).
Hence at most 1+(2 ln N+2 eta T)/beta inputs can be removed,
including the last if all are removed (then stop). Use
e=O(e0(n+1)/tau^2) in (2). No exceptional-set information
from the witness appears in the deterministic choices.

For example if each completed path costs <=poly(n) N^a
and tau>=N^(-kappa), then a+2100 kappa<1/2 suffices in
both versions with e=0. Indeed q<=poly(n) N^(2 kappa),
2^h<=poly(n) q^1024 and M<=poly(n) q N^a. This leaves
fixed slack in (2). In the block version a simple sufficient
case is a cover by <=N^kappa assignments whose every
nonabstaining vote is correct, even if they overlap and
come from entirely different cuts. Uniformly choosing a
cover member witnesses (5). More generally a true hit rate
of 2 tau and each particular wrong image at rate <=tau
suffice; most votes may be wrong. Neither case requires a
short common chart through the middle of any two paths.

## 7. Contract and open step

For comparison under (2) use public length
max(s(n),2^floor((1-lambda/2)n))+6 eventually. Verify
all data, cost caps and the final table before release;
on failure use the supplied original, padding in both
cases with NOT pairs and the five-letter identity of
[Q32 Section 4](../fixed-subcubes.md). Before a fixed
finite cutoff use canonical finite enumeration with public
padding for n>=2, the shortest parity convention at n=1
and the empty word at n=0. All large-branch procedures
have bounded poly(N,s) work for fixed exponents, with
explicit caps even on failed inputs. The deterministic
block construction gives identical full words on success.
For the sampler version agree on common draws and all
tie choices; only an erroneous comparison to the ideal
experiment or failure of the coverage event can require
source-dependent output. The negligible-in-N bounds sum
over polynomially many path samples and fresh final calls,
also given both originals. No uniformity in a fiber is used.

**Unresolved.** For arbitrary polynomial-size NCT endpoints
I do not have a proof of (5) with the stated costs, nor a
different comparison for arbitrary sets of candidate words.
The reserve and matching construction is universal for
the supplied mixture data, not a way to make sources with
the same endpoint automatically give common data. In
particular taking Q_1 equal to the original source is a
valid instance of (1) with zero mistakes but does not
justify replacing its literal gates in the comparison.
Similarly, freely patching e individual records of a
generic path gives at most e/N average new hits. Charging
one point per hit and enough such paths to cover the
whole domain already costs order N; the useful margin
must come from larger collectively routable restrictions
or from another construction. This is the first missing
step, not an added premise.
