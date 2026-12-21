# Q206. Reusing exact equalities before amplifying a weak path test

21 December, 146675c with direct drafts. **Author algorithm and
failure certificate.** [Contract](plan.md), [two-class transfer](
discovery-resume/two-fiber.md), [description projection](
discovery-resume/description-projection.md), [filter](word-filter.md).
No assumption. This works at the original polynomial spelling bound.
It does not establish that the last search alternative is impossible.

Three changes to description projection matter together. Use a
centered score on opposite pairs, so a **large absolute score**
is useful under the actual panel law even if its uncentered score
has the wrong sign. Apply arbitrarily high **fixed** powers in
one update to allow arbitrarily small inverse-polynomial test
correlation. Before measuring this correlation, subtract any
combination of past equalities, reserving room for just one
further multiplication. The width cap applies to the generators,
**not to this corrected function or to its powers times a score**.

## 1. Data and what is enough to return

Use n wires, N=2^n, any fixed polynomial bound h>=1 for the
positive NOT/CNOT/Toffoli source (distinct wires, rightmost gate
first), and the opposite-pair version of two-fiber, Section 4.
Use alpha=1/256, nu=1/128, J=2^floor(63n/64) and
tau=2^(-ceil(15n/32)). All statements are eventual. A panel
has J disjoint unordered pairs of n-bit points. A promised
literal sign takes opposite values on each pair. The search
uses only the panel and public bounds.

Let G consist of those gates plus a blank. For each possible
designated wire run the search below on Omega=G^h in chronological
order, printing the nonblanks in the contract's convention. At
least one choice contains an exact path by the promise, padding
with blanks; changing the polarity has no effect. For a path w
let H_w(x) be (-1) to the power of that output bit. Define

    mu(w) = sum_{endpoints x} H_w(x)/(2J),
    S(w)  = mu(w)^2 - sum_{pairs x,y} H_w(x) H_w(y)/J.            (206.1)

This is **not** the uncentered opposite-pair score. It is the
negative of Q205's D. It is 1 on every path satisfying all
opposite-pair equations for that wire. It lies in [-1,1]:
if e is the fraction of unseparated pairs then the second term
with its minus sign is 1-2e, while |mu|<=e.

Seek an actual path with |S(w)|>=tau. For the application,
use the two-fiber construction with the modified acceptance
below. When the current weighted target bit has absolute mean
>=rho use the oriented constant as there, with sqrt(tau)/16
<rho<=sqrt(tau)/8 a power of two. Otherwise sample the two
classes without replacement and form opposite pairs exactly
as there. For each H of the above form write a_+,a_- for the
population class means. Except with probability negligible
in N, simultaneously for all the answers,

    |S - ((a_+-a_-)/2)^2| <= tau/2.                              (206.2)

Indeed the sample class means differ from their targets by
<=tau/16 and the pair product differs from their **empirical**
product by <=tau/16 except with probability exp(-Omega(J tau^2))
per sign. These are precisely the rounded-inclusion and random
permutation bounds in two-fiber, Section 2; swapping two partners
changes the mean product by at most 4/J. This gives error at most
5 tau/16 including the square of the mean. The sign class has
log count O(h log(n+2)+n), and J tau^2 has exponent 3/64.
Thus a hit has S>=tau on the simultaneous event and the true
weighted absolute correlation is >=sqrt(tau/2)-rho>=rho by
(F3). Verify and orient it on the **table**. A negative hit
on an exceptional panel need not be useful. In particular
this statement does not turn a large negative score on
an arbitrary panel into a satisfactory opposite-pair cut.

Success with inverse-polynomial-in-N probability at each reached
panel law suffices as before; the search is deterministic given
its fixed choices and the panel. Require the guarantee per
reached call, not on average over unrelated histories. Independent
amplification, clipping, the two orientations and the literal
threshold readers of two-fiber Section 3 apply: with L=h the
reader price is N^(15/32+o(1)) below N^(1/2-2 alpha). This
gives the exact same-wire conclusion of [Q185](sparse-routes.md)
at eventual common length 2^floor((1-1/5120000)n), including
its verification, finite conventions and padded-source fallback.
Equal tables give identical outputs with the same coins except
on negligible exhaustion in N, hence negligible gap for the
complete words given both spellings, including unequal lengths
and polynomially many fresh calls against nonuniform poly(N)
tests. This is a conditional implication, not a proof of coverage.

## 2. A space of functions known to vanish

Use the counting inner product on Omega. A test is a rational
matrix product on the same h letters. Specify a fixed integer
k>=1 and arbitrary polynomial-in-N caps on the number, width
and bit precision of **fresh** tests per round. Width may grow
as a power of N; it need not be a constant or relate to h.
A score word S has polynomial width since one can follow two
points simultaneously for a product of two signs. For an edge e
let r_e(w)=[H_w(x)=H_w(y)], also a two-point computation.

Start a list B of stored tests with 1. For a space spanned by
such a list define

    I_j(B) = span { b r_e S^i : b in B, e a pair, 0<=i<j }
              + span { b (1-S) S^i : b in B, 0<=i<j }.           (206.3)

It is harmless to use only the second summand or to append
further polynomially many known zero tests in the same pattern.
The explicit pair terms allow corrections not expressible using
the scalar score alone. They and 1-S all vanish on true paths.
For any dictionary B and 0<=j<=k,

    (1-S^k) span(B) is contained in I_k(B),
    S^k I_j(B) is contained in I_(j+k)(B).                       (206.4)

This uses a geometric sum, not an independence calculation.
Let P_V denote orthogonal projection onto V. At the start of
a round form

    I=I_(2k)(B),   U=I_k(B),   Y=1-P_I 1.

Then Y=1 on every exact path. In the successful wire choice

    1 <= ||Y||^2 = <1,Y> <= |Omega|.                             (206.5)

A different wire without a witness can stop if Y=0.

## 3. Correct a whole proposed space, then test once

Propose a polynomial list C of fresh compact tests, including
an empty list as an option. Let

    V = (Id-P_U) span(B union C),       a=P_V Y.

First check the entire space V for a nonzero b with

    ||S^k b||^2 >= tau^(2k) ||b||^2.                             (206.6)

This is a rational Gram test after removing dependencies.
A nonnegative direction of the difference of the two forms
suffices; use symmetric elimination on its negative, lifting
through positive pivots by completing the square. For any such b
choose a path letter by letter to preserve the current ratio
of sums of squares conditional on the prefix, discarding zero
denominators. The ratio is a weighted mean of those of the
children and the final one is S(w)^(2k). Return this **ordinary**
path. All sums use shared letters, not independent samples.

If the test fails, every nonzero vector in V violates (206.6).
Try the condition

    ||a|| >= 2 tau^k ||Y||.                                      (206.7)

If true add the whole list C to B. The energy ||Y||^2 decreases
by a factor at most 1-tau^(2k)/4, for large n. To see it,
write a=g-u with g in span(B union C), u=P_U g. Equation
(206.4) implies

    A=(1-S^k)a in I_(2k)(B union C).

This is why the subtraction uses U, **not the full I**, and
why it is not necessary to store a itself as a new generator.
Since <Y,a>=||a||^2 and ||S^k a||<tau^k ||a||,

    <Y,A> >= ||a||^2/2,       ||A|| <= 2 ||a||.

Adding A to the zero space lowers the squared distance from 1
by at least <Y,A>^2/||A||^2 >= ||a||^2/16. Indeed the actual
denominator for an orthogonal update is ||A-P_I A||^2, no
larger. The claimed decrease follows. One can also append
C directly if the **measured** energy ratio passes even when
(206.7) does not. No later correction can restore the old size.

Put b0=h ceil(log2 |G|). Give each wire
ceil(8(b0+1)/tau^(2k)) successful updates, stopping at an
unresolved round if neither move works. By (206.5) on any
promised wire the updates alone cannot reach this cap. In
particular, **for any fixed c>0**, taking k>32 c/15 makes
correlation N^(-c) in the corrected space sufficient eventually.
The generation exponent depends on k. This statement does not
allow k to grow with n.

## 4. Actual fresh proposals and a cumulative loss certificate

One can independently test (206.6) on *any* other polynomial
list of matrix products: for example Y itself and every
corrected old generator with every reserve j=0,...,2k, jointly.
In particular, writing Y_j=1-P_(I_j) 1, absence of such an
exit gives, on the true wire, for all 0<=j<=k,

    ||Y_(j+k)|| < tau^k ||Y_j||.                                (206.8)

Indeed Y_(j+k) is perpendicular to (1-S^k)Y_j and its inner
product with Y_j is its squared norm. Divide by the nonzero
norm after Cauchy-Schwarz. This is a useful diagnostic, not
an instruction to keep increasing k.

Here is a concrete deterministic proposal C. Fix any width
D>=1 polynomial in N and a block size

    l=max(1,floor(c0 n / ceil(log2 |G|)))

for any fixed positive integer c0. Group consecutive letters
into blocks of length <=l, trying all possible offsets and the
two reading directions as separate constructions. There are
only polynomially many block symbols. For one order, start
with Y on the full product. Compress from the first boundary
toward the last. At each step the old prefix coordinates form
an orthogonal basis (arbitrary positive squared norms allowed).
Extend them by all symbols of the next block. In particular
the candidate space on the new prefix has at most D |G|^l
dimensions. Regard the current function as a matrix M on
these prefix coordinates and the remaining suffix.

The following description of orthogonal column selection
uses the actual physical inner product, hence the prefix
coordinate norm weights if working in unnormalized bases.
Start at this boundary with no columns and residual R=M.
Until D columns have been selected or R=0, take an actual
suffix v with nonzero residual column r_v and

    ||R^T r_v||^2 / ||r_v||^2 >= ||R^T R||_F^2 / ||R||_F^2.     (206.9)

Here the transpose is in the physical coordinates. Average
with weights ||r_v||^2 to see existence. Fix v one symbol at
a time, comparing the ratio of sums restricted to that prefix,
requiring positive denominator. The numerator is a sum of
R(p,v) R(p,u) R(p',v) R(p',u) over the independent indices
p,p',u and restricted v. This is the four-copy calculation
of [description projection, Section 4](discovery-resume/description-projection.md).
Subtract the rank-one projection onto r_v. Keep the span
of the chosen columns as the new prefix space. The next
matrix is the **projection** of M, not the residual left by
the inner loop. No suffix of more than polynomial length
needs to be enumerated as a single symbol.

Write F_i for the retained squared norm after boundary i,
F_0=||Y||^2, and r_i=F_i/F_(i-1). The successive subspaces
of full functions are nested: the next prefix space lies in
the previous prefix space tensored with the new block. Thus
the final function H is the orthogonal projection of Y, with

    <Y,H> = ||H||^2 = ||Y||^2 product_i r_i.                    (206.10)

This differs from independently selecting each cut on the
original Y and adding the squared errors. Each step retains
positive energy on a nonzero Y. For example, with one column
selected (206.9) alone retains a fraction at least
||M^T M||_F^2/||M||_F^4, evaluated on that step's matrix.

### Finite precision without recursive growth

Make the preceding construction rational as follows. In the
**extended old prefix space** form the chosen physical columns
from the original Y projected on that space. They span the
same space as the orthogonalized choices. In coefficient
coordinates, a basis of at most D of those columns can be
rebased using independent pivot **rows**: replace a pivot
row if any row has a coordinate of absolute value >2. The
absolute minor then more than doubles. Compute by rational
solves. After rebasing the pivot rows form the identity and
all other entries have magnitude <=2. Round the nonpivot
entries symmetrically to multiples of 2^(-P); keep the
identity rows exact. Use **this rounded span** as the next
prefix space and compute r_i with this actual choice.
Threshold checks in (206.10) use the measured r_i. Earlier
prefix coordinates need not be orthogonal: use their
positive definite Gram matrix when projecting onto the
extension or recompute an orthogonal basis for the selection,
converting back to the original coordinates before rebasing.
If a measured retained norm is zero, assign product zero and
stop that proposal. Taking e.g.

    P=64 (h+1)^2 (n+1)^2 (1+ceil(log2(D+1)))

suffices for polynomial bit cost. There is no assumption
that all unrounded spectral estimates survive this rounding.

The retained prefix basis is represented by a sequence of
bounded dyadic matrices. At a given boundary, the original
Y and these fixed matrices determine all Gram entries,
columns and projections by direct products and elimination;
the projected result of the **previous solve** is not fed
back as a rational matrix core. Recompute the inner-loop
residuals by projection on all selected columns of the
starting matrix M, not successive rounded updates. The
minor bounds make the number of row exchanges polynomial.
The exact last-block coefficients for H may depend on Y
and need not have fixed precision. Instead add to C the
elementary tests comprising **one retained prefix coordinate
times one last-block indicator**, with arbitrary final
coefficient to be chosen by the span calculation. Thus H
belongs to the proposed span even if its own last coefficients
would violate the fixed input precision cap. A single block
uses just its indicators. The same rule works in reverse by
transposing the cores. Expansion to ordinary letters costs
at most a factor |G|^l in width.

Also allow the elementary unit-core substitutions on **every**
block of the retained prefix chain with every last-block
indicator. Include them simultaneously, so combinations of
one-site variations at different blocks can be chosen by the
quotient solve. Fix any finite polynomial number of additional
chains, for example the original chains with the first site
pinned to each coordinate. Use fresh fixed precision chains
only, not the growing list of past exact projections as
generators of new chains.

By (206.10), since Y is perpendicular to U, the normalized
correlation after subtracting P_U H is at least the square
root of the product in (206.10) (if positive). Thus a stopped
search on the true wire requires for **every** tested order

    product_i r_i < 4 tau^(2k),
    ||P_V Y||^2 < 4 tau^(2k) ||Y||^2.                           (206.11)

The second test is a single **joint** inequality for all
orders, variations, old tests and their allowed corrections.
For example a long interval with r_i>=1-1/h at every cut
loses only a constant factor (h>=2); a few much worse
boundaries with polynomially small retention can still fit.
No lower bound independent of k is assumed on these products:
the residual itself depends on the power and the preceding
choices.

### Total computation

The alphabet and time product are public. Sum an inner
product by pairing the two matrix products and summing each
shared letter locally. A power uses synchronous copies, at
most a fixed number depending on k. The total stored width
is **additive over batches** of fixed-cap tests. In particular
the corrections subtracted in Section 3 and the final Y
are temporary linear combinations, never stored as new
tests with another factor of width at each round. Clear
denominators per layer and form the Gram matrices anew
on the stored tests and fixed powers. Counting the letters,
bond indices and the factors in a term gives polynomial
bit lengths. Projections and the signed quadratic tests
have polynomial bit length by minor bounds. The products
with the selected coefficients for (206.6) are evaluated
only in that round. The number of rounds is polynomial
in N for fixed k and every fixed source polynomial h.
When h=1 the single block contains all words and (206.6)
already detects a true path.

**First gap.** Prove the condition (206.7), the score exit,
or the measured energy decrease at all necessary rounds
on enough two-class draws. Equation (206.11) is a test of
a particular adaptive search, not a proof of coverage. In
particular, increasing k to weaken the correlation threshold
changes Y, and keeping high-rank cores without a new cap
argument invalidates the polynomial bound.

## 5. Finite checks

[Reference](check_corrected_tests.py), [results](corrected-tests-results.json).
From 146675c with direct drafts, Python 3.14.4, standard library,
deterministic, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_corrected_tests.py

The path checks take four wires, two different seven-pair
panels, three slots over six gates including the internal blank,
and k=1,2. They enumerate 216 paths for each panel. On the 72
one-position events, subtracting the old zero space increased
squared correlation in 40 cases. The script checks the reserve
identity, the values at all exact paths, prefix ratio extraction
and nested unrounded cut projections at widths one and two.
Arithmetic checks are exact; the four displayed maxima in each
series are reported as floats.

The separate rare-answer case is a finite **score-law fixture**,
not the full gate alphabet. There is one exact sign plus 1,024
each at scores -1/4,0,1/4. Use 16 pairs, with respectively
10,8,6 unseparated, half of those ++, half --, and all other
pairs opposite. Include all cyclic shifts equally within each
class. The invariant part of the old null space is spanned by
1-S and S(1-S): averaging each pair violation over cyclic shifts
gives (1-S)/2. Projection of an invariant vector is invariant,
so computations reduce exactly to four coordinates scaled by
the square roots of class counts.

Here k=1, tau=3/8, B={1}, and the proposed g is the indicator
of score zero. Its own raw squared correlation 46080/99997
is below 4 tau^2=9/16. After removing the old one-level null
space it is 1152000/1699949, above the threshold. Neither
corrected old nor fresh test nor any linear combination of
them passes (206.6), by the two-by-two positive definite
calculation. Adding just (1-S)g drops energy from 1385/361
to 1, preserving the exact path. This tests the update
branch with a particular candidate, not an assertion that
no other candidate or immediate exit could work. These are
finite identities, not a coverage or implementation-time test.
