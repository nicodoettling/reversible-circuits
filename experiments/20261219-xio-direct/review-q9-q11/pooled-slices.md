# Adaptive parity checks on semantic endpoint slices

2026-12-20. **Keep, partial.** A constructive route for arbitrary
polynomial-length NCT inputs in [December B](../plan.md):10-25.
No Q9-Q20 publication, programmed comparisons, or external hardness
premise is used. I obtain a general error reduction and an assembly
theorem, **not** the missing approximation algorithm. The errors in
this note are disagreements with known tables, not uncertainty about
a private representation.

**Main point.** One can work on a single slice dimension floor(n/3)
and require only constant-error programs for *parities* on large
parallel affine flats. No exact evaluation, pointwise error guarantee,
or approximation of the individual endpoint bits is required of that
routine. Different calls may make arbitrarily correlated mistakes.
Adaptive choice of the next affine partition is important. Its child
labels are sums of the **original** labels, not of a residual involving
the previous program.

## 1. Precise sufficient task

Use N=2^n, a fixed public polynomial s bounding the input NCT length,
rightmost first, h=floor(n/3). Compute both tables pi and pi^-1 by
evaluation and transposition. Fix rational 0<xi<=1/4, delta=xi/128,
and a sufficiently small fixed rational 0<kappa<delta such that
kappa log2(e/kappa)<delta/8. Put r=floor(kappa h). Work eventually
with r>=1. All vector spaces, sums of labels and linear maps below
are binary.

Choose either table, one output coordinate and any injective affine
slice from h bits into its input. Call the resulting h-bit-addressed
Boolean table f. A pooled query is indexed by a surjective linear map
H from h to h-u bits. Its full answer table is

    F_H(z) = XOR_{x: H x=z} f(x),        r <= u <= 5 delta h.       (A)

In fact only coordinate deletions of r bits followed by the successive
linear maps below are needed. Every fibre contains exponentially many
points. No table of the hidden steps of the NCT word is used.

**First open step.** From the public endpoint table, dimensions and
query alone, in bounded poly(N,s) work, generate one candidate
five-state program of length <=2^((1-xi)h). With probability at least
N^(-c) for some fixed c, its bit must agree with (A) except on a
fraction <=2^-64 of the h-u bit addresses. The exponent in the
length cap is relative to h, not h-u. Deterministic generation and
finite polynomial lists are included. Require this uniformly on the
indicated inputs, including the inverse direction. No test on the
candidate's law and no constraint on the error set besides size.
All trials must be obtainable without the spelling. This is a
sufficient design problem, not an assumption.

Use constants and one-bit choices in A5, with a prescribed 5-cycle
for true and identity otherwise as whole products on every initial
state. Check the entire candidate and reject malformed programs.
Every table in the task and every error count can be computed exactly
in poly(N,s) time. Allowing a fixed Boolean test of a whole product
instead would only cost a constant conversion.

## 2. A deterministic contraction for every truth table

Here is the unconditional algorithmic part. A table F on b bits has
V=2^b addresses. Suppose an available program g misses at most
e V entries, e=2^(-t), t>=64, 2t<b. For a partition into fibres of
size K=2^(t-6), write R=V/K. Allow a program h_H on the R buckets
that misses at most e R of the **true** fibre parities. It need only
be supplied for the particular partitions requested adaptively.
We improve the error to <=2^(-floor(3t/2)) by O(t) such calls.

Use multiplication by a nonzero element of GF(2^b) followed by
forgetting t-6 fixed coordinates. These V-1 linear surjections have
equal fibre sizes and pair collision probability (K-1)/(V-1)<=1/R.
A polynomial basis can be fixed by enumerating monic polynomials and
trial divisors, in poly(V) work. For a chosen H the candidate is

    c_H(x) = h_H(H x) XOR (XOR_{y != x: H y=H x} g(y)).           (B)

This works if no *other* error of g is in the bucket and the child
is right there. It does not need g to be right at x.

Let k=ceil(2^14 e^2 V). For any distribution p on addresses with
max p<=1/k, we can choose H **before obtaining the child** so (B)
has p-error <=1/8 for every such child. Let C_H be the p-mass of
points colliding with another g-error, and q_H be the push-forward
of p to buckets. Both are exactly known. Then

    E C_H <= e K = 1/64,
    E sum_z (q_H(z)-1/R)^2 <= sum_x p(x)^2 <= 1/k.

The second inequality expands the square, bounding the off-diagonal
pair terms by 1/R. For every set of <=e R bad child buckets, even
one chosen after seeing H, its mass is <=

    e + sqrt(e R sum_z (q_H(z)-1/R)^2).

Consequently the mean of C_H plus this last certificate is at most
1/64+e+sqrt(e/(K 2^14 e^2))=1/64+e+1/16<1/8.
Scan the field multipliers for the first qualifying certificate,
comparing rationals by squaring after checking signs. This scan does
**not** call the child algorithm for every multiplier.

Start integer weights at one. Before each of T=8t rounds retire
addresses with weight greater than the current total divided by k,
one at a time in fixed order, updating the total. Use normalized
remaining weights for the certificate. Double the weights of active
addresses missed by the resulting candidate. Return the majority of
the T candidates with fixed ties. Retired addresses need no reader
metadata: pessimistically charge every one as wrong.

For completeness let W be the active total. Each doubling round
multiplies W by at most 9/8 and each retirement reduces W by more
than W/k. Before any retirement W>=V-k_retired since active weights
are at least one. Until half are retired this gives

    V/2 <= W <= V (9/8)^T exp(-k_retired/k).

Thus retirements are bounded by k(T+1)+1, including the last one
if half were reached. This is <V/2 since k<=2^15 e^2 V and t>=64,
so the process never exhausts its active set. Each still-active
majority error has final weight >=2^(T/2); hence their fraction
is <=((9/8)/sqrt(2))^T <= 2^(-2t). Including retirements gives

    (2^15(8t+1)+2) 2^(-2t) <= 2^(-floor(3t/2)).

This accounts for arbitrary concentration of child errors. Merely
using many partitions with low collision probability for g-errors
would not justify ignoring the p-mass of erroneous child buckets.

## 3. Recursion, size and exact repair

Take t_0=64, t_(i+1)=floor(3t_i/2), stopping at the first j with
t_j>=delta h. To obtain level i+1, compute level i at the same
table, and apply Section 2, calling level i separately on each
chosen child. A child of (A) is (A) again by composition of surjective
maps and distributivity of XOR. At level zero use the open routine.
The multiplier and the weight updates are computed from the actual
known tables, including all mistakes at every level.

Along any branch the total bits removed beyond the initial r are
at most sum_{i<j} t_i < 4 delta h eventually: the growth ratio is
at least 47/32, and t_j<1.5 delta h. Thus u<=5 delta h and 2t_i<b
throughout. There are O(log h) levels and <=1+8t_i immediate calls,
hence 2^O(log^2 n) nodes, **not** a nested V-way search. Exact scans,
truth tables, basis operations and all intermediate evaluations cost
poly(N,s) per node. The extra sampling in Section 5 is also bounded.

For (B), enumerate the K-1 nonzero translations in the kernel.
Composing each g program with a fixed translation costs just wiring.
Substituting H x into the child program costs poly(n) per instruction
by linear parity and constant-sized controlled permutations. Parity
of many answers has linear five-state length by converting the true
cycle to a fixed double swap, concatenating, and converting back by
two conjugated copies. T-way majority costs poly(n) times the largest
operand by carry-save addition, prefix carries and depth O(log n)
above whole-product leaves. Thus the growth per level is at most
poly(n) 2^t_i. The amplified length is at most

    2^((1-xi)h + 4 delta h + O(log^2 n)).

Repair at most 2^(h-r-t_j) remaining disagreement addresses by
a concatenated list of disjoint equality tests and XOR. The exact
answer program at every requested root deletion has length at most
2^(h-delta h+o(h)). No private word is used for any repair.

## 4. Integrating the large fibres

For each r-subset U of the h variables take the exact answer from
Section 3 for deleting U. In the multilinear polynomial of f this
is the sum of all monomials containing U with the variables in U
removed: every missing variable causes cancellation when summing over
the fibre. Let j_U=max U. Set the remaining variables below j_U to
zero in this answer and multiply by the product of the bits in U.
This keeps precisely monomials with first r indices U, restoring
those r factors. XOR over U. Add all terms of degree <r directly;
their coefficients are calculated from f by the binary subset sum
transform in poly(N) time.

This gives f exactly. For example degree r contributes once, not
binom(h,r) times; the constant term comes only from the low band.
One must repair the pooled table **before** pinning coordinates:
a tiny average error could otherwise concentrate entirely at a pin.
The number of root programs and low monomials together is at most
2^(delta h/8+o(h)) by the choice of kappa. Products of <=h literals
cost poly(n). Thus with chi=delta/2 the exact f length is at most
2^((1-chi)h) eventually. There is no need to approximate an unpooled
endpoint bit, nor to learn a chart or find a factorization.

## 5. All short permutations, conditional only on the task

Use the deterministic routing argument of Q2:217-268 and P7 sections
3-7, **not** Q2's graph hypothesis or P7's chart learning. P7 is
`publisher/charts-v1.md`, uncommitted in campaign/xio-pairing-free-20261219
at base 1172f728be6dc00b0588a6f7540a22a2a9962d60, source directory
as in [the plan](../plan.md):29-31. Checked SHA-256
`cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77`.
Here is the interface and parameter check.

Take b=floor(chi h/16), M=2^b slots, m=n-b, tag width
l=b+ceil(b/2), tuple parameter d=ceil(200/chi). At a transition the
m-1 address bits are split between input and output charts. One side
specifies at least h bits. At an end all of one side is known.
Fix h of those bits as variable. Enumerate the other n-h coordinates
of that side as compiler constants. Each candidate is an affine slice
in original coordinates. Use Section 4 on each opposite coordinate
in the appropriate forward or inverse direction. Compare with all
other supplied bits and the fixed tag, filtering exactly as in P7.
Each fitting record is proposed once. The parity and singleton
tests of P7 section 3 take poly(n) times

    B_lab = 2^(n-h) 2^((1-chi)h) = 2^(n-chi h)

for fixed d, since at most 2^d records fit at a transition.
This is also an upper bound at the ends. Even temporary pin patterns
for the endpoint sort may just specialize the resulting programs.

Indeed the forbidden tuple expectation is bounded by
16m N^(d+1) 2^(-d(m-1+l))=o(1), since d(l-b-1)>n+Omega(n).
The same conditional expectation construction controls the dyadic
variance and gives at most poly(n) N/sqrt(M) exceptional records,
without any dependence on the spelling. The two tag pieces fit the
low b bits. The two-reserve sort, tagged sweeps and the even residual
correction of P7 therefore cost, in literal positive NCT letters,

    poly(n)(N/sqrt(M) + M^5 B_lab + M 2^l B_lab).

No extra wires: whole-product controls use the local triples of P7,
and the two permutations in the final correction are even for n>=4.
The exponents save b/2, chi h-5b and chi h-b-l respectively up to
o(n). They allow public length 2^floor((1-chi/200)n) eventually,
with surplus at least six for the five-letter identity and NOT pairs.
Use P7's finite exception convention (n=1 cannot have one public
length across both parities). Verify on the full domain. Every
exceptional tape can emit the supplied word padded to the same length.

Repeat each level-zero generator ceil(n^2 N^c) times with fresh
coins or until the first verified success. For each fixed past the
new query is already specified, so the conditional exhaustion
probability is <=exp(-n^2). The number of queries over all tags,
candidates, root deletions and recursive nodes is bounded by a fixed
polynomial P(N,s). Couple the entire trial schedule on equal tables.
Off the common exhaustion event the full words are identical; direct
fallback is charged only there. Thus for q0 fresh words the statistical
gap is <=q0 P(N,s) exp(-n^2), negligible in N even with both sources.
No success law needs to be sampled conditionally. This gives a
general reduction, **not** a proof of the level-zero utility guarantee.
No such generator has been obtained for all short inputs.

## 6. Refinement: random slices and fixed coordinate pools suffice

**Proved reduction, still open utility.** One can replace Section 1's
worst-query task by the following one. For each endpoint table, direction,
coordinate and required u, take a **uniform random affine injection**
of h bits into n bits. Pool just the last u bits. Outside a fraction
2^(-delta h) of the injections, require the same success probability
N^(-c) over fresh coins. No test need identify these good injections.
In particular there is no promise about performance on slices chosen
by conditional expectation. Here is why the weaker task suffices.

1. For a uniform random h-slice, prepare all the root deletions of
   Section 4. At each recursive node preallocate n^2 candidate field
   multipliers per round, independently, for every potential child.
   Draw b fair bits at a b-bit node, treating zero as a failed choice.
   For any current weights the certificate has mean <1/8, in fact
   <=1/64+2^(-64)+1/16. Thus a trial passes with probability at
   least 1/4 by Markov, including the zero convention. Use the first
   passing map. The probability of no such map in an executed round
   is <=(3/4)^(n^2) given its past, by leaving that round's coins
   unopened until then. Abort this slice on exhaustion.
2. Even the tree of *all* potential choices has, over all roots,
   at most 2^(delta h/8+o(h)) nodes: the added branching is polynomial
   in n at each of O(log n) levels, since future rounds are indexed
   by round number, not the history of earlier choices. For a fixed
   tree of multiplier draws every potential pooling map H is fixed
   independently of the initial slice. Choose an invertible linear
   change J on h bits with H J equal to projection on the first h-u
   bits (extend a right inverse by a kernel basis). Precompose the
   original injection with J. This is again a uniform affine injection,
   and the last-u pool is exactly F_H with the right address order.
   Union bound over the potential tree, **not** a random selected
   path. With Section 5's trial amplification the unconditional
   probability of failing to compile one random slice exactly within
   the Section 4 cap is <=2^(-(7 delta/8)h+o(h)). This includes all
   certificate and generator exhaustion. No independence of the
   successful slice events was used.
3. Now draw the two routing charts independently and uniformly,
   before testing any discrepancy or tuple bound. For each of the
   O(n) stages fix the variable positions on the chosen side by
   index alone. For each fixed assignment of the other n-h coordinates,
   the slice in original coordinates is uniformly distributed: it
   is a fixed injection followed by a uniform affine bijection.
   Prepare the same bank of coordinate programs for every tag at
   that stage. For failed slice coordinates use full exact lookup
   of cost poly(n) 2^h each. For each stage and coordinate, Markov
   bounds the probability that a fraction greater than 2^(-chi h)
   fail by 2^(-(3 delta/8)h+o(h)). Union over all stages and
   coordinates. On passing, even with full lookup the total per
   stage remains poly(n) B_lab. The tests for discrepancy <=4 times
   its expectation bound and zero forbidden tuples fail with
   probability at most 1/4+o(1) jointly by the P7 estimates. These
   are unconditional bounds; no uniformity after testing is needed.
4. Sample each chart by a fair binary matrix and bias, rejecting the
   batch on singularity. Invertibility costs probability at most a
   constant factor per chart since product_{i=1}^n (1-2^-i)>=1/4.
   Thus an entire batch passes with probability bounded below by
   a positive constant. Use at most n^2 fresh batches, direct padded
   fallback on exhaustion. The cost is still bounded poly(N,s), and
   the same-table coupling loses at most q0 exp(-Omega(n^2)).

This last version needs only one orientation of the pooling coordinates
for each required codimension, on typical random slices of **every**
short permutation in both directions. It does not show that short
spellings yield that utility.
