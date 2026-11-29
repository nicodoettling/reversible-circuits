# Nonblind exact-version referee report v1

Role r5-blind, after explicit release from the blind phase. Written 2026-11-14 before the 21:08 deadline. The original blind report remains immutable. This is a later NONBLIND audit of supplied proof versions, not a revision of the blind outcome. All exact input hashes are recorded in nonblind-inputs-v1.json and reproduced below.

## Recommendation and scope

**Recommend ACCEPT of the hyperplane obstruction theorem and worst-start addendum at their reviewed hashes**, subject to the coordinator's final dependency, reproduction, and artifact gates. I found no defect in either argument after independent reconstruction. This is a referee recommendation, not unilateral whole-project certification.

The theorem refutes the universal assertion gap(K)>=1/(dm), already at the admitted d=32,m=128. It proves an exponentially small upper bound along m=4d, ruling out a uniform inverse-polynomial gap in d,m for the exact frozen K. The addendum refutes the proposed T=d^2m^2 schedule as a guarantee from every start, concretely at d=128,m=512.

Neither result establishes reducibility; connectivity remains unresolved in general d>=3. Neither result proves failure of the actual F1 starting law or failure of another kernel. The low stationary mass of the cut is fully compatible with fast convergence from particular initial distributions.

The blind d=2 result gap=1/m remains consistent with this theorem: the hyperplane bound is uninformative at d=2, where the restricted alphabet contains only one symbol.

## Exposure and procedure

The blind report froze at 20:52:48 UTC, before the 20:53:36 deadline. Only after that freeze did the coordinator explicitly release me to inspect the hyperplane proof. I read that full proof and reconstructed its argument before reading any finite output. The reconstruction is preserved in independent-reconstruction-v1.md. I then read the separate worst-start addendum, r4 raw-v1.json, and r4 check_v1.py in that order. I did not read the coordinator's integer-check file or any F1/F2 intake implementation directly. The finite script imports candidate code, so its evidence is implementation-linked; the dimension-independent mathematical proof does not rely on those imports.

No mathematical command was executed by this role. File authoring and hashing were the only Python uses. There were no descendants, network calls, installs, configuration changes, or Git commands.

## Claim-by-claim adversarial audit

### HP-1: restricted alphabet and group

For U a hyperplane, n=2^(d-1)-1 counts its nonzero vectors and also the nonzero covectors annihilating any fixed nonzero vector. Thus |S_U|=n^2 exactly. The matrices of H_U in an adapted basis are [A v;0 1], so |H_U|=2^(d-1)|GL_(d-1)(F_2)|<2^(d(d-1)). The proof does not need to show that the restricted alphabet generates H_U. Lack of generation would only create extra eigenvalue-one components in the moment calculation; it cannot invalidate the upper bound.

Challenge: could H_U contain matrices not preserving U? No. If (g-I)V is in U, then g maps every vector of U back into U. In the adapted basis the displayed block form is forced. Conversely every such block matrix satisfies the condition.

Verdict: valid.

### HP-2: exact transport and rank-two closure

On a segment (a,c_1,...,c_r,b), descending H gives (a,b,bc_1b,...,bc_rb). For a refreshed (a',b'), inverse H carries b' right and conjugates each interior c_l by b'b. This gives g c_l g^-1 with g=b'b and g^-1=bb'. The formula holds with the stated rightmost-first convention and includes r=0.

Writing a=I+uc and b=I+ve gives ab-I=[u v][c+c(v)e;e]. The row replacement is invertible. If image vectors and covectors are each independent, the two maps have rank two and the composition has rank two. Conversely, rank two forces im(ab-I)=span(u,v), and every alternate factorization has the same image plane. Thus if the original endpoints lie in U, every rank-two refresh has both new endpoints in U. Their product with b preserves U, so the interior conjugates also stay in the restricted alphabet.

Challenge: can an exceptional pair with endpoints remaining in U nevertheless exit through an interior conjugate? No: b,b' preserve U, hence their product preserves U. Conversely, if either refreshed endpoint is outside U the output is certainly outside A_U. Thus the finite script's endpoint-only escape test is justified.

Verdict: valid. Exit can occur only when u=v or c=e. The argument never assumes that all exceptional pairs must exit.

### HP-3: transport preserves the conditional bridge law

A Hurwitz move and its inverse conjugate only by a label that preserves U, so both map A_U to itself. They also preserve the product. Their composition T_ij is consequently a bijection of the finite set A_U and preserves its uniform law. Original positions i and j become the adjacent pair after transport without changing their labels.

Challenge: does this require exchangeability of the bridge coordinates? No. The proof invokes the exact transport bijection, not exchangeability. Cyclic rotation is separately used only to count completions of an adjacent pair in a product-I word. Such rotation is a bijection of identity words and does not modify the Markov update boundary rule.

Verdict: valid.

### HP-4: exceptional-pair count

Equal-image ordered pairs number n^3. For covectors, one nonzero functional vanishes on U and has n available images; the other 2n functionals each have k=2^(d-2)-1. Thus equal-covector ordered pairs number n^2+2n k^2. The overlap is exactly the n^2 identical labels. Hence beta=(n^3+2n k^2)/n^4, and beta<=2/n follows already from the union bound and max_c n_c<=n.

Challenge: repeated labels are not being double-counted in the exact formula. They are subtracted once; the looser union bound intentionally overcounts them. At d=2 this gives beta=1, not an invalid small-probability estimate.

Verdict: valid.

### HP-5: conditioning and even return moments

The bridge pair probability is exactly p_(m-2)((ab)^-1)/(n^4 p_m(I)). The proof retains the conditioning denominator. Since m-2 is even, Cauchy-Schwarz bounds every endpoint mass by p_(m-2)(I). The walk need not be central; symmetry under inversion is enough, because the alphabet consists of involutions.

For j=m/2, a_j=p_(2j)(I)=|H_U|^-1 sum lambda^(2j). The trace identity uses translation invariance; real eigenvalues follow from symmetry. Even powers are nonnegative even if the walk is periodic. Cauchy-Schwarz proves log-convexity. The inverse ratios r_j decrease, so r_j^j<=product_(l<=j)r_l=1/a_j<=|H_U|. All denominators are positive, since repeated involution pairs give returns and the eigenvalue-one term also supplies a lower bound.

Challenge: multiplying r_l is an exact telescoping identity, not multiplication of marginal event probabilities. Conditioning on bridge completion is handled once by its explicit probability formula. No cached-prefix or adaptive-conditioning fallacy is present.

Verdict: valid. The factor |H_U|^(2/m) may be loose at small m, but looseness does not harm the theorem.

### HP-6: exit normalization and Rayleigh quotient

For each selected pair, exceptional probability is at most (2/n)|H_U|^(2/m). Half laziness divides this by two. Averaging over pair choices introduces no extra factor, so Phi<=|H_U|^(2/m)/n.

The cut has positive mass because any repeated label makes an even-length identity word. Simultaneous conjugation acts transitively on transvection labels, hence each fixed-position label is uniform on the full library. This gives pi(A_U)<=n/(2^d-1)<1/2. The indicator Dirichlet form equals Q(A_U,A_U^c) for the reversible chain, while its variance is pi(A_U)(1-pi(A_U)). Therefore gap<=Phi/(1-pi(A_U))<2Phi.

Challenge: tiny pi(A_U) does not weaken this Rayleigh upper bound, because pi(A_U) cancels. Reducibility is not assumed away: if present, the variational gap is zero and the upper bound remains valid.

Verdict: valid.

### HP-7: asymptotics and concrete contradiction

At m=4d, the group-order factor is less than 2^((d-1)/2). Using n>=2^(d-2) gives gap<2^(3-d/2). At d=32,m=128, this is gap<1/8192, while the proposed lower bound is 1/(32*128)=1/4096. The parameter condition m>=2d+6 holds. Along the sequence m=4d the exponential upper bound is smaller than every fixed inverse polynomial in d,m for sufficiently large d.

Challenge: the argument does not merely compare empirical spectra at fixed d. It supplies a uniform symbolic upper bound and an explicit admitted contradiction.

Verdict: valid.

### WS-1: stationarity-to-bad-start conversion

Starting the full chain stationarily and conditioning only on X_0 in A gives exactly the law started from nu=pi(.|A). At every later time s, dropping the intersection with X_0 in A bounds the conditional crossing probability by Q(A,A^c)/pi(A)=Phi. Stationarity supplies the unconditioned crossing probability, even though the conditioned chain is not stationary. The union bound gives probability of any exit by time t at most tPhi. Therefore nu K^t(A)>=1-tPhi and TV>=1-pi(A)-tPhi>1/2-tPhi.

Challenge: no independence between crossing events is needed, and the proof does not pretend the conditioned law remains uniform on A at later times. Convexity of total variation then implies that at least one deterministic initial x in A meets the same strict lower bound. This does not identify x efficiently and does not equate nu with the actual F1 law.

Verdict: valid.

### WS-2: concrete time schedule

At d=128,m=512, d^2m^2=2^14*2^18=2^32. The m=4d flow bound gives Phi<2^(2-64)=2^-62. Thus T Phi<2^-30<1/1000. Since pi(A)<1/2, some deterministic start has TV>1/2-2^-30>499/1000 at the frozen time. The admitted threshold is 2d+6=262, below 512.

Verdict: valid; this refutes only a worst-case-start guarantee.

## Finite artifact audit

After preserving the independent proof reconstruction, I inspected r4 raw-v1.json and check_v1.py. The script uses exact integer matrices, exhaustive ordered-pair fibers, integer endpoint dynamic programming, and Fraction arithmetic. It tests rank-drop equivalence and all rank-two refresh options for d=3,4. Reported exact exceptional fractions 11/27 and 67/343 match the symbolic count. Its d=3,m=12 exact cut-flow calculation counts endpoint escapes; this matches the proved criterion above. Return-ratio and Rayleigh tests use exact rational arithmetic.

The d=2,m=10 finite check uses the same ternary Fourier representation as my blind theorem but with transformed coordinates z=-R. Its sign convention dot=z_j-z_i is therefore equivalent to my dot=R_i-R_j. It verifies the implementation's conjugation and full transported-refresh formula on a basis; together with the explicitly checked linear formulas, this covers all words in that vector space. The raw exact gap is 1/10, consistent with the blind all-even-m theorem. This is a finite regression, not by itself a proof for arbitrary even m.

I did not rerun these computations. Their recorded hashes and exact script are preserved as reviewed evidence; coordinator reproduction remains a separate gate. No numerical output is needed for the symbolic hyperplane contradiction.

## Claim disposition

| Claim | Recommendation | Assumptions | Evidence | Scope restriction |
|---|---|---|---|---|
| Hyperplane conditional exit bound | ACCEPT exact version after final coordinator gates | frozen exact K, global uniform stationarity | HP-1 through HP-6 | even m>=2 |
| gap(K)<2^(3-d/2) at m=4d | ACCEPT exact version after final gates | previous bound | HP-7 | all stated d; useful at large d |
| Universal gap>=1/(dm) | REJECTED | none added | d32,m128 contradiction | exact kernel only |
| Uniform inverse-polynomial gap in d,m | REJECTED | none added | exponential upper bound along m4d | worst-case global gap |
| T=d^2m^2 forgets every start | REJECTED | none added | WS-1, WS-2 | deterministic bad start exists |
| Actual F1 is unforgotten at T | OPEN | would require actual-start analysis | no such inference supplied | do not claim |
| General d>=3 irreducibility | OPEN | no connectivity input | gap upper bound does not resolve it | keep separate |
| Blind d2 gap=1/m | retain PROVISIONAL pending another role's fresh proof review | frozen K, even m>=2 | blind proof plus compatible finite regression | reviewer should not certify own theorem |

No negative or minority finding was discarded: the blind higher-dimensional uncertainty remains preserved in the frozen report, and the later proof resolves only the stated worst-case quantitative claims. No repair of the reviewed obstruction was needed.

## Reviewed source hashes

* `experiments/20261114-f2-convergence/r3-obstructions/hyperplane-obstruction-proof-v1.md`: `d3076913006bd28c9edf69582e952096cd57807a32c3268df780d75f65c06577`
* `experiments/20261114-f2-convergence/r3-obstructions/worst-start-addendum-v1.md`: `349eab5ef8d550c2a801b219be1baecbc840fb3e357f2b31fc6457a19032ba94`
* `experiments/20261114-f2-convergence/r4-finite/raw-v1.json`: `d3e0e31ba43a381aa5816be4f16c2c4293d5e0b26a98f0a042e581f6db90d2d0`
* `experiments/20261114-f2-convergence/r4-finite/check_v1.py`: `fd0c7eb07be45234906dd11466b3c407a48709bb2fe809d7eda5b071874151af`
