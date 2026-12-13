# W1 reviewer extension R1, author proof 01

13 Dec 2026 UTC. Separate **proved** author result, **PROVISIONAL** pending review. [Statement](freeze-state-01.md) SHA-256 88dd2757a4fa6dd078a71048998361ed67e8e94e3e3f057aaa71d90eed443dd8. The stray “KL” in the final test sentence refers to any labels outside the K-point ideal support. They are allowed and contribute no target overlap. This strengthens a finite inequality used in W2's F2Q-R without changing its asymptotic conclusion. The primary argument does not require this result.

Let \(\Lambda\) have K possible endpoints under the ideal, with target mass \(1/K\) on each diagonal atom \((x,x)\) for \(x\in\Lambda\). Let X and Z be conditionally independent given a finite S and let B be a subset of its values of total mass P. The overlap of the actual pair law with the target is \(1-\operatorname{TV}\). At a positive state \(s\in B\) with mass p write the conditional laws \(\mu,\nu\) of X,Z and consider
\[
 O_s=\sum_{x\in\Lambda}\min(1/K,p\mu_x\nu_x).
\]
The total overlap is at most \(1-P+\sum_{s\in B}O_s\) by the pointwise subadditivity of \(u\mapsto\min(c,u)\) for nonnegative u. Null states can be assigned zero overlap. No bound on a conditional TV is being used.

For \(a=\sqrt{Kp}\) put \(t_x=\min(1,a\sqrt{\mu_x\nu_x})\). By Cauchy–Schwarz \(\sum t_x\le a\). At fixed sum, the sum of squares is maximized when all entries but at most one are 0 or 1. Indeed any two fractional entries can transfer mass from the smaller to the larger until one is integral, which only increases the sum of squares. Since \(a\le\sqrt K\le K\), increasing entries to reach total a if necessary is allowed. Hence for \(m=\lfloor a\rfloor\)
\[
 KO_s=\sum t_x^2\le m+(a-m)^2 .
\]
The right hand side is convex as a function of \(z=a^2\) on each interval \([m^2,(m+1)^2]\), being \(m+m^2+z-2m\sqrt z\). At the integer squares \(z=v^2\) its value is v, no greater than \((z+j(j+1))/(2j+1)\) for every integer \(j\ge1\) since \((v-j)(v-j-1)\ge0\). Convexity on each piece gives the same bound everywhere. Thus
\[
 O_s\le\frac{p+j(j+1)/K}{2j+1},\qquad
 1-\delta\le 1-P+\frac{P+j(j+1)|B|/K}{2j+1}.
\]
Rearrangement proves
\[
 \Pr[S\in B]\le \left(1+\frac1{2j}\right)\delta+
                 \frac{j+1}{2}\frac{|B|}{K}.
\]
In particular at \(j=1\) the bound is \(|B|/K+3\delta/2\). Taking the minimum over j is permitted, because the finite inequality holds simultaneously for all j. If \(X=Z\) surely, the original one-loss bound \(|B|/K+\delta\) is stronger and follows immediately from conditional independence and deterministic agreement within every positive state.

Sharpness at coefficient one of \(|B|/K\) follows already for dyadic K. Take any integer \(2\le b\le\sqrt K\). A selected state of mass \(b^2/K\) gives independent uniform X and Z in a b-point subset. The remaining \(K-b^2\) states have mass \(1/K\) each and are perfectly matched on distinct endpoints outside that subset. The missing target mass and off-diagonal mass are both \((b^2-b)/K\). Thus the ratio \((P-1/K)/\delta=(b+1)/b\) attains 3/2 for \(b=2\). More generally equality holds when \(b=j\) or \(j+1\) within this range. At \(b=4\), \(P=16/K\) exceeds even \(2/K+\delta=14/K\). This last violation persists at negligible TV when K grows exponentially. The old one-state law \(\mu=\nu=(3,3,2)/8\) at \(K=8\) gives diagonal overlap \(5/16\) by clipping at \(1/8\), likewise violating \(2/K+\delta\).

For F2Q ordinary interior cuts one can lift each endpoint-pair example to the word space by choosing independent uniform subwords in the corresponding positive endpoint fibers on both sides, with the suffix endpoint the inverse of Z. On an ideal pair, the conditional word law agrees by the exact midpoint formula, and different pairs have disjoint support, so this preserves TV. This verifies the diagonal-observation interpretation. Sharpness is for product-state mixtures. It does not assert that a particular physical encoding of all machine configurations attains the best possible state length. Applying the inequality to actual streaming machines uses W2's separate proof of conditional independence at the measured one-way cut.
