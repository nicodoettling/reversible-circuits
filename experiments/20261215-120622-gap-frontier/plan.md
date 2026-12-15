# Gap-frontier investigation

Started 2026-12-15 12:06:22 UTC at commit ae4bfc43122cb495b03c754588730fa61727cf97. User authorization: close the gap between fast and slow mixing; stop after two hours if no improvement is found. Prior authorization also covers committing and pushing all results to main.

Target: global uniform ordered identity transposition words Omega(N,m). Products act rightmost first. The pair chain is lazy with probability 1/2, then uniformly chooses one of m-1 adjacent pairs for exact same-product refresh. K345 is lazy with probability 1/2, then uniformly chooses among feasible lengths {3,4,5}, then a nonwrapping window for exact same-product refresh. N and m are explicit input parameters, not logarithmic wire counts.

Baseline: exponential slow mixing on C N^(2/3)(log N)^(4/3) <= m <= epsilon N; sufficient dense threshold C N^4 log N with gap c/(m^5 d^4), d=binom(N,2). Seek a lower dense threshold, stronger quantitative gap, or extended sparse bottleneck. Retain negative findings.

Roles: reset_excursions studies arbitrary prescribed-word coupling; dense_alternatives studies encoding/Dirichlet comparisons and independently audits resets; sparse_band studies cap conductance and sparse extension. Workers own only their role directories. The coordinator audits and integrates durable results.

Named obligations: avoid survival-conditioned reset uniformity; prove genuine all-root synchronization rather than a pairwise statement; preserve the global uniform bridge target; verify same-product connector routes and instruction density; audit any external connected-count recurrence before promoting sparse consequences.

Checks: exact compatible-instruction enumeration, finite route checks, rational local triple-gap certificates, boundary cases N=2 and m odd/0/2, and independent small decisive reruns. Finite checks are falsification attempts, not asymptotic proofs. No sampler kernel is changed.

No-progress time limit: 2026-12-15 14:06:22 UTC. Current candidate improvements remain separate from accepted baseline until coordinator audit.
