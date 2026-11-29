# Final nonblind referee report v1

**Verdicts:** reject F1 as a computationally secure F sampler in every nontrivial admitted polynomial length schedule; reject the iid finite-bank K1 mechanism under its stated repeated-call game; keep F2 as a concrete sampler candidate with proved exact pair refresh and uniform reversibility, while its convergence, proposed gap and security remain unresolved. Finite diagnostics do not promote F2 to a secure sampler.

The blind deliverable remains `blind-report-v1.md`, frozen at 2026-11-14T20:09:05.168856+00:00 before the coordinator explicitly released any candidate. Its report hash is `41c8db87da175c22b4605c9250a582d16424cf133e0b3974845fc12b1964ed24`; the blind freeze receipt hash is `649625ef3707ecfd6dd028ed34ceeffa2b888883110b2ab60eace433223d75b4`. No blind file was edited during nonblind work. This separate report preserves all negative, unfavorable and limiting findings. Other workers share a model family; agreement is repeated review, not independent statistical evidence.

## Exact reviewed versions

| Artifact | SHA256 |
|---|---|
|F1 candidate_v1.py|8d04486721dc632b751db673fb767dbd467139c0f919c41b060793043dab6ed3|
|F1 proof-v1.md|116d802b978f2da730cdbb84c33686d25999127b1f4d9ce0afc6f12a89c537d1|
|F2 candidate_v2.py|eb7659eca38610035c1edc59ac96b7cca00b185d540e3100f45b1ae29d9749f1|
|F2 proof-v2.md|aaa35c78c8c6db1217ccdf5711225b0810f622fa0c3a4593cf03d556fc2369e2|
|F2 author results-v2.json|e891dd88e0389fc669c01ec6b2c08e4bba2baa398b182806691c078989f9c789|
|K1 check_candidate_v1.py|50b86ecd5cfd635424fc27919efa5d014e2adaf9c226bff3015b876d4aa8a1c8|
|K1 proof-v1.md|a3579f7341082558deb1db7240e543aa4ae50508716803255762a04a9fb8850b|
|K1 clarification-v1.md|eab3b1895a3ac81cf024614fcf3c09be69d27bbfa8bf0b5e21466845643ff209|
|Coordinator return-ratio-lemma-v1.md|46cb8c8174fb9e4d26eb6defd7f8cf1bd5d3422caff5487f2d1e633878c98073|

The nonblind input manifest additionally binds all released proof/check/raw files read. No unreleased revision was inspected. All mathematical executions used an explicit coordinator reservation and the current bounded helper; there were no refusals, timeouts, output-limit events or unknown cleanup outcomes. No package installs, CLI sessions, descendants, commits, staging or edits outside this role occurred.

## Claim ledger and review actions

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
|F1 exact identity/length and rank-length completion|proved|d>=2; admitted m=0,2 or even m>=2d+6|F1 frozen code/proof|All GL2/GL3 matrices against independent column arithmetic; forced parity/fallback branches|retain functionality only|
|F1 uniform-law security at nontrivial admitted polynomial m|refuted|Fixed full transvection library; exact or strict F1|cyclic duplicate event and even-return ratio proof|nonabelian finite moment families; duplicate holds in forced fallbacks|reject F1 security|
|F1 rejection covers all admitted m>=2d+6, not merely m>=2d²|proved|m polynomially bounded in d|nonblind-return-ratio-review-v1.md|fresh proof reviewed by coordinator|retain as separate corollary; original version unchanged|
|K1 public library/classification and one-call exact target|proved|transverse b(a)=1, d>=3; uncapped exact randomness|K1 frozen proof and code|all 28 d3 public keys by independent endpoint DP|retain at same-pk K scope|
|K1 two-call TV=1/(2t)|proved; security refuted|iid fair bank families, uniform index, exact within-family refresh|conditional bank mixture|exact weighted/uniform index and q<=4 transcript checks|reject polynomial iid bank security|
|K general necessary calibration at every individual pk|overstrong interpretation refuted|averaged setup security game|rare-key counterexample|fresh exact review of clarification-v1|replace with averaged condition below|
|F2 exact pair fibers and implementation|proved|full GL transvection library, endpoint of two symbols|P2 frozen proof/code|fresh independent fibers through d5, including rank2 counts3/4/6|retain implementable primitive|
|F2 lazy full kernel reversible for U(d,m)|proved|uncapped exact per-step randomness|H2 conjugated heat-bath proof|transport on nonidentity products, author exact finite kernels|retain stationarity; no uniqueness inference|
|F2 strict output near exact output|proved bound|fresh fair bits, polynomial d,m, specified caps|union-bound coupling with conditional per-invocation bounds|forced index/rank1/rank2 exhaustion preserves identity|retain; strict kernel not exactly stationary|
|GAP-F2 irreducibility and gap>=1/(dm)|unresolved|admitted even m>=2d+6|isolated sufficient lemma in proof-v2|no counterexample found in requested bounded checks|do not promote|
|GAP-F2 implies stated T=d²m² total variation and q-call bound|conditional, proved implication|GAP-F2 adjacent; fresh independent calls|lazy reversible L2 contraction|rechecked exponents, output size and q union/telescope|retain explicitly conditional|
|F2 diagnostic agreement implies security/gap|unresolved implication, not claimed|none supplied|finite records only|unfavorable original rows and900-call replication retained|do not infer asymptotic security|

## F1: correctness audit and complete rejection regime

The row-matrix code was checked against independently written column arithmetic. For nonidentity g, its factorization fixes F=ker(g-I), chooses a moved v, and solves c(F)=0,c(v)=c(gv)=1. This is feasible because the induced map of g on V/F is invertible: both classes are nonzero and over F2 are equal or independent. With u=v+gv, the new transvection fixes F and adds v to the fixed space of tg. The rank-one update inequality makes the rank drop exactly one. Iterating gives t_l...t_1 g=I and therefore g=t_1...t_l, exactly the order returned by code. The parity-triple branch is absent at d2 and valid at d>=3. Padding leaves a doubled pair, and conjugation/rotation preserve its cyclic existence.

The even-return argument is valid without a mixing hypothesis. For symmetric convolution P, a_k=p_(2k)(I)=|G|^-1 sum_i lambda_i^(2k). These nonnegative moments are log-convex; their inverse ratios decrease, so (a_(k-1)/a_k)^k<=|G|. Deletion of a specified equal pair gives exact probability p_(m-2)(I)/(s p_m(I)). Cyclic rotation and a union bound give

    U(d,m)[some cyclic duplicate] <= min(1,m |G|^(2/m)/s).

This includes negative-eigenvalue periodicity and m2. It makes no odd-length claim. No marginal-event product bound is used.

A separate strengthening covers every nontrivial F1 admitted schedule. If m>=2d+6, then |GL_d|^(2/m)<2^d and s>=2^(2d-3), hence the target event probability is at most 8m2^(-d), negligible for polynomial m. F1 has the event with probability one, including strict fallback. The O(md) uniform test therefore rejects F1 throughout that regime. The exact expected-time laws at m0/m2 remain valid exceptions. Unsupported intermediate and odd lengths remain unsupported, not infeasible by declaration. Full proof and bounds are in `nonblind-return-ratio-review-v1.md`.

Fresh tests covered all 6 GL2 and 168 GL3 matrices, three seeds 1403/1417/1429 at dimensions 2/3/4/8, strict and exact modes, and deliberately forced symbol rejection, singular-GL rejection, rotation rejection and the odd-completion triple. All identity, length and duplicate assertions passed. The exact randomness model is expected polynomial; the strict capped model has negligible coupling error for polynomial m, with exact functionality preserved.

## K1: exact mixture audit and necessary scope correction

The public library has two disjoint wings because b(a)=1. Elementary row-addition commutators show that it generates the full GL group; it is neither an abelian restriction nor the fixed full-library F model. The rank-one product classification is complete: a product of two distinct transvections is another transvection exactly when the pair shares its image label or its covector. Thus all length-three identities lie in one wing, with h(h-1) ordered words each. The rank of image labels distinguishes the two families and survives the stated within-family refresh. Stabilizer transitivity gives the same exact refresh law as direct sampling.

Conditional on a full secret bank, online family bits are iid Bernoulli(P), P=K/t. Averaging the binomial bank yields one exact target output but same-family probability 1/2+1/(2t) for two calls, against 1/2 ideally. Within-family laws agree, so the exact word-level TV is 1/(2t), not merely a lower bound. The attack requires no ideal-sampling reduction primitive. For a fixed nonuniform index law p_j, the exact class-test advantage is(1/2)sum_j p_j², still at least1/(2t). The capped t3,L2 law(3/8,5/16,5/16) gives43/256. Balanced uniform banks have P=1/2 deterministically and give exact independent target outputs; this exception rules out any claim that all reusable K setups fail.

The following qualification was sent to the coordinator and is preserved verbatim:

> The general K-INVARIANT-CALIBRATION necessary condition is negligible E_pk Var(P|pk), assuming correct conditional class mean, rather than demanding negligible variance at every negligibly rare pk; the actual R2 theorem is uniform in pk so unaffected.

The corrected general statement requires one uniformly efficient class bit phi, exact E[P|pk]=alpha(pk), and fresh independent call tapes conditional on the full (pk,sk). Equality of two observed class bits then has excess 2 E_pk Var(P|pk). This is necessary for the averaged game, not sufficient for full security and not a worst-key condition. A bad key occurring with probability 2^(-d) may have variance 1/4 while the overall q-call TV is at most 2^(-d). The author's immutable clarification-v1.md supplies exactly this correction and was freshly confirmed at the hash above. Concrete K1 is unaffected because Var(P|pk)=1/(4t) for every key.

Fresh computation checked all 28 d3 public keys via endpoint DP, exact q<=4 transcripts for uniform and weighted index laws, the t2/4/6 balanced exception through q=6, and seeded correctness at d3/5/8. The strict-runtime construction in the proof preserves the family attack; the executable K1 file implements the uncapped expected-time law, so strict exact word uniformity is not an empirical claim here.

## F2: proof and resource audit

P2 is complete in all ranks. Rank0 gives doubled symbols. Rank1 gives two equal-sized disjoint hyperplane wings. At rank2, any factorization has its two image vectors spanning im(h-I) and its two covectors spanning row(h-I), because the two factors in the rank-two decomposition are respectively injective and surjective. Only three nonzero vectors occur in each two-dimensional space, so enumerating at most 9 first-label pairs is complete. Checking a*h for a second transvection creates each valid ordered pair once. The implementation extracts row/column bases correctly and samples uniformly within the resulting fiber. No group-sized or ideal-bridge table occurs in Sample.

The nonlocal step chooses an unordered pair uniformly by two ordered distinct position draws. Its transport moves the later selected gate left unchanged, conjugating intermediate gates, and inverse transport is the true inverse on every product fiber. Exact adjacent conditional resampling is symmetric and idempotent under the uniform word law. Conjugating it by a fiber permutation and mixing with the half-hold step proves H2. It establishes stationarity and reversibility, not irreducibility or uniqueness.

All stated bit costs are polynomial in d,m, including T=d²m² repetitions and output length. Uniform GL rejection in the F1 initialization has constant expected acceptance; rank-one rejection and finite rank-two selection also have bounded expected trials. For strict truncation, each rejection invocation has its bound conditional on every prior transcript; counting invocations and union-bounding is valid. No product of marginal selected-event probabilities or rare-conditioning shortcut is used. The exact mathematical kernel is uncapped; strict Sample can stop early and is only approximately coupled to it.

The conditional gap implication is correct. With gamma>=1/(dm), laziness and reversibility give TV<=0.5 sqrt(|Omega|)exp(-gamma T). Since |Omega|<=s^m<2^(2dm), T=d²m² yields 0.5 exp(-(1-ln2)dm). Independent q outputs cost at most q times this bound; strict outputs add q delta2. GAP-F2 itself remains unproved, including its irreducibility part. The argument supplies no reduction to LPN, sympLPN or another named hardness assumption, and does not pretend that the mathematical gap condition has been established.

Fresh independent checks compared 17 endpoint fibers through d5, including rank-two fiber sizes 3,4 and 6, using column arithmetic and brute first-factor lookup. Transport was checked on nonidentity products at fresh seeds 1403/1417/1429. Forced strict first-step index exhaustion, rank-one excluded-vector exhaustion and rank-two integer exhaustion all preserve the promised behavior. Author exact kernels have 27 states at GL2,m4, 84 at GL3,m3, and 1953 at GL3,m4, all connected/symmetric/normalized as finite facts. **All these exact-kernel lengths are below the frozen Sample's nontrivial admitted thresholds 10/12.** They validate the kernel but are not exact admitted-regime GAP-F2 checks. No finite counterexample to GAP-F2 was found; no large fibers were searched.

## Matched reference definitions

The exact target references use independent endpoint DP. Cyclic equalities include the seam; linear-window ranks average over the m-r+1 windows in each word. All-pair collisions count unordered pairs of equal literal labels, not just neighbors. Midpoint rank is rank(prefix product-I). Image/covector span ranks use all symbols of the word.

For any two specified positions, deterministic Hurwitz transport moves their symbols to adjacent positions without changing those two selected labels. It is a bijection on the bridge fiber. Thus the two-symbol marginal is the adjacent-pair completion law. In particular its equality probability is s C_(m-2)/C_m, so the all-pair collision mean is choose(m,2) times that probability, while the cyclic neighbor count is m times it. Common-u/c means sum the appropriate pair completion weights. Prefix/window rank distributions use C_r(g)C_(m-r)(g^-1)/C_m. To obtain full-word span ranks, the checker counts words with all image labels contained in each subspace, then subtracts exact counts from proper subspaces; covectors are checked separately. This uses 5/16 subspaces at d2/3, not literal long-word enumeration. The cyclic-event probability is computed by a finite endpoint/last-symbol DP with the first symbol fixed, using conjugation symmetry and a final seam constraint.

The author data retain three seeds 1401/1402/1403, 20 calls per seed at(d,m)=(2,10),(3,12). GL4,m14 has only 4 calls per seed and no matched target here; it is correctness evidence only. All exact fractions and all per-seed effects, including window/span/first-label records, remain in `f2_review_raw_v1.json`.

| Observable at GL3,m12 | Exact target mean | Seed1401 | Seed1402 | Seed1403 |
|---|---:|---:|---:|---:|
|Any cyclic duplicate|0.443219|0.75|0.40|0.40|
|Cyclic duplicate count|0.571893|0.90|0.60|0.50|
|All-pair label collisions|3.145412|4.05|3.30|3.25|
|Cyclic equal-u count|1.714750|2.25|1.85|2.35|
|Cyclic equal-c count|1.714750|2.00|1.55|1.25|
|Midpoint rank|2.137894|1.95|2.05|2.15|

The sampled ideal cyclic-event rows for these same original seeds are 0.30,0.55,0.20, which are not the exact target probabilities. The unfavorable candidate seed1401 row remains 15/20, an effect of approximately+0.306781. It was not dropped or replaced. At GL2,m10, the exact cyclic-event probability is 6461/6561 and all three candidate rows are 1; exact all-pair collisions have mean 15, while candidate means are 16.10,16.55,14.05. These finite discrepancies are descriptive, not p-value or security claims.

## Predeclared final replication, preserving the original discrepancy

At the coordinator's request, one final job used exactly the frozen DEFAULT F2 schedule at GL3,m12,T=1296. It made 300 calls at each new seed 2411,2417,2423, 900 total, with no steps override, tuning, new candidate or ideal-sample interleaving. Exactly the six observables in the table were predeclared; every individual observation is preserved. All 900 identities and lengths passed independent column evaluation. The raw plan, script, output and receipt are separate immutable artifacts.

| Observable | Exact target | Seed2411 | Seed2417 | Seed2423 | Pooled effect |
|---|---:|---:|---:|---:|---:|
|Any cyclic duplicate|0.443219|0.480000|0.406667|0.446667|+0.001226|
|Cyclic duplicate count|0.571893|0.606667|0.510000|0.586667|-0.004115|
|All-pair label collisions|3.145412|3.113333|3.183333|3.286667|+0.049032|
|Cyclic equal-u count|1.714750|1.676667|1.733333|1.750000|+0.005250|
|Cyclic equal-c count|1.714750|1.800000|1.710000|1.723333|+0.029694|
|Midpoint rank|2.137894|2.163333|2.130000|2.116667|-0.001227|

The large original cyclic-event excess was not reproduced in this replication at these parameters. The collision effect at seed 2423 remains positive, approximately+0.141254, and is retained in the raw per-seed effects. The result closes this requested finite replication; it proves neither negligible distance nor a spectral gap or security. Finite apparent forgetting of F1's visible duplicate does not discharge the required asymptotic forgetting argument.

## Computation receipts, probability regression and terminal scope

Four reserved jobs ran once each. All used Python 3.12.3 and standard library only, with exact command/commit/hash metadata and atomic complete outputs:

| Reservation | Script runtime | Cap | Evidence |
|---|---:|---|---|
|R3-BLIND-REF-01|0.169s|60s/1GiB|blind_reference_raw_v1.json plus receipt|
|R3-NONBLIND-CHECK-01|0.239s|60s/1GiB|nonblind_checks_raw_v1.json plus receipt|
|R3-F2-REVIEW-01|0.174s|60s/1GiB|f2_review_raw_v1.json plus receipt|
|R3-F2-REPLICATION-01|11.426s|120s/1GiB|f2_replication_raw_v1.json plus receipt|

The nonblind job explicitly reconstituted CP1's posterior: Pr[vk=1]=10/11, A_b=21/2000, C_b=1/20,D=879/1000. It reproduced 21/2000>1/100 and 21/221<1/10, retaining the old marginal-product claim as refuted. No accepted argument above relies on that invalid inference. The K proof conditions on the full shared bank before multiplying independent call probabilities; F1 uses deterministic moment log-convexity; F2 uses conditional per-invocation rejection bounds and a union bound.

The first unproved F2 obligation remains exactly its irreducibility/gap or an alternative rigorous bound on forgetting the actual F1 initialization by the frozen time. There is no mathematical basis here to promote it to a proven computational sampler. The finite K1 counterexample also does not rule out balanced setups, fresh family choice, longer-word constructions, or arbitrary generated libraries. The fixed F and conditional K games remain separate throughout.

Final action: retain the elementary reference proofs, exact tiny counts, F1 rejection and K1 repeated-call obstruction with their qualifications; retain F2 as an explicit implementable but unresolved candidate; preserve every negative finding and the original unfavorable diagnostic alongside the fresh replication. No further mathematical job is requested by this role.
