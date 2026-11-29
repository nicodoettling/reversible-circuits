# Optional linear-length erasure menu, author version 1

2026-11-28. **Provisional, outside the accepted campaign claim graph.** This post-blind strengthening was discovered after seeing E1 and my independent I-label menu. No nonauthor has checked this exact manuscript. It does not change the status of the already reviewed E1 version.

## Proposed statement

In the M1 all-144-label erasure obstruction of coordinator/erasure-theorem-v1.md, replace the menu length by L_d=14d−4 for 1≤d≤s. Keep c=2^d/q^L, k the largest odd integer ≤floor(m/L), m even and m≥L. The proposed joint failure bound remains q[2^(−d)+(1−c)^k]. For m=36s sufficiently large there is a deterministic uniform polynomial-time support test with cover failure O(m^(−log(2)/(28 log(q)))). This rate is a fixed inverse power; it does not assert single-sample negligible failure.

## Construction and algebraic proof

Fix the label a=T_ij(C) on axis h and call the third block b. Let V be the E1 length-ten identity whose a-puncture is exactly T_ij(C). Concretely, concatenate [T_ib(C),T_bj(I)]a and a fixed five-letter elementary commutator relator on another axis. The displayed a is its only erased occurrence. For V_1 use V and for V_0 use ten copies of a fixed letter, so that both the original product and its puncture are identity for V_0.

Write g=T_bj(I) T_jb(B). Both roots have row different from i, hence g and its inverse are unaffected by erasing a for every coefficient C. The letter string for g has length two. For d binary choices concatenate

    M = V_ε0 g V_ε1 g ... g V_ε(d−1) (g^(-1))^(d−1).

There are d switches and 2(d−1) copies of a two-letter word g or its inverse. Thus L=10d+4(d−1)=14d−4. Every original switch is an identity, so the original M evaluates to identity. Under D_a the product telescopes to the ordered product of g^r T_ij(C)^(εr) g^(−r), r=0,…,d−1.

All these conjugates fix the source/spectator blocks j,b and add a linear function of these blocks to block i. In particular they commute, even though g itself mixes j,b. Their coefficients are obtained by applying C to row j of g^(−r). In the ordering (j,b), the restriction of g^(-1)=T_jb(B)T_bj(I) is the block matrix obtained by evaluating
    
    H(X) = [[1+X, X], [1, 1]]

at X=B. Its degree-one coefficient D=[[1,1],[0,0]] satisfies D²=D and D_jj=1. Hence F_r(X)=(H(X)^r)_jj is monic of degree r, including F_0=1. On any input with spectator b zero, the chosen conjugate therefore adds C F_r(B) times the source j. Such input points suffice to distinguish the menus.

Choose the h-line whose control address is one, so that G=E_00 there. Each possible C∈{I,A,B,E_00} has a fixed row with exactly one 1. For 0≤r<d≤s the matrices C B^r are linearly independent, since this chosen row has its 1 in distinct cyclic positions. Triangularity of the monic polynomials implies that the C F_r(B) are also independent. In particular no degree reduction modulo B^s=I arises in this argument. The s source-basis points with only block j nonzero, as in E1, distinguish every one of the 2^d punctured options. This proves that the 2^d literal menus are distinct as well.

E1's unchanged counting proof applies: the whole menu contributes c Id to P^L. Relative to the even-length bridge the probability of missing the menu on the first k aligned blocks is at most (1−c)^k by the odd-exponent spectral inequality. Given the first matching position and all outside letters, the interior menu choices are equiprobable. Undoing the punctured suffix on the s displayed basis points determines the testing inputs. At most one option fixes all of them after the fixed punctured prefix. A union bound over the 144 separate tests gives the proposed claim, with no independence between erasures assumed. Membership in the menu is computable by comparing each length-ten chunk to its two fixed strings and checking all separators and the suffix; no enumeration of 2^d strings is required.

## Rate and boundary checks

For the asymptotic claim take the largest d≤s with q^(2L_d)≤m. Eventually this has d=floor((log_q m+8)/28), as the cap at s does not bind on m=36s. Thus c≥m^(−1/2), k≥m/L−2, and the missed-menu term is at most exp(−Ω(sqrt(m)/log m)). The other term is O(m^(−log(2)/(28 log(q)))). At d=1 the string consists of a single original length-ten switch and the conjugation suffix is empty; the integer exponent convention g^0=1 agrees with L=10. Above d=s the independence argument would fail because B^s=I, so that range is excluded. The test may use the earlier finite positive lower bound where the asymptotic d-selection is unavailable.

**First external obligation.** Check the exact orientation of g, the polynomial leading coefficient, the restricted-j source separation, literal length, and resulting constant exponent in a fresh nonauthor review. No finite runs were requested or performed for this optional note.
