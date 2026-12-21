# Q145 discovery checkpoint

21 December 2026 at 146675c. [Q145](../bundle-hits.md),
[previous search](adaptive-price.md). Follow the final r-bit
formulation, not the earlier NW fixing problem. Positive n-wire
words only. No private witness used as a returned candidate.

**New direct construction.** In each of H/J bins of J addresses
choose among polynomially many predictions by a tiny stored
index. To stay within exactly H/J literal gates use two tricks:
one large dirty-register lookup grouping truth positions into
blocks of order log n and amortizing a depth-first address scan,
and a random **affine** codebook on the index. This makes the
codeword evaluator linear on the dirty bits so two uses suffice,
but pairwise independent across the many available codewords.
The best bin count should grow as log n / log log n even on
arbitrary label tables. Check repetitions across the K list
entries via symmetry at each point, not just average score.

**Other direction.** Consider training on independent random
linear checks of the images of entire rows. A real short source
is feasible for that different task; an XOR of feasible prefix
features is not necessarily a real path. A common masked law on
one flat does not itself supply independent checks across rows.
Do not silently replace it in Q145. The direct construction
does not rely on that replacement.

**Outcome.** The [direct list](bundle-codebook.md) gives
deterministic Omega(K log n/(J log log n)) hit probability
at the exact price for all tables and a matching order
count for arbitrary labels. The gap to Q145 on short inputs
remains. [Block sketch search](bundle-paths.md) uses the
source as a genuine existence witness for an alternate
problem. It documents both the degree impasse and the
larger-XOR verification route. [Finite checks](bundle-source-results.json)
do not establish the needed discovery rate.
