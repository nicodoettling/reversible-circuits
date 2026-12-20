# A raw-row attachment with a single tail replacement

20 December 2026. [Checkpoint](joint-bases-checkpoint.md),
[December B](../plan.md), [Q29 Section 2](../shift-bit.md),
[compact pad](rounded-offset.md). **Proved partial transfer for
unrestricted scalar formulas. Not a complete comparison.**

There is no left selector, numerical insertion, or separately
observed bank in this route. The real issue is one collection of
ordinary-form outgoing labels and short column representations.
A different way of filling **one tail of one label** and the
corresponding part of the column representations gives a complete
spelling change under the ordinary raw inputs. Both endpoints
read correctly everywhere. The change between these two ways of
filling the record is not proved in full. I prove it with any one
selected label block omitted, even retaining a smoothed table of
its actual contractions. A common intermediate law works for all
choices of omitted block. This last assertion is about joint
marginals, not an inference from them to the complete law.

## 1. Real issue

Use N=2^n, n/4<=h<=n-3, I=2^floor(h/2), J=2^ceil(h/2),
q=2^ell, ell=2 ceil(n^4/2), Delta=q/2, B=2^(n^2), d=n^C as
in Q29. Use its raw record P, public d-columns A_j and readings
T_i(j), and private uniform source d-rows X_i. In Z/q,

    T_i(j) = X_i A_j + Delta f(i,j) + e_ij,   |e_ij|<=B^2.

These are eventual bounds. Let m>=1 be polynomial in n; m=2
suffices for two bases. Write r=(d+1)ell, k=r+4n^2. Let
[G;g] be the (d+1)-coordinate binary gadget, vertically stacked
with G the top d rows and g the last row. Thus G ignores the last
ell bits and g ignores all preceding bits. All boxes below are
independent uniform integers on [-B/2,B/2) unless otherwise stated.

For each block t independently take U_t uniform d by k over Z/q
and S_t a k by r matrix of iid fair bits. Form

    H_t = [U_t | G-U_t S_t],
    L_it = X_i H_t + E_it,                                    (1)

with independent box rows E_it of length k+r. For each column j
draw k-columns z_tj of boxes, and r-bit columns c_tj uniformly
subject just to

    sum_t (U_t z_tj + G c_tj) = A_j.                          (2)

This means choose the bits of all but one block freely, fill
the first d ell bits of the remaining block by the unique binary
decomposition of the difference, and draw its last ell bits
freely. Any block can be used as the last one: all have the
same number of completions. Set

    h_tj = (z_tj + S_t c_tj ; c_tj).

Publish only P, H_t, L_it, h_tj. In particular S_t, z_tj and
the noise rows are not extra fields. H_t h_tj=U_t z_tj+G c_tj.
Read on [q/4,3q/4) in the standard residue of

    T_i(j) - sum_t L_it h_tj.                                 (3)

The lift about Delta f has magnitude at most

    Emax = B^2 + m (k+r) B (B+r) = o(q).

This holds on every tape. The formula, raw evaluation, and
address conventions are as in Q29. Only poly(n) terms and
poly(n)-bit operations of depth O(log^2 n) above row and column
scans are added. Q99 Section 3's whole-product rule gives
2^(h/2+o(n)) five-state letters, rightmost first. Use public
padding and the direct finite convention. All generation and
address checks are bounded poly(N), with no rejection. This is
the scalar stage, not by itself the physical permutation compiler.

## 2. A change localized inside the actual issuance

Fix a logical row a, and a block t called the pivot. Use the
orientation of (2) with t last. Write Y_j=T_a(j)-Delta f(a,j).
The following modified issue M_t couples to the honest one R
at a true endpoint. Keep P, **all** the H, all other labels,
and even the first k entries b of L_at unchanged. Change only:

1. Replace the last r entries of L_at by g-b S_t.
2. Keep z_tj and all other blocks' coefficient data. Keep
   the first d ell bits of c_tj. Instead of the free final
   ell bits, put the bits for

       g c_tj = Y_j + xi_j - sum_{s!=t} L_as h_sj - b z_tj,    (4)

   where xi_j is a fresh box. Form h_tj with these new bits
   in **both** its parts.

This filling uses the available b, auxiliary issuer coins, public
raw reading, and known truth. It needs no X_a or old pivot tail
once b is available. The top equation is unchanged, so all other
rows retain their all-tape bounds even though they use the same
new h_tj. Since

    [b | g-b S_t] h_tj = b z_tj + g c_tj,

the selected sum is exactly Y_j+xi_j. The operation has no
marked row outside P's attached reading and makes no demand
on the comparison of a numerical record on its own.

Here is the quantitative result. Write b_raw for Q29 (29.3),
M_src for its number of source columns, and write

    A(u) = E_d(M_src+u;B) + E_d(M_src;B),                       (5)
    delta = k J r/B + (r/2) 2^(-2n^2),
    u = k+(m-1)(k+r),           gamma = 2(m-1)delta + A(u).

E_d is exactly Q29's ordinary dyadic comparison, always at
the actual enlarged nonuniform poly(N) sizes. For any one
same-truth row-a change of spelling, even with different
pivots on the two sides,

    gap(M_t(left), M_t'(right)) <= 2 gamma + b_raw.             (6)

In particular m=1 already works. The first unproved change is
R versus M_t **in the attached output**. For a fixed test it
even suffices to control the difference between its two signed
R-minus-M_t changes at the two spellings, in addition to (6).
This is just a decomposition of the desired bound, not a premise.

## 3. Proof for the complete modified records

Define a common simulation V_a. In every block independently
choose a fresh uniform k-row b_s and set

    L_as = [b_s | g-b_s S_s].

All H_s and the other rows use (1). Generate c_sj uniformly
subject to (2) **and**

    sum_s (b_s z_sj + g c_sj) = Y_j + xi_j.                    (7)

Any pivot works, since now [G;g] gives exactly one completion.
This procedure uses P, f(a,*), the other rows' coins on the
supplied matrices and independent tapes. It is total on the
intermediate raw transcripts by recomputing A,T there. There
is no X_a use. Hence the gap of V_a across the two spellings
is at most b_raw. In particular the other rows do not require
independent copies of the shared raw matrices.

To compare M_t and V_a on the *same* spelling orient both with
pivot t. The other blocks have free c_sj. Two facts suffice:

* For a free block, in (1) with top matrix only, or with
  [U_s;b_s] of d+1 uniform rows and full gadget in V_a, the
  public matrix can be made iid uniform with independent
  h_sj=(z_sj;c_sj) at cost <=delta. First translate the
  fresh front boxes to drop S_s c_sj, at cost k J r/B.
  Then for a uniform a by k matrix U, a<=d+1, the collision
  probability of U times a fair bit column conditional on U,
  averaged over U, is <=q^(-a)+2^(-k): distinct bit strings
  differ by a unit in some coordinate. Cauchy-Schwarz gives
  mean TV to uniform <=sqrt(q^a/2^k)/2. Telescope the r
  columns given U, then average. Subtracting from the gadget
  preserves the estimate. The matrix in the second case
  includes the selected label. Always form the pivot from
  the **resulting** public products H_s h_sj and L_as h_sj,
  not additionally from old z or S. Otherwise this argument
  for erasing the free-block tapes would not apply.
* On independent public columns with u added noisy, zero-
  destination outgoing labels of X_a, one may replace just
  these labels by independent uniform entries at cost A(u).
  First replace the entire concatenated source output by
  uniform, then restore the original raw outgoing labels
  alone. This is Q29's first vertex move and its reverse,
  with all destination shifts generated using known coins.
  All other rows are regenerated on the supplied columns.
  The downstream calculation may depend on the supplied
  labels and raw transcript but not separately on X_a.

Apply the first fact to all m-1 free blocks on both sides.
On the M_t side the added labels for the second fact are the
free blocks' selected rows and **only b on U_t at the pivot**.
The pivot H_t is computed from U_t and fresh S_t. Its tail
and (4) require just b, not the original selected label on
G-U_t S_t. Thus all u added columns genuinely come from
independent uniform source columns at this step. No decision
input supplies a gadget trapdoor or a value of its own secret.
After the second fact the laws coincide: the free labels and
b are uniform and the pivot is completed identically. Hence
gap(M_t,V_a)<=gamma. This proves (6).

## 4. An ordinary proof with one missing block

For **any** i0 in [m], erase L_(a,i0) alone, keeping all other
rows, all H, all h (including the dependent one), and P.
Then on one spelling

    gap(R erased, V_a erased)
      <= 2(m-1)delta + A((m-1)(k+r)) + E_d(J;B).                (8)

Take A(0)=0 here. Consequently the analogous R to M_t change
after this erasure costs at most (8) plus gamma, whether or
not i0=t. This does not sample a bank conditioned on a test.

Orient V_a with i0 last. Suppress that block index. Its selected
label is not released and b is used only in the final ell bits,

    bits(Y_j - sum_{s!=i0} L_as h_sj + xi_j - b z_j).            (9)

The other blocks are drawn freely. The top bits completing (2)
do not use b. **Keep the visible dependence on z_j**, including
the term S c_j in the front. Replacing xi_j-b z_j by iid
uniform residues costs just E_d(J;B), as follows.

Let D be the d-coordinate gadget on the first d ell of the k
positions, padded with zero columns. In distribution write
b=b0-x D for independent uniform b0 of length k and uniform
d-row x. From ordinary uniform public columns v_j of length d
sample fresh z_j with exactly the box law conditional on
D z_j=v_j. Indeed write each box entry as its even part plus
an independent low bit. Draw all even parts and the unused low
bits; the other d ell low bits are the binary expansion of
v_j minus the contribution of the even parts. This is an exact
bijection, including negative entries since B is divisible by
four. A supplied response x v_j+xi_j minus b0 z_j now gives
the required scalar. With uniform supplied responses the
results are independent uniform even given the z_j and b0.
The experiment uses b nowhere else. It computes the dependent
top bits, (9), all h and every remaining field on these same
z_j. This uses the ordinary modulus q, dimension d and box
width B, not an input on short public columns.

Uniform final bits give the honest completion at this pivot.
The other blocks may now be made uniform on both sides by
the free-block fact of Section 3. Restore the remaining honest
selected labels by the source move (5). In this last change
the pivot has no selected label and only its top equation
remains, so no additional occurrence of X_a is required.
This proves (8). It is important to change (9) **before**
attempting to erase the free-block tapes or use a conditional
claim on a supplied pivot. The pivot is not treated as free.

There is also a dual deletion: omit all h_(i0,j) of one block
instead of its label. Orient that block last. Its dependent
bits and z need not be sampled at all; its entire public
matrix (including its selected row in V_a) now admits the
same binary projection calculation without a box shift.
Thus the analogous bound is <=2m delta + A(m(k+r)).
No equality of the complete laws follows from these deletions.

## 5. Retaining the numerical contribution

In the first deletion of Section 4 even the following J
readings of the omitted label can be retained:

    D_j = L_(a,i0) h_(i0,j) + independent W-box,   W=2^(6n^2).

On either true endpoint R or V_a replace the unnoised part
by Y_j - sum_{s!=i0} L_as h_sj, jointly before release.
The lift of the difference is bounded by Emax on R and B
on V_a. The extra charge in (8) is <=J(Emax+B)/W. The new
quantity is a total function of retained data, fresh noise
and the known truth row. This also applies with (6)'s bridge
to M_t. Using D instead of the omitted product in (3) still
gives exact bits on every tape since W+Emax=o(q). A table
for one given row costs J poly(n) bits and a disjoint scan;
it is **not** a short simultaneous substitution for I rows.

All statistical charges above are negligible in N. The ordinary
ones are at the same two raw dimensions and actual enlarged
sizes as Q29, with polynomially many additional samples in N.
No new security estimate is introduced. If a complete change
was obtained the row switches and independent fresh calls would
telescope with poly(N) losses. For now what is proved is the
full modified-record comparison, the actual erasure comparisons
including the retained responses, and the precise location of
the remaining change. In particular (8) cannot be used to
replace a tail while its block stays visible in the real issue.
