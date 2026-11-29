# Hyperplane bottleneck for the exact F2 kernel, proof v1

Author: r3-obstructions, 2026-11-14. Status: proved by the argument below, pending adversarial review and coordinator acceptance. No mathematical computation is used in the proof. This exact version is immutable.

## Frozen statement

Let V=F_2^d, d>=2, and let S be the full set of uniquely labeled transvections t_(u,c)=I+uc, with u,c nonzero and c(u)=0. Products act rightmost first. For even m>=2 let Omega be the ordered length-m S-word fiber of product I and let pi be counting-uniform on Omega.

The exact uncapped kernel K holds with probability 1/2. Otherwise it chooses i<j uniformly, applies H(a,b)=(b,bab) at j-1 down through i+1, uniformly refreshes the pair at i,i+1 among all same-product ordered S-pairs, then applies inverse Hurwitz moves at i+1 up through j-1. There is no wraparound. Define the Poincare gap as inf E_K(f,f)/Var_pi(f); it is zero if the chain is reducible. This definition avoids presupposing irreducibility.

Fix any hyperplane U in V, put n=2^(d-1)-1, and define

    A_U = {w in Omega : every image label u_i belongs to U},
    H_U = {g in GL(V) : (g-I)V is contained in U}.

Then

    0 < pi(A_U) <= (2^(d-1)-1)/(2^d-1) < 1/2,
    Q_K(A_U,A_U^c)/pi(A_U) <= |H_U|^(2/m)/n,
    gap(K) <= 2 |H_U|^(2/m)/n,

where |H_U|=2^(d-1)|GL_(d-1)(F_2)|<2^(d(d-1)). In particular, along even d and m=4d,

    gap(K) < 2^(3-d/2).

At d=32,m=128 this gives gap(K)<1/8192<1/(dm)=1/4096. The parameters are admitted by frozen F2 Sample, since 128>=2*32+6. Thus GAP-F2, the universal sufficient claim gap>=1/(dm), is false. The upper bound is exponentially small along m=4d, so no inverse-polynomial worst-case gap in d,m holds for this kernel family.

This theorem concerns K under its full uniform stationary law. It does not assert that F1's actual random starting law has substantial mass in A_U, or that F1 is unforgotten at T=d^2m^2. Neither the actual-start conclusion nor general sampler impossibility follows.

## 1. The restricted alphabet and finite group

Let S_U={I+uc in S:u in U}. Every nonzero u in U has 2^(d-1)-1 nonzero annihilating covectors, giving |S_U|=n^2. Every S_U element lies in H_U. Choose a basis with U the span of the first d-1 vectors. Exactly the matrices

    [ A  v ]
    [ 0  1 ]

belong to H_U, with A in GL_(d-1)(F_2), v in F_2^(d-1). This proves both that H_U is a group and its displayed order. The strict bound |GL_r(F_2)|<2^(r^2) gives |H_U|<2^(d(d-1)). No claim that S_U generates all H_U is needed.

Let p_l(g) be the endpoint probability of l independent uniform S_U letters, interpreted as a symmetric random walk on the finite group H_U. Every letter is an involution. The conditional law pi(.|A_U) is exactly the uniform S_U bridge of length m. It is defined because even m permits a repeated single symbol, so A_U is nonempty.

## 2. Exact transport and rank-two closure

Write an input word segment as (a,c_1,...,c_r,b). The descending H transport makes it

    (a,b,b c_1 b,...,b c_r b).

If the adjacent refresh selects (a',b') with a'b'=ab, the inverse transport makes the final segment

    (a',g c_1 g^(-1),...,g c_r g^(-1),b'),  g=b'b.

This follows by one inverse-Hurwitz step at a time; it also covers r=0. Involutivity gives g^(-1)=bb'.

For a=I+uc,b=I+ve one has

    ab-I = [u v] [c+c(v)e ; e].

If rank(ab-I)=2, the first matrix has rank 2 and the second rank 2. Consequently im(ab-I)=span(u,v). Applying the same argument to every refreshed factorization a'b'=ab shows that both new image vectors belong to span(u,v). Thus, if the original endpoints have images in U, so do a' and b'. Then b,b' belong to H_U, so g belongs to H_U and preserves U. Conjugation transforms an image vector x into gx; therefore every conjugated interior factor still has image in U. Hence every rank-two selected pair keeps A_U invariant.

If rank(ab-I)<2, at least one of [u v] and [c;e] has rank <2, since the row change (c,e)->(c+c(v)e,e) is invertible and a rank-2 first map is injective while a rank-2 second map is surjective. Over F_2, with all vectors nonzero, this means u=v or c=e. Thus an exit from A_U can happen only when the selected pair has equal image labels or equal covector labels. This is only a necessary condition, which is all the upper bound uses.

Ordinary Hurwitz moves and their inverses preserve A_U: conjugation by a transvection with image in U preserves U. Therefore the deterministic transport T_ij is a bijection from A_U onto itself. It moves the original jth label unchanged to i+1 and leaves the original ith label unchanged. Under pi(.|A_U), the selected endpoint labels thus have exactly the law of an adjacent pair after this measure-preserving transport. No exchangeability of positions is assumed.

## 3. Counting exceptional pairs before bridge conditioning

For two independent uniform S_U symbols, equality of image labels has probability 1/n, since every image has n covector choices.

For covector equality, let n_c count nonzero u in U annihilated by c. There is exactly one nonzero c vanishing identically on U, for which n_c=n. Each of the other 2^d-2=2n nonzero covectors has n_c=k=2^(d-2)-1. Since sum_c n_c=n^2 and max_c n_c=n,

    Pr[c_1=c_2] = sum_c n_c^2/n^4 <= 1/n.

Thus the iid exceptional-pair probability beta is at most 2/n. The exact expression, useful for finite verification, is

    beta = (n^3+2n k^2)/n^4 = 1/n + 2k^2/n^3.

Here equal-image pair count is n^3, equal-covector count is n^2+2n k^2, and their intersection consists of the n^2 identical-label pairs.

## 4. Bridge conditioning costs at most a return-moment ratio

For an adjacent prescribed pair a,b in S_U, the number of completions in the bridge is proportional to p_(m-2)((ab)^(-1)). This can be seen by cyclically rotating the product-I word so the adjacent pair is first; cyclic rotation is a bijection of A_U because it preserves product I and all letters remain in S_U. Hence exactly

    Pr[(w_i,w_(i+1))=(a,b) | A_U]
      = p_(m-2)((ab)^(-1))/(n^4 p_m(I)).

This identity includes the same ordinary adjacent position used after transport; no cyclic update has been introduced.

Because m-2 is even, write m-2=2r. Symmetry and Cauchy-Schwarz give, for every h in H_U,

    p_(2r)(h) = sum_x p_r(x) p_r(x^(-1)h)
               <= (sum_x p_r(x)^2)^(1/2)
                  (sum_x p_r(x^(-1)h)^2)^(1/2)
               = sum_x p_r(x)^2 = p_(2r)(I).

The permutation x->x^(-1)h preserves the summation set and p_r(x)=p_r(x^(-1)). This also holds at r=0, when p_0 is the identity point mass. Summing the pair formula over exceptional pairs gives conditional probability at most beta p_(m-2)(I)/p_m(I).

For completeness, the ratio bound needs no mixing theorem or group-generation assumption. The real symmetric random-walk matrix on H_U has eigenvalues lambda_1,...,lambda_|H_U|. For a_j=p_(2j)(I), translation invariance and the trace identity give

    a_j = |H_U|^(-1) sum_l lambda_l^(2j).

All a_j are positive and a_j>=1/|H_U| because the constant eigenvalue equals 1. Cauchy-Schwarz gives a_j^2<=a_(j-1)a_(j+1), so ratios r_j=a_(j-1)/a_j are nonincreasing. For j=m/2,

    r_j^j <= product_(l=1)^j r_l = 1/a_j <= |H_U|.

Therefore p_(m-2)(I)/p_m(I)<=|H_U|^(2/m). This multiplies deterministic inequalities for return moments; it does not multiply marginal sequential event probabilities. The CP-1 pitfall is absent.

Combining this with transport invariance, the conditional probability of an exceptional selected pair is at most (2/n)|H_U|^(2/m), for every i<j. Half-laziness and the necessary exit condition now give

    Q_K(A_U,A_U^c)/pi(A_U)
      = E_(pi(.|A_U))[K(w,A_U^c)]
      <= |H_U|^(2/m)/n.

This is an exact stationary boundary-flow bound. No typical-start or marginal independence claim is used.

## 5. Global stationary mass and the Rayleigh quotient

Simultaneous GL(V) conjugation permutes Omega and its uniform law. GL(V) acts transitively on the uniquely labeled transvections: for each u,c choose a basis beginning with u and a vector on which c is 1, completed within ker c. Thus each fixed position is uniform on S. In particular the first image is uniform over the 2^d-1 nonzero vectors, and

    pi(A_U) <= Pr_pi[u_1 in U] = n/(2^d-1) < 1/2.

Together with positivity already proved, f=1_(A_U) has nonzero variance. Exact uniform reversibility of K is a retained elementary input (or follows directly by conjugating an exact pair conditional projection by transport). Therefore

    E_K(f,f) = Q_K(A_U,A_U^c),
    Var_pi(f) = pi(A_U)(1-pi(A_U)).

The variational definition gives gap(K)<=E_K(f,f)/Var_pi(f), which is strictly less than twice the conditional exit bound whenever that bound is positive. The stated non-strict version follows.

At m=4d,

    |H_U|^(2/m)<2^((d-1)/2),
    2|H_U|^(2/m)/n
      <2*2^((d-1)/2)/(2^(d-1)-1)
      <=2*2^(d/2)/2^(d-2) = 2^(3-d/2).

The denominator inequality holds for every d>=2. At even d=32 this gives the exact rational comparison 1/8192<1/4096. It refutes GAP-F2 without any floating-point or numerical spectral calculation.

## Dependencies, boundary checks, and scope

Dependencies: exact rank-two pair completeness/image-span identity; explicitly specified product-preserving transport; exact uniform reversibility; elementary finite-group symmetric-walk moments; finite-dimensional Cauchy-Schwarz and the indicator Rayleigh quotient. No external theorem is imported. The span argument is reproved above, so only the exact definition and reversibility of K are retained from intake.

For m=0, A_U is all of the singleton fiber and the nonzero-variance test does not apply; this is excluded by m>=2. At m=2 the bound is valid but large and does not conflict with K's half-global-refresh gap 1/2. At d=2, S_U has one symbol, beta=1 and the bound is correspondingly uninformative; no false small-parameter obstruction is claimed. Odd feasible lengths at d>=3 are unsupported by frozen Sample and are outside the even-m return-moment proof. At d=32,m=128 the admitted-range inequality is explicit. Empty U does not arise because d>=2.

The cut can have tiny global stationary mass. The theorem therefore refutes universal gap>=1/(dm), any inverse-polynomial worst-case gap for this K family, and any proof strategy requiring that worst-case gap. It supplies no lower bound on the discrepancy between Law(F1 K^T) and pi. No claim about a different sampler, strict capped kernel, S_N, Sp, computational security, or general sampling hardness is made.

Finite falsification requested from r4: for d=3,m=12, enumerate S_U/H_U and verify the exact iid exceptional fraction, rank-two no-exit property, exact stationary cut-flow formula and all constants. Such a check tests this proof but is not needed to replace its dimension-independent argument. The worker has launched no mathematical script.
