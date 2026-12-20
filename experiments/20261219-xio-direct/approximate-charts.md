# Q43. Public signals with approximate translation directions

20 December 2026. **Author result, unconditional on a restricted
class** of [December B](plan.md). This is an alternative to finding
the actual frames in [Q42](frame-lists.md). It can use arbitrarily
many redundant table columns up to poly(N), some incorrect rows,
and independently chosen signal spaces at different cuts. It does
not yet supply such spaces for all endpoints.

## 1. Statement

Use N=2^n, any fixed polynomial bound s on the supplied positive
n-wire NOT/CNOT/Toffoli words (distinct wires inside a gate, controls
unordered, rightmost acts first), and let P be the common permutation.
For rationals 0<lambda'<lambda<1/5 put k=floor(lambda n),
R=2^k, E=floor(2^((1-5 lambda)n/2)). The density budget E is a
**number of points**, not a fraction. The output will be a positive
word of length 2^floor((1-lambda')n) eventually. There is no
allowance for incorrect evaluations in this word.

Take a deterministic poly(N,s) list of binary signal tables h on the
N original points, with poly(N,s) columns, generated from P and the
public parameters alone. The following joint witness suffices:

* There is a sequence of permutations F_0=id,...,F_l=P with
  l<=s+1. A transition G_i=F_(i+1) F_i^(-1) uses at most
  floor((n-k)/2) Toffolis with arbitrary affine interleaving.
* At each interior cut there is a listed h and vector-valued
  affine function L such that L(h(x))=F_i(x) off <=E points.
  Further there are k linearly independent shifts v in the
  ambient signal space with

      |A intersect (A+v)| >= N-2E,        A={h(x): x in X}.        (43.1)

  The shifts need not be provided. It suffices that h agree
  off <=E rows with a table carrying such an exact affine
  projection and whose image is invariant under k independent
  shifts. Indeed at least N-E of its distinct rows remain.

In particular, at zero errors arbitrary columns may be appended
to a basis of a true frame if they are functions of at most n-k
common linear coordinates of that frame. Use shifts in the
annihilator, with zero changes in the extra columns. An arbitrary
injective affine relabeling of all columns is allowed. There can
be exponentially many possible frames even at a single cut. The
algorithm neither lists them nor receives the projection L.
It need not know the F_i, their spellings, the exceptional points
or even which signal table corresponds to which cut.

**Conclusion.** On qualifying endpoints the deterministic compiler
gives the identical whole word on all supplied spellings, including
unequal lengths, at bounded poly(N,s) generation cost. All fresh
calls with both spellings known therefore have zero gap, without
any assumption. On other inputs functionality remains exact by
verification and fallback. No statement of uniformity in a fiber.

## 2. Turning nearly invariant sets into exact labels

Skip signal tables with fewer than N-E distinct rows. For each
other table keep one copy per value and assign fresh unused values
to the duplicates, in public order. Pad the ambient dimension to
at least n with zeros beforehand. Denote the resulting injective
table by h' and its image by B. If h was a witness, L extends by
ignoring the new columns and is correct on h' except on <=2E
points. Since B contains A, its overlap test (43.1) still passes
on the promised shifts. Enumerate differences of pairs of B
elements to find all passing shifts for B: an overlap is nonempty
for large n. Select **any** k linearly independent passing shifts
in deterministic order, skipping on failure. Let S be their span.

For a shift w put d(w)=N-|B intersect (B+w)|, half the size of
the symmetric difference. The triangle inequality and translation
invariance give d(w)<=2kE throughout S, whether or not a chosen
shift was a symmetry of the original witness. There is a union B'
of exactly N/R cosets of S keeping at least N-2kE points of B.
Indeed if c_j are occupancies of the cosets, the average overlap
over S is sum_j c_j^2/R. This is a weighted sum of the c_j with
weights c_j/R in [0,1] summing to N/R. The sum of the largest
N/R occupancies is no smaller. Choose those cosets, breaking
ties publicly. At least N/R are nonempty; it is enough to process
cosets of observed values using the R shifts.

Keep all h' rows in B' and assign the unused values of B'
bijectively to the other rows in order. Call the result h''.
The equations L(h''(x))=F_i(x) fail at <=b=(2+2k)E points.
Translate the last k bits of an n-bit labeling C_i(x) by using
the chosen basis of S within each coset, and use the coset
number in the other bits. More precisely choose an origin in
each coset and let C_i be its number followed by the coefficients
of h''(x) minus that origin. This is a bijection. Use C_0=id
and C_l=P without signal tests at the ends.

On X let sigma_w be the permutation which adds w to h''.
For the linear part M of L we have

    F_i(sigma_w x) = F_i(x) + M w                                  (43.2)

except at <=2b points for each w: the old and new points must
both be good. For nonzero w at least one such pair exists for
large n, and injectivity forces M w != 0. So M sends S to a
k-space of translations in the true frame. For every chosen
basis color the actual permutation in X equals the ideal pulled
back translation, except at <=2b points. This works even though
the compiler constructed C_i using **different shifts** from
any provided by the existence proof.

## 3. Paying for damaged components

For two successive witnesses use the colored graph on X with
both families of k translations pulled back through C_i,C_(i+1).
This is precisely the test of [Q26](two-charts.md) for the table
Q=C_(i+1) C_i^(-1) in the two low k-spaces. In the ideal graph
replace the actions by (43.2), with exact actions at the ends.
In F_i coordinates they are ordinary translations from a k-space
and G_i^(-1) T_u G_i from the other k-space.

Write t for the number of Toffolis of G_i. In the ideal graph:

1. There are at most N/R rooted types. In propagating an input
   translation through G_i, predict differences using only the
   linear parts of the affine gates. Impose two linear constraints
   per Toffoli to kill its control differences. Induction shows
   the prediction is correct on a space of dimension >=n-2t>=k.
   All these translations commute with both color families, hence
   preserve every rooted type and move each root freely.
2. Each component has size <=2^(2k+t). Ignoring Toffolis gives
   an invertible linear part J. The actual output differs from
   this affine map by a vector in the span W of the t target
   directions propagated through later affine gates. Thus the
   displacement under G_i^(-1) T_u G_i lies in J^(-1)(u+W).
   All edges stay inside a coset of the sum of the input k-space,
   the inverse linear image of the output k-space and J^(-1)W.

At most 4kb vertices have a changed outgoing color. Every ideal
component avoiding those vertices persists unchanged as a component:
the colors are involutions, so no new outside edge can enter.
The remaining vertices can each contribute at most one new type.
Consequently the actual number of rooted types is at most

    N/R + 4kb 2^(2k+floor((n-k)/2)) = poly(n) N/R.                 (43.3)

The exponent follows from E<=2^((1-5 lambda)n/2). No reconstruction
of the damaged components is needed. A bound on the number of
changed entries **without** the component size bound alone would
not give (43.3).

## 4. Joining the tables

Create vertices for all the labelings constructed in Section 2
and separate endpoints id,P. Join two vertices when the direct
rooted count on their transition is at most the explicit left
side of (43.3) before the equality. Use a first shortest path
of length <=s+1. This test and each step of the construction are
deterministic polynomial in N,s, including enumerating cosets,
colors and comparing rooted colored components by traversing from
their roots. Existence of the unobserved witness path suffices.

Use [Q26 Section 4](two-charts.md) at dimension k on each table,
**before** its last even correction. It uses poly(n) N/R gates
and causes at most that many point discrepancies per edge by
(26.4), with no omitted components. This pre-correction statement
does not require Q even; the approximate implementation is an
even word, not necessarily equal to Q. As in the
[several-cut construction](binary-route/transport.md), the ideal
tables telescope exactly to P, while discrepancies add by invariance
of the count under multiplication by bijections. Since P is even
for n>=4, use the exact sparse even correction of
[Q24](orbit-copies.md) just once. The total price is
poly(n,s) N/R, including this correction, below the public output
length with room for padding. Verify and pad as in Q41; allow
max(s+6,2^floor((1-lambda')n)) and the finite exceptions there.
A rejected table or absent path never changes the specified
function. None of the signal computations uses extra output wires.

**Limits.** With E=0 one can take any lambda<1. The error-free
case also permits arbitrary intervening permutations carrying k
independent translations to translations, without a Toffoli bound:
only the first part of Section 3 is then needed. The test applies
to a polynomial list of proposed signal tables, not an arbitrary
private prefix of the current circuit. An endpoint-only supply of
such tables at sufficiently many cuts of a general computation is
still missing. The proof does not transfer an approximate comparison
of private listings into a deterministic one.

## 5. Finite tests

[Script](check_approximate_charts.py) and [raw counts](approximate-charts-results.json).
On four bits, take h(x) to append zero or one quadratic product of
two bits, in two wire orders. Replace a single row by every one of
the 32 five-bit values in turn. Use E=1 and k=1,2 for these finite
identities, **not** the asymptotic parameter rule. The other chart
is exact after one Toffoli. Test duplicate repair, completion to
full cosets, independence of the selected translations after
projection, the color disagreement bound, ideal type and component
bounds and the increase from actual damaged components. For each k
there are 2,048 cases (including no-op replacements), of which 960
have duplicate rows. At k=1 the size bound is eight in a universe
of sixteen. Type counts increase in 376 and 452 cases respectively.
This tests the table construction and estimates, not the general
supply of charts or the entire gate compiler.
