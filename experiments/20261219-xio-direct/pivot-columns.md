# Q136. Issuing the columns from a basis of addresses

20 December 2026, resumed fork at 146675c. **Author construction
and conditional security reduction. Not a completed publisher
proof.** [Contract](plan.md), [four streams](
constructive-resume/four-stream.md), [plaintext publisher](
constructive-resume/plaintext-publisher.md), hereafter PP. This
changes the actual publication, not just its proof. It makes both
columns, including the integer lifts, computable from a selected
base transcript and at most one exact error per source coordinate.
No other errors, carries, source masks or internal secrets are
needed for that postprocessing. It does **not** justify attaching
these errors to an ordinary LWE comparison.

## 1. Data and statement

Use the positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost gate first), N=2^n, any fixed polynomial source bound
and complete comparison B of the contract. This is a leaf for
that task; the handoff, negligible gap given both spellings and
poly(N) fresh calls, and all-tapes exactness of a final word
are separate. Use PP Sections 1-2, including its **two** matched
payload laws, lookup layout and independent black-box inputs.
No changed assumption on their distributions. We use column
vectors for source entries even though the row index is i.

In particular Q=2^ell, ell=n^4, D=Q^3, T=D Q, B=2^(n^2),
Bf=Q^2. The public integer matrix Lambda has M rows (addresses)
and s columns (source coordinates), with row 1-norm <=H1.
Here s<=M^(1/2) 2^o(n), H1=2^o(n), M=N^O(1). The contribution
of a vector of source entries v in place of (1) at address m is
exactly Lambda_m v. All non-source contributions together in
base units are denoted by w_i(m). With b_i the source destination
terms this gives

    Lambda b_i + w_i = Delta f_i + e_i mod Q,                  (136.1)

where Delta=Q/2, f_i the M-bit answer and |e_i(m)|<=H0 as in
PP (2). Lambda depends only on public layout, public bits and
common non-source matrices. It is the same for all rows, even
when their encrypted inputs differ. In particular it is computed
without looking at any error. All formulas below refer to the
actual transcript, including the public W.

We change PP (3)-(4). The new issuer has the same asymptotic
menu bounds, time poly(N) and exact reads on every tape for
sufficiently large n. For a selected row a and two fixed matched
payloads, write **piv** for the gap on this intermediate pair:

* The selected base transcript of PP Section 5 with the original
  independent uniform source mask x in (Z/Q)^s, so its base
  source entries are L0=b_a+x.
* In addition the **actual** signed e_a(m) at an ordered set I
  of h<=s public addresses constructed below. No errors at
  the other M-h addresses. The common answers and any common
  auxiliary inputs from the pair can be included.

At enlarged nonuniform poly(N) sizes the full publication gap is
at most

    2 E(d,4ell,r) + 2 r h B Q/Bf + piv.                         (136.2)

Use a public upper bound s in place of h in this bound if the
matrix is random. E is the ordinary comparison bound of PP
Section 4, d its dimension, r its number of rows. The initial
switch to matched W in PP Section 1 costs its separate generator
term. These are inequalities, not assertions about the rates of
the inputs. In particular piv is **not** assumed small. Without
the appended values PP proves the ordinary coarse comparison.
The first missing step here is to prove an adequate bound with
the attachment, or change the construction again.

## 2. A coordinate change over the actual ring

Over Z/Q compute invertible U,C with

    U Lambda C = diag(2^v_1,...,2^v_h,0,...,0),
    0 <= v_j < ell.

The diagonal is rectangular. For a direct algorithm take an entry
of smallest binary valuation in the remaining submatrix, swap
into place, multiply its row by the inverse of its odd part, and
clear its column and row by subtraction of multiples. The pivot
divides every remaining entry. Stop at a zero submatrix. Fix ties
and all residue choices. This uses polynomially many operations
and works for arbitrary rank or even pivots. Use representatives
of C in [0,Q) for the next **integer** operation. Set

    A_j = (Lambda C)_j / 2^v_j        (column j, j<=h),
    (G v)_j = 2^v_j (C^(-1) v)_j mod Q.

The divisions defining the M by h integer matrix A are exact:
2^v_j divides Q and divides that entire column modulo Q. Hence

    Lambda = A G mod Q,     ||A_m||_1 <= h H1 Q.                (136.3)

Modulo two the columns A_j are the first h columns of U^(-1).
Indeed they agree modulo 2^(ell-v_j), **not necessarily modulo
Q**. Choose h independent rows I of A mod two by deterministic
elimination. Then A_I is invertible mod Q (odd determinant).
Consequently, whenever y=Lambda x mod Q,

    G x = A_I^(-1) y_I mod Q.                                   (136.4)

In particular this recovers precisely the coordinates in the
image of G, not a purported unique x. If h=0 all these objects
are empty and the source contribution vanishes modulo Q.

## 3. Actual labels and the reader

Sample z=G x for a fresh uniform x mod Q and lift its h entries
canonically to [0,Q). Use the same independent V, ctag as PP,
and P uniform d by h mod T. Take independent Bf-box vectors
rho_i of length h. The new source and column fields are

    L_i = P^tr V_i^tr + ctag_i z + D G b_i + rho_i mod T,
    K(m) = P A_m^tr mod T,        Z(m) = A_m z mod T.           (136.5)

Here V_i is a row. Do not supply x,z,b_i,P or rho_i separately.
Keep the non-source fields. Compute

    A_m L_i + D w_i(m) - V_i K(m) - ctag_i Z(m) mod T.

By (136.1) and (136.3) this equals D Delta f_i(m), up to error
at most D H0 + h H1 Q Bf < T/8 eventually. Indeed H0<=2^(2n^2)
and h H1=2^O(n). The interval test of PP is unchanged. No
division by a nonunit inside the fine ring is used.

**Literal implementation.** A dense lookup of A would not have
the required price. Instead for each 0<=v<ell precompute one
ordinary vector with s entries per row,

    p_(i,v) = sum_(j:v_j=v) C_j [L_i(j)]_T mod (T Q),

where C_j is a column and brackets mean canonical representative.
Evaluate Lambda_m p_(i,v) mod (T Q) with the old formula tree:
put these entries at source leaves, zero at all non-source
labels, keeping the base matrices, selectors and multiplier
bits unchanged. Integer propagation of the source terms is
exactly Lambda_m. The resulting canonical residue is divisible
by 2^v. Shift right v bits and take the low log2 T bits; this
is valid since 2^v T divides T Q. Sum over v mod T to obtain
A_m L_i. In a separate ordinary evaluation with zero source
and the original non-source labels get w_i(m). Only the source
calculation uses the wider arithmetic.

All extra p fields, if printed, are deterministic functions of
the transcript. Neither A nor the elimination operations are
required in the evaluator. There are ell parallel copies with
O(ell) bits per residue; their final sum uses polylog(n) depth.
The number of lookup alternatives is unchanged per copy, and
there are still only d+1 column residues per address. Thus PP's
global (u+1)2^o(n) and batch 2^o(n) menu bounds survive, as
does its transcript size up to 2^o(n) factors. Row-wise dense
preprocessing and elimination, even with M by M matrices, cost
poly(N) work offline. No extra random tape beyond bounded
draws is needed.

## 4. Simulating the full columns, not just rounded reads

As in PP Section 4, at either endpoint switch ctag to
V theta + D unit_a + e_tag mod T with independent B-box
errors. The ordinary comparison can generate all of (136.5)
given V and the tag alone. Put S=P+theta z^tr. Conditional
on theta and z this is still independent uniform. Remove
e_tag,i z at total box translation cost <=r h B Q/Bf; this
does not touch the columns. What remains is

    L_i = S^tr V_i^tr + D G b_i + rho_i           (i!=a),
    L_a = S^tr V_a^tr + D G L0 + rho_a,
    K(m)= S A_m^tr - theta Z(m),    Z(m)= A_m z mod T.

In this display the reduction itself samples theta, V, e_tag,
S and all other independent data. Generate other rows using
their known payloads and the supplied public matrices. From
the selected base transcript, at the pivots only compute

    y_I = (Lambda L0 + w_a - Delta f_a - e_a)_I mod Q.

This is (Lambda x)_I. By (136.4) take the canonical lift of
A_I^(-1) y_I as z. Thus the reduction prints **exactly** both
columns in the display and recompiles the entire program. It
does not lift the address values independently. Use a fixed
total continuation on inconsistent inputs. This gives (136.2)
by the two endpoint changes and one postprocessing comparison.
All uses of a common answer are inside that postprocessing.

The pivot errors are only a fraction <=M^(-1/2) 2^o(n) of the
addresses. They are still correlated with the other fields.
The argument neither replaces them by fresh errors nor applies
the ordinary coarse comparison to a longer transcript. The
option of acting on all rows, all tapes, and every address has
not been weakened to an average read. The outstanding proof
question is about joint publication, not correctness.

## 5. How much does that save? A tag-free alternative

The pivot count is a **representation** saving, not automatically
a weaker comparison requirement. In fact there is an exact
equivalence. In the two fixed matched laws, let R be the coarse
transcript **without** its source entries L0. It includes the
common layout and public matrices. Given R, all w_a(m) are
computable by the zero-source evaluation. With the common f_a,
there are efficient deterministic conversions in both directions
between

    (R, (e_a)_I)   and   (R, G b_a)   and   (R, e_a).

Indeed

    G b_a = A_I^(-1) (Delta (f_a)_I + (e_a)_I - (w_a)_I) mod Q.

Conversely A G b_a + w_a - Delta f_a gives all the errors modulo
Q, and taking centered representatives is exact since H0<Q/2.
Finally L0 is fresh uniform independent of **all** these data,
including the errors: condition on the complete unmasked draw
before choosing x. Thus the comparison in (136.2) called piv
is equivalent, up to polynomial test overhead, to comparison
of these three records. This uses the common answers only in
the proof, never as extra clear tables issued by an algorithm.

There is a simpler actual publisher for that proof target. Use
PP's same Real and Sim payloads and W. In each row print R and
the vector G b_i, without V, ctag, K, Z, P or any fine labels.
Shared public fields occur only once. To read, use the fixed
section

    J(y) = C t mod Q,   t_j = [y_j]_Q / 2^v_j for j<=h,
                        t_j = 0 for j>h,

where each division is by the corresponding diagonal entry of
Section 2 in the integers. Then G J(y)=y
on the image of G. Print J(G b_i) as the ordinary source
entries, which can even replace G b_i since G recovers it.
No runtime matrix multiplication, wider ring or division is
necessary. The reader gets

    Lambda J(G b_i) + w_i = Delta f_i + e_i mod Q

exactly, so PP's interval test in base units works. This fits
the same menu caps by PP Section 3: the source entries have
their original lookup layout, and W still costs a batch
column. In particular it works for arbitrary Y at the simulated
slot, since that fact uses only the payload identity. The
selected-row comparison with the pivot errors would suffice
directly: for fixed companions generate their data using the
same given public matrices and fresh private coins, with no tag
switch. Do not claim the converse for the **matched-pair to
original-law** switch or a lower bound on the full publisher gap.

One can also choose independent small integral shifts xi_i in
the original s source positions and print J(G(b_i+xi_i)). If
H0 + H1 max|xi_i(j)| < Q/8 then all reads remain correct; the
equivalence above holds with total errors e_i + Lambda xi_i
and the correspondingly shifted vector. This is a separate
design option. It does not show that the extra information
is removable. In particular the unaugmented coarse comparison
by itself is still insufficient. The issuer in Sections 1-4
retains a potentially different route via a direct comparison
of its actual joint record without giving a party the selected
base data.
