# Row transfer: audit and a weaker utility requirement

20 December 2026. **Keep, conditional reduction; no blocking issue
found.** [Q45](../row-transfer.md) to SC in [array](../binary-route/array.md)
Section 1, [December B](../plan.md). The separate
[rank-drop review](transfer-checkpoint.md) also found no blocking
issue, including the sharper quadratic case. No experiments or
assessment of any premise. The following uses only the comparison
bounds in the proposed reduction. No short publisher is presumed
available as an independent assumption.

## 1. Q45 audit

* Sections 1-2: b>=n/8-1 suffices for the internal Q35 induction;
  simulation of a depth-o(n) scalar circuit at fixed row still
  has log length o(n). Use a common padded T and padded local
  syntax, also on intermediate layouts. For l=ceil(J^delta),
  N<=2^8 l^(8/delta) eventually. The polynomial stretch, enlarged
  nonuniform sizes and conversion of negligible bounds are thus
  uniform even at the short end of the range. Require H to be
  computable in bounded poly(N) by the generator and reductions;
  this does not assert an issued short evaluator.
* In (45.3) write M for the old mask. At a=0 the new mask is
  W H(t)=g H(s); at a=1 the old mask is g^(-1) H(t). Thus the
  new mask is g M in either case. The first changed factor has
  (A g)(g M)=A M, and the second has (g M)^(-1)=M^(-1) g.
  The order matters; neither calculation assumes commuting masks.
* Section 3: while introducing W the simulation uses H(t) only
  as an array, not t; removal is the converse with H(s). For
  a uniform substitute, multiplication on either side and inversion
  are bijections conditionally on the retained key. All other
  rows at that cut must use the resulting **same** W. During
  the two beta changes, the unchanged slot across the cut first
  uses the old key, then the already changed slot uses the new
  key. The other incident key can also occur beyond these slots.
  The supplied side information and independent publisher tapes
  suffice even with both originals hardwired. This includes end
  slots, for which the missing incident key is unnecessary.
* Section 4: a row flag specifies a selector **and the branch**
  giving p, with the separate column predicate enforcing its
  value. This gives exactly one selected A5 permutation even if
  the same permutation occurs on both branches. The lookup and
  commutator costs add, not multiply, inside a packed letter.
  The fixed 2500 entries and 60 permutations cost constants;
  the tree above the entry programs costs T^O(1). Since I is
  J or 2J, the exponent is h-gamma b+o(n), allowing every
  fixed xi<gamma/2. Canonically totalize any malformed output
  before packing and count it as a failure. Always perform the
  final whole-product check and equal-length fallback.

For explicit context accounting, let C bound one publisher and
its input preparation plus H evaluation, in Boolean simulation
size, and C_pack bound the deterministic packing. Take both at
bounded polynomial size in N, allowing the usual polynomial
overhead for converting time to circuit size. With one-call
external test size S it suffices to cover

    S + C_pack + poly(n) (IT(C+1) + TJ n^2)

up to polynomial overhead and hardwiring the fixed layout and
external sources. Additional fresh calls require room for their
full independent generation, including verification and fallback.
Nonuniform randomized simulations may fix the extra tapes by
averaging. No factor for the number of intermediate layouts is
needed in the **test size** of a single change.

One can slightly tighten (45.4): keep every ordinary column rounded
throughout, taking beta with this convention on the other column.
Only the currently programmed W costs rho at each introduction
or removal. Thus for path length D the one-call bound is

    D [2(eta+rho)+2 beta] + 2 I T p .

If beta uses exact uniform for the other column, replace it by
beta+2 rho here. The cost eta still includes H's own rounding.
Use unverified packed laws for the path and charge changes due to
verification only at the two ends. This proves the claimed looser
bound as well. If retaining the original single candidate per
boundary, the first beta test need only receive the **old**
changing key and the second only the **new** one, besides the
unchanged incident key and the stated public information. This
last weakening is **not** used in the next construction.

## 2. Palettes: ordinary slot failure up to 1/4 suffices

Keep Q45's comparison with both changing keys supplied, and its
fixed syntax and price. Change utility to: on each ordinary
slot type the probability that some entry or some j is wrong
is at most **1/4**. This probability includes both keys, columns
and coins, without any conditional guarantee on good keys.

Use L=ceil(128 n^2 (T+1)^4) independent candidate columns per inner
boundary, each shared across rows as before. Each row has an
independent key per candidate. Give the outer ends one candidate
each, with the prescribed absent key. At a slot invoke the
publisher with independent tapes on every pair of incident
candidates. Verify each tuple on all columns and all five states
against its actual masked table (45.2). In each row take the
lexicographically first path of passing pairs from end to end,
by ordinary layered reachability. If none exists, use a fixed
default path there. Retain the final SC verification and fallback.
We can take T>=2 by inserting blanks.

**Utility proof.** Set e=1/(8(T+1)^2). For any fixed row and slot,
the fraction of failed pairs is <=1/4+e except with probability
<=L exp(-2 L e^2). Indeed decompose the complete L by L bipartite
table into L cyclic matchings. Within a matching the L inputs
use disjoint independent candidate data, so the binary failure
indicators are independent. Apply the bounded-sum tail to each
matching and take a union bound. At an outer end the L trials
are already independent. There is no independence requirement
between matchings, different slots or different rows.

Under all these bounds let c_i be the reachable fraction at
boundary i from c_0=1. Since every pair from a reachable to an
unreachable candidate fails,

    c_(i+1) >= 1 - (1/4+e)/c_i.

The equality recursion with e=0 gives
r_i=(i+2)/(2(i+1)). On [1/2,1] the map 1-1/(4x) is increasing
and 1-Lipschitz. Thus inductively c_i>=r_i-2 i e>1/2 for
0<=i<=T; the strict margin follows from 2Te<1/(2(T+1)).
The final singleton is reached. The failure probability over
the whole package is <=ITL exp(-2 L e^2), negligible in N.
Every selected path telescopes, since both slots incident to an
internal boundary select the same mask there.

**Comparison proof.** In a fixed move, program the L columns
at the changing cut one at a time for the changed row only.
Each uses an independent pair of changing keys and (45.3).
Regenerate all other rows under the same public columns. This
costs L(eta+rho), and likewise on exit. Change each of the
first slot's <=L^2 tuples separately, then the second slot's.
During these hybrids, verify each candidate pair against its
own target. The two possible targets of a challenged publication
are **identical**, so this verification, path selection, default
and packing are one common postprocessing of the challenge.
Other invocations on the same candidate may need either key;
both are supplied. No conditional comparison on passing is
invoked. Interior hybrids need not themselves telescope. The
one-call bound becomes

    D [2 L(eta+rho) + 2 L^2 beta] + 2 ITL exp(-2 L e^2).

Use the rounded beta convention above. The test size includes
O(IT L^2) publications and their verification (polynomial in J
per publication), plus path selection and packing, still poly(N).
A chosen letter can read a bit from any of O(L) incident public
columns. Include the candidate index in its row selector. This
costs at most poly(n) L (I+J) per packed letter, hence the same
fixed saving because log L=o(n). A polynomial number of fresh
calls has the usual multiplicative gap factor.

## 3. Optional simplifications

**Single scalar entry.** It suffices to issue each requested matrix
entry separately with independent tapes and compare it with all
Q45 side information. Telescope the 2500 entries, regenerating
both types of neighboring entries from the given keys. A per-entry
ordinary failure probability <=1/10000 for the whole column
implies the palette utility bound by a union bound. No replacement
of a joint comparison by unconditioned marginal comparisons is
being made.

Even expected fraction of wrong addresses <=J^(-c) per entry for
fixed c>0 suffices: for 0<c<1 correct up to J^(1-c/2) bad
addresses by appending equality-controlled permutation ratios
in the proper order, with fixed padding. At each address take
the ratio of the required permutation to the actual **whole**
product, not an XOR of accepting bits. Markov's inequality and
a union bound give ordinary tuple failure <=2500 J^(-c/2)
eventually. Decrease c first if necessary. This adjustment is
common postprocessing since the target table is identical and
computable from the supplied data; it preserves a fixed saving
smaller than min(gamma,c/2).

**Unmarked ordinary inputs.** As a separate trade, set every ordinary
bit a=0. Require the local comparisons only from an unmarked to
a marked key, W=g H(s) H(t)^(-1), with the other incident key
unmarked. Add the reset comparison g=1 at the changed cut:
the right-boundary slot stays at an arbitrary legal B and the
left-boundary slot stays at identity. For a forward move first
apply Section 2's comparison to reach the new layout with all
candidates of the changed boundary marked in just the changed
row, and ordinary columns restored. Compare that law to the
new unmarked one by the reset comparison in reverse. This
at most doubles the per-move term and requires utility only on
ordinary unmarked inputs. It does not derive the reset comparison
from the nonidentity case. If the original two orientations are
available, no such trade is needed.

**Final verdict.** The Q45 reduction to SC and the rank-drop
construction at its stated scope check out. The positive utility
relaxation does not supply the missing short publisher or establish
its comparison; SC also retains the separate downstream handoffs
for direct B.
