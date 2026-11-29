# Exact-version review of r2 proof v2

Reviewer r3-obstructions, 2026-11-14. Reviewed full r2-quantitative/proof-v2.md, SHA256 f86974aa18f6665ed9fb2ee6c0c4540b7450650d687906d12b75f0c1a4eedb3c. The new authoritative front was read in full. Its retained v1 suffix was compared byte-for-byte with the already fully reviewed immutable v1; cmp returned success. The complete v1 referee report is retained below, so this is a full review version rather than an abbreviated replacement.

Disposition: retain the exact spectral-tail reduction R2-SPLIT as a proved conditional reduction; retain ST-F1 as explicitly unresolved. The new three-state fixture is arithmetically valid and correctly demonstrates that a terminal Rayleigh threshold is sufficient but need not be necessary. No change to model/kernel/start/schedule or old elementary proofs was found. No repair is requested. Review remains correlated and does not independently certify ST-F1.

## Spectral split and quantifiers

The new interval [1-2/m²,1] is explicitly closed, so threshold equality and all additional centered eigenvalue-one vectors are included. Because g0=f0-1 is centered, only the global constant mode is absent; reducible component-weight discrepancies are not silently removed. For the complementary spectrum, lambda<1-2/m², positivity of K and the warm bound give

    ||K^T g0||² <= S_F1+(1-2/m²)^(2T)||g0||²
                 <= S_F1+exp[-(4-4 ln2)d²].

Here T=d²m² is unchanged. Cauchy-Schwarz yields S1 exactly, and sqrt(a+b)<=sqrt(a)+sqrt(b) yields S2 under the explicit unproved S_F1<=exp(-2d). Both terms are negligible in d and remain so after polynomially many independent whole calls. The proof does not assume independence of spectral components; orthogonality supplies the squared-norm sum.

For d2, gap1/m exceeds2/m² for every admitted m>=10, so the slow centered projection is indeed zero. This uses the already reviewed all-even GL2 theorem and does not extend to d>=3.

The status is appropriately conditional. ST-F1 is an explicit scalar property of the actual initial density and full kernel. No estimate of that scalar is supplied, and no unproved assumption is presented as a cryptographic reduction. TE-F1 remains a separate, possibly stronger sufficient route; the text correctly avoids asserting implication between their numerical conditions.

## Exact three-state adversarial fixture

Direct reconstruction confirms the stochastic matrix entries: K11=K22=449/600, K12=149/600, K13=K23=1/300, K33=149/150. All are nonnegative, rows sum to one, symmetry gives uniform stationarity, and all diagonal entries exceed1/2. The orthogonal nonconstant vectors u=(1,-1,0), v=(1,1,-2) have eigenvalues1/2 and99/100 because their Euclidean squared norms are2 and6.

The stated initial density (111/100,91/100,98/100) is positive with uniform mean one. Its squared slow and fast masses are1/5000 and1/150 in L²(uniform). At t10 the slow mass is at least1/6250 by Bernoulli's inequality; the fast mass equals1/157286400<1/100000000. Thus B/A<1/16000<1/48, which gives terminal alpha10<1/50 exactly: rearranging that inequality requires0.48B<0.01A.

The scaled-amplitude interpretation is valid: making the initial slow amplitude arbitrarily small and letting the fast mode decay longer can produce arbitrarily small TV with terminal quotient near1/100. This refutes only necessity of the terminal threshold in that auxiliary model. It is not evidence for ST-F1 in GL. The author explicitly says the coordinator's computational replay is pending; this review uses exact hand algebra and does not misreport a new run.

## Why rare cuts are insufficient for spectral overlap

The coefficient identity

    <g0,h_A>²=[mu0(A)-pi(A)]²/[pi(A)(1-pi(A))]

follows by expanding the centered normalized indicator. The example pi(A)=epsilon³, mu0(A)=epsilon has coefficient of order1/epsilon, so small event probability alone gives no L² projection bound. The artifact also correctly distinguishes an indicator from an eigenvector. This is a necessary warning against transferring my hyperplane cut or the initial cut-mass lemma directly to ST-F1.

The authoritative v2 front updates universal GAP-F2 from unresolved to refuted, preserving historical v1 prose explicitly as provenance. No contradictory live status remains. The actual-start target is ST-F1 or another sufficient initial spectral-overlap bound; it is unresolved, and the hyperplane proof remains solely a global worst-case obstruction.

No mathematical program was launched by this reviewer. Only read-only file comparison/hash commands were used for version binding. All v1 checks and retained failed shortcuts follow verbatim.

---

# Fresh exact-version review of r2 proof v1

Reviewer: r3-obstructions, 2026-11-14. Same requested model and shared project lineage; this is correlated adversarial review, not statistically independent or external certification. No mathematical script was run by this reviewer.

Reviewed full artifact: ../r2-quantitative/proof-v1.md, SHA256 d6c32fdf99ee800a5e5a912ff277200050c7d013da55b93ff3d8aa2b0c57c454. Also read the complete frozen intake F1 and F2 code/proofs, exact F2 cross-review, and r4-finite/raw-v1.json. The review inspected the complete displayed proof rather than relying on the author's checkpoint.

Verdict: retain R2-WARM, R2-TERM as a conditional implication, R2-CUT-START, and the GL2 Fourier boundary theorem in their exact stated scopes. No blocking error was found. TE-F1 remains unproved. The hyperplane obstruction invalidates a global polynomial-gap route but does not invalidate this actual-density reduction. Coordinator acceptance and exact-version binding remain separate gates.

## 1. Raw F1 density and its constant

The actual input law is correctly identified. Given prefix P of fixed length L, the deterministic completion and optional triple lengths are determined, and the independent padding list can be read back from the doubled suffix. Thus the raw encoding is injective even though k(P) varies with P. The square-probability sum is exactly

    sum μ_raw²=M^(-L) E_P[M^(-k(P))].

Multiplying by |Omega|=M^m p_m(I) gives the displayed raw density norm. Independent basis conjugation and rotation are fixed uniform-target permutations for each realized choice. Their average contracts L2 by convexity; no equivariance of the deterministic completion algorithm is being assumed.

The padding lower bound k(P)>=floor(d/2)+2 is valid: for odd d its minimum can occur at odd length ell=d; for even d it can occur at odd ell=d-1. The d2 parity restriction only improves the bound. The elementary endpoint inequality p_m(g)<=1/M is correct because the M summands p_(m-1)(s^-1g) have distinct arguments and total at most one. It requires no base-walk mixing or return-probability approximation.

Constants checked separately: d2 uses3^6<2^12<2^16; d3 uses21²=441<512, hence21^8<2^36; d4 uses M<2^7 and exponent9, giving2^63<2^64. For d>=5 the stated quadratic difference is positive at5 and strictly increases. Thus the strict norm bound <2^(4d²) holds, including the exceptional small dimensions.

This result does not contradict F1's cyclic-duplicate attack: a large L2 upper bound is not closeness. The proof retains that negative finding explicitly.

## 2. Terminal spectral Jensen implication

Every conjugated exact pair-refresh operator is an orthogonal projection under uniform pi. Their mean is positive semidefinite and K is half that mean plus half identity, so every eigenvalue lies in[1/2,1]. This proves the positivity needed for logarithms; laziness alone would only give[0,1], but the stronger lower bound is actually available here.

For VT>0 the finite spectral weights q_j=a_j² lambda_j^(2T)/VT sum to one exactly. The identity V0/VT=E_q[lambda^(-2T)] is exact. Jensen for exp and -log lambda>=1-lambda imply V0/VT>=exp(2T alpha_T). This remains valid if reducibility supplies additional eigenvalue-one vectors. It proves the claimed terminal-energy implication without replacing a terminal law by an initial marginal.

Under alpha_T>=2/m² and T=d²m², Var(f_T)<=Var(f0)exp(-4d²). Combining Var(f0)<2^(4d²) and TV<=sqrt(Var)/2 gives exactly

    TV < (1/2) exp[-(2-2 ln2)d²].

The coefficient is positive. If VT=0 the output is exactly pi, as stated. The proof is conditional on TE-F1; it does not prove that premise or that F1 avoids all global slow eigenvectors.

The rejected one-step squaring shortcut is a correct regression: equal weight on eigenvalues1 and1/2 has Rayleigh1/4 but squared norm ratio5/8>9/16. The replacement terminal-weight argument survives this example. CP-1's invalid multiplication is not used: the probability weights are explicit and Jensen is applied once to their actual finite law.

## 3. Actual initial mass of the hyperplane cuts

Conditioning on the independently sampled conjugating H first is valid even though H is sampled later in the implementation: independence permits this order of analysis. The raw event is confinement to H^-1 U, which is then a fixed hyperplane. Prefix images are iid uniform nonzero. Conditional on the entire prefix, the number of padding symbols is fixed and their images are fresh iid uniform nonzero. Requiring completion/triple confinement can only decrease probability, so

    mu0(A_U)<=a_d^(L+k_*).

The adaptive padding count is handled with the pointwise inequality a_d^k(P)<=a_d^k_* before averaging, not by falsely treating it as fixed and independent. Rotation leaves confinement unchanged. Union over the exactly2^d-1 hyperplanes is valid, including repeated membership. At m4d, L=2d-6 gives the stated strict upper bound2^(4-d-floor(d/2)). The admitted restriction d>=3 for this specialization is correct: m4d is below d2's threshold10.

This proof is a useful adverse check on overinterpreting my own hyperplane bottleneck. It establishes only small INITIAL mass of these particular cuts. It does not bound later entry, stationary cut mass, density ratios, or spectral projections. The author says so explicitly. The general F1-start mixing problem remains unresolved.

## 4. GL2 positive boundary theorem

I checked the algebra directly. Writing the three reflections as r_x(z)=-z+x gives the alternating-sum bridge constraint. The Hurwitz map is(x,y)->(y,2y-x). Transport-refresh-inverse transport adds a uniform multiple of v_ij with endpoints1 and interior2. For example a separation of one interior site gives(x1,x2,x3)->(x1+t,x2+2t,x3+t), verifying the transport orientation.

Character averaging gives eigenvalue1-B/[m(m-1)], including the half-hold factor. The triangular change z_i=y_i+2 sum_(k<i)y_k satisfies z_j-z_i=y_i+y_j+2 sum_(i<k<j)y_k overF3. The alternating annihilator maps exactly to constant z, so trivial characters are correctly identified. Every nonconstant z has at least m-1 unequal-position pairs, with equality for one exceptional value. Thus the exact gap is1/m and eigenvalue1 is simple, establishing irreducibility in every even length. m2 gives the independently known gap1/2.

R4's inspected raw artifact records19683 bridge characters at d2,m10, exact gap1/10, initial chi-square40, Dirichlet12 and Rayleigh3/10. The proof's hand calculation of chi-square40 agrees: the two cyclic doubled-matchings each have3^5 words, intersection3, and multiplying the squared-probability sum by3^9 yields norm squared41. These finite facts support the algebra but do not replace it, and none transfers to d>=3.

## Scope ledger

| Claim | Reviewed status | First unresolved issue |
| --- | --- | --- |
| R2-WARM, exact initial norm bound | retain as proved elementary statement | no implication of initial near-uniformity |
| R2-TERM, terminal Jensen bound | retain as proved conditional implication | TE-F1 must still be proved |
| R2-CUT-START, hyperplane initial mass | retain as proved elementary statement | no later-time/spectral control |
| R2/R4 GL2 all-even gap1/m | retain as proved boundary theorem | no extension to d>=3 |
| Actual F1 output close at frozen T for general d | unresolved | exact terminal Rayleigh or alternative forgetting bound |
| Universal polynomial worst-case gap | refuted by r3 hyperplane proof, subject to its separate review | do not reinstate this premise |

No repair to the reviewed artifact is requested. Retain the failed squaring shortcut, small-dimensional positive case, F1 cyclic-repeat rejection, and actual-start limitation in the final synthesis.
