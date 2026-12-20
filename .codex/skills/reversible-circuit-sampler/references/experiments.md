# Experiment Reference

## Exact Small Cases

For small `N,m`, enumerate all transposition words and retain words whose product is identity. Use this to validate:

- identity preservation,
- component/orbit obstruction for pure Hurwitz,
- empirical marginals against exact uniform,
- convergence diagnostics for breakout chains.

Known useful smoke cases:

```text
S_3, m=4: 27 identity words split into 4 Hurwitz components.
S_4, m=4: 120 identity words split into 13 Hurwitz components.
S_4, m=6: 3936 identity words split into 17 Hurwitz components.
```

## Relaxed Endpoint Targets

For an intentionally relaxed endpoint law, check its declared correction
bound instead of requiring every output to be identity. For transposition
words, endpoint defect `N - number_of_cycles` has the parity of the word
length. At even lengths, budgets 0 and 1 are identical; budget 2 already
allows every endpoint in S3 and S4. Retain the standard smoke cases, but
include a genuinely constrained case such as S5,m4,k2 before interpreting
them as evidence about the relaxation. Restoring exact functionality by
appending a correction does not itself preserve a uniform circuit law.

For a correction-gate lift, count extensions per prefix before identifying
the projected target, and check whether the projected kernel is Markovian.
A coupling counterexample refutes its specified distance and time horizon;
it does not by itself prove slow mixing of the chain.
Keep uniform endpoint-permutation laws distinct from uniform circuit laws:
the latter weight endpoints by their word counts. Large pointwise density
ratios can coexist with small total variation; neither statistic alone
supplies a spectral comparison. Test a proposed prefix law by counting
extensions on a concrete endpoint event before inferring uniformity.

## Planted Conditional Mixtures

For hidden index-set planting, distinguish choosing an index set first and
conditioning the word from conditioning on existence of any witness. Derive
the fixed-set event probabilities before sampling: the mixture density is the
average of indicator/event-probability ratios. Equal probabilities reduce it
to witness count divided by its null expectation. Measure both likelihood
fluctuations and null witness existence; finding an accidental witness need
not distinguish the worlds.

In the global all-transposition bridge model, selected-left stable sorting
gives an exact conditional sampler by reversing Hurwitz moves on two uniform
bridges. Ordinary interleaving is not a substitute. Verify the inverse map on
small complete conditional fibers, and state the shorter-bridge sampler cost
separately. Test both short plants and short complements; prefix-conjugated
gates can expose complement witnesses. The worked reference is
`experiments/20261110-planted-subsequence/proof.md` and its exact checker.
For recursive constructions, keep the actual child laws in the analysis.
If a computational hybrid needs an exact reference sibling, check that the
reduction can sample it; hardwiring an unavailable sample invokes a stronger
nonuniform security model.
For a small plant in a long bridge, test random gate-pair equality and label
overlap before expensive subset search. A multiplicative completion estimate
can remain useful after rare-event conditioning; absolute TV alone may not.
Compare any residual inverse-polynomial bias with the declared security
parameter rather than calling a numerically small bias negligible.

## Conditioned Comparison Routes

When a coupling lemma averages over newly randomized auxiliary labels,
condition the whole preparation/label/instruction experiment per original
input. Do not silently replace this with conditioning instructions separately
for each realized label assignment: the averaged success bound need not hold
pointwise. Prove a per-input joint success lower bound and carry its reciprocal
through every physical-stage density estimate.

For randomized preparation, use a fixed padded schedule of stationary kernels
before conditioning, including failure paths. If encoding counts only the
final word and a unique root, marginalize preparation histories through the
unconditioned stationary final-word law; do not assume those histories are
invertible. Retain unused random fields in full instruction coordinates when
later interpolation uses product-measure counting. Validate the conditioning
normalization on a small example with unequal per-input success probabilities.

For all-root synchronization, distinguish original roots from their distinct
current images. If common maps preserve coalescence and contract a metric,
check whether a smaller image ball permits restarting the union bound at
deterministic radius phases. Condition on the full shared past, verify that
future randomness is still fresh, and count the complete current states rather
than using separate pairwise couplings with hidden root-dependent state. This
can sharpen a factorial union bound without weakening the unique-root property
needed by instruction encoding. The worked proof is
`experiments/20261214-133155-mixing-frontier-push/proof.md`.

When counting witnesses born before a stopping time, define their future
certificate on an unconditioned virtual continuation. Factor that future event
from the birth history before conditioning on survival of the real process.
Track distinct tagged objects (for example a forest) to bound how many can be
consumed by one transition; separate a final stopping-step birth. Otherwise
many correlated witnesses may incorrectly be counted as independent progress.
The worked example is
`experiments/20261214-143553-fixed-word-coupling/proof.md`.

## S_10 Testing

`S_10` has `10! = 3628800` elements and 45 transpositions. Direct permutation arithmetic is fine. Full word enumeration is not fine for moderate `m`.

For `S_10`, prefer:

- exact random-walk bridge calculations over cycle types,
- Monte Carlo diagnostics on word-level statistics,
- invariant checks that pure Hurwitz cannot pass,
- comparison between sampler variants at fixed parameters.

## Diagnostics

Collect multiple statistics. A sampler can pass one marginal while failing another.

- Word evaluation: product must be identity.
- Prefix cycle-type distribution.
- Per-position transposition frequencies.
- Edge multiplicity histogram over the transposition support graph.
- Adjacent repeat rate `ti = t{i+1}`.
- Support graph connected components and weighted component invariant.
- Generated subgroup order/orbit partition when feasible.
- Window/block product cycle types.
- Effective sample size and autocorrelation for MCMC chains.


## Candidate Iteration Protocol

Use this loop for each sampler candidate:

1. Name the candidate and declare its target or stationary distribution.
2. State why the move preserves identity, length, and the transposition gate library.
3. Implement the smallest self-contained version with fixed seeds and recorded parameters.
4. Validate on exact small cases before `S_10`: at minimum `S_3,m=4` and `S_4,m=4`; add `S_4,m=6` when feasible.
5. Compare against exact diagnostics: component occupancy, support invariant distribution, adjacent repeats, prefix cycle types, per-position transposition frequencies, and window product cycle types.
6. Classify the candidate as `reject`, `keep`, or `promote`.
7. Record the failure mode or promotion reason in the experiment report.
8. Promote only durable workflow lessons into this skill; promote research-level conclusions into `HANDOFF.md` only when stable.

Promotion requires identity preservation, explicit target discipline, evidence of moving between Hurwitz components when global uniformity is claimed, and exact small-case diagnostics that do not immediately reject the sampler.

## Candidate-Focused Worker Protocol

For agentic runs intended to produce samplers, make each worker own exactly one named candidate. Good worker assignments are implementation tasks, not broad research tasks.

Recommended first candidate assignments:

- Fixed-length block resampling / heat-bath: use exact conditional block enumeration where feasible.
- Square-refresh or null-block-refresh plus Hurwitz scrambling.

Each worker must produce:

- a smallest testable implementation,
- a declared target or stationary distribution,
- proof sketch or invariant check that moves preserve identity, length, and transposition gates,
- exact small-case results before any `S_10` experiment,
- comparison against exact diagnostics,
- raw `results.jsonl` or equivalent data,
- a report with a `reject`, `keep`, or `promote` verdict.

Use these anti-drift rules in worker prompts:

- Do not implement another pure Hurwitz baseline.
- Do not do literature review unless the assigned candidate is blocked by a specific mathematical question.
- Do not run `S_10` until exact small cases pass.
- Do not build infrastructure beyond what the candidate needs.
- Do not claim global uniformity without a stationarity or detailed-balance argument.

The coordinator should consolidate candidates in a table with columns:

```text
candidate | claimed target | identity ok | crosses components | exact diagnostics | verdict
```

Prefer falsifying weak candidates quickly over tuning parameters without changing conclusions.

## Reporting

For a route that uses endpoint-count smoothing, calculate both the intermediate
state density and the joint successive-state demand by exact completion counts.
Cancel the powers of the gate-library size and endpoint-class size before
bounding them. Constant state density alone does not control edge congestion
or the physical intermediate words of a local implementation. Check nonidentity
endpoints too: one gate of an identity bridge is exactly uniform by conjugacy,
whereas a general endpoint bridge need not have that marginal.

Distinguish conditioning on an endpoint, on a complete prescribed word, and
on a successful joint auxiliary-word/instruction experiment. A bound for the
fresh conditional word need not hold for each individual word. If a partial
flow starts from a size-biased law, record that law explicitly and name the
missing transport from the intended input law. Small stationary exceptional
mass cannot replace a local escape estimate in a spectral-gap proof.

Before discarding a rare cut, identify the requested starting-state guarantee.
For worst-case mixing, a nonempty set with small stationary conditional escape
can suffice even when its stationary mass is exponentially small. Balanced
mass is a separate requirement for an almost-all-global-start argument.
State whether a fraction of slow starts is measured under the global law or
the law conditioned on the trap. For a general stationary kernel, use the
stationary crossing/TV argument; ordinary spectral-gap claims need reversibility.
When a potential contracts only at selected update types, check every
intervening update before multiplying its contraction factors.

When a reset argument uses a uniform auxiliary state, prove its marginal law
under every prescribed update and retain paths on which the main process has
already stopped. Subtract the stopped-event probability instead of silently
conditioning the auxiliary law on survival. Check the marginal transition
matrix directly from literal instructions as an independent audit.

For instruction encodings, distinguish local neighborhood collapse, unique
fixed-root existence, and full synchronization. Test hybrid compositions on
small groups before weakening the synchronizing-half premise: the first two
properties alone can fail to provide any hybrid fixed root. When using
product-measure variance inequalities on an accepted subset, prove the
conditional extension and density bound explicitly; do not assume that a
coordinate chain restricted to that subset retains the product gap. Count
logarithmic costs across every radius phase, even when the polynomial powers
match.

For an encoding that erases auxiliary holds, count physical gates on the
closed trajectory for every permitted stopping index. Check ties and jumps
when one instruction changes. Test that a splice keeps both the total length
and the product, including across a nonidentity seam. In a density bound,
sum the probabilities of the possible hold masks and count each tested
random coordinate only once. When a randomized braid is used in reverse,
fix its output and enumerate the reverse coins before imposing any input
restrictions. A typical input alone gives no worst-case column bound.
See `experiments/20261215-132054-lazy-bridge-mixing/` for worked checks.

Every experiment directory should include:

- objective and target distribution,
- parameters `N`, `m`, block size, chain length, burn-in, thinning, seed,
- exact reference method when used,
- commands or scripts run,
- raw data path,
- short interpretation,
- known limitations and next change.

Label empirical convergence as empirical. Do not promote it to a mixing-time claim without proof.

For a direct sampler with hidden choices, group tiny random tapes by their
public record. Check one tape per admissible final assignment and invert
again after changing the assignment. Test the physical step count on the
reconstructed tape. Charge each fallback to the probability of the event
on which that particular table is used. For literal subsequences, compare
uniform successful host-mask pairs with uniform hosts followed by uniform
successful masks. Record missing witnesses and the full multiplicity law.

For a path that transfers a prescribed product from one public record
to another, fix the candidate transfer index before dropping its selection
test. Sum over the fresh record's hidden endpoint before conditioning on
erased length. Test that the prefix from one decoding and suffix from
another still determine a compatible record. Count each tested index
once. For a most-starts claim, average the individual TV distances and
account for accumulated perturbation error over the full run. See
`experiments/20261216-105420-marked-window-mixing/transfer.py`.

For a state-dependent jump, check the frozen exterior again after
each replacement. Enumerate auxiliary codes including rejected ones,
test that each valid word occurs with the claimed multiplicity, and
compare both directions of every transition. Test the larger set
formed by the trap and its destinations as a separate cut. For a
random trigger on the proposed word, account for the per-word mass
before conditioning the generator on success. A one-sided trigger
can destroy stationarity. See
`experiments/20261216-114740-reversible-cap-jump/check.py`.

For a padded rank sampler compare the number of literal words, the
number of code indices, and the number of binary strings after rounding.
Check a forced fallback with unused indices. For a random-length target,
test exact per-word weights and the length marginal separately. Check
the mass near the requested length as well as the mean. Charge
exceptional work under the law that actually selects each length. When
a geometric mixture uses interpolated moments, compare additional
moments beyond the fitting range to an independent recurrence.

For a lift with a displayed word, test balance on the actual state
and aggregate stationary weights over every display fiber. Record
edits to the displayed gates separately from work on memory cells.
For a path comparison with input-dependent success, distinguish
a column sum before normalization from the column sum after conditioning.
Reverse every local choice on the emitted letters. Check the stage
bounds as well as the final weight. For overlapping candidate records
on a shared tape, recompute the winning candidate after decoding.
Enumerate missed deadlines and tied wins. A conditional sampler for an
exceptional event still needs its original probability in the trial.
See experiments/20261216-133428-gate-edits/long_check.py.

For a lift that builds a proposal over multiple ticks, check stationary
occupation at a fixed observation time as well as output frequencies at
successful decisions. Separate the time before switching from the time
spent clearing the old buffer. Vary preparation durations and test a
deliberately outcome-dependent cleanup as a negative control. For a
strict bit-work budget inspect address sizes, allocation, reset, carries
and loop counters, including on invalid ranks. Compare limb arithmetic
to exact integers at threshold crossings and on the empty input.
See experiments/20261216-220035-logarithmic-walk/serial_check.py.

For recursive samplers with auxiliary digits, test both directions
of the full bijection, including the unused quotient. Different
inputs can give different recursion trees. Prove prefix divisibility
of adaptive radices and check that the inverse recovers the tree
without side information. Enumerate small abstract objects on both
sides independently of the transport, including infeasible orders.
Use a separate cycle-type walk for count checks. Count agreement
alone does not verify output multiplicities. See check_diagrams.py,
check_counts.py and check_inverse.py in
experiments/20261216-224903-all-length.

## Stationary flow through a statistic

For a uniform pair heat bath, validate a proposed cut on the actual
stationary flow. The observed statistic need not be Markov. For each
fixed exterior with a completions on one side and b on the other,
the unnormalized contribution of the active redraw is ab/(a+b).
Include the bond-selection probability, laziness and total state
normalization. In a separate check enumerate literal transitions on
tiny fibers and compare integer crossing totals in both directions.
If transitions can skip values of the statistic, test noncontiguous
unions of levels. Exhaust all unions up to complement when feasible.
A restricted minimum is an upper bound on global conductance.

## Implicit word walks

Declare the code multiplicity and all random or deterministic auxiliary
coordinates. Check replacement validity against an independent integer
comparison and recompute cursor flags from scratch on tiny intervals.
Count the actual dyadic transition probabilities, including rejected
proposals and changes of direction. For a stopping rule compare the
unnormalized output masses on successful paths from every starting
code, including paths that recross a digit. Conditioning on a proposed
digit can differ from conditioning on its value after rejection.
Record setup, step, profile query and full decoding costs separately.

## Conditional exposure of a circuit

For a word walk that opens a hidden assembly, resamples one group
and closes it, check the conditional law in addition to round trips.
On a tiny fiber, fix all shared settings and enumerate both values of
the refreshed group independently with their correct weights. Sum the
joint masses of the two literal outputs. Check symmetry and compare
both marginals to direct word enumeration. Record which groups were
fully enumerated. Separately check size bias in the component order,
unused positions in partial shuffles, and uniqueness of the addresses
read during recursive decoding. A valid preimage chosen arbitrarily
can have the wrong law. See check_heat.py and check_words.py in
experiments/20261217-140048-forest-splice.
