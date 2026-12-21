# Q180. One-sided certificates for a common space

21 December 2026 on 146675c with the direct drafts.
[Q179](private-spans.md), [visit weights](discovery-resume/visit-module.md).
**Forward sufficient conditions.** No new input assumption.
No bound yet for the unrestricted compiler.

Use the Q179 public integer reading matrix Y, M addresses and
modulus q. On side i every private lift g has an explicit local
coefficient witness Y d_g = g mod q, and ||g||_infty <= H.
Allow different local lists. Let U=col_R(Y), w0=dim U and
V_i=span_R(U, list i), r_i=dim V_i. The signed initial error
e_i has size at most E and Y h_i = a+e_i mod q for a common a.
For the scalar take a=(q/2)f, q even, and keep the private
lift 2e_i with its known witness 2h_i, so H>=2E. This ensures
e_i in V_i for each i. All tests below are proof conditions;
none needs to be printed, known to the other side, or used
as an acceptance test in the actual algorithm.

## 1. Short address identities

A certificate on side i is any collection of integer rows z
with

    z V_i = 0,     H ||z||_1 < q,    rank(rows) = M-r_i.         (180.1)

Then V_j is contained in V_i, for *any* other list j on Y
as above. In fact zY=0 exactly. Thus z g_j = z Y d_(g_j)
mod q is zero mod q. Its absolute value is <q so it is zero
over the integers. The common real nullspace of the rows is
exactly V_i by rank. No identity over the rationals was inferred
just from an identity modulo q. The shortness is essential.

Consequently any of the following suffices for (179.2):

* both sides have (180.1);
* side i has (180.1) and r_j>=r_i;
* both contain 2e_i at their own position, both initial errors
  are outside U, each list is just its doubled error, and
  **one** side has (180.1). Here r_i=r_j=w0+1 automatically.

The first two use the stated convention on 2e_i as well.
If both initial errors are already in U one can always use
Q178 without enlarging the space. More generally one can
apply the shortness argument to *just* e_1-e_0 using 2E in
place of H and U in place of V_i, since the common a cancels.
No divisibility of either individual error by Y is then needed.

The criterion is uniform over changes to the other list on
the given public layout, not merely an identity checked on
one genuine pair. For example, it is enough to order the
addresses so that after r_i independent addresses, each new
row of [Y | list i] is an integer linear combination of
**preceding rows** divided by a positive integer d, with

    d + sum absolute values of numerators < q/H.                (180.2)

Indeed clear this single denominator for the relation at the
new row. These M-r_i relations have distinct last nonzero
positions, hence are independent. There is **no** charge for
the coefficients obtained by unwinding the entire recurrence.
The order and coefficients can depend on the active position.
With arbitrary pivots one can also just interpolate from them,
clearing denominators separately per row. These are forward
proofs using supplied expressions for the layout.

## 2. A volume alternative and its budget

Choose w0 independent columns of Y, then r_i-w0 independent
additional private columns on side i. Denote the resulting
matrix by A. For any one candidate lift g from another list,
the determinant of **every** (r_i+1)-row minor of [A | g]
is a multiple of

    q^(r_i+1-w0).                                               (180.3)

To prove this, subtract the exact integer combinations
Y d from the last r_i+1-w0 columns in the multilinear
expansion. More explicitly, substitute Y d + q c for
each such column. Every term using at least one Y d
vanishes because the first w0 columns span U. The remaining
term has the indicated factor, regardless of which rows
were chosen and whether Y has dependent columns.

Thus any strict upper bound on the absolute minors below
(180.3) proves V_j subset V_i. For example put s=r_i+1;
if s<=M, it suffices to have

    s^(s/2) H_Y^w0 H^(s-w0) < q^(s-w0),                         (180.4)

where H_Y bounds the public columns. This follows by the
Euclidean column bound on determinants (orthogonal projection
of successive columns cannot increase their lengths). If
s>M the inclusion is automatic. This estimate can be used
with the individual heights of the selected columns instead
of a common H. With r_i=r_j only one bound is needed. A
large public rank makes (180.4) expensive: the log price
of **all** w0 independent public columns is paid, including
the other track. An inequality solely about the heights of
the private lifts does not suffice.

For the bounded scalar programs of Q179 these are ways of
proving the middle comparison with no new release. For
example, charge in (179.10) the probability that neither
of two supplied one-sided proofs works with the dimension
test, and that no two-sided proof works. This upper bounds
p_space provided the stated ranks and certificates hold off
that event. The bit costs, exact evaluation for all tapes
and actual ordinary inputs are unchanged. In particular
there is no extra supposition about a distributional problem
hidden in (180.1). The unproved task is to design a layout
with the required bounds uniformly for equivalent sources.

## 3. What the tests do and do not give

For a sharp boundary of the address test, use q=4,
Y=(1,1)^tr, H=2, V_0=U and the other private list consisting
of (2,-2)^tr with witness 2. Take both h=0, a=e_i=0.
The row (1,-1) spans the annihilator of V_0 but its norm
times H is exactly 4. The dot product with the new lift
is 4 and the new space is strictly larger. In the reverse
direction V_1 is the whole plane, so (180.1) there even holds
strictly with an empty collection. This proves inclusion
but not equality without the missing dimension test.

For an example not covered by the crude volume estimate,
take the binary recurrence of Q179 Section 5 with ell>=4,
and repeat the first row at least once, or repeat any rows
with a fixed list of repetitions in addition. Use the same
two witnesses on the repeated matrix. On the original rows
there are 3 ell-2 public columns of full rank (the middle
rows determine all coefficients once z_1 is fixed) and
3 ell-1 rows. Adding either private lift of Q179 gives
independence on the original rows. Thus after repetitions
each side has precisely the relations generated by
subtracting a row from its duplicate. These are valid
(180.1) with H=6 since 12<2^ell. With w0=3 ell-2,
r_i=3 ell-1, s=3 ell, already s^(s/2)>2^(2 ell)
so (180.4) fails. This works with arbitrarily many
repeated rows; no application to a general hidden formula
follows from repetition.

For the converse use Y=(1,0,1)^tr with H_Y=H=1,
q=4 and empty lists. Now s=2 and (180.4) reads 2<4,
certifying that adding **any** permitted small columns
on that layout leaves U unchanged. The short relations
are also immediate: subtract rows one and three, and
use row two. Rank zero requires no special algorithm:
if Y is zero and H<q then every permitted lift is zero.

These examples check arithmetic of the proof only.
The full scalar still has to meet the Q179 width, literal
program, height and utility bounds for both actual and
dummy positions. In particular a certificate obtained by
writing M address selectors for the answer in Y is not a
short program.
