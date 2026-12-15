# Staged image contraction lowers the dense threshold

Status: **proved by the argument below**, conditional only on the explicitly inherited, proved route lemmas. The new synchronization step is reconstructed here. Correlated internal review and exact falsification checks are recorded in the ledger; no external certification is claimed.

## Model and conclusion

The target is uniform on the ordered labeled words `Omega(N,m)` of transpositions with product identity. Products act rightmost first. Let `d=binom(N,2)`. The pair kernel is

`P = I/2 + [2(m-1)]^-1 sum_{i=1}^{m-1} H_{i,2}`,

with nonwrapping windows and exact same-product resampling. K345 has the precise feasible-length/window normalization in GOAL_SPEC.md.

There are absolute C,c>0 such that, for N>=3 and every even

`m >= C N^5 log N`,

both kernels satisfy

`Phi >= c/(m^3 d^4)`, `gap >= c/(m^5 d^4)`,

`t_mix(epsilon) <= C m^5 d^4 [m log d + log(1/epsilon)]`, for 0<epsilon<=1/2.

This improves the previous sufficient length by a factor N. It does not improve the gap exponents, prove an optimal threshold, cover general endpoints, or establish quadratic mixing. Time is polynomial in explicit N,m, not log2 N wires.

## Inherited inputs and exact probability space

An instruction is s=(i,j,eta), with a label i, position j and transposition eta. On a deck p it swaps the current position of i with j if those positions differ, and otherwise applies eta. For a prescribed reference gate a, its N^2 compatible instruction triples are equiprobable. Each common instruction is nonexpansive for

`D(p,q) = N - number_of_cycles(p^-1 q)`.

These are (DM.3)--(DM.4) in dense_local_mixing.tex. Fresh-square progress (RS.2) in refreshed_square_mixing.tex says: if the next two reference gates are a,a, with a freshly uniform and independent, then, conditional on the entire preceding history, each other image of the same parity at distance b>0 has probability at least `b^2/(2N^3)` of decreasing distance by two across the square.

Fix a word with designated disjoint square slots, its other gates, and an entrance reference deck. Independently refresh the labels of those squares, and sample compatible instructions along the reference trajectory. Expose squares and instructions chronologically. At any checkpoint, the current images of all original decks are determined by the past. Unexposed square labels are still independent and uniform. A complete square has product identity, so its label does not affect later reference entrance decks. Arbitrary intervening instructions cannot increase D. The proof must not condition on realized future labels.

## Lemma: radius phases for the current image set

For N>=3, an interval with at least `K=ceil(1024 N^3 log N)` designated independent fresh squares synchronizes every entrance deck of the reference parity with probability at least 15/16. Gates between squares may be arbitrary and the square positions need not be adjacent to one another.

**Proof.** Set R to the least power of two at least N. Use radii r=R,R/2,...,2, in that order. The r phase consumes

`T_r = ceil(512 N^3 log N / r)`

fresh squares. At the first checkpoint all image distances from the reference are at most N-1<=R. Suppose preceding phases succeeded, so the current image set lies in the D-ball of radius r. Its number of distinct states is at most

`sum_{j=0}^r d^j <= 2 d^r <= 2 N^(2r)`.

This count is of current states, not original roots. Once two roots have the same image, all subsequent common instructions keep their images equal. Condition on the entire history to this checkpoint and enumerate its distinct image states.

For any one such state, until its distance reaches r/2, each next square has conditional probability at least `p_r=r^2/(8N^3)` of reducing distance by two. At most `ceil(r/4)<=r/2` successes suffice. A state may hit the target earlier by other moves, which can only help. Adaptive Bernoulli thinning, continued independently after reaching the target, bounds its failure probability by

`Pr[Bin(T_r,p_r)<ceil(r/4)] <= exp(-T_r p_r/8) <= N^(-8r)`.

Indeed `T_r p_r>=64r log N`, and the required successes are below half this mean. Therefore the conditional probability of any surviving image missing the next radius is at most `2N^(-6r)`.

Sum over phases. Their failure probability is at most

`2 sum_{j>=1} N^(-12j) = 2N^-12/(1-N^-12) < 1/16`.

After the final phase every image lies within distance one of the reference. All these decks have the same parity, hence even distance, so their distance is zero. Finally `sum_r 1/r<1` and the number of phases is at most `ceil(log2 N)`, whence `sum_r T_r <= 514 N^3 log N <= K`. Extra instructions preserve synchronization. This proves the lemma.

The proof uses deterministic phase budgets and does not condition the underlying experiment at intermediate checkpoints. Conditional phase estimates are used only in its analysis. No independence between different image states is required.

## Transfer through the existing comparison proof

In RS.3--RS.5 replace the old K=O(N^4 log N) by the new K=O(N^3 log N). The fixed positional extraction schedule succeeds per original input with probability at least 1/(4d) when m>=C dK. Each half satisfies the lemma, even conditional on the pre-refresh word and reference root. Their joint success has probability at least 7/8 by a union bound, so the old conservative 3/4 bound still holds. Joint acceptance probability remains at least `delta=3/(16d)` for every original word.

Continue to condition the **whole** preparation/refresh/root/instruction experiment per original input. The fixed-stage density bound remains delta^-1. Synchronization on both halves remains genuine all-deck synchronization, so the unique even fixed root and shared roots of consecutive hybrids remain valid. The accepted full instruction string still has density at most 16/3 relative to the product instruction law by RS.5; its proof marginalizes preparation histories through the stationary final-word law.

The two-slot splices, triple simulation, rotations and reverse preparation are unchanged. They still give O(m^2) scheduled local steps with stage density O(d^3), and each used nontrivial pair edge has probability at least 1/[2(m-1)d]. The conductance/Poincare comparison therefore gives the displayed bounds. Endpoint return smoothing only requires m>=C N log N and is satisfied here. The K345 Dirichlet form dominates the pair form by 1/6, independently of this threshold.

## Scope, falsification and remaining step

- Odd m: empty identity fiber by sign. m=0 and N=2 at even length: singleton fibers. m=2: pair bath is global refresh; K345 has no feasible window. These are outside the asymptotic statement.
- At m=4, K345 has a whole-word refresh branch of weight 1/4; no monotone slow-to-fast transition is asserted.
- Near-minimal connected lengths and quadratic lengths are outside this sufficient regime.
- Exact checks enumerate compatible instruction laws, nonexpansion, fresh-square progress, image balls, reset maps, square probabilities and inherited splices. They are falsification checks, not a proof by finite enumeration.
- No new unproved lemma is needed for N^5 log N. To improve this route further, a named unresolved target is a square-instruction estimate strong enough to synchronize all decks with o(N^3 log N) scattered fresh squares while retaining polynomial preparation density. The present radius-two progress floor alone does not give that estimate.
