# Literal count, unranking, and resource proof for GP1

This is the author proof for gp1_v1.py and candidate-greedy-v1.md. Internal review and controlled finite execution remain pending. The deterministic parser accepts empty final stack, hence an actual identity in every execution; pointwise correctness of member dictionary relators is a separate dependency. The finite root count at length m is at least one since repeating a single symbol an even number of times returns via squared letters. All statements use unit-weight literal symbols.

Build a trie with failure links for dictionary suffix matching, labeling each state by the largest matched suffix length. Retain the trie state at each pushed stack height. Appending a letter moves from the current trie state along its deterministic failure transition to the state of the longest suffix that belongs to the trie. A matched suffix of size L removes the current input and L−1 existing stack letters. The new stack is a prefix of the previous D-avoiding stack. A nonmatch pushes the new state. Induction thus gives precisely greedy parsing. Dictionary words longer than the entire input cannot occur, so they can be omitted when compiling the fixed-length decoder.

For a reachable nonempty top state a let F_a(n,r) count literal strings of n inputs which first remove that top at the last input and require r additional removals immediately below it. Until that removal only a and the states pushed above it are used. In particular the count is independent of the lower stack. The residual removal count is bounded by Lmax−2. Define P_ab as the number of letters giving a push from a to b, and D_ar as the number giving an immediate removal with r additional pops. First-step analysis gives

    F_a(1,r) = D_ar,
    F_a(n,r) = sum_b P_ab [ F_b(n−1,r+1)
                    + sum_{1≤j≤n−2} F_b(j,0) F_a(n−1−j,r) ]    (n≥2).

If the first push to b is removed with positive overrun, its removal also pops a, and the displayed residual is one less than the overrun at b. If b is removed with zero overrun, a remains and a fresh suffix must pop it for the first time. These cases are disjoint, and the first removal time of b gives a unique decomposition. This argument counts literal inputs bijectively; it multiplies counts of independently chosen legal suffix strings in a concatenation, not conditionally revealed probabilities. The top a determines the entire state below freshly pushed b that the b segment is allowed to access. It never inspects a before the first b removal. In any realizable continuation of a real stack, matches have enough symbols to consume; the formal residual pop count only records where stack control resumes.

Write E(n) for empty-to-empty counts. E(0)=1 and for n≥1,

    E(n) = sum_b P_0b sum_{1≤j≤n−1} F_b(j,0) E(n−1−j).

The first input must push; matched suffixes have length at least two. Reaching the empty stack for the first time after this push has zero overrun. Conditional completion from a real nonempty stack σ of depth d in n positions is

    C(σ,n) = sum_{1≤j≤n} sum_{0≤r<d}
                  F_top(σ)(j,r) C(σ truncated by 1+r,n−j),

with C(empty,n)=E(n). If n=0 and σ nonempty the sum is zero. For each possible next input, this table gives the exact number of accepted final words. Lexicographic integer unranking over [0,E(m)) therefore assigns each accepted literal string probability exactly 1/E(m) under a true uniform rank.

The optimum counting proof can use every state; gp1_v1.py limits tables to states whose shortest pure-push depth plus remaining n is at most m. Every state atop a reachable stack has a pure-push path of that stack height: each retained letter was pushed, and all temporary excursions above it returned to the same retained prefix, or it would no longer be retained there. Equivalently a possible stack is a D-avoiding word in its own right. Thus minimum push depth is always a safe lower bound. Pushing from minimum depth d reaches b in at most d+1, hence all needed shorter F_b cells exist. The bottom-up completion loop computes only k≤m−d for each real depth d. Every legal stack processed during unranking has d≤m−n.

Let B be the number of trie states, L the maximal dictionary length, and D=144. They are independent of m,s. Failure-link transitions and direct transition weights use O(B D L) primitive operations at most to compile the full state graph. First-removal tables use O(BD L m²) integer operations and O(B L m) counts of at most m log₂D+1 bits. One completion count at depth d costs O(d L m²) integer operations; at most Dm such calls occur in unranking, making O(D L m^5 + BD L m²) a conservative total arithmetic bound. Grade-school integer multiplication gives a further O(m²) bit-cost factor; allocation, Python tuple/dictionary work, and writing m symbols are polynomial in m too. The constant B may be large (especially rotations of M). No practical linear-schedule performance claim follows from these asymptotic bounds. A faster topology-aware rank decoder could use first-return derivations instead of recomputing suffix tables.

Rounding uses λ+1 independent trials of ceil(log₂ E(m)) fresh fair bits each; width is zero when E(m)=1. Each trial succeeds with probability >1/2, and every value conditioned on success is uniform. Past failures constrain only previous bits, so multiplying failure probabilities here is justified by fresh independent trials even conditionally on the complete history. The probability of using the fixed valid doubled fallback is at most 2^(-λ−1). By coupling independently across q samples the error relative to the ideal parser language law is at most q 2^(-λ−1). This statement leaves untouched the distance from that parser language to U_S(m;id). All trials and termination cost polynomial worst-case time; the r2 proposed cross-parameter attack applies to both matched parser law and fallback.

Dependencies are mixed-v1, the inherited square/commutation/five/six-letter relations, deterministic failure-link matching, and the displayed count bijections. The target law, accepted parser law, and strict fair-coin implementation are distinct. R2's s=15 semantic attack would refute full security of this version despite exact parser weighting.

Published UTC 2026-11-29T11:36:50.506870+00:00
