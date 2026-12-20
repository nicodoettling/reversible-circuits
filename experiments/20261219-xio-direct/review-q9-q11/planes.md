# Q13 and correlated covers: internal review, 2026-12-19

**Keep both restricted results.** [Q13](../planes.md) and
[cover](../binary-route/cover.md) concern Q9's binary table at fixed H
and public layout, not the full December B compiler. The unrestricted
cover comparisons remain unresolved. No new premise is needed below.

## Q13

**Proved internally (47-121).** The displayed identifiers are constant
along their stated directions and each fiber has Q points. For x=w a
transverse line meets the plane just at the target; for x!=w a parallel
line misses it. The selected 127 lines have disjoint other points.
At most 63 outside marks spoil at most 63 votes, proving (13.1).
A single family per row per class suffices. The common feature map
includes both families, with a separate indicator for each class.
Equal B,H give identical incident bits and affine solution sets; fresh
uniform kernel shifts give the same joint law even for different plane
witnesses. Neither the plane nor a private family-dependent schedule
may be printed.

**Scope (135-158).** In the Q12 application substitute cube size Q^3,
J=I/Q^3, and define honest failure using the *outside-plane* condition
and size cap, not literally (12.1) on total load. Use one fixed rule
per cube/class for the stated invariance. The union bound Q^3 s applies
to capped data; if a rule relies on capping, totalize it and account
for honest failure without exposing private cap flags in the hybrids.
Changing plane witnesses freely is justified in the no-erasure theorem,
not for an arbitrary published erasure set.

## Cost and cuts

**Proved internally (Q13:101-119; cover:25-146).** With t=floor(m/8)
both line lookups have arity a-t+c. In Q13 sum class-masked H terms
*before* multiplying by a fixed subset of incident bits; there are
constantly many subsets of 254 names. Thus only the coefficient arm
pays Q, with log2 width <=(512d+1/8)m+O_d(1). The cover note needs no
such Q factor. Both line arms save t bits before polynomial factors
using the binary report's whole-product conversions. Both erasure
bounds use 2^(3t)s <= 3 M 2^(-5m/8) (cube rows versus block length
times square rows). This supports xi=1/(32768(d+1)) in both notes,
with fixed padding and the stated finite branches.

Every cut contains D_T, including the empty-chain convention, so retained
load is <=T-1+p=63. Clipped positive tie classes determine the chain;
identical chains couple exactly even with dyadic sampling. Otherwise
uniform overlap is h0/max(f,f'), and f<=63 gives the stated rounding
allowance in (C3). The shared-threshold bound assumes precisely adding
w to unchanged other counts. At cover:105-112 simply appending 70 to
62,10 -> 63,11 would merge the top classes; for the qualified extension
use e.g. 70,61,10 -> 70,62,11.

## Comparison simplification

**Proved reduction, not a bound on the missing comparison.** (C5) and
(C6) follow with the stated slack: outside S at most T-1 flags remain,
and p substitutions add at most p. At cover:38-41,206-211 identify
the original V coordinate by its fixed index, not "last" after extra
pairs are appended. Keep (C4) before programming, with an explicit
common over-cap dummy distinct from a legal empty cut.

**Stronger accounting (cover:150-258).** Given (C4)'s full B and H0,
[Q12:98-120](../square-switch.md) removes the need for the auxiliary
programming. Sample the primary W,theta,Z and set V=B_w+W theta+Z.
Leave any auxiliary pairs uniform. Regenerate other squares' cuts from
their supplied ordinary rows. Use the supplied selected cut, compute
the line tables from B, and sample independent uniform solutions to
the retained row images by elimination, storing B on erasures. Both
endpoint cuts are valid for their own representations, so these fibers
exist and give exactly their respective published laws. The test
needs neither a representation of any selected-square row nor a
single cut valid for both endpoints. Respect the common dummy and
charge the selected old/new overflows separately as in Q9.

Thus beta <= delta_p before overflows, without the 2(p-1) eps_L term
or auxiliary pairs. Even all selected-square tuples can be omitted
from the comparison context if B, H0, the other squares' inputs and
all required public context remain; the actual counts still omit
only w on the right. This last variant has its own averaged gap.
No small gap is proved. Q9's other independent black-box comparisons
and verification obligations remain separate.
