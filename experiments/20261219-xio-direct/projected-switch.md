# Q229. Move to two fresh sparse preimages, and pay the complement once

21 December 2026 on 146675c with direct drafts.
[Q228](selector-keys.md), [its audit](constructive-resume/selector-audit.md),
[panels](constructive-resume/selector-panels.md),
[Q160](fair-tiles.md), [binary input](constructive-resume/omission.md)
Section 1. **Author proof of a conditional transfer, not a proof of
the remaining comparison.** This uses only ordinary independent
binary decision samples for a setup change. It neither supposes
a cryptographic property for projections nor seeks preimages
of any given data. All reversals below generate fresh proof tapes.

The objective remains B for every fixed polynomial source bound:
positive NOT/CNOT/Toffoli with distinct wires, rightmost gate first,
N=2^n, bounded poly(N) generation, exact same permutation on all
tapes on the same n wires, length Theta(N^(1-eps)), constant eps>0.
Compare the whole words given both spellings including unequal
lengths for nonuniform poly(N) tests and poly(N) fresh calls with
negligible gap in N. The constant budgets here are at the base
of the signed recursion only.

## 1. A smaller experiment with fresh independent coins

Use Q228 Section 1 with all the same parameters: M addresses on
m=M/W^2 tiles of side W, K=2 k_b bits of linear seed, l=T^2
slots per group, d=l Rbase<=T^3 eventually. Keep the two lists
of l packet positions, all companions and the original switch
bits. Let

    k=2^(2 floor((floor(b/64)-3v-4)/2)),     v=log2 T,
    p=k+2d,      w=W-p,     delta=1/sqrt(k).

Thus W/(32 T^3)<=k<=W/(16 T^3), p=O(W/T^3), w>W/2
eventually. All rectangular indices are in fixed order; w need
not be a power of two. Work over F2.

On each tile take independent uniform G of shape W by p and J
of shape p by W. Write G=[G0 | G1] and J=[J0 ; J1] with k
base directions and 2d remaining directions. Reject the *trial
in the proof* on a deficient G or J, or assign identical
default outcomes on both sides. No repeat until success. On
full ranks take deterministic quotient maps

    L : w by W,      R : W by w,      L G=0, J R=0,

with systematic sections S of shape W by w, T0 of shape w by W
such that L S=I, T0 R=I. Namely select p independent rows of
G and p independent columns of J in order. Subtract their
contributions to the other coordinates, then keep the other
coordinates. S and T0 put these coordinates back in their
original locations and put zeros elsewhere.

Independently of **all** the panels, for every tile draw

    e : W by 2d,          f : 2d by W

with independent rate-delta bits throughout. Keep their 2l
packet cuts. Use the actual Q160 lane flags, independently, with
ordinary lanes always on. For each packet a, the factors given
to the new encoder, before absorbing its switches, are

    B_a = L e_a,           C_a = f_a R.                       (229.1)

The encoder can be given the masked left columns and full right
rows, exactly the convention of Q228. It does NOT need the sparse
preimages. The new comparison test may be given them, even though
the encoder may not. Keep the same linear seeds z_a. Take a new
independent uniform matrix Dbar with K columns and m w^2 rows.
For the smaller packets define

    Vbar_a = B_a diag(flags_a) C_a + Dbar z_a,
    Ubar = sum_a Vbar_a.                                      (229.2)

The product is tilewise, the linear seed global. The two
messages, their selected readings, the identical companion
overlaps and the single selector coordinate are as in Q228 with
bars. In particular for the selected slot use first list and
zero, versus second list and one. For each other actual slot use
the first extras and that slot, with zero. The public panel values
may be known to setup, the encoder and the test. Give the test
the seeds, flags, e,f, panels, Dbar,Ubar and all literal data,
including the l-1 companion encodings under the same setup.
No trial is drawn conditional on a prescribed ordinary input.

It is sufficient to construct one bounded setup and encoder for
this experiment with absolute Boolean gap <=1/(256 C), and
honest probability of >M/T errors on the smaller grid at most
1/(1024 C), C=2^100, within the price of Section 5. Use the
original M in that error budget. As always these are output
goals, **not assumptions**. The all-literal comparison is not
a bound on the marginal at an address.

## 2. Actual implementation using the supplied spelling

Generate the panels once across the whole enlarged bottom
invocation; in particular they are independent of every packet
at real generation. This extends the public data of Q228 from D
to D and the panels. The panels are sampled outside all group
masters. They are fresh on each separate bottom invocation,
including separate stopped calls. The real and simulated outside
procedures draw identical public data by this same rule; all
changes above this comparison use **unprogrammed** panels. In
those changes the independent draw is just postprocessing.
During the single designated comparison we instead regenerate
all other masters and groups conditional on that same public
data, as detailed in Section 3. Check ranks. On failure use the Q228 clear
form of its available messages, correcting as usual. On success
write tilewise

    pi(X)=L X R,             lift(Z)=S Z T0.

In Q228 keep the same setup and encoding calls per group but
give the proposed reduced procedure pi(D), pi(U) as its matrix
and selector, projecting **each column** of D. Give it each
available list's actual factors L A and B R with the usual
masked left columns and the original seeds and selector. The
subroutine never receives A,B before projection. For its full
chosen answer Y the reduced chosen answer is exactly pi(Y),
by bilinearity. The choice of side is not an extra printed bit.
Setup can be private inside the group as in Q228. For the
unselected companion groups it must be freshly generated given
the global public data, not a reuse of another private master.

For a prescribed Y store a thin correction for

    Y + lift(pi(Y)) = (I+S L)Y + S L Y(I+R T0).                (229.3)

The first summand has left factor G because L kills it;
the second has right factor J because it vanishes on R.
Obtain the two coefficients using just the fixed independent
rows and columns in the definition of the sections. This is
a deterministic function of Y,G,J, not the factors which were
used to evaluate Y. The record dimensions per tile are p by W
and W by p. This works even for a supplied arbitrary answer in
the parent simulation. In fact there the selected Y is obtained
as the supplied answer plus U0 before projecting; the equality
with the value of the second list after adding U follows by XOR.

Add (229.3) to the zero-padded reduced read. **The error weight
does not increase**, because S,T0 are coordinate injections
rather than arbitrary changes of basis. In particular one
does not project the error of an approximate read by L and R.
The Q228 final verification and fallback hence work verbatim.
This proves all-tape real correctness with the fallback, even
if the proposed smaller reader is inaccurate on some coins.

## 3. Forward installation and the new joint distribution

Fix a physical designation. On the genuine comparison tapes
let Aall,Ball contain all 2d left and right columns/rows of
the two lists in a tile **before** any switches, including the
positions later suppressed. Each is a collection of independent
fair bits by Q160, even after fixing the flags. This use of
unmasked arrays is essential. For the proof only replace

    G1 = G0 X + Aall + e,         J1 = Z J0 + Ball + f,         (229.4)

where X,Z are independent fair k by 2d and 2d by k matrices
per tile. The only required ordinary term eta is the stated
binary decision gap on a W by k uniform binary matrix and its
response to an independent uniform k-bit secret with fresh
rate k^(-1/2) errors, versus a fresh fair response. Use the
enlarged nonuniform sizes and same quantitative convention as
in selector-panels Section 3. W and N are polynomial in k with
fixed exponents. The number of uses is polynomial in N.

Install each of the 4d directions per tile, one comparison
at a time. Use the ordinary matrix as G0 or transposed J0
and translate the response by the appropriate unmasked
column or row of the already generated packets. Generate
the other columns on that base independently in the current
state of the hybrid. All setup, encoding, projections,
rank fallbacks and corrections can be computed without any
challenge coins. Recompute the other groups using these same
public panels. For a Boolean test this costs <=4md eta on
each side. Use the same one-way change for the honest
overflow test. This is an averaged argument over the binary
matrices, not an ordinary premise with a specified matrix.

Now **change the order of drawing fresh coins**. Conditional
on G0,J0,X,Z,e,f and the flags, equation (229.4) translates
independent uniform Aall,Ball to independent uniform G1,J1.
Equivalently take independent panels as in Section 1, keep
independent X,Z and sparse e,f, and produce the raw packet
tapes for the comparison context by

    Aall = G1 + G0 X + e,        Ball = J1 + Z J0 + f.          (229.5)

The rank failure probability is <=2m 2^(p-W) by a union
bound over nonzero linear combinations. On success the
projection identities (229.1) are now exact, even jointly
with the underlying coins for every inactive lane and with
the specified companion overlaps. This is more than bounding
the weight of one product error in a middle comparison.

Likewise pi(D) is uniform independent of all the above since
pi is a surjection on each column. To recreate the full
comparison from Dbar, draw a fresh fair D0 and set

    D = D0 + lift(pi(D0)+Dbar)                                 (229.6)

columnwise. This is uniform in the indicated affine fiber,
as is seen by fixing any right inverse and translating the
uniform projection onto ker pi. Form the full U from the
generated packet tapes and D. Then pi(U)=Ubar. Real and
alternative target corrections (229.3) are equal since the
selected Y on both sides is the same. Generate unselected
groups and their private setup afresh using the same D and
panels. No encrypted record is reopened. Equations (229.5)
and (229.6) are used on **proof-generated** trials only.

The total Boolean gap in Q228 before correction is thus at most

    8md eta + 2m 2^(p-W) + 1/(256 C).

The honest overflow probability is at most 4md eta + 2m 2^(p-W)
+1/(1024 C). These meet Q228 eventually if the stated ordinary
input holds and the reduced task is proved. The remaining
outer transfers and dependencies of Q228 are unchanged.

## 4. Exact role of sparsity

The factors actually used in the smaller task are **not**
independent sparse bits after projection. For example L e_a
is a sparse column on the retained indices plus a linear
combination of public columns controlled by the original
pivot bits. Equivalently a packet product on a tile is

    L (e_a diag(flags_a) f_a) R.

Before L,R, the expected fraction of nonzero entries in
the sum for any one list is <=d/k by the union bound on
overlapping ones, hence <=32 T^5 Rbase/W. This is exponentially
small in n. It does not imply the same for the projected
table. Nor does it license revealing a sparse tape, supplying
one to the encoder, or omitting the correction. The actual
choice of signs and probabilities is independent of the
observation of any sampled response.

## 5. Price

The panels and the projected columns of D are common across
all I rows. Pad each projected column by zeros, loading its
entry as a global addressed bit. Use the same convention for
pi(U) as a single **group** control. This global sharing of
the panels matters: precomputing K different projected D
columns per group would exceed the allowed batch count.
Q228's conditional orthogonalization or pivoting on fixed
public columns, when used, must charge any required further
scans. A group master has no right to alter global controls.

Use the Q228 Section 4 addressed layout, now indexed by
retained coordinates. Encode every array on the corresponding
original indices with fixed zeros elsewhere; on dropped rows
or columns disable the whole reduced read by common flags.
This handles even recipes containing constants at zero
inputs. The flags and tile-indexed selected bits are global
controls. The extra fields for (229.3) require O(p M/W)
row choices and coefficients and the same number of panel
choices using length-W scans; their binary inner products
use the usual fixed product and parity rule. In particular
this term is O(M/T^3), within the total global bill
poly(n) M/T. The subbank bill stays poly(n) T^2.
The maps L,R, including any inverses, are computed privately
during generation. They are not dense tables in the printed
read. All generation, including (229.6) and verification,
is bounded poly(N). The small-size conventions remain those
of Q228.

**First open operation.** Produce the single encoder for
(229.1)-(229.2) with the full comparison and width in Section 1.
The active algorithm sees projected columns, not sparse coins.
This alternative opens a sparse-coordinate proof route, not
a claim that (229.4) alone proves the comparison.

## 6. Checks

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_projected_switch.py

[Results](projected-switch-results.json). At W=3, p=1 the 49
full-rank panel pairs give 401408 full table and reduced output
pairs. Lifting plus the thin complement preserves the exact
error weight on each; the equal fiber counts and the span of
the corrections were checked separately. At W=4, p=3 there
were 2520 full and 1576 deficient panels, 322560 projected
column equalities and 65536 ordered translations. These are
finite algebraic checks, not tests of the decision premise.
The [independent internal review](constructive-resume/projected-switch-audit.md)
checks the shared-panel interpretation, fresh group masters
and the direct scan price of the complement. [A second variant](
constructive-resume/projected-lanes.md) drops fixed coordinates
instead; it uses a different panel law.
