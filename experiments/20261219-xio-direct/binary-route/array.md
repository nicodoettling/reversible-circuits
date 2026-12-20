# Inner handoff: short scalar programs to even transitions

2026-12-19. Independent internal derivation for [December B](../plan.md).
**Keep, conditional.** The postprocessing works for every fixed positive
scalar saving, subject to the separate quantitative array term below.
No prior scalar theorem, missing Q9 construction, or external security
implication is used. This is not a proof of the outer compiler.

## 1. Inputs and provenance

Uncommitted campaign/xio-pairing-free-20261219, base
1172f728be6dc00b0588a6f7540a22a2a9962d60. From

    /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-pairing-free-20261219/worktree/experiments/20261219-xio-pairing-free

`sha256sum -c freeze-v2.sha256` returned 15 OK. This checks file
identity only. Relevant frozen text: direct/array-v1.md (D13),
theorem-v1.md Sections 3-4 and budgets in Section 1, addendum-v1.md
last paragraph, and ../../../inputs/prior/query-v1.md (Q1),
query-v2.md (Q2). The more detailed interface/threshold-v1.md (I1)
is **not** itself a v2 manifest entry; its local SHA-256 is
`63f531be2db8e97bae6dff60d9b08e4414790a12ac562e9eddb0c36a46dea484`.
I use the algebra below with D13 priorities, not I1's old generator.

**Conditional input SC.** N=2^n, n/4 <= h <= n-3. For deterministic
fan-in-two bit circuits on h inputs of the common public depth bound
in Section 3, assume the [Q9 scalar conclusion](../common-affine.md)
including verification and fallback. Each output has fixed public
length B_h <= poly(n) 2^((1-xi)h) for a fixed xi>0. Every tape and
input gives identity or a specified 5-cycle on **all** five states
according to the bit; each instruction is a constant or one-bit
choice of even permutations. Rightmost acts first throughout.
For every equal-function pair, with both descriptions given, the
one-output gap is at most delta_sc(h,S) for nonuniform classical
tests of size S, uniformly negligible in N at every poly(N) size.
SC uses bounded time t_sc, space z_sc and fair bits r_sc, all poly(N).
Here xi is the **final** saving: if starting with the xi in Q9
Section 1, take half of it after Q9 Section 6 padding. A bound
2^((1-xi)h+o(n)) also suffices with the strict slack below.

**Separate term.** This proof does not derive D13 from SC. The
security bounds retain an ordinary decision LWE comparison gap; the
claimed negligible conclusion needs that term small too. We check the
internal transformations, not the premise. No statement about any
other security experiment is required.

## 2. D13 array and fixed punctures

Use e=4n, d=n^C for a fixed integer C>=3, ell=2 ceil(n^4/2),
q=2^ell and B0=2^(n^2). Let box mean uniform integers in
[-B0/2,B0/2), reduced mod q. Draw a uniform d-row s over Z/q and
e independent d by d box matrices U_i. This costs exactly
u=d ell+e d^2 n^2 bits. The array at address x returns the high bit
of the first coordinate of the row s U_1^x1 ... U_e^xe, with
zero exponent meaning identity. The row product here is in increasing
index order. The entire ordered array has N^4 bits. Binary partial
products, carry-save sums, final parallel carries and retaining ell
low bits give O(log n) fan-in-two depth per matrix product, so the
balanced evaluator including selection and sign extension costs
poly(n) size, O(log^2 n) depth.

Here is a self-contained accounting of the ordinary term. Write
R0=(d+1)ell+4n^2. Let eps_d be the supplied ordinary one-challenge
gap at the enlarged size: uniform d by R0 matrix, uniform row
secret, independent integer error mass proportional to
exp(-pi x^2/d^2) reduced mod q, versus an independent uniform output.
For M>0 put

    E(M) = eps_d + M 2^(-2n^2) + 10 R0 exp(-pi n^4/2)
                  + M R0 d n^2/B0.

This bounds the corresponding uniform-secret comparison with M
columns and box errors. Multiply the challenge and output by a fresh
binary R0 by M matrix, adding fresh independent box errors to the
output. For a uniform a by R0 matrix G, a fresh binary column maps
under G to within mean TV at most sqrt(q^a / 2^R0)/2 of uniform:
distinct binary columns have a unit difference coordinate, so mean
collision probability is at most 2^(-R0)+q^(-a); subtract uniform
and apply Cauchy-Schwarz. Telescope M times given G. Use a=d+1 on
the stacked uniform side. On the other side first remove the shifted
old errors from the new boxes by translation, then use a=d on the
matrix (the secret is independent). Except with the displayed tail
each old error is <=d n^2 in absolute value: in the tail bound its
weight by exp(-pi n^4/2) times the weight with doubled variance;
the latter sum is <=1+sqrt(2)d by integral comparison, while the
old normalizer is >=d exp(-pi/4) from |x|<=d/2. Each translation
therefore costs at most R0 d n^2/B0. This explains why the huge M
below does not require the original premise to supply M samples.

The gap for (F,Fx+z) versus (F,uniform), F uniform r by d and x,z
independent box columns, is at most 4 E(d+r). Split the previous
challenge into d and r columns (A0,A1), outputs (y0,y1). On a
singular A0 mod 2 give a common dummy. Otherwise set

    F^t = -A0^(-1) A1,       output (y1+y0 F^t)^t.

The determinant is odd, F is uniform given A0, the original secret
cancels, and the two error blocks give x,z. Uniform y1 handles the
other side. The invertibility probability is product_{j=1}^d
(1-2^(-j)) >= 1/4 by separating j=1 and bounding the remaining
product below by one minus the sum. No unbounded rejection is needed.

Put Z=(d B0)^(e+1). For Z<q/4 and d n^2>=ell, D13 (13.1) follows:

    eps_H <= min(1, sum_{i=1}^e
             [4d E(d+2^(i-1)) + 8*2^e Z/q]).                     (A1)

Indeed, after the previous changes the 2^(i-1) parent rows F are
uniform independent of later matrices. Keep left children F and
perturb right children F U_i by independent box errors. At any
affected leaf let v be the first column of the selected later
product over the integers. Both the added scalar and coordinates
of U_i v have magnitude <=Z by the row-sum bound. For U_i v != 0
the old scalar is uniform on the subgroup of step
a=gcd(q,coordinates of U_i v)<=Z. Conditional on the displacement,
at most two intervals of length Z can cross a bit boundary, each
containing <=Z/a+1 points. This costs <=4Z/q. If v=0 there is
no shift; if v!=0 the probability U_i v=0 is <=B0^(-d) by fixing
all but a nonzero-coordinate multiplier in each independent row.
It is <=1/q here. Union bound over leaves. Switch the noisy right
columns one at a time by the box comparison given F. Other columns
can be made independently given F, and U_i has no other use.
This yields independent uniform children; induction ends in fair
bits. The comparison supplies the array, **not its seed**.
Use bound one before the size inequalities hold.

Take k=ceil(sqrt(n)). Each k-bit digit expands a seed into 2^k
child seeds using distinct padded (digit,bit index) addresses;
k+ceil(log2 u)<=e eventually. For b digits and z distinct fixed
punctures store the maximal off-path seeds and the designated leaf
seeds, at most bz 2^k off-path seeds. Replace each expansion on a
puncture path once in parent-first order. At that step its seed
is uniform and used nowhere else, so (A1) applies to all children
jointly. Reverse the replacements on the frontier only, retaining
fresh uniform designated seeds. This gives gap <=2bz eps_H, zero
for an empty set. For one puncture with J<=2^e distinct terminal
bits instead of the seed, insert one extra array change: gap
<=(2b+1)eps_H. These are fixed-address claims. No ancestor seed or
second reference to a replaced key may be retained.

For outer bookkeeping this gives, *given* the stated injective
address layouts and deletion of all other challenged-seed uses,

    eps = 2 ceil(16n/k) 1000(n+2)^2 eps_H,     eps_in = eps_H.

No outer choice of punctures or filters is certified here. The
non-primitive terms of (A1) are negligible in N: M<=d+N^4,
log2 Z=O(n^3), and ell>=n^4. A sufficient black-box quantitative
input is eps_d negligible in N at all required poly(N) sizes.
For example the prior ordinary rate 2^(-d^delta) through sizes
2^(d^delta), C delta>5, 0<delta<=1, satisfies the bookkeeping.
Negligible merely in d=n^C against poly(d) tests would not suffice.

## 3. From deterministic scalar lists to a BP control

Use l=ceil(log2(n+2)), M0=2^ceil(n/l^7), and pad any acyclic
deterministic one-input-bit BP to M0 nonterminals with fixed start
s and terminals a,r (use a constant edge for a terminal-only BP).
Define

    W=2M0+8,    T=16M0^2+4M0+6,      F=T W^2,
    J=(T-1)W n^2,                     b_h=ceil(h/k).

At a fixed input the selected edges form a forest rooted at the two
terminals. In any fixed order the M0 edge transpositions multiply
to one cycle per tree: the next edge joins different previous
components and therefore merges two cycles. Denote the product by
P. Add M0 dummy states, z, three anchors b,c,e0 and two spares.
For D=(a d_1 ... d_M0), C0=P D, set

    U=C0^(-M0) ((a z) C0)^M0,     A=(s b)(c e0),    B=(b c e0),
    V=U A U^-1 A,                 P_all=V B V^-1 B^-1.

The inverse visits C0^(-j)(a), j=1,...,M0, are distinct since D
inserts M0 dummies after a. They include s exactly on acceptance.
The conjugate swaps with z in U form a star on these visits, hence
move s exactly then. The anchors are fixed by U. If s moves then
V=(b s U(s)) and P_all=(b s c); otherwise P_all is identity.
Counting D as M0 swaps gives 4M0^2+M0 factors in U and T in
P_all, counting A and B as single constants. Write the product
P_T ... P_1 in chronological factor order.

For the h-bit input padded to b_h digits expand a fresh u-bit root
as in Section 2 to J terminal bits (J=2^o(n)). Rank the W priorities
of n^2 bits at each interior time, ties by index, defining sigma_i;
set sigma_0=sigma_T=I. Apply SC independently to all F entries of

    L_i=sigma_i P_i sigma_(i-1)^(-1).

All descriptions use the same private priority data. The entry
circuits compare priorities, sum smaller indicators by carry-save
and final parallel carries, and OR the W^2 possible matched pairs;
no long matrix product is inside SC. Allow also selection of one
of two P_i by x<j and one puncture with arbitrary explicit bits.
Select the off-path seed once by parallel prefix matches and a
balanced multiplexer, then process remaining digits, gating unused
levels. Total fan-in-two depth is O(sqrt(n) log^2 n+log(M0+2)),
eventually <=floor(n/l^6), even with constant basis-conversion
factors. Size is 2^O(sqrt(n)) poly(n,M0). This common public
o(n) depth bound and h>=n/4 are enough for SC. The priority seed
and private layouts are not printed.

**Complete-law comparison.** For equivalent BPs change all P_i
simultaneously on x<j to the second BP, j=0,...,2^h. Use actual
endpoint layouts. At edge j rewrite to a true puncture at x=j;
given fixed descriptions replace the F independent SC outputs at
cost F delta_sc. Replace the punctured bits jointly by uniform and
regenerate every dependent SC description and list. At that point
the frontier is independent. A tie costs at most
(T-1)W(W-1)2^(-n^2-1) by union bound. Otherwise all interior
permutations are independent uniform. To keep every L_i fixed set

    sigma'_i=L_i sigma'_(i-1) (P'_i)^(-1),     sigma'_0=I.

The last mask is I since the whole products agree. This is bijective
by reversal; reorder the same sorted priorities accordingly at each
time. Thus on the coupled no-tie inputs all entry functions agree
everywhere. Another F delta_sc changes their private descriptions.
Charge ties once, reverse the array change and undo the puncture
rewrite on the second side. This gives the one-collection bound

    delta_BP(h) <= min(1, 2^h [3F delta_sc(h,S)
                    + 2(2b_h+1) eps_H
                    + (T-1)W(W-1)2^(-n^2-1)]).                    (A2)

Conditioning on the fixed circuits in the scalar comparisons is
legitimate only with a uniform gap over *all* these pairs. The
array comparisons instead rebuild every affected output from the
challenge. This uses no joint security premise about SC inputs.

## 4. Physical meaning of the control

The collection need not be a short five-state BP list itself. It
implements a **specified triple** on any disjoint target of d0>=3
bits, controlled by the BP, with arbitrary initial data everywhere.
After O(1) previous pins enumerate assignments to another

    max(0,ceil(log2(2W+5))-d0)

selectors. Enough remain since log W=o(h). In the enlarged target
put two W-state banks, three anchors and a parity pair. For each
true entry u->v swap (0,u) with (1,v), paired with a swap of the
parity pair. At each time exactly W bank swaps fire, on disjoint
edges. Follow with all W similarly paired identity-matching swaps.
The 2W parity actions cancel; bank zero sees L_i, bank one sees
its inverse at this step only. The accumulated action on bank zero
therefore moves its start exactly for acceptance and fixes the
external anchors. Apply the same two commutators as in Section 3
with this action in place of U. Only the desired triple remains:
label its three extended points by the first anchor, bank-zero
start and second anchor. All other states are restored, irrespective
of the action on bank one. Different assignment triples have
disjoint supports. A pin is substitution in the *existing* lists,
not a new lower-arity SC call.

For literal gates, (a b)(c d)=(a c b)(a c d) and
(a b c)=(a c b d e)(a c e d b). Rename the scalar 5-cycle twice
for a controlled triple. Each scalar instruction on the target
plus its selector acts by at most two triples per selector branch;
the selector is restored. On p>=3 wires affine translation and
elimination of two independent differences move three points to
all ones and its two unit neighbors in O(p) gates. Split coordinates
evenly, the two differing bits in opposite halves. Each flip
targets one differing bit controlled on the opposite half.
Supports intersect only at all ones, so the two involutions'
commutator is precisely the triple in one orientation. Reverse
for the other. A flip with r>=3 controls uses r-2 dirty bits:
propagate successive products up a Toffoli ladder, toggle the
target, undo, repeat omitting the first update and its undo. The
two contributions differ by the product of all controls. Balanced
halves supply enough dirty bits. With only one spare split the
controls, toggle the spare on the first half, toggle the target on
the spare and second half, repeat both; each half has the necessary
ladder bits. Conjugate negative controls by NOT. All controls are
distinct and Toffoli controls can be printed in sorted order.

Cost per BP-controlled triple, including O(W) assignments and
all inverses, is

    O(n(B_h+1) T W^3) <= poly(n) 2^((1-chi)h)                     (A3)

eventually for any fixed rational 0<chi<min(xi,1). Indeed the
overhead has log O(log n+5 log M0)=o(h). A fixed five-point
permutation can now be controlled by decomposing into triples.
On shared target points use true cycles (01234),(02431) in a
commutator to obtain (03241) for AND, and inversion plus a
constant for NOT. A depth O(log n) Boolean wrapper therefore costs
poly(n) copies. For a parity convert each true output to (01)(23),
concatenate and multiply two copies of the result, the second
renamed to use (12)(34); the true product is a 5-cycle. This costs
linear length in the number of summands, essential below. These
constructions need whole permutations, not acceptance at one state.

## 5. Query checks

Write H for the **even transition permutation**, not the array.
Require both directions' coordinate BPs, with the size margin of
Section 7. Use Q2 for the actual smaller-domain price, and Q1's
singleton method, physical rules and endpoint insertion. Let

    b=floor(alpha n),  M=2^b,  m=n-b,  h_tag=b+ceil(eta n),
    h1=floor(h_tag/2), h2=h_tag-h1,    0<eta<alpha<1/2.

Choose invertible affine labels x=A u and y=D H(u) using the common
semantic table. At boundary i, the bucket is y[1..i],x[i+1..m].
Transition i has m-1 common bits, leaving piles selected by x[i+1]
and y[i+1]. Tag by h1 low-register bits of x followed by h2 of y;
both fit eventually. Order by (tag,u), coarse key c the first b tag
bits. All order and padding choices are public or semantic.

**Balance and multiplicity.** For random independent affine labels
count X for one boundary bucket and dyadic coarse interval of length
a. Its mean is a. Two distinct inputs have joint probability at
most (N/(N-1))^2(a/N)^2 by distinctness within each bijection. Thus
Var X <=5a for N>=4. Summing squared deviations over all buckets,
intervals and boundaries gives V of mean <=V0=5(m+1)(b+1)N.
For fixed integer d0>1/eta count ordered (d0+1)-tuples independent
in differences on both sides, with the same tag and common bits
at a transition. The mean count Z0 is at most

    16 m N^(d0+1) 2^(-d0(m-1+h_tag)) = o(1).

Indeed the constrained disjoint rows each kill d0 independent
differences; conditioning two unrestricted maps on invertibility
costs <=16. Minimize conditional expectation of V/(4V0)+Z0 by
trying at most 2N independent-next-row and bias choices per step.
For pair probabilities the remaining difference responses are
uniform, excluding zero only when all filled responses vanish;
the first point has independent uniform remaining bits by bias.
For tuples let a filled span of dimension r intersect the difference
annihilator in dimension j. Of 2^n-2^r choices, 2^(n-d0)-2^j
are in the annihilator; 2^(n-d0+r-j)-2^r increase j (span plus
annihilator). This gives a two-index completion recurrence, rejecting
violated constraints. Completion denominators have O(n^2) bits;
enumerating tuples and candidates is poly(N) for fixed d0. Public
ties give V<=4V0 and Z0=0 eventually. A tag class in a transition
has size <=K=2^d0: after j<d0 independent choices the two affine
spans exclude at most 2*2^j records, so a larger class extends to
a forbidden tuple.

Delete records with either low label >= M-2 (<=4N/M records).
Let D_g be the maximum absolute difference between the retained
count of coarse keys <c and c, 0<=c<=M, in bucket g. Each prefix
is a union of <=b+1 dyadic intervals. Cauchy-Schwarz, then charging
each deletion at each boundary, gives

    sum_g (D_g+1) <= sqrt((m+1)N(b+1)4V0/M) + 5(m+1)N/M.

**Event tests.** Enumerate completions on the side with
r=max(i,m-i-1) specified high bits. A tag pins at least h1 more,
so at most 2^(n-r-h1) candidates per tag. Obtain all n opposite
coordinates from restricted A,D compositions in the appropriate
direction with r variables, not the n-bit unrestricted domain.
Check the opposite common and tag bits, retention, original u and
both pile bits by polynomial Boolean wrappers. At the endpoints
use m variables and one set of n queries per low label. Affine
substitution occurs *before* BP publication; each queried affine
bit uses a parity chain, and output XOR uses two accumulated
parity states with serial BP copies. Only polynomial overhead.

For each assignment to <=K-1 coordinates of u, take the parity
of retained tag hits matching it, their coordinate parities, pile
parities and all further pattern parities on <=K coordinates.
Require odd count and agreement of all pattern parities with the
point proposed by coordinate parities. Any nonempty symmetric
difference of at most K+1 points has an isolatable point using
<=K coordinates, proving this test exact. Each actual hit is
isolatable by <=K-1 coordinates. Deduplicate and test zeroth
through (K-1)st ranks by counting smaller distinct hits via
existence/nonexistence of constant-size tuples. There are only
poly_K(n) patterns and tuples and O_K(log n) Boolean depth above
the long parities. Four fixed (source,destination) slots at each
rank therefore fire the correct event once, with candidate cost
linear up to polynomial factors by (A3).

## 6. Implementing the routing

**Q2 interior.** On the two piles of M slots, let
e=max(1,min(M-1,M-c)). Chronologically, swap e-1,e in pile zero
if needed for event parity; rotate [e,M) left in the destination;
swap source 0 with destination M-1; rotate [0,e) left in the source.
For source rank k and destination rank j (zero-based), follow a
record only if

    k <= M-D_source-6,          D_dest+6 <= j < M.

Before any event of coarse key c', the departures or arrivals in a
pile lie between c'-D_g and c'+1+D_g, by the two enclosing coarse
prefixes. Before its own departure, after r' departures, the record
is at k-r', nonnegative and <=M-c'-6<e(c')-1. Thus it avoids the
sign swap and suffix, and each earlier departure from its pile
decrements it. At departure position zero it goes to M-1; the
prefix does not touch it. After v arrivals it sits at M-v+j,
>=M-c'+5>e(c')+1 before a subsequent event and <=M-1. Each next
arrival decrements it safely. This includes equal source and
destination. At the end add the retained destination count modulo
M and, if odd, swap positions 0 and 1 afterwards: the result j
avoids that swap. The count differs from M by <=D_g, so the two
excluded rank tails cost O(D_g+1) per pile. Union bound along
each record's own addresses gives O(poly(n)N/sqrt(M)) exceptions.

Fixed suffix increments factor into high-to-low flips exchanging
the pairs with lower endpoint w 2^(t+1)+2^t-1 at least the cutoff,
and upper endpoint larger by 2^t. For a nonlast active input this
toggles the lowest zero then clears trailing ones, never using a
lower endpoint below that input. Bijectivity handles the last.
The admissible w form a suffix, partitionable into O(n) binary
prefixes. Invert for left rotations and conjugate by complement
for prefix intervals. A fixed swap uses a path of unit changes and
the reverse path without the last change. Thus each event is a
poly(n) product of generalized flips. Move odd full-local swaps to
the end by conjugating their two labels through subsequent fixed
actions, then pair them by evenness. For an even flip take one free
local coordinate plus target and a third coordinate; split the
third bit's two cases, each a double swap or identity controlled
by the event AND remaining literals. The target is disjoint from
these predicates. Section 4 implements these with poly(n) overhead.
Offsets use ordinary binary constant addition, with the same even
handling and a fixed exterior address test per pile, costing
poly(n) N/M per transition. No M-fold expansion of each event.

**Q1 endpoint detail.** Sort the first M-2 slots, retained first
then (tag,u), by inserting original label j at its rank r among
the j preceding original labels. Earlier insertions leave j in
place. Translate by a=M-1-j, rotate [a+r,M) right, translate back.
The reserve slots M-2,M-1 translate to a-2,a-1 since a>=2.
Here r is a sum of j predicate bits on the external high address,
each using two parallel candidate evaluations. The output sort
is run in reverse. The reserve swap never touches retained slots.

To check the counted suffix cost, write Q=2^f for the slot range
and k0 for cutoff (a+r here). At each bit t use the preceding
carry pairs with high address w of p=f-t-1 bits. Send each enabled
swap to root zero by clearing high bits successively. On the edge
clearing bit j with lower j live bits y, apply both endpoint swaps
if the corresponding number of paths is odd. Over F2 their boundary
is the desired swap vector plus its parity at the root. Apply the
root swap under that parity paired with the reserve swap, root
first; this works also for an overlapping or identical pair and
for p=0. The remaining reserve action is below the cutoff.

The relevant progression of lower endpoints starts at
u0=(2^j+y)2^(t+1)+2^t-1 with step 2^l, l=j+t+2; for the root
use u0=2^t-1 and l=t+1. If u0+Q-2^l < k0 the answer is zero.
Otherwise the count is 2^(f-l)+floor((u0-k0)/2^l), so take bit
l of the difference XOR [l=f]. This largest-endpoint guard avoids
a second clean register. Both signed differences fit modulo 16Q
when 0<=k0<8Q. For the endpoint, k0<=M-1.

Specialize nine external coordinates to each assignment, pinning
those query inputs as constants. The f local positions including
the live y bits and four specialized positions suffice for each
subtraction at the prescribed test point: y already occupies the
right locations, the other minuend bits are constants. Subtract
the fixed offset and decrement for each predicate, high to low
under lower-zero tests. To guard a flip by a predicate, toggle
one dirty bit by the predicate, apply the dirty-controlled flip,
repeat both; the incoming dirty contribution cancels. Its toggle
uses the dirty bit and two spectators as a three-bit target (four
swaps), leaving two specialized bits t0,l0 untouched. All these
predicate calls use unchanged external selectors after the pins.

Specifically, with arithmetic U avoiding t0,l0, conjugate the
toggle of l0 guarded by t0=0 and the result bit by U (compute,
toggle, undo). This involution only changes l0 and fixes t0=1
even off the test point. Commute it with the double swap joining
target zero to its t0 neighbor, and two other points at t0=1.
The supports intersect just at zero on acceptance, not at all
on rejection. This produces a conditional triple, relabeled by
an affine change to the prescribed states, including the nine
specialized values. Live y is external to this triple and restored.
Combining the guard and parity triples by five-point operations
and summing over the 512 assignments gives the desired even
edge/root operations. There are O(f^2) tests per rotation. Hence
one insertion costs M poly(n) times (A3) at h=m, not M^2 such
calls, and the two whole sorts cost M^2 poly(n) times (A3).

**Correction and separate Q1 check.** Include A and D^-1 physically
at the ends (O(n^2) gates). For actual word W0 compute H W0^-1
on all points. Its support is at most the exception count; both
permutations are even (n>=4). Split into swaps, pair in order and
realize the resulting triples by Section 4, on the **left** of W0.
This costs O(n) per exception and works for zero exceptions too.

Q1's alternative deque route is not required for Q2. Its linear
labels give collision probability <=2^-m for distinct records, so
the sum of squared bucket errors has expectation <=(m+1)N and can
be derandomized by the difference-response rule above. Deletions
and capacity M-2 yield total overflow <=(m+1)(N/sqrt(M)+2N/M).
Blocks above 4M cost at most twice the sum of absolute deviations
of their two input buckets. In other blocks the greedy independent
tag rows leave <=m N (4M)^d0 2^(-d0 h_tag)<1 independent tuple,
giving multiplicity <=2^(d0-1). In the deque [4,2M), the two
lists in increasing and reversed order lose a left or right slot
per choice; valid local ranks with ordinal <2(M-2) survive even
when another list overflows. Excess ordinals are bounded by source
overflow, and the inverse destination merge restores valid ranks.
The public placement's possible odd swap is paired across an unused
outside bit. The same suffix construction with Q=2M and cutoff
4+smaller-tag-count+rank-index has k0<8Q on eligible blocks; the
reserve pair is below it. Totalization elsewhere still yields even
operations. With full-domain list price B this gives Q1's
poly(n)(N/sqrt(M)+B sqrt(NM) 2^h_tag) bound, since the candidate
count is <=2 sqrt(NM). This full-domain price is **not** what
justifies small xi; use Q2's split tags and restrictions below.

## 7. D13 size interface

It suffices that each input coordinate BP **before** affine query
composition has log2 size O(n/l^8) with fixed constants, uniformly
over every ordinary and hybrid description. This leaves room for
poly(n) expansion below log2 M0=ceil(n/l^7). Alternatively require
the M0 cap directly **after** the specific substitutions. An arbitrary
M0-node BP before expansion is not the latter promise.

Here is my check of the internal interpolation and simulation
calculation in D13 Section 3, not of its external stage inputs.
Take w=ceil(n/l^10), Rg=l^13 and chunk length t=ceil(n^(3/5)).
For a width m>w, child m-floor(2m/5) is 3m/5+O(1); starting
at n this gives O(log log n) levels, total width <4n eventually
and leaves in [3w/5,w]. Then m Rg>=n l^3 above leaves. A leaf's
l(1+ceil(20 n l/m)) sweeps of m layers use <=24 n l^2 layers
eventually. Thus a local index using layer and <=n position bits
fits in 4n bits. Assume the specified n^o(1) chronological stages,
fixed schedule, and the promised bit access to earlier stages.

For depth D'=O(log^2 n) fan-in-two switches on current low bits
and actual Boolean key bits, with the key independent of the evolving
low coordinates, sum over all t-bit flip histories. For each history
the current low bits are fixed complements of chunk inputs. Replace
each Boolean gate by its multilinear expression, multiply consistency
factors (switch value or its complement) and the guessed output bit.
The unique consistent history on Boolean data proves correctness;
degree is <=1+t 2^D'. **D' is local switch depth**, not the entire
priority/seed-tree depth. Earlier-stage key bits must be computed
as true Boolean values, not interpolated as low inputs. A fixed
exceptional lookup table can use its degree-m multilinear expansion.

Let r0 be the least power of two >=4+l+ceil(log2(t+1))+D'.
Then r0=O(log^2 n) and 2^r0-1 exceeds both degrees. Start at F2
with trace-one a=1; double the degree by Z^2+Z+a. The trace of
x^2+x vanishes, so the quadratic is irreducible; conjugates of its
root z sum to one, so az again has absolute trace one. Basic tower
arithmetic takes poly(r0) time (constant many smaller operations per
doubling for multiplication, inversion by powering). Interpolate at
zero using more nonzero points than the degree; the coefficients
can be precomputed in 2^O(r0) time.

For the in-place simulation, let v be the true previous vector,
P the chunk polynomial, and Y0 arbitrary. At each nonzero point u
scale Y by u, add v recursively using X as scratch, add the weighted
P(v+uY0) to X, then undo the recursive addition and scaling on Y.
Induction applies also to the undo with the *new* arbitrary X.
This restores Y and adds exactly P(v) to X, or any requested scalar
multiple. A bit read saves one entry, adds, takes the difference
and unadds. Earlier bit reads restore both arrays. This justifies
sharing two arrays even for different active prefixes. The
exceptional table enumeration needs no earlier call inside its loop.

There are O(n^(2/5) l^2) chunk levels with polylogarithmic frame
cost and 2^O(log^2 n) interpolation choices per level. Histories
are live only during the polynomial evaluation, not during recursive
previous-vector additions. Charging one active history per live
stage, the history workspace, formula traversal stack and recursion
metadata together fit n^(3/5+o(1)) bits. A fan-in-two formula of
depth O(sqrt(n) log^2 n) admits a heap-path traversal with a path
and a constant-size traversal status per level. The two field
arrays cost O(w log^2 n)=O(n/l^8) bits; exceptional enumeration
adds O(w). Provided ordinary non-sweep procedures meet D13's stated
unit-earlier-call time and space budgets, the recurrence

    T_j <= 2^(n^(3/5+o(1))) (1+T_(j-1)) + 2^O(w)

gives log time O(n/l^8) through n^o(1) stages. Acyclic time-unrolling
uses time times the number of configurations: log size
O(n/l^8) including addresses of the bounded hardwired data.
Input bits are queries, not an n-bit mutable input copy. A fixed
number of serial substitutions with sizes multiplying preserves
this log bound. This is only an interface check: address layouts,
key independence, the actual stage bounds and the hypotheses for
all masks, inverses, and exceptional tables are for the outer audit.

## 8. Handoff and quantitative choices

**Conditional transition publisher.** Supply the actual table of
an even H on n bits (or evaluate it in poly(N) time), deterministic
bit BPs for H and H^-1 as in Section 7, and use public schedules.
Choose any fixed rational 0<chi<min(xi,1/2), then

    alpha=chi/(2+chi),    eta=alpha/8,    d0=floor(1/eta)+1,
    gamma=1-alpha/3.

For example chi=1/6 recovers alpha=1/13, eta=1/104, gamma=38/39
when the final scalar saving permits it. Do not retain these latter
numbers for a tiny xi. A hardwired rational lower bound on xi
suffices; a shrinking n-dependent positive saving is not covered.

For arithmetic only, a pre-padding saving
1/(2^21 (d_loc+1)) as in [the earlier price calculation](report.md)
with fixed locality d_loc would allow xi=1/(2^22 (d_loc+1)),
chi=1/(2^23 (d_loc+1)) and alpha=1/(2^24 (d_loc+1)+1).
Thus even then 1-gamma=alpha/3 is fixed. This example certifies
neither the cover comparison nor the existence of SC.

At transitions r>=ceil((m-1)/2); at endpoints r=m. Both lie in
[n/4,n-3] eventually. Further pins consume existing controls only.
Use independent BP collections in fixed candidate order, reusing
each one through all tags' required operations, comparisons, pins,
permutation relabelings, copies and inverses. The safe fresh count is

    J_Q = 2 n M + m n 2^h_tag 2^(n-ceil((m-1)/2)-h1).              (A4)

The transition cost up to poly(n) is the maximum over r of
2^(n-r+ceil(h_tag/2)) 2^((1-chi)r), plus the endpoint and correction
costs. Thus the literal gate exponent before padding is at most

    max(1-alpha/2,
        1+(alpha+eta)/2-chi(1-alpha)/2,
        1+alpha-chi(1-alpha)) + o(1)
      = 1-7 alpha/16 + o(1) < gamma,                              (A5)

since chi(1-alpha)=2 alpha. In particular every sufficiently large
n has at least six spare gates at L=2^floor(gamma n). For odd
surplus use the identity X_a CX_(a,b) X_a CX_(a,b) X_b, then
fill pairs by doubled NOTs with independent public-law choices.
The output is exactly L positive NOT, CNOT or Toffoli symbols on
the same n wires, product H on every tape, gL printed bits with
g=2+3ceil(log2(n+1)), unused fields zero, controls sorted. It
needs no setup or initialized data. Before deterministic size
conditions fit use common finite conventions: for even H and n>=3
a canonical semantic cycle splitting into paired swaps and triples
has O(nN) gates with common slack and padding; on n=2 enumerate
the finite group and pad; n=1 even means identity, n=0 empty.
The final outer contract's n=1 issue for arbitrary input words is
separate. No unknown security cutoff is used by the algorithm.

Per collection a sufficient budget is F t_sc + poly(N,M0,max B_h)
time, z_sc plus polynomial storage and u+F r_sc fair bits using
worst-case scalar budgets. The retained lists have
O(F B_h log(n+2)) bits. Sequential transition costs are at most
J_Q times the maximal collection time plus polynomial semantic,
tag search, compilation, repair and padding work; coins at most
J_Q(u+F max r_sc)+floor(L/2), space one scalar workspace plus
polynomial tables, lists and postprocessing. All polynomials here
have fixed degrees for fixed chi (possibly very large due to K).

For equivalent descriptions the affine choices, candidate schedule
and all restricted functions coincide semantically. The full gate
word, including the exact repair computed from the actual gate list,
is common postprocessing of the table, publications and padding
coins. Recompute the repair on each challenge, never fix it as
independent context. At q0 fresh emissions the gap is bounded by

    min(1, q0 J_Q max_h delta_BP(h)).                               (A6)

Two affected transitions can therefore use 2 J_Q max_h delta_BP(h)
before any further outer losses. These bounds are uniform over
fixed pairs and continue to hold after averaging over jointly
chosen equal pairs with common context and independent issuance
tapes. They do not compare different H, or allow disclosure of a
private priority root alongside its lists.

For final test size Ttest, pair and side bits P, q0 outputs of
gL bits, take for example

    S = Ttest + P + q0 gL + 2Astar + c_machine(Astar+1)^2 + 10.

Here Astar includes the **composed** auxiliary work and input sizes
for one scalar or ordinary array comparison, including the N^4
array, all regenerated lists, dependent output and repair, and any
additional surrounding computation in the application. Charge
actual outer lengths if larger. Hardwire independent contexts by
averaging over their coins. A bounded multitape computation unrolls
by recording O(Astar) cells and head marks for O(Astar) steps.
Use one such enlargement, not a repeated squaring down a hybrid
path. For every fixed polynomial final observer and number of
emissions this remains poly(N). Equations (A1), (A2), (A4), (A6)
lose only poly(N) factors and the tie term stays negligible.
The uniform maximum over h, private hardwirings, thresholds and
frontiers is essential; a pointwise guarantee for one circuit family
or just uniform PPT would not justify these conditionings.

**Verdict.** The inner implication delivers (A5)-(A6) and the D13
puncture bounds at the displayed dimensions. Its open inputs are
SC itself and the separately quantified ordinary term for (A1);
the outer caller must establish the Section 7 and fixed-address
conditions and budget its own losses. No grid, outer masking,
block recovery or end-to-end conclusion is asserted here. No
finite experiments were run.
