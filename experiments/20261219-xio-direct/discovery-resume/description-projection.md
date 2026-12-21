# An adaptive projection on all spellings, with additive width

21 December 2026 at 146675c with the experiment delta.
[Checkpoint](description-checkpoint.md), [Q146 audit](q146-audit.md).
**Unconditional algorithm and alternative. The good alternative is
not proved universal.** The method supplies actual signed experiments
to [Q142](../frequency-transport.md) rather than asking for Q146
question banks. No new assumption. This is a different use of the
short-word promise from [row curve fitting](../row-curves.md).

## 1. Statement

[December B](../plan.md), positive n-wire NOT/CNOT/Toffoli, distinct
wires, rightmost gate first, N=2^n, arbitrary fixed polynomial source
bound s. Set T=max(1,s(n)) using the public integer bound. Allow a
blank in each slot. Write d in [a]^T in **execution order**, where
a is the size of that alphabet, and Q_d for its permutation.
All matrix products for images are chronological with inputs on rows.
Fix rational 0<eta<=1/16, W=2^floor((1/2-eta)n), b=T ceil(log2 a),
and a public polynomial-in-N width cap D>=1. Work at large n.

Here is the constructive rule. Its tests are real functions of the
**description**, not of the input record. A width-D test is specified
by T matrices depending on one letter each, contracted to a scalar,
with every bond dimension <=D. Keep rational data of bounded
polynomial bit length. Use the unnormalized counting inner product
on all a^T descriptions. Define, from P alone,

    r_xy(d) = [Q_d(x)=y] - [P(x)=y].

These are simultaneous measurements of the **same unknown word**.
One may use a real basis of their span, e.g. form contrasts by
elimination. The construction below uses all N^2. There is no
random generalization argument and no claim that other words
consistent with one small sample will generalize.

Start with the test 1. For the tests h_j collected so far let

    I = span { h_j r_xy : all j,x,y },
    Y = 1 - projection_I 1.                                     (D1)

The new task is to extract **any** additional compact test h with

    |<Y,h>| >= (2/W) ||Y|| ||h||,       h nonzero.              (D2)

No P labels are required at prediction time inside h. The test
need not describe an actual path, be nonnegative, or even have a
large value on the true word. Section 4 gives a deterministic
extraction algorithm, not a proof of (D2) for every residual.

**Result.** In bounded poly(N,s,D) table-only work, at most
ceil((b+1) W^2) successful additions suffice for an exact signed
representation of P of price <=W by poly(N,s,D) actual T-slot
words. In each round either the algorithm has such an output,
or adds the next test and makes definite progress, or exhibits
a concrete Y on which its compact extraction missed (D2).
The failure alternative includes exact identities on *all*
descriptions, a conditioning test and a witnessed width increase
described below. The algorithm does not necessarily see the
true short word, even on success.

Passing the first alternative gives eventual length
2^floor((1-eta/400)n) by Q142, since T<=N^(eta/4) eventually.
Charge all Q142 literal copies, verification, public maximum
with s(n)+6 for n>=2, padding of lengths two and five, canonical
finite startup, empty at n=0 and the parity convention at n=1.
On success the output is identical on equivalent descriptions,
including unequal lengths, given both sources and any polynomial
number of calls. On failure use verified padded source with
no comparison claim. No new wires or printed numerical weights.

## 2. Why the iteration stops or yields a specific residual

For any spelling d* of P, Y(d*)=1 because every element of I
vanishes there. Thus

    1 <= ||Y||^2 = <1,Y> <= a^T <= 2^b.                        (D3)

In fact the number of padded spellings is a lower bound. No
particular spelling, even as a tie breaker, is read. An arbitrary
P without the short description need not give this floor. This is
where low description length pays for the **number** of adaptive
steps even if the relative mass of a true path is 2^(-poly(n)).

For a fixed Y and any h among the tests, signed coefficients
Y(d) h(d) have image matrix exactly <Y,h> P by orthogonality.
Thus if

    |<Y,h>| >= ||Y|| ||h|| / W,      h nonzero,                (D4)

normalizing by <Y,h> gives total absolute weight <=W by
Cauchy-Schwarz. This is also true for any h in their span.
Test the whole span at once by projecting Y onto it. An actual
short list preserving the identities is obtained in Section 3.

Now take h satisfying (D2), with sign chosen for positive inner
product, and add it to the tests. Compute the new projection Y'.
The new residual space contains the old, so

    ||Y'||^2 = ||Y||^2 - ||Y-Y'||^2.

If ||Y-Y'||<=||Y||/W, then
<Y',h> >= ||Y|| ||h||/W >= ||Y'|| ||h||/W and the new
test itself passes (D4). Otherwise the squared norm shrinks
by factor <1-1/W^2. Sustaining that for ceil((b+1) W^2)
additions contradicts (D3). All comparisons can use squared
rational quantities. No rounding is applied to Y, Y' or I.

**Extra pass test and conditioning certificate.** For any
nonzero h in the test span S, let Z=projection_(I perp) h.
If ||Z||>=||h||/W, use Z h instead of Y h: its signed mass
is ||Z||^2 and the same exact identities hold. Try the entire
span before each extraction. On a basis f_j of S let G be its
Gram matrix and K the Gram matrix of the residual projections
of the f_j. A negative or zero direction for G-W^2 K gives
an explicit passing h. Rational symmetric elimination suffices:
pivot on a positive diagonal and take its Schur complement,
lifting directions by completing the square; a nonpositive
diagonal is already a witness. Thus a miss implies

    dist(h,I) < ||h||/W   for EVERY nonzero h in S.            (D5)

In particular (D5) for h=1 implies ||Y||^2<a^T/W^2.
This tests many simultaneous sample combinations *before*
any new compression, not just a price on a fixed path list.

## 3. Implementation and actual paths

A residual r_xy has width <=N+1: move one state from x through
the letter permutations, check y and subtract the constant.
Across **any cut** between a prefix U and remaining suffix V,
the success test for x is

    sum_z [U(x)=z] [V^(-1)(P(x))=z].

Thus a joint sample carries equality of the intermediate images
on every true description. Using just one common prefix-circuit
index is important. Replacing it by independent factors for each
x would not enforce these joint trajectory constraints. Besides
point samples one may append cheap tests for any signed sketch
or product of a fixed number of residuals: they vanish on all
true words. Retain the original r_xy for the exact identity.

Sums use direct sums of matrix products, products use tensor
products **with the same letter** at each position. To take
an inner product sum that tensor over the common letter at
each position and multiply these T ordinary matrices. This
also evaluates squared sums with arbitrary fixed prefix and
suffix. Compute projections by exact Gram elimination on an
independent subset. After j tests with the original residuals
only, the width of Y is at most

    1 + j N^2 D (N+1).                                         (D6)

The width is **additive** in the number of steps. Only the
new h has to be compressed. For example multiplying the current
weight by a normalized full-image linear price keeps its value
one at true paths but iterating that directly can multiply
width by N^2 at every step. Truncating that product in mean
square could lose the rare witness. Here even a very inaccurate
new h leaves (D3) true *exactly* by recomputing (D1).

For completeness, given the resulting Z,h (or Y,h), track
the joint prefix vector for their matrix products and the
permutation matrix of the prefix. Preserve the means of

    1,   Z^2,   h^2,   Z h,   Z h [Q_d(x)=y] for all x,y,

using the corresponding tensor coordinates before terminal
evaluation. Starting with unit mass, extend uniformly by all
a letters. Whenever there is a linear dependence of the
current feature columns, move the weights along that dependence
until one reaches zero, maintaining nonnegativity. The constant
coordinate gives both signs. Drop the zero and continue.
Every extension is the same linear map for all prefixes for
a given next letter, so all final means are exact. At the end
there are at most the polynomial feature dimension many actual
words, with probabilities p_d. Use coefficients

    p_d Z(d) h(d) / sum_d p_d Z(d) h(d).

The same Cauchy-Schwarz bound applies since both second moments
are preserved. Normalize absolute weights to probabilities
with the associated signs for Q142. This also covers cancellation,
coincident words and negative total signed mass before division.

All retained h_j can use the fixed dyadic precision in Section 4.
With these inputs every round solves its systems **anew**, with
common denominators of polynomial bit length, not recursively
substituted exact solutions from previous rounds. Matrix products
of polynomial length have polynomial bit length by clearing all
denominators per layer and bounding the number of terms in a
coordinate by a power of the dimension. The same holds for
Gram solutions by minors. In the final positive compression
use integer dependences from minors on a minimal dependent set.
Each elimination multiplies a common mass denominator by at most
one pivot magnitude, an additive polynomial bit charge; the
current features depend on actual prefixes, not earlier pivots.
This proves bounded bit time with fixed deterministic ties.

## 4. Extracting a test by joint suffix sampling

Take any public polynomial-in-N integer k>=1, and

    D = 4 k ceil(log2(8T)).

Here k is a rank parameter, not Q146's dimension. We obtain
the following concrete refinement of the failure alternative:
at one reported time cut t **every** rank-k approximation to
the unfolding M of the actual Y at that cut has squared error
strictly greater than

    ||Y||^2 / (8T).                                             (D7)

This concerns a description-space function derived from **all**
the data, not the rank of P or of a row-label matrix. The
algorithm also tries (D2) even when the sufficient estimates
below do not hold. It need not compute singular vectors.

### 4.1 Choosing actual suffixes

For 1<=t<T use as M the matrix whose rows are prefixes p of
length t and columns are suffixes v of length T-t, with entries
Y(pv). Start with no selected columns. Let P_t be the orthogonal
projector onto selected columns, B=(1-P_t)M and e=||B||_F^2.
If e=0 finish. Otherwise write b_v=B(:,v). Add a column v
with nonzero residual satisfying

    ||B^T b_v||^2 / ||b_v||^2 >= ||B^T B||_F^2 / e.            (D8)

Such a v exists by averaging with weights ||b_v||^2. To find
one, fix its letters in order, preserving the inequality on
the ratio of sums and requiring positive denominator. For
example the numerator sum uses

    sum_(v restricted,w,p,p') B(pv) B(pw) B(p'v) B(p'w).

Use four copies with p shared in the first two, p' shared in
the last two, then v shared in the first and third and w in
the second and fourth. At each position sum over the allowed
pair of letters and contract. This samples **one joint suffix**
against the entire set of unknown prefixes. No prefix list of
size a^t is formed. A zero denominator branch has zero numerator.
B itself uses only M and its selected actual columns C through

    B = M - C (C^T C)^(-1) C^T M.

Every C is a prefix matrix product obtained by fixing a suffix.
C^T M contracts its prefix leaving a suffix product. All
selected columns are independent by construction. Recompute
from the original M and selected suffix names, not from
rounded residuals. This takes polynomial bit time by the
same bounds as Section 3, with a fixed number of tensor copies.
The decrease in e is exactly the left side in (D8). Stop
at D columns or zero residual.

If M has any rank-k approximation of squared error <=epsilon,
B does too by projection. For its approximating column space
projector R of rank <=k we have tr(R B B^T)>=e-epsilon.
By Frobenius Cauchy-Schwarz, when e>2 epsilon,

    ||B^T B||_F^2=||B B^T||_F^2 >= (e-epsilon)^2/k.

Hence (D8) decreases e by at least e/(4k) then. After D
selections e<=max(2 epsilon, exp(-D/(4k)) ||Y||^2).
With epsilon=||Y||^2/(8T), this is at most ||Y||^2/(4T).
A larger measured e is the promised certificate (D7);
it is checkable by replay of the actual rational selections.

### 4.2 Combining the cuts without a multiplicative rank cost

Independently choose each P_t using the **same unmodified Y**.
Extend it as identity on the suffix coordinates. Form

    h0 = P_1 P_2 ... P_(T-1) Y,

rightmost first. Once a cut is projected, later projections
act on the left side of that cut only and cannot increase
its rank. For implementation choose the selected-column
matrix C_t at each cut. The first core is C_1. Intermediate
cores are

    (C_t^+ tensor I_a) C_(t+1),
    C_t^+=(C_t^T C_t)^(-1) C_t^T,

viewed as matrices per letter with the new letter as the
physical index. The last core is (C_(T-1)^+ tensor I_a)Y.
All these are contractions over prefixes. They give exactly
h0 at width <=D even when the earlier spaces are not nested
in the later ones. For T=1 take h0=Y directly.

For any current vector z, orthogonality gives

    ||Y-P_t z||^2 = ||(1-P_t)Y||^2 + ||P_t(Y-z)||^2.

Therefore ||Y-h0||^2 is at most the **sum** of the measured
final e's, and ||h0||<=||Y||. If every cut meets the
||Y||^2/(4T) bound then ||Y-h0||<=||Y||/2. Test the actual
correlation even if a bound fails.

### 4.3 Keeping the bit size fixed

To insert h0 as another test, use the following stabilization.
For a zero h0 skip this candidate. Otherwise at each layer
through T-1 choose a basis of reachable row states from
extensions of the previous basis by one letter, starting
from the initial vector. These are states of actual prefixes.
In their span use any fixed nonsingular minor to measure
volume. While an extension has a coordinate of absolute value
>2 in the basis, exchange it for that basis member. The
absolute determinant increases by a factor >2. The same
minor columns remain independent. Products on actual prefixes
have polynomial rational bit length, so nonzero volumes are
bounded between 2^(-poly(N,s,D)) and 2^poly(N,s,D) by minors.
Only polynomially many exchanges are needed. This re-basing
at each layer thus produces matrix entries bounded by 2:
they are precisely the coordinates of the extensions. On
the final transition output the actual h0 values of the
extended basis prefixes, bounded by ||Y||<=2^b. This gives
an exact representation without increasing width.

Round all entries with absolute error <=2^(-F) for

    F=2b+T ceil(log2(4D))+ceil(log2(T+1))+8.

On any description the error is at most
T D^(T-1) 3^(T-1) (2^b+1) 2^(-F) by telescoping the products.
Even multiplied by 2^(b/2) this gives norm error <=1/16.
The rounded h has a fixed polynomial description. Whenever
||Y-h0||<=||Y||/2, by (D3) its normalized correlation with Y
is at least (1-1/2-1/16)/(1+1/16)=7/17, sufficient for
W>=8. Thus failure of the actual (D2) test indeed implies
(D7) at a reported cut. This argument rounds only the new
test. Rounding the projection and losing Y(d*)=1 would
invalidate the stopping proof.

## 5. Skipping entire intervals; what remains

The following is a stronger algorithm than requiring every
single cut to be well approximated. Allow a larger polynomial
cap for the added tests. Take any fixed positive integer C,

    l = max(1, floor(C n/ceil(log2 a))),
    D0 = 4 k ceil(log2(8T)),   D = D0 a^l.

Run Section 4.1 on the current Y with D0 columns at every cut.
Call t usable if its measured remaining squared mass is at
most ||Y||^2/(4T). Use Section 4.2 on **only** the usable
cuts in decreasing order, treating all letters in each gap
as a single symbol. Include the two trivial ends 0,T.
If the gaps are all <=l this costs only polynomial time:
each block alphabet has size <=a^l. Expand the resulting
cores to single letters by keeping the incoming state together
with the letters so far in that block, applying the entire
block transition on its last letter. The width is <=D.
Section 4.3 with that D applies. The squared error bound is
still <=||Y||^2/4, using only the actual selected cuts.
If a gap is longer, also try the ordinary all-cut extraction
at width D before reporting a miss. This all-cut attempt
must use the actual (D2) test, not the stronger sufficient
estimates. Rounding is as before.

Thus a miss of this enlarged search implies **all** of:

1. The identities (D1), (D3), the near-containment (D5)
   of the entire accumulated test span in the residual span,
   and a low-width specification (D6) of the actual Y.
2. At some cut the exact rank is >D. Otherwise the all-cut
   procedure with D columns recovers Y exactly before rounding.
3. There are l **consecutive** interior cuts on every one
   of which the rank-k squared tail exceeds ||Y||^2/(8T).
   Indeed a gap >l between usable cuts has that many
   consecutive unusable cuts. The estimates compare to the
   original Y at each cut, not to different projections.

This uses no growth of D during the iteration. For example
isolated high-rank cuts arbitrarily far above k need not be
compressed themselves. One can choose k=N^c for any fixed
integer c>=1; it is not legitimate to choose k from (D6)
after choosing D from k. At T=1 there are no internal cuts;
if T<=l the full letter block is enumerable.

**First gap.** It would suffice to find an h satisfying (D2)
at the same fixed cap on every actual miss of this algorithm,
including the residuals reached after using those new tests.
Alternatively it suffices to rule out the joint miss above for
some fixed k=N^c,C, on short endpoints. This is not proved.
The floor in (D3) comes from an actual short spelling and the
sample equations are shared by all records. Neither bounds
the tails of these successive projections. A large tail alone
is not an obstruction to finding a much weaker (D2) test.
This is a search using the promise, not a proof of (146.1),
Q147 coverage, or the unrestricted comparison.

## 6. Exact checks

At 146675c with the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_description_projection.py

[Script](check_description_projection.py), [raw counts](
description-results.json). On two wires, all five letters
including blank, T=3, take W=2 just for the identities,
not the asymptotic threshold. Enumerate all 125 descriptions
and 21 reachable targets. Use h=1 then the exact previous Y
as added test, checking (D4) directly without the stronger
span shortcut. Weight equal endpoints by their actual counts.
Each target incurred one strict shrink and passed next;
672 signed matrix entries checked. At the two cuts after
the first projection, conditional suffix selection and the
exact decrease in (D8) passed 210 steps across 42 cuts.
All 42 additionally satisfied

    ||M^T M||_F < (1-1/(8T)) ||M||_F^2,

which implies (D7) at k=1 by the trace inequality above.
Thus narrow rank tails are a real issue even in cases
where the search passes at a larger width. This is not
a check of simultaneous asymptotic failure, bit rounding,
the final dictionary implementation or the Q142 compiler.
