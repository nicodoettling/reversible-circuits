# Length refresh verification

2026-12-16. Git HEAD c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b
with prior worktree changes. Python 3.14.4 standard library. Run at
the repository root using

```sh
cd experiments/20261216-130439-length-refresh
python3 -B check.py > results.jsonl
python3 -B extra.py > extra.jsonl
python3 -B timing.py > timing.jsonl
sha256sum *jsonl
```

Both correctness checks replayed into temporary files with identical
bytes. Timing values vary with machine and load.

```
ae2feb501dc4a4f3b711a88a0a64dddfa28c8e44d7b996c1b8f15a9433324e17  extra.jsonl
983913a3e0d7c2369c2eb2ac776f40ec1e4b8c1c286d2ad1c236033944d1989a  results.jsonl
42e547b7f963641fa4e87986124c6fb038a06649fa81407ea808728955cfe5fe  timing.jsonl
```

The program imports the following uncommitted sources from sibling
experiments. Hashes from the verification run follow.

```
840dcc92d9c2ef388b9b84912f8d0fdd69ff8f735388bfeb1064ae065dc64153  ../20261216-114740-reversible-cap-jump/jump.py
9022ad39d0e6f2cb51dc8e7502f1afb73c05235b723a6e257bd5ee9f831f58b4  ../20261216-114740-reversible-cap-jump/small_support.py
c730fd87e40f07fec066a711160023cbc615f3b1e050ed59af5b6fe337e2a871  ../20261216-114740-reversible-cap-jump/flagged.py
744f1e273a0245d374727e8a8fac41b04087fdcf69bd42c48abf4e8d1e587a74  ../20261215-184458-short-identity-extraction/sampler.py
```

Products act rightmost first. Edges are sorted zero-based pairs.
All tests target uniform full identity fibers either at fixed length
or conditional on length under the specified mean laws. This checks
rank multiplicity, stationary kernels and direct samples. No trajectory
burn-in, thinning or convergence estimates are used.

- Exhaustive fixed code tests at (N,m) = (2,0), (2,4), (3,2), (3,4),
  (4,4), (4,6), (3,8), plus odd rejection. All local bond replacements
  are checked in both directions. Count comparisons use N=2 through 8,
  even lengths 0 through 16. The literal connected decoder is compared
  to all connected words at (3,6), (4,6), (3,8). Check every rank of
  one first-edge slice at (4,8) and endpoints and midpoint of all
  six slices, and force the raw tree decoder at (3,8).
- For N=2,3,4, intervals [0,8], [0,6], [0,4], use squared weights
  1/13, 1 and 3/2. Test root containment, per-word masses, mean and
  detailed balance. Bracket the N=4 mean 10 root at the default bounds.
- Each seed 71, 991 and 1543 drives 12 independent bounded draws and
  one step per draw at (2,0), (2,3), (3,7/2), (4,10), (4,96), (5,2)
  with the second coordinate the mean. Test 40 dyadic attempts and
  independent one-step moves from a valid constant word at (3,4),
  (4,4), (4,6), (5,8), (16,12), (40,20). The first draft of the
  replay initialized a constant word of half the required length.
  Corrected it to m copies and asserted the literal output length.
- Capacity rows compare the original six-gate policy to the final two
  optional count improvements at the even floor of
  (N² ceil(log2(N+1))^4)^(1/3)/6 for N=16,20,30,40,60,80,100
  and at N=m=20,40,60. The function basic_bounds retains this pilot
  grid. The final length window uses bounds and the first failure
  test in (LR.10), checked for N=2,3,4,8,12,16,20,30,40,60,80,100.
  The constant is evaluated by bisection and compared with 10,000
  grid points. The proof of the maximum is analytic.
- extra.py tests every prefix of the connected (3,4) and (4,6)
  identities. For N=2 through 8 it checks 0 through 2d+4 half lengths
  against a cycle-type recursion, including moments beyond interpolation.
  It checks scaled squared weights 1/3 and 5/6, and the empty mass
  at mean 4. Each seed above drives 40 independent uncapped draws at
  (3,6), four forced long outputs of length 52, one half-lazy step
  and a bounded lower-zero draw and step with thin_bits=3. The first
  uncapped implementation used the full table for every short output.
  Switched to the sparse decoder through S, as in the proof. Test that
  lengths 0, 2 and 4 at N=8 now bypass the fallback for every seed.
- timing.py uses Python process CPU time, Linux x86_64 on an Intel Core
  Ultra 7 265U. Each seed 71, 991 and 1543 runs 500 dyadic attempts
  per (20,10), (40,20), (100,48) and (60,60) in a fresh process. Time
  setup from Code construction, excluding imports. Include failed
  attempts and on-demand decoder cache fills, and verify all successes
  after the timed calls. Report the median of the three setup times and
  the mean of all 1500 attempt times for each pair.

All printed probabilities derived from counts are floating renderings.
The sampler uses integer and rational operations. The two-buffer microstep
construction is outside the timing and correctness checks.
