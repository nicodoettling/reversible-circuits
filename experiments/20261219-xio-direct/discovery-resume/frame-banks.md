# Two moving banks and a backward frame

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](frame-banks-checkpoint.md), [balanced read](balanced-frame.md),
[Q191](../word-frame.md), [Q193](../shared-read.md),
[Q186](../uniform-word.md), [switch schedule](color-flow.md).
**Unconditional deterministic search and bounds. Not a proof
that all short words are found.**

Use N=2^n, r=floor(beta n) for fixed 0<beta<=1/128,
d=floor(r/2^28), p=2^-d, H=2^(3r), L=2^(floor(n/2)-5r).
The desired balanced sign is f on n bits. Products act
rightmost first; write sequences in execution order below.
All physical permutations use positive distinct-wire NCT.
Use uniform real scalar products on addresses. Let P_w be
the isometry sending a color F to F composed with w inverse.
Write chi_u for the sign of a parity u. In a frame w the
coefficients and fourth energy are

    c_u(w) = <P_w f,chi_u>,     R(w)=sum_(u != 0) c_u(w)^4.

Precompute tables and allow arbitrary fixed intervening
words. The following are **coupled** changes to a whole
frame, not steps that have to increase R at each gate.

## 1. One or two switch banks

A bank acts on disjoint cells. On cell j it either does
nothing or performs a fixed permutation within that cell,
according to the sign s_j. It fixes everything outside.
Assume the simultaneous choice can be printed within a
specified worst-case budget, independently of the signs.
For example take any direction v and any q independent
linear forms vanishing on v. Allow a translation by v
on each of their 2^q settings separately. A common affine
change and positive multiple-control toggles cost
poly(n) (1+2^q) for q<=n-2, using the dirty-wire rule of
[Q24](../orbit-copies.md) Section 1. This includes all
quadratic moves of Q191 with those two controls and
arbitrarily many other changes. Can also use conjugates
of a whole bank by a publicly chosen long word, charging
both copies. All surrounding frames may be nonlinear.

On **every** fixed input color the transported color of a
bank is affine in the sign table, since each output address
has just two possible preimages. The same holds for pullback.
Use a leading dummy sign s_0 with intended value 1 for the
constant coefficient. For A, B two banks and U,V,W fixed
words consider

    U, A_s, V, B_t, W.                                         (1)

For each u the score is

    <P_V P_(A_s) P_U f, P_(B_t)^* P_W^* chi_u> = s^T C_u t.    (2)

In particular there is no requirement that the setting of
B encountered by a point be independent of A. The expression
compares the two colors at a **common cut**. In the homogeneous
version one can divide each entire sign table by its leading
sign at the end; this preserves absolute score. Absolute and
positive maxima over homogeneous signs are equal.

Let J be the total number of variables including dummies,
M the symmetric quadratic matrix with off-diagonal blocks
C_u/2 and its transpose, A0=sum |M_ij|. Use the relaxation

    v(M) = max trace(M X) over X positive semidefinite,
                              diagonal exactly one.             (3)

For precision eps=N^(-4) use the integer

    k=ceil(log2(128 (1+A0) (J+1)^3 / eps)).

Section 3 gives an actual word of absolute parity score at
least (v(M)-eps)/(16k). Here k=O(n): every entry in (2)
is bounded by one and the menus have polynomial size in N.
For a common bound k use the largest among the tried matrices.
When the program tests every parity and every template,
writing R* for the maximum energy among *all* choices in
those templates, it therefore attains

    absolute score >= (sqrt(R*)-eps)/(16k),                    (4)

by Q191 (191.1). Recompute R on all retained words too.
In particular R* >= (64 k p+eps)^2 is sufficient for score
4p, and sqrt(R*) >= 32 k sqrt(p)+eps suffices to attain
R>=16p^2 itself using just the fourth power of the found
coefficient. The latter is a stronger hypothesis. The
algorithm need not pay the fourth-power loss to use Q186.
Reserve O(n^2) at the end to print the chosen parity.

One can fix the *same* table on the two banks instead
when repeated occurrences are useful. Then set t=s in
(2), symmetrize C and try both signs of the objective.
Replace diagonal terms by their constant sum before
rounding. The constant obstructs a multiplicative bound
for one signed objective alone. For the absolute objective
there is no obstruction: the absolute constant is attained
or exceeded by conditioning uniform signs, and if the
zero-diagonal part has maximum absolute value D, rounding
it gives at least (D-eps)/(16k) **before** the constant.
Hence the larger of the two answers has absolute value
at least (D-eps)/(32k), and also at least the absolute
constant. This gives a factor 32k+1 with additive slack
eps against the true absolute optimum.

## 2. One bank against a whole suffix space

For a common moving prefix w(s)=(U,A_s,V), choose **any**
fixed subspace E spanned by available cheap suffix signs,
not necessarily Walsh characters or orthogonal. Write
P_(w(s)) f = D s with homogeneous dummy as above. Optimize

    B(s) = ||Pi_E D s||^2 = s^T M s,   M = D^* Pi_E D.           (5)

Here D^* includes uniform normalization, and Pi denotes
orthogonal projection. The entries of M have magnitude
<=1 by contraction. This time M is PSD, so Section 3 applies
including the diagonal. Return the best true score, using
the [balanced read](balanced-frame.md) for the winning
s and exact least squares on E. With the m there the
score bound is

    (1-2/m-1/sqrt(m)) (v(M)-eps)/(16k) - 2^(-2n).                (6)

Only **one** chosen w(s) is printed, regardless of the rank
of E. Its cost may be as large as L/2. For the other half,
the Walsh choice permits 2^(floor(n/2)-6r) frequencies.
For word signs require sum_i (length_i+1) <=
2^(floor(n/2)-6r), with the subexponential multiplier
as in that note. These bounds are eventual. With a fixed
w and no moving bank use (B1) directly without 16k.

A useful distinction: the projection can contain the signs
from **all settings of the other bank** in (1). For a single
parity take one all-off suffix and each single-cell deviation;
their span contains all settings by affinity. Price the basis,
not the number of settings. This can also incorporate several
parities and unrelated suffix menus. When the copies of W
are expensive, (2) permits charging just one, instead of
synthesizing the whole projection.

For a general layered suffix graph with polynomially many
vertices and arcs and a permitted terminal sign list, take
bases of genuine suffix signs backward by elimination.
At each vertex pull child bases through the respective arc
words and keep an independent subset. Inductively these span
*every* continuation in the graph including paths of arbitrary
depth within the length budget. Record the actual suffixes.
Choosing by increasing length minimizes total basis price:
at every length threshold this procedure attains the full
rank of the columns up to that threshold, by the same
induction. Try the full basis when affordable and prefixes
of it otherwise. This does not assume orthogonality or a
small rational inverse. There is no claim a basis fitting
the budget always spans the true continuation.

## 3. Finite quadratic optimization

Here is an elementary rounding proof to specify all algorithmic
requirements of (3). It applies to rational symmetric M of
polynomial bit size with A0 polynomial in N and M_ii>=0.
Only additive accuracy eps is needed.

First obtain a positive definite rational correlation matrix
X of value >=v(M)-eps/4. The following slow polynomial method
also works without a semidefinite solver. Write
eta=eps/(256(1+A0)). Scan thresholds from 0 to A0 spaced by
eps/32 (the identity gives nonnegative value). At a threshold
t keep a symmetric matrix Z with diagonal one and entries
in [-1,1]. Require

    trace(M Z) >= t-eta,          Z+eta I positive semidefinite.

On failure of the first test use M/(1+A0) as ascent vector.
On failure of the second, find rational x with negative
quadratic form and use xx^T/(x^T x). Such a vector follows by
symmetric elimination: use a negative diagonal, a zero
diagonal with nonzero off-diagonal by a two-coordinate
choice, or take the Schur complement at a positive diagonal
and lift a negative vector by completing the square. Minors
bound the bit lengths polynomially. Each vector has Frobenius
norm <=1 and scalar product >=a=eta/(1+A0) with X0-Z for
**any** exactly feasible X0 at threshold t. Add a times the
vector, reset diagonal and clamp entries, decreasing squared
distance to X0 by at least a^2. Rounding the symmetric entries
to a uniform mesh <=a^2/(100(J+1)^2) adds <a^2/2. Start at
identity. After ceil(10(J+1)^2/a^2) failures skip this
threshold: an exactly feasible one cannot have been skipped.
For a pass take (Z+2 eta I)/(1+2 eta). This has diagonal one,
least eigenvalue >=eta/(1+2 eta), and loses at most
eta+4 eta A0 from t. Take the best such matrix.

Factor X approximately as a row Gram of J rational vectors
v_i with norms <=1 and objective >=v(M)-eps/2. For example
use exact LDL^T with positive diagonal pivots and rational
lower approximations to their square roots within relative
eps/(100(1+A0)). The Gram loss is PSD with diagonal at most
twice that relative tolerance, so this suffices entrywise.
Minors and binary bisection give polynomial bit cost.

For independent uniform signs z_l put y_i=sum_l v_il z_l.
The expected quadratic value y^T M y is the Gram objective.
Also E y_i^(2k) <=(2k)^k: expand the even products and
overcount by the (2k-1)!! pairings, each contributing at
most one. Use the penalized objective

    y^T M y - (2+J A0) sum_i y_i^(2k)/(16k)^k.

The expected penalty is <=eps/4 by the choice of k. Fix
the signs z successively to maximize conditional expectation.
For each row, all powers through 2k of a partial sum have
their moments computed by the binomial recurrence for
adding an independent signed coefficient. Only polynomial
work and bits are needed by clearing the Gram factors'
denominators first. Since |y_i|<=sqrt(J), exceeding
sqrt(16k) on even one row makes the penalized value <=-2.
This cannot occur at the result since v(M)>=0.

Scale y by a rational upper approximation to sqrt(16k)
with relative error <=eps/(100(1+A0)), giving coordinates
in [-1,1]. Independent signs of these means have expected
quadratic value at least the scaled value: off-diagonal
terms agree and diagonal terms can only improve. Fix each
sign by conditional expectation again. The approximation
cost fits the remaining slack since v(M)<=A0. This proves
the claimed (v(M)-eps)/(16k), deterministically. All
polynomial degrees are fixed; no sampling exception or
approximate physical gates are used.

## 4. A backward algorithm on the unrestricted promise

The following feeds the full short-word promise into the
choice of suffix spaces **before pruning**. It allows a
different retained space at every position, with no price
for an unknown column's coefficients. It is not necessary
to find or guess the letters of a witness.

Use the whole alphabet G of literal positive NCT letters
and a blank. Use H steps and

    K=2^(floor(n/2)-10r),    K(H+1)<=2^(floor(n/2)-6r)

eventually. Vectors in the rest of the section are scaled by
1/sqrt(N) so they have ordinary Euclidean norm one. The
projectors are unchanged, and outer products rational.
Write b=chi_last. Form feasible color second moments

    X_0=ff^T,      X_H=bb^T,        trace X_i=1,
    sum_g X_(i,g)=X_(i-1),
    X_i=sum_g P_g X_(i,g) P_g^T,     X_(i,g) PSD.               (7)

Here X_(i,g) represents a second moment **before** step
i jointly weighted by use of g. One may require diagonals
equal to trace divided by N, and zero product with the
all-ones vector. Every actual true word has a lift: put
the current rank-one matrix entirely on the chosen letter.
These requirements are simultaneous over all H gates. The
computed matrices need not be moments of a genuine path.
They are internal to the compiler, never auxiliary inputs.

Start with V_H=span(b), storing the empty word. For i from
H down to 1:

1. Form the **whole expansion** C=sum_g P_g^T V_i (sum of
   spaces). It has a list of <=|G|K actual suffix signs:
   prepend g to each stored word. Price the parent by
   tr(X_(i-1) Pi_C).
2. Select V_(i-1) spanned by at most K of these columns.
   One deterministic rule starts empty. With current
   space V, reduce each candidate orthogonally against V
   and add a column maximizing

       z^T X_(i-1) z / (z^T z),     z=remaining component.

   Ignore zeros and stop on exhaustion. This is the exact
   one-column marginal gain, not the unprojected score.
   Also compare every individual whole child P_g^T V_i
   (each fits), and keep the best. Any further polynomial
   menus of affordable spaces in C may be compared, including
   swaps of selected columns. Store actual columns, not
   a recursive formula for their linear combinations.
3. Use Section 2 to test V_(i-1) at the input, with all
   available prefix banks/words fitting L/2 and also with
   the identity. Test the actual scores, even if the
   fitted second moment is small. A shortest choice in an
   initial prefix of O(n/log n) gates can be handled by
   enumeration. This is an extra exit, not the horizon H.

All matrices have polynomial sizes. In the exact calculation
put

    B_i = tr(X_i Pi_(V_i)),   D_i=tr(X_(i-1) Pi_C),
    R_i = D_i-B_i,            E_i=D_i-B_(i-1).

Here R_i denotes a rebate, not fourth energy. Both differences
are nonnegative: for the first,

    R_i = sum_g tr( X_(i,g) (Pi_C - P_g^T Pi_(V_i) P_g) ).     (8)

Each projector difference is PSD since the subspace is
contained. For the second difference use V_(i-1) subset C.
The first is precisely the extra visibility supplied by
**other** feasible letter choices on the same position.
Expansion is done before the budget cut so this is not
lost from the accounting. The second is the actual energy
discarded under the joint fit. In particular

    B_0 = 1 - sum_i (E_i-R_i),
    B_0 = product_i [(1-E_i/D_i)/(1-R_i/D_i)].                 (9)

The second identity uses positive B_i and D_i. For exact
matrices the whole-child comparison gives B_(i-1)>=B_i/|G|:
the sum of the child energies under X_(i-1) is at least
B_i by (7). Thus the denominators are legitimate, although
this crude floor is far too small. Equivalently a per-step
floor lambda_i on B_(i-1)/D_i suffices whenever

    sum_i log2((1-R_i/D_i)/lambda_i) <= d-3.                    (10)

Indeed B_0 is then >=8p, giving score >=4p by (B1) eventually.
The fixed terminal projection onto b really is one. More
than a small constant fraction of the root energy may be
lost. For example losses bounded by 1/10 relative to B_i
at 3d stages and no net loss elsewhere suffice. This does
not require exact preservation of all the intermediate
columns. At any earlier stop with B_i large, if the actual
prefix color belongs to an available bank one can also use
(6) on a true lift; membership must not be inferred for a
general pseudo-moment. At i=0 no such condition is needed.

**Finite arithmetic.** Approximate (7) to tolerance
delta=N^-30 per scalar equality and per lower eigenvalue.
Use symmetric variables with entries in [-1,1]. For any
violated linear constraint move toward the feasible side
by its normal divided by a common polynomial upper bound
on all normal norms. For a PSD failure use the negative
vector at shift delta as in Section 3, with Frobenius
normalization. A uniform lower bound on inner product
with the direction to any feasible point is delta divided
by that same upper bound. The squared-distance argument
of Section 3 with dimension the full number of coordinates
instead of J^2 gives rational polynomial-bit matrices in
polynomial time, since there is an exactly feasible point.
Keep X_0,X_H fixed by substitution. Use exact rational
projectors (minors as in balanced-frame) for subsequent
prices. With exact dyadic or rational calculated energies
the first identity (9) is algebraic; (8) incurs error
at most 2 N^2 delta by Frobenius Cauchy. Negative deviations
of R_i are at most 2 N^2 delta + |G| N delta, and of E_i
at most N delta. These bounds are negligible **relative
to p even summed over H**, not claimed negligible relative
to an exponentially tiny B_i. For (10) in this version use
the actual measured ratios only when all B_i,D_i are
positive; the product identity remains exact. Otherwise
use the additive test (9) and measured word scores.

### A constraint using the same fitted matrices

There is a useful diagnostic independent of the greedy
selection. For any polynomial list of public affordable
spaces at each cut (including all those just generated)
let A,B be adjacent choices, respectively before and after
the letter. Define

    T(A,B) = span((I-Pi_A) P_g^T B : g in G),
    charge_i(A,B) = tr(X_(i-1) Pi_(T(A,B))).

For **every** sequence ending in span(b) and beginning
in a tested space A0 one has

    sum_i charge_i >= 1 - ||Pi_(A0) f||^2                       (11)

up to the same summed errors as (8). Indeed A plus T is
an orthogonal sum containing the expansion of B. Apply
(8) to that enlarged parent, and telescope. A shortest
path finds the minimum charge, so one can choose whole
sequences after seeing the fit. Under the true rank-one
lift the summands are precisely squared projections of the
true intermediate sign onto the omitted directions. This
shows why simply arguing that all intermediate colors
are diffuse need not be consistent with endpoint one.
For example each charge is at most |G|K times the largest
eigenvalue of X_(i-1) on the omitted space in the exact
version. A uniform O(1/N) bound there along some sequence
would force almost complete projection at the root since
H |G| K/N=o(1). This is an implication for the **fitted
omitted spaces**, not a general bound on the spectra.

## 5. First gap

If the search is blank at threshold 4p then every attempted
two-bank template has R* below the bound following (4);
all the tested PSD projections fail (6) at the corresponding
threshold; and the full-word fit has paid net discarded
energy >1-8p in (9) eventually. Inequality (11) then holds
with right side >1-8p for any tested starting space and
the entire menu at every other cut, up to tolerance.
The search covers every promised input as a problem of
selection in (7), not as a guaranteed high-score output.
A sufficient missing result is a way of choosing the fit
and the retained affordable spaces with cumulative *net*
loss small enough for (9) or (10), or of exploiting large
charges to generate further actual interior frames. No
bound of this kind follows here from shortness alone.
In particular there can be H truncations and a bound
proportional to H is not sufficient. Comparison B via Q186
still needs mean absolute score >=2p in each orientation.
