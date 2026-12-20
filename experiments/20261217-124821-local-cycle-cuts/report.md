# Adjacent pairs, fast mixing and undetected cuts

December 17, 2026. **Promote for independent proof review.**
[Standalone argument](proof.pdf) · [Section 37 source](../../papers/transposition_identity_samplers/sections/local_cycle_cuts.tex)
· [claim ledger](claim-ledger.md) · [replay](run_manifest.md) · [changed files](changed-files.md).

## What the actual walk does

The target is uniform on every ordered length-m list of transpositions
in S_N with product identity. Products act rightmost first. Pick a
uniform nonwrapping bond on the active half of a half-lazy step.
Keep its ordered product and resample the two gates uniformly.

- Equal gates can become any new identical pair. This allows support
  components to change.
- Disjoint gates can stay or exchange places.
- Gates sharing one label have three spellings. For example
  (12)(23), (23)(13) and (13)(12) give the same product.

For an array of gates, [pair_step](local.py) implements the symmetric
dyadic variant. The label convention in the code starts at zero.
It maps unused bit outcomes to holds, including unordered or invalid
label draws. This costs a constant factor in off-diagonal probabilities.
Each step uses O(log(N+m)) bit work including the random bits and
addresses. This is O(log N) for polynomial m in N. There is no
auxiliary word, precomputed distribution, search for cycles or
tracking of a support graph in this walk. For instance, starting at
a word consisting of copies of the same gate is permitted.

```python
from local import pair_step
from random import SystemRandom
n, m = 100, 20
word = [(0, 1)] * m
pair_step(word, n, SystemRandom())
```

This example takes one step. The polynomial proof gives no useful
numerical burn-in at these particular parameters.

## Why this reaches farther

**Author proof, provisional pending independent review.** For some
absolute C,c>0, the worst-start mixing time is polynomial in N, m and
log(1/error) if m is positive and even and

    m³ exp(C log(2m) / log log(4m)) <= c N².

In particular any fixed exponent below 2/3 works for large N.
Section 30 gave c₁ N^(3/8) (ln N)^(1/4). The same short range
transfers to the feasible mixture of widths 3, 4 and 5 for m at
least four by conditional variance. Section 28 gives a separate
long range at m at least 32768 N ceil(log2(N+1)). These are
polynomials in explicit degree, with no wire-efficient mixing claim.

1. Comparison paths stop in a set containing doubled edges and
   up to ceil(A m²/N) four-gate components on three labels.
   Forcing every last such component to disappear would cause
   large congestion as soon as m²/N becomes large. The counts
   of the retained levels are log concave, and uniform transports
   connect consecutive levels.
2. Within the rest of the word, a gate carried along by fair
   Hurwitz moves sometimes meets a copy of itself. A collision
   costing an old label is much more expensive to undo. Distinguish
   these collisions before estimating the tail of the number of
   trajectory hits. For each label potentially lost, discard the
   less likely of two prescribed paths. See (LCu.6).
3. When neither release is sufficiently common, a random braid
   produces many distinct gates between vertices of bounded
   logarithmic degree. Their graph supplies many short cycles,
   or enough longer cycles whose products retain every vertex.
   Rewrite in the chosen slots, conjugating the intervening
   letters. Randomly order the output path forest to offset
   the number of original edge orders. Connectedness until the
   final recoloring controls visits to intermediate states.
4. The resulting release sends at most half a unit of total
   incoming mass to each output for unit mass at every eligible
   input. Iteration then has bounded total density. Connect two
   terminal words with the level transports and within-level
   paths. The variance comparison controls every cut.

The checkpoints retain exploratory parameters. The paper uses
r^(7/8) for abundant short cycles and r^(3/4) for losing-carrier
mass. Neither is a tuning parameter of the walk.

## How to look for remaining bottlenecks

**Author proof.** Proposition 37.2 bounds the stationary one-way flow
of any rule modifying a single adjacent pair by 4(m-1) times that
of the half-lazy heat bath across the same cut. A hidden state,
biased choice of bond or nonreversible rule is allowed when the
stationary display is uniform. Given the exterior at a fixed bond,
if a and b completions lie on opposite sides, the available flow
in counting units is at most min(a,b). The heat bath contributes
ab/(2(m-1)(a+b)). Thus an exponentially thin cut cannot be cured
by reweighting those same moves.

Section 27 already gives a family of exponentially thin cuts when
m is asymptotic to c N^(2/3)(ln N)^(4/3), with fixed c above the
constant c₀ about 0.218395. Even editing a sufficiently small
fraction of the word per step fails there. The statistic in that
proof is m-2q where q counts isolated doubled edges. A local
edit can only cross from a narrow strip at the boundary. The
all-length buffer switch in Section 36 can change the entire
display. It falls outside that obstruction.

**Exact restricted search.** The new diagnostic uses q but allows
arbitrary unions of levels. Only equal-gate refreshes can change q.
Delete the current square, count the residual words by q and unused
labels, then count how many colors land on each side on reinsertion.
This gives exact stationary flow (LCu.11) without treating the observed
sequence as Markov. Only jumps of up to three levels occur. A dynamic
program retains the last three assignments and groups by the leading
bits of the smaller accumulated mass. Both sides lose at most the
stated multiplicative factor. Section 36 supplies a convenient
connected counting recurrence for the larger scans only.

Run these in the experiment directory with Python 3.14.4.

```sh
python3 -B cuts.py 100 20 --unions 20
python3 -B cuts.py 196 28 --all
python3 -B check_levels.py
python3 -B replay.py
```

The first command reports the best threshold and a witness with
rigorous bounds for all unions. Precision P gives a factor at most
exp(1/P). The second prints every nontrivial threshold. The third
independently recomputes the profiles by multiplying cycle types
and excluding unused labels and doubled edges. It then searches
every level cut up to complement at the two small examples below.
The fourth checks all five archived test streams without writing.

| N | m | Best threshold | Its conductance | Better union | Its conductance | Search |
|---:|---:|---|---:|---|---:|---|
| 100 | 20 | q ≤ 6 | 0.00465586 | 0–5, 7 | 0.00417156 | All 511 |
| 196 | 28 | q ≤ 9 | 0.00239084 | 0–9, 11 | 0.00208946 | All 8191 |
| 1200 | 80 | q ≤ 33 | 0.00035987 | 0–33, 35, 37 | 0.00030182 | Witness |

Conductance here is the stationary one-way flow divided by the smaller
side mass. The first two winners are unique up to complement among
unions of levels. The first has mass about 0.44125 and implies a
worst-start lower bound of 60 steps at TV error 1/4 by the exit
union bound. The improvement over thresholds in these finite cases
does not establish an asymptotic barrier. A more restrictive cut
may separate words with the same q.

## Verification and limits

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Pair heat bath and dyadic version | Global uniform at fixed feasible length | Yes | Yes where multiple occur | All rows, symmetry, full stationary columns, connectivity, observable laws, literal flux | Promote for review |
| Hurwitz-only portion | Within orbit | Yes | No | Label and component preservation | Reject for global mixing |
| Cycle rewrite | Comparison path only | Yes | Final refresh can cross | Physical edges and inverse on selected examples | Keep for proof |
| Threshold-only cut search | Best union of q levels | N/A | N/A | Exact counterexamples above | Reject as complete |
| All-union dynamic program | Restricted conductance bracket | N/A | N/A | Exact weights and exhaustive tiny optima | Keep |

[Literal checks](results.jsonl) cover 98,621 words and 835,518
undirected nonloop edges in 16 cases. The observation counts record
prefix types, position tuples, edge multiplicities, adjacent repeats,
labeled weighted support components and window types. Exact uniform
columns imply equality of every such law. [Fold checks](fold.jsonl)
cover 1,492 case representatives summed over four settings, with
overlap between degrees. [Cycle checks](surgery.jsonl) cover 6,714
rewrites. [Independent winners](levels.jsonl), [scan](scan.jsonl)
and [example](example.jsonl) include exact fractions.
The field local_ceiling in the scan bounds adaptive adjacent-pair
conductance on the threshold, while chosen describes the union.
A lower bound for unions is not a lower bound for arbitrary cuts.

**Unresolved.** Independent proof review is needed, especially for
the two-copy exclusion argument, the cycle multiplicity bound and the
in-place path counts. The first improvement to seek is cancellation of
the remaining exp(O(log r/log log r)) cost in the inverse embedding
count. Even removing it leaves the triple splitting cost around
m³/N². At larger lengths cuts within a level should be tested separately.
