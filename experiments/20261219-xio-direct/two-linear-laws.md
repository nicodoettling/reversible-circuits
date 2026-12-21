# Q236. Only two scales of noisy affine evaluation

21 December 2026 on 146675c with direct drafts.
[Q235](scale-split.md), [its audit](
constructive-resume/scale-split-audit.md), [Q234](linear-deletion.md).
**Conditional reduction, author proof.** Replace the mixed
global/local Link task of Q235. There are still three calls,
but now just two laws: two calls have the *identical* local
distribution and all coefficients of a call are at its own
scale. The shared matrices and the correlations of the three
calls are retained. The whole-publication comparison remains
an algorithmic target.

As before B is for every fixed polynomial source bound on
positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost gate first), bounded poly(N=2^n) generation,
exact same-wire permutation on every tape and one length
Theta(N^(1-eps)), constant eps>0. Compare the whole words
given both equivalent inputs even at unequal lengths with
negligible gap in N for nonuniform poly(N) tests including
poly(N) fresh calls. The following is the constant-budget
base operation only. No added assumption.

## 1. One syntax for two sizes

Use Q235 dimensions, in particular k=T^12, p=k+l Rbase,
l=T^2, K=2 k_b. Each task has l slots. Split the M cells
into blocks of height H. Write A_b for the dictionary on
block b. The two cases are:

* Large: one block, H=M, A=D uniform of shape M by K.
* Small: blocks b=(t,y) of height H=W, with

      A_b = [ G_b | P_t ]                                      (236.1)

  where the G_b are independent W by k matrices, and P_t
  are independent W by p matrices, all fair independent.
  The latter are reused for all y of the tile. The G_b
  are global controls and the P_t are group axis fields.

In both, every slot has independent uniform coefficients
a_b at every block of its task. Its answer on that block is

    Y_b = A_b a_b + N_b,

where N is (235.1) exactly, independent of all coefficients
and matrices. Do not ignore correlations of N across blocks.
Give the printer these matrices, all answers, and all records,
except zero the **entire** designated slot in Delete. Compare
the entire publication given all underlying tapes including
true records and every noise bit. A bound for the full input
with many blocks is required, not a marginal for each block.
Use the same Q235 budgets 1/(2048 C) for the Boolean gap and
1/(4096 C) for honest overflow beyond M/(4T) for the slot,
with the same prices and totality requirements. Real never
receives a designation. The two sizes may use distinct
procedures, but the syntax and the noise law are the same.

## 2. A small coefficient in a new place

Use the positive generation in Q235, with G=D[:,1..k]
and the same A, B0 and h in (235.3)-(235.4), changing
**only** B0 and the records that use it. Use the symbol
B1 for the new version. Write G_b for the rows of G at
(t,:,y) and let J embed k coordinates at the beginning
of D. Choose a new independent uniform k-vector r_b per
block and slot; denote by Gr the concatenation of G_b r_b,
not a global product. In full,

    A  = G s + f + e* B*,
    B1 = Gr + P v + g,

    Large:  a = z + J s,         Y0 = D z + A + h;
    Small:  a_b=(s+r_b, v_b),    Y1 = A + B1;
    Small:  a_b=(r_b, X_b+v_b),  Y2 = Y + D z + B1 + h.          (236.2)

Here X_b is the y-th coefficient column on tile t of the
**supplied Q234 record**, v_b independent uniform of length
p, s one uniform k-vector per slot, and original Y=D z+P X+e B.
Only this last identity is used to prove the input law,
not to obtain B or e in generation. All additions are XOR.

The three noise tables are respectively

    e* B* + f + h,      e* B* + f + g,      e B + g + h.

These have identical marginal law. The records are uniform
in each task: translation by s fixes the uniform product
law of the r_b, also conditional on s; translation by the
actual X similarly preserves that of v. The two small
coefficient arrays are **not jointly iid**. Their first
components sum to the same s on all blocks of this slot.
The three answers nevertheless XOR to Y pointwise, because
the two Gr terms are identical.

## 3. The actual calls can be transferred

Use independent private printer coins conditional on the
joint inputs. Apply the three task comparisons in order
on one group. For each supplied comparison the postprocessor
is bounded, uses the true input tape, its deterministic record
replacement and just **one** publication as specified for the
test, and has the following exact generative order:

* Large: given D,a and the fresh star,f,h tapes, generate
  s and put z=a+Js. Independently generate the r,v,g,
  the original H_j,e_j,B_j of Q234 and the P panels.
* First Small: given its G_b,P_t, coefficient pairs (c_b,v_b)
  and star,f,g tapes, extend G to D by independent remaining
  columns. Draw one independent s per slot and set r_b=c_b+s
  on every block of that slot. Generate z,h and the original
  full H_j,e_j,B_j independently.
* Second Small: again complete D. Given (r_b,d_b) and its
  original e,B,g,h, draw H_j independently, form X=H_j B
  and use v_b=d_b+X_b. Draw z,s,star,f independently.

These are changes of order on fresh joint tapes, not
operations on the zero marker at a missing input. The test
keeps all original Q234 data; neither printer is asked to
supply any internal coins. The other groups are independently
generable on D. Even though a given Small procedure is used
twice, regenerate its other use with the *specified correlated
inputs* above, at its current Real/Delete state. No comparison
at a fixed sampled G_b or P_t is used.

After these three transitions, switch the target A as in
Q235 with the ordinary M-row sample, recomputing D and all
other uses of G, including the target Gr using one's own r
draws. For B1 use the W-row ordinary comparison on P_t's
first k columns, once per b, as in Q235. In this comparison
G_b r_b is simply a known translation. There is no need to
supply v_b, g_b or the masked sum X_b+v_b of the target to
any printer. The original Q234 X_b itself is supplied to
the outside test, as before. At the end A,B1 are independent
fair tables conditional on the original tapes. Thus the
same actual zero-record simulator uses two uniform splits
and the given target Y. It has no need for the missing
original record or for either new small record.

With explicit designation in the Q234 simulation the charge
is therefore <=3/(2048 C)+eta_M+m W eta_W, and the overflow
charge <=3/(4096 C). The optional unmarked zero convention
of Q235 has the same additional terms as before. No number
of blocks multiplies a constant comparison gap.

## 4. Price and boundary

The large case still has the full cubic price of Q235.
In the small case the G_b entries are original global
D controls at the same address. The P_t entries are
single-axis scans on (t,x); a coefficient on b uses the
other axis (t,y). Thus any fitted **local** tensor through
degree j costs up to a polynomial in n

    (1+k+p)^j M/W

global alternatives. For example even degree 64 costs
<=T^896 M/W eventually, below M/T since W>=T^1024.
No such bound is asserted for degree 64 on K, for
monomials involving arbitrary different blocks, or for
uncounted copies of full group controls. The Q235 rule
of grouping by named group controls still applies. Three
actual outputs and their deterministic XOR use the same
two physical budgets as before. All new random draws and
transpositions of arrays are bounded poly(N).

**First gap.** Give the two whole-group deletion procedures,
possibly by one rule for this block syntax. The zero
replacement affects all coefficient vectors of one slot.
Locality of the dictionary does not imply locality of the
joint output law. The exact upstream cost and review
obligations remain as in Q235 and Q234.

## 5. Checks

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_two_linear_laws.py

[Results](two-linear-laws-results.json). With two scalar blocks
and common P each order gives the same 512 distinct tapes.
Each Small record covers the full 16-element space equally
often; the two together cover exactly 128 out of 256 pairs,
each with four preimages. The only joint constraint on these
two in this example is that their first coordinates add to a
common bit in both blocks. The forward calculation uses zero
and the ten unit inputs of the noise masks, checking all
three noisy reads and the exact joint answer on 180224
instances. Q235 separately varies all scalar noise bits.
This checks identities, not any security assertion.
[Independent internal review](constructive-resume/two-linear-laws-audit.md)
confirms the ordering, panel reuse, cost and scope of the reduction.
