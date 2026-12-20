# A fixed bank for an entire one-bit path

20 December 2026. [Checkpoint](factors-checkpoint.md).
[December B](../plan.md), N=2^n, rightmost first. **Partial.**
The carry table in the checkpoint can be dispensed with. The
bank below depends on neither the changing slot, the cursor,
the intermediate tuple nor which of the two openings is being
used. Each step changes just **one raw bit**. The steps really
compose as comparisons of complete publications if the same
issuer handles all steps. Section 3 implements that comparison
exactly for a large fixed family of steps, at arbitrary constant
local degree and without expanding the key lift. Section 5 gives
the remaining limitation. No new premise is proposed.

## 1. Do not carry the difference

Use the sizes of [selector](selector.md) Sections 3-4:

    r=2^floor(b/32),  w=2^floor(b/64),  l=4w,  log M=b+o(n).

F_m(v) is Q76's bit on a tuple of l bits. It has a fixed
public list J_m of <=D positions and a public truth function
of those bits, with D constant. The same proof works with any
batch-independent such lists, repeated positions and arbitrarily
large constant D. No regularity of the occurrence counts is needed.
Take S_1,...,S_r as the true tuples and Y_im=F_m(S_i).

At the two openings in (14) the algorithm can compute the
entire true matrix Y on *its own side*: use (13), including
the flag times U. Keep just a few linear checks of Y as the
new bank. The calculation of checks is at issuance. It does
not require the other key and need not be printed. Retain the
tuple array V from that opening, dropping the flag. On the first
side V=S. On the second side V differs from S only at t, where
it has d. All public data of (14) may still be given to the test.

For j=0,...,l let V^j be S with the first j bits at t replaced
by the corresponding bits of d. For *every* m and j,

    F_m(V_i^j)=Y_im except possibly at i=t.                    (1)

In fact any interpolation of the one tuple has this property.
This is why a running M-bit correction is unnecessary. Use
the following bank (the larger version is useful below).
Embed slot numbers as distinct field elements a_i of GF(2^s),
s=log2 r. With a fixed nonnegative integer u<r, publish

    B_p(m) = sum_i a_i^p Y_im,          0 <= p <= u+2,          (2)

with zeroth powers one, including for zero. Each coordinate
is one shared binary table. For (1) alone one can use u=0
and just p=0,1. Indeed, writing z_i=F_m(V_i), let

    R_p = B_p(m) + sum_j a_j^p z_j.

Output z_i plus the bit [R_0=1 and R_1=a_i]. This is correct
everywhere, with no test of validity on the printed data.
It is a two-check identity for **known Boolean answer columns**.
No field labels or masks from the ordinary premises are involved.
For a finite singleton batch use B_0 alone.

## 2. One average comparison suffices

Here is the remaining obligation if one uses this path. A single
fixed-format algorithm Q takes only (B,V) and public parameters.
It need not read U, any previous ciphertext data, either key,
t, d as a separate field, or the cursor. It need only give gain
>=1/2 on V=S as in Q76. In a single comparison draw the (14)
data, and independently choose j uniformly from 1 through l.
Compare the **entire** Q(B,V^(j-1)) and Q(B,V^j), given all the
(14) auxiliary data and j. Denote the gap by beta. This is a
sufficient construction task, not a consequence of (1). If
desired one may condition the comparison on the chosen bits
being unequal and pay half the resulting gap: on equality the
two inputs are identical.

**Proof of handoff.** The test in (14) need not receive any
intermediate data. At one edge reconstruct both adjacent arrays
from the supplied tuples and take B from Y. Use the same test
ignoring j, with the supplied program and all common context.
The signed acceptance difference averaged over j is exactly
1/l times the endpoint difference by telescoping. Thus the loss
is <=l beta, with no maximum over a hidden choice of state.
The bank, all programs and row controls are included jointly.
By [selector](selector.md) (15) the charge is at most
eta_R+2 e0+l beta. In fact for Q76 directly, Real computes
(B,S); Sim computes B from the supplied target Y_t and the other
keys, and uses an independent d at the target. Their comparison
cost is just l beta by the same path. There is no need to run
the ordinary hybrids in that implementation. The simulator is
defined on arbitrary Y_t. All polynomial multipliers here use
the enlarged nonuniform poly(N) size convention.

## 3. Actual erasures for nonlinear gates

**Proved, unconditional.** Prescribe a public set E_j of slots
for each tuple bit j. These sets need not be equal, disjoint or
chosen by the issuer. Use any fixed efficiently enumerable
schedule, independent of the batch and of the source. It suffices
that

    E(m) = union_(j in J_m) E_j,        |E(m)| <= u             (3)

for every m. Take u up to floor(sqrt(r)), for example.
The same Q has perfect readings on every path state and identical
whole publications for **every** edge with t in E_j. This also
holds for changes of any number of erased variables together,
at the same B. It is not necessary to reveal which were changed.

Print only (2) and the raw tuple array with the prescribed
locations set to zero. The data are compiled by fixed deterministic
rules. Compute z_j on these zeroed tuples. At m the discrepancy
bits b_j=Y_jm+z_j are supported in E(m) plus at most one other
slot by (1). The next formula handles both the prescribed
erasures and this *unannounced* exception, simultaneously.

For output slot i take

    L_i(X) = product_(j in E(m), j!=i) (X+a_j)/(a_i+a_j)
           = sum_(v=0..u) lambda_iv(m) X^v.

These are public global address functions, precomputed by
ordinary field arithmetic. L_i(a_i)=1, and all other prescribed
points give zero. Calculate

    T_h = sum_(v=0..u) lambda_iv(m) R_(v+h),      h=0,1,2.

Consequently either T_h=a_i^h b_i for all three h, or

    T_h = a_i^h b_i + c^h x

for one c!=a_i and one field value x. This includes the case
of the unannounced exception being i itself, by taking x=0.
There is no need to select c. Set

    P = T_1 + a_i T_0,               Q2 = T_2 + a_i^2 T_0.

If Q2=0 then x=0 and use T_0 as b_i. Otherwise
P^2=Q2 x, so b_i=1 precisely if

    (T_0+1) Q2 = P^2.

Use the bit test T_0=1 in the first case, and the displayed
test in the second, giving a total Boolean circuit on all inputs.
Return z_i+b_i. This proves correctness even if t was outside
every E_j, including at the first and last states. With no
discrepancies all T_h vanish. With E(m) empty L_i=1.

**Full comparison.** Every erased edge retains precisely the
same zeroed tuple array and the same B. This is equality of
the actual compiled words, not only of their products. No
simulator must reproduce a data-dependent choice of E. There
is no special syntax for the changed row. The same proof works
if the two visible arrays agree after erasure but arise from
different intermediate states and different values of t. It
only uses equality of B for comparison; (1) is for accuracy.

For example assign a different interval of floor(sqrt(r)/D)
slots cyclically to each bit, for large r. Then (3) holds even
when the chosen interval changes at every gate input. More
generally arbitrarily many coordinates can have the same
floor(sqrt(r)) erased slots, and gates using disjoint groups
of variables can use unrelated full-size erasure sets. The
budget depends on the union *at the actual address*, not on
the total number of distinct erased slots.

## 4. Counts for the fixed bank

Use the whole-product convention of [shares Section 6](shares.md).
A parity of complete bit actions costs a constant times their
total length by the double-transposition rule; a constant number
of nested parity layers costs a constant factor. The field
degree s=O(n) allows linear operations in poly(n) copies and
one product by binary partial products and parity, also poly(n).
Equality of s-bit words is a depth-O(log n) operation above
the bits, hence poly(n) copies. No long chain of field products
or inversions is done by the reader. A public field presentation
can be selected by enumeration as in [the previous line
construction](report.md) Section 1.

For z_j scan l private row constants against the D lists of
global address tests, then evaluate the fixed local truth table.
The response for output i may use all r rows this way, as
global options: the values are row choices of the two constant
controls, never batch-specific functions of m. Form R_p by
parity over those r readings with constant multipliers, plus
the bits of B_p. In the sums for T_h multiply by lambda_iv
**after** selecting it. For each v and coordinate, offer the
r global functions indexed by i; they are independent of all
keys, and all r are charged. Use the fixed products and tests
above. Counting copies for all three h gives

    batch options  <= poly_D(n) (u+3),
    global options <= poly_D(n) (u+3) r l.

This includes both branches and all row constants, not just
the number of encoded bits. In particular with u<=sqrt(r)
the two exponents in b are at most 1/64 and 1/16, respectively,
up to o(1). The latter uses 1/64+1/32+1/64=1/16. Thus one may
use Q76's alpha=1/64, lambda=1/32, omega=1/8 with subpower
slack. Even r simultaneous scans of nonlinear inputs are
affordable. The final product is identity on zero or the
specified five-cycle on one on all five states. Uniform padding,
all compiler tables and all ordinary control specializations
have bounded poly(N) cost.

## 5. Stronger variant: common factors, not named erasures

**Proved restricted implementation of the complete switch.**
Use a different bank built directly at issuance from the known
Y and V, not just (2). Both are available at either opening
of (14). No previous row keys or coordinates of a second
opening are needed. This version can also be used on the path
in Section 2, letting its Q take Y rather than B and charging
for everything printed. All data are binary in this section.

For each tuple position j fix a public r by d_j full-column-rank
matrix L_j, and a public linear left inverse K_j. The d_j may
be zero. Suppose

    max_m product_(j in J_m distinct) (1+d_j) <= P.            (3a)

For this product remove repeated occurrences first. There is
an exact issuer of price

    batch options <= poly_D(n) (1+P),
    global options <= poly_D(n) (1+P) r l.                     (4)

It compares identically whenever Y is fixed, both V arrays
satisfy (1) for the **same** exceptional slot t (possibly
no exception on one or both sides), and every changed column
V[:,j] changes by an arbitrary element of im L_j. It does
not require coordinate support within a predetermined row set.
In particular one factor can flip the corresponding bit at
every slot simultaneously when such a move respects (1).

**More generally** one can allow dense variations for which
the known residual Y[:,m]+F_m(V) already belongs to the public
span G_m below, on both sides. In that case (1) is unnecessary.
For example any two full tuples encoding the same answers by
the local calculations without exception satisfy the residual
condition. The same proof allows either case separately per m.

**Construction.** For column j compute

    W[:,j]=(I+L_j K_j) V[:,j].

The whole W agrees between the two representations. For
address m and row i expand f_m on the necessary entries

    W_ij + sum_(c=1..d_j) L_j[i,c] X_jc

as a polynomial in the indicated X's. Multilinearize the
truth function in the **distinct inputs** first. Then each
monomial contains at most one variable from any j, so there
are <=P terms including the constant. Write z_m for the
constant column F_m(W); G_m for the matrix of nonconstant
coefficient columns in fixed padded order. In particular

    F_m(V)+z_m belongs to im G_m.                              (5)

This follows by substitution of the known K_j V[:,j].
The subspace in (5) depends on W and the public schedule only.
It is not the span of all degree-D monomials in the original
joint key.

Choose first independent columns of G_m and first independent
rows of this column basis, in public order. For any supplied
vector b, project by reading b on these pivot rows and multiplying
by the inverse pivot minor to get coefficients on the selected
columns, zero elsewhere. Denote the map to padded coefficients
by H_m. Then G_m H_m acts as the identity on im G_m. Empty
bases give the zero map. This is a linear encoding of **known
answer data**; neither private seed nor a factor assignment
is sought from output values.

For each m let b=Y[:,m]+z_m. If b=G_m H_m b, set D_m=0.
Otherwise take D_m=Y[:,m]+F_m(V), which by (1) is a supplied
single-position difference or zero. Print W and, as batch
tables, the P coefficients

    H_m (b + D_m)

and one enable plus a slot index for D_m (zero data if disabled).
One can use a fixed default if an input outside the promised
cases has a nonsingleton difference and fails the span test.
At i apply the printed coefficients to the entries of G_m
and add the constant bit and D_m[i]. This gives Y since
b+D_m is in the image by the test or by (5).

**Whole law.** Every choice before D_m is identical, including
the decision to use the exceptional branch. In that branch
the difference cannot be zero by (5); therefore on *both*
sides it is precisely the unit column at t. In the more general
span case this branch is never taken. Thus all printed fields
and the complete compiled words are identical. In particular
there is no separate trace of the pivot choices, test, actual
K_j V[:,j] or alternate columns. For an original (14) pair
it suffices that each input position that changes at t admit
that coordinate direction. Then even if the designated slot
changes its output, its entire discrepancy is absorbed by
the common image test. The argument does not require the
issuer to know the index of a not-yet-made move.

**Reader cost.** For a coefficient position use the public
incidence list at m and its public mixed-radix monomial
index (padded out to P). For each factor the entry is a
row constant, an entry of W selected by an l-term scan, or
a precomputed bit of L_j at the prescribed position. The
latter is a fixed address function for each candidate i,
with r choices charged even when the matrices are dense.
Expanding the local truth function has constant overhead:
for each ANF term include the prescribed nonconstant entries,
use W on its other factors and reject incompatible indices.
No coefficient requires an additional loop over all P
monomials. Apply one batch bit per term by AND, then use
parity. The singleton correction takes poly(n) copies, giving
(4). Computing H_m and the tables is polynomial in N. For
example d_j<=floor(r^(1/(2D)))-1 throughout gives P<=sqrt(r),
even with unrelated dense matrices in all positions. This
uses the same Q76 prices as Section 4.

## 6. Verdict

The fixed checks really do remove the moving carry and give
one-bit paths for **arbitrary** local degrees. Sections 3-5
give equality of whole words without the full lift on the
indicated sets of moves. The dense-factor statement is an
alternative encoding of the committed answers; it does not
permit using the entire Y as an online table.

**First open step.** A single Q giving the average comparison
of Section 2, also for the other t,j. One cannot choose E_j
after receiving the test's t. At a fixed j, erasing e slots
covers fraction e/r, and a d_j-dimensional column space contains
at most d_j independent coordinate directions. These counts
describe only the coverage guarantees proved here. Nor does
changing the active window between two adjacent proofs preserve
the actual word: W and the choice of coefficients need a
comparison even when the underlying intermediate tuple is
unchanged. No such general transition, and hence no unrestricted
issuer, is claimed.
