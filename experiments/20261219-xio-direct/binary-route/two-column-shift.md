# A plaintext formula and a short terminal tag

20 December 2026. [Checkpoint](two-column-shift-checkpoint.md).
[Q89](../two-column-shift.md), [Q88](../encoded-batch.md),
[December B](../plan.md). N=2^n, rightmost first. **Keep, partial.**
The Q89 encoded comparison checks out. In the variant below all
formula data, including the outer labels, can be issued in
plaintext. Only one terminal linear expression still uses group
tags. Its private coordinates can all be short. There is also
a restricted exact correction in Section 5. Neither provides a
general bit reader.

Use the quantitative ordinary comparisons of Q89 at their stated
sizes only, with public parameters included. The projection in
Section 2 alone uses just ordinary DDH. No additional primitive,
joint assumption or operation converting an unknown group element
to a scalar is used.

## 1. Audit of Q89

I find no blocking error in its internal argument, with the
unencoded comparison used only as specified there.

* For inner AND the error is the left error times R(C_right)
  plus the true left bit times the right error. For outer AND
  the first term instead has a minus sign. The common middle
  secret cancels because G R(A_right)=A_right. Leaf rescaling
  must be of both fields for a public bit, not of the public
  matrix for a private bit. At a NOT the constant contributes
  an additional outer error, covered by the same m+1 factor.
  The resulting v really is common. The size estimate uses
  log(m+2)=O(log n), so D' log(m+1)=o(n) and the two error
  amplifications fit the stated 2^(2 n^2) bound.
* For the unencoded comparison, use a nonsink's outgoing
  bundle after every incoming label has been replaced. A
  shared source uses **one** concatenation over all roots.
  Destination terms, other rows and public rescaling can
  all be generated on the supplied matrices. At the final
  inner change the first coordinate of k is fixed to one,
  so the ordinary dimension is d-1. The error distribution
  is the stipulated width d also at dimension d-1, not a
  deduction from a smaller-width premise. Q89's right
  multiplication estimate uses independent uniform columns
  of bits at a common supplied matrix. For k+1 stacked rows
  the single-column collision bound costs at most
  sqrt(p^(k+1)/2^m0)/2 <= 2^(-2n^2)/2. For k rows the same
  upper bound applies. Telescope before averaging over the
  matrix. On the primitive error tail complement every
  projected error has magnitude <=m0 d n^2, so the box
  charge in E_k is sufficient. There is no need to evaluate
  a hidden primitive secret in any of these changes.
* During the tag change, only source-outgoing labels need
  powers of the supplied tags. The two single-scalar changes
  in each direction and the one DDH entry in each direction
  give 4 sigma+2 eta. In the programmed law, (W,alpha_a)
  is uniform even at b_a=0. When changing the spelling, use
  the **unencoded** target transcript to compute qhat and
  then encode the designated fields. This is postprocessing
  of the fresh-source test. The two box translations are
  on genuine endpoints only and cost at most
  J(1+L)e_max/H each. At intermediate labels use the same
  total arithmetic formula with the fixed common truth row.
  Other sources are generated with the **same** public
  matrices. This gives (89.2) with the stated rounding
  convention, including a telescope for independent calls.
* The outer evaluation multiplies error lifts by at most
  L and L^2 on the two added terms. Thus the bound in
  (89.1) holds on all honest tapes. The short record size
  does not assert either short generic group circuits or a
  decision rule on these noisy group outputs.

## 2. The proposed orientation

Let k>=2 and t uniform nonzero in F_p^k. Sample independent
uniform columns B_i and give [B_i], T_i=t^T B_i in plaintext
for T_i only. Changing one T_a to t^T B_a+1 costs at most
2 I eta+O(1/p) in the joint record. Equivalently one can
prescribe **any** T vector first, independently of t, and
compare uniform B columns on

    t^T B_i=T_i       versus       t^T B_i=T_i-1[i=a].

These are equivalent for uniform T since every nonzero
functional is onto with constant fiber size. The latter
form also works at fixed arbitrary T.

Indeed discard the event t_k=0, costing at most 1/p on
each side. Use free uniform first k-1 rows of B; its last
row is the prescribed target times 1/t_k minus a uniform
linear combination of those rows. The ratios t_j/t_k are
uniform independently of t_k. Use the first free row and
its common coefficient in the DDH row-product comparison of
[the previous note](group-tags.md) Section 2. Replacing the
I products by independent uniform elements removes the
offset, and undo on the other side. The reduction can
generate the public T and the other free rows directly.
It need not know the first free row as scalars.

If P is k by d and Q a d-row, one can issue source labels
in group form for sources B_i^T P+T_i Q. Both P v plaintext
and [Q v] are generated by the reduction from its own P,Q.
This proves the **tag change**, not by itself the spelling
change. For instance after programming, put W=P+t Q. Then
the other sources are B_i^T W and the selected one is
B_a^T W+Q. Replacing Q v by Q v+e in the proof also affects
P v=W v-t Q v. There is no smallness promise for t or B_i
in this full-field lemma. I use a short graph and an
exactly canceled full-field component next.

## 3. Plaintext labels, arbitrary public projection

Use Q89's p,d,ell,G,m,L,B,H and error bounds. Use row
vectors throughout this section; B_i below is unrelated
to the width-B box. Let T_i be any prescribed public field
scalars fixed before the tag experiment. Draw short t,b_i
as in Q89. Put

    c_i=T_i-t b_i,             B_i=(b_i,c_i)^T.

Thus (t,1) B_i=T_i exactly, without requiring T_i short.
The offset law changes c_a to c_a-1. Independently sample
three full uniform d-rows P0,P1,Q. Put R=P1+Q. Also take
independent uniform d-rows D_i and let

    alpha_i = D_i + b_i P0 + c_i P1 + T_i Q
            = D_i + b_i P0 + (c_i-T_i) P1 + T_i R.             (1)

Use these sources in Q89 Section 2. Issue the **entire
unencoded** formula transcript, so U_i(j) and v(j) are
evaluated by plaintext arithmetic. Issue [D_i],[b_i],[c_i]
and the columns

    C0=P0 v+F0,        C1=P1 v+F1,          [C2]=[Q v-F1],    (2)

the first two plaintext, with independent H-boxes per
address. T is public. Read the group value of

    U_i - D_i v - b_i C0 - c_i C1 - T_i C2.                    (3)

This uses only known powers on the supplied tags. In
particular C1+C2=R v, with cancellation before any size
estimate. On honest tapes (3) is

    Delta f(i,j) + e_i(j) - b_i F0(j) + t b_i F1(j).          (4)

There is **no term of size T_i F1**, even when c_i has a
large residue. This exactly cancels a whole smudge channel
of the oriented form, but not the last two terms of (4).

**Tag proof with plaintext labels.** In both tag laws
draw alpha_i first as independent full uniform rows.
Generate all labels numerically. Given only [b_i],[c_i],
form [D_i] by subtracting the other terms in (1) in the
group, with the sampled P0,P1,R. This is the exact honest
distribution under translation of D_i, jointly for all
rows. In particular no numerical source needs to be
computed from a supplied group element. The tag pair is
the Q89 pair under inversion and a known translation by
T_i on its second coordinate. The same 4 sigma+2 eta
therefore suffices, even with all the new fields.

**Spelling proof with plaintext labels.** Now return to
the generative variables in (1), with the offset at a.
Use

    W=P0-t P1,       R=P1+Q,       Z_i=D_i+b_i W+T_i R.

Conditional on the tag scalars the change of variables
to W,R,P1 is invertible and preserves independent uniformity.
The other sources are Z_i. At a the source is Z_a-P1, fresh
uniform independent of W,R and **all** D_i. Given the
fresh-source transcript compute

    uhat=Z_a v+Delta f(a,j)-U_a(j)=P1 v-e_a(j).

Use the replacements

    C0'=W v+t uhat+F0,      C1'=uhat+F1,
    [C2']=[R v-C1'].

The two translations are -t e_a and -e_a. There is no
third charge: in both laws the third column is exactly
the same postprocessing of the second and R v. Given the
neutral data and the supplied transcript, the reconstruction
uses no P1. This includes the honest tapes of the other
rows on the same public matrices, with each source Z_i.
As in Q89, the bound is used only at the two endpoints.
This proves the same (89.2) for the new whole message.

There is a shorter equivalent orientation. Drop T,Q,R,
take T=0, and keep just [b_i], [c_i]=[-t b_i], [D_i],
C0,C1 and the plaintext formula transcript. The formulas
above apply verbatim with T_i R=0. Equivalently one may
split the public projection off before issuance by using
the known tag [c_i-T_i] and absorbing T_i R into a row
offset. The important change from Q89 is the independent
spare tag, not the addition of a third column.

## 4. All terminal tag coordinates can be bounded

**Proved variant.** Replace D_i in (1) by D_i G^T where
D_i is now a row of m independent centered integers in
a box of width W0=2^(7 n^2). Issue [D_i] and use the
public column G^T v in (3). Issue [c_i-T_i] in place
of [c_i] if desired, converting by a public translation.
In particular T=0 needs only two supplied scalar columns
and this publicly computed vector. Every secret terminal
coefficient then has a signed lift of magnitude <=W0 on
honest tapes. The identity (4) is unchanged.

For the tag change write Pj=r_j G^T, j=0,1, by ordinary
binary expansion of **known** rows. Sample fresh W0-boxes
D_i^* and change the tag experiment to

    D_i = D_i^* - b_i r_0 - (c_i-T_i) r_1.                     (5)

For either offset the conditional box cost is at most

    e_D = I m (L+L^2+1)/W0.

Apply the change to every use of D_i. In (5) the source
is exactly D_i^* G^T + T_i R, known to the reduction.
Form (5) only in the group using the supplied tags. Thus
the tag-change bound is b_tag+2 e_D. Restore the independent
box law before the fresh-source comparison. At that step
the independent full uniform P1 still supplies the whole
fresh row, whatever the box coordinates. No leftover
estimate on the boxes or auxiliary-input version of
G-SEI is needed. The total additional ideal cost over
(89.2) is <=4 I e_D, negligible in N. Use Q89's bounded
draw convention throughout, charging all additional
field draws, including the ones in proof simulations.

**Price.** There are (I+J) 2^o(n) bits including all
plaintext formula data, with O(I poly(n)) group elements
and, for nonzero T, O(J) more. At an address the only
group work in the shortened form is one product of
poly(n) selected powers and [U_i(j)]. No evaluation of
an encoded Boolean formula is required. The plaintext
inner and outer evaluations fit depth o(n): the matrix
operations cost O(log^2(m+2)) depth per level and the
outer height is O((D+1) log^2(m+2)). Thus their combined
depth is O((D+1) log^4(m+2))=o(n). All selections first
use row or column scans. In a representation with shallow
iterated multiplication as in [group-tags](group-tags.md)
Section 3 one may precompute binary powers of each
printed group element and of the generator, then form
the encoded output bits at (I+J) 2^o(n) total five-state
cost. That structural depth condition is not inferred
from ordinary DDH. This is still only the **encoded**
output. No bit test for (4) follows from the lift bound.

## 5. Exact correction on public branch spaces

Here is a separate **restricted** consequence of the
plaintext form. It addresses errors of the formula itself.
There is no need to read a smudged group element in this
case. Use independent uniform sources and Q89 Section 2's
unencoded transcript. For each inner leaf occurrence g
let b_g(j) be the product of the true left-sibling bits
over the AND ancestors at which the path to g goes right.
The product is one if the set is empty. Require for each
private leaf a common public list of field-valued address
functions spanning b_g, for each allowed row and spelling.
The expansion coefficients need not be supplied. Allow
different lists at different occurrences. Require total
list length 2^o(n), and evaluation at bounded fan-in
depth o(n) above the allowed lookups. A concrete case
is when for each path the union of public variables
in those siblings has a publicly specified size o(n):
use point indicators of the assignments to that union.
No restriction on variables in right siblings is needed
for this statement. This is not a bound for unrestricted
formulas.

Build the following row-dependent address dictionary from
the **plaintext transcript** and these public lists.

1. Include the d coordinates of v. Include the multipliers
   of every individual outer leaf error in U. They are
   computed by pushing formal unit error vectors up the
   outer formula with the actual left bits of that formula
   and the public matrices. Those bits are computable from
   the transmitted inner ciphertext bits and the address.
   The proof does not give the true private inner inputs
   to this calculation. Public leaf rescalings, signs at
   NOTs and final position sums must all be included.
2. At an inner leaf its error is a row of length m. Going
   up a left edge of an AND multiplies this row by the
   public bit decomposition of the **evaluated right
   ciphertext**, computable on the transmitted data. Going
   up a right edge multiplies by the actual left bit.
   NOT negates. Consequently the coefficient of each
   initial scalar error at g in the final inner error is
   b_g times an evaluable address function: omit the right
   edge scalars in the propagation and include the final
   Delta selector. Take the products of that function
   with all the prescribed list members for g.

Every listed function is available from the record, not
from an opening of a primitive. By the two error recurrences
the known table

    Z_i(j)=U_i(j)-Delta f(i,j)

belongs to their span, including all outer and inner
errors. The width r is 2^o(n). Evaluating a multiplier
needs at most one extra pass of the corresponding formula
depth after the original computations; formal vectors
need not be expanded into monomials. The resulting depth
is still o(n).

**Issue only answer checks.** Let h(j) be the row of
dictionary values on the current row. Choose the first
independent columns on the full address set and then
first independent address rows of this column basis.
These choices use only the displayed functions, never
Z_i. Write h_0 for the selected columns, J0 for the
addresses and L0 for the resulting square minor. Print
the selected indices, L0^(-1), and the actual supplied
answer checks Z_i(J0). At a query evaluate

    U_i(j) - h_0(j) L0^(-1) Z_i(J0).

The dictionary rows have precisely the indicated interpolation
weights on the basis rows, hence the result is Delta f(i,j)
exactly in the field. Dimension zero uses an empty sum.
One can test equality to zero directly in plaintext. No
secret coefficients or representation of a primitive are
computed. All basis manipulations are on the public function
tables. Equivalently, print just the original transcript
and known answer checks and generate the public interpolation
tables as deterministic preprocessing.

**Comparison and pricing.** The extra fields are deterministic
postprocessing of the unencoded records and the **common**
truth table; use this same rule even on intermediate records
where span containment is not needed. Thus the fresh-source
comparison costs I b_shift plus rounding, without the
group steps. No check of the span of a secret vector is
used by the reduction. Use r-sized padding and full
rank-independent schedules. The indices, checks and inverse
minor cost I 2^o(n) bits. Selecting functions and carrying
out the two sums and products requires depth O(log r+log n)
above their evaluation: carry-save sums, parallel final
addition, and reduction by a fixed reciprocal and one
correction, with widths including all sum guard bits.
This yields (I+J) 2^o(n) whole-product letters on this
restricted class, with all-tape exactness. This is an
application of the plaintext transcript, not a way of
placing a general private b_g in a small public list.

**First open step.** For the unrestricted input either
issue the remaining correction in a form giving a useful
bit with the same whole-record comparison, or dispense
with the common inner branch-space condition by another
construction. The short coordinates of Section 4 do not
solve this. No general December B compiler is claimed.
