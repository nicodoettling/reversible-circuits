# Exact-version adversarial referee report v1

2026-11-14. Reviewer: r1-connectivity. Reviewed artifact:

`experiments/20261114-f2-convergence/r3-obstructions/hyperplane-obstruction-proof-v1.md`

SHA256: `d3076913006bd28c9edf69582e952096cd57807a32c3268df780d75f65c06577`.

Inputs: frozen GL transvection model and exact K definition; full r3 proof v1; imported F2 proof/code/cross-review and original regression registry. This is a nonblind correlated same-model review, not external or statistically independent certification. No numerical mathematical job was launched for this review. All checks below are algebraic or exact hand calculations.

## Verdict

Retain the hyperplane-cut theorem in its stated scope. I independently reconstructed every load-bearing step and found no mathematical defect. The argument gives an exponential upper bound on the Poincare gap along m=4d. It therefore refutes every uniform inverse-polynomial worst-case gap in d,m for this exact kernel family, not only the previously proposed 1/(dm) bound. It does not prove reducibility, does not refute polynomial convergence of the actual F1 initialization, and does not establish general sampling hardness or failure of another kernel.

Coordinator acceptance must still incorporate the frozen blind/fresh review and the finite regression artifacts. This referee disposition is not a claim that all campaign certification gates are already closed.

## Reconstruction of the cut and counts

Fix a hyperplane U in V=F_2^d and n=2^(d-1)-1. The restricted alphabet has n choices of nonzero u and n nonzero covectors annihilating each u, hence L=n² distinct labels. The group preserving the quotient V/U pointwise consists exactly of block matrices [A v;0 1], with A invertible on U and arbitrary v in U; its order is 2^(d-1)|GL_(d-1)(2)|. It contains the restricted alphabet. Neither the count nor the symmetric-walk bound requires that this alphabet generate the entire group.

The cut consists of identity words entirely in this alphabet. It is nonempty for every positive even m by a repeated symbol. Simultaneous conjugation of an identity word is a bijection of the full fiber. All transvections are conjugate and have unique labels, so each position is uniform over full S. Every possible image vector has exactly the same number n of covectors. Consequently the cut mass is at most n/(2^d-1)<1/2, while remaining positive. No lower bound on this mass is claimed or needed for the Rayleigh quotient.

For independent restricted letters, equal image labels have probability 1/n. For covectors there is one nonzero covector vanishing on all U with multiplicity n, while each of the remaining 2n covectors has multiplicity k=2^(d-2)-1. Thus the equal-covector numerator is n²+2nk². Equal-image and equal-covector events overlap exactly on identical labels, whose pair count is n². The union probability is

  beta = [n³+2nk²]/n⁴ = 1/n+2k²/n³ <= 2/n.

The bound can exceed one at small d; this only weakens the conclusion. No false probability equality is used there.

## Transport and rank-two invariance

I reconstructed the entire segment map, rather than assuming selected sites behave like adjacent sites. For an input segment (a,c_1,...,c_r,b), descending right Hurwitz moves give (a,b,bc_1b,...,bc_rb). After refreshing to (a',b'), each ascending inverse Hurwitz step moves b' right and conjugates its next factor, giving

  (a', (b'b)c_1(bb'), ..., (b'b)c_r(bb'), b').

This agrees with g=b'b and g^-1=bb'. The cases r=0 and r=1 match directly; the same local step proves the displayed formula by induction for all r.

For a=(u,c), b=(v,e), their product difference is U_2 R_2 with U_2=[u v] and R_2 rows c+c(v)e,e. If both U_2 and R_2 have rank two, their composition has rank two because the first is injective and the second surjective. The row transformation from c,e to c+c(v)e,e is invertible. Therefore a rank-two endpoint has image exactly span(u,v), and every refreshed pair has both image vectors in this same plane. In particular it remains in U when the input pair does.

Both b and b' then act trivially on V/U, so g=b'b preserves U. Conjugating an interior transvection sends its image x to gx, which remains in U. Hence no rank-two pair selection exits the cut. Conversely, rank below two forces dependent image columns or dependent covector rows, which over F_2 means equal image labels or equal covector labels. This is a necessary exit condition, not an asserted equivalence or an exit-probability equality.

Every individual Hurwitz/inverse Hurwitz step also preserves the restricted alphabet and product. Thus deterministic transport is a bijection of the cut, not merely an injection into it. It preserves the conditional uniform law exactly. The original selected endpoints become the adjacent pair without being changed. This justifies using a restricted adjacent-pair bridge calculation separately for every selected i<j; no exchangeability of word positions is presumed.

## Bridge conditioning and even return moments

Let p_l be the endpoint law of independent uniform restricted letters in the finite group H_U. Symmetry holds because all generators are involutions: reversing a word gives the inverse endpoint, so p_l(h)=p_l(h^-1).

For any adjacent positions, cyclic rotation of an identity word is a bijection of the restricted identity fiber, and moves the pair to the first two positions. Thus its exact conditional probability is

  p_(m-2)((ab)^-1) / [L² p_m(I)].

For m-2 even, convolution and Cauchy-Schwarz bound each numerator by p_(m-2)(I). The inversion/translation map x -> x^-1 h is a bijection of H_U, so the second squared norm in the Cauchy-Schwarz calculation equals the first. This does not require the group to commute. At m=2, p_0 is the point mass at identity and the same inequality holds.

For a_j=p_(2j)(I), translation invariance identifies a_j with the normalized trace of the 2jth power of the symmetric walk matrix. Thus a_j is the average of nonnegative numbers lambda_l^(2j), is positive, and is at least 1/|H_U| from one constant eigenvector. Extra components or an eigenvalue -1 only improve this lower bound. Cauchy-Schwarz gives log convexity a_j²<=a_(j-1)a_(j+1). Therefore r_j=a_(j-1)/a_j is nonincreasing, and

  r_j^j <= product_(l=1)^j r_l = 1/a_j <= |H_U|.

Taking j=m/2 gives the claimed ratio bound |H_U|^(2/m). The proof multiplies deterministic numerical inequalities, not conditional probabilities through an adaptive transcript. It does not invoke the disallowed CP-1 local-independence product rule.

Combining the bridge formula, necessary exit event, uniform transport bijection and half laziness yields

  Phi(A_U) = Q(A_U,A_U^c)/pi(A_U)
           <= (beta/2) |H_U|^(2/m)
           <= |H_U|^(2/m)/n.

All normalization factors L², the factor 1/2 from laziness, and the uniform position average are present. This is an upper bound on exact stationary flow, not an observed exit-rate estimate.

## Rayleigh quotient and parameter substitution

For the indicator of A_U, exact reversibility gives E(1_A,1_A)=Q(A,A^c), and Var(1_A)=pi(A)(1-pi(A)). Therefore

  gap(K) <= Phi(A)/(1-pi(A)) <= 2|H_U|^(2/m)/n.

The denominator is positive without any irreducibility assumption. The Poincare gap is zero for a reducible full-uniform kernel, so that possible case is covered rather than assumed away.

At m=4d, |H_U|<2^(d(d-1)) gives a numerator factor below 2^((d-1)/2). The elementary denominator bound n>=2^(d-2) yields the stated conservative gap<2^(3-d/2). It holds on an infinite admitted subsequence (all even d>=4 are enough), with m=4d polynomial in d. For every positive polynomial p(d,m), p(d,4d) is polynomial in d, while 2^(3-d/2) decays exponentially. Consequently gap>=1/p(d,m) cannot hold uniformly on admitted d,m.

The concrete d=32,m=128 substitution is exact: 2^(3-16)=1/8192<1/4096=1/(dm), and m>=2d+6. No floating-point estimate or finite-spectrum inference is required.

## Boundary and adversarial hand checks

* d=2: n=1, k=0, restricted alphabet one symbol, beta=1. The beta<=2/n estimate is loose but valid. At m=2, the cut has mass 1/3. K leaves its unique doubled word with probability (1/2)(2/3)=1/3, giving Rayleigh quotient (1/3)/(2/3)=1/2, exactly the true half-refresh gap. The general upper bound is weak, so there is no contradiction.
* d=3: n=3,k=1,L=9, |H_U|=24. The exact iid exception fraction is (27+6)/81=11/27. At m=2, the full library has 21 symbols and the cut mass is 9/21=3/7; its exact exit probability is (1/2)(12/21)=2/7, giving again Rayleigh quotient 1/2. The theorem remains a valid loose upper bound.
* m=0 is correctly excluded from the cut theorem: the empty word lies in the cut with probability one and the indicator has zero variance.
* Odd m is correctly excluded from the even-moment proof, although d>=3 admits odd identity words. No extrapolation across this boundary is made.
* The selected endpoint pair is tested before refresh but after deterministic transport; the proof justifies this law exactly. Treating arbitrary endpoints as iid under the bridge would have been a defect, but the return-ratio correction avoids it.
* A tiny stationary cut is sufficient for a bad worst-case spectral gap. It does not imply the specified F1 initialization is likely to occupy that cut. The proof explicitly preserves this distinction.
* My C2 exposure lemma gives a finite path to a rank<=1 pair in every identity component. It does not conflict with exponentially rare stationary low-rank pairs, because path existence supplies no probability or flow lower bound.

## Optional implication, not needed for acceptance of r3 v1

The same stationary-flow estimate can yield a worst-case mixing obstruction without spectral theory. Under a stationary path, conditioning X_0 in A gives probability of any crossing during T steps at most T Q(A,A^c)/pi(A), by a union bound. Thus starting from pi(.|A), the probability to remain in A through time T is at least 1-T Phi(A). Since pi(A)<1/2, the TV distance at time T is at least 1/2-T Phi(A). A mixture lower bound implies some point start has at least that distance. This uses a correct conditional upper bound from stationarity and a union bound, not independent exit events. It again concerns adverse starts, not actual F1. The coordinator may leave this corollary unpromoted if no fresh audit is available.

No correction to the frozen proof is required by this review. Retain all earlier adverse data and scope limitations; no regression has been erased or upgraded by finite agreement.
