# Q227. Common pivots, a rare middle and individual fair-bit steps

21 December, 146675c with direct drafts. [Contract](plan.md),
[Q224](strip-interpolation.md), [one strip](discovery-resume/one-strip.md),
[Q226](all-arcs-cut.md). **Unconditional forward algebra on supplied
tapes. Conditional transfer to Q224, not a complete issuer.** No new
premise. The two-label model below is an auxiliary probability space
on two known lists; no inference concerning another algorithm, a
hardness assumption, or the public observations of a compiler.

## 1. Independent coordinates on real choices of the local tables

Take Q224 literally, using its dimension q, private global record
u_s, addresses and common fields, with s=0 or 1. The input spelling
and all parameters, including the gate, wire and whole-word contract,
are as there. Modify only the choices in (224.3) to **uniform**
choices among all solutions, independently across tiles given the
issuer tape so far. This uses one input only. Write on each tile

    V_s=B_s[:,J],     W_s=A_s[I,:],     V_s G W_s=Id_(d_s).

As always d_s may depend on the tile, including zero. A single
issuer samples by filling a q by q table H with independent fair bits
and returning

    G = H + C_s (Id + V_s H W_s) D_s,

where V_s C_s=Id and D_s W_s=Id from its supplied factors. This
fixes each solution and projects onto the solution set, so every
solution has the same number of preimages. It uses no rank of the
other list. There is no new price at the read. The usual real check
and fallback remain in force.

For the comparison only take the simultaneous good event (224.5).
On each tile complete the stacked V_0,V_1 to an invertible q by q
matrix V of rows and the concatenated W_0,W_1 to an invertible W
of columns. Fix deterministic completions. In the coordinates

    X = V G W,

constraint s fixes exactly the s-th diagonal block to identity.
Leave both off-diagonal blocks **completely free**, even at the
middle. Indeed switching u in (224.2) needs only these two exact
equations, not the stronger (224.4). The other coordinates are free
at both ends. In particular with

    b_s = sum_tiles d_s^2,      a = m q^2,

the sizes of the two allowed sets E_s and their intersection are

    |E_s|=2^(a-b_s),     |E_0 intersect E_1|=2^(a-b_0-b_1).

These are counts of the chosen sufficient representations, not
of all words or all possible representations of the value. No
assumption about the ranks of other tables is needed.

## 2. How thin is the bridge?

A fresh uniform G from E_s belongs to the other set with probability
2^(-b_(1-s)). The TV distance between the uniform **table** laws
is 1-2^(-max(b_0,b_1)), by the intersection size divided by the
larger set size. This is not a bound on a different publication.

To measure the consequence for random updates, consider the ideal
model with both lists supplied. Start at label s, redraw G uniformly
in its set, then redraw the label uniformly among labels allowing G.
Repeat this sweep t times. The label transition from s to 1-s is

    alpha_s = 2^(-1-b_(1-s)).

Therefore the TV between the two **label** marginals after t sweeps
is exactly (1-alpha_0-alpha_1)^t: subtract their probabilities
of label 0 and iterate. This is also the full TV if a final fresh
conditional G is drawn after the last label. Without the final
draw the label still gives a lower bound. If BOTH b_s grow faster
than log N, polynomially many sweeps in N leave this distance
1-o(1). No claim that every possible pair of lists has this
property. If both are zero one sweep suffices.

The one-strip rule gives the same calculation with a=m q (Wsize-q)
and b_s=sum_tiles d_s (Wsize-q), where Wsize is the Q224 tile side.
Use the stacked V completion and the coordinates V S, so that each
label fixes its row block to its own complementary strip Z_s. This
requires just the simultaneous row rank on the supplied right factors.

## 3. Bypassing the rare event in the comparison proof

Use a single table X of independent fair bits. Make X* by setting
both diagonal blocks to identity, and X_s by doing so only on block
s, on every tile. Undo the coordinate transforms throughout. The
law of G_s conditional on the two tapes is **exactly** the single
issuer law of Section 1. In particular it does not depend on which
completion was used or the other list. At fixed s move X_s to X*
one coordinate at a time in the opposite block, in public tile
and index order, setting the chosen bit to its specified value.
This step, including the possibility of no change, is a rank-one
edit of G on one tile:

    G -> G + delta (V^(-1) e_i)(e_j^tr W^(-1)),

where delta is the discrepancy of that coordinate. The left
factor is killed by V_s AND the right factor kills W_s. This
is a smaller class than a general rank-one edit in the kernel.
Throughout, the corresponding full table in (224.2) stays Y.
For the middle switch keep X* unchanged. Reverse the last end
using fresh independent fair bits in the other diagonal block.
The two not-yet-fixed blocks in the original fair table are
independent, so this is a coupling of both required endpoint laws.
There is no conditioning of cost 2^(b_0+b_1) and no sampling
of the other input in a real call.

In fact for a fixed choice of all other coordinates and a test of
a proposed publication, changing one fair bit to a prescribed bit
costs **half** the signed-difference magnitude between the two
fixed bit values. Thus one sufficient replacement for the two end
requirements in Q224 Section 5 is:

* On the interrupted distributions just specified, compare a single
  zero versus one in the indicated opposite diagonal block. It
  suffices that the sum of the absolute integrated gaps over both
  ends be <= 4/(512 C), for C of Q224. For example a bound
  2/(512 C m d^2) at each such edit suffices since b_s<=m d^2.
  Use the public maximum number of slots and dummy no-change steps
  for variable ranks, or condition on the rank counts with the
  same bounds. The choice at a step must account for the already
  fixed bits, not just independent fair input at every step.
* On the simultaneous diagonal middle distribution require the
  same global-only comparison as Q224, cost <=1/(512 C), with
  both off-diagonal blocks now fresh fair bits.

The combined cost is <=3/(512 C) plus the original bad-event
probability. All outside context, both lists and literal data of
the **same** issuer remain in the comparison. A proof for one
changed bit at an unconditioned uniform input does not imply the
stated requirement. Similarly an edit implemented by exposing its
two-list coordinates is not a valid single-list issuer.

The useful distinction is that one can route the proof through
this rare set with no loss from its small probability, while the
naive conditional redraw does pay that probability. What remains
unproved is a low-price single-list publication which pays these
local comparisons and the global comparison together.

## 4. Checks

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_strip_pivots.py

[Results](strip-pivots-results.json). For fixed nonidentity binary
3 by 3 V,W, check every one of the 512 candidate G at each of
four dimension pairs, including empty and unequal blocks. Compare
the affine single-side projection formula with the simultaneous
coordinates, count every preimage, verify both annihilators of
each individual change, and check the label recursion for eight
sweeps with exact fractions. At (2,1) the sizes are 32,256 with
16 common, so the two transfer probabilities are 1/4 and 1/32.
These verify algebra and counting only.
