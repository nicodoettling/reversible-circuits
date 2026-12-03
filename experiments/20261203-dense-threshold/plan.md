# Dense local-mixing threshold improvement

Date: 2026-12-03 (Europe/Berlin).

## Objective and target

User-authorized proof investigation: sharpen the sufficient dense fast-mixing
threshold and compare it honestly with the known intermediate bottleneck.
Target: global uniform law on ordered length-m transposition words in S_N
whose rightmost-first product is identity, with N>=3 and even m>=4.

Primary kernel P is the half-lazy uniformly scanned adjacent-pair exact
same-product heat bath, with nonwrapping bonds. The project K345 is half-lazy,
chooses uniformly among feasible lengths {3,4,5}, then uniformly among
nonwrapping windows, then uniformly in the same-product block fiber.
Transfer to K345 requires its recorded Dirichlet-form comparison.

## Named obligations

1. Audit and improve the N^-4 prescribed-square progress bound and the
   N^5 log N synchronization-square budget in the November 28 proof.
2. Audit the d=binom(N,2) preparation loss; seek a replacement with bounded
   intermediate density, not only reachable square-rich normal forms.
3. Keep the slow-family quantifier existential in N; identify what is and is
   not known about a transition in m at fixed N.

## Work and ownership

- Coordinator: synthesis, independent decisive checks, claim ledger and any
  durable integration. Does not accept worker verdicts automatically.
- roles/r1-progress: prescribed-square and synchronization optimization.
- roles/r2-preparation: preparation/encoding alternatives and density audit.
- roles/r3-frontier: slow/fast parameter comparison and adversarial audit.

Workers write a checkpoint and final report in their own directory only.
Stop a route at a decisive counterexample, completed proof, or precise missing
lemma; retain negative findings. No commit, push or background campaign launch.

## Checks and failure modes

Use deterministic exact checks where possible, record seed null when unused.
Check S3,m4; S4,m4; S4,m6 where relevant, and odd m, m=0, m=2, N=2.
Finite checks can falsify but cannot certify an asymptotic proof. In particular,
avoid conditioning bias, nonuniform endpoint preparations, hidden factorial
union bounds, changing the physical kernel, or claiming one monotone critical
threshold from the existential slow family.

Baseline: main commit 64993b2 (2026-11-28), clean working tree.
Environment/commands and exact source hashes will be recorded with results.
