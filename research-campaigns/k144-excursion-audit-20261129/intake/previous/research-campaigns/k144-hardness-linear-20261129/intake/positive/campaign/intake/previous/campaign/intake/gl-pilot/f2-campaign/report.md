# F2 convergence follow-up: reviewed obstruction and remaining actual-start gap

**The universal GAP-F2 claim is refuted for the exact frozen kernel.** Its global spectral gap is exponentially small along m=4d. The actual F1-initialized sampler's convergence at T=d²m² remains unresolved, as does general irreducibility for d>=3. This is a completed bounded research deliverable for review, not resolution of the actual-start sampling objective.

## Exact result and scope

The group is GL_d(F_2), d>=2, acting on2^d vectors. The library contains every uniquely labeled transvection I+uc, u,c nonzero and c(u)=0. Products act rightmost first. The target pi is counting-uniform on ordered length-m identity words. We retain the exact uncapped kernel: half hold; otherwise uniform i<j, descending right-Hurwitz transport of j to i+1, exact complete same-product pair refresh, then increasing inverse transport. There is no wrap. Sample admits m0,2 or even m>=2d+6, with unchanged T=d²m².

For any fixed hyperplane U, let A_U contain the identity words whose every image label lies in U, and let H_U={g:(g-I)V subset U}. The [full obstruction proof](../../experiments/20261114-f2-convergence/r3-obstructions/hyperplane-obstruction-proof-v1.md) establishes, for even m>=2,

    0 < pi(A_U) < 1/2,
    Phi(A_U) = Q(A_U,A_U^c)/pi(A_U)
             <= |H_U|^(2/m)/(2^(d-1)-1),
    gap(K) <= 2 |H_U|^(2/m)/(2^(d-1)-1),
    |H_U| = 2^(d-1)|GL_(d-1)(F_2)| < 2^(d(d-1)).

Consequently at m=4d,

    gap(K) < 2^(3-d/2).

At the admitted parameters **d=32,m=128**, this gives gap<1/8192, contradicting GAP-F2's lower bound1/(dm)=1/4096. The infinite admitted subsequence m4d rules out every uniform inverse-polynomial global gap in d,m for this kernel. This is a symbolic theorem with an explicit witness, not a numerical spectral extrapolation.

The [worst-start addendum](../../experiments/20261114-f2-convergence/r3-obstructions/worst-start-addendum-v1.md) proves

    TV(pi(.|A_U) K^t,pi) > 1/2 - t Phi(A_U).

Thus some deterministic starting word is at least this far away. At **d=128,m=512**, the frozen T=d²m²=2^32 has TPhi<2^-30, so some start remains at TV>499/1000. The proof does not efficiently identify this word and does not equate this starting law with F1.

These results apply to the declared GL kernel and polynomial dependence in d,m. They do not refute a different sampler, polynomial complexity in the exponentially larger domain size2^d, the historical S_N local chain, or computational security of the actual F1-initialized output. Strict capped sampling retains its separate prior coupling-error statement; its kernel is not being claimed exactly stationary.

## Why the obstruction works

A rank-two selected pair fixes its image plane under every same-product replacement. If all gate images lie in U, the refreshed endpoints remain in U, and inverse transport conjugates interior gates by a matrix preserving U. Escape therefore requires selected gates to share an image label or a covector label.

Under the exact restricted bridge law, the probability of such a pair is bounded by its iid probability times an even-return moment ratio. The iid exceptional probability is at most2/(2^(d-1)-1); log-convexity of finite symmetric-walk return moments bounds the conditioning cost by|H_U|^(2/m). At m4d the resulting flow is exponentially small. The cut can be rare under pi: its mass cancels from the indicator Rayleigh quotient. No assumption of independent bridge letters or independent exit events is used.

Two full fresh referees reconstructed this argument, including the conditional bridge law and reverse-transport action: [r1 review](../../experiments/20261114-f2-convergence/r1-connectivity/hyperplane-referee-v1.md), [r5 review](../../experiments/20261114-f2-convergence/r5-blind/referee-report-v1.md). The [coordinator review](../../experiments/20261114-f2-convergence/coordinator/review-v1.md) records a separate reconstruction and distinct exact checks. All agents use the same model, so these reviews are correlated and are not external certification.

## Positive results and the sharper remaining obligation

**Dimension two is fully resolved:** for every even m>=2, the exact kernel is irreducible and has gap1/m. The [frozen blind proof](../../experiments/20261114-f2-convergence/r5-blind/blind-report-v1.md) uses ternary reflection coordinates and a complete Fourier diagonalization. R4's [fresh review](../../experiments/20261114-f2-convergence/r4-finite/referee-r5-r1-v1.md) checked the all-length proof, including m2. This positive boundary is retained alongside the growing-d obstruction.

For the actual initialization, let f0=dmu_F1/dpi and g0=f0-1. The [full quantitative proof v2](../../experiments/20261114-f2-convergence/r2-quantitative/proof-v2.md) proves

    ||g0||²_(L2(pi)) < 2^(4d²),

uniformly over admitted nontrivial lengths. Let P_slow be the spectral projection of K onto the CLOSED interval[1-2/m²,1], including all additional centered eigenvalue-one modes if the chain is reducible, and set S_F1=||P_slow g0||². Then at frozen T,

    TV(mu_F1 K^T,pi)
      <= (1/2) sqrt(S_F1 + exp[-(4-4ln2)d²]).

The **first unproved step** is an adequately small bound on S_F1 for d>=3. For example ST-F1, the explicit sufficient target S_F1<=exp(-2d), would imply

    TV <= (1/2)exp(-d) + (1/2)exp[-(2-2ln2)d²].

ST-F1 is neither proved nor assumed true. Any negligible bound on sqrt(S_F1) would suffice instead. This is a reduction for the actual frozen start, with no global-gap or irreducibility premise. Its full exact version passed [r3 review](../../experiments/20261114-f2-convergence/r3-obstructions/r2-cross-review-v2.md) and [r5 review](../../experiments/20261114-f2-convergence/r5-blind/actual-start-referee-report-v1.md).

At m4d, F1's initial probability of deficient image span is less than2^(4-d-floor(d/2)). Thus these hyperplane traps are initially rare under F1. This does not establish small spectral overlap: the squared normalized indicator coefficient is (mu_F1(A)-pi(A))²/[pi(A)(1-pi(A))], and an indicator is not automatically an eigenvector. The required normalization and spectral control remain absent. The earlier terminal-Rayleigh condition is preserved as an alternative sufficient condition; a checked three-state example explains why it can be unnecessarily demanding after fast modes decay.

**Qualitative connectivity remains separate.** The [constructive proof](../../experiments/20261114-f2-convergence/r1-connectivity/connectivity-proof-v1.md) shows that K has the same communicating classes as adjacent complete pair refresh, and every nonempty identity word can reach a rank<=1 adjacent pair within m² moves. Rank one is not a removable square. The first remaining sufficient lemma is fixed-length square extraction for all even identity words, with shorter residual fibers handled for induction. Short paths give no gap or congestion bound.

An optional [triple supplement](../../experiments/20261114-f2-convergence/r1-connectivity/triple-connectivity-proof-v1.md) gives identity-triple diameter<=7 for d>=3 and a<=19-move reduction of two contiguous identity triples to squares. Its claim was sent before the freeze; its atomic file completed four seconds later at21:00:40. The [fresh referee](../../experiments/20261114-f2-convergence/r4-finite/referee-triples-v1.md) records that timing and confirms only this local scope. Arbitrary paired-fusion localization is still unproved. This late-written supplement is not needed for the principal obstruction or spectral reduction.

## Exact checks and preserved failures

All mathematical computations were deterministic, standard-library Python3.12.3, with seeds inapplicable. They used three serialized coordinator reservations under the current v0.4.4 bounded helper and sealed attempt000001 run, after the inert10s/0.25GiB smoke passed. Exact commands, code hashes, execution commits and exit0 receipts are in[jobs.json](jobs.json) and evidence/. No mathematical job is running.

| Check | Exact result | Limitation |
| --- | --- | --- |
| Restricted d3/d4 pair fibers | Exceptional fractions11/27 and67/343; all168/7560 rank-two refresh options stay in U | Finite algebra regression |
| Admitted d3,m12 restricted/full DP |24/168 endpoint states; exact cut mass, exit flow and return-ratio checks pass | Does not numerically refute GAP-F2 at d3 |
| Admitted d2,m10 Fourier spectrum |19683 characters; gap1/10; F1 chi-square40 | Supports the separate all-even d2 proof |
| d32,m128 arithmetic | Squared-integer contradiction to1/(dm) passes | Evaluates theorem bound; no GL32 kernel enumeration |
| Independent coordinator column arithmetic |2058 d3 identity words at m2/3/4 pass rank<=1 extraction;168 restricted rank-two options stay in U | These short lengths test lemmas, not GAP-F2 |
| Exact spectral regressions |20 terminal-Jensen checks; false one-step squaring rejected; small-slow-mode fixture passes | Auxiliary three-state models, not GL convergence |
| CP1 and worst-start constants |21/2000>1/100,21/221<1/10; correct d128 schedule2^32 verified | Retains conditioning and arithmetic safeguards |

The raw outputs are[r4 raw](../../experiments/20261114-f2-convergence/r4-finite/raw-v1.json),[coordinator constants](../../experiments/20261114-f2-convergence/coordinator/exact-bounds-v1.json), and[independent referee checks](../../experiments/20261114-f2-convergence/coordinator/referee-checks-v1.json). The[new regression registry](regression-registry-v1.md) preserves every earlier counterexample via immutable intake links. The original adverse seed, its later replication, F1 duplicate attack, K1 iid-bank rejection, balanced K exception and strict-fallback qualifications are all retained.

The blind report and complete input hashes froze20:52:48 UTC before any candidate-proof exposure. Later nonblind inputs and reports are separate immutable artifacts. Source/referee bindings are in[evidence/review-bindings-final-v1.json](evidence/review-bindings-final-v1.json). A snapshot commit preserves these versions; it does not certify mathematics.

## Handoff

Decision for this GL pilot: **retire the universal polynomial-gap route for the exact kernel; retain actual-start analysis as unresolved.** The most useful next mathematical operation is to bound or falsify the actual initial slow-spectrum estimate with stationary normalization included. A separate connectivity effort should address fixed-length square extraction or fusion localization; general group generation and variable-length reduction do not fill that gap. No further experiment or successor session is started by this deliverable.

The bounded deliverable consists of the reviewed obstruction, checked explicit parameter witnesses, positive d2 theorem and sharper conditional actual-start reduction. It is ready for human review. It is not a proof of F2 security, failure of F1-initialized F2, or completion of the broader sampler objective. The final recovery state and exact next operations are in[RECOVERY.md](RECOVERY.md), the claim graph in[claims.json](claims.json), and every changed path in[FILES.md](FILES.md).
