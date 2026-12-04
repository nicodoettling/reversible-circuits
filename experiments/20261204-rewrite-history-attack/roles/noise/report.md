# Noisy bounded-history attack report

**Verdict: reject the tested small instances as security evidence; retain the
growing main schedule as unresolved.** A blinded endpoint-repair and local
routing pipeline produces complete accepted witnesses at the proposed main
noise rate. The implementation uses full permutation tables, and these
finite attacks do not prove a polynomial-in-n asymptotic break. Separately,
polynomial-time syntactic attacks rigorously exclude broad high-noise regimes.

## Target and adversary

The exact generator and noise match plan.md: distinct NCT gates uniformly,
rightmost-first products, m=2n^2, T=m^2, half-lazy same-product nonwrapping
windows {2,3,4,5}, and t=floor(m/16) uniformly marked replacement slots. The
adversary gets the entire Y and public parameters. Its answer is any nearby
identity word W' plus <=T legal moves connecting W' to any literal
palindrome. It never uses the sampled clean W, seed palindrome, original
fault positions, or sampled history to construct an answer.

The hidden originals are retained only for generation checks and a diagnostic
flag. They are not passed to endpoint_repairs or the routing routine. Full
certificates, candidate rank, path length, observed Y, and success/failure
are saved in the JSONL artifacts. A path is stored W'->palindrome; reversing
it supplies the formal verifier's palindrome->W' witness.

## Formal exclusions

Complete proofs and exceptional cases are in proofs.md. The new claims are:

* **Proved:** literal-palindrome distance is h minus the number of equal
  mirror pairs. With a=h-t, zero-step success is at least
  Pr[Bin(ceil(t/2),1/d)>=a]. Every fixed slack a below half has inverse-
  polynomial success >=d^-a when t>=2a-1, for arbitrary T.
* **Proved:** an O(m^3) interval DP computes the minimum Hamming repair into
  freely cancelling involution words. Every output has a constructive local
  route of <=h^2 length-2/3 moves to a palindrome. This attack uses no semantic
  evaluations and succeeds whenever that DP repair distance is <=t.
* **Proved:** with q=ceil(sqrt d), b=floor(m/(12q)), T>=h^2, t>=m/3 and
  h-t<=b/4, that DP attack succeeds with probability at least
  max(0,1-2b exp(-q/4)-exp(-b/16)), for every clean-word law. At m=2n^2 this
  excludes a growing Theta(sqrt n) slack below half with asymptotically
  overwhelming success. The theory worker independently checked the constants,
  pairwise-independence argument, and noncrossing parity construction.

These high-noise theorems do not reach the main t=floor(m/16). No failed test
is presented as evidence that the surviving main rate is secure.

## Main finite attack

An exact endpoint equation transports each candidate gate correction by the
original observed prefix. A hash join enumerates nearby words with identity
endpoint for at most three corrections. This is O((md)^2 2^n) time and
O(md 2^n) memory in the implemented full-table representation. Up to sixteen
distinct candidates are tried in a fixed order, each passed to the routing
worker's random-refresh/cancellation attack. Only replayed certificates with
at most T moves count; endpoint identity alone does not count.

Initial exploratory routing budgets (64 restarts,32 steps) succeeded in 4/8
n4 instances and 2/8 n5 instances. Those failures are retained. Longer
trajectories were decisive: n4 at 512 restarts,128 steps succeeded 8/8; n5 at
128 restarts,512 steps succeeded 8/8. An intervening 512-by-128 n5 run still
failed seed5 and is also retained. This is an adaptive attack-development
sequence, not independent trials whose counts should be added.

The initial n4 endpoint stage took approximately 7-17ms per case; n5 took
7.4-7.6 seconds per case. The final successful n5 routing stage took 25-179ms.
These are elapsed timings on this shared machine, not optimized scaling
claims. Successful words often differ from the original clean W.

Eight further seeds per n were reserved after choosing the 128-restart,
512-step routing budget. They succeeded 8/8 at each n. Across the distinct
sixteen seeds per n, the strongest attempted attack succeeded 16/16 at n4
and 16/16 at n5; adaptive reruns are not counted as additional samples.

| n | m | T | t | Distinct successes | Held-out successes | Route lengths | Nonoriginal accepted endpoints |
|---|---|---|---|---|---|---|---|
| 4 | 32 | 1024 | 2 | 16/16 | 8/8 | 230-726 | 6/16 |
| 5 | 50 | 2500 | 3 | 16/16 | 8/8 | 575-938 | 11/16 |

Final counts and timings are recorded in summary.json; the full raw files
retain every sample, including the failed earlier attack budgets.

## Noise-rate sweep and exact checks

The zero-step palindrome and free-pair DP attacks were tested on 64 independent
exact clean samples per n and eight marked-slot budgets each, for 1024 total
cases. These attacks failed all main-rate samples: 0/64 at n4,t2 and 0/64 at
n5,t3. At n4,m32 the DP succeeded 3/64 at t8, 51/64 at t12 and 64/64 at t14.
At n5,m50 it succeeded 64/64 at t21 and above. Literal-palindrome repair was
weaker, including 0/64 at n4,t12 and 2/64 at n5,t21. These are finite samples
from the declared generator, not uniform identity words or a limiting law.

The deterministic checks in exact_checks.json include 909 optimal-palindrome
cases,4096 conditional-noise-mask cases,9270 tiny endpoint-repair cases, and
4369 exhaustive free-DP/route cases over the n2 four-gate alphabet through
even length6. Independent bit-level certificate replay is in verify_saved.py
and certificate_verification.json; it does not import the sampler's Core.
The exact NCT generator validation is owned and recorded by the routing role.

| Candidate | Claimed target | Identity ok | Crosses components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Literal palindrome repair | Noisy exact compact K^T source | Repaired word yes | Not applicable, zero-step witness | Optimal mirror distance; exact-mask theorem | Breaks t near half |
| Free-pair DP repair | Same source, any clean law allowed by theorem | Repaired word yes | Uses pair refresh and pair slides; no global claim | Exhaustive DP and <=h^2 certificate checks | Breaks specified high-noise range |
| Endpoint correction plus blind router | Main n4/n5 source | Every accepted W' verified | Exact declared moves; no global connectivity assertion | Full local certificates; held-out cases | Finite attacks succeed; growing asymptotic case unresolved |

## Claims and limitations

| Claim | Status | Assumptions | Evidence | Action |
|---|---|---|---|---|
| Fixed slack below half is insecure | Proved | Alphabet polynomial in n; constant slack; any T | proofs.md Section1 | Exclude |
| DP constructs any-witness repairs in polynomial time | Proved | Involutions, length2/3 moves,T>=h^2 | proofs.md Section2; exhaustive checks | Keep attack |
| Birthday bound excludes growing high-noise slack | Proved, correlated internal review | Explicit Section3 conditions | proofs.md; theory worker audit | Exclude |
| Main small instances admit accepted attack certificates | Empirical, exactly verified per instance | n4/n5, stated seeds and resource bounds | JSONL and independent verifier | Reject as finite security examples |
| Main schedule is asymptotically broken | Unresolved | Would require a polynomial-in-n successful algorithm | Full-table and t<=3 limitations | Do not assert |
| Failure to recover original history implies security | Refuted as criterion | Any-witness verifier | Nonoriginal accepted endpoints | Use actual acceptance relation |

Commands, fixed seeds, Python/platform, and starting commit are in
run_manifest.json. Only this role directory was written. No package install,
shared-document edit, commit, push or external communication was performed.
