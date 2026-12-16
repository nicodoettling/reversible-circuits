# Changing the move without biasing the walk

**Verdict.** Keep a fixed local branch. Add a reversible jump with a
reverse probability computed for the same exterior. This gives rapid
exit from a specified rare trap. On the balanced family the proposed
jump still mixes exponentially slowly. A separate randomized prefix
update gives a worst-case mixing theorem at longer lengths.

[Proof in Section 25](../../papers/transposition_identity_samplers/sections/targeted_jumps.tex)
· [Claim ledger](claim-ledger.md) · [Reproduction](run_manifest.md)
· [Finite capacity data](results.jsonl) · [Exact checks](results.json)

All proof claims below are single-session author arguments awaiting
independent review. Computation checks finite cases only. Products act
rightmost first. Time and bit cost are polynomial in explicit N,m where
claimed. The number of wires log2(N) is a different parameter.

## Why reweighting alone fails

**Proved in the existing manuscript.** At the balanced lengths there
is a cut with roughly half the stationary mass on either side. Except
on an exponentially small part of the capped side, no change of at most
delta m positions can cross it. Giving a boundary state exit probability
one would still leave exponentially little flow. Theorem 24.4 already
allows state-dependent probabilities and nonreversible stationary walks.
For a fixed bound on changed positions, the rare-cap result extends the
worst-case obstruction over an interval of lengths.

A weight test follows in Section 25.2. If p is the stationary chance
of actually changing more than delta m positions, the mixing time
at balance is at least c/(p+exp(-c' m)). Thus even a very smart
large proposal must make genuine large edits with at least inverse
polynomial frequency there. This is a necessary condition only.

**Refuted shortcut.** Turning on a uniform refresh only while stuck
typically destroys uniform stationarity. On S3 at length four, refresh
only if the first two gates coincide. A state outside the flag set
keeps all its mass and receives more from the flag set. This gives 324
asymmetric ordered entries. The toy two-direction test has equal
entries in both directions for all 729 ordered pairs.

## Sparse identity words

**Proved.** For the uniform global law on ordered identity words, keep
a half hold, use an active adjacent-pair heat bath with probability 1/4,
a jump with probability 1/8 and a second move with probability 1/8 to
leave the destination set. The local branch selects a uniform
nonwrapping bond and resamples its gates uniformly at fixed product.
The manuscript also covers the active project {3,4,5} rule in its
place. In that case select a uniform feasible width and uniform
nonwrapping start, with L at least the largest feasible width.
The implementation uses pairs.

A capped word has no support component with more than 2K gates. Freeze
entire components in order of first occurrence until at most L positions
remain. The frozen slots can be scattered. Refuse an over-cap frozen
component or a batch too small for the rule in Section 25.1.
Use only labels absent from the frozen word. This makes the freezing
decision identical in both directions. The active capped side A has a
code with M possible indices, some invalid. The destination set B has
exactly D indices. All choices of B are functions of this shared fiber.
A new choice based only on what looks good from the current word
would need a new balance proof.

Draw uniformly from max(M,D) indices. From A take that destination
if it exists and hold otherwise. From B take the decoded capped word
if valid. Otherwise take a fresh uniform destination. Each cross
probability on the jump branch is exactly 1/max(M,D) from either side.
All other words hold on that branch. The second move changes the last
two active gates or relabels the active support and leaves B with
probability at least 1/2 from every destination.

For a capped start the jump contributes exactly D/(8 max(M,D)) to
one-step exit. If all capped inputs are eligible with D>=M the mean
time to first exit is at most eight. Every subset of the cap plus
its designated destinations has conditional escape at least 1/32
with fixed priority. Theorem 25.1 guarantees these conditions for
large N, even L rounded up from C N^(2/3)(log N)^(4/3), L<=m<=N
even, 1<=K<=eta L for suitable absolute C and eta. It includes the
rare caps of order N/sqrt(m) in the overlapping range. At stationarity
the chance of changing more than two slots is exp(-Omega(L)).
Identifying a batch can still take time polynomial in N and m.

### Finite decision test

Use the exact integers M and D. The following entries have L=m so
the test is identical at all capped starts. K=2 means four gates.

N | m | K | support cutoff | D/max(M,D) on the jump branch | jump contribution per step
---|---|---|---|---|---
4 | 4 | 1 | 12 | 1 | 1/8
8 | 8 | 2 | 15 | 0.01125 | 0.001406
20 | 20 | 2 | 18 | 1 | 1/8
100 | 40 | 2 | 24 | 0.000006865 | 0.000000858
100 | 100 | 2 | 24 | 0.000000002954 | 0.000000000369
100 | 100 | 2 | 29 | 1 | 1/8

The first version had excessive unused codes and a forced suffix.
At N=m=20,K=2 it gave about 6.1e-11 per attempt. Exact three-label
codes and an optional full-support count gave 0.89963 with an interim
pooled rule. That rule also allowed capped-to-capped moves, which
prevented a bound using only the mass of destinations. The final
crossing rule removes those moves and gives 1 here. Invalid reverse
codes now generate fresh destinations. The checkpoint describes an
earlier design. The data fields initial_probability and pooled_probability
preserve both comparisons. The cutoff matters and constants from
the asymptotic proof should never substitute for the finite test.

**Unresolved.** On the range of the escape theorem the global gap
is within a factor 26 of the gap after contracting each successful
A union B within its exterior. The first open lemma is an inverse
polynomial lower bound in N,m on that projected gap.

**Refuted on the balanced family.** For any macroscopic batch there,
both designated destination constructions have exponentially small
stationary mass. All nontrivial jumps touch one of them. Small jumps
already fall under Theorem 24.4. The resulting chain remains
exponentially slow by Proposition 25.2. A future reversible proposal
must put inverse-polynomial flow through words of appreciable aggregate
mass on both sides. A full conditional refresh with an efficient
implementation in this sparse regime would require a further result.

## Long words

**Proved.** For N>=3 and any fixed endpoint of feasible parity choose
one prefix of length C N log(N+1)<=ell<=m/2. Keep the half hold and
the local branch of probability 1/4. The remaining 1/4 uses a fair
coin to test the current prefix or a fresh independent pilot. A
failed marking or a missing repeated gate in one of three lists is
the warning. On a warning use one unnormalized Section 22 trial to
fill the prefix or complete the pilot at the required product.
Hold on a negative test or failed trial.

If p(x) is the warning probability, the off-diagonal probability
on the repair branch between words with matching exterior is a common
constant times p(x)+p(y). No numerical evaluation of p is needed.
Repeating a trial until success could destroy this identity. The
good-word comparison from Section 24 and the repair of exceptional
words give gap at least c/(m^17 d^14) for d=N(N-1)/2. At stationarity
the probability of calling the completion trial in a step is at most
C' exp(-c' ell/N). Generating and testing the pilot still costs work.
This is worst-case polynomial mixing of the augmented chain only.
The prefix can have order N log N gates.

## How to tune and run

The default is the stronger exit bound above. For either chain choose
a fixed positive integer extra_period=q. On either extra branch, proceed
with probability 1/q before any test and hold otherwise. Symmetry is
preserved, and all exit and gap lower bounds lose at most a factor q.
Set q=L or ell respectively to limit expected changed positions to
3/4 from every word with pair updates. This counts repeated states and
still permits occasional large changes.

From this directory a short example is

```python
from random import Random
import jump
import flagged

rng = Random(71)
w = tuple((i, i+1) for i in range(0,20,2) for _ in range(2))
fiber = jump.Fiber(20, w, 20, 2, cutoff=18)
assert fiber.mode == 'cap' and fiber.D >= jump.Caps(20, 10, 2).size
w = jump.step(20, w, 20, 2, rng, cutoff=18)

ell = 2 * flagged.direct.threshold(4)
x = ((0,1),) * (2*ell)
x = flagged.step(4, x, ell, rng, extra_period=ell)
```

The example shows the interface at feasible trial lengths. The mixing
constant C is asymptotic. Supply a valid word, sorted edges and
independent unbiased random choices. For N=2 feasible fibers are
singletons, m=0 has the empty word, m=2 identity words are doubled
edges, and odd identity lengths are infeasible.

## Evidence and dependencies

candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict
---|---|---|---|---|---
Sparse jump plus scatter | uniform fixed-length identity | yes | yes, including changing support-component weights | rational detailed balance on all S3 m=4, S4 m=4,6, both S4 destination variants and one frozen S6 fiber | promote escape, reject balanced mixing
Flagged prefix | uniform fixed endpoint | yes for identity, product preserved in general | yes via local branch and refresh when feasible | toy symmetry, exact marking law, seeded Section 22 trial checks | promote long-word bound
Current-only warning | proposed uniform identity | yes | yes | excess incoming mass outside warning set | reject

All full-matrix tests check every output probability by symmetry and
row sums, which also verifies the stationary laws of prefix cycles,
position edges, multiplicities, adjacent repeats, support, weighted
components and window products. The frozen test isolates both extra
branches on 120 words. The independent enumeration includes minimal
connected factorizations on four labels. At N=5,r=8,K=3 all 1,039,290
codes gave exactly 85,890 distinct valid words once each and 953,400
invalid indices. Seeded replays are implementation checks only.

The main proved inputs are the manuscript's constructive all-endpoint
pair connectivity, (CB.4), (CB.7), (UP.4), (EX.5) and the good-input
part of Theorem 24.3. The balanced limitation uses Theorem 24.4.
The historical AGENTS.md summary predates the constructive proof of
connectivity and the later quantitative results. No Hurwitz orbit
classification or conjectural connected gap is used here.
