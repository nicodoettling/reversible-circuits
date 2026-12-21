# Q229 by independent masks on raw lanes

Role 2 on 146675c with direct drafts.
[Q229](../projected-switch.md), [audit and parameter sheet](
projected-switch-audit.md), [Q228](../selector-keys.md),
[first checkpoint](projected-switch-checkpoint.md).
**Proved alternative conditional transfer.** In Q229's smaller
experiment the test need not be given e,f. It is enough to give
it **all their projections**, even with the whole original
comparison context required at the output of the reduction.
This stronger version of the checkpoint needs no random changes
of basis or statistical approximation to a lift. A second option
uses independent fair rectangular panels with a fixed identity
block and no rank failure in the actual procedure. Neither
option proves the comparison of the two encoded messages.

Use the full spelling-based comparison B in the audit: positive
NOT/CNOT/Toffoli on n wires, every fixed polynomial source bound,
rightmost first, bounded poly(N=2^n) generation, exact same-wire
behavior on every tape, common length Theta(N^(1-eps)), constant
eps>0. Compare all public data and words given both equivalent
spellings even of unequal lengths for nonuniform poly(N) tests
with poly(N) fresh calls and negligible gap in N. The constant
comparison here is only the bottom step.

## 1. Change the raw packets, keeping the panels fixed in law

Keep every dimension of Q229 including m=M/W^2, l=T^2,
d=l Rbase, k=2^(2 floor((floor(b/64)-3 log2(T)-4)/2)),
delta=1/sqrt(k), p=k+2d, w=W-p. Use the independent ordinary
binary decision input of Q229 Section 3, with Boolean cost eta
on W samples at dimension k at the enlarged sizes. No other
property of the ordinary input is invoked. All matrices here
are binary.

Fix the designation and order the two lists. On every tile
let G,J be the independent fair panels of Q229. The following
alternative proof moves each *distinct raw column or row*
of those two lists, including inactive lanes, exactly once.
Instead of planting 2d tags inside a panel, the whole installed
law for the raw left and right packet factors is

    Aall = e + G Z,             Ball = f + Z' J,               (1)

where Z,Z' are independent fair p by 2d and 2d by p arrays,
independent of fresh rate-delta e,f and of all panels. Use
fresh arrays between tiles. Original fair factors are used at
the actual endpoints of the reduction. Nothing in (1) is an
extra field appended to the algorithm or a new premise.

**One left column.** Given the ordinary pair (H,b'), use H
for the first k columns of G, extend it by independent fair
columns, and feed the column

    b' + G u                                                   (2)

into the raw packet, using a fresh independent fair u of length
p. For fair b' this is an independent fair column conditional
on the entire panel. In the ordinary law the expression on its
generating tapes is

    e_col + G (u + (x;0)),

where x denotes only the independent secret in that law.
Translation of the independent uniform u gives precisely the
column law of (1). The actual reduction computes only (2).
It does not use x or e_col. In particular no trial about the
response decides whether to perform the change. Earlier lanes
are drawn from (1) on the same panel using fresh coins and
later lanes are fair. For the other axis use H transposed as
the first k rows of J and transpose the column calculation.
This is valid even for deficient panels. There is no need to
identify any specially planted direction for a particular lane.

Generate every dependent use of a packet from that **one**
draw, including first extras reused in the l-1 companion lists,
linear seeds, flags, selectors, complement, addressed renderer
and full input of the test. Seeds and flags are independent
draws carried unchanged. Ordinary postprocessing on a chosen
side reruns the appropriate setup and encodings under one
master for that group. Other groups have independent packets
and fresh private masters, using the same D,G,J at this
vertex. This procedure never requires the tapes behind (2).
It is a comparison of the actual enlarged local experiment
that includes the original packets, not only a statement
about a marginal of one projection. There are 4md changes
per side, with cost at most 4md eta. The honest overflow
event uses the same one-way bound.

## 2. Exact full-context sampler

In (1), L Aall=L e and Ball R=f R. On the good-panel event,
conditional on each projected column a and row b, the raw
lifts have the joint sampler

    Acol = S a + G z,           Brow = b T0 + z' J,             (3)

with independent fresh uniform z,z' for every lane. Indeed
even at fixed e,f the two independent masks are uniform on
ker L and the row kernel of R. Two translates with the same
projection thus have exactly the same law. This remains true
with all lane projections present simultaneously. No assumption
of independence of two lists conditional on the aggregate U
is made.

Accordingly the smaller experiment need only retain

    G,J; Dbar,Ubar; all L e and f R, flags and packet seeds;
    the position, public setup, changed encoding and all
    ordered same-master companion encodings.

It samples exactly Q229's projected arrays but need not release
their sparse generating tapes to the comparison. The actual
encoder sees just its assigned message and allowed setup, not
both lists. From this experiment sample (3) and the one shared
D by (229.6), then form U,U0 and every original packet answer.
They project exactly as required. Attach the complementary
fields at the common selected Y. Generate all other groups
as in the audit. Retain the supplied challenged setup and
companions without reissuing any of them. The original arrays
of all slots, including the suppressed columns, are now present
with the correct joint law. This generates new full tapes using
fresh uniform masks, not sparse witnesses for given arrays.
Outside the good-panel event use the audit's failure charge.

In particular, writing gamma for the actual smaller Boolean
gap and q for honest overflow on the smaller grid, both with
the specified default convention, the full costs before the
final convention change satisfy

    beta_pre <= 8md eta + 2m 2^(p-W) + gamma,
    q_full   <= 4md eta + 2m 2^(p-W) + q.

No additional TV losses are required. The smaller goals are
still gamma<=1/(256 C), q<=1/(1024 C), C=2^100. This proves
sufficiency with less side information than (229.5) uses.
It does not deduce a smaller gap from a larger one by dropping
part of the required final test.

## 3. Fixed dropped coordinates, only fair rectangular panels

Here is a separate choice of actual panels for the same
transfer. Use p=k+2d as above (or p=k with w resized).
For each tile take independent uniform P,Q of shapes
w by p and p by w. Use

    G=[I_p;P],       J=[I_p | Q],
    L=[P | I_w],     R=[Q;I_w].

The section always pads the **first** p rows and columns
by zeros. No rank event is possible, including P=Q=0.
The reduced input law is then simply, splitting sparse
arrays on the fixed coordinates,

    Abar=e_tail+P e_head,      Bbar=f_tail+f_head Q.           (4)

The test again needs the resulting arrays, not their sparse
inputs. The complementary coefficients are just the first p
rows of Y and the first p columns of S L Y, by (229.3).
The panels are shared over the whole invocation before any
group setup. Their distribution is now different from Q229,
so this is a different sufficient smaller problem; no transfer
of a gap for one prescribed panel law to the other is asserted.

**Ordinary installation with these panels.** For one left
lane use a W by k ordinary matrix H=[Hh;Ht], with Hh the
first p rows. If Hh does not have full column rank, return
a constant result in this one comparison. This branch is
decided by the public matrix alone. Otherwise sample P
uniformly subject to

    P Hh = Ht.

For example, for independent fair P0 and any fixed left
section B of the public columns Hh, use
P=P0+(Ht+P0 Hh)B. The added linear operation on P0 projects
uniformly onto the desired affine fiber. At each fixed good
Hh, Ht is independent fair, so after averaging Ht the matrix
P is itself fair. Equivalently, a uniformly chosen P maps
the independent columns of Hh to uniformly random columns.
No such construction touches the response. H and the
section are proof data only, not additional outputs.

Use exactly (2) with this G. On the good branch H=G Hh;
thus the independent uniform shift of coefficients in the
ordinary law is now u+Hh x. All other columns on that panel
use just P as in Section 1. The transpose construction uses
the same argument for Q. Consequently **conditional on the
good matrix event in this reduction** the two printed laws
are exactly the adjacent hybrids, including the full raw
column context. The unconditioned ordinary Boolean gap is
their gap multiplied by

    rho=product_(i=0)^(k-1) (1-2^(i-p)).

This follows by exposing uniform public columns in order.
There is no conditioned ordinary premise. For p=k+2d,
rho>=1-2^(-2d) by the union bound. Already p=k gives
rho>=1/4 by taking out the factor 1/2 and using the sum
of the remaining missing fractions. Each comparison uses
only its **one** public matrix event; it does not require
m simultaneous successes. The new estimates are

    beta_pre <= 8md eta/rho + gamma_fixed,
    q_full   <= 4md eta/rho + q_fixed.

The actual generation has no event of this kind and no rank
fallback. The ordinary endpoint is always a reduction on an
unconditional sample, not a resampling loop. The arithmetic
is bounded poly(N); e,f are dyadic on the sampled proof tapes.

The two options have the price in the audit: O(p M/W) extra
global scans for the complement, global projected dictionary
with K columns, group controls including Ubar and U0, in
total poly(n) M/T global and poly(n) T^2 batch alternatives
per subbank. In the fixed-coordinate option inclusion of the
last w coordinates is still enforced on output, even for
nonzero constants in the reduced decoder. No projection is
computed from the table at reading time. The ordinary masks
in (1)-(2) are not printed even once.

**First remaining gap.** Supply the actual reduced encoder
and compare its complete joint law on (229.1) or (4), while
paying the honest error budget on projected cells. The heads
in (4) are not available to the encoder. No comparison for
these objects, and hence no unrestricted B, is claimed.
