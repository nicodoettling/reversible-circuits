# W3 C1P-L v1, separate statement-only pass

The exact additional input is input-freeze-c1p-law-01.md, SHA256 e6d7b7deed687ad37a5cccd1152a572babd75d791ee9a989a5a45dff0abc3263. This is after the main informed release. I know my own C1P v1 and v2 analysis, the coordinator's C1P v2.1, the main clipped-Fourier proof and the previous failure registry including the clipping warning. I have not read W2's optional real-law extension proof or its code. I use only the stated finite definitions, the stated good-schedule coordinates and elementary calculations here. In particular the coefficient 1 requires its own argument for a general target.

## Finite lemma

**Proved.** For each good public value P and padded t-read transcript, the private tape pairs producing it form a rectangle. Stopped clients pad to t by repeatedly reading the first valid cell and ignoring the extra replies. This also handles t=0. The first side must select P and have all specified replies at those addresses. The second side must follow those addresses when fed exactly the listed replies, with its own stopping rule and any dummy padding as prescribed. Checking read by read proves the decomposition even with repeats and private stopping. Impossible reply combinations simply give zero mass. The charged count per P is K=(Dq)^t. The empirical example in rectangles-01.json has 37 raw short transcripts when the naïve unpadded bound gives 36. Padding leaves 30 rectangles.

Fix a good P with H=q^ρ. In one rectangle write the joint subprobability as a_b c_{x,y}, including P's full probability. Let c_x=Σ_y c_{x,y}, r_{b,x}=a_b c_x and μ=Σ r_{b,x}. Let ν_x be the conditional law c_{x,y}/c_x, chosen arbitrarily when c_x=0. Put u=λ_P α_P/H. The target projects all its mass at each b,x to the correct y=bx, with that mass at most u. There is no need to divide by λ_P, and u=0 handles a null header.

For this rectangle define
\[
 O_{b,x}=\min(r_{b,x}\nu_x(bx),u),\qquad
 E=\sum_{b,x}(r_{b,x}-O_{b,x}).
\]
E counts the entire mismatch mass and the excess of the correct **joint** mass over the cap u. Across all cheap rectangles, E sums to at most the positive excess Δ_G on good atoms of the competitor over Π. Indeed wrong y has zero target mass. For a fixed correct atom the sum of positive excesses over u on disjoint rectangles is at most the positive excess of the total mass over that atom's actual target weight. This avoids charging marginal clipping errors as if a clipped marginal removed all incorrect choices first.

Choose y_x of highest ν_x mass θ_x and put f_x=max(0,2θ_x−1). For r=r_{b,x} and a primitive q-th root ω, the following pointwise inequality is sufficient.
\[
 2O_{b,x}-r\ \le\ \min(r f_x,u)\operatorname{Re}\omega^{bx-y_x}.
\]
If θ_x<=1/2, the left side is nonpositive and the right side is zero. When θ_x>1/2 and bx=y_x, the left side is at most r(2θ_x−1) and also at most u, since O<=r and O<=u. Otherwise ν_x(bx)<=1−θ_x, giving at most −r f_x, while the real part is at least −1. This proves the inequality even at ties and zero masses. The key is to attenuate the column weight by f_x before clipping. A scalar clipping at the unmodified c_x would not follow from these bounds.

For d_x=c_x f_x the matrix (ω^{bx}) has operator norm √H by geometric summation over distinct columns. This uses a primitive character and requires no primality of q. Apply it to
\[
 \sum_{b,x}\min(a_b d_x,u)\omega^{bx-y_x},
 \qquad
 \min(a_b d_x,u)=\int_0^\infty {\bf1}_{a_b\ge z}d_x{\bf1}_{zd_x\le u}\,dz .
\]
The integrals are finite sums of step functions. Cauchy over z bounds the magnitude by √(H u Σ_b a_b Σ_x d_x)<=√(H u μ). Summing the pointwise inequality proves
\[
 \mu\le 2E+\sqrt{\lambda_P\alpha_P\mu}.
\]
Cauchy over at most K padded transcripts for each good P now gives
\[
 S\le2\Delta_G+\sqrt{S K A_*}\le2\delta+\sqrt{S K A_*}.
\]
Applying √(SKA*)<=(S+KA*)/2 to the first, stronger version yields S<=4Δ_G+K A*. The total bad mass is at most γ_Π+Δ_B, where Δ_B is the corresponding positive excess over Π on bad atoms or the joint marker. Since Δ_G+Δ_B<=δ, the full probability is at most γ_Π+4δ+K A*. No hypothesis about the target's conditional independence of B and X is needed. No independent product bound after conditioning on correctness has been used.

The coefficient on K A* cannot be reduced uniformly. With a single always-good header, t=0, B=0 deterministically, X uniform and Y=0, the competitor matches Π exactly. Then α=1, γ_Π=δ=0 and K=1. A second example with α<1 takes ρ=1, uniform independent B and X, one cell holding B, t=D=1 and Y=BX. Here α=1/q, K=q and equality holds too.

## Application to C1P v2

**Proved.** On emitted Good schedules the literal P is determined by the complete word, as are the signed B prefixes, X run totals and Y sum. On failures project to one marker. The maps are defined for incorrect competitor words, and both target laws satisfy Y=BX. Under U the two active vectors are conditionally uniform independent, giving atom mass H^{-2} and α_P=H^{-1}<=q^{-R0}.

For the actual law, conditioning on a positive good header fixes the **literal** schedule and the ak free A entries. The fallback's distinct excluded schedule cannot contaminate this conditioning. Dyadic schedule rounding can affect header probabilities, but B is uniform independent of all fresh client randomness given this P. Each error is distributed as Binomial(2h,1/2) minus h and has largest atom \(a_h=\binom{2h}{h}4^{-h}\). The recurrence a_{h+1}/a_h=(2h+1)/(2h+2) proves a_h<=1/√(h+1) by squaring and using (2h+1)²(h+2)<=(2h+2)²(h+1). The base is a_0=1. Here q=2^{4f}>2h with h=f², so reducing errors modulo q does not merge any atoms. Given all block secrets and A, the independent errors leave each X entry with mass at most 1/√(h+1). The shorter iid uniform tail has no larger individual mass. Averaging over the secrets preserves the product upper bound for **each fixed vector x**. Thus α_P<=(h+1)^{-ρ(P)/2}, and A*<=(h+1)^{-R0/2}. Under rounded tag digits the exact implementation's exceptional probability is at most β+2^{-k−8}. Its fallback is bad by design. On both targets all statements transfer from full-word TV by projection. This is a statistical argument without a decision assumption.

When D is polynomial and q=2^{4f}, log₂(Dq)=O(log k). In the quadratic band, R0=Θ(ar), so choosing the read threshold to be a small fixed fraction of ar for U, or of ar log log k/log k for the actual law, makes K A* negligible. Together with negligible δ and γ_Π this is the claimed overwhelming-probability lower bound. On every tape the matching noisy sampler uses at most 8r(k+ceil(a/b))+a reads, with b=Θ(log k/log log k). This is O(ar log log k/log k) because k/a=1/k and r grows in the given band. The comparison is tight in order for **statistical** matching to the actual law. It asserts no lower bound for arbitrary computational approximations and no advantage in local preprocessing, memory or total time.

## Additional regressions to target

Check tied and concentrated client answer laws at columns, including cases where joint clipping and marginal clipping differ. Exercise a non-prime q with nonunit row differences, an arbitrary correlation in Π and a null header. Test both coefficient-one examples. The earlier finite weighted rectangle experiment in rectangles-01.json did not by itself address the sharpened inequality.
