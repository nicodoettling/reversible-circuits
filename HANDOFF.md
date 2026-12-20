# Handoff: Random Reversible Identity Circuits and Symmetric-Group Hardness

## Reconnecting a forest of circuits (2026-12-17)

**Author proof conditional on the Section 36 connected correspondence.
Independent review remains pending.**
[Section 39](papers/transposition_identity_samplers/sections/forest_splice.tex)
· [proof](experiments/20261217-140048-forest-splice/proof.pdf)
· [walk and tests](experiments/20261217-140048-forest-splice/report.md)
· [interactive example](experiments/20261217-140048-forest-splice/explore.html).

[The elementary fold](experiments/20261217-140048-forest-splice/fold.py)
in Proposition 39.4 is independent of Section 36. Insert a wire on a
pair's first slot and release it on the second. The half-lazy fold moves
from three isolated pairs to a connected circuit with probability 1/2
at N=m=6. It is reversible but fixes many words. See the exact
[flow checks](experiments/20261217-140048-forest-splice/fold.jsonl).

Two shuffles of wires and times feed a forest of smaller circuits. Reassign
their bundles to change many components with one decision. On ordinary
words, open the assembly conditionally, refresh one group of settings,
then reassemble. For N at least 3 and positive even m the gap is at least
1/(8m), at expected polynomial bit cost in m and log N per step.
The other chain stores individual instructions, including dormant settings.
Worst-case steps cost O(log(N+m)) bit work with random access. Setup,
storage, mixing and readout are polynomial. Exit from every smaller union
of isolated-pair and used-name profiles has probability at least 1/16
on words and 1/128 on the stored instructions. Both moves can affect many
displayed gates. Check the conditional exposure and seek faster access to
an individual gate, starting with the minimum connected case.

## Fast mixing on a single implicit word (2026-12-17)

**Author proof conditional on the connected construction of Section 36.
Independent review remains pending.**
[Section 38](papers/transposition_identity_samplers/sections/implicit_cursor.tex)
· [standalone proof](experiments/20261217-131323-implicit-single-code/proof.pdf)
· [walk and tests](experiments/20261217-131323-implicit-single-code/report.md)
· [interactive trajectory](experiments/20261217-131323-implicit-single-code/trace.html).

- The walk holds one valid rank at all times. A leading digit and
  one cursor digit can change on each move. For all even m, the
  persistent version mixes from any legal state in O(m log(1/error))
  steps. A reversible version takes O(m² log(1/error)). An observable
  stopping rule gives an exact uniform word in expected O(m) or
  O(m²) steps respectively. Each move costs O(log(N+m)) bit work.
- Recycle a register of size Q! 2^(3m/2) for Q=min(N,m). Only
  ancestor sizes occupy factors while processing a child. Undo
  siblings in reverse. This reduces the code to O(m log N) bits.
  See (IC.1–3). The connected input is (IC.2).
- Group by isolated doubled edges and used vertices. The leading
  digit gives at least 1/20 one-step escape from every state on any
  smaller union of these profiles. In particular the earlier cuts
  can be crossed by changing many implicit gates. The obstruction
  to small literal edits remains. The optional profile index also
  gives O(log(N+m)) bit work per update and query after polynomial
  preprocessing.
- Setup and full decoding still take polynomial time in m and log N.
  A short read of an arbitrary gate is open. The Section 36 walk
  below keeps a materialized word available. The new implementation
  calls its marked conversion only for encoding and readout.
  Audit the passage certificate (IC.6), phase mixing (IC.7), and
  the new use of the shared register.

## Adjacent pairs below the two-thirds exponent (2026-12-17)

**Author proof, independent review pending.**
[Section 37](papers/transposition_identity_samplers/sections/local_cycle_cuts.tex),
[standalone PDF](experiments/20261217-124821-local-cycle-cuts/proof.pdf),
[implementation and checks](experiments/20261217-124821-local-cycle-cuts/report.md).
The full ordered identity fiber uses all transpositions, rightmost first.

- Theorem 37.1 improves the short range of Section 30. At every
  fixed positive delta and large N, even m up to N^(2/3-delta)
  admits worst-start polynomial mixing of the ordinary half-lazy
  adjacent-pair heat bath. See (LCu.1) for the stronger uniform range.
  The mixing bound is polynomial in N, m and log(1/error).
  The dyadic implementation uses O(log(N+m)) bit work per update.
  No global proposals, tables or second word enter the dynamics.
- The proof allows four-letter components on three labels in
  the meeting set. Separate label losses before bounding the tail
  of the random trajectories in (LCu.6). Rewrite cycles on their
  original slots. Randomizing the order of the output forest pays
  for the possible input orders. Audit the inverse counts in
  (LCu.7–8) and the concentration of path visits first.
- Proposition 37.2 bounds the gain from any stationary reweighting
  by 4(m-1) on every cut for this family of moves. Section 27
  still gives an exponential worst-start obstruction near
  c N^(2/3)(ln N)^(4/3) above its stated constant, even with
  more edits per step. The short and long positive ranges are
  separate. The all-length lift below can change the full display.
- Proposition 37.5 computes exact stationary flow for any union of
  levels of the isolated-pair count. At N=100, m=20 the best such
  cut groups 0 through 5 with 7. A threshold misses it. This
  diagnostic cannot rule out a worse cut within a level.

## Exact uniform words and a reversible lift for all even lengths (2026-12-17)

**Author proof, pending independent review.**
[Theorem 36.1](papers/transposition_identity_samplers/sections/all_length.tex),
[standalone PDF](experiments/20261216-224903-all-length/proof.pdf),
[tests and sampler](experiments/20261216-224903-all-length/report.md).
The identity target uses all transpositions, rightmost factor first.
Every even m and N at least two are covered, including disconnected
words and the empty word. Odd lengths are infeasible.

- Marked cycle graphs give a positive bijection removing one label
  from a connected word. Each smaller component has tagged holds.
  The critical point is preserving the marked cycles and the union
  of the paths in (AL.3). This proves the count recurrence and
  supplies an inverse constructing the actual word.
- Every word gets equally many integer codes. Fewer than two trials
  suffice in expectation. Omitting isolates at the top assembly makes
  expected bit time polynomial in m and log N. The executable sampler
  is sample.py in the linked experiment. Both code directions are tested.
- Worst-start mixing of a half-lazy reversible lift is polynomial in m,
  log N and log(1/error). Each step takes constant local tape work,
  or O(log(N+m)) bit work with random access. A full clock passage
  refreshes all working bits. Scoring only the step just after arrival
  gives an exactly uniform word in fewer than eight attempts on average.
  Polynomial setup and storage are required. The general reversible compilation is a proof
  construction. The clock interpreter is tested on small programs.
- A switch can replace every displayed gate. Sections 27 and 31 still
  rule out universal fast mixing for small literal edit budgets.
  The new proof concerns identity endpoints. Retain the distinct
  general-product guarantees of Sections 33 and 35.

The historical all-length gap below is addressed by this construction.
The next review should check the surplus choices in Lemma 36.3,
the variable radices in (AL.5) and the clock comparison including the
selector in (AL.7). The older AGENTS.md summary predates the later
positive regimes and obstructions.

## Strict logarithmic work at fixed length (2026-12-16)

**Author proof, pending independent review.**
[Section 35](papers/transposition_identity_samplers/sections/logarithmic_walk.tex)
and [verification report](experiments/20261216-220035-logarithmic-walk/report.md).
The stationary display is exactly uniform over ordered identity words
of each fixed even length m. The reversible lift and a separate directed
lift use polynomial random-access space, with worst-case O(log(N+m))
bit work per step. This is O(log N) for polynomial m. An entire prepared
word can replace the display in one pointer switch.

- Worst-start mixing is polynomial in explicit N,m and log(1/error)
  below the sparse threshold with fixed slack in (LR.1) and from
  M_N <= (7/2)N ln N + O(N ln ln N) onwards. The latter covers every
  prescribed endpoint of feasible parity. Sorted transfers allocate
  rank intervals even to histories that retain many separate groups.
  Section 33 has a better length threshold for expected cost.
- The intermediate bound is poly(N,m) exp(O(sqrt(m/ln N))) at fixed
  accuracy. The padded tail and polynomial-space connected counts
  are both needed. Fast mixing throughout this range is open.
- Programs implement both full decoders and the clock operations.
  The serial directed long walk runs directly with fixed-size limbs.
  The tiny circuit compiler is for tests only. General circuit
  generation and the space-efficient traversal are proved constructions.
  Preserve the literal edit lower bounds in Sections 27 and 31.

## Fixed-length guarantees and gate edits (2026-12-16)

**Proved by single-session author arguments, pending independent review.**
[Report, code and exact checks](experiments/20261216-133428-gate-edits/report.md)
and Sections 27–34 of the manuscript. These supersede the earlier
frontier paragraphs below at the scopes given here. All products act
rightmost first. Time is polynomial in explicit degree N and gate
length m where claimed. Put F=N^(2/3)(ln N)^(4/3).

- [One fixed walk](papers/transposition_identity_samplers/sections/fixed_budget.tex)
  has exact uniform stationary law and TV bound (1-p)^j after j steps
  for a computable p. Expected work per step is polynomial from
  every input and can be thinned to logarithmic at polynomial cost
  in steps. At even m<=cF for every fixed c<c_* about 0.308333,
  p>=1/8 eventually. The [long sampler](papers/transposition_identity_samplers/sections/fast_refresh.tex)
  handles every feasible product at m>=N ln N+O(N)
  by a tilted prefix and a two-rate survivor bound. The explicit
  linear allowance has a large constant, so retain the earlier
  finite thresholds. There p=1/4. The intermediate
  inverse probability is at most exp(O(sqrt(m/ln N))) times a
  polynomial. It is superpolynomial on the transition scale above
  c_*. Individual successful calls can require large tables.
- [Cut preparation](papers/transposition_identity_samplers/sections/cut_preparation.tex)
  gives the original half-lazy pairs, feasible fixed widths and
  {3,4,5} a worst-case gap >= c m^-54 from
  m>=32768 N ceil(log2(N+1)), all feasible endpoints. A stationary
  suffix operation targets the current marked cut. At short even
  identity lengths the [weighted release comparison](papers/transposition_identity_samplers/sections/sparse_pair_paths.tex)
  proves polynomial mixing up to c N^(3/8)(ln N)^(1/4) for small
  absolute c. Dyadic pair steps take logarithmic worst-case work.
  Prior most-starts and exceptional-start questions at order N ln N
  are resolved at a sufficiently large constant. The particular
  smaller base length from the reductions is still open.
- [Push and pop](papers/transposition_identity_samplers/sections/length_edits.tex)
  preserve uniformity over every word through an even cap, including
  empty. Mixing transfers both ways up to polynomial factors from
  pairs at the cap. For fixed or uniform capped m~cF at any fixed
  c>0.218395116... small fractional edits are exponentially slow.
  [The variable-length obstruction](papers/transposition_identity_samplers/sections/linear_length_cap.tex)
  includes any stationary lift uniform conditional on length, with
  finite mean mu, liminf mu/F>=c_* and mu<=rho N for fixed rho<1/3.
  See (LL.4) for the scaled budget. At linear means even an order
  sqrt(N)/ln N edit budget with small constant fails. No tail
  hypothesis is needed. This concerns actual gate edits.
- [The prescribed-mean walk](papers/transposition_identity_samplers/sections/mean_replicas.tex)
  has worst-case logarithmic work per step after polynomial setup.
  For any positive rational mean it has full even support through a
  specified finite cap and exact conditional uniformity. The reversible
  state contains multiple buffers. The display can change all gates.
  Linear means can give mostly short words. The optional sparse rank
  circuit for better concentration near balance is a proof construction.
- [Full-cycle completions](papers/transposition_identity_samplers/sections/tree_correction.tex)
  give exact sampling at every feasible length for a prescribed
  full cycle. Accepting every spanning-tree subset instead of only
  greedy positions produces a tree-count bias. Its exact independent
  Metropolis correction is exponentially slow from a doubled star.

**Unresolved.** Seek a polynomial-cost connected decoder in place
of the partition table in (FB.3), with a bound on its average over
actual component sizes. Controlling typical starts does not suffice.
The [integration receipt](notes/project-map/integration-2026-12-16-gate-edits.md)
records the evidence and inherited drift. The older conditional
irreducibility language in AGENTS.md predates constructive connectivity.


## Sparse global refresh and prescribed mean length (2026-12-16)

**Proved by single-session author arguments, pending independent review.**
[Section 26](papers/transposition_identity_samplers/sections/length_refresh.tex)
and the [implementation and checks](experiments/20261216-130439-length-refresh/report.md)
use ordered transposition words, rightmost-first product and explicit N,m.
The unreconciled October sampler remains provisional. The new proposal
has a different proof and uses code rejection with empty slots in the
index range. It uses no unproved connected mixing hypothesis.

- For every fixed c<c_* about 0.30833 the uniform fixed-length identity
  law has an exact sampler in expected polynomial bit time for even
  m<=c N^(2/3)(ln N)^(4/3). A single polynomial-work attempt is a
  uniform refresh with probability Z/2^ceil(log2 M), otherwise a hold.
  This probability is at least (1-o(1))/2 in that range. The modified
  walk keeps a half hold and quarter pair heat bath, giving worst-case
  O(1+log(1/epsilon)) mixing in completed steps.
- On the scale f=N^(2/3)(ln N)^(4/3), the balanced obstruction is at
  m~c_* f. For m~c f at fixed c>c_* and on that balanced family the
  global code itself is slow. An upper code estimate and two matching
  spanning-tree half-words give the same leading exponent. The greedy
  positions then force exponentially many wasted indices in the large
  component. The threshold concerns this proposal and the cap event.
  Fixed all-length polynomial sampling remains open.
- At any rational mean the bounded rule samples exactly, uniformly
  conditional on length, in expected polynomial bit time. Its
  quarter-refresh walk has TV <= (3/4)^u. At the balanced family the
  mean absolute deviation is o(m). At linear means draws are usually
  much shorter. The missing lengths have exponentially small total
  mass. Uncapped maximum entropy instead puts almost all probability
  on the empty word for polynomial means. This revises the historical
  Gibbs question below without changing the fixed-length target.
- Thinning gives expected logarithmic step work on a mutable word
  at polynomial cost in steps. A buffered sparse implementation also
  gives a worst-case logarithmic microstep with auxiliary memory.
  A buffer swap can change every gate. The supplied Python reference
  implements the high-level kernels. Its tuple copies have extra cost.

Next check the matching constants in (LR.7)-(LR.8), the early-tail
restriction (LR.9), and the entropy law's suppressed middle (LR.12).
For fixed targets, seek a connected sampler when t gates use order
t/log t labels and control the total cost of the other components.
The [integration receipt](notes/project-map/integration-2026-12-16-length-refresh.md)
retains prior map drift. Older statements in AGENTS.md predate the
constructive pair connectivity proof and current quantitative results.

## Can a reversible move escape the trap? (2026-12-16)

**Proved by single-session author arguments, pending referee review.**
[Section 25](papers/transposition_identity_samplers/sections/targeted_jumps.tex)
adds two separate moves. The obstruction in Section 24 already permits
state-dependent weights and nonreversibility. A change to the set of
possible transitions is essential. Both new kernels have a half hold
and retain active pair updates with probability 1/4. The project active
{3,4,5} rule can replace pairs with the stated edit budget adjustment.

- **Rare component trap.** For uniform identity words, freeze complete
  components until a batch of at most L positions remains. A reversible
  jump trades the capped side for a larger set of destinations. The
  scatter branch exits that destination set. If all capped inputs are
  eligible and pass D>=M, first exit from the cap takes at most eight
  steps in expectation and every subset of the cap plus destinations
  has escape at least 1/32 for fixed priority. This holds asymptotically
  for L the even ceiling of C N^(2/3)(log N)^(4/3), L<=m<=N even,
  component limit 2K with 1<=K<=eta L. Under stationarity the chance
  of changing more than two slots with the pair version is exp(-Omega(L)).
  This counts edits. Computing the selection test still takes work.
- **Unresolved sparse gap and proved limitation.** Contract successful
  batches as in Section 25.2. The projected gap is within a factor 26
  of the original augmented gap. Its polynomial lower bound is open.
  At the balanced family of Theorem 24.4 these two destination choices
  are exponentially rare for any macroscopic batch, so even this
  augmentation remains exponentially slow there. A replacement needs
  appreciable stationary mass on both sides.
- **Long words.** For all feasible endpoints the symmetric randomized
  flag gives a worst-case gap >= c/(m^17 d^14) at
  C N log(N+1)<=ell<=m/2, d=binom(N,2), N>=3. Its fixed-prefix
  completion trial is called with probability O(exp(-c ell/N)) under
  stationarity. Use exactly one unnormalized attempt on a positive
  test. Repeating to success would change the reverse probabilities.
  Worst-case mixing of the unmodified local chain at this length is open.

[Report, code and exact checks](experiments/20261216-114740-reversible-cap-jump/report.md).
The [map receipt](notes/project-map/integration-2026-12-16-targeted-jumps.md)
preserves pre-existing drift. The earlier conditional irreducibility
description in AGENTS.md predates the constructive all-endpoint proof.

## How small can the heat-bath window be? (2026-12-16)

**Proved by single-session author arguments, pending referee review.**
[Section 24](papers/transposition_identity_samplers/sections/marked_windows.tex)
uses rightmost-first products, a half hold, uniform nonwrapping start
and exact same-product refresh. For every feasible endpoint, N>=3,
the conclusions include every fixed choice of width 2 through m and
the project K345 mixture. For identity take even m.

- **Worst case.** At m>=C N^(3/2) sqrt(log N), gap >= c/(m^11 d^14),
  d=binom(N,2). Pairs alone have gap >= c/(m^10 d^14). This lowers
  the sufficient length by order sqrt(N)/(log N)^(3/2). The previous
  quantitative bounds remain available on their own ranges.
- **Most starts.** At m>=C N log(N/epsilon), at least a 1-epsilon
  fraction of individual words have TV <= epsilon after
  O(m^17 d^14 (m log d+log(1/epsilon))) steps. This reaches the
  N log N scale at fixed inverse-polynomial error. The exceptional
  set matters for the unresolved worst-case base question.
- **All lengths.** For every sufficiently large N there is an even
  m of order N^(2/3)(log N)^(4/3) at which even delta m changed slots
  per step force exp(Omega(m)) worst-case time. A balanced family
  also gives slowness from almost every start. Thus a logarithmic
  window cannot work uniformly in m. The existing O(N log N) ideal
  all-length upper bound remains.

A complete marking record decodes to any product. Check the release of
the first record in (MW.6) before fixing the second block's erased length.
The first open step is a polynomial-density preparation with polynomial
success probability from every word at the base length. The earlier
barrier on constant maps of independent placements remains valid.
See the [report](experiments/20261216-105420-marked-window-mixing/report.md)
and [claim ledger](experiments/20261216-105420-marked-window-mixing/claim-ledger.md).
Earlier entries retain their dated scope.

## Uniform positions at linear target length (2026-12-15)

**Proved by a single-session author argument, pending external review.**
The target in [Section 23](papers/transposition_identity_samplers/sections/uniform_positions.tex)
is uniform on increasing m-position sets spelling identity on each given
host. Multiple occurrences of the same word count separately. Theorem
23.1 is exact on every host, including reporting no witness. On uniform
identity hosts and positive even m=Theta(N), expected bit time is
exp(O((N log N)^(2/3))) for M=N^2 m and exp(O(sqrt(N) log N)) for
M=N^3 m. Exceptional hosts can cost much more.

Theorem 23.2 uses at most N^2 independent short uniform identities
and polynomial additional work. Except on a superpolynomially small
host fraction, conditional on success it has superpolynomially small
position TV at M=N^2 m and is exact at M=N^3 m. The exception is not
certified per input. The new short-word source takes exp(O(sqrt(N/log N)))
expected bit time at m=Theta(N) by sampling support size and deferring
rare tables. This remains the cost of the full faster method. No
polynomial linear-length sampler or local mixing improvement follows.

Lemma 23.3 sharpens the TV for the resulting word averaged over hosts
to O(log^4(N) m^2/(sqrt(N) M)) at both schedules. Check the disjoint
edges in the common positions, the exact correction products and the
rare factorial fallback. See the [report](experiments/20261215-220640-uniform-linear-subsequences/report.md),
[reference implementations](experiments/20261215-220640-uniform-linear-subsequences/positions.py)
and [claim ledger](experiments/20261215-220640-uniform-linear-subsequences/claim-ledger.md).
Earlier entries retain their dated scope.

## Short identities from long hosts and exact direct sampling (2026-12-15)

**Proved in a single-session author argument, pending external review.**
Write L=ceil(log2(N+1)), B=8NL and d=binom(N,2). For N>=2 and
m>=B the [new proof](papers/transposition_identity_samplers/sections/short_identity_extraction.tex)
gives an exact uniform sampler at every endpoint of sign (-1)^m in
expected polynomial bit time in N,m. It hides partners of marked
insertions, samples a compatible tail and tests the swap count only
after recovering the prefix. Rare fallback paths can be expensive.
This reduces the sufficient order for fixed-accuracy direct sampling by
a factor of N over the earlier rank recursion and adds exactness.
It implements the growing-window refresh for m>=B. The local pair and
K345 mixing questions below remain separate.

For even m>=B, from a uniform identity host of even length M>=m+2dB,
Theorem 22.2 returns literal increasing indices with probability at
least 1/24. The successful law is exactly uniform and keeps the first
m-B gates. For TV error delta<1/24 on the host the output TV is at most
24 delta. Use fresh hosts for retries. Simply concatenating short
identities forces all joins and does not supply the required law.

At even 2<=m<=N and M>=N^2 m, Theorem 22.3 gives vanishing error
for uniform choice among all successful sets of positions. Efficient
selection remains open. Proposition 22.6 shows why a few large chunks
fail at linear m. The existing sparse sampler can be transferred with
unchanged error, and any general exact extractor with a freely chosen
polynomial host of length at least B would yield a direct sampler.
The gap between sparse and N log N remains. See the [audit](experiments/20261215-184458-short-identity-extraction/report.md)
and [claim ledger](experiments/20261215-184458-short-identity-extraction/claim-ledger.md).
Review the assignment bijection and the midpoint cost test first.
Prior dated entries retain their original scope.

## All-endpoint local mixing below quadratic length (2026-12-15)

**Proved in a new single-session author argument, pending external review.**
For N>=3, m>=B N^2/log N and every product of sign (-1)^m, the unchanged
half-lazy pair and K345 kernels on the full uniform fixed-product fiber have
gap >= c/(m^14 d^8) and Phi >= c/(m^10 d^8), where d=binom(N,2).
Worst-case TV mixing takes at most C m^14 d^8 (m log d+log(1/epsilon))
individual updates for 0<epsilon<=1/2. For identity take even m. This
settles polynomial mixing at quadratic length within the new argument.
Keep the sharper rates below at even m>=C N^(7/2) log N.

[Theorem 21.1](papers/transposition_identity_samplers/sections/lazy_clock_mixing.tex)
uses weighted four-cycles to expose squares even without repeated gates.
An initial stationary sweep and a random Hurwitz passage through the
prepared block yield a constant uniform branch for the next gate.
Auxiliary label placements can hold. A variable stopping index lets
one erase all holds and still splice trajectories at fixed physical
length. Proposition 21.7 rules out requiring a constant interval under
polynomial domination by O(m) independent placements below this order.

The sufficient length improves by N^(3/2)(log N)^2 over the most recent
handoff. The explicit worst-case slow band through small linear lengths
is unchanged. The transition, sharp rates and all-endpoint N log N base
remain unresolved. The older fallback-map synchronization question is
separate. See the [proof audit](experiments/20261215-132054-lazy-bridge-mixing/report.md)
and [ledger](experiments/20261215-132054-lazy-bridge-mixing/claim-ledger.md)
for checks and limitations. Review the output-list conditioning in
Lemmas 21.4–21.5 first. Older entries retain their dated scope.

## Uniform middle-deck and tensorized dense improvement (2026-12-15)

**Proved with correlated internal audit:** for N>=3 and even
**m>=C N^(7/2) log N**, the unchanged global pair and K345 kernels have
**gap>=c/(m^4 d^3)**, **Phi>=c/(m^3 d^3)** and
`t_mix(epsilon)<=C m^4 d^3 (m log d+log(1/epsilon))`, d=binom(N,2).
This lowers the previous sufficient N^4 log N threshold by sqrt(N),
improves the gap denominator by m*d, and conductance by d.

The [new manuscript section](papers/transposition_identity_samplers/sections/odd_middle_mixing.tex)
uses an odd middle deck whose relative transposition stays exactly uniform
under every prescribed reference gate. Virtual three-mark certificates then
prove uniform O(N^3) distance-two coupling, including changing gates. A
geodesic lifting combines this with the existing b^2/N^2 progress bound;
current-image radius phases peak near sqrt(N), yielding N^(7/2) log N.
Conditional Efron--Stein on the accepted product instruction law saves m
in the gap, and direct triple comparison plus the uniform local triple gap
saves d. No sampler kernel or target distribution changes.

The [cap escape theorem](papers/transposition_identity_samplers/sections/superlinear_cap_escape.tex)
proves polynomial escape from every nonempty component cap A_K when
R=m-4N-2K>sqrt(2)N, with the explicit bound in the manuscript. Thus every
fixed-fraction cap K<=(1/2-epsilon)m fails as an exponential trap along
superlinear lengths. This does not prove global fast mixing, extend the
accepted sparse slow band, or rule out other cuts.

[Run report](experiments/20261215-120622-gap-frontier/report.md) and
[claim ledger](experiments/20261215-120622-gap-frontier/claim-ledger.md)
retain exact checks, independent internal audits, the DYZ source normalization,
and S5 counterexamples to replacing all-root synchronization by local
radius-two collapse or unique-root existence. Uniform N^3 log N all-root
synchronization, quadratic mixing, and the sharp transition remain unresolved.
A hypothetical b/N progress estimate alone gives N^3 log^2 N under the
current phase schedule; reaching one logarithm needs another refinement.
Earlier dated entries below preserve their historical scope. Nine unrelated
pre-existing map fingerprint mismatches and broader inventory drift remain
pending; no bulk refresh is used.

## Dense threshold lowered by marked forests (2026-12-15)

**Proved, with correlated internal audit:** the sufficient length for the
original global pair and K345 chains is now **C N^4 log N**, down from
C N^5 log N. The conductance c/(m^3 d^4), gap c/(m^5 d^4), and worst-case
mixing-time exponents are unchanged. N>=3, even m, d=binom(N,2).

The [new manuscript proof](papers/transposition_identity_samplers/sections/marked_forest_mixing.tex)
works for every prescribed reference word. A backward copying identity and a
tagged forest give distance-drop probability at least b^2/(512N^2) in N^2
physical gates. The forest prevents one two-cycle reset from consuming many
counted witnesses. Current-image radius phases give O(N^4 log N) all-input
synchronization, eliminating extraction of many squares; only a front square
is needed for the unchanged instruction encoding and comparison.

The [run report](experiments/20261214-143553-fixed-word-coupling/report.md),
[proof](experiments/20261214-143553-fixed-word-coupling/proof.md) and
[claim ledger](experiments/20261214-143553-fixed-word-coupling/claim-ledger.md)
record the internal audits, exact forest checks through S7, fixed-gate checks
through S8, and preparation checks on S3,m4 and S4,m4,6. The prior fixed-gate
N^3 lead has an analytic proof only at its fixed-gate scope. Uniform N^3 log N,
quadratic mixing, and all-endpoint base mixing remain unresolved. The sparse
slow band is unchanged. Earlier dated summaries below are historical.

The integration receipt retains nine unrelated pre-existing map fingerprint
mismatches and wider inventory drift. No bulk evidence refresh was used.

## Dense threshold lowered by staged synchronization (2026-12-14)

**Proved with correlated internal review:** the sufficient length for the
original pair heat bath and project `{3,4,5}` chain improves from
`C N^6 log N` to **`C N^5 log N`**, for N>=3 and even identity length.
The worst-case bounds remain `Phi >= c/(m^3 d^4)`,
`gap >= c/(m^5 d^4)` and
`t_mix(epsilon) <= C m^5 d^4 (m log d + log(1/epsilon))`,
where `d=binom(N,2)`. This is a factor-N improvement in the sufficient
length, not in the gap exponents.

The [new proof](papers/transposition_identity_samplers/sections/staged_square_mixing.tex)
uses radius phases for the set of distinct current deck images. Inside
radius r there are at most `2N^(2r)` images, and `O(N^3 log N/r)` fresh
squares halve that radius with high probability. Summing phases requires
`O(N^3 log N)` squares, instead of `O(N^4 log N)`. The argument preserves
all-root synchronization, chronological label freshness, joint per-input
conditioning and the existing bounded-density local comparison.

The [report and ledger](experiments/20261214-133155-mixing-frontier-push/report.md)
retain unsuccessful alternatives: the old square inventory at shorter
length forces exponential density, and a frozen dense core with a
doubled-edge reservoir has a polynomial triple-refresh escape portal.
The sparse slow band is unchanged. Quadratic and all-endpoint base mixing
remain unresolved. Three analytic workers reviewed supplied excerpts
without tools; the coordinator read actual proofs and ran exact new and
inherited checks. This is not human or formal certification.

Pre-existing project-map source fingerprints and discovery records were
already stale at run start. The integration receipt distinguishes the new
reviewed delta from unrelated pending drift; no blanket reacceptance is
made. Older dated thresholds below are historical.

## Public noisy-code hardness audit (2026-12-05)

**Empirical weakness, asymptotic conjecture unresolved:** the exact public
local-rewrite code proposed below leaks the number of literal gate symbols
with odd multiplicity. A fixed threshold, ignoring R, classified fresh balanced
tests correctly on 815/1024 examples at n=4, 489/512 at n=5, and 127/128 at
n=6. Exact null false-positive rates were 25.2816%, 3.5368%, and 0.03837%.
Separate n=5 probes with 4 and 16 times as many updates retained substantial
leakage in sixteen planted examples each. These finite results establish no
growing-n break or secure replacement schedule.

**Proved necessary condition:** noise changes the odd-count statistic by at
most 2t. If the clean encoded word has O(W)<=(7/8-epsilon)m with nonnegligible
probability for some constant epsilon>0, a polynomial-time count test breaks
the assumption; its null acceptance is exp(-Omega(m)). The first unproved
lemma is that this clean event persists at the frozen T=m^2 as n grows.
An independent semantic decoder recovered all eleven small t=2/3 examples;
its general search is exponential in t, so this is a fixed-error baseline.
NOT/CNOT-only parity tests and greedy inverse-palindrome repair supplied no
comparable positive result. The earlier construction and conditional OWF
reduction remain valid, with no established secure instantiation.

The [hardness report and claim ledger](experiments/20261205-public-rewrite-code-attack/report.md)
retain exact laws, heldout data, negative findings, proofs, and independent
scalar checks. This audit attacks the computational proposal itself; the
previous statistical equivalence obstruction is a separate result.

## Computational local-rewrite code candidate (2026-12-04)

**Conjectured, no validated secure regime:** publish an invertible local
same-product rewrite program R, encode a random palindrome by Phi_R, and
corrupt t=floor(m/16) literal gate positions. The new assumption compares
the complete pair (R,Y) with (R,U) for an iid uniform gate list U, at
n>=4, m=2n^2 and T=m^2. The public program uses cyclic rank shifts in local
fibers; its averaged clean law is negligibly close to the exact compact heat
bath. Local rewrites therefore define the codebook in gate coordinates.

**Proved scoped inputs:** each fixed code has d^(m/2) words; its radius-t
neighborhood has null mass at most 2^m d^(-7m/16). Thus the decisional
assumption implies any-codeword decoding hardness and a sampler OWF.
Noiseless, fixed-error-count, short-program and commutation/square-only
variants are easy. A separate exact attack normalizes every literal
point-transposition identity word in at most (m^2-m)/2 moves, refuting its
history-hardness analogue. That attack does not extend to compact NCT.

The [report and ledger](experiments/20261204-computational-local-mixing/report.md)
give the frozen computational experiment, LPN benchmark, proofs and exact
finite checks. No security attack campaign at the growing schedule was run.
Dense marginal mixing does not prove security with R public; no implication
between this new noisy-code assumption and the existing history assumption
is established. Earlier statistical and computational findings are retained.

## Compact local-hiding obstruction (2026-12-04)

**Proved implication:** polynomial-time statistical overlap for every pair
of equivalent canonical compact NCT implementations would imply NP=coNP.
Two bounded local histories meeting at one word certify Boolean equivalence;
each update is verifiable on at most 30 active wires. Identity endpoints
already suffice if starts cover every compiled UNSAT formula and the zero
circuit. Thus broad common-law mixing below error 1/2 is obstructed under
NP!=coNP. The separate computational equivalent-description hiding assumption
remains open: disjoint local neighborhoods may be hard to distinguish.

The [strong-hypothesis test](experiments/20261204-local-hiding-test/report.md)
also finds exact frozen unpadded pairs on 3, 4 and 5 wires, repaired by one
common square in three moves. Canonical-pair finite tests retain short-time
leakage; they establish no asymptotic break or secure schedule. A checked
four-wire relation certificate rules out nontrivial globally preserved
additive gate-count invariants into any abelian group for n>=4. These compact
results do not alter the explicit-transposition mixing theorems below.

## Explicit worst-case slow band (2026-12-04)

**Proved from the audited conditional switching bounds:** for all sufficiently
large N and every even `C N^(2/3)(log N)^(4/3) <= m <= epsilon N`, the pair
and project `{3,4,5}` chains have worst-case mixing time at least
`exp(c N/sqrt(m))`, hence at least `exp(c' sqrt(N))` throughout the band.
Here C is sufficiently large and epsilon sufficiently small, both absolute.
This covers each fixed exponent `2/3<alpha<1` at `m=N^alpha+O(1)` and small
constant multiples of N. The earlier theorem only selected an existential
N for each m, with an almost-all-global-start guarantee.

The new [rare-cap proof](papers/transposition_identity_samplers/sections/rare_cap_mixing.tex)
uses a nonempty capped-component set with stationary mass at most `2^-m`.
Balance is unnecessary for worst-case mixing: its conditional exit rate is
exponentially small. Almost all starts *conditional on this rare set* remain
far from uniform; no almost-all-global-start statement is inferred. The
negative result applies to every uniform-stationary fixed-b-slot kernel;
its ordinary spectral-gap conclusion is restricted to reversible kernels.
Growing budgets retain the explicit cap-dependent escape formula.

The [report and ledger](experiments/20261203-232415-fast-slow-frontier/report.md)
record the independent analytic audits and exact boundary/escape checks.
Workers had no tools; the coordinator read and checked the actual source
proofs. This is correlated internal review, not human or formal certification.
On the fast side, a proposed square potential passes finite square checks
but increases across a disjoint prescribed gate; it cannot yet replace the
nonexpansive distance in the sparse-square schedule. The unconditional fast
threshold remains **`C N^6 log N`**. A sharp transition is still unresolved.

## Endpoint-smoothed correction routes (2026-12-03)

**Proved in a new internally reviewed reduction:** random correction buffers
of length `r>=B=ceil(8N log(N+1))` have constant state and joint edge-demand
density relative to uniform endpoint bridges. The factorial completion counts
cancel exactly. The resulting sliding-window comparison reduces long-word
pair mixing to **one base length `r+1`**, across all endpoints:
`gap(P_m,G) >= gamma_r r/[kappa^3 (m-r)(m-1) min(r,m-r)]`, `kappa=17/15`.
Here `gamma_r` is the minimum pair gap at that single length. Its required
inverse-polynomial lower bound is still **unresolved**. The old interval
reduction has a smaller comparison loss and remains useful.

The [proof](papers/transposition_identity_samplers/sections/endpoint_buffer_routes.tex)
and [report/ledger](experiments/20261203-endpoint-buffer-routing/report.md)
separate this counting advance from local implementation. A correction has
the product needed to repair prefix/suffix mismatch, generally not identity.
An exposure flow is proved only from a size-biased buffer law; at `N log N`
most buffers lack any prescribed literal gate. A separate cycle-potential
proof gives fresh endpoint-conditioned synchronizing instruction buffers at
`O(N^3 log N)` length, but their fixed-length local realization is unproved.
A monochromatic prescribed-word obstruction rules out replacing this fresh
buffer law by a uniform per-word synchronization assertion at `N log N`.

Exact checks include S3,m4 and S4,m4,6, nonidentity endpoints, all 65 even
nontrivial cycle types through S10, and 48033 exposure paths. Three workers
reviewed supplied excerpts without tools; the coordinator reconstructed and
tested the claims. This is correlated internal review, not independent human
certification. **The unconditional dense threshold remains `C N^6 log N`.**

## Lower dense threshold by refreshing squares (2026-12-03)

**Proved in a new internally reviewed extension:** the sufficient length for
the original pair heat bath and project `{3,4,5}` chain improves from
`C N^7 log N` to **`C N^6 log N`**, for even identity lengths and `N>=3`.
The bounds remain `Phi >= c/(m^3 d^4)`, `gap >= c/(m^5 d^4)`, and
`t_mix(epsilon) <= C m^5 d^4 (m log d + log(1/epsilon))`, `d=binom(N,2)`.

The [new proof](papers/transposition_identity_samplers/sections/refreshed_square_mixing.tex)
refreshes equal pairs on a fixed extracted-pair grid. Averaging over fresh
square labels gives discrepancy-progress probability at least `b^2/(2N^3)`
and reduces the synchronization budget to `O(N^4 log N)` squares. Conditioning
the complete preparation/refresh/root/instruction experiment per original
input preserves the needed physical and encoding densities. Conditioning
only after fixing refreshed labels would not justify the argument.

The [report and ledger](experiments/20261203-dense-threshold/report.md) retain
the earlier route lemmas as dependencies, independent analytic excerpt review,
and exact new/inherited checks. The analytic workers lacked filesystem/tools;
the coordinator inspected source files and ran all calculations. This is
correlated internal review, not independent human or formal certification.

This does not locate a sharp transition. The slow family remains existential
in N, in a band `N^(2/3)` up to logarithmic factors. At `m=4` the project
chain is already fast by a whole-word refresh branch. Quadratic mixing and
the all-endpoint `N log N` base theorem remain unresolved. The November 28
proof and its historical threshold below are preserved unchanged.

## Dense local mixing audit (2026-11-28)

**Proved in the supplied draft and checked in a single-session audit:**
the original half-lazy adjacent pair heat bath on the full identity fiber
has `Phi >= c/(m^3 d^4)` and `gap >= c/(m^5 d^4)`, `d=binom(N,2)`, for
every even `m>=C N^7 log N`, with absolute constants. Consequently its
worst-case mixing time is
`O(m^5 d^4 (m log d + log(1/epsilon)))` individual updates.
The initial circuit need not contain adjacent squares. A conditional-variance
comparison gives `E_{K345} >= E_pair/6`, transferring both lower bounds
and polynomial mixing to the project kernel in the same regime.

The [expanded proof](papers/transposition_identity_samplers/sections/dense_local_mixing.tex)
uses nonexpansive random instructions, per-input square preparation,
synchronizing halves and two-slot splices with polynomial intermediate
density. Exact checks cover the required identity fibers, square-progress
probabilities, extraction bijections, triple fibers and hybrid splices.
The [audit report and ledger](experiments/20261128-dense-mixing-audit/report.md)
record every dependency and the external spectral-to-mixing normalization.
This is internal proof review, not independent human or formal certification.

The threshold is sufficient, not sharp. Mixing at `m=Theta(N^2)` and at
the all-endpoint base scale `Theta(N log N)` remains **unresolved**.
The result concerns identity endpoints, so it does not supply the premise
of the November 26 length reduction. The intermediate-length bottleneck
and all earlier direct-sampling guarantees survive unchanged. Earlier
blanket statements below that long-length local mixing is open are now
superseded only on the stated dense identity regime.

## Growing windows and quadratic reductions (2026-11-26)

The [follow-up audit](experiments/20261126-window-reductions/report.md)
integrates the supplied conversation excerpts with explicit proofs:

- **Proved:** the balanced bottleneck extends to any update budget
  `b=o(m/(log m)^3)` along the same existential `N_m` family.
- **Proved, ideal updates:** an exact overlapping heat bath with windows
  at most `min(m,3B)`, `B=ceil(8N log(N+1))`, mixes in
  `O(q log(q/epsilon))` completed draws, `q=max(1,floor(m/B))`, for every
  feasible endpoint. For `m<2B` it refreshes the whole word. No polynomial
  implementation of general all-transposition block conditionals is proved.
- **Conditional application:** inverse-polynomial adjacent-pair conductance
  for every endpoint at lengths `[2B,4B-2]` implies polynomial mixing at
  every longer polynomial length. Contrapositively, a long-length bottleneck
  forces a bottleneck in a base-length endpoint fiber. This says nothing
  about shorter lengths and does not reduce to identity endpoints alone.
- **Proved at even quadratic length:** every cut determined by prefixes
  spaced at least `ceil(4N log N)+2` has cut ratio at least `c/(mN)`,
  with a sharp midpoint derangement example. Full conductance reduces to
  relabeling-invariant cuts with a conservative `N^-11` comparison term.
  The supplied `N^-5`/`N^-7` refinements remain unverified. Both labeled
  and quotient walks have mixing lower bound `Omega(N^4)`; whether their
  mixing is superpolynomial remains **unresolved**.

These are single-session proof derivations with exact falsification checks,
not independent certification. The twisted-star and padded families in the
earlier excerpts are distinct targets; their additional claims are archived
without promotion to the all-transposition model.

## Conductance audit update (2026-11-24)

**Proved in the supplied draft and checked in a single-session proof audit:**
there is no mixing bound polynomial in `N,m` for the exact local `{3,4,5}`
chain over its entire parameter range. For every sufficiently large even `m`,
some `c m^(3/2)/(log m)^2 <= N <= C m^(3/2)` admits a balanced cut by maximum
support-component gate count with exponentially small flow. Every
uniform-stationary walk changing a fixed number of slots has mixing time
at least `exp(c_b m/(log m)^2)` along this family; at that time almost every
starting word still has TV distance at least `1/2-o(1)`.

The [expanded manuscript proof](papers/transposition_identity_samplers/sections/conductance_obstruction.tex)
also establishes `Theta(N^-3)` conductance over support-profile cuts of the
half-lazy adjacent pair heat bath at even `m >= C N log N`, an explicit
all-length lower bound `1/[4N(m-1) binom(N,2)^(2N+1)]` for that pair chain,
and self-contained all-endpoint pair connectivity. The latter gives
unconditional project-chain irreducibility for even `m>=4` without a
Hurwitz-classification dependency. The long-length full-chain rate, including
`m=N^2`, remains **unresolved**. General direct sampling is not ruled out.

See the [audit and claim ledger](experiments/20261124-conductance-audit/report.md)
for source provenance, proof qualifications, exact falsification checks and
boundary cases. This is an internal mathematical review, not formal or
independent human certification. Historical open/conditional statements below
and in `GOAL_SPEC.md`/`AGENTS.md` retain their original provenance and are
superseded at precisely this scope; existing direct-sampler results survive.

## Current Research Map (2026-10-01)

Start with [PROJECT_MAP.md](PROJECT_MAP.md) for the consolidated frontier,
surviving results, failed approaches, and ranked next investigations.
[Coverage and conflicts](notes/project-map/COVERAGE.md) explicitly reconciles
this historical handoff with later September sampler results and archived
heat-bath audits. Original statements below remain for provenance; use the
linked exact statements and scoped verdicts, not chronology alone, to resolve
status. Maintenance instructions are in
[UPDATE_PROTOCOL.md](notes/project-map/UPDATE_PROTOCOL.md).

## Context

We are studying cryptographic properties of random reversible circuits on `n` wires with `m` gates.
The primary object of interest is a sampler for circuits that compute the identity permutation.

The user is interested in a cryptographic setting, so pseudorandom identity-circuit sampling should eventually be grounded in a computational hardness assumption rather than purely statistical mixing.

Local literature currently includes:

- `Literature/2603.19110v1.pdf`: "Post-Quantum Cryptography from Quantum Stabilizer Decoding" by Lu, Poremba, Quek, and Ramkumar, arXiv:2603.19110v1, March 20, 2026.

Relevant external papers found so far:

- Brodsky and Hoory, "Simple Permutations Mix Even Better", arXiv:math/0411098.
- Gretta, He, and Pelecanos, "More efficient approximate k-wise independent permutations from random reversible circuits via log-Sobolev inequalities", arXiv:2406.08499.
- Gay, He, Kocurek, and O'Donnell, "Pseudorandomness Properties of Random Reversible Circuits", arXiv:2502.07159.
- Saeedi and Markov, "Synthesis and Optimization of Reversible Circuits: A Survey", arXiv:1110.2574.
- Kassabov, explicit expanding generating sets for symmetric and alternating groups, arXiv:math/0503204 and arXiv:math/0505624.

## Reversible-Circuit Formulation

Fix a reversible gate library `S_n` on `n` wires and let `G_n = <S_n>` be the permutation group generated on `{0,1}^n`.

A length-`m` circuit is a word

```text
g_m ... g_1,   g_i in S_n.
```

It computes the identity iff the product is the identity in `G_n`.
Thus identity circuits are exactly length-`m` closed walks at the identity in the Cayley graph `Cay(G_n, S_n)`.

Exact uniform identity-circuit sampling is therefore a random-walk bridge problem on a huge Cayley graph.
A random-walk bridge is an ordinary random walk conditioned on its endpoint.
Here, starting from `e`, a length-`m` bridge from `e` back to `e` is exactly a length-`m` loop in the Cayley graph, hence exactly a circuit word that evaluates to identity.

The exact bridge transition from current state `x` with `r` steps remaining is

```text
Pr[next gate = s] proportional to
#{length-(r-1) completions from xs back to e}.
```

This is exact but computationally infeasible in general because it requires endpoint-hitting counts in `G_n`.

Naive rejection from random circuits accepts with probability `Pr[X_m = e]`.
After mixing, this is about `1/|G_n|`, which is astronomically small.
For `G_n = A_{2^n}`, `log_2 |G_n| ~= n 2^n`.

## Presentations and Relations

If a group is represented as a free group modulo relations, the normal subgroup of relations depends on the chosen generators.
For the standard adjacent-transposition generators of the symmetric group,

```text
s_i = (i i+1),   i = 1,...,n-1,
```

the Coxeter presentation is

```text
S_n = < s_1,...,s_{n-1}
      | s_i^2 = 1,
        (s_i s_j)^2 = 1       for |i-j| > 1,
        (s_i s_{i+1})^3 = 1   for i = 1,...,n-2 >.
```

Equivalently, the kernel `N` of the natural map from the free group `F = <s_1,...,s_{n-1}>` to `S_n` is normally generated by

```text
s_i^2 = 1
s_i s_j = s_j s_i                              for |i-j| > 1
s_i s_{i+1} s_i = s_{i+1} s_i s_{i+1}          for i = 1,...,n-2.
```

These are involution, distant-commutation, and braid/Yang-Baxter relations.

If all transpositions `(ij)` are used as generators instead, a natural presentation uses

```text
(ij)^2 = 1
(ij)(kl) = (kl)(ij)              when {i,j} and {k,l} are disjoint
(ij)(jk) = (ik)(ij)              for distinct i,j,k.
```

For reversible circuits, the analogue is: choose a gate library, form the free group on gate symbols, and let `N` be the normal subgroup of all circuit identities.
Finding a small normal generating set for `N` is a finite-presentation problem for the generated permutation group and depends heavily on the gate library.

## Gate-Set Caveats

Gate choice matters.

The all-transpositions model is useful because it has explicit conditional
block samplers and a rich Hurwitz/support-component structure.  It should not
be treated as the only plausible model.  The long polynomial-mixing run left
open the possibility that the fixed small-block `{3,4,5}` transposition
heat-bath chain has hidden slow modes, especially in sparse or near-minimal
regimes and inside full-support fibers.

A serious alternative is to study bounded-size expander generating sets for
`S_N` or `A_N`, such as Kassabov-style generators.  In that benchmark model the
unconditioned Cayley walk has a uniform spectral gap, so the base walk mixes in
`O(log |G|)` steps up to constants.  The identity-word target is then the
uniform length-`m` loop law on an expander Cayley graph:

```text
Omega_S(N,m) = { (g_1,...,g_m) in S^m : g_1 ... g_m = id }.
```

This does not automatically solve bridge sampling: endpoint conditioning can
still create long-range dependence, and a local bridge heat-bath chain still
needs a mixing proof.  But it changes the technical problem from Hurwitz
weighted-component expansion to bridge dynamics on bounded-degree expanders.
This is likely a cleaner benchmark if the all-transpositions polynomial-mixing
conjecture fails.

Main caveat: Kassabov generators are global permutations of `N` points.  If
`N = 2^n` is the state space of an `n`-wire reversible circuit, these
generators are not automatically small local reversible gates.  They are best
viewed as an abstract symmetric-group benchmark unless one supplies efficient
reversible-circuit implementations.  For cryptographic reversible circuits,
compare this direction with implementable local gate families from the random
reversible-circuit literature, such as random local reversible gates or simple
permutations.

Pure positive-control Toffoli gates are not a good cryptographic mixing library by themselves:

- They fix `0^n`.
- They fix every Hamming-weight-1 string.
- The generated permutation family is much smaller than all reversible functions.

For local gates acting on fewer than all `n` wires, each such embedded local gate is often an even permutation of the full `2^n` state space once there is at least one untouched wire.
Thus common local reversible libraries typically generate a subgroup of `A_{2^n}`, not all of `S_{2^n}`.

The pseudorandomness literature usually uses random reversible 3-bit gates or "simple permutations", not just positive Toffoli gates.
If the goal is cryptographic pseudorandomness, use a gate family already studied for approximate `k`-wise independence.

## Known Pseudorandomness Results

Most known results concern unconditioned random reversible circuits, not circuits conditioned to compute identity.

Known direction:

- Random reversible circuits can approximate `k`-wise independent permutations under suitable gate libraries and lengths/depths.
- Recent work improves gate/depth bounds using log-Sobolev and architecture-specific analyses.

Important caveat:

Conditioning the entire circuit to compute the identity destroys function-level pseudorandomness: the induced permutation is known.
The cryptographic object must therefore be the circuit description, hidden relations, subcircuits, prefixes, or the difficulty of distinguishing generated identity words from some target identity-word distribution.

## Identity-Circuit Samplers

Easy samplers exist but are structurally biased:

- Sample `C` and output `C C^{-1}`.
- Insert adjacent cancellations `g g^{-1}` or, for involutory gates, `g g`.
- Output commutators `A B A^{-1} B^{-1}`.
- Use known reversible-circuit templates/relations.

These are useful null-circuit generators, but they are not uniform closed-walk samplers and are likely distinguishable from random identity words by local or global circuit-description statistics.

Research problem:

```text
Construct high-entropy, efficiently samplable identity circuits whose descriptions are computationally indistinguishable from a suitable target distribution over identity circuits.
```

This seems different from just sampling random reversible functions.

## Rank-Recursive Transposition Sampler Direction

A separate candidate direction applies specifically to the all-transpositions
model.  Generalize the recursive interface to endpoint fibers

```text
Omega(N,L;g) = { (t_1,...,t_L) : t_i transpositions in S_N,
                                  t_1 ... t_L = g }.
```

The top-level identity sampler is still `Sample(N,L,e)`.  Arbitrary endpoints
are required internally when splitting `S_N` along the point stabilizer
`S_(N-1)`.  If

```text
C_N = sum_(t transposition in S_N) t,
J_N = sum_(i<N) (i N),
```

then `C_N=C_(N-1)+J_N` and the two summands commute.  Stable-sorting old and
star transpositions gives the positive exact disintegration

```text
[g] C_N^L
 = sum_k binom(L,k) sum_(h in S_(N-1))
     [h] C_(N-1)^(L-k) [h^(-1)g] J_N^k.
```

The September 2026 rank-recursive goal run resolved these primitives in the
dense fixed-length regime.  Its current theorem candidate gives, for every
sufficiently large `N` and every feasible endpoint `g`, a polynomial-time
sampler on `Omega(N,2N^3;g)` whose output law is within

```text
3N exp(-N/12288)
```

of uniform in total variation.  In particular, `g=e` gives statistically
close-to-uniform identity bridges.  The conservative exact-arithmetic runtime
bound recorded by the run is `O(N^4 L^3)`, hence `O(N^13)` at `L=2N^3`.

The proof combines the exact stable-sort disintegration above with an exact
prescribed-endpoint sampler for star factorizations, a pointwise smoothing
bound for the star walk, and a retained-length recursion that prevents the
lower-rank instances from becoming short.  Complete transposition support is
then a high-probability property of the uniform target: its failure probability
at `L=2N^3` is at most `exp(-2N)` in the stated parameter range.

This is a fixed-negligible-error theorem candidate, not an exact sampler or a
sampler with a user-specified accuracy parameter.  It rests on agent-produced
proofs and internal finite audits and therefore still requires line-by-line
human review before being treated as established.  The adjacent-pair lift is
also not itself exact: it occupies a restricted branch, and neither global
conjugation nor subsequent Hurwitz moves corrects that branch bias in general.

The derivation and run materials are in
`notes/rank-recursive-identity-bridge-sampling.md` and
`experiments/20260901-rank-recursive-identity-bridge-goal/`.  The streamlined
proof is in the manuscript.  This result supplies a separate dense-regime
sampler and does not prove polynomial mixing of the local heat-bath chain in
`GOAL_SPEC.md`.

## Expected-Length Relaxation

The fixed-`m` constraint is not essential for the user's cryptographic goal.
It would be acceptable to sample identity circuits with about `m` gates in expectation.

This relaxation changes the sampling picture in a useful way:

- Fixed length has a canonical target: uniform length-`m` identity words, equivalently length-`m` random-walk bridges.
- Expected length does not have a canonical uniform target, because there are infinitely many identity words.
- A natural maximum-entropy replacement is a Boltzmann/Gibbs distribution

```text
Pr[w] proportional to lambda^{|w|} * 1[eval(w) = id],
```

with `lambda` chosen so that `E[|w|] = m`.

Exact Boltzmann sampling is still hard in general.
The bridge completion counts are replaced by Green-function-style counts over all possible remaining lengths.
So the exact-sampling obstacle does not disappear.

However, expected length makes relator-based samplers much more natural.
Given a presentation

```text
G = < generators | relators R >,
```

every word in the normal closure of `R` evaluates to identity.
One can efficiently sample identity words by choosing random relators and random conjugating words:

```text
sample K
for j = 1..K:
    sample relator r_j in R
    sample random word c_j
    append c_j r_j c_j^{-1}
```

The expected length is tunable:

```text
E[|w|] ~= E[K] * (2 E[|c|] + E[|r|]),
```

up to cancellations.

Thus the relaxation changes the conclusion from "efficient generation is hard" to:

```text
Efficiently generating identity circuits is easy.
Efficiently generating identity circuits that look like a high-entropy natural target distribution is still hard.
```

The cryptographic bottleneck becomes hiding the relator-product construction.
This likely requires a randomized equivalent-circuit compiler, a relator-mixing assumption, or an explicitly defined pseudorandom target distribution that the sampler is designed to match.

## What LSN/sympLPN Contributes

The local paper introduces Learning Stabilizers with Noise (LSN), motivated as a quantum analogue of LPN.
The key classical working assumption is `sympLPN`.

From the paper:

- LPN decision form: distinguish `(A, Ax + e)` from `(A, u)`, where `A` is random over `F_2`, `x` is secret, and `e` is Bernoulli noise.
- sympLPN decision form: distinguish `(A, Ax + e)` from `(A, u)`, where `A in F_2^{2n x k}` is random full-rank isotropic, and `e` is depolarizing noise in symplectic representation.
- The isotropic structure is the key difference from ordinary LPN.
- The paper builds PKE/OT/OWF-style primitives from sympLPN/LSN in appropriate noise regimes.

Useful analogy:

```text
random structured code + noisy codeword + indistinguishability/search hardness
```

This suggests looking for a nonabelian or symmetric-group analogue of noisy random-code decoding.

## Candidate Symmetric-Group Assumption

A direct "replace `F_2^n` by `S_N`" version of LPN is not clean because `S_N` is nonabelian and has many visible invariants.
The more plausible analogue is noisy decoding of random permutation codes or random word maps into `S_N`/`A_N`.

Candidate decision assumption:

Let `G` be `S_N`, `A_N`, or the actual reversible-circuit group generated by the gate library.
Sample public permutations/circuits `A_1, ..., A_k`.
Sample secret `x in {0,1}^k`.
Define

```text
C_A(x) = A_1^{x_1} A_2^{x_2} ... A_k^{x_k}.
```

Sample short noise `E` near identity, e.g. a short random walk in the same local gate library.
Given `(A, Z)`, distinguish

```text
Z = C_A(x) E
```

from

```text
Z = U,   U uniform in G.
```

This is a "symmetric-group LPN" or "noisy random permutation-code" assumption.

Better balanced variant:

Use pairs of public blocks

```text
C_A(x) = A_{1,x_1} A_{2,x_2} ... A_{k,x_k},
```

where each `A_{i,b}` is near-uniform in `G`.
This avoids leaking secret Hamming weight and ensures every secret uses the same number of factors.

Search version:

- Recover `x`, or
- recover `C_A(x)`, or
- find a nearby codeword in the random permutation code.

## Plausibility Issues and Likely Attacks

A symmetric-group assumption must survive at least the following attacks.

1. Sign

If `G = S_N`, sign is a one-bit homomorphism and may distinguish structured/noisy samples.
Prefer `A_N` or ensure the noise and code distribution make sign uniform/irrelevant.

2. Cycle type

Cycle structure is a strong invariant of permutations.
Short noise near identity may not sufficiently hide the cycle type of `C_A(x)`.
Need empirical and theoretical tests of cycle statistics.

3. Support size and fixed points

Sparse local gate noise may preserve many points or create distinguishable support/fixed-point profiles.
For reversible circuits on `N = 2^n` points, local gates often have highly structured supports.

4. Low-dimensional representations

The standard representation of `S_N` and other irreducible representations may reveal biases.
Fourier/character tests should be considered.

5. Product-recovery / subset-product attacks

The structured sample is a noisy product of selected public permutations.
Meet-in-the-middle, birthday, and representation-based attacks may recover `x` for some parameter regimes.

6. Permutation-group algorithms

Random permutations usually generate `S_N` or `A_N`.
Subgroup formulations can collapse unless the "code" is a subset/list-code rather than a subgroup.

7. Representation of public elements

If public elements and samples are given as explicit products/circuit concatenations, the secret may be syntactically visible.
The assumption needs a representation model:

- full permutation table,
- black-box group oracle,
- randomized compiled reversible circuit,
- or another canonical hiding representation.

For reversible circuits, this is central: a cryptographic identity-circuit sampler must hide the word-level construction.

## Relation to Identity-Circuit Sampling

The symmetric-group noisy-code assumption alone gives pseudorandom noisy group elements, not identity circuits.
To get pseudorandom identity circuits, one plausible architecture is:

```text
1. Build a structured relation or noisy-code instance in the reversible group.
2. Convert it into a word known to evaluate to identity.
3. Apply a randomized equivalent-circuit compiler / relation-mixing process.
4. Assume the resulting identity word is computationally indistinguishable from a target identity-word distribution.
```

This likely needs an additional "relator-mixing" assumption:

```text
Given two equivalent reversible circuits, it is hard to distinguish the output of the randomized compiler from a random word in that equivalence class, or from random identity words at comparable length.
```

This is currently more speculative than sympLPN.

## Suggested Next Research Tasks

1. Define the exact group model.

Choose one:

- `G = A_{2^n}` abstractly,
- `G` generated by random 3-bit reversible gates,
- `G` generated by width-2 simple permutations,
- `G` generated by a practical NCT/Toffoli-like reversible library.

2. Define the sample representation.

This affects security heavily:

- full permutation table is enormous but clean,
- circuit representation is practical but leaks factorization unless compiled/scrambled,
- black-box group representation may be mathematically clean but less directly implementable.

3. Define noise.

Candidate noises:

- short random walk in the same gate library,
- random sparse transpositions/3-cycles if working abstractly in `A_N`,
- local reversible noise with support calibrated to hide cycle/support statistics.

4. Benchmark distinguishers.

Implement tests for:

- sign,
- cycle type,
- fixed-point count,
- support size,
- displacement/Hamming distance,
- character values for low-dimensional representations,
- word-level statistics if circuit descriptions are used.

5. Study exact small-`n` identity sampling.

For small `n`, enumerate `G_n` and do dynamic programming over the Cayley graph to sample exact random-walk bridges.
Use this as a reference distribution for testing biased identity samplers.

6. Study expected-length identity samplers.

Define a target length distribution, e.g. Poisson, geometric, or Boltzmann/Gibbs.
Compare simple products of conjugated relators against this target using small-`n` exact distributions where possible.

7. Study relator MCMC.

Build an MCMC chain on identity words using local reversible-circuit relations/templates.
Empirically test whether it mixes against small-`n` exact bridge distributions.

8. Formulate a formal assumption.

Start with a decision assumption:

```text
Decision SG-LPN/Gate-LPN:
Distinguish (A, C_A(x)E) from (A, U).
```

Then formulate the identity-circuit assumption:

```text
Decision Null-Circuit PRG:
Distinguish sampler output from the chosen target distribution over identity circuits.
```

The second assumption may be reducible to the first only if there is a clean compiler/scrambler theorem.

## Handoff Prompt for Another Model

Use this prompt to continue with another model:

```text
We are studying cryptographic pseudorandom sampling of reversible circuits on n wires that compute the identity. A length-m circuit over gate library S_n is a word in the Cayley graph of G_n=<S_n>; identity circuits are closed walks at the identity. A random-walk bridge is an ordinary random walk conditioned on its endpoint, so a length-m bridge from e to e is a length-m loop in the Cayley graph. Exact uniform sampling is a bridge-sampling problem and appears infeasible because it requires endpoint-hitting counts in huge groups such as A_{2^n}.

Known random reversible circuit results mostly address unconditioned circuits and approximate k-wise independence, not identity-conditioned circuits. Easy null-circuit samplers like C C^{-1}, cancellations, commutators, and templates are efficient but structurally biased.

The exact length constraint is relaxed: it is acceptable to output identity circuits with m gates only in expectation. This removes the canonical uniform length-m target and suggests Boltzmann/Gibbs targets Pr[w] proportional to lambda^{|w|} 1[eval(w)=id], with lambda tuned to E[|w|]=m. Exact Boltzmann sampling still seems hard, but expected length makes relator-based samplers natural: sample products of conjugated defining relators c r c^{-1}. The main question becomes whether the relator-product construction can be hidden by a randomized equivalent-circuit compiler or a relator-mixing assumption.

The local paper Literature/2603.19110v1.pdf introduces LSN and sympLPN. sympLPN is an LPN-like assumption: distinguish (A, Ax+e) from uniform, where A is a random full-rank isotropic matrix over F_2^{2n} and e is depolarizing noise. It suggests a recipe: random structured code + noisy codeword + indistinguishability/search hardness.

We want to explore a symmetric-group/reversible-circuit analogue. Candidate assumption: choose G=S_N, A_N, or the reversible-circuit group; sample public permutations/circuits A_{i,b}; secret x in {0,1}^k; codeword C_A(x)=A_{1,x_1}...A_{k,x_k}; noise E is a short random walk near identity; distinguish (A, C_A(x)E) from (A, U uniform in G). Search version: recover x or nearby codeword. Need to avoid easy invariants: sign, cycle type, fixed points/support size, low-dimensional representation tests, subset-product/meet-in-the-middle attacks, and leakage from circuit syntax.

Please help refine this into a formal cryptographic assumption and assess attacks/parameter regimes. Also investigate whether such an assumption can support a pseudorandom identity-circuit sampler, probably requiring a separate randomized equivalent-circuit compiler or relator-mixing assumption.
```

## Current Assessment

It is plausible to formulate a symmetric-group analogue of LPN/LSN, but the safe formulation is not a subgroup-learning problem.
It should be a noisy random permutation-code decoding problem with carefully chosen group, representation, and noise.

For the original identity-circuit goal, one likely needs two layers:

```text
noisy permutation-code hardness
+ circuit-equivalence / relator-mixing hardness
```

Relaxing exact length to expected length makes efficient construction easier because products of conjugated relators always evaluate to identity and have tunable expected length.
It does not by itself give a cryptographically pseudorandom sampler.

The first layer may be defensible as a new assumption after attack analysis.
The second layer is the more novel and less understood part.
