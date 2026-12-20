# Shared representatives for nonlinear input summaries

20 December 2026. **Keep, unconditional restricted construction** for
[December B](../plan.md), N=2^n, rightmost first. [Q76 audit and
cost checks](batches-checkpoint.md). This part uses no batch
publisher or ordinary premise. It uses Q76's *physical* placement
idea to improve the [translated vote](open-audit.md), and also
allows many different anchor tables. The compiler uses only the
common truth table.

Here is a simple global example. Fix k and delta>0. A scalar sign
is a product of at most k signs. For each factor there is a separate
block of >=delta n input bits. The blocks of this product are disjoint
and leave >=delta n positions outside their union.
Factor i can read every bit outside block i, and on block i it can
read an **arbitrary nonlinear message** of up to one quarter the
block length. Thus no coordinate in a block need actually be
omitted, and the other factors can read that block in full. There
is no size bound on the local tables. The products may vote with
signs or be assembled by a transcript argument. Blocks and messages
need not be common across products, output bits or directions.
Applied to all forward and inverse bits, Section 5 gives a fixed
exponent saving even for complete positive NCT words. Other uses
below allow almost no saving in each message length, and arbitrary
row-dependent changes of the remaining address.

## 1. Physical interface to Q32

Use z live bits in each orientation as in [Q32](../fixed-subcubes.md),
Sections 1-4, including that note's deterministic P7 input
(campaign/xio-pairing-free-20261219, uncommitted at base 1172f72,
publisher/charts-v1.md, Sections 3-6). In place of a bit list
allow a deterministic procedure implementing any prescribed
5-cycle on five points of a disjoint target of >=3 wires if the
bit is one, identity otherwise. It must restore all selectors,
work on all target points and tapes, and admit the same price
bound at every placement. Count literal positive NOT, CNOT and
Toffoli symbols. Use the triple, commutator and parity rules of
[A Section 4](../binary-route/array.md). A complete such action
acts like a five-state Boolean product in a wrapper, including in
inverse and renamed copies. The individual internal gates need
not preserve selectors.

Here is why substitution is possible without a fresh scalar
compiler for every restricted map or any synthetic zero wires.
For a fixed coset, on the h consecutive specified chart positions
of the chosen side (Q32 Section 2), the map from the z live bits
is affine **injective**. These positions are physical external
selector wires at a transition. At an end comparison specialize
the three external bits in P7 as required, leaving at least
h-3 >= z of those positions free, since h-z has linear slack.
If inconsistent skip the candidate. Otherwise the compatible
values of the remaining positions form an affine subspace, and
the inverse there to the live bits is an affine injection: the
deleted coordinates are fixed, not forgotten. Extend its linear
part to a surjection from the remaining positions onto all z bits.
Indeed match independent domain directions on the compatible
flat to their prescribed independent images, then fill a basis
of the codomain using spare domain directions. Adjust the bias.
With no pins this is just a full-rank left inverse.

Complete those z outputs to an invertible affine change of the
remaining selector wires. Implement by NOT and CNOT elimination,
run the physical control, undo the change, **then** enforce
the compatibility tests on the original bits in the usual
whole-product wrappers. Off the compatible flat the extension
need not be meaningful. Different candidate bits can each use
this procedure. In particular P7's insertion counter only sees
controlled triples on its local register after specializing the
external positions. A temporary target bit borrowed for control
operations is always returned with its current value, never
presumed unchanged from the start of the outer computation.
All vertical compositions in Q32 use only these resulting actions
and polynomially many copies or linear-price long parities.
The z-bit programs need not work under arbitrary rank-deficient
substitutions unrelated to these charts. The same cost condition
(32.1) is sufficient up to poly(n), for the same final rate.

## 2. A vote allowing many anchors

Fix an integer k independent of n. On l bits, d>=1, use disjoint
blocks b_i of t_i>=d bits, i=1,...,j with j<=k, and remaining
bits z0 of length >=d. For now fix a public abelian group of
permutations of z0, with 2^O(n) enumerated elements; each must
be realizable conditional on a prescribed block value using
poly(n) gates and one dirty spare. For instance take the trivial
group, all XOR translations, or independent additions on
fixed-size digits. These examples are public rules for every
choice of blocks; they require no fitted group.

An atom A is a product of j signs A_i. For each i, as b_i varies,
the sections on the remaining variables have <=2^(t_i-d) types
up to the indicated permutations. That is,

    A_i(b_i,y,z0) = D_(i,h_i(b_i))(y, pi_(i,b_i) z0),         (1)

where y lists **all other blocks**, h_i takes at most 2^(t_i-d)
values, and pi may be chosen separately for every b_i. No part
of this representation is supplied. Even the partition of the
variables can vary. Fixed ties in a deterministic enumeration
of the allowed block choices are understood.

**Claim.** Given a rational table F on l<=n bits in [-1,1],
a deterministic algorithm produces one physical sign G, length
poly_k(n) 2^(l-d), with

    E F G >= 2^(1-2^k) |E F A|^(2^k)                           (2)

for every such atom. Work is polynomial in N and the table bit
length at fixed k. This procedure never enumerates maps h_i,
families of pi's or tables D. Signs in products are represented
by their exponents, so multiplication is XOR.

**Construction.** At budget zero return the better constant. At a
positive budget try all first blocks b, of t bits, and all choices
of the residual register z0 (retained for the recursion). Keep a
constant candidate as well. Write x for the remaining variables,
and let rho act on z0 only. For each pair b,c of first-block values
and each individual group element rho, apply the construction with
one less factor to the table

    F_(b,c,rho)(x) = F(b,x) F(c,rho x).

Compute the actual mean of this table times the resulting sign.
Keep the best mean w_bc and its program and rho for each pair.
Means are nonnegative by the constant option. Pick at most
r=2^(t-d) anchors c by greedily increasing

    P(C) = E_b max_(c in C) w_bc,       P(empty)=0.

At each step take a largest marginal gain. This gives at least
half the optimum: adding any one further column helps only by
its excess over the current per-row maxima. Thus the sum of
gains for the optimal columns dominates the deficit. After r
steps the deficit is at most (1-1/r)^r times the optimum, also
valid for r=1.

Assign b to its best selected c(b), with associated shift rho_b
and sign Q_b(x). Produce the sign

    Q_b(x) D_(c(b))(rho_b x).                                  (3)

If D_c initially had real entries F(c,.) this would attain the
greedy value. Choose each entry instead to be the sign maximizing
its contribution to E F G, possible by linearity even when many
rows use that entry. No loss results. Take the best such finalized
candidate over the allowed choices. Each recursive level enumerates
2^O_k(n) options, depth k is constant, and rational products
involve at most 2^k original entries. The bit costs of evaluating
means, comparing, selecting and rounding are polynomial.

## 3. Why the greedy selection works

Consider any witnessing nonconstant product A. Take its first
block, and draw **one** anchor uniformly from each nonempty type
of that block, independently of b. For a uniform b use its own
type's anchor c; the alignment rho=pi_(1,c)^(-1) pi_(1,b) is
among the tried options. Then A_1(b,x)=A_1(c,rho x). Conditional
on their common type, b and c are independent uniform representatives.
If we write w for the common aligned coordinate pi_(1,b) x,
it is uniform independently of b,c. Consequently

    E_(b,c) E_x F_(b,c,rho)(x) A(b,x) A(c,rho x)
     = E_(type,w) (E_(b|type) F(b,pi_(1,b)^(-1) w)
                                  A(b,pi_(1,b)^(-1) w))^2
     >= |E F A|^2.

The other factors each retain form (1) with **no** increase in
type count. For fixed b,c,rho, the product of the two sections of
A_i at i>1 uses the same h_i and pi_(i,b_i), since rho commutes
with pi_(i,b_i); compose the second template with rho inside the
new template. The selected blocks are disjoint, so rho does not
change any b_i. The aligned first factor cancels. Induction on
the budget, followed by convexity of the absolute power, thus
bounds the expected value of this feasible anchor set from below
by

    2^(1-2^(k-1)) |E F A|^(2^k).

This is at least twice the required right side, with equality of
the coefficient at k=1. The inequality follows from
2^(k-1)>=1. The greedy loss at most two proves (2). Actual
assignments need not respect any hidden type or satisfy any of
the witness equalities.

**Physical price.** For the first factor of (3) concatenate
the 2^t recursive controls, each ANDed with its b equality.
This costs poly_k(n) 2^t 2^(l-t-d). To read the second factor:

1. Apply rho_b to the residual register conditional on b, costing
   poly(n) 2^t in all. For XOR translations just flip the indicated
   bits controlled by b. The target supplies a restored dirty
   spare; each elementary controlled action is independent of
   its initial value.
2. For each selected c run a truth-table reader D_c on the
   l-t remaining wires, gated by the flag c(b)=c. The flag is
   an XOR of point indicators over its assigned rows. These
   disjoint lists have **total** length 2^t before polynomial
   expansion, not r 2^t. Charge at most poly(n)(r 2^(l-t)+2^t).
3. Undo the conditional permutations. The assignment flags
   used only b, so the control is now on the original input.

Both r 2^(l-t) and 2^t are <=2^(l-d). Inverses and renaming
on the target use the same prices. This proves the claimed
literal bound and explains the requirement to keep d residual
wires. No operation replaces b by the generally noninjective
type index.

**Two extensions.** The same proof works for a nonabelian family
if each group element has at most 2^a conjugates, and the original
type counts are <=2^(t_i-d-(k-1)a). When aligning a first block
by rho, add to the type of i the conjugate
pi_(i,b_i) rho pi_(i,b_i)^(-1). It selects which permutation
to apply inside the second template and costs at most a bits
per previous step. Alternatively for the trivial group one can
allow h_i to depend arbitrarily on earlier blocks, with at most
2^floor((t_i-d)/2^(i-1)) types per fixed prefix and arbitrary
templates there. Process the given order, trying all orders.
Each alignment combines two type indices for the remaining
factor and hence at most doubles their bit budget; the prefix
dependence is again only on earlier remaining blocks. At its
own step the full allowance is respected.

Finally the original [translated lemma](open-audit.md), Section 2,
with arbitrary linear spaces and degree drops, can itself use
this physical price with d=t. There the one chosen anchor is
common and the shift may act on **all** remaining bits; a
controlled XOR translation and its undo cost poly(n) 2^t.
Keep that lemma's separate derivative induction and its stronger
correlation (no greedy loss). Its earlier l-t/16 literal exponent
is now l-t under the physical interface. This last assertion is
not about the syntactic five-state list model.

## 4. Threshold and endpoint cost

Take fixed k>=1, d linear in n and g=floor(d/2^(k+11)). On
l live bits suppose a real signed combination of atoms from
Section 2 has absolute mass <=2^g and signed margin >=1/2 for
the desired sign sigma. It is harmless for each atom to have
one extra affine sign: try all such characters multiplying F
before the vote and restore the chosen character at the end.
The conditional laws here are just uniform averages on finite
Boolean tables. No stochastic assumption is used.

For each probability p with cap 2^(g-l), put
F(x)=2^(l-g) p_x sigma(x). Some atom (with its optional affine
sign) has absolute correlation >=2^(-2g-1) against F. Hence
(2) gives an actual vote with p-correlation at least

    nu=2^(-4g 2^k).

Indeed converting back multiplies by 2^g, and g>=1 eventually.
Run [the capped-vote argument](cylinders.md) Section 2, using an
odd T in [64(l+1)/nu^2,64(l+1)/nu^2+2], exact rational updates
and sorted corrections of fewer than 2^(l-g) majority errors.
All votes use physical controlled cycles. Take majority above
them as in [the previous construction](open-audit.md) Section 3.
Even charging T^129 for all copies and expansion, the price
before corrections is at most

    poly_k(n) 2^(l-d + 1032 g 2^k) <= poly_k(n) 2^(l-g).

Corrections fit by ordinary point tests. Failure to achieve a
threshold or price is a deterministic failure branch with full
lookup available; verify on every input. These computations use
poly_k(N) time and space, not poly(n) time. For a fixed live
space use these programs separately for all cosets and n masks
in each orientation. If only some basis is good, try all masks
and take the cheapest independent ones as in the previous note.
No recognition of the witness decomposition is necessary.

Thus whenever the chosen l-space satisfies l<=(1/2-eta)n and
g>=eta n eventually for fixed 0<eta<1/8, summing over cosets
costs poly_k(n) 2^(n-g) and Section 1 gives Q32's same-wire
positive NCT word of eventual length 2^floor((1-eta/64)n).
A bounded poly(N) list of candidate live spaces can be tried.
Use the least verified price with fixed ties and Q32's finite
and fallback conventions. On qualifying endpoints all choices
including repair and padding are table functions, hence exact
equality of words for unequal-length sources and any number of
emissions, at any fixed polynomial bound on source length.

## 5. A global criterion not requiring any known partition

Fix rational 0<lambda<=1/8 and 0<delta<1. Put

    l=floor((1/2-lambda/2)n),       d=floor(lambda^2 delta n/2),
    g=floor(d/2^(k+11)),            eta=lambda^2 delta/2^(k+13).

On all n inputs consider the sign of each output bit or basis
mask in both directions. Require margin >=1 from a real combination
of total absolute mass <=2^g as before. In each product choose
j<=k disjoint input blocks B_i of lengths t_i>=delta n with
at least delta n remaining positions. Factor i can read

    all bits outside B_i, and an arbitrary message h_i(B_i)
    taking at most 2^((1/2-2 lambda)t_i) different values.

The optional affine sign is free. This is the trivial group
version of (1). In particular lambda=1/8 allows one quarter
the block length. Neither the sets nor the summaries need to
be common between terms.

In each orientation take a uniform l-subset for the proof.
Except with probability <=(k+1)(n+1) exp(-2 lambda^2 delta n/9)
per term, all its blocks and its remainder retain at least
(1/2-lambda) times their original length. Indeed include positions
independently with probability l/n, use Hoeffding at a gap
>=lambda/3 eventually, then condition on size l, a binomial
mode. Thus some fixed l-subset loses total absolute mass <1/2
when dropping the failed terms over all n witness masks:
multiply the displayed bound by n 2^g. On every resulting coset
each retained block's message still has the same upper bound
on its number of values and therefore saves >=lambda t_i>=d
bits compared to its retained length. The remaining free
positions also number >=d. Margin is >=1/2 everywhere. This
proves the local condition of Section 4 with g>=eta n. Enumerate
all coordinate l-subsets, never the witnesses.

If the live space is already specified or one common collection
of blocks fits inside l-d coordinates, the local criterion instead
allows up to t_i-d message bits for a block of length t_i,
including rates above one half. It also permits the permutations
in (1) on the remaining live register. For instance the
arbitrary local function can read a state that was changed by
an unknown XOR update depending on the entire omitted block.
The update can have as many values as the block itself; only
the count of additional templates is bounded. The proof does
not charge those updates as messages.

## 6. Applications to nonlinear controls of NCT words

Here are source-side sufficient conditions; the compiler still
uses only the table. Use the record equations of
[the translated vote](open-audit.md) Section 6: in chronological
order each Toffoli produces one bit p_j which is the product
of two affine forms in the raw input and earlier p's. Outputs
are affine in the raw input and all records. This follows by
maintaining each wire as an affine function plus new record
variables at the corresponding gates. The system has a unique
solution on every input.

Group the records into <=k groups, allowing arbitrary interleaving.
In group i let E_i be the matrix of coefficients in its two
control rows per gate on **all records outside the group**, later
entries zero. Suppose sum_i rank E_i <= g. Guess the resulting
t0<=g independent incoming bits, using a row basis **separately
per group**. For fixed guesses each group computes all its own
records in chronological order. The following conditions need
only hold for the two full orientations separately, with different
witnesses allowed.

**High raw rank.** Give the groups disjoint raw input blocks B_i
as in Section 5. Restrict each group's raw control matrix to
columns B_i. Require rank <=(1/2-2 lambda)|B_i| there. There
is no rank restriction on the remaining columns: even if the
entire complementary register is read, the group computation
under fixed guesses depends on its own block only through the
values of this many linear forms. More generally the same
conclusion holds if for each guess the local record vector is
an arbitrary function of the complementary bits and a nonlinear
message satisfying the Section 5 bound. This version concerns
the resulting functions, not the number of linear control rows.

To verify the charge, let M p collect the incoming measurements
and y the guesses. At fixed y write p_i(x,y) for the vector of
records computed in group i. The exact consistency indicator is

    2^(-t0) sum_w (-1)^(w.y) product_i (-1)^(w.M_i p_i(x,y)),

with M_i the column block and w ranging over t0-bit strings.
Pairing opposite characters proves the identity. Multiplying
by an output sign merges each local record contribution into
its own factor and adds just one raw affine sign. Sum over y;
the actual chronological solution gives exactly one consistent y.
Thus the mass is at most 2^t0, not 2^(2 t0), and Section 5
applies. This improves the *scope* of the raw rank test from
the previous note: e.g. two groups each with its own n/4-bit
block can use all of the other 3n/4 coordinates, even with no
common restriction on the coefficients there. It is not a
claim that every prior parameter choice is subsumed.

**Long nonlinear updates.** There is another application on the
chosen live bits. In one orientation allow preliminary reversible
updates leaving all B_i fixed and replacing a residual register z0
by

    z0 + sum_i U_i(B_i),

where U_i are arbitrary vector functions, possibly full rank,
with no supplied descriptions. Other fixed coordinates can be
parameters on each coset. Each such update is a permutation,
with the same inverse. Apply the record grouping to the part
**after** these updates. On each live coset, conditional on the
guesses, require the i-th group's record vector as a function
of the updated inputs to use all other positions freely but
B_i only through a message of <=t_i-d bits. Here t_i=|B_i|
and at least d remaining live bits are required as in Section 2.
In the original variables the known-for-the-proof updates from
other blocks can be absorbed into the unrestricted template
of group i. Its own update is exactly the translation in (1).
The output affine sign in the updated coordinates contributes
an original affine sign and a product of local signs of U_i(B_i).
Allow one further type bit per group for these latter signs:
use <=t_i-d-1 message bits if this contribution is present.
The same consistency expansion thus proves Section 4 with the
physical translations. Only the existence of these descriptions
in each orientation is required, not the same group cuts.
The update can in particular be a sequence of positive NCT
subcircuits with separate controls in the B_i's and arbitrary
affine processing within a block restored before returning.
No compiler step extracts those updates.

**Scope and checks.** Empty incoming measurements make the
character sum a single term. Unused groups can be dropped.
If a block has just one type the greedy method needs only one
anchor even if many are allowed. If all rows had to be anchors
there would be no d-bit saving; that case is not used. If
different shifts change other selector blocks or invalidate all
the remaining type bounds, the induction does not apply. This
is a table-only result on the stated classes, not an unrestricted
comparison or a construction of Q76's missing samplers.
