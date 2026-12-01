# R2 nonauthor review of the coordinator's long theorem, version 1

**Reviewed artifact:** coordinator/long-proof-v1.md, SHA-256
4a9667d47ff19c60f6a62712f79491d56fd76e3ba902a05d8af89e899237cafe.
**Inputs:** campaign T0, that document, the proof-audit regression protocol,
and my pre-existing row/threshold argument recorded in halfway-v1.md
and communications. This review is informed and same-model; R3 owns the
blind intake. The software implementing this theorem is outside this exact
proof-version review. Scientific verdict: accept the mathematical conditional
law, error estimate and polynomial threshold as stated.

1. For n≥3 let k=n−1, N=nk/2, q=i+2 and d=n−q. The formula giving a
   remote transvection as two column-add conjugates has the correct order:
   e_bᵀX⁻¹=e_bᵀ for X supported left of b, and
   X e_{b−1}+Y e_{b−1}=e_a. Exact adjacent alphabet length ≤4n holds.
   Column elimination uses standard lower-index columns. First-diagonal
   parity enforces individual counts even for bridges, so two draws with
   one repeated letter and the empty-word cases follow as stated.
2. On each skeleton, mass factors over disjoint mark slots because every
   possible orientation produces exactly one word. A swap difference in
   matrix space is E_{i,q} before outer multiplication. Prefix column i has
   its first possible contribution from the bottom at i, with coefficient
   one there. Suffix row q has first possible nonzero coordinate q. For
   two switches of type i the double difference vanishes because
   e_qᵀD e_i=0. Order choices for row i′<i cannot alter row i when all
   other switches are fixed. They also cannot affect the trailing block on
   q,…,n used by the current basis. External trailing products are common
   invertible postmultipliers. Thus every rank claim holds pointwise
   on every prior solution. Singleton flips span exactly the k−1 even-sum
   parity changes. A deterministic first lexicographic independent-basis
   rule depends only on direction columns. Once current pivots and lower-row
   free choices are fixed, uniform remaining free bits give equal output
   mass. Counting N−1 constraints gives precisely 2^{1−N} at every endpoint
   of compatible total parity, including when a block itself has odd length.
3. For each fixed nonzero u, expose windows right to left within its own
   interval; all letters of later windows may be observed. Thus the current
   gap is fresh and independent of its own mark. Q is invertible regardless
   of later marker orientations. A uniform row (1,x) meets a fixed nonzero
   functional in probability 1/2 or 1. Subtracting 1/4 mixing error and
   multiplying by the fresh mark probability 2/k² proves detection at least
   1/(2k²) conditionally on every prior suffix. The event that the previous
   windows missed u is measurable for exactly this filtration. For
   M=2k²H the non-detection bound e^{-H}≤2^{-H} follows by tower property.
   The queue's union bound covers fewer than 2n·2^n events. Singleton misses
   have probability (1−2/k)^M≤2^{-H}, including zero when k=2, M>0.
   The stated H gives δ≤2^{-N−p−4}.
4. Row-orbit mixing uses the projected literal chain. Holds occur with
   probability ≥1/k. Uniform trailing bits are invariant under each
   involution. Tensorization gives exactly the 1/4 factor for each raw-flip
   squared change. A word of length t≤4n realizes that flip from any orbit
   point. Uniformity at each partial product and Cauchy–Schwarz give t²·2k
   times the literal Dirichlet form per bit. Hence the positive spectral
   gap is ≥1/(8dkn²); the negative spectrum is ≥−1+2/k. For d≥2,
   TV at T_i=8dkn²(d+2) is ≤2^{d/2−1} exp(−d−2)<1/4.
   For d=1, k≥3 and the exact TV is (1−2/k)^k/2<1/4. For d=0 the
   unique trailing row suffices. No continuous-time or endpoint-walk
   literature result is used.
5. For even L, splitting in half and reversing an iid half-word gives
   P(W=I)=Σ_x μ(x)²≥2^{-N}. Consequently U(bad)≤2^N δ. At each good
   skeleton P(W=I|s)=2^{1−N} exactly, so the input and target share the
   entire good skeleton distribution after their respective normalizations.
   The common mass is at least min(P(good),U(good)), proving the claimed
   max(δ,U(bad)) TV bound even if fallback is adversarial within the bridge.
   Approximate fair-bit label generation before this kernel need only be
   close to the unconditioned iid word measure: TV contracts through the
   literal repair/fallback map. Lk/2^t≤2^{-p−2}, giving ≤5·2^{-p}/16≤ε.
   The threshold counts the k−1 singleton intervals and M full windows per
   row including gaps; lengths may exceed the threshold arbitrarily.
6. CP-1: the posterior after vk=1 has masses 21/2000 for each A_b, 1/20
   for each C_b, 879/1000 for D. Thus p(x)=1/10, p(e_b)=121/2000 and
   p(f_b)=21/2000, all ≤γ=1/10 under strict heavy threshold. For the
   selected matching the probability is 2·(21/2000)/2=21/2000>.01.
   After selecting e_b and transferring H(x), f_b incidence is
   (21/2000)/(21/2000+2·(1/20))=21/221<γ. The support loss and
   renormalization invalidate multiplying the two initial lightness bounds.
   The long proof multiplies per-suffix conditional miss estimates before
   any conditioning on the endpoint. The only endpoint-conditioned step
   uses the explicit Bayes denominator and exact flat law. No latent cache
   or unobserved ancillary event enters the filtration.
7. The result gives strict polynomial complexity on the stated long regime.
   The binary-fraction leading-bit convention suffices on promised inputs.
   A general rational pair numerator/denominator may have arbitrarily many
   representation bits and needs the separate input-access caveat already
   present. The bound does not establish accuracy on shorter layouts.
   Numerical feasibility of the conservative threshold differs substantially
   from the abstract polynomial claim.

R2-01 enumerated every fair orientation of separate rank-certified fixtures:
at n=3,4,5 the maps hit all 4,32,512 even-parity endpoints with respective
common multiplicity 4. The deterministic remote word was checked at every
distance in n=2,…,10. See r2-triangular/results-v1.json. These fixtures
corroborate the literal switch identity. They do not measure asymptotic
deficiency probabilities or replace the proof above.

