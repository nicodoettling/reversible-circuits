# Actual-F1 variance route: immutable proof v2

Author: r2-quantitative. Frozen 2026-11-14. This is a full version: its new authoritative refinement is followed by the entire unchanged v1 proof, including all proofs and failed routes. The v1 text is retained for exact provenance, not silently edited. The first unproved obligation for v2 is now **ST-F1** below. TE-F1 from v1 remains a valid, potentially stronger sufficient condition; no unconditional convergence claim is made.

Version1 SHA256: d6c32fdf99ee800a5e5a912ff277200050c7d013da55b93ff3d8aa2b0c57c454. R3's full exact-version review of v1 is r3-obstructions/r2-cross-review-v1.md, SHA256846151b7d4748ec1d89fa58f177114a73c6263c17b237c63c4f7d5bdf2d8d85c; it requested no repair of the warm bound, terminal implication, actual-start cut mass or GL2 theorem. Same-model review is correlated. The new refinement requires its own exact-version review.

## Authoritative v2 scope and finding

The model, kernel, target, admitted requests and actual F1 initialization are unchanged. In particular d>=2, all uniquely labeled GL_d(F_2) transvections, rightmost-first products, counting-uniform ordered identity words, half hold and uniform nonwrapping transported pair refresh, and T=d²m². The following treats admitted even m>=2d+6; m0,2 are exact controls. Odd feasible d>=3 requests remain unsupported. The exact kernel, not the strict capped approximation, is the object.

R3's full frozen hyperplane-obstruction-proof-v1.md has now been read together with r4's exact raw checks and full review. Its stationary boundary-flow argument refutes the universal GAP-F2 bound and, along m=4d, every inverse-polynomial worst-case spectral gap in d,m for this kernel. V1's historical statement that this global route remained unresolved is superseded here. The proof does not refute actual F1 forgetting. Our proved bound that μ_F1(image span<d)<2^(4-d-floor(d/2)) at m4d is only an initial event-mass estimate.

The v1 terminal Rayleigh condition can be unnecessarily demanding: after all fast modes decay, an already negligible slow component may dominate the terminal Rayleigh quotient. We therefore use the same spectral-variance route but retain that component explicitly instead of requiring a lower bound on the terminal quotient.

## R2-SPLIT: exact initial spectral-tail reduction

Use π,K,f0 and g0=f0-1 as defined and proved in the full v1 material below. In particular the proved warm bound is

    ||g0||²₂ <2^(4d²).

Let

    η=2/m²,
    P_slow = orthogonal spectral projection of K onto [1-η,1],
    S_F1(d,m)=||P_slow g0||²₂.

The interval is CLOSED at1-η. The complementary fast spectral interval is[1/2,1-η). This convention assigns a threshold equality to the slow part and removes boundary ambiguity. The constant eigenfunction has coefficient zero because g0 is centered. Any OTHER eigenvalue-one vectors caused by reducibility are included in P_slow and are not discarded. Thus no irreducibility premise has been silently restored.

**Statement (proved conditional reduction, review pending).** For every admitted even m>=2d+6,

    TV(μ_F1 K^T,π)
      <=(1/2) sqrt{ S_F1(d,m)+exp[-(4-4 ln2)d²] }.         (S1)

In particular the explicit sufficient statement

    S_F1(d,m) <= exp(-2d)                                 (ST-F1)

for every d>=3 and admitted m gives

    TV(μ_F1 K^T,π)
      <=(1/2) exp(-d)+(1/2) exp[-(2-2 ln2)d²].             (S2)

This is negligible as d grows, uniformly in admitted m, and hence also for polynomially bounded output lengths and polynomially many independent calls. More generally any negligible upper bound on sqrt(S_F1) suffices. The exact benchmark exp(-2d) is a sufficient target, not an assumed fact or a security assumption declared true by definition.

**Proof.** Write g0=sum_j a_j e_j in an orthonormal eigenbasis of K, including all centered eigenvalue-one modes. Orthogonality gives

    ||K^T g0||²₂
      = sum_(λ_j>=1-η) a_j² λ_j^(2T)
        +sum_(λ_j<1-η) a_j² λ_j^(2T)
      <= S_F1(d,m)+(1-η)^(2T)||g0||²₂
      <= S_F1(d,m)+exp(-2ηT)2^(4d²)
      = S_F1(d,m)+exp[-(4-4 ln2)d²].

The Cauchy-Schwarz TV bound gives(S1). Applying ST-F1 and sqrt(a+b)<=sqrt(a)+sqrt(b) yields(S2). This is one exact spectral expansion and two deterministic inequalities, not a multiplication of adaptive marginal event probabilities. □

**FIRST UNPROVED STEP IN V2.** ST-F1, or another sufficiently small bound on S_F1(d,m), is unresolved for d>=3. It is a single spectral projection of the actual specified initial density, before any Markov evolution. It tolerates arbitrarily small global gaps, and can even tolerate reducibility when F1 gives sufficiently accurate component weights. No estimate of that projection is established here. Unlike a whole-space Poincare inequality, it does not constrain modes orthogonal to g0.

For d=2, the all-even-length theorem in v1 gives gap1/m>2/m² for m>=10. Hence the slow projection of every centered density is zero, and S_F1(2,m)=0. This exactly resolves the d2 boundary, without implying a growing-d estimate.

The v1 TE-F1 condition is retained as an alternative sufficient condition with stronger error exp[-(2-2 ln2)d²]. It is not logically asserted that ST-F1 implies TE-F1 or vice versa. The refinement avoids requiring slow mass to disappear altogether in a terminal Rayleigh average. The two conditions may be incomparable numerically for a fixed initial density.

## New failure fixture: terminal Rayleigh can miss already small error

The following is an exact hand-check fixture, not an unreserved computational run. On three states with uniform π let u=(1,-1,0), v=(1,1,-2), J be the all-ones matrix and

    K=J/3+(1/4)u u^T+(33/200)v v^T.

This is a symmetric stochastic matrix: K13=K23=1/300, K12=149/600, K11=K22=449/600 and K33=149/150. Its diagonal is at least1/2. The nonconstant eigenvalues are1/2 along u and99/100 along v. (The off-diagonal numerator149 gives149/600=0.248333..., consistent with the displayed formula.)

Set

    f0=1+(1/100)v+(1/10)u=(111/100,91/100,98/100).

This is a positive mean-one density. Its slow squared mass at thresholdη=1/50 is||v/100||²_π=1/5000, while its fast squared mass is||u/10||²_π=1/150. At t=10 the slow variance is

    A=(1/5000)(99/100)^20 >=(1/5000)(1-20/100)=1/6250,

and the fast variance is B=(1/150)4^-10<1/100000000. Therefore

    α_10=(A/100+B/2)/(A+B)<1/50,

because B/A<1/16000<1/48. Nonetheless the slow mass was small to begin with and TV is bounded by sqrt(A+B)/2. A scaled family replacing1/100 by a smaller amplitude makes that error arbitrarily small while, after a sufficiently long fast-mode burn-in, the terminal Rayleigh quotient remains close to1/100. Thus small final TV does not require the terminal quotient threshold1/50. This fixture has not been used to certify ST-F1 for the GL kernel; it only prevents treating TE-F1 as necessary.

The coordinator was asked to reproduce this finite rational fixture under its own reserved regression job. A pending check is not reported as passed here.

## Why the hyperplane mass lemma does not prove ST-F1

For any event A with0<π(A)<1, the normalized centered indicator

    h_A=(1_A-π(A))/sqrt[π(A)(1-π(A))]

satisfies

    <g0,h_A>² = [μ0(A)-π(A)]²/[π(A)(1-π(A))].             (S3)

Thus even a negligible μ0(A) does not give a small L² coefficient unless π(A) is controlled too. For example π(A)=ε³ and μ0(A)=ε make this squared coefficient grow on the order of1/ε. An indicator is also not automatically an eigenvector: a small Rayleigh quotient identifies a slow direction through its spectral decomposition, but does not make projection coefficients equal to event probabilities. Neither replacement is legitimate. Our cut-mass bound establishes only that a simple worst-start probability argument cannot be transferred directly to F1.

This explicit limitation is retained alongside the positive lemma. No slow spectral overlap has been bounded from the initial rank statistic alone. At m4d the bad cut family is initially rare under F1; at minimal m the duplicate-rich raw state needs a separate nonequilibrium analysis. Neither observation closes ST-F1.

## Updated claim graph and disposition

| Claim | Current status | Evidence and dependence |
| --- | --- | --- |
| R2-WARM: norm²<2^(4d²) | proved; v1 same-model review found no repair | full proof below; r3 r2-cross-review-v1 |
| R2-TERM: terminal Rayleigh implication | proved conditional; v1 review found no repair | TE-F1 remains an unproved sufficient hypothesis |
| R2-SPLIT: spectral-tail implication(S1) | proved author conditional reduction; new review pending | exact spectral split plus R2-WARM |
| ST-F1: initial slow mass<=e^-2d | unresolved | first unproved step; includes extra eigenvalue-one modes |
| Actual F1 initial hyperplane union mass bound | proved; v1 review found no repair | no stationary mass, later-time or spectral inference |
| GL2 exact gap1/m | proved author theorem, finite exact check, v1 review found no repair | all even lengths; no transfer to d>=3 |
| Universal GAP-F2 and inverse-polynomial worst-case gap | refuted by r3 proof, reviewed by r2/r4 | exact admitted d32,m128 counterbound; exponential family m4d |
| General actual F1 convergence/security | unresolved | neither ST-F1 nor another sufficient condition proved |

No new sampler, schedule, kernel, initialization, probability model or assumption has been substituted. V2 only changes the sufficient analytic question. CP-1 remains rejected, all failed routes remain below, and no new mathematical computation has been launched by r2.

---

# Full immutable v1 proof retained verbatim below

# Actual-F1 variance route: immutable proof v1

Author: r2-quantitative. Frozen 2026-11-14. Status: elementary author arguments for the warm bound, terminal-energy implication and initial cut-mass estimate; exact-version cross-review pending. The terminal-energy hypothesis is **unresolved**, not a theorem about F2. The d=2 diagonalization below is a collaboration with r4-finite, whose independent exact-code check is recorded separately; both reviewers share the same model lineage.

## Frozen model and scope

Let d>=2, G=GL_d(F_2), and S be the full set of uniquely labeled transvections (u,c), u,c nonzero, c(u)=0, representing I+uc. Write M=|S|=(2^d-1)(2^(d-1)-1). Products act rightmost first. Let Ω={ordered words in S^m with product I} and π be counting-uniform on Ω. The exact uncapped kernel K holds with probability1/2 and otherwise chooses uniform i<j; applies H(a,b)=(b,bab) at j-1,...,i+1; refreshes the resulting adjacent pair uniformly over its complete same-product fiber; and applies inverse Hurwitz moves at i+1,...,j-1. There is no wrap.

The frozen actual sampler admits m=0,2 or even m>=r=2d+6. Its initialization μ0 is exactly F1 in the immutable intake candidate_v1.py, followed by T=d²m² applications of K. The kernel's exact pair refresh, stationarity and self-adjointness are reviewed intake dependencies. They do not imply irreducibility. The historical S_N local {3,4,5} chain is not this kernel. For d>=3 odd identity lengths exist but are unsupported by the frozen Sample. Strict capped sampling is excluded from the exact claims; the prior separately reviewed truncation error can be added by coupling.

All norms, variances and inner products below are in L²(π). Put f_t=d(μ0 K^t)/dπ=K^t f0 and E_K(f,f)=<f,(I-K)f>. Uniform π gives this density evolution because K is reversible. A possible reducible chain is allowed throughout the actual-start reduction.

## R2-WARM: an initial bound independent of m in its exponent

**Statement (proved author lemma).** For every admitted nontrivial d,m, let P be F1's iid prefix of length L=m-r, let ℓ(P)=rank(eval(P)-I), and define

    k(P)=(r-ℓ(P)-3(ℓ(P) mod2))/2,
    k_* = floor(d/2)+2,
    b_d = r-k_* = 2d+4-floor(d/2).

Then

    ||f0||²₂ <= p_m(I) M^r E[M^(-k(P))]
              <= M^(b_d-1) < 2^(4d²),                    (W1)

where p_m is the endpoint law of m iid uniform S symbols. Consequently χ²(μ0||π)=Varπ(f0)<2^(4d²).

**Proof.** F1 first draws P with probability M^-L, appends its deterministic inverse-completion word of length ℓ(P), appends the fixed identity triple exactly when ℓ(P) is odd, and then draws k(P) independent uniform symbols, each repeated twice. Rank(eval(P)^(-1)-I)=rank(eval(P)-I), so the reviewed completion length is ℓ(P). Since r is even, the parity of r-ℓ is exactly that of ℓ, yielding the displayed k(P).

The mapping from (P, ordered padding-symbol list) to the raw unrotated, unconjugated word is injective. Its first L symbols recover P; P determines the completion, whether the fixed triple occurs, the padding start and padding length; the first symbol of each doubled block then recovers each padding symbol. Therefore, at every word in this raw image, the raw probability is exactly M^(-L-k(P)). In particular,

    sum_w μ_raw(w)²
      = sum_P M^k(P) M^(-2L-2k(P))
      = M^-L E_P[M^(-k(P))].

As |Ω|=M^m p_m(I), the raw squared density norm equals p_m(I) M^r E[M^-k(P)]. F1's subsequent independent uniform basis conjugation and cyclic rotation form a convex mixture of permutations of Ω. Each preserves π, hence is an L² isometry; Jensen's inequality makes their average an L² contraction. This proves the first inequality in(W1), without requiring equivariance of the deterministic completion algorithm.

We have0<=ℓ<=d. For ℓ even, k=(2d+6-ℓ)/2; for ℓ odd, k=(2d+3-ℓ)/2. Minimizing over these cases shows k>=floor(d/2)+2. The bound is deliberately conservative at d=2, where sign parity excludes odd ℓ and actually k>=4. At d=2 the fixed triple is never requested.

For any m>=1 and g in G,

    p_m(g)=(1/M) sum_(s in S) p_(m-1)(s^(-1)g) <=1/M,    (W2)

because the M arguments are distinct and p_(m-1) is a probability mass function. Thus the second inequality in(W1) follows. No base-walk mixing estimate is used.

For the final elementary constant, M<2^(2d-1). At d=2, M=3 and b_d-1=6, so M^6<2^12<2^16. At d=3, M=21 and b_d-1=8; 21²=441<512=2^9 gives21^8<2^36. At d=4, b_d-1=9 and9(2d-1)=63<64. For d>=5,

    b_d-1 <= (3d+7)/2,
    (b_d-1)(2d-1) <=3d²+(11/2)d-7/2 <=4d².

The last difference d²-(11/2)d+7/2 is positive at d=5 and increases thereafter. Hence M^(b_d-1)<2^(4d²) for every d>=2. □

This does not say F1 is close to uniform. F1 still has its accepted cyclic-duplicate attack. Exponentially large density is compatible with that attack. The gain is that the logarithmic initial cost is O(d²), whereas the point-mass bound in the prior GAP-F2 implication costs O(dm).

## R2-TERM: a terminal Rayleigh estimate suffices for actual-start forgetting

**Statement (proved conditional implication).** Let K be the frozen exact kernel on an admitted nontrivial fiber. If Varπ(f_T)=0, its output is exactly π. Otherwise define

    α_T = E_K(f_T,f_T)/Varπ(f_T).

Without assuming irreducibility or a global gap,

    Varπ(f_T) <= Varπ(f0) exp(-2T α_T).                  (V1)

In particular the single inequality

    E_K(f_T,f_T) >= (2/m²) Varπ(f_T)                     (TE-F1)

implies, at the unchanged T=d²m²,

    TV(μ0 K^T,π) < (1/2) exp[-(2-2 ln2)d²].             (V2)

For polynomially many independent calls this statistical bound multiplies by at most the number of calls. Adding the retained strict truncation error is a separate, valid coupling step. Neither conclusion applies until TE-F1 is proved.

**Proof.** Each transported exact pair refresh is a self-adjoint orthogonal projection, so its spectrum is nonnegative and at most1. Their convex average is positive semidefinite; K is half that average plus half I, hence its eigenvalues lie in[1/2,1]. Let {e_j} be an orthonormal eigenbasis and write g0=f0-1=sum_j a_j e_j, with eigenvalues λ_j. This expansion includes any additional eigenvalue-one vectors caused by reducibility. Then

    V0=sum_j a_j²,
    VT=sum_j a_j² λ_j^(2T),
    α_T= [sum_j a_j² λ_j^(2T)(1-λ_j)] / VT.

When VT>0 define the finite probability weights q_j=a_j² λ_j^(2T)/VT. This is an explicitly declared terminal tilted spectral law, not a conditional law silently substituted for an earlier marginal. We have

    V0/VT = sum_j q_j λ_j^(-2T)
            >= exp[-2T sum_j q_j log λ_j]
            >= exp[2T sum_j q_j(1-λ_j)]
            = exp(2T α_T).

The first inequality is Jensen for exp, the second is-log λ>=1-λ. This proves(V1). Cauchy-Schwarz gives TV<=sqrt(VT)/2. Applying(W1), TE-F1 and T=d²m² proves(V2), since sqrt(V0)<exp(2 ln2 d²). The constant2-2 ln2 is strictly positive. □

**First unproved step.** TE-F1 is unresolved for d>=3. More generally an inverse-polynomial lower bound on the terminal Rayleigh quotient with enough accumulated exponent would suffice. This is a statement about one fully specified density at one fully specified time, not all functions on Ω. It allows some global slow modes or disconnected classes, provided the actual initial law has no obstructive projection onto them. No proof of that property is presently supplied.

A global spectral gap>=2/m² would imply TE-F1, but is strictly stronger and is not asserted. Throughout m>=2d+6,2/m²<1/(dm), so it is already weaker than the prior sufficient GAP-F2 target. The actual-start TE-F1 statement is weaker still. The global hyperplane obstruction developed by r3 must be retained; it is not automatically a counterexample to TE-F1.

## Failed shortcuts retained

1. **Invalid one-step Rayleigh squaring.** From E(g,g)>=a||g||² one may not conclude ||Kg||²<=(1-a)²||g||² for that one vector. The squared eigenvalue is convex; a mixture of slow and fast modes gives the opposite Jensen direction. Example: K has eigenvalues1 and1/2 with equal spectral weights. Then a=1/4, but ||Kg||²/||g||²=5/8>9/16=(1-a)². This is why(V1) uses the terminal spectral weights explicitly. A global Poincare bound does yield the usual squared contraction because it excludes every eigenvalue above1-a, but that global hypothesis is unavailable here.
2. **Initial Rayleigh does not suffice.** An α_0 lower bound alone cannot be iterated: fast modes decay first, exposing slow modes. The d2,m10 finite initial Rayleigh3/10 is a useful arithmetic check, not a d>=3 mixing proof.
3. **Warm density does not defeat a global bottleneck.** M^O(d) density control alone does not say that F1 has zero projection onto slow modes. It only reduces the prefactor once a suitable contraction estimate is proved.
4. **No adaptive product estimate.** The padding calculation conditions on the full prefix P, under which the padding symbols are fresh independent uniform. We first calculate their actual conditional law and then average. No product of unconditioned selected-hit bounds is used.
5. **No canonical hub.** There is no path comparison in this argument and no congestion claim hidden in a normal-form construction.

## R2-CUT-START: actual F1 mass of the hyperplane family

This lemma assesses only the initial law, independently of the validity of r3's stationary-flow argument.

Fix a hyperplane U in F_2^d, and let A_U be the event that every gate image vector u belongs to U. Set

    a_d=(2^(d-1)-1)/(2^d-1) <1/2,
    L=m-(2d+6),   k_*=floor(d/2)+2.

**Statement (proved author lemma).**

    μ0(A_U) <= a_d^(L+k_*),                              (C1)
    μ0(dim span{u_1,...,u_m}<d)
       <= (2^d-1) a_d^(L+k_*).                          (C2)

In particular, at m=4d for d>=3, where this length is admitted,

    μ0(dim span{u_i}<d) < 2^(4-d-floor(d/2)).             (C3)

**Proof.** Condition first on the independent conjugating matrix H. The event after conjugation is the raw event A_(H^-1 U); cyclic rotation leaves it unchanged. Each prefix symbol has an independent uniform nonzero image vector, so all L lie in H^-1 U with probability a_d^L. Given the entire prefix, the k(P) padding images are independent and uniform nonzero; requiring all of them to lie in this same hyperplane has conditional probability a_d^k(P)<=a_d^k_*. Requiring the completion and optional triple images to lie there only reduces the probability. Therefore the unconditional probability is at most a_d^(L+k_*), uniformly in H, proving(C1). Every proper image span lies in at least one hyperplane. There are exactly2^d-1 hyperplanes over F_2, one for each nonzero covector, so a union bound proves(C2). At m=4d, L=2d-6, and using a_d<1/2 gives(C3). □

(C3) says this entire slow-cut family has exponentially small actual initial mass at r3's chosen length. It does not bound target mass, later entry probability, or the L² projection of f0 onto near-one eigenvectors. Even negligible event masses may have a large density ratio. Thus it does not establish actual-start forgetting and does not contradict the possible exponential global gap obstruction. At the shortest admitted length L=0, F1 is a doubled word on d+3 iid gates and rank deficiency need not be negligible; however its many literal doubled pairs give escape opportunities, so the stationary cut bound cannot be directly applied to that nonequilibrium start.

## Boundary theorem with r4: exact GL2 spectrum

This derivation records the algebraic step supplied by r2 to r4 after r4 identified the linear model. It is not an independent blind review. R4's frozen code and exact raw artifact check the implementation correspondence at d2,m10 and finite smaller cases.

**Statement.** For d=2 and any even m>=2, the exact kernel is irreducible on Ω and has spectral gap exactly1/m. This includes every admitted nontrivial d2 length. m=0 is a singleton exact control, for which a nontrivial gap need not be assigned.

GL2 acts as S3 on the three nonzero vectors. Label its three transvections by x in F3 so they act as r_x(z)=-z+x. For even m, the word product is identity iff

    x_1-x_2+x_3-...-x_m=0.

Thus Ω is an (m-1)-dimensional F3 vector space V. A pair product depends only on x-y; exact pair refresh adds the same uniform t in F3 to both labels. Also H(x,y)=(y,2y-x), with inverse(2x-y,x). The selected transport is linear. Pushing the refreshed common increment back through the increasing inverse-transport sequence adds t v_ij to the original word, where v_ij has1 at i,j,2 at positions strictly between them, and0 elsewhere. In particular v_ij lies in V.

The characters χ_y(x)=exp(2πi y·x/3), y in F3^m modulo V^⊥, diagonalize the kernel. Here V^⊥ is spanned by a=(1,-1,1,-1,...). Averaging uniform t kills χ_y unless y·v_ij=0, so its eigenvalue is

    λ_y=1-B(y)/[m(m-1)],
    B(y)=#{i<j:y_i+y_j+2 sum_(i<k<j)y_k !=0}.

Define z_i=y_i+2 sum_(k<i)y_k. The transformation y↦z is triangular and invertible, and

    y·v_ij=z_j-z_i.

Adding a multiple of a to y adds that constant to all z_i, so trivial characters correspond exactly to constant z. For nonconstant z, let n_0,n_1,n_2 count its three values. Then

    B=n_0 n_1+n_0 n_2+n_1 n_2 >= m-1.

For example, taking a nonempty largest value class of size q with1<=q<=m-1 already supplies q(m-q)>=m-1 unequal pairs; other classes can only add pairs. Equality is attained by one exceptional value and m-1 equal values. Therefore the largest nontrivial eigenvalue is1-1/m and the gap is1/m. No other character has eigenvalue1, which proves irreducibility. At m=2 this is the direct half-hold/global-refresh gap1/2. □

## Finite checks, regressions and claim graph

No mathematical computation was launched by r2. R4 obtained coordinator permission and ran its bounded exact check. Its communicated exact d2,m10 values are |Ω|=19683, gap1/10; χ²(μ0||π)=40; E_K(f0,f0)=12; initial Rayleigh3/10; minimum nonzero spectral gap in actual F1 support8/45. These values must be read from r4's frozen raw artifact before coordinator promotion. Success in this one finite d2 case proves no d>=3 estimate.

The initial χ² value has a hand check. At d2,m10, the raw word is five iid doubled symbols. Conjugation preserves this law, and rotation averages two alternating cyclic pair matchings. Each matching has3^5=243 words; their intersection has3 constant words. Each nonintersection word has probability1/(2·243), each intersection word1/243. Thus sum μ0²=(243+3)/(2·243²), and |Ω|=3^9 gives ||f0||²₂=41 and χ²=40. This exact finite boundary is below no threshold: d2,m10 is the first admitted nontrivial case.

CP-1 remains an explicit rejected rule: its selected two-hit probability21/2000 exceeds(1/10)², while its selected posterior21/221 remains below1/10. Our finite spectral q_j law is written exactly before Jensen; the padding calculation writes the conditional law given P before averaging. Neither argument relies on the disallowed sequential marginal multiplication.

Dependencies and statuses:

| ID | Status | Dependencies | First remaining issue |
| --- | --- | --- | --- |
| R2-WARM | proved author lemma; review pending | frozen deterministic F1 completion, fresh iid padding, exact target counting | exact-version referee |
| R2-TERM | proved conditional implication; review pending | self-adjoint positive K, R2-WARM, explicit TE-F1 hypothesis | TE-F1 itself is unresolved |
| TE-F1 | unresolved | actual frozen initialization/kernel/time | terminal Rayleigh>=2/m² for d>=3 |
| R2-CUT-START | proved author lemma; review pending | actual F1 prefix/padding and independent conjugation | no later-time or spectral conclusion |
| R2/R4-GL2 | proved author boundary theorem; exact check reported | verified GL2/S3 coordinate model, Fourier calculation | exact-version review/check artifact |
| General GAP-F2 or actual-start security | unresolved here | no closed dependency chain supplied | r3 global obstruction and TE-F1 separate |

The stable deliverable is a sharper actual-start reduction plus three elementary quantitative facts, not an unconditional general mixing theorem. Full reports and failures remain immutable when later versions or reviews are added.
