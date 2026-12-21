# Q239 audit and single-row checkpoint

Role 2 on 146675c with direct drafts.
[Q239](../one-multiplexer.md), [shears](../discovery-resume/terminal-shears.md),
[Q238 audit](q238-audit.md), [plan](../plan.md).
**Keep both conditional transfers. No blocking error found.**
Neither task is a new security premise. This keeps the original B
contract and Q238 signed and physical budgets, not a comparison
of a single evaluated address.

## 1. The target at one vertex

Here a=M/W, d=3a and l=T^2. The input of (239.1) consists
of the common J, the complete answers and the triples in their
specified order. The true triple at the deletion remains in
the comparison test but is replaced by three zeros in the
algorithm. Real does not receive a designation; Delete may.
The parity noise is in the test, not an extra printer input.
Retain arbitrary-answer totality.

Let P,Q,H0 be the three a by l independent original coefficient
blocks for the chosen group, with H0 including the affine and
two port parts. Use distinct letters L,R,S,T0 for the four
shears. For the embedded coefficients in component order the
three block rows after shear are

    Z=[L P | R Q | H0],
    X=[P | 0 | 0]+S Z,     Y=[0 | Q | 0]+T0 Z.

These are uniform under the exact good-submeasure construction,
not by assuming the shear is uniform invertible. Conditional
on P,Q full column rank, Z is iid; at full column rank Z,
X and Y are iid independently of it. The original matrix
F=[A|B|D] is iid and independent, so J=F O^(-1) is iid
independently of the shears and all coefficients. The bound
on the discarded mass is

    r0=2*2^(l-a)+2^(3l-a).

For clarity in the proof order: given the iid triples in
product coordinates, assemble all three block rows. Sample
P,Q freshly and abort to a fixed test result on either rank
failure or rank failure of the *entire* Z. Use H0=Z_last.
Sample L,R on the two prescribed fibers with P,Q as domains;
then S,T0 on the fibers with domain Z. For D0 full column
rank the map B -> B+(C+B D0) D0_left from a fair B is
affine onto the required fiber and fixes its elements.
This proves the exact restricted law. Set F=J O, not
J O^(-1). Draw all other groups on this F with the **same**
O and fresh original triples. Use both actual edge blocks
of F and H0 in the vertex comparison context. Do not demand
rank 3I at any point. The actual four shear draws do not
depend on the presence of the target record, and zero maps
to zero.

Apply s=x0, p=z0, q=z0+y0 to each transformed triple.
The map is invertible, fixes the zero marker and gives
p(x)+s(x)(p(x)+q(x))=z0(x)+x0(x)y0(x) at each row x.
For a balanced nonlinear three-bit function the top
coefficient is the parity of all eight values, zero. Its
nonzero polar alternating form has rank two. In the basis
of a pairing and a radical vector the restricted two-bit
part has odd weight; balance forces the radical linear
coefficient to be one. Absorb the remaining linear terms
in that variable. If there is a constant one, complement
the **answers** as well as the final read. In particular
there is no affine offset applied to the zero triple.

The two actual noises are not privately available to
Delete. In the proof their parity is given, with rate
tau=2 delta (1-delta). At parity one the two assignments
are equiprobable. At zero their weights are proportional
to delta^2 and (1-delta)^2. Conditional completion costs
<=l M 2^(-n^2) per endpoint at the stated precision.
Retain the same raw assignments for both aliases at a
stopped completion. This argument precedes the terminal
cap coupling of Q238; do not use iid bit conditionals
on a capped error law.

Conservatively add 2 r0+2 l M 2^(-n^2) to the Boolean
gap and r0+l M 2^(-n^2) to the honest overflow bound.
Even this leaves the slack from 1/(128 C) to 1/(64 C).
The actual controls are the common J, not a separate
matrix for each physical group. The positive-height
conditioning and charge are as in Q238, including the
regeneration of later public sharings on actual matrices.

## 2. Balanced pairs with one supplied list

In this **other** call the inputs are J,U,X,E for one list
and its actual *aggregate* error. No side bit, no z, no
second list. This time E is a permitted input. The test
contains all tapes. Any common group data must be functions
of J,U and explicitly shared independent coins. In
particular, outputs of either one-sided algorithm that use
the supplied list are row-specific in the price. Use
fresh private coins per row.

Order the first l-1 extras followed by actual i as list 0;
the remaining l-1 actual slots and the last extra as list 1.
For every available packet its aggregate summand is computed
by forward verification of its own record against its given
answer. No computation of this kind is made on the missing
packet. The other actual rows keep their first lists (first
l-1 extras and themselves). U0 is the sum of those extras'
answers; U is the sum of **all** 2l answers with the given
Y_i, arbitrary in simulation. Thus no other call requires
the missing triple. Real does this without knowing i.

Let W_j be the XOR of linear seeds in list j. On genuine
trials exactly

    Y_i+U0=R_0+J W_0,     Y_i+U0+U=R_1+J W_1.

The map c_H in Q239 is a fixed binary linear section on
the chosen row coordinates and P_H=I+H c_H kills all of
col(H), also at deficient rank and at H=0. Both list
targets thus coincide. The external record must be
**c_H(Y_i+U0)** independent of which list the printer
receives; a pivot record for the chosen list in that
location would not be justified by equality of projections.
Its contribution H c_H(Y_i+U0)+U0 restores Y_i with
exactly the printer's error set. This statement needs the
genuine trial, but the missing invocation is total even if
the supplied Y_i is inconsistent.

The two lists are iid conditional on J before forming U.
For each address, with h>=1 remaining signs and required
binary parity t, independence gives
P_h(t)=(1+(-1)^t(1-2 tau)^h)/2 and the conditional
probability of one in the next place is
tau P_(h-1)(1-t)/P_h(t). At h=1 the bit is forced.
The denominator is positive eventually. All powers have
O(l n) bits as rationals before the last division. With
n^2 fractional bits and the forced final bit the full
completion costs <=2 l M 2^(-n^2) in TV per endpoint.
Generate the 2l linear vectors with prescribed total z
by assigning all but one uniformly and completing the
last by XOR. This preserves all correlations with U
while giving the original raw packets for both lists,
the actual U0, other row answers and all companion input
records. Insert just the supplied single publication at i;
regenerate all others with original first lists and fresh
private coins on the shared fields. No sampling conditional
on a fixed U and no repeated comparison for the l rows.

Thus adding 4 l M 2^(-n^2) to the Boolean gap and
2 l M 2^(-n^2) to the overflow bound suffices, within the
slack from 1/(256 C) to 1/(128 C). The restoration is
d+1 coefficient entries, d common dictionary columns and
constant many U and U0 uses. It is not a fresh dense
control per row. The proposed clear utility bound is valid:
using the exact supplied pivot and dropping E only in
the direct evaluation costs E, not P_H(E), and the honest
overflow probability is <=T p_*<=2 T l delta=o(1).
The error may not just be dropped from the pivot.

**First gap:** an actual single-row comparison with both
witnesses retained by the test. Conditional on the public
trial the changing list is a whole quadratic form, not an
independent set of interchangeable summands. In particular
a rotation preserving just the polar form of the supplied
list must account for its diagonal linear term and cannot
be presumed to mix the two factor spans.
