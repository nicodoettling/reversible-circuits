# W1 evidence 01

13 Dec 2026 UTC. Base 4b5cb79bf83783255d84557a24dc89490fa559d1. Scripts and inputs were preserved in the campaign worktree pending coordinator commit. The [bounded-job ledger](../../../research-campaigns/quadratic-lwe-bridges-20261213/jobs.json) pins the exact commands, source hashes and output receipts at execution. Python 3.14.4, standard library only. J002 seeds 1907 and 52013 for deterministic script replay, J003 no RNG. Source hashes are also in each JSON result. Every calculation ran via coordinator reservation after the inert preflight. The role itself neither launched jobs nor changed resource controls.

## Commands

J002, 20:41:33–39 UTC. [check_law_v1.py](check_law_v1.py) imports the two samplers and [literal_v1.py](literal_v1.py). [Results](results-law-01.json) SHA-256 7989b8fe5b031831ecec347fafd40651f34b5b749ad14d8e6ebc73cd2610da14.

```
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/quadratic-lwe-bridges-20261213/attempts/000001/run.json --timeout 120 --memory-gib 2 -- /usr/bin/python3 -B experiments/20261213-quadratic-lwe-bridges/w1/check_law_v1.py results-law-01.json
```

J003, 20:43:14–43 UTC. [check_two_v1.py](check_two_v1.py) imports the four J002 files. [Results](results-two-01.json) SHA-256 8e49dfade6d2cd761227c20f164f111177db3acf6f20000fb8edd9a39df8e519.

```
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/quadratic-lwe-bridges-20261213/attempts/000001/run.json --timeout 180 --memory-gib 2 -- /usr/bin/python3 -B experiments/20261213-quadratic-lwe-bridges/w1/check_two_v1.py results-two-01.json
```

These are receipts, not permissions for future execution. Replays require an active authorized wrapper and a new filename in the script directory. Each script writes the result once, atomically, and prints its checksum.

## Scope of J002

The seven-tag fixture has k=a=1. The clock test enumerates every one of the 823,543 index strings at length seven, acts on zero directly in reverse position order, and checks the recurrence. The linear part at length seven is identity. Exactly seven schedules close. Lengths 0 through 22 exercise feasibility, with direct comparison of images of zero and a basis vector on impossible examples.

For q=2,4, the data reference operates on actual permutations of q³ points, built from seven explicit data rules. The two tables have q⁴ permutations by breadth-first closure. All one-turn coefficient strings on every clock schedule are evaluated by these literal tables, comparing every accepted word with the independent pivot decoder. Every cut compares prefix multiplicities with the products of forward and inverse suffix endpoint counts conditional on that schedule. At q=4, cut three, the data endpoint weights at offset six range from 8 to 32. Uniform feasible midpoint selection is **refuted** even in this one-schedule conditional law. The permutation and inverse tests also cover 1,120 and 17,920 valid action cases and 98 and 196 invalid clock labels respectively on the listed clock fixtures. A separate commutator sign check distinguishes the two orders at q=4.

At q=16 the one-turn comparison instead uses the explicit A,B,X closure formula, a narrower check. Enumerating all strict padded tapes yields the following complete finite one-turn results.

| q | tape count | exhausted | identity words | strict TV to U |
|---:|---:|---:|---:|---:|
| 2 | 64 | 8 | 56 | 55/448 |
| 4 | 512 | 64 | 448 | 447/3584 |
| 16 | 32768 | 4096 | 28672 | 28671/229376 |

The 16-modulus one-turn TV differs from the Dec 12 statistical offset result because W1's fallback discards the random coefficients too. The prior 3/28 bound pertains to a different implementation. Our fallback puts extra mass on one complete word.

For r=2,3 representative schedules from cyclic or alternating free rows cover distinct class counts, Y presence and ranks. At the two moduli the permutation reference computes W and the counts for every cut of each selected schedule. At q=2,r=2 direct coefficient enumeration verifies the sets of literal words and the pivot rule. All cyclic offsets preserve W. The independent p=9 fixture k=2,a=1,q=4 tests 729 choices of repeated rows and J at each r=2,3,9 without assuming r invertible. This fixture uses zero data and an algebraic clock check. It is not a full enumeration of composite clocks. The mask tests verify all 16 excluded subsets when r=1, and all 15 positive-mass subsets including Y choices for r=2,3, with the corresponding integer normalizers. The trial sampler at q=2,r=2 and fixed seed gave 505 accepted with Y, 125 accepted without Y and 370 rejected in 1,000 trials. These are execution paths only. The exact acceptance probabilities come from J003 and the analytical identities.

The cached-prefix regression reproduces 21/2000 > 1/100 with posterior second incidence 21/221 and rejects the unsupported product bound. No numerical trial is used to establish a negligible event.

| production k | n | p | r | L | result in both seeded calls |
|---:|---:|---:|---:|---:|---|
| 1 | 32 | 7 | 147 | 1029 | default fixed fallback, nonfallback at cap 40 and in exact mode |
| 2 | 271 | 33 | 2226 | 73458 | default fixed fallback, nonfallback at cap 40 and in exact mode |

Production exercises include first, middle and last digit exhaustion, all-zero, all-maximal and intentionally constrained valid digits. The latter are correctness examples only. Each sampled word was checked by its complete group endpoint. The strict default per-digit cap k gives poor small-parameter statistics. The larger cap option in §S of [the proof](proof-law-01.md) gives a direct precision bound. The exact routine has no worst-case time claim. The diagnostic source imposed its own 20 million bit guard, which did not fire.

## Scope of J003

At p=7,r=2 each J has 7⁷ schedules. A left rotation by j slots changes J to J+2j modulo 7 by the column equations. Therefore the full schedule space is the disjoint union of seven rotated copies of J=0. Each copy is counted once even on periodic words, since J differs. W, Y occurrence, number of present classes, rank and full coverage are rotation invariant. Enumerating the 823,543 free rows at J=0 thus covers the relevant counts of all 5,764,801 schedules exactly. A direct coefficient counting DP starts at the identity data permutation. At each literal index it adds counts for every legal coefficient using only the table of composed permutations. Equal complete vectors of q⁴ endpoint counts are cached for reuse. Every W agreed with this DP. There were 401 cached vectors per modulus after two turns. A supplementary r=3 slice used J=0 and the 16,384 free rows over indices 2,3 only, reaching 735 cumulative cached vectors per modulus. This slice is not exhaustive at three turns.

| q | total identities at 2p | full-coverage identities | U missing-class mass | exact E1 acceptance |
|---:|---:|---:|---:|---:|
| 2 | 6,370,166,656 | 5,095,422,976 | 1422705/7109561 | 7109561/11151616 |
| 4 | 7,260,208,291,840 | 5,217,713,127,424 | 5088327/18086855 | 18086855/52631552 |

Under the unweighted F both missing-class probabilities equal 16098/117649. Thus replacing the posterior schedule measure by F exactly is **refuted**. Two q=2 examples in the raw histogram both have d=2 and no Y. Their ranks zero and one give respectively 4096 and 3072 completions. A count depending only on the absent classes' number and Y presence is **refuted**. The J003 E1 normalizer uses all free rows independently of J. It checks the integer cancellation of the proposal tilt, thinning and linear-pivot mass for each representative. Other J values have the same valid-word weights after cancellation. The finite strict TV calculation includes the ordinary occurrence of the fallback word and the entire exhausted and missing-class masses.

All 3,136 aligned q=2 closed pairs were rotated through the seven alignments. Their union has 20,216 words, strictly below 7 times 3,136. For 2,688 pairs with different offsets only the original alignment closes both. With equal offsets each count of valid alignments from one to seven occurs. The two opposite A shifts give 6,272 distinct returns. At q=4 three-turn examples use one one-turn word for each initial offset, all 343 triples and 16 shift pairs for each, giving 5,488 distinct shifted returns. This checks repeated and distinct offsets and negative signs. It does not enumerate all triples.

## Interpretation

| Candidate | Claimed target | Identity on tapes | Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| L1 strict [code](c1_law_v1.py) | negligible TV to global U at quadratic lengths | yes | direct sampling, no orbit kernel | J002 and J003 with explicit fallback | keep |
| E1 [code](c1_exact_v1.py) | exact U, expected-time separate | all terminating tapes, almost sure termination | direct sampling, no orbit kernel | J002 masks, J003 proposal normalization | keep |
| concatenated closed turns | global U or computational hiding | returns | direct construction | J003 and proof §R | reject |

All checks are finite evidence supplementing the proof. They do not prove asymptotic security, acceptance by independent referees or a speedup over general-purpose algorithms.
