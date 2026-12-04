# Full-description identity-bridge assumption: independent audit

Date: 2026-12-04. Role: bridge assumption. Verdict: **reject unspecified or short update schedules; unrestricted polynomial schedules remain unresolved.**

This is an analytical report. No sampler implementation was changed and no computational experiment was run.

## Model and target

Let n >= 4 and let S be the set of all distinct NOT, CNOT, and Toffoli gates on n wires, with the two Toffoli controls unordered. Every generator is an involution. Its size is

    d = n + n(n-1) + n(n-1)(n-2)/2.

Write G for the generated permutation group and p_k(g) for the endpoint law of k independent uniform gates. Products act rightmost first. Let m = 2L be even and let U_m be the uniform law on literal length-m gate words with product identity. The proposed generator draws C uniformly from S^L, starts at CC^{-1}, and runs T steps of P. The kernel P is half-lazy; an active update chooses a feasible r uniformly from {2,3,4,5}, chooses a nonwrapping length-r window uniformly, and replaces it uniformly among all length-r words with the same product.

The attacker receives the entire gate list. This report concerns indistinguishability of its law from U_m. It does not claim that a distinguisher reconstructs a generating history.

## 1. Exact mismatch between seed and uniform bridge

**Proved.** For the product g at the middle cut, the seed has law

    Pr_seed(g) = p_L(g),

while U_m has law

    Pr_U(g) = p_L(g) p_L(g^{-1}) / p_{2L}(id)
            = p_L(g)^2 / p_{2L}(id).

The second equality uses symmetry of the generator walk. Thus the global bridge weights endpoints by the square of their representation counts. The seed weights them by their representation counts only.

If each half is independently resampled exactly conditional on the seeded midpoint endpoint, the resulting ideal split distribution Q satisfies, for every identity word with middle endpoint g in its support,

    Q(word) / U_m(word) = p_{2L}(id) / p_L(g).

That ideal split distribution retains an unconditional iid marginal for its first half. Whole-word heat-bath updates crossing the middle cut need not retain the same midpoint law. Therefore Q is not the actual output P^T(CC^{-1}).

This distinction is essential in applying Zhandry's paper. Its principal attack distinguishes ideal split-conditional laws, not arbitrary outputs of a local rewriting algorithm. The paper explicitly leaves direct attacks on actual obfuscator outputs open. Its Section 1.2 cancellation attack is especially close to this equal-length, unweighted-midpoint idealization, but still does not remove the need to analyze actual seam-crossing updates.

**First-gate baseline caution.** Under U_m the exact first-gate probability is

    Pr_U(g_1=g) = p_{m-1}(g^{-1}) / (d p_m(id)).

NCT generators are not a single conjugacy class: NOT, CNOT, and Toffoli have different support sizes as permutations of bit strings. Their return counts need not agree. Thus it would be incorrect to assume the global identity bridge has a first gate uniform over all NCT gates. The paper's independence-from-a-random-wire-subset baseline is a different statement and does not require that false uniformity premise.

## 2. Constant-advantage attack on the actual generator for short T

**Proved; elementary, no literature dependence.** For m >= 6, test whether the first and last gates of the published word are equal.

The seed always passes. For a given r, exactly two windows touch an endpoint. Including laziness and the uniform choice among four block lengths, the probability of choosing such a window in one step is

    a_m = (1/4) sum_{r=2}^5 1/(m-r+1) <= 1/(m-4).

Consequently, regardless of what replacements do once an endpoint is touched,

    Pr_generator(pass) >= (1-a_m)^T >= 1-T/(m-4).

For U_m, fixing equal endpoint gates leaves an arbitrary identity word in the middle, so

    q_m := Pr_U(pass) = p_{m-2}(id) / (d p_m(id)).

The same expression is the U_m probability that the first two gates cancel. Let P_gate be the symmetric transition matrix of the endpoint walk. Its real eigenvalues give

    p_{2j}(id) = |G|^{-1} sum_i lambda_i^{2j}.

These are moments of nonnegative numbers lambda_i^2, so the ratios p_{2j}/p_{2j-2} are nondecreasing. Also p_2(id)=1/d. There are at least 2d^2-d distinct four-gate return words: aabb and abba, whose intersection consists of the d words aaaa. Hence

    p_4(id) >= (2d^2-d)/d^4,
    q_m <= p_2(id)/(d p_4(id)) <= d/(2d-1),  m >= 4.

Therefore, for T <= (m-4)/4 and m >= 6, the advantage is at least

    3/4 - d/(2d-1).

For n >= 4, d >= 28, so this is at least 3/4-28/55 > 0.2409. The test only reads two gate descriptions. This directly refutes schedules in that range and does not rely on being able to evaluate the exponentially large underlying permutation.

The coordinator proposed this attack; I independently checked the endpoint-touch probability, return-word count, log-convexity step, and resulting constants.

## 3. A stronger, conditional quadratic-update obstruction

**Conditional on the imported spectral theorem stated below; not needed for Section 2.** There is a stronger route for sufficiently large m, based on testing whether the first two gates cancel.

First consider the cut chain which rejects all updates crossing the middle cut, with the same schedules and randomness otherwise. Its first half starts iid uniform. Every update contained in that half preserves the iid uniform word law, because equal-length same-product resampling is reversible for that law as well as for each fiber. Thus its first-two cancellation probability is always exactly 1/d.

Couple the actual chain with the cut chain using the same updates. Initial discrepancies can arise only near the middle cut. A discrepancy can spread toward the left boundary only when a local update crosses the current left edge of the disagreement region. Such an update moves this edge at most four positions. Its conditional probability is at most 2/(m-4). Starting with a conservative disagreement interval beginning at position L-3, reaching position 2 requires at least

    k = ceil((L-5)/4)

such advances. For m >= 40, k >= m/16. If T <= (m-4)m/128, the number of advances is stochastically dominated by a binomial variable with mean at most m/64. A binomial upper-tail estimate gives probability at most

    (e/4)^{m/16}

of influencing either of the first two positions. Hence the actual output's cancellation probability differs from 1/d by at most this exponentially small quantity.

To compare this with U_m, suppose the endpoint walk has absolute spectral gap delta, meaning all nontrivial eigenvalues have absolute value at most 1-delta. Put H=|G| and theta=(1-delta)^2. For even m >= 4,

    p_{m-2}(id) >= H^{-1} + (p_m(id)-H^{-1})/theta.

Thus

    q_m - 1/d >= (theta^{-1}-1)/d * (1-1/(H p_m(id))).

For polynomial m, the elementary lower bound p_m(id) >= d^{-m/2}, together with G=A_{2^n}, makes H p_m(id) enormous. An inverse-polynomial absolute gap therefore gives an inverse-polynomial distinguishing advantage whenever m is sufficiently larger than log n.

### Spectral dependency and proposed translation

Zhandry's Theorem 7 quotes Chen--Haah--Haferkamp--Liu--Metger--Tan (2024), Theorem 1.1: uniformly random three-bit permutations placed uniformly on wires have regular-representation absolute gap Omega(n^{-3}). The original CHH theorem was not independently inspected in this role. Treat the following translation as conditional on that quoted theorem and on exact NCT universality on four wires.

The upper end of the NCT spectrum can be compared to that walk. Each three-bit permutation, extended by identity to a fourth wire, has an NCT implementation of bounded length, uniformly over the finite set of such permutations. A standard telescoping/Cauchy--Schwarz Dirichlet-form comparison transfers the gap. Averaging over four-wire placements makes each individual gate uniform within its gate type; comparing such a type to the uniform distinct-gate distribution loses at most d/n=O(n^2). This gives lambda_max on nonconstant vectors at most 1-Omega(n^{-5}).

The lower end of the spectrum is controlled without adding an identity gate. For distinct a,b, the odd-length relation

    X_a CNOT_{a,b} X_a CNOT_{a,b} X_b = id

is exact. Applying telescoping to the signed operators -L_g along this five-gate relation, then averaging over a,b, bounds the anti-Dirichlet form away from zero. Explicitly,

    4 ||v||^2 <= 25(d/n) E_g ||v+L_g v||^2.

For an eigenvector with eigenvalue lambda, the right side is 50(d/n)(1+lambda)||v||^2, giving 1+lambda >= 2n/(25d)=Omega(n^{-2}). Together the two comparisons give delta=Omega(n^{-5}), and then q_m-1/d=Omega(n^{-8}).

Even if this additional input is fully certified, the resulting attack only rules out T <= c m^2. It does not rule out every polynomial update budget.

## 4. Boundary checks and limits

- Odd m: the proposed seed CC^{-1} is undefined as stated. NCT itself has odd identity relations, so one must not import transposition-word parity restrictions.
- m=0: both descriptions are the empty word; there is no nontrivial hiding claim.
- m=2: the seed is already exactly uniform on the d identity words gg. Description indistinguishability is statistical and provides no history hardness.
- m=4: the stated kernel includes a whole-word update with positive probability, so it converges geometrically to U_4. Our elementary bound on q_m still holds, but the endpoint-window formula in Section 2 was deliberately restricted to m >= 6.
- n<4: group generation and parity need separate handling; no A_{2^n} claim is made here.
- All comparison samplers are same-product and uniform stationary. This alone does not establish irreducibility or mixing over the full fixed-length fiber.
- Spectral information for the endpoint walk is not a bridge-chain gap theorem.
- The general arbitrary-polynomial-T bridge indistinguishability conjecture remains unresolved. Failure to transfer the split-circuit attack directly is not evidence that the actual generator is secure.

## Claim ledger

| Claim | Status | Assumptions | Evidence / independent check | Action |
|---|---|---|---|---|
| Seed midpoint is p_L; bridge midpoint is proportional to p_L squared | proved | iid symmetric gate alphabet | Direct counting above | Retain |
| Ideal split law equals actual whole-word heat-bath output | refuted as an identification | Whole-word updates can cross cut | Explicit midpoint-preservation distinction | Do not use |
| Constant endpoint-equality attack for T <= (m-4)/4 | proved | Exact kernel stated above; n>=4,m>=6 | Independently checked coordinator's derivation | Promote as short-time rejection |
| Quadratic-update cancellation attack | conditional | Quoted CHH regular-representation gap and NCT comparison | Detailed spectral and finite-propagation reduction above | Optional follow-up certification |
| Any polynomial number of updates suffices | refuted if interpreted universally | Includes short schedules | Constant-advantage attack | Reject universal formulation |
| Some sufficiently large polynomial update schedule gives computational indistinguishability | unresolved | Needs explicit m(n),T(n), kernel | No general attack or proof obtained | Do not present as validated assumption |

Source inspected: `/tmp/zhandry-2026-3120.txt`, Mark Zhandry, *Distinguishing Split Random Reversible Circuits*, particularly the abstract, Sections 1.1--1.2, Lemma 6, Theorem 7, and Theorem 10. The coordinator is responsible for preserving the public source link in the synthesis.
