# Separate longer-program variant probe

Date: 2026-12-05. This is a follow-up diagnostic, not a change to the frozen
T=m^2 assumption. Fix n=5,d=55,m=50,t=3, and replace T by 4m^2=10,000 or
16m^2=40,000. Recompute the public offset width b using the original formula;
this gives b=88 and b=90 respectively. The exact `Encoder` from the empirical
role is imported read-only. Source, noise, window choices, laziness and
same-product cyclic-rank maps are unchanged. Products act rightmost first.

Freeze the previously selected classifier: accept planted when the number of
gate labels having odd multiplicity is at most 16. There is no retraining on
these samples. For each T, use sixteen independent planted instances, split
between two seed groups, 17011 and 29021; all exact expanded seeds and program
seeds are recorded. Check every clean sample evaluates to identity. The raw
file retains source, clean word, noisy word, corrupted positions, both odd
counts, full reproduction seeds and a hash of the public program.

The null law is unchanged by T. Independently recomputing its occupancy
recurrence gives

    Pr_U[odd_count(U)<=16] = 0.035368316702690986.

For completeness, start with integer counts A_0(0)=1 and iterate
A_(j+1)(k+1)+=(d-k)A_j(k), A_(j+1)(k-1)+=k A_j(k); divide the sum over k<=16
after m steps by d^m. This is exact counting, with no Monte Carlo uncertainty.
Only the planted acceptance probabilities have sampling uncertainty.

Results are recorded in `runtime-probe-summary.json` and
`runtime-probe-results.jsonl`. The implementation is `runtime_probe.py`.
Command: `python3 experiments/20261205-public-rewrite-code-attack/roles/decoder/runtime_probe.py`.
Python 3.12.3, standard library only, source commit
b96b214f636af3e865bf3eb3bbf44859205d1a13. The finite exact backend uses 2^n
truth tables; the odd-count distinguisher itself only counts gate labels and
is polynomial in compact input size.

| T | planted accepted | planted rate | Wilson 95% interval | null rate | empirical advantage |
|---|---:|---:|---|---:|---:|
| 4m^2=10,000 | 11/16 | 0.6875 | [0.4440,0.8584] | 0.0353683 | 0.652132 |
| 16m^2=40,000 | 9/16 | 0.5625 | [0.3318,0.7690] | 0.0353683 | 0.527132 |

Both runs completed in 106.9 seconds combined. **Empirical verdict: the
fixed classifier retains substantial leakage at both larger runtimes.**
Increasing the number of local updates by factors of four or sixteen does
not remove this attack at n=5 in these samples. The smaller observed rate
at 16m^2 is compatible with additional scrambling, but the small samples
and overlapping intervals do not establish a quantitative decay trend.
These are sixteen independent samples per variant, not evidence that the
chain reached stationarity. No asymptotic mixing or cryptographic-security
inference is justified by this fixed n, and no global impossibility for a
different growing T(n) is claimed.
