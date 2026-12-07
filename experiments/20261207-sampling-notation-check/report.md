# Counting-notation verification

Verdict: **keep** the revised counting formulation at the existing scope.

The deterministic checker passed. It evaluates permutations directly using
rightmost-first composition. Integer dynamic programming supplies reference
counts independently of the scalar polynomial formula and stable-sort
decomposition.

| Check | Exact cases |
| --- | ---: |
| Scalar-polynomial star counts versus endpoint enumeration | 1,368 |
| Rank decomposition at every tested endpoint | 1,368 |
| Last-star completion recurrence | 1,216 |
| Tracked-label completion counts | 126 |
| Tracked-label word probabilities and reversal convention | 2,292 |
| Common normalization of the two branch cases | 3,375 |
| Literal stable sorting, endpoint preservation, and reversal | 48,035 words |

The literal checks include all words in S3,m=4 and S4,m=4,6, not only
identity words. Counts cover every endpoint at ranks 2 through 5 and
lengths 0 through 8. Rank-one count tables handle the empty lower alphabet.
Thus the check includes empty, odd, length-two, and rank-two boundaries.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
| --- | --- | --- | --- | --- | --- |
| Count-based exposition of the existing direct sampler | Uniform prescribed-endpoint words | Yes; every tested sort preserves its original endpoint | Not a Markov-chain test | Counts, conditional probabilities, inverse sorting, and branch normalizations | keep |

The initial probability checker treated the empty sequence as probability
one even when the conditioning event was impossible. This was corrected to
zero mass for an empty conditional set. The manuscript explicitly invokes
the tracked-label sampler only when its completion count is positive.
No counting identity or theorem was refuted.

The script, command, Python version, baseline commit, tested ranges, and
machine-readable output are in `check.py` and `results.json`.
There is no random seed because every check is exact and deterministic.
The only dependency is the Python standard library. Original experiment
data and implementations were not changed.

These finite checks support the translation between equivalent formulas.
They do not prove the spectral inputs or the asymptotic error bound; those
remain analytic arguments with their original cited dependencies.
