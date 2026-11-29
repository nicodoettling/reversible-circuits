# Halfway checkpoint v1

UTC 2026-11-14 20:52. Status: author proofs pending exact-version review.

Selected route: L2 warm start and terminal-energy variance reduction for actual F1 at frozen T=d²m².

Proved candidate lemma: with M=(2^d-1)(2^(d-1)-1), f0=dμ_F1/dπ and b_d=2d+4-floor(d/2),

    ||f0||²₂ <= p_m(I) M^(2d+6) E[M^(-k(P))]
              <= M^(b_d-1) < 2^(4d²).

Here P is F1's iid prefix, ℓ=rank(eval(P)-I), and k(P)=(2d+6-ℓ-3(ℓ mod2))/2 is its number of independent doubled padding symbols. The raw input encoding is injective; conjugation and cyclic rotation are averages of π-preserving permutations. The p_m(I)<=1/M estimate follows directly from convolution by the uniform library. All d>=2 and admitted nontrivial m are covered; no initial nearness to uniform is claimed.

Candidate quantitative reduction: define fT=K^T f0 and E_K(f,f)=<f,(I-K)f>π. If ONLY this terminal density satisfies

    E_K(fT,fT) >= (2/m²) Varπ(fT),

then TV(μ_F1 K^T,π) <= (1/2) exp[-(2-2 ln2)d²]. This follows from a terminal-tilted spectral Jensen bound, not the invalid inference that a Rayleigh quotient automatically yields a squared one-step contraction. The displayed terminal inequality is FIRST UNPROVED STEP for d>=3. A global gap>=2/m² would suffice but is stronger and may be refuted by another worker's cut.

Boundary progress coordinated with r4: its GL2 Fourier derivation gives a character increment y·v_ij=z_j-z_i, where z_i=y_i+2 sum_(k<i)y_k over F3. Nontrivial bridge characters correspond to nonconstant z modulo constants. At least m-1 unordered pairs have distinct z; equality is attained. Thus exact d2 even-length gap candidate is1/m. Full derivation/check remains with r4; this is correlated collaboration.

No mathematical computation launched by r2. Requested an optional finite r4 check of d2,m10 initial χ²=40 and initial Rayleigh quotient; success at t0 alone would not prove the terminal inequality. CP-1 remains rejected; no multiplied adaptive marginal events occur. Frozen m0,2 are exact controls; d>=3 odd words remain unsupported.

Next: freeze full proof with constants and failed shortcuts by21:00:36; read and assess r3 hyperplane cut against actual F1 mass; send exact version for cross-review. No global mixing or security claim is certified.
