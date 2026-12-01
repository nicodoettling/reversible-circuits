# Integrated triangular bridge theorem I1

Let n≥3, k=n−1, N=n(n−1)/2. Symbols g_i=I+E_{i,i+1} over F₂ have equal weight and products act rightmost first. For every even L≥1024 n⁶ there are two samplers of explicit length-L identity words: one is exactly counting-uniform in expected polynomial bit time and worst-case polynomial workspace, and for every 0<ε<1 the other has TV at most ε in worst-case polynomial bit time and space in n,L,ceil(log₂(1/ε)). Both are implemented in bridge_sampler.py. The exact algorithm terminates almost surely. The strict algorithm returns a valid word on every bit tape. No computational assumption or external endpoint mixing theorem is used. Sparse, base and additional dense inputs below this sufficient threshold are also covered.

## Exact eligibility tests

Let B(n,p) be the length in coordinator/long-proof-v1.md and let

    F(n,p) = (k−1)(k+40k²)(k+p+6),     M(n,p) = min(B(n,p), F(n,p)).

M names a length and its corresponding deterministic full-rank certificate. The selection uses the input parameters alone, with ties settled in favor of B. Define p as the first 1 position of the canonical binary fraction for ε, t=ceil(log₂(max(2,L))). For n≥3 all even lengths satisfying at least one of the conditions within the requested mode are included.

| Mode | Sufficient conditions |
| --- | --- |
| Strict TV ≤ε | L=0 or 2; or 16L≤k; or L≥M(n,p); or L≥(N−1)M(n,1). |
| Exact, expected polynomial time | L=0 or 2; or 16L≤k; or L≥M(n,(N+1)t)+M(n,1). |

For n=1 only L=0 is feasible and for n=2 every even length is deterministic. Odd lengths are infeasible for every n≥2 by first-superdiagonal parity. The public API distinguishes feasible parameters outside the proved coverage from infeasible inputs. Its star control covers all feasible lengths via the four coordinate counts and the central bit. Asymptotic explicitness does not guarantee practical runtime near a threshold.

## Composition of the reviewed modules

The good-skeleton flat orientation lemma is deterministic and independent of chosen window lengths. Every parity-compatible endpoint has probability c=2^(1−N) at any good skeleton. On other skeletons the F1 proof shows that for every compatible endpoint the probability is at most c 2^D where D is the sum of singleton misses and row codimensions. Under either layout chosen by M(n,1), iid bad-skeleton probability is ≤1/8. This follows for B from its direct bound and for F from δ≤2·2^(−p−6) at p=1. The doubled rare-block construction therefore applies with precisely (N−1) disjoint copies of the shorter layout and a free trailing word. This proves the precision-independent strict line with the P1–P3 constants. The one-layout strict line is D1 or F1 directly.

For the exact algorithm select the first layout at accuracy a=(N+1)t, and select any independent second layout at accuracy one that fits in the suffix. Under B(n,a) the first-block bad probability is ≤2^(−N−a−4); under F(n,a) it is ≤2^(−a−5). Either pays the polynomial-space midpoint count of time polynomial(n,L)·2^((N+1)t) in the exceptional branch. For the second layout, at every fixed exterior and target, its iid endpoint point probabilities are at most 2c. For B(n,1) use the good mass c plus its bad mass ≤c. For F(n,1) average the upper bound c·2^D over its disjoint block, obtaining ≤c exp(1/128)<2c by F1b. This works also after fixing the exterior on both sides because then the target for the block is a single fixed matrix. Thus p_S/(2c) is a valid accepting probability at **every** first skeleton. All other code and arguments are the E1 token-counter proof. No assertion that a large global conditional rank bound survives arbitrary conditioning is required.

For a simple common length polynomial, let K=(k−1)(k+40k²)≤41 n³. Since k+7≤3n and N−1<n², the strict precision-independent threshold (N−1)F(n,1) is less than 123 n⁶. The exact condition follows if L≥K(2k+13+(N+1)ceil(log₂ L)). Put X=1024 n⁶. At X, log₂ X+1=11+6 log₂ n≤10n for n≥3, 2k+13≤6n, and N+1≤n². Consequently K(2k+13+(N+1)(log₂ X+1))≤41 n³(6n+10n³)<X. For L≥X the ratios 1/L and (log₂ L+1)/L are decreasing, so the inequality holds with L in place of X and dominates the ceiling. This establishes I1 for every even L above the explicit threshold simultaneously for any precision.

## Missing all-length statement

The polynomial performance of the public interface is established only on the union of the displayed regimes. The largest common simplified bound is a sufficient cutoff. A direct projected-base algorithm for general L would need to sample each closed lower-dimensional literal base z with probability proportional to C_z(L−|z|), then a uniform valid lift. The exact formula and example where equal spans give different counts are in r2-triangular/extension-proof-v1.md. A polynomial way to sample this tilted joint law, even statistically with controlled error, remains open. Counting reductions for arbitrary prescribed bases give no lower bound for this sampling task.
