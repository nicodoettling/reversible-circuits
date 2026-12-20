# A walk on one implicit identity word

December 17, 2026. **Promote for independent proof review.**
[Proof](proof.pdf) · [manuscript](../../papers/transposition_identity_samplers/sections/implicit_cursor.tex)
· [interactive trace](trace.html) · [claim ledger](claim-ledger.md)
· [verification](run_manifest.md) · [changed paths](changed-files.md).

## Main result

Assume the marked-graph bijection in Section 36, Lemmas 36.2 and
36.3. The new argument recycles its auxiliary digits, giving an
equal number of short codes to every word. One evolving code
represents a single valid identity at all times. Only setup and
readout need the connected construction. The walk can start at any
encoded identity, including one in a rare component configuration.

| At a fixed even length m | Persistent cursor | Reversible cursor |
|---|---|---|
| Stationary word | Global uniform | Global uniform |
| Worst-start total variation mixing including cursor | O(m log(1/error)) | O(m² log(1/error)) |
| Expected moves to an exact sample by monitoring | O(m) | O(m²) |
| Work per move including randomness | O(log(N+m)) bits | O(log(N+m)) bits |
| Mutable representation and fixed bound | O(m log N) bits | O(m log N) bits |

Here N is the number of labels. All transpositions are available and
products act rightmost first. Time per move is O(log N) whenever m
is polynomial in N. The move count at constant error of the persistent
chain is optimal in order from a fixed state under this bit budget.
The target contains at least binom(N,2)^(m/2) different words just by
concatenating consecutive pairs. The word alone need not be Markov.
Setup and decoding require additional polynomial time in m and log N.
Reading even one requested gate in polylogarithmic time remains open.
The Python scripts use ordinary integer and object storage. The bit
bounds describe the array algorithm.

## One move

Let q be the number of support components consisting of a doubled
edge, and v the number of used labels. Allocate consecutive intervals
to each feasible (q,v) in lexicographic order. A valid rank is one
leading digit H and a suffix of short digits. The cursor moves on
the boundaries between suffix digits.

1. Hold with probability one half. Otherwise the persistent version
   usually advances along a reflected tour, occasionally reversing
   direction in place. The reversible version chooses left or right
   equally, holding on outward attempts.
2. On a crossing propose H, the crossed suffix digit, then H again.
   Each proposal has fair bits of that digit's width. Retain the old
   digit on an invalid proposal. Move the cursor even if all proposals
   are rejected.
3. Recompute just the flag at the crossed digit. Adjacent prefix and
   suffix flags suffice for all validity checks. The motion needs
   neither the count tables nor a decoder call.

The stationary rank is uniform. Each individual digit kernel is
symmetric. Both direction schedules preserve the uniform cursor law,
and the three proposals are symmetric in reverse order. Thus the
version using fair directions is reversible. The persistent version
gains speed by making long directed passages.

To certify exact uniformity, monitor a passage from zero to the other
endpoint. Its first leading proposal must fall strictly below the
leading digit of the largest valid code. Every intermediate leading
proposal must avoid equality with that digit. The final leading
proposal must give a valid rank. Every suffix digit then received
an unrestricted fresh value, and the final validity test gives
exactly the uniform law. The proof covers backtracking, arbitrary
starts, fixed-time convergence and successive samples. The walk
can also run for a fixed number of moves without any monitor.

## What happens to the trap?

**Analytic guarantee, conditional only on the stated code construction.**
Any union of (q,v) profiles of stationary mass at most one half is
left with probability at least 1/20 per step from every state in it.
This includes the isolated-pair cuts in Sections 27 and 37. The last
leading proposal sees approximately the right number of ranks for
each profile for every possible fixed suffix. Its absolute counting
error per interval is at most one. A sufficiently large leading
alphabet makes the error over all profiles small.

| N | m | Code bits | Leading bits | From (q,v) | To (q,v) | Changed gates |
|---:|---:|---:|---:|---|---|---:|
| 6 | 6 | 35 | 18 | (0,2) | (3,6) | 6 |
| 100 | 20 | 244 | 21 | (0,2) | (10,20) | 20 |
| 196 | 28 | 388 | 22 | (0,2) | (14,28) | 28 |
| 1200 | 80 | 1491 | 25 | (0,2) | (40,80) | 80 |

These are explicit one-step witnesses with unchanged suffix. The
listed destination need not itself have appreciable probability.
At N=100, m=20 the earlier cut with q in {0,1,2,3,4,5,7} has
mass 0.44125. Summing the integer floors for its complement gives
at least 0.138005 per step from every state in the cut. For the
literal pair walk the stationary conditional exit probability is
0.004172. See [the earlier exact search](../20261217-124821-local-cycle-cuts/report.md).
The global mixing argument also controls cuts that split profiles.

## Run it

In this directory with Python 3.14.4 and no third-party packages,
the following commands generate two exact words, an exact word by
the reversible version, and a fixed-time state respectively.
The fixed-time option by itself gives no exactness certificate.

```sh
python3 -B walk.py 100 20 --count 2
python3 -B walk.py 100 20 --reversible
python3 -B walk.py 100 20 --steps 500
```

The CLI prints one-based pairs. The Python API uses zero-based pairs.
For a fixed starting word one can use the following calls.

```python
from random import SystemRandom
from codebook import Grouped
from walk import make_cursor, exact
from observe import Observer

book = Grouped(100, 20)
initial = ((0, 1),) * 20
cursor = make_cursor(book, book.encode(initial))
rng = SystemRandom()
moves = exact(cursor, rng)
sample = book.decode(cursor.read())

watch = Observer(cursor, book.intervals())
for _ in range(10):
    watch.step(rng)
    print(watch.profile())
```

When using the optional observer, step through its wrapper to keep the
index current. Rebuild the observer after updating the cursor separately.
It needs extra polynomial read-only tables. It can report the current
(q,v) in O(log(N+m)) bit work without reading out a word.
[Recorded trajectory](trace.html) includes a slider and jumps to cut
crossings. Its 129 frames were decoded after each step for illustration.
The trace is seeded and makes no statistical claim.

## Audit

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Persistent motion | Uniform global fiber | Yes | Yes | All tiny lifted columns and successful passage masses | Promote for review |
| Reversible motion | Same | Yes | Yes | Same plus detailed balance | Promote for review |
| Auxiliary digit recycling | Equal multiplicity | Yes | Encoding covers all words | Both rank directions and profile sizes | Promote for review |
| Profile observer | Exact q and v | Unchanged | Tracks either walk | Full-rank comparison at every recorded step | Keep |

- Exhausted all 184,320 ranks for the reordered code at N=4,m=4,
  including all 1,536 auxiliary values for each word. Checked all
  3,936 words at N=4,m=6 with four auxiliary values each.
- Checked 4,329 lifted rows over 18 small interval settings, including
  short leading digits to stress rejections. Enumerated successful
  path weights with integer arithmetic. Tests included repeated
  crossings of a suffix digit.
- Verified 1,206 seeded exact stops across both walks. At N=100,m=20
  the persistent walk averaged 163.42 steps and the reversible walk
  4536.35 in 48 trials each. These are finite observations.
- Compared 36,864 observer updates with full rank lookup and checked
  324 decoded words. The example uses ordinary finite test seeds.
- The complete new argument has an internal audit. Independent proof
  review of the Section 36 dependency and Section 38 remains open.
  No claim of rapid mixing for literal small edits at all lengths
  follows. The previous impossibility theorem still applies there.
