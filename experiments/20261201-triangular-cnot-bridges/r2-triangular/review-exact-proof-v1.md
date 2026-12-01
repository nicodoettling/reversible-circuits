# R2 nonauthor review of exact long bridges, E1

Reviewed coordinator/long-exact-v1.md, exact SHA-256
05341df311cc1ddd1c470189a83e98451ce4f71e66d3a18a02a9538be17874f9,
with its named dependency coordinator/long-proof-v1.md SHA-256
4a9667d47ff19c60f6a62712f79491d56fd76e3ba902a05d8af89e899237cafe.
Same-model informed mathematical review. Accept the E1 theoretical theorem
conditional on the internally reviewed long-proof version. Code verification
is separate. My earlier suggested full-table fallback required exponential
worst-case workspace; E1 uses a different, slower divide-and-conquer that
has polynomial worst-case workspace on every execution.

For each skeleton s of A, let D_s be its number of full orientation and B
continuations, h_s its number of full literal identities. The iid mass of s
is D_s/k^L. Even total L makes the parity coset of every B inverse compatible
with A. Thus h_s/D_s=c on good s for c=2^{1−N}. A general s has
h_s/D_s≤c(1−δ_B)+δ_B≤2c by independence of the *B* layout and the
pointwise flat endpoint on B-good, including with a fixed suffix after B.
This bound applies after averaging arbitrary A orientations at fixed s.
Hence h_s2^{N−2}≤D_s. On a bad s, an exact uniform z in [0,D_s) lying
below that threshold accepts and floor(z/2^{N−2}) gives each rank exactly
2^{N−2} preimages. h_s=0 makes the interval empty. On a good s, drawing
uniform B leaves its correct conditional marginal because A hits B inverse
with the same c for every B. Given B, count-uniform pivot repair then yields
the exact conditional law. The independent fair half used for acceptance
makes the mass of each individual accepted identity word equal
k^{−L}/(2c) in both branches. Summing and the midpoint lower bound give
success at least 1/4. Multiplying successful-trial probability bounds never
assumes trial cost and acceptance are independent within one trial.

On the exceptional branch the token decomposition cannot double-count a word;
token lengths and boundaries already belong to s. A base-case enumeration
with right multiplication respects this representation. Every path has a
unique midpoint matrix, specific also when different token histories lead
there. Depth-first counts therefore add correct nonnegative integers. Each
count has ≤O(1+L log(k+1)) bits. A branch of recursion stores at most
ceil(log₂ L) levels, each one state index, one summation position, at most
two child values and partial count, all polynomial in n,L. Every iteration
over Q=2^N midpoint matrices spawns two children. Charging loop work to
children bounds work by poly(n,L) times the geometric node bound
2(2Q)^t. Repeated suffix counts for unranking add only polynomial factors.
No quadratic-in-|G| storage or time is implicitly needed. This deliberately
spends up to superexponential-in-n time on individual exceptional tapes.

The one-trial law preceding the bad decision is iid even though initial
orientations and B may already have been drawn. The predicate of being bad
depends only on s. Its probability is bounded by 2^{−N−(N+1)t−4}; multiplying
by the worst-case deterministic combinatorial cost cancels 2^{(N+1)t}.
Fair-integer primitives have conditional expected time polynomial *for each*
input integer; they can be integrated separately. Independent fresh trials
and reach probabilities sum to ≤4 times a single-trial expected cost. E1
terminates almost surely, returns uniform literal identities, and is
distinct from a strict time or every-infinite-bit-tape termination theorem.
The dyadic exact rank requires almost sure unbounded rejection at some
inputs, as anticipated by the mission.

Finally B(n,p) is an affine function with positive constant term and slope,
and its intercept in H units exceeds N+1. Therefore B(n,(N+1)t)≤
(t+1)B(n,1). The bound 2+ceil(log₂ L)≤4√L for L≥2 yields sufficient
L≥16 B(n,1)². n≤2 and L=0,2 are independent controls. All conclusions
refer to the specified large-length regime. The first unclosed obligation
for arbitrary L is an efficiency bound or an alternative sampling
construction in the interval without a polynomial iid certificate. This
review does not reinterpret any expected-time assurance as strict time.
