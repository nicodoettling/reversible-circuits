# Sparse-route obstruction

**Proved.** Fix a support profile with a distinguished core component having 2L gates and v vertices, and z>=1 doubled-edge components. Under the uniform law conditional on this profile the color interleaving is uniform. At any specified three-slot window, the probability of pattern (t,s,s), with t from the core and s one doubled-edge component, is `4Lz/(m)_3`.

For any transposition t, its length-three fiber has size

`F_N = d + 2 binom(N-2,2) + 6(N-2) = (3N²+N-12)/2`.

Count its first gate a: a=t leaves an identity pair fiber of size d; a disjoint from t leaves a pair fiber of size 2; a sharing one endpoint leaves one of size 3. There are binom(N-2,2) and 2(N-2) choices in the latter cases.

For each of the 2v transpositions u connecting an endpoint of s to a core vertex, replacing (t,s,s) by (t,u,u) preserves product, adds two gates and one vertex to the core, removes that reservoir component and frees its other vertex. If p3 is the probability of choosing length three conditional on the nonlazy branch, the lazy K345 conditional escape probability through these transitions is at least

`4 p3 L z v / [(m)_3 F_N]`.

This is inverse polynomial in N,m whenever L,z,v>=1. A trap fixing core support, vertex count or length cannot inherit exponential stability merely by adjoining a sparse reservoir. A relaxed cap needs a new bound on its stationary boundary-layer mass. This theorem concerns the declared profile cuts, not all traps or the complete mixing problem. Tests include N4,m4 and N5,m6; N2 and m0,2 do not supply the required core/reservoir profile.

**Existing-method limit.** Optimizing `K log[N²/(mK²)]` gives K of order N/sqrt(m), hence exponent of that order. Improving the bound on unused labels from N-2m to N-m+2k changes constants, not the superlinear feasibility of the disjoint-edge switching.

**Unresolved assembly suggestion, not promoted.** If the classical minimal connected count H_v=(2v-2)! v^(v-3) is used, the genus-zero weights w_v=v^(v-3)/v! have tree functions R=z exp(R), U=R-R²/2 and V=R-3R²/4+R³/6. The formal assembly ratio at R=1 is h/N=(U-V)/U=1/6, suggesting m/N=1/3 as a candidate constant. The exact source/conventions and uniform positive-genus contribution were not audited in this run. This does not establish a global phase transition or extend slowness to superlinear m.
