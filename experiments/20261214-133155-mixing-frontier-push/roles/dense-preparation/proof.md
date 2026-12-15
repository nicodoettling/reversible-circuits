# Inventory obstruction and phase audit

**Proved inventory bound.** Under the uniform global bridge law, any specified K disjoint adjacent pair locations are all squares with probability

`d^-K h_(m-2K)/h_m`.

Delete the squares and record their K labels to obtain this exact count. There are binom(m-K,K) sets of K disjoint adjacent pairs in a length-m path. Consequently

`pi(at least K disjoint adjacent squares) <= [h_(m-2K)/h_m] (em/(dK))^K`.

If nu<=B pi and nu assigns probability at least alpha to that event, then

`B >= alpha [h_m/h_(m-2K)] (dK/(em))^K`.

At smoothed residual length m-2K, h_(m-2K)/h_m<=2. Retaining K=Theta(N⁴log N) while taking m=O(N⁵log N) therefore requires density at least (cN)^K. Finding one square in each nonreduced block cannot bypass this global counting obstruction. This does not obstruct the successful route, which reduces K to O(N³log N).

**Phase audit: accepted.** Conditional on a completed phase's entire history, the current image set is fixed and belongs to a radius-r ball. It has at most sum_{j<=r} d^j<=2N^(2r) states. Select one representative per state; common future maps cannot separate coincident states. Until each representative reaches radius r/2, progress probability is at least r²/(8N³). Append auxiliary Bernoulli successes after it reaches the target to justify stopped-process domination. The binomial mean is at least 64r log N, whereas ceil(r/4) successes suffice; Chernoff and the image union bound give 2N^-6r. The sum over phases is below 1/16, and the total square budget is O(N³log N).

The full synchronization event is imposed only after analyzing the unconditioned labels. Conditioning on final success first and then asserting freshness would be invalid. The supplied preparation uses the correct order. Source verification of nonexpansion, fresh-square progress and unchanged path/density constants remains the coordinator's responsibility.
