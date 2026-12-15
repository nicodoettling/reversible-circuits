# Superlinear cap obstruction through weighted merger drift

Status: **proved by author from the previously audited DYZ exact recurrence; pending coordinator audit**. This is a lower bound on escape from a named capped-component set, not a global mixing theorem and not a new slow-mixing band.

## Target, conventions, and kernel

Let Omega(N,m) be all ordered transposition words on [N] with product identity, products acting rightmost first. The target pi is uniform. Set d_v=binom(v,2). The pair kernel P is half lazy, chooses one of m-1 adjacent pairs uniformly in its nonlazy branch, and resamples uniformly among pairs with the same product. In particular a square aa is replaced by bb for uniform b in T_N. Windows do not wrap.

Let A_K be the event that every nontrivial support component has at most 2K gates. The project K345 kernel is half lazy, chooses each valid length in {3,4,5} equally, and chooses a nonwrapping window uniformly.

## 1. Connected-count moment representation

Write C(v,ell) for connected identity words on one fixed labeled set of v vertices and

    F_v(t) = sum_ell C(v,ell) t^ell / ell!.

The audited Dubrovin--Yang--Zagier recurrence (Proposition 1, equation (13), with the word normalization from equations (19)--(20)) is

    v²(v-1) F_v(t)
      = 2 sum_(a+b=v) binom(v,a) a b² (cosh(a t)-1) F_a(t) F_b(t),
    F_1(t)=1.

The genus-zero term is v^(v-3)t^(2v-2), with its value at v=1 interpreted as one. Therefore

    H_v(t) := F_v(t) / [v^(v-3)t^(2v-2)]
      = sum_(a+b=v) p_(a,b) L(a t) H_a(t) H_b(t),
    p_(a,b) = binom(v,a) a^a b^(b-1) / [(v-1)v^(v-1)],
    L(z) = 2(cosh z-1)/z² = [sinh(z/2)/(z/2)]².

The p's are nonnegative and sum to one, by the constant coefficient of this identity. Let U_1,U_2 be independent uniform variables on [-1/2,1/2]. Then L is the moment generating function of U_1+U_2. Recursively, choose (a,b) with law p, independently sample S_a,S_b and U_1,U_2, and put

    S_1=0,  S_v = a(U_1+U_2) + S_a + S_b.

Induction gives H_v(t)=E exp(t S_v). Also

    |S_v| <= a+d_a+d_b = d_v-a(b-1) <= d_v.

For an even feasible ell>=2v, equivalently integer genus g=ell/2-v+1 >=1, comparing consecutive even moments gives

    C(v,ell)/C(v,ell-2)
      <= d_v² ell(ell-1)/[(2g)(2g-1)].                 (1)

All relevant denominators are positive for v>=2. This is an exact finite-parameter inequality, with no asymptotic approximation.

At any specified adjacent pair of a uniform connected ell-word, the probability of a square whose deletion leaves a connected word on the same v labels is exactly d_v C(v,ell-2)/C(v,ell). Thus

    Pr(safe square) >= (2g)(2g-1)/[d_v ell(ell-1)].    (2)

In particular, ell>=4v implies (2g)(2g-1)>=ell²/4, so the safe-square probability is at least ell/[4d_v(ell-1)] >=1/(4d_v).

## 2. A weighted fragmentation inequality

If deleting a specified adjacent square disconnects the original v-label support, let a,b be the sizes of the two resulting components. There are exactly two: the removed square consists of two parallel copies of one support edge. Isolates are included as components.

Deleting the pair leaves two connected identity subwords on a partition of the labels. For each partition there are ab choices of the removed connecting edge. Their interleaving is arbitrary. With

    B_(a,b,s) = s! [t^s] F_a(t) F_b(t),

this gives the exact identity

    E[a b 1_{disconnecting square}]
      = [1/(2 C(v,ell))] sum_(a+b=v) binom(v,a) a²b² B_(a,b,ell-2).

The factor 1/2 removes the ordered naming of the two parts. Keep only the t² term of cosh(a t)-1 in the positive DYZ recurrence and symmetrize a,b. One obtains

    F_v(t) >= [t²/(2v(v-1))]
                  sum_(a+b=v) binom(v,a) a²b² F_a(t)F_b(t)

coefficientwise. Therefore

    E[a b 1_{disconnecting square}]
      <= v(v-1)/[ell(ell-1)].                         (3)

In particular the unweighted disconnecting-square probability is at most v/[ell(ell-1)], since ab>=v-1. Bound (3), rather than this weaker unweighted bound, is used below.

## 3. Polynomial escape by safe-square coalescence

**Theorem.** Let N>=3, m be even, and K>=1 be an integer. Put

    R = m-4N-2K.

If A_K is nonempty and R>sqrt(2)N, then

    Q_P(A_K,A_K^c)/pi(A_K)
       >= N(R²-2N²) / [8(K+1)² m(m-1)d_N],           (4)

and the K345 escape is at least one twelfth of (4). In particular, if m>=8N and K<=m/8, then

    Q_P(A_K,A_K^c)/pi(A_K) >= N/[320(K+1)² d_N],      (5)
    Q_K345(A_K,A_K^c)/pi(A_K) >= N/[3840(K+1)² d_N]. (6)

The clean regime and nonemptiness force N>=8; no small-N feasible example is omitted. No assumption pi(A_K)<=1/2 is needed.

**Proof.** Condition on a complete support profile: the labeled component partition together with each component's gate count ell_i. Write v_i for its vertex count and include isolated vertices. Component words are independent connected uniform words and their colors have the uniform order-preserving interleaving law. Call component i good when ell_i>=4v_i+2. Every other component has ell_i<=4v_i, so the good components contain at least m-4N gates.

Select pair transitions that delete a safe square in a good donor i and refresh to an edge joining ANY two distinct old support components j,k. The donor may be one of j,k or a third component. Its safe deletion preserves its complete labeled support and leaves at least 4v_i gates. The refresh merges exactly j,k and preserves all other support components. For the potential F(profile)=sum_i v_i², the change is 2v_jv_k.

Write

    b_i=v_i²,  B=sum_i b_i,
    S=sum_(j<k) b_j b_k,
    A=sum_(i good) ell_i²/b_i.

At a uniformly selected adjacent pair, the probability of color i is ell_i(ell_i-1)/[m(m-1)]. By (2), its safe-square probability is at least ell_i²/[4d_(v_i)ell_i(ell_i-1)]. Include laziness. The resulting donor probability is at least

    ell_i²/[8m(m-1)d_(v_i)]
      >= ell_i²/[4m(m-1)b_i].

For this donor, the total refresh probability weighted by the potential increase is

    sum_(j<k) [v_jv_k/d_N] (2v_jv_k) = 2S/d_N.

This expression is independent of which component donated the square. If f(w) denotes the total positive weighted rate of selected mergers, then

    E[f | profile] >= AS/[2m(m-1)d_N].               (7)

Under A_K, every component has ell_j<=2K. Thus, for each fixed j, good components other than j contain at least R gates. Cauchy--Schwarz gives

    A >= sum_(i good,i!=j) ell_i²/b_i
      >= R² / sum_(i good,i!=j) b_i
      >= R²/(B-b_j).

All denominators are positive because R>0. Multiply A(B-b_j)>=R² by b_j and sum over j. Since sum_j b_j(B-b_j)=2S,

    AS >= R² B/2.

Therefore

    E[f | profile] >= R² B/[4m(m-1)d_N].             (8)

Let g(w) count precisely the reverses of selected mergers, weighted by the same positive edge increment. Any such reverse deletes a square that fragments a component into two parts, then refreshes internally to one part or to another component. The component receiving the refreshed square must have retained at least four gates per vertex, but it is enough for an upper bound to allow every internal edge. After fragmentation the sum of squared component sizes decreases, so the total number of allowed internal edges is at most B/2.

For a component i of size v_i and length ell_i, formula (3), the potential change 2ab, the probability of its color pair, and laziness give a weighted fragmentation rate at most

    [ell_i(ell_i-1)/(2m(m-1))]
       [2v_i(v_i-1)/(ell_i(ell_i-1))]
       = v_i(v_i-1)/[m(m-1)].

The refresh is internal with probability at most B/(2d_N). Sum over i and use sum_i v_i(v_i-1)<=B to obtain

    E[g | profile] <= B²/[2m(m-1)d_N]
                    <= BN²/[2m(m-1)d_N].            (9)

This bounds a superset of the actual reverses; it makes no assertion about the frequency of fragmenting squares conditioned on survival or on a selected merger history.

Combining (8)--(9),

    E[f-g | profile]
       >= B(R²-2N²)/[4m(m-1)d_N].                   (10)

For m>=8N,K<=m/8, R>=m/4. Equation (8) is at least B/(64d_N). Also m(m-1)>=60N², so (9) is at most B/(120d_N). Hence

    E[f-g | profile] >= B/(160d_N).                 (11)

Average over pi conditioned on A_K. Reversibility cancels every selected transition and its reverse whose two endpoints both lie in A_K. Remaining reverse crossings contribute negatively. Every selected outgoing transition from A_K has potential increase 2v_jv_k<=2(K+1)², because connected identity feasibility gives v<=ell/2+1<=K+1; isolates obey the same bound. Also B>=N. It follows that

    2(K+1)² Q_P^selected(A_K,A_K^c)/pi(A_K)
      >= E[f-g | A_K].

Apply (10), respectively (11), to prove (4), respectively (5). These lower bounds hold for the selected outgoing flow alone.

Finally embed each selected nontrivial square refresh into a length-three window, keeping its third gate unchanged. Its ordered product is that third transposition, and the length-three fiber has

    F_N=(3N²+N-12)/2 <=4d_N

elements. The K345 transition probability is at least 1/[6(m-2)F_N], whereas the pair probability is 1/[2(m-1)d_N]. Their ratio is at least 1/12. Each nontrivial square transition determines its changed pair uniquely. Hence K345 dominates the selected outgoing pair flow by 1/12, as claimed. QED.

## 4. Consequences and limits

For m>0 even and N>=2, A_K is nonempty exactly when

    m/2 <= K floor(N/2).                               (8)

Necessity follows because there are at most floor(N/2) nontrivial components. Sufficiency follows by distributing m/2 positive pair multiplicities, each at most K, over disjoint edges.

For the old scaling K=floor(aN/sqrt(m)), any superlinear sequence m/N -> infinity eventually satisfies K<=m/8. Whenever the cap is nonempty, its conditional escape is at least inverse polynomial in N,m by (5)--(6). When m exceeds order N^(4/3), (8) makes this cap empty. Thus the original cap cannot yield exponentially small conductance anywhere along a superlinear sequence. This is a limitation of that trap, not a proof of fast mixing or of expansion for every profile cut.

The strongest theorem applies to every cap K<=m/8 at m>=8N, and more generally whenever m-2K>(4+sqrt(2))N. In particular it excludes every K<=(1/2-epsilon)m for fixed epsilon>0 along any superlinear sequence. For relevant caps K<m/2, the unresolved cap range has 2K within O(N) of the entire word length. K>=m/2 makes A_K the whole fiber. One may also retain B in (9)--(10): since B<=N min(N,K+1) under the cap, R²>2N min(N,K+1) is a sufficient stronger finite-parameter criterion. Larger caps, chronological cuts, and all non-profile cuts remain unresolved by this argument. No extension of the accepted sparse slow band is claimed.

## Dependencies and checks

Imported proved input: the exact DYZ recurrence and normalization, checked in the repository's 20260922 sparse-global-sampler analytic audit. Primary paper: Dubrovin--Yang--Zagier, Classical Hurwitz numbers and related combinatorics, Proposition 1 equation (13), equations (19)--(20), and the genus-zero coefficient after equation (28). Existing audit: experiments/20260922-sparse-global-sampler/roles/r2-analytic/r1_audit.md and its frozen proof input. Other inputs are exact component assembly, reversibility of the pair heat bath, and the elementary triple-fiber count. No mixing or transitivity classification theorem is used.

Independent exact finite computation in check.py uses the symmetric-group character sum, not DYZ, to obtain connected counts. It checks (1) and the unweighted consequence of (3) for v<=17 and half-length<=24, and validates capped counts by literal enumeration at S3,m4 and S4,m4,6, plus exceptional cases. Finite boundary measurements are diagnostic only. Twelve exact rational profile-flow checks include direct donors, third donors, isolates, a low-density target, and two-component boundary examples. These check the complete selected merger and reverse formulas independently of the drift inequalities. Earlier narrower direct/third-donor bounds are also retained as ten exact diagnostics in the script. A separate portal_check.py enumerates all 66 words in each of three labeled fibers at N=4,5,6 and m=12, checks every adjacent square refresh and its reverse, and verifies the exact flow formula and triple comparison, including third-donor transitions.

Boundary cases: odd m has empty identity space; m=0 is a singleton; m=2 lies outside the theorem and has no K345 window; N=2 has a singleton feasible word space. At genus zero safe deletion is impossible, which is why (1)--(2) require g>=1. The theorem's dense threshold ell>=4v avoids this exception. All complexity and polynomial statements concern explicit N,m.
