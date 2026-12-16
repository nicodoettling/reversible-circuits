# Escaping the component trap

**Verdict — promote the scoped author arguments for review.** There is
a reversible, bounded-work construction at every prescribed rational
mean, with an explicit length law. A single fixed-length kernel now
has a computable guarantee at every length. Its mixing time is still
superpolynomial on some lengths. The original adjacent walk itself
has two new worst-case polynomial ranges. All proofs here are from
one research session and await independent review.

See the [claim ledger](claim-ledger.md), [replay manifest](run_manifest.md),
[changed files](changed-files.md) and
[manuscript](../../papers/transposition_identity_samplers/main.pdf),
Sections 27–34. The prefix of a word is written on the left and
permutations act rightmost first. Edges in code use zero-based labels.
Fix explicit degree N≥2, d=N(N−1)/2 and ordered lists of transpositions.
The main target is uniform on the **whole** identity fiber of length m.
Odd lengths are impossible, length zero is empty, length two is a doubled
uniform edge and at N=2 each even length has a single word. Conditional
length uniformity and uniformity over a finite union are different targets.

## Where the fixed-length guarantee applies

Put F=N^(2/3)(ln N)^(4/3), c₀≈0.218395116, c_*≈0.308333375,
ℓ=ceil(log₂(N+1)), H_j the j-th harmonic number. The coefficients in
asymptotic regimes are fixed. Endpoints at the critical constants
require separate statements. All polynomial claims are in explicit
N and m (also log inverse TV error for mixing), potentially exponential
in the wire count log₂ N.

| Kernel or draw | Proved range | Cost and guarantee |
|---|---|---|
| Adjacent pair | Even m≤c N^(3/8)(ln N)^(1/4) for a sufficiently small absolute c | Polynomial worst-case mixing. The dyadic step uses O(log(N+m)) worst-case bit work |
| Adjacent pair | m≥32768Nℓ, all feasible products | Gap at least c m^−54. Same order for feasible fixed widths and the project mixture |
| Exact global refresh | Even m≤c F for any c<c_* with c positive | Expected polynomial bit work. The default fixed walk refreshes with probability at least 1/8 eventually |
| Exact global refresh | m≥min(8Nℓ, N H_N + 40N H_ceil(H_N), N H_N + 4000000N), all feasible products | Expected polynomial bit work. Fixed identity walk refreshes with probability 1/4 |
| Same fixed walk throughout | Every even m | TV at step j is bounded by (1−p)^j. In the gap between the easy ranges, 1/p≤poly(N,m) exp(O(√(m/ln N))) |

**How to run the fixed walk.** [Section 34](../../papers/transposition_identity_samplers/sections/fixed_budget.tex)
and [fixed.py](fixed.py) hold with probability 1/2, spend 1/4 on the
dyadic fixed pair kernel including its own holds, and spend 1/4 on a
test of b fair bits. All zeros trigger a fresh, independent uniform
word. Otherwise hold. The success probability p=2^(−2−b) is computed
once from N,m. There is no search for a trap in the current word.
Below the long threshold, the scalar connected counts give the exact
law of V, the largest component vertex count. For P(j) the integer
partition number, set b=ceil(log₂ E) with E the uniform expectation
of ceil((P(V)/(N+m+2))^4). A successful draw chooses the component
profile at its true weight. To decode one component, remove the last
gate. Its prefix is connected or splits into two parts distinguished
by the endpoints of that gate. Enumerating allocations of whole cycles
of the prefix product counts each ordered word once. In the long range
use the direct sampler and b=0.

This costs polynomial expected work per transition from **every** input.
A successful call can take superpolynomial time and space. After setup,
an additional polynomial thinning gives logarithmic *expected* work
with a polynomial loss in steps. It gives no worst-case work bound.
The exponent in the intermediate estimate comes from an exponential
tail past V=Cm/ln N, proved via the bound (TC.4) on greedy positions and
an exponential series with reused labels. For m~cF, c>c_*, large
components occur with appreciable probability. Then 1/p grows at least
as exp(Ω(√(m/ln m))) and the pair branch has exponentially small flow
through the cut below. This actually rules out polynomial mixing of
this rule there. At (12,16) the finite certificate p is 1/4 and at
(24,20) it is 1/8.

**Why literal pairs work at both ends.** Half hold, otherwise redraw
a uniformly chosen nonwrapping adjacent pair uniformly at its product.
In [Section 28](../../papers/transposition_identity_samplers/sections/cut_preparation.tex)
two particles starting together separate and meet again, exposing a
square in a long arbitrary list. A newly colored crossing edge can be
carried through a block deficient on one prescribed cut. The reverse
probabilities 3/4 and 1/4 control column sums via scores +1 and −4.
Repeating a contracting passage, stopping and symmetrizing gives a
stationary operation. Choose the cut from the already frozen prefix.
The uniform suffix law survives for every fixed auxiliary string,
which is the density estimate required by the marked-tape proof in
Section 24. This removes its exceptional starting words at sufficiently
large constant times N ln N. The cut is only used in the proof.
No component monitor is required at runtime.

In [Section 30](../../papers/transposition_identity_samplers/sections/sparse_pair_paths.tex)
the same two-particle idea on an identity list gives total collision
mass at least a constant divided by its number of labels. A successful
passage can release a doubled edge into two fresh labels. The weighted
reverse calculation (SP.5) treats the loss of one old label by tracking
a particle backwards. The final set of disjoint doubled edges has
many destinations and can be mixed by label and slot permutations.
These arguments also transfer to the project mixture using an active
width uniform among feasible members of {3,4,5}, for m≥4.

**Other global moves.** [Section 33](../../papers/transposition_identity_samplers/sections/fast_refresh.tex)
uses both crossing orientations, overlapping candidate seeds with one
canonical winner, and reverse tracking of a small tuple of survivors.
The tilted survivor law pays for a table exponential in the tuple size
in expectation. Every valid output has the same trial weight, including
the exceptional branches. The last theorem in that section gives **N ln N + O(N)**.
It tilts the first f actual swaps by B(x), a weighted count of the
subsets preserved by the residual product x. The pointwise estimate
and bounded second moment in (FR.6) make the exceptional suffix
affordable. The late pure death chain admits an explicit factorial
eigenfunction. Different bounds on small and large survivor counts
avoid accumulating a fixed relative loss at each step. The asymptotic
constants are large. The earlier finite thresholds remain useful.
The small tests use reduced schedules or the finite fallback.

The one additional representation-theoretic input is the inductive
Pieri formula in [Snowden, Section 2.2, p. 15](https://websites.umich.edu/~asnowden/msri19/course.pdf#page=15).
Its horizontal strips give the character estimate for the weighted
subsets. It concerns induction over complex symmetric-group modules.
The trace is invariant under the reversal of a permutation by inversion.

[Section 32](../../papers/transposition_identity_samplers/sections/tree_correction.tex)
counts completions to one full cycle via a degree v−1 determinant.
It gives exact polynomial expected sampling for any prescribed full
cycle from the identity, at every feasible length. This permits an
always-valid tree proposal on connected identity words. Its bias is
the number of slot-distinguished spanning trees. Proposing each
component this way after an exact profile draw gives ratio L in (TC.5).
Hold with probability 1/2 and otherwise accept the independent candidate
y with probability min(1,L(x)/L(y)). The gap is exactly min L/2 on a
nonsingleton. A doubled star gives an exponential trap. This rejects the
standalone corrected jump, leaving mixtures with other moves open.

## What changing the length buys

**Uniform across all words up to an even cap R.**
[Section 27](../../papers/transposition_identity_samplers/sections/length_edits.tex)
and [stack.py](stack.py) use 1/2 hold, 1/4 dyadic pair,
1/8 push and 1/8 pop. For a push, sample two independent integers
below D, the next power of two covering N, and append the edge twice
only for ordered valid labels i<j<N. A pop removes an equal terminal
pair with probability 1/D² conditional on that branch. Both directions
of each push thus have weight 1/(8D²). Impossible actions hold.
The pair branch rounds each nonwrapping bond and each spelling count
up to a power of two and holds on excess. Equal pairs use the same
two-label proposal as pushes. In fixed mode push and pop become holds.
With preallocated slots, the step uses O(log(N+R)) worst-case bit work.
Padding to the top by a fixed square proves the two-way gap comparison
(LE.1). For N≥3 the top has mass at least 1−1/d. This relaxation
inherits the difficulty at its cap.

**Obstruction to a small number of gate changes.** At any even m~cF,
c>c₀, for the fixed or uniform capped target, even η(c)m deletions and
as many insertions per step for small η(c)>0 require exp(Ω(m))
worst-case steps. Reordering survivors and a common relabeling are
allowed. The number of gates outside isolated doubled edges changes
by at most six times the edit budget. Its count rate (LE.4) has two
peaks separated by a valley. The smaller side can be rare and still
obstruct worst-case mixing. In particular between c₀ and c_* the
global refresh is fast and every sufficiently small fractional edit
is slow.

For **any** length law uniform conditional on length, with finite mean
μ satisfying liminf μ/F≥c_* and μ≤ρN for fixed ρ<1/3, even a small
constant times √N/ln N edits requires exp(Ω(√N)) worst-case steps.
For μ=O(F) here the two scales improve to order F and exp(Ω(F)).
See [Section 31](../../papers/transposition_identity_samplers/sections/linear_length_cap.tex)
for (LL.4) between these regimes. The proof combines a cap on component
size and a total length cutoff. Exact conditioned Poisson counts give
the explicit linear coefficient. There is no claimed transition at
1/3. These bounds cover stationary nonreversible and auxiliary walks
with the same restriction on the displayed word. Only a finite mean is
needed, strengthening the tentative condition in [checkpoint.md](checkpoint.md).

**A reversible way around the edit restriction.**
[Section 29](../../papers/transposition_identity_samplers/sections/mean_replicas.tex)
and [replicas.py](replicas.py) keep three independent word buffers.
For positive rational μ, take an even cap V≥max(32768Nℓ,2μ).
Use a low even a<μ (0 or 2 suffice), a uniform word at V and the
uniform stack through V. Independent registers I,J are uniform below
V, B is fair, and a flag is on with probability q=2(μ−a)/(V−a).
Off displays the low word. On with I<a displays the top word.
Otherwise display the stack of length r if B=1. For B=0 display the
top if J≥r and empty otherwise. This last pair of branches averages
V/2 for each r. Hence the mean is exactly μ. Every even length through
V has positive probability and its conditional law is exactly uniform.

Hold with probability 1/2 and otherwise choose uniformly among the
seven factors and another hold. The flag is a reversible path on
dyadic weights of adjacent ratio one or two. Each update uses three
fair bits. The product chain mixes in polynomially many steps in
N,V, the rational bit size b and log inverse error. After polynomial
setup, each step costs O(log(N+V+b)) worst-case bit work on preallocated
random-access memory. The observed word can switch buffers in a single
step. Its process alone need not be Markov and copying it costs linear
output time. The Python lists have amortized append cost.

This solves a prescribed-mean relaxation with an explicit caveat.
At linear means and V of order N ln N most answers have length a.
For μ~c_*F the optional reversible sparse decoder in Section 29 gives
mean absolute deviation o(μ) by taking a close to μ. Its circuit is
a proof construction. The reference code uses pair steps at a.
Mean zero always returns the empty word.

## Reproduction and verdicts

Run in this directory with Python 3.14.4. The example uses deterministic
seeds for reproducibility. The direct draw is exact under ideal random
bits. A single Markov step illustrates the interface only.

```python
from fractions import Fraction
from random import Random
from fixed import FixedWalk
from replicas import ReplicaWalk
from stack import stack_step

rng = Random(71)
walk = FixedWalk(12, 16)
assert walk.refresh_probability == Fraction(1, 4)
sample = walk.draw(rng)
next_word = walk.step(rng)
stack = []
stack_step(stack, 4, 6, rng)
aux = ReplicaWalk(3, Fraction(8, 3))
view = aux.step(rng)
```

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
|---|---|---|---|---|---|
| Push/pop and pairs | Uniform bounded union | Yes | Yes, including lengths | Full dyadic rows through S4 cap 6, 4063 words | promote |
| Adjacent pair paths | Full fixed fiber | Yes | Yes through recoloring | Reverse columns, collision paths, adaptive sweep invariance | promote in two ranges |
| Buffer display | Prescribed mean, conditional uniform | Yes | Yes | Exact selectors, product laws including S4 cap 6, abstract clock graphs | promote with length caveat |
| Tree proposal with correction | Connected or global fixed | Yes | Global yes | 30720 codes on 2880 connected S4 words of length 6, gap 3/8 | reject as standalone fast walk |
| Long independent draw | Full fixed product | Yes for identity endpoint | Yes | S4 length 6 compact trial mass 1/72000 per word, also nonidentity tests and five linear-slack trials | promote in stated range |
| Budgeted refresh | Full fixed identity | Yes | Yes | Global decoder bijection through S5 length 6, 20860 words | keep the certificate, reject all-length polynomial claim |

Full word-law comparisons imply the corresponding prefix cycle,
position, gate multiplicity, repeat, weighted support and window-product
marginals. Seeded runs test the implementation only. The new proofs
are analytical. Finite tests cannot establish their asymptotic rates.

**First open step.** Replace the partition table by an exact connected
identity decoder whose expected work, averaged over the true profile,
is polynomial in N,m throughout the intermediate interval. This would
suffice for an independent global refresh and would avoid any assumption
about the starting word. A count for the scalar total alone leaves
the conditional decoding problem open.
