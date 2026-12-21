# Q204: common-weight list transfer

21 December 2026 on 146675c with direct drafts.
[Q204](../common-weight.md), [Q185](../sparse-routes.md),
[deterministic charts](q185-audit.md), [Q112](../list-reduction.md),
[Q110](../sorted-mixture.md), [Q134](../component-probes.md),
[Q109](../weak-reversible.md), [December B](../plan.md).
**Independent check: no blocking error found in Sections 1-4,
including the deterministic transfer.** This is conditional on
(204.1), not a construction of the requested learner. I use
the previous physical probe and final assembly lemmas as inputs.

Use the Q204 names. N=2^n; polynomial-bounded positive n-wire
distinct-wire NOT/CNOT/Toffoli words, rightmost acts first.
All asymptotics are eventual with K=65536, q=2^20,
Q=q^K and l=20 K **fixed**, not computational recommendations.

## 1. Uniformity over replies and expert bookkeeping

For the off-diagonal twelfth moment, the contributing equality
patterns are loopless multigraphs with even degrees. A free
edge in each component costs at most one, including for a
doubled edge, and every remaining edge can be ordered to have
one prescribed endpoint. The appropriate row or column sum is
<=1/B. There are at most six components so the cost is <=B^-6
per pattern. Conditioning on balance does not require independent
images of all labels: after charging M+1 for ideal permutation
signs the expansion only uses <=24 labels, with sum of absolute
coefficients <=1. Since B^2>=M/2 this gives
O(M^2/B^6 + M M^-5)=O(1/M) for the summed potential.
Taking the twelfth root gives gamma^2/32 for each deviation
eventually; 1/q=2^-20 < gamma^2/32=2^-17.

The shears supply independent values on distinct arguments
of each half separately by indicator interpolation. After
the first halves separate, the fresh second halves are iid;
use these very draws in the ideal iid output. Resample only
in the coupling on failure, not by asserting independence
after a distinctness conditioning. Fresh last halves couple
on the second success. The two failure costs are O(1/B);
conditioning the ideal labels distinct adds O(1/M). Stationarity
and iteration of the row diameter then give O(B^-16)<=M^-5.
The conditional expectation calculation propagates tuples,
not independent states for different starting labels. The
binary systems retain shared coefficients when half-arguments
coincide. M^24 states and even M^48 transition entries per
shear fit, as do all N M^q experts and polynomially many
coefficient choices. Monomials use a spare outside the block.

For trimming, a banned label is in the rival set with
probability q p_z, not p_z/q. The bound using p_z alone is
safe. Until either count threshold is reached, and also on
the crossing step, at least N-N/4-1-(M/4+1)N/M rows survive
both direct deletions and true-label bans. Each such row still
has >=M-M/4-2>q available alternatives, so the surviving-expert
lower bound does apply at that step. The logarithmic estimate
then rules out either threshold since B and M/B are exponential.
In particular c N/M=O_q(n) B N/M<=O_q(n) N/B, including odd d.
The mixture has both required pointwise bounds; the signed
gain loses at most 2 gamma/16. The contradiction at a tied
expert uses (eta delta-eta^2)T >=12(q+1)(n+1), more than the
initial log count. Ranking uses **never-banned** labels, not
the smaller set of surviving inputs. For an eligible x every
set of q such rivals excludes the truth and was present on
every update. This proves inclusion even under score ties.

## 2. Route price and mask

The K block sizes differ by at most one. Losing inputs in
either orientation and pulling back the inverse failures by
P gives O_(K,q)(n) N 2^(-n/(2K)). There is no need for common
rank indices at x and P(x). Since T=O_q(n), comparison of
two given scores and tie order has depth O_q(log n). Counting
all M predecessor flags by carry-save triples has O(log M)
layers of bounded depth followed by addition of O(log M)
bits and equality. For example the number of row reductions
is <=ceil(log_(3/2)(M+1))+2 at <=16 levels per reduction
as in Q109. Even ripple addition at 16 levels per bit and
the last label OR by a balanced tree fit the 2048 d budget
with room. Make the tested label's own unbanned status part
of its rank flag. The exponent in the 4^depth leaf count is
4096/K=1/16. Each leaf at this stage is an actual short word
at the same affine injection; no membership oracle is used.

For each fixed pair of concatenated ranks the heavy-fiber
omission can use the global union over the 2Q individual
maps. It costs <=2Q N/2^floor(n/4), without multiplying
the rank loss by the number of scan layers. On the remaining
uncovered mutual true edges U the deterministic chart proof
in q185-audit Section 5 uses at most 9(n-2)|U| expected
competitor incidences before masking: it ignores tags and
counts repetitions over layers. For a partially exposed
isomorphism a new difference is uniform off the exposed
image span, unless already determined, so those conditional
means are exact. After fixing both charts, use the same
affine mask on both views of each pair. The initial expected
passing-minus-incidences is at least
p |U| (1-9(n-2)p) >= p |U|/2. One- and two-edge probabilities
are affine-system counts even when the edges share one end.
All 16 tag pairs are printed. After ceil(8n^2/p) repetitions
the uncovered count is <1. This is deterministic greedy
coverage of actual public edges, not a random trial inside
the compiler.

As in Q185, at most ceil((n-2)/2) bits are enumerated per
scan layer. Copy the opposite prefix or suffix by XOR into
different enumerated positions to have full-rank affine
leaf addresses. This gives per literal word
N^(1/2+1/16+o(1))<=N^(5/8). There are poly(n) words since
Q is constant. On the retained edges the literal menu
contains the truth, and at least one forward map has that
value. Keeping every matching image once therefore works;
neither knowledge of its isolating trial nor an inverse
choice function is needed. A first-index default leaves
one to Q distinct images even on exceptions. Both losses
fit N^(1-alpha) for alpha=1/(8K).

## 3. Prefix invariant and halving

Use the **record** interface of Q112 Sections 2,7,8, with
the narrower precomposition guarantee, not a list of Q
literal permutations as in its introductory sufficient task.
The number of literal words may be polynomial in n, the
number of active distinct images per x is at most Q. At a
level-zero query after Gamma each H bit probes H Gamma
on the affine address; every literal image similarly uses
A_i Gamma. Q134 pays for the actual concatenations.
Even charging poly(n) N^(5/8) at **every** leaf before
rank unfolding gives N^(11/16+o(1)) per bit including
deduplication and default. Charging N^(1-alpha) at each
such leaf would not fit.

All recursive calls retain the first child's literal menu.
At v, tau A_i(v) and A_b^(-1) tau^(-1)(v) the precomposition
is extended by at most one of those unmasked words and an
affine word per level. There are l fixed levels. The high
block membership toggles are separate predicates, not part
of any child prefix. The choice of stored b uses the table
at generation, not an inverse of a masked function. The
polynomial menu factors in collision and reference counts
are harmless. In particular:

* With r=floor(z n/11), J=2^r, two distinct nonaligned
  slot differences from i are linearly independent over
  F2. For an aligned pair one high part suffices. This
  justifies disjointness for **all** maps off the enlarged
  poly(n) J^6 exception in Q112 Section 7.
* If h'>ceil(k/2) answers survive at a good x, every child
  C_tau has at most k-h'+1 <=ceil(k/2) images in the true
  target set and contains its actual answer. This supplies
  all slots for a stored reference. A direct survivor flag
  is an AND of J^5 tests, costing O(J^10) copies via the
  two copies per child at each commutator. There is no
  first-success cost over those maps. Other counts and
  defaults over the polynomial menu add only poly(n).
* The direct term saves z/11, the block-label table term
  z/11-z/4096, and the prefix term at least
  alpha-4z/11-z/4096, all before o(1). The miss terms
  save at least min(z/11,1-6z/11,z-5z/11). Every one
  exceeds z/12 since 0<z<=alpha/2. This also covers
  the sparse high-block reference choices after spreading.

Thus z_l=alpha/(2*12^l) works. The calls use P tau P,
not compositions with printed candidates, so the stated
s_l bound plus a fixed polynomial chart allowance suffices.
There is a fixed number of levels of polynomial fan-out,
not a growing recursion depth. At the final sort use
beta=z_l/2 in Q110's construction as in Q112 Section 6:
the selected-index comparison reads two original slots
with identity prefixes at poly(n) N^(1-z_l); J_sort^5
adds <=5 beta/16 in the exponent. The polynomial menu
fits N^(beta/1000) eventually. The conjugations and sparse
even correction therefore fit Q110. Its saving before
padding approaches beta/12800, greater than z_l/100000.
Together with deterministic choices, verification, positive
padding and the stated finite exceptions this gives the
claimed eventual length and identical words, including
unequal spellings. No conclusion of availability of (204.1)
is implied.
