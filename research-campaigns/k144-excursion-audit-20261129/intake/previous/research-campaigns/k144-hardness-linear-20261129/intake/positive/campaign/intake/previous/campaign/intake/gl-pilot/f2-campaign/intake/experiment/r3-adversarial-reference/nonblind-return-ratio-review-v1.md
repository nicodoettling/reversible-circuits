# Fresh referee review: return ratios and the complete F1 admitted regime

Reviewed exact coordinator source `coordinator/return-ratio-lemma-v1.md`, SHA256 `46cb8c8174fb9e4d26eb6defd7f8cf1bd5d3422caff5487f2d1e633878c98073`, and F1 proof-v1.md, SHA256 `116d802b978f2da730cdbb84c33686d25999127b1f4d9ce0afc6f12a89c537d1`. This is nonblind review. Status: the scoped mathematical lemma is proved by the argument below; fresh finite checks are separately recorded and do not provide the universal proof.

Let S be a finite nonempty set of distinct involutions generating a finite group G; M=|S|. Let p_j(g) be the endpoint law of j independent uniform S symbols. The target at even m=2k>=2 is uniform on ordered length-m identity words. No Markov-chain bridge dynamics or asymptotic mixing assumption is involved. Let A be the event that some cyclically adjacent symbols are equal.

The symmetric right-convolution matrix P on G has real eigenvalues lambda_i in[-1,1], including1. Its diagonal entries in P^(2j) all equal p_(2j)(I), so

    a_j := p_(2j)(I) = (1/|G|) sum_i (lambda_i^2)^j.

Here a_0=1 and all a_j>=1/|G|. Cauchy-Schwarz for nonnegative moments gives a_j^2<=a_(j-1)a_(j+1), hence r_j=a_(j-1)/a_j is nonincreasing. Therefore

    r_k^k <= product_(j=1)^k r_j = 1/a_k <= |G|,

and p_(m-2)(I)/p_m(I)<=|G|^(2/m). Negative eigenvalues present no problem because only even powers occur. The proof covers periodic walks. It makes no assertion for odd m.

Deleting a specified adjacent equal pair gives a bijection between those bridge words and S times the length-(m-2) bridge fiber. Thus its exact target probability is p_(m-2)(I)/(M p_m(I)). Cyclic rotation is a bijection on identity words, so the seam has the same probability. A union bound, without any independence assertion, gives

    Pr_U[A] <= min(1, m |G|^(2/m)/M).

At m2 the two cyclic tests coincide but the union bound remains correct; indeed A has probability1. At m0 A is absent and must be handled separately. The spectral product is a telescope of deterministic moment ratios, not a multiplication of marginal rare-event probabilities; CP1's invalid inference is not used.

For full transvections in GL_d(F_2), d>=2,

    M=(2^d-1)(2^(d-1)-1),    |G|<2^(d^2).

The coordinator's m>=d² specialization gives Pr_U[A]<4m/M. The author's m>=2d² specialization gives Pr_U[A]<2m/M. Both are valid. A stronger useful corollary applies to the *entire* nontrivial admitted F1 regime: for even m>=2d+6, in particular m>=2d,

    |G|^(2/m) < 2^(2d²/m) <= 2^d,
    Pr_U[A] < m 2^d/M <= 8m 2^(-d).

The last inequality uses 2^d-1>=2^(d-1) and 2^(d-1)-1>=2^(d-2), valid for d>=2. Hence for every polynomially bounded schedule m(d)>=2d+6, the null-event probability is negligible in d. F1 always has A, including every strict fallback. The uniform scan comparing cyclic neighboring labels takes O(md) bit time and distinguishes with advantage at least1-min(1,m 2^d/M), tending to1 in that full regime. One sample suffices in every q-call game. This conclusion is about the exact F1 recipe; a different transformation may erase A.

F1's m0 and m2 expected-time versions are exact controls and are excluded from this rejection. Unsupported intermediate/odd lengths are not silently called infeasible. Exact randomness is expected polynomial; strict truncation preserves correctness and A but changes the marginal law by the author's bounded coupling error. The security failure does not require the coupling estimate because A holds pointwise for the fallback as well.

Dependencies are finite-dimensional symmetric spectral decomposition, Cauchy-Schwarz, elementary counting, the union bound, and the proved transvection cardinality. There is no imported literature theorem, no unavailable ideal-sampling reduction primitive, and no claim that finite spectral evidence proves fast mixing. The first new obligation for a repaired F1 is a fully specified transformation with a fresh argument for its actual output law; proving this corollary does not certify any revision.
