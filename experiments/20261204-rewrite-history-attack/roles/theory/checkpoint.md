# Halfway checkpoint

At 12:57 UTC, the frozen main target is `m=2n^2`, `T=m^2`, with noisy budget
`t=floor(m/16)`. The clean/noisy any-witness relations are explicit in
`proof.md`; no secure schedule is claimed.

Proved attacks and limitations so far:

* Random uniform NCT instructions fail to commute with exact probability
  `(1-1/n)(2p-p^2)`, `p=(n-1)/(1+(n-1)+binom(n-1,2))`, asymptotic `4/n`.
  The all-commuting seed estimate only helps when `h=o(sqrt(n))`, not the
  frozen half-length `h=n^2`.
* A successful trace cancellation yields a fixed-length palindrome route
  with at most `3h(h-1)/2` moves, within the frozen history budget.
* Exact heat bath can leave this trace class in one step: opposing CNOTs
  satisfy `aba=bab`, so palindrome `abaaba` can become `bababa`. Thus trace
  reduction alone is not a universal attack on the actual generator.
* Minimum Hamming repair into the freely cancellable identity language has
  an `O(m^3)` noncrossing-matching dynamic program, producing any accepted
  witness whenever its cost is at most `t`. Implementing exact checks next.

The initial certificate-test implementation accidentally used arbitrary
greedy extraction instead of prescribed central-pair extraction when reversing
a palindrome. Repeated gate labels exposed the mismatch immediately. Fixed
before drawing conclusions; preliminary output is retained as
`startup-failed-results.jsonl`. The proof itself uses prescribed extraction.
