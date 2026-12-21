# Q147. Finding usable rows without being told which ones

21 December 2026. **Author algorithm and proof. No general
coverage claim.** [Contract](plan.md), [rare rows](rare-rows.md),
[minimum weighted interpolation](compact-parity.md), [Q32](fixed-subcubes.md).

This is a search inside the finite geometry of Q146. A fitted
program can have exponentially many coefficient bits. The algorithm
does not enumerate those strings. It returns **all** the fits
at a specified agreement threshold, including when there are
arbitrarily many outliers or an unknown correction at every row.
It returns a certified empty list if there are none. No independent
samples of the different output bits are assumed.

## 1. Search interface

For one Q146 frame of one bit take H rows of J bits each. Use a
field K of size 2^e with

    e = 2^ceil(log2(4h)),   H=2^h,   H^4 <= |K| < H^8.

Thus e divides J for all large n. Group consecutive e bits into
one field symbol in a fixed polynomial basis, so a row y_u is
in K^b with b=J/e. Use Q115 Section 1 to choose the field
deterministically. The field is large but polynomial in N.
**Do not** require a low-degree polynomial for each isolated
Boolean coordinate as a literal zero or one in K. Indeed a
nonconstant degree-D polynomial could take either of those
two values on at most 2D distinct inputs combined. Packing
occurs before interpolation.

Given distinct field points x_u and a list S_u of at most V
vectors in K^b per point, find all vector polynomials

    G=(G_0,...,G_(b-1)),      deg G_j <= D,

such that G(x_u) belongs to S_u on at least m distinct rows.
For the search take 1<=D<m<=H,

    m^2 > 2 D H V,          |K| > H V b + m.                    (147.1)

All lists are explicit. Polynomial time in the sizes N,|K|,H,V,b
suffices with deterministic arithmetic, including an independently
checkable exhaustion procedure. No minimum-distance or uniqueness
promise about the data is used. D=0 just requires counting the
distinct rows on which each constant occurs.

One application uses the genuine table y_u plus unknown
corrections in a common binary subspace of dimension a:

    S_u = { y_u + sum_j z_j c_j : z in {0,1}^a },    V=2^a.      (147.2)

Each c_j is a public J-bit vector; arbitrary bit patterns are
allowed. Coefficients z may be different on every row. The
subspace and x coordinates can themselves be selected from a
polynomial-size menu computed from the table. Price requirements
on the eventual abscissa calculation are in Section 3.

## 2. Deterministic all-solutions algorithm

For every z in K project each vector y to

    l_z(y)=sum_(j=0)^(b-1) z^j y_j.

For this z compute **all** scalar polynomials g of degree <=D
hitting the projected lists at m or more distinct points.
For each such g collect all rows with a *unique distinct*
vector in the original list projecting to g(x_u). If at least
D+1 such rows exist, interpolate a candidate vector polynomial
on the first D+1 in fixed order. Verify on all original lists,
discard failures and remove duplicate candidates. If fewer
rows exist skip this particular g,z.

For completeness fix any true solution G. At each row, for
each y in its list different from G(x_u), the equality of
the projections would force z to be a root of a nonzero
polynomial of degree at most b-1. Thus fewer than |K| choices
of z cause *any* of these collisions, by (147.1). At a
remaining z the scalar polynomial l_z(G) is found, the unique
rows above are exactly the matching rows, and interpolation
recovers G. The successful z may differ for different solutions;
it never has to be identified in advance. This is why taking
one literal field product of size |K|^b is unnecessary.

Here are full details of the scalar step, also fixing the
complexity of an empty-list verdict. Make a nonzero bivariate
polynomial W(X,Y) of minimum weighted degree w with weights
1,D, vanishing on every projected pair. Use linear elimination
from weight zero through m-1. A solution exists at or before
m-1: the count of monomials at the last weight is

    sum_(j>=0) max(0,m-D j) >= m^2/(2D) > H V.

Every g being sought gives W(X,g(X)) identically zero by its
degree and m distinct zeros. Then Y-g(X) divides W. It is not
a repeated factor: removing one of two such copies would still
vanish at every required pair and would strictly lower weighted
degree, as in Q117 Section 3. Therefore W_Y(X,g(X)) is not the
zero polynomial, even in characteristic two. Its degree is
<=w. At some one of the first w+1 field points t it is nonzero.
Enumerate these points and all values y in K. When W(t,y)=0
and W_Y(t,y) is nonzero, recover the unique power series root
through degree D around t. Explicitly at order j=1,...,D,
set the next coefficient to minus the current coefficient of
(X-t)^j in W(X,g_partial(X)), divided by W_Y(t,y). Higher
powers of the correction do not affect that coefficient.
Expand back into X and verify the actual m-row test. This
procedure finds every g by choosing y=g(t) at a good t.
It needs no factorization oracle. For w=0 there is no root.

All linear systems, powers, series lengths, field scans and
verification lists have polynomial size in the stated input
bounds. A verifier may replay elimination and the scalar and
vector loops. A witness that the search failed on a frame
is specific to these abscissae, lists, degree and threshold;
it is not a certificate that the frame lacks short programs.

## 3. Direct use with Q146, bypassing its line decoder

Take the Q146 conventions on the original words, lambda,
r,J,h,H,k,l,tau and the finite parameterizations. For example
choose

    m=ceil(tau H),    1<=V=2^a<=J,
    D=min(floor(H/J), floor(m^2/(4 H V))).

These choices meet (147.1) for large n and give growing D.
Use (147.2), with x_u the zero extension of u into the field
or any public injection computed by poly(n)-size formulas on
u. Use all requested orientations and output bits separately.
In each frame take the solution with most exact matching rows,
breaking ties by public order, or no rows on failure. Mark the
actual matches. Other verifiable ways to get good rows may be
combined by choosing the best reader on the frame.

On matches recover y_u by evaluation plus a stored correction
index z(u), choosing a fixed solution upon nonuniqueness. Store
also one match flag per row and set z=0 off the matches. This
advice takes H(a+1) bits. **No table of J-bit values per row**
is in the reader. A reader for the bit at (u,i) is as follows:

* Select the field-symbol number and coordinate within it
  by the corresponding bits of i. For a fixed symbol compute
  its polynomial at x_u as a sum of D+1 terms. A single
  term takes Boolean depth polylog(n): binary repeated
  squarings are fixed linear maps over the binary field,
  the selected powers multiply by a balanced tree, and field
  multiplication is a bilinear map on e=O(n) bits. The
  abscissa formulas can be read by Q130, or use ordinary
  balanced affine maps. The coefficient is a constant.
* XOR the terms by a common controlled double swap with
  one final conversion as in Q135. Gate by symbol and bit
  equality and XOR over the J scalar choices. This pays for
  J(D+1) term copies, not just for D terms. The tables of
  z_j(u) are used **after** this step. Add the correction
  bits z_j(u)c_j(i) by XOR; lookup cost poly(n)(H+J).
  Gate the result by the stored flag on u.

These instructions can equivalently give a Boolean formula
per term at cost 2^o(n), then use the same local triple rules
as Q146. Choose only affine x maps if not invoking Q130.
The context supplies u,i directly; there is no noninjective
use of an n-wire word. All temporary slot bits are ordinary
uninitialized bits. The exact flagged reader therefore costs

    (H+J(D+1)) 2^o(n) <= H 2^o(n).

In particular a weighted vote or a field-point interpolation
call does not occur inside its printed program.

Count the actual marked fraction over F,u. If it is at least
tau per bit then Q146 Sections 3-4 give the identical-word
comparison with the same price and conventions. The only
inputs of those sections are a deterministic frame-wise
flag on the row, not on its individual slot, and a reader
of the stated cost exact when flagged and zero otherwise.
One can also try smaller thresholds m, larger degrees up to
H/J, and unions with other compatible frame algorithms;
the measured marked fraction, not the threshold m alone,
is the final test.

## 4. Implication and remaining gap

This supplies a bounded constructive search, not just an
existence count for rows given a hidden fitting polynomial.
A small system built from the *table* can find a relation
even if all nonmatching rows are chosen arbitrarily and
even if no one scalar projection is known to separate the
labels. The search applies to all input words, but there is
no proof yet that their tables produce enough such matches.
In particular, small gate count does not force low **exact**
degree in a fixed field chart. Take a coordinate frame of
Q146 on the first k varying wires, with one constant zero wire
outside the frame as the requested output. Flip that wire
controlled on all k bits being one. There is a spare for
the polynomial borrowed-bit implementation of Q24. A packed
coordinate now has one nonzero entry and H-1 zeros, so exact
interpolation requires degree at least H-1. But the zero
polynomial wins almost every row, illustrating why the
agreement criterion is different. To advance this approach
one needs to exploit the short source in the
choice of chart, or to fit a more general family than these
curves. No premise about the success rate of this search
enters a security proof.

## 5. Check

Base 146675c plus the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_row_curves.py

[Script](check_row_curves.py), [raw counts](row-curves-results.json).
Over GF(64) compare projection and simple-root lifting with
independently enumerating every D+1 point sample and every
assignment of one list entry to each. In seven cases the solution
sets agreed exactly, of sizes 0,2,2,0,1,1,1. These included
empty lists, equality at the agreement threshold, and two
solutions with the same first coordinate. There were 1,011
reference interpolations and 448 scalar scans, with 26 singular
root skips and two insufficient unique-row sets. This tests
Sections 1-2, not the asymptotic packing or the existence of
adequate chart coverage for actual inputs.
