# Exact identity words and a reversible walk at all even lengths

**Verdict — promote for independent review.** The
[standalone proof](proof.pdf) and
[Section 36 source](../../papers/transposition_identity_samplers/sections/all_length.tex)
give an author proof and explicit finite algorithms. The small tests below
are checks on those arguments. No independent proof certification is claimed.

The target is uniform on every ordered length-\(m\) identity word over
all transpositions of \(N\ge2\) labels. Products act rightmost first.
All even lengths are included. Odd lengths are infeasible. The empty
word and every feasible word for degree two give singleton fibers.
Length two is a doubled edge chosen uniformly.

## Run the sampler

From the repository root use

```sh
python3 -B experiments/20261216-224903-all-length/sample.py 10 16 --count 3
```

This prints one word per line in JSON with one-based labels. The
default uses system random bits. The optional seed is for replicating
tests. The Python API uses zero-based pairs. In this directory,
`Compact(N,m).sample(rng)` accepts a source of independent fair bits
via `getrandbits`. The table can be reused. `decode(i,with_aux=True)`
and `encode(word,aux)` give both directions of the full code. A second
implementation, `Tables`, keeps all isolates explicitly.

## How the proof escapes the obstruction

1. A graph of successive cycles represents a word with choices of gate
   orientations and final labels. In a connected graph, parity equations
   select a marked path and some marked cycles. A positive bijection
   converts this to an identity word on one fewer label. Each component
   has tagged holds in a positive even number of slots. The inverse
   reconstructs the actual word, including its transposition labels.
2. The bijection preserves the grouping of sites on marked cycles and
   the union of the paths. This preserves exactly the connectivity test
   needed for assembly. Reordering two adjacent sites has a surplus
   of choices described by (AL.2). At zero net flow the extra unit in
   (AL.3) pays for an isolated path between two holds. The number of
   positive-before-negative pairs decreases at every reduction.
3. For each recursive choice a fixed reserve supplies a digit.
   Every prefix product of adaptive radices divides that reserve.
   The inverse recovers the recursion tree from the word and the
   output digits. Every word has the same number of codes, regardless
   of its support and of the depth of the tree. At most \(m\) labels
   are active, so table sizes are independent of any additional isolates.
4. An exact sample takes fewer than two trials in expectation and
   polynomial expected bit time in \(m,1+\log N\). A separate half-lazy
   reversible lift has an active display and a second computation.
   The probabilities are 1/2 to hold, 1/8 each to move forward or
   backward, and 1/4 to switch valid completed buffers. Ineligible
   choices hold. Every crossing of an input scan edge replaces that
   bit by an independent fair bit, in either direction. The stationary
   distribution on consistent states is uniform, including the selector
   and clock. With M phases and valid fraction p greater than 1/2, the
   inverse gap is at most 128 M² / p by (AL.7).
   The inverse code permits initialization from any given word.
5. For an exact sample from the walk wait for phase zero and then the
   first visit to the final phase. Stop if the very next step exchanges
   buffers. If it does not, begin waiting for zero again. Ignore other
   switches on the return trip. Every passage has refreshed every input
   bit before the scored attempt. The probability of success given
   the past before a passage is p/4, so fewer than eight attempts
   suffice in expectation. Only the displayed word is claimed uniform
   at this stopping time.

The lift uses polynomial setup and storage. Each move uses constant
local bit work on fixed-alphabet tapes. A random-access version charges
the bits for an address, bounded by O(log(N+m)) and therefore O(log N)
when m is polynomial in N. The switch can change every gate. Copying
the answer costs extra. The displayed process alone need not be Markov.
The result leaves the literal edit lower bounds and the separate local
heat-bath question intact. It uses both endpoints being identity decks
with unit cycles. It does not give a general prescribed-product decoder.

## Checks and limitations

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| Rooted count test | Connected endpoints with one distinguished cycle | Count only | No sampler | 4,093 rows, 1,236 positive | Keep finite identity |
| Signed seam | Decorated connected words | Yes in tests | Within connected scope | Boundary checks and timing only | Inconclusive for cost |
| Positive transport | Connected identity | Yes | Within connected scope | Two-sided abstract enumeration and marked multiplicities | Promote |
| Full and compact codes | Global fixed-length uniform | Yes | Yes | Literal assemblies, code inverses, cycle counts | Promote |
| Reversible lift | Same display at stationarity | Yes | Yes | Tape states and abstract flow tests | Promote |

- **Independent diagrams.** Chronological enumeration on up to four
  sites and positive sum at most four found 49 feasible lists among 161,
  including the empty list. All 23,275 pairs matched in both directions.
  Both restoration in an ordinary cycle and restoration in the root were
  exercised. All four reduction types occurred.
- **Counts.** An independent walk multiplies permutations by each
  transposition, using one representative per cycle type. For degrees
  1 through 14 and lengths 0 through 50, its total counts, connected
  counts by subtraction, and counts without isolates by inclusion and
  exclusion agree with the sampler tables. This also checks the minimum
  connected length and its coefficient.
- **Words.** The global assembly with literal child indices was exhausted
  on degrees 2 through 4 at even lengths through six. Full word equality
  implies equality of the tested prefix cycle types, edge frequencies,
  multiplicities, repeats, labeled support and component lengths, and
  block types. At degree four and length six there are 3,936 words in
  17 weighted support profiles. Each connected word among the 2,880
  received 1,536 upper representations. This last total sums out the six
  ordinary sink namings, which affect only the final decoration, and
  evaluated 737,280 lower inputs. The entire 48-bit rank space was
  not enumerated.
- **Inversion.** Every small word was encoded with all auxiliary integers
  for spaces through 65,536, otherwise with zero, the largest value and
  a seeded value. All returned both the word and auxiliary integer.
  Large-label tests went through degree \(2^{1024}\). Separate tests
  used connected near-minimal and higher-genus words through degree 32,
  and global draws through degree 64. These are finite checks.
- **Clock.** The actual adjacent-swap interpreter checked all 22,272
  actions for a 58-phase doubled-edge program. Abstract finite clocks
  used a short one-code-per-word test table with invalid inputs. At
  degree four and length four, every one of 491,520 states was reachable,
  each word had 4,096 states, and 95,856 directed switches changed the
  weighted support profile. Exhausting the final scan bits on a test
  passage with backtracking gave four accepted actions per valid rank.
  The general polynomial compilation in the
  proof is theoretical. The Python decoder is a full-trial implementation.
  No claim of a small practical mixing time follows from the bound.
- **Earlier approaches.** The rooted count calculation alone supplied
  no decoder. The signed seam test uses the corrected direction at the
  matched boundary. Finite path lengths reached 5,620 in the seeded
  tests. There is no proved polynomial bound for that construction.
  Neither calculation is used by the positive bijection.

See the [claim ledger](claim-ledger.md) and [manifest](run_manifest.md).
