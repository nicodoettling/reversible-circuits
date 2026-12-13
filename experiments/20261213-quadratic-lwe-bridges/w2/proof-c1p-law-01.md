# C1P-L v1 • reproducing noisy words at optimal order of charged reads

**Status.** Proved by the author in the private independent-tape static array model of the [statement](freeze-c1p-law-01.md), SHA-256 e6d7b7deed687ad37a5cccd1152a572babd75d791ee9a989a5a45dff0abc3263. This is supplementary to the primary F2Q. No computational assumption enters this proof. The user-facing problem of finding any computationally good word sampler at an even lower cost remains open. This comparison concerns TV from either law separately.

**Dependencies and attribution.** The short-record method adapts the Dec 12 C1-M argument on the different rotation-offset law, particularly the majority argument in w2/c1-peak-blind-v1.md, SHA-256 090989de6391cafd713bd17c8fc60e8bc138fdb032a9d63dedd46d73878d787f. This and the other historical files in [prior-sha256.txt](prior-sha256.txt) are from unmerged campaign/orbit-lwe-bridges-20261212 at dea2475d0444c358a4ef885e0f567034ed8a4198, under experiments/20261212-orbit-lwe-bridges. They include coordinator/C1-peak-proof-v1.md, w2/c1-peak-audit-v1.md, w4/c1-overlap-v1.md and w5/checkpoint-004.md. I reprove the needed inequality with variable dimensions and exceptional outputs. For the new application, the C1 model, ranks, law, exception and cost inputs are [v1](../coordinator/C1P-statement-v1.md), [v2](../coordinator/C1P-statement-v2.md), [Core](../coordinator/C1-core-v1.md), [corrected P1–P3](../coordinator/C1P-proof-v2.1.md) and [code](../coordinator/c1_probe_v2.py), at the hashes in [my review](review-c1p-01.md), SHA-256 d2c99bd5892223a7e5f4026c54bf1e9e13b72162ec31c2d70686d61d79cb1095. My application uses no claimed earlier rank formula from the rejected v2 proof, no supplied-view reduction and no earlier finite probe bound.

## 1. A graph law with capped joint atoms

Use \(q\ge2,\ D\ge1\) and a finite observable header P fixed by writer one, with a known set of good headers. Write \(H_P=q^{\rho(P)}\), where each active dimension is positive. Project good outputs to \(P,B,X,Y\) with the first writer choosing B, the second X,Y in the interface of the statement. Collapse the other outputs to one bad marker. Write R for the competitor's projected law and \(\Pi\) for the target. For every good P, write \(\lambda_P=\Pi(P)\) and suppose all its positive mass lies on \(Y=B\cdot X\bmod q\), with each such atom at most
\[
  \theta_P=\lambda_P\alpha_P/H_P .
\]
Use zero for both \(\alpha_P\) and \(\theta_P\) if \(\lambda_P=0\). There is no product restriction on the target.

Let \(\delta_G\) sum the positive parts of \(R-\Pi\) over good atoms, and \(\delta_B\) do so on the bad marker. Then \(\delta_G+\delta_B=\operatorname{TV}(R,\Pi)\le\delta\). For \(t\ge0\) truncate to good runs of at most t reads, retaining their true probabilities, with resulting submeasure \(\sigma\) of mass S. Since \(\sigma\le R\) pointwise,
\[
 S-2\delta_G\le 2\sum_z\min\{\sigma(z),\Pi(z)\}-S.                  \tag{1}
\]
Indeed the overlap is S minus the positive excess of the submeasure. In particular no ill-defined conditioning on a missing or impossible header is needed.

### Partition of the short runs

After stopping by t, pad deterministically using address one until there have been exactly t reads, ignoring the replies for output. No padding is observable to the word observer. For fixed P and a length-t record of addresses and replies, constrain the first tape to produce this P and a table agreeing at these addresses. Constrain the second independently to issue the indicated requests on the prescribed replies up to its own stopping time by t and to agree with the padding convention thereafter. Each condition depends only on one tape for fixed P and record. Induction on the reads shows their conjunction is necessary and sufficient. If the record repeats an address with differing answers the first condition is impossible. Different private stopping times can share a padded record and are all admitted. The product representation holds for arbitrary terminating private tapes since only finite projected choices and restrictions are used.

On one record write \(\mu_b\) for the first-side unconditional probability of its restriction and \(B=b\), and \(\nu_{x,y}\) for the second-side probability of its restriction and output \(x,y\). Let \(v_x=\sum_y\nu_{x,y}\). Independence gives the submeasure \(\mu_b\nu_{x,y}\) and total record mass
\[
 p=\Big(\sum_b\mu_b\Big)\Big(\sum_x v_x\Big).
\]
The header probability on the first side is already included. There are at most \(K=(Dq)^t\) padded records per P, including the single empty record at \(t=0\). This product decomposition is at the level of entire records. Multiplying marginal probabilities of individual reads or of separate output properties would be unjustified.

### Majority margin and character matrix

In (1) use the target's graph support and the subadditivity of \(u\mapsto\min(u,\theta_P)\) on nonnegative sums. It suffices to bound, for one record with \(\theta=\theta_P,\ H=H_P\), the quantity
\[
   \sum_{b,x} \Big(2\min\{\mu_b\nu_{x,b\cdot x},\theta\}-\mu_b v_x\Big).             \tag{2}
\]
Fix a maximizing \(y_x\) of \(\nu_{x,y}\), set \(d_x=(2\nu_{x,y_x}-v_x)_+\), and let \(\omega=\exp(2\pi i/q)\). Each parenthesis in (2) is at most
\[
  \operatorname{Re}(\omega^{b\cdot x-y_x})\min\{\mu_b d_x,\theta\}.                 \tag{3}
\]
With no strict majority the left side is nonpositive and \(d_x=0\). A correct strict majority gives at most \(\mu_b d_x\) by removing the cap, and also at most \(\theta\) since \(2\min(a,\theta)-a\le\theta\) and \(\mu_b v_x\ge a=\mu_b\nu_{x,b\cdot x}\). An incorrect majority leaves at most \(v_x-\nu_{x,y_x}\) for the correct output, giving at most \(-\mu_b d_x\). The real phase is always at least minus one, proving (3).

For distinct x and x' one coordinate of their difference is nonzero modulo q. The geometric sum over that coordinate of b vanishes, even when the difference is a nonunit. Thus \(W_{b,x}=\omega^{b\cdot x}\) has \(W^*W=H I\). Write
\[
 \min\{\mu_b d_x,\theta\}
   =\int_0^\infty {\bf1}_{u\le\mu_b}\,d_x{\bf1}_{u d_x\le\theta}\,du .
\]
A zero margin contributes zero. These are finite step functions up to null sets. In the complex sum corresponding to (3), absorb the phase \(\omega^{-y_x}\) into the column vector. The operator norm \(\sqrt H\) and Cauchy–Schwarz in u bound the absolute value by
\[
  \sqrt H \left(\sum_b\mu_b\right)^{1/2}
          \left(\theta\sum_x d_x\right)^{1/2}
 \le\sqrt{H\theta p}=\sqrt{\lambda_P\alpha_P p}.
\]
The displayed squared norms follow by integrating the row indicators and, for \(d_x>0\), integrating \(d_x^2\) up to \(\theta/d_x\). This includes \(\theta=0\).

Summing by Cauchy–Schwarz over P and padded records and using \(\sum p=S\) gives
\[
 S\le2\delta_G+\sqrt{S K A_*},\qquad A_*=\sum_{P\ \mathrm{good}}\lambda_P\alpha_P .
\]
Twice a geometric mean is at most the sum, so \(S\le4\delta_G+K A_*\). The competitor's bad mass is at most \(\gamma_\Pi+\delta_B\). Consequently
\[
 \boxed{\Pr[T\le t]\le\gamma_\Pi+4\delta+K A_*}.
\]
Charging the two positive excesses on disjoint sets avoids an extra copy of \(\delta\).

### Edge cases and failed alternatives

* The coefficient of \(K A_*\) is tight at \(t=0\). Fix one good P, positive dimension, q a power of two, independent uniform B,X, and \(Y=B\cdot X\). Store all coordinates of B. The second writer draws X and reads nothing exactly when \(X=0\), emitting zero then, and otherwise reads every coordinate and computes Y. Now \(S=A_*=1/H,\ \delta=\gamma_\Pi=0\). A separate composite example at \(q=4,\rho=1\) takes B,X independent uniform even residues and Y zero, attaining \(S=A_*=1\) with no reads.
* If all headers are bad, S and \(A_*\) vanish. On a good header absent from the target, (1) charges all emitted mass there. A schedule supplied privately without appearing in the projection could not justify this step.
* At total pair mass \(2\theta\) with correctness one half, clipping the pair mass to \(\theta\) leaves mismatch \(\theta/2\), while subtracting both valid overlap and overflow from the original mass leaves zero. At total \(5\theta/4\), valid mass \(\theta\), (2) has summand \(3\theta/4\). Pair clipping and retaining the binary response bias gives just \(3\theta/5\). Equation (3) clips the majority margin and works in both cases.
* The joint-atom hypothesis cannot be replaced by multiplying marginal maxima. For example B uniform with \(X=B\) has largest conditional pair atom \(1/H\) despite both marginal maxima being \(1/H\). Shared private X in the uniform test instead permits storing just one answer cell \(BX\). With \(q=2,\rho=5,D=t=1\), this altered model would have short probability one versus the putative bound \(2/32\).

## 2. Two literal C1P word laws

Use \(k\ge1,\ a=k^2,\ f=\lceil\log_2(k+1)\rceil,\ h=f^2,\ q=2^{4f},\ p=2ak+4a+1,\ L=rp,\ r\ge2\). The unchanged public library has pq equally weighted symbols, signed A translations, B shears, X translations, Y central subtractions and the affine clock of [L1](../w1/freeze-law-01.md). Products act rightmost first. The comparison U is uniform on all ordered literal identity words of this length. Here \(R_0=a\max(1,\lfloor(r-1)/16\rfloor)\). Good requires a clock-valid schedule, every class present, at least ak nonpivot A entries, \(R_0\le\rho\le8ar\), and exclusion of the repeated increasing schedule. Its complement includes fallback. Both writers have independent tapes and the only free header is the exact emitted tag string together with the specified first ak nonpivot raw A entries, padded if necessary. A static table of D residues is charged by every read. No running transcript is in the observed word.

On a good header project to B, X and Y as in P3. At each coordinate the chosen cyclic cut starts a B run following an X run. Use the prefix sums of signed B runs before the last and the signed X run totals before the last. Concatenate over coordinates. Y is the unsigned total in its slots. The cut and all designated slots depend only on the schedule, so this projection is defined even on failed equations in a competitor's output. Project Bad to the marker. Literal-word TV controls this projection's TV. The lower bound therefore allows competitors emitting nonidentities.

**Law U.** Given any good P, B,X are independent and uniform, and \(Y=B\cdot X\). To see the bijection, the total signed B and X constraints determine the final run totals, consecutive differences invert B prefixes, each within-run pivot has unit coefficient, and any final Y pivot solves the scalar constraint. Rotation of a coordinate's projected list preserves the scalar contribution when its signed totals vanish. Each X total is multiplied by its preceding B prefix, the final prefix zero. The designated A entries are separate free ranks. Thus \(H_P=q^\rho,\ \alpha_P=1/H_P\) are valid and \(A_*\le q^{-R_0}\). With \(F\) uniform on clock-valid schedules, \(\beta=F[\mathrm{Bad}]\), the existing Core L estimate gives
\[
 \gamma_U\le\beta+\zeta_r,\qquad
 \zeta_r=(1+(q-1)\exp(-(r-1)))^{ak+2a+1}-1 .
\]

**Actual noisy law.** Every free digit of F is instead a fresh \(\ell=\lceil\log_2p\rceil+k+\lceil\log_2(L+1)\rceil+8\) bit field reduced modulo p. Each digit has TV at most \(p/2^\ell\) by counting preimages. There are \(1+(r-1)p\le L+1\) such digits. Coupling or telescoping the independent fields gives TV at most \(2^{-k-8}\) before the deterministic clock completion, hence also afterwards. Bad draws all yield the repeated increasing fallback, which is excluded from Good. No Good draw changes its tags. Therefore
\[
 \gamma_{\rm real}\le\beta+2^{-k-8}.
\]
On each good P of positive mass, B is still uniform independent of all secrets, errors and remaining X entries. This uses the exact free header and independence of the first writer's B draw from its A entries and schedule. Let \(c=\lfloor\rho/a\rfloor,\ d=\rho-ca\). Fix P and all the fresh secrets. Then \(ac\) coordinates of X are shifts of independent error variables, despite the common matrix A. The remaining d are independent uniform residues. Each error on the integers equals a sum of \(2h\) fair bits minus h in law, by complementing each subtracted bit. Its support is injective modulo q because \(2f^2+1\le4^f\le q\). The first inequality starts at f=1 and is preserved on multiplying the right side by four since \(4(2f^2+1)-(2(f+1)^2+1)=6f^2-4f+1>0\). In particular \(q\ge\sqrt{h+1}\). The largest atom is \(m_h=4^{-h}{2h\choose h}\) by the ratio of successive binomial coefficients. Starting from \(m_0=1\), induction gives
\[
 (m_{h+1}/m_h)^2=((2h+1)/(2h+2))^2\le(h+1)/(h+2),
 \qquad m_h\le(h+1)^{-1/2}.
\]
Consequently each X atom is at most \(m_h^{ac}q^{-d}\) for every fixed secret tuple and also after averaging. The bound is uniform over A, regardless of its rank. The independent uniform B and the pointwise equality \(Y=B\cdot X\) give the required joint cap with
\[
 \alpha_P=m_h^{ac}q^{-d}\le(h+1)^{-\rho/2},
 \qquad A_*\le(h+1)^{-R_0/2}.
\]
In particular the conditional product invoked here is specifically after fixing the full header and the secrets. There is no claim of unconditional independence of the X blocks after forgetting their shared matrix.

## 3. Asymptotic conclusion

In any fixed positive quadratic band \(L=\Theta(n^2)\) with \(n=\lceil\log_2(p^p q^{ak+a+1})\rceil\), we have \(r=\Theta(p\log^2 p)\), \(R_0=\Theta(ar)\), and \(\beta,\zeta_r\) negligible by corrected P1 and Core L. Let \(C=\lceil\log_2(Dq)\rceil\), which is \(\Theta(\log k)\) for any fixed polynomial storage bound with \(D\ge1\). For comparison with U take \(t=\lfloor R_0(4f)/(2C)\rfloor\), giving \(KA_*\le q^{-R_0/2}\). For comparison with the actual noisy law take
\[
 t=\left\lfloor \frac{R_0 \lfloor\log_2(h+1)\rfloor}{4C}\right\rfloor ,
 \qquad K A_*\le(h+1)^{-R_0/4}.
\]
For negligible TV error the two lower bounds with overwhelming probability are respectively \(\Omega(ar)\) and \(\Omega(ar\log\log k/\log k)\), including expectation and worst-case consequences. Constants may depend on the polynomial storage bound. No asymptotic read saving is asserted at the smallest k or r.

The implemented noisy law itself is sampled exactly in this interface by corrected P3. It reads no cells on fallback and otherwise uses
\[
 c(k+\lceil a/b\rceil)+d\le8r(k+\lceil a/b\rceil)+a,\qquad
 b=\max(1,\lfloor f/\lceil\log_2(2h+1)\rceil\rfloor).
\]
Indeed each block uses k entries of the row times A and a lookup per consecutive error subblock, followed by d raw values. The cell count is polynomial since \((2h+1)^b\le\max(2h+1,2^f)\). We have \(b=\Theta(\log k/\log\log k)\), \(k=o(a/b)\), \(b=o(r)\). Thus the worst-case upper bound is \(O(ar\log\log k/\log k)\), matching the second lower bound. The free header costs \(L\lceil\log_2 p\rceil+ak(4f)\) bits, storage \(D(4f)\) bits and a recorded address and reply cost \(\lceil\log_2 D\rceil+4f\) bits per read at fixed widths. The bounds concern reads. They do not lower-bound preprocessing, time, unrestricted memory, or the cost of targeting an arbitrary computationally indistinguishable law. The first unproved premise for using the noisy law as a computational substitute for U remains the specific DLWE-S assumption in C1P v1.
