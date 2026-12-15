# Independent audit of capped-component escape

Date: 2026-12-15. Source: ../sparse_band/proof.md, including the initial third-donor version and its stronger any-donor replacement. **Verdict: accept the moment bound, weighted fragmentation bound, and final any-donor cap-escape theorem, conditional only on the already audited exact DYZ recurrence.** This is a limitation of a named bottleneck family, not a global mixing result or a new sparse slow band.

## Accepted final statement

Let A_K be the global uniform identity-word event that every nontrivial support component has at most 2K gates. For N>=3, even m, integer K>=1, put R=m-4N-2K. If A_K is nonempty and R>sqrt(2)N, then

    Q_P(A_K,A_K^c)/pi(A_K)
       >= N(R²-2N²) / [8(K+1)² m(m-1)d_N].

The project K345 escape is at least one twelfth of this. In the clean regime m>=8N and K<=m/8,

    Q_P(A_K,A_K^c)/pi(A_K) >= N/[320(K+1)²d_N],
    Q_K345(A_K,A_K^c)/pi(A_K) >= N/[3840(K+1)²d_N].

The clean regime and nonemptiness force N>=8, which suffices for the denominator estimate used below. No assumption pi(A_K)<=1/2 is required.

## 1. Moment representation

I checked the normalization directly from the stated DYZ recurrence. Dividing by v^(v-3)t^(2v-2), and using 2(cosh(at)-1)=a²t² L(at), gives exactly

    p_(a,b)=binom(v,a) a^a b^(b-1)/[(v-1)v^(v-1)].

Its coefficients sum to one by the genus-zero coefficient. The moment generating function L(z)=[sinh(z/2)/(z/2)]² is that of two independent uniform [-1/2,1/2] variables. The recursive sum S_v therefore represents H_v, and

    |S_v|<=a+d_a+d_b=d_v-a(b-1)<=d_v.

For even feasible ell>=2v, with g=ell/2-v+1>=1, the ratio of successive even moments gives

    C(v,ell)/C(v,ell-2)
       <=d_v² ell(ell-1)/[(2g)(2g-1)].

The denominator count is positive in this range. Odd ell must be excluded from this displayed ratio since both connected counts vanish; the component application always has even lengths. This small standalone-statement clarification was sent to the author.

Insertion of a square at a specified adjacent slot is a bijection from an arbitrary internal edge and a shorter connected word onto the words whose square deletion preserves connected support. Hence the safe-square formula d_v C(v,ell-2)/C(v,ell) is exact. The ell>=4v simplification is valid.

I also read the prior DYZ normalization audit, experiments/20260922-sparse-global-sampler/roles/r2-analytic/r1_audit.md. It explicitly checked the ordered degree splits, binomial factor, factor 2, a b² powers, genus-zero coefficient, and labeled-word normalization against the primary source. The present proof uses this exact input, not a large-genus approximation.

## 2. Weighted fragmentation

Deleting a square from a connected component disconnects it only when its support edge is a bridge with precisely those two occurrences. Removing one underlying edge produces exactly two components, including possible isolates. The remaining word is an arbitrary interleaving of connected identity words on their fixed label sets.

For part sizes a,b, the insertion edge has ab choices, and the extra potential weight supplies another ab. Ordered part naming accounts for exactly the factor 1/2 in the weighted identity. Retaining the t² term in the DYZ recurrence yields the unsymmetrized weight a³b²; averaging with b³a² yields (v/2)a²b². This gives coefficient 1/[2v(v-1)] exactly. Coefficient comparison therefore proves

    E[ab 1_{disconnecting square}]<=v(v-1)/[ell(ell-1)].

The factors ell(ell-1), rather than their reciprocals or an extra factor two, are correct. At v=2,ell=2 the inequality is equality, a useful minimal boundary check. Isolates are correctly represented by F_1=1.

## 3. Profiles and the selected forward transitions

Condition on the labeled support partition and its component gate counts. Component words are independent connected uniform words and the color interleaving is uniform. Further conditioning on these labeled data, if an initially coarser profile was intended, makes the argument exact; every derived inequality is uniform in that finer profile.

A safe deletion preserves the complete component partition on labels. Thus a subsequent refresh between two distinct old components merges exactly those two, whether the donor is one target or a third component. The potential increase is always 2v_jv_k, so the weighted target sum is independent of the donor. There is no double counting: a nontrivial transition determines its changed adjacent square, its donor, and the two old target components.

With b_i=v_i², B=sum b_i, S=sum_(j<k)b_jb_k and A=sum_good ell_i²/b_i, the color-pair probability, laziness, safe-square lower bound, refresh probability and potential increment combine to

    E[f|profile]>=AS/[2m(m-1)d_N].

For every j, the good gate mass outside j is at least R=m-4N-2K. Cauchy--Schwarz gives A(B-b_j)>=R². Every denominator is positive because R>0. Multiplication by b_j and summation gives 2AS>=R²B. This is stronger and simpler than the earlier third-donor denominator inequality; that earlier inequality was also valid when its three-donor hypothesis held.

## 4. Reverse selection and drift

A reverse of a selected merger must delete the connecting square, fragmenting the merged component, and place the replacement square internally to a fragment or another component. The receiving component's additional density condition can safely be dropped for an upper bound. After fragmentation the total internal-edge count is at most B/2, where B is the squared-size sum of the current reverse input profile.

For a component of size v and length ell, the weighted fragmentation rate before the final refresh is at most

    [ell(ell-1)/(2m(m-1))]
       [2v(v-1)/(ell(ell-1))]
       =v(v-1)/[m(m-1)].

Multiplying by the internal-refresh upper bound B/(2d_N) and summing gives E[g|profile]<=B²/[2m(m-1)d_N]. This bounds a superset of the exact selected reverses; it does not condition on having followed a previous merger.

Therefore E[f-g|profile]>=B(R²-2B)/[4m(m-1)d_N], and B<=N² gives the claimed coarser drift. The finer cap inequality B<=N min(N,K+1) is also valid, but is unnecessary for the stated theorem.

Reversibility cancels every internal selected transition with its exact reverse, with the same absolute potential increment. Reverse crossings from A_K to outside enter the divergence negatively, so positive mean drift is bounded ABOVE by the weighted selected outgoing flow. This is the correct inequality direction for obtaining a lower bound on escape.

Each outgoing selected increment is at most 2(K+1)², using connected identity feasibility v<=ell/2+1, and B>=N. Dividing the drift by this maximum increment proves the general statement.

In the clean regime R>=m/4 and nonemptiness forces N>=8. Hence m(m-1)>=60N². The forward rate is at least B/(64d_N), the reverse at most B/(120d_N), and their difference is at least B/(160d_N). Dividing by 2(K+1)² gives the constant 320 as stated.

## 5. K345 transfer and consequences

A nontrivial square replacement fits in a containing triple while preserving its third gate. Its triple product is that third transposition, whose fiber has (3N²+N-12)/2<=4d_N spellings. Comparing the selected single-window transition probabilities gives a ratio at least (m-1)/[12(m-2)]>=1/12. The changed pair is unique for a nontrivial square transition, so the flow sum retains this bound.

The exact cap nonemptiness criterion m/2<=K floor(N/2) is correct: necessity counts nontrivial components; sufficiency distributes doubled-edge multiplicities across disjoint edges. Consequently the earlier K=floor(aN/sqrt(m)) cap is either empty beyond order N^(4/3), or has inverse-polynomial conditional escape along every superlinear sequence. The stronger any-donor result covers K<=(1/2-epsilon)m for each fixed epsilon>0 along such sequences. It does not cover every cut, prove global mixing, or move the established sparse slow band.

No substantive flaw was found. The odd-ell ratio and labeled-profile clarifications are presentational and do not invalidate any use in the proof. No source or another worker's file was edited, and no new numerical run was required for this analytic audit.
