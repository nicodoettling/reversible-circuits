# Clean bounded rewrite-history attack report

Date: 2026-12-04 (Europe/Berlin). Baseline commit:
`374412dfd1ede8920b5275d210316f06997bbc91`.

**Verdict: reject these tested finite sizes as hard instances; keep the
asymptotic question unresolved.** All 39 distinct main-schedule circuits
examined at n=4,5,6,7 eventually yielded accepted blind witnesses. Initial
budgets sometimes failed, and those records are retained. The successful
witnesses are explicit fixed-length local rewrite paths to arbitrary
palindromes, not merely identity tests or circuit simplifications.

This worker's first recorded tool time was 12:51:44 UTC; all benchmark jobs
were complete by 13:01:23 UTC. Documentation followed. This role does not
claim a standalone twenty-minute attack pass: the coordinator owns timing
and other parallel workers' activity. No n=8 job was started, and no job is
left running. The requested n=8 extension was superseded by the coordinator's
instruction to finish documentation without further computation.

## Exact target and implementation

For n>=4, use the complete distinct NOT/CNOT/Toffoli alphabet, with unordered
Toffoli controls. Products act rightmost first. A uniformly sampled h-gate
word is concatenated with its reversal, where m=2h. Run T updates: hold with
probability 1/2, otherwise choose a feasible length uniformly from {2,3,4,5},
choose a nonwrapping window uniformly, and replace it uniformly in its exact
same-product fiber. This defines the output law; no global-uniform assertion
is made. The frozen main family is m(n)=2n², T(n)=m(n)². n=4,5 were frozen
before initial results; n=6,7 are explicit scaling extensions of that same
family, not revised definitions.

`core.py` implements the full kernel. It precomputes all words and products
through length three. A length-r fiber is split at a=floor(r/2). For each
left-product bucket P, it joins the right bucket P^-1 target. Each pair of
buckets receives weight |left|*|right|; a uniform integer over the total weight
selects a unique concatenated word. Every length-r word has exactly one such
split, proving exact uniformity of the refresh. There is no truncated
rejection sampler or heuristic substitute in generation.

The diagnostic implementation stores full 2^n-point permutations, so its
memory/runtime are not an efficient asymptotic n-wire implementation. Exact
constant-length equality checks and finite fiber enumeration have a separate
polynomial implementation by examining at most thirty involved wires. That
observation supplies no success-probability guarantee for the attack.

Core validation passed 24,735 stored-word/product comparisons, exhaustive
fiber-count comparisons for n<=2, and generation plus forward/reversed witness
checks for n=1..4 and m=0,2,4,6,16. The exact alphabet, product composition,
and byte translation formulas are explicit in the script.

## Blind attacks and accepted witnesses

Attack functions receive only the public word, core, public T, and an
independent attack seed (generation seed +100000). They never receive the
planted seed or planted history. Planted histories are retained separately in
raw records as positive verification controls.

The commuting-cancellation stage looks for equal gates whose intervening
gates commute with them. Legal two-gate swaps bring them together. Legal
three-gate moves `a a b -> b a a` transport each cancelled pair into padding
without changing word length. Once the whole word consists of doubled
pairs, legal moves `a b b -> b b a` nest the pairs into a palindrome.

The successful attack alternates this constructive cancellation with exact
same-product random refreshes focused on the remaining active prefix. It
restarts independently if a trajectory fails within the iteration or witness
budget. The attack kernel need not be the generator kernel: every chosen move
must instead pass the public relation verifier. The generator always uses the
frozen full K.

A separate template attack scans exact local fibers for replacements that
immediately improve cancellation, with random plateau perturbations. It
succeeds on the six tested n=6 main circuits, usually producing shorter paths
but with additional candidate evaluation cost.

For every reported success the script verifies all local equalities,
replays the complete path from the supplied word to the recovered palindrome,
and checks path length <=T. Reverse the recorded path to obtain the
seed-to-published-word witness required by the clean search relation.

## Results, including failures and adaptation

The first six main seeds were 101,211,307,401,503,607. The n=7 extension used
101,211,307. Fresh heldout seeds are explicit in the manifest and raw records.

| File | n,m,T | Budget | Successes | Accepted path lengths |
|---|---|---|---:|---:|
| `commute-main4.jsonl` | 4,32,1024 | commuting only | 0/6 | — |
| `refresh-main4.jsonl` | 4,32,1024 | 96 restarts ×64 steps | 6/6 | 247–304 |
| `refresh-main5.jsonl` | 5,50,2500 | 96×64 | 3/6 | 620–661 |
| `refresh-main5-extended.jsonl` | 5,50,2500 | 128×256; adaptive rerun | 4/4 | 751–844 |
| `refresh-heldout5.jsonl` | 5,50,2500 | 128×256; twelve fresh seeds | 12/12 | 625–831 |
| `refresh-main6.jsonl` | 6,72,5184 | 96×128; first three seeds | 2/3 | 1315–2772 |
| `refresh-main6-extended.jsonl` | 6,72,5184 | 128×512; six seeds | 6/6 | 1348–1566 |
| `refresh-heldout6.jsonl` | 6,72,5184 | 128×512; six fresh seeds | 6/6 | 1359–1634 |
| `templates-main6.jsonl` | 6,72,5184 | 8×64 | 6/6 | 1273–1346 |
| `refresh-main7.jsonl` | 7,98,9604 | 128×1024; three seeds | 3/3 | 2522–2793 |
| `refresh-control4.jsonl` | 4,32,32 | 16×16 | 0/6 | — |
| `zero-controls.jsonl` | 4,32,0 | immediate palindrome check | 3/3 | 0 |

The n=5 adaptive rerun includes seeds 101,211,503,607: three initial failures
and one previously successful seed. It must not be added to the earlier six
as independent samples. Likewise n=6 repeated and template runs reuse main
circuits. Deduplicating by (n,m,T,generation seed) gives 39 distinct main
circuits and eventual accepted witnesses for all 39. The fresh heldout n=5
and n=6 batches total eighteen circuits and all succeed under the budgets
chosen before those batches.

Measured attack times (excluding alphabet/fiber precomputation and source
sampling) were 0.012–0.789 seconds for the initial n=4 batch, 0.049–2.251
seconds for the n=5 heldout batch, 0.181–26.204 seconds for the n=6 heldout
batch, and 1.836–8.775 seconds for n=7. n=7 exact generation took
24.735–27.461 seconds per circuit. Hardware contention and caching differ
between runs, so these are recorded operational timings rather than a
controlled runtime comparison. During development the commutation matrix
was cached; this changes runtime, not the underlying equality criterion.
An immediate-palindrome shortcut was added for the T=0 positive control.

The T=m short-time controls fail for this particular router while their
planted witnesses have only 7–16 nontrivial moves. This illustrates its
incompleteness and the importance of enforcing the path budget; it is not
evidence that short-time outputs are hard. The router often spends far more
than T=m moves compiling its cancellation strategy.

## Certificate evidence and scope limits

Every JSONL attack record includes the full public word, baseline seed and
history, success flag, recovered palindrome, and complete accepted
`attack_certificate` (triples of index, old block, new block). Failed records
retain generation and attack seeds, attempted iterations and minimal
unreduced length. Thus unsuccessful initial budgets are not hidden.

`independent_verify.py` uses scalar bit-level gate evaluation over every
input, independently of the byte-composition code. The recorded independent
check `verification-initial.json` covers 18 records, fifteen successful attack
certificates, and 28,849 local moves, including source-history checks. All
passed. The remaining records passed their exact per-run replay checks;
the coordinator can run the scalar checker over all finalized files. Do not
claim an independent full-data audit from this partial verifier run.

`profile6.json` records 884,736 length-three words across 405,206 products,
1.923 seconds to build the core, and 204,548 KiB peak RSS. No n=8 benchmark was
attempted. The available finite sizes do not reveal an asymptotic running
time or success rate. There is no proof that every generated word can be
routed efficiently, no reduction from/to LPN, and no refutation of an
asymptotic hardness statement at growing n. What is refuted is treating these
tested finite parameters as hard under the public any-witness interface.

No shared project files, manuscript, skill, commit, package installation or
remote were modified by this worker. All artifacts are in this role directory.

## Claim ledger

| Claim | Status | Assumptions/evidence | Action |
|---|---|---|---|
| Generator uses exact full compact K | Proved implementation identity plus checks | Complete MITM buckets; uniform weighted join | Keep as benchmark |
| Each recorded success is an accepted bounded witness | Verified finite fact | Full certificate and replay; partial independent scalar audit | Keep |
| Eventual success on39 distinct main circuits n4..7 | Empirical finite fact | Deduplicated raw records; adaptive budgets disclosed | Reject these finite sizes as hard |
| Initial budgets can fail despite known short witness | Empirical finite fact | All failures and planted controls retained | Router is incomplete |
| Polynomial-time asymptotic inversion with nonnegligible success | Unresolved | No growth theorem; full-table implementation exponential in n | Do not promote |
