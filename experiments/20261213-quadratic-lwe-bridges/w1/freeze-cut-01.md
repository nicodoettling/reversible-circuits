# W1 supplementary cut bound V2, statement only

13 Dec 2026 UTC. This is a separate strengthening of [V1](freeze-marginal-01.md), not a premise of the primary GQ claims. Use [L1](freeze-law-01.md) and its definitions unchanged. Fix \(r\ge1,L=rp,\ K=p^{p-1}q^M=Nq^a/p,\ s_t=t-p\), and v1 notation \(Z_r,\beta,\zeta\). For integer \(t\ge p\) let \(C_t(g)\) count length-t literal words with endpoint g of exponent \(t\bmod p\). Claim
\[
 1-\beta(s_t)\ \le\ \frac{K C_t(g)}{(pq)^t}\ \le\ 1+\zeta(s_t)
\]
for every such g. At a cut \(p\le t\le L-p\), multiply the two bounds for t and \(L-t\) and divide by \(Z_r\) to bound the U midpoint likelihood ratio against the uniform law on all K endpoints of that exponent.

In the one-way fair input, write-only complete-symbol output model of [O1](freeze-stream-01.md), let S comprise all charged readable state after t outputs, and B be a finite set of possible values. For any law of emitted length-L words within TV \(\delta\) of U, even allowing identity errors, claim for all positive integers j
\[
 \Pr[S\in B]\le \Big(1+\frac1{2j}\Big)\delta+
 \frac{j+1}{2}\frac{|B|}{K}\frac{(1+\zeta(s_t))(1+\zeta(s_{L-t}))}{Z_r}.
\]
Thus throughout and simultaneously over \(p(1+f^2)\le t\le L-p(1+f^2)\) for positive quadratic bands, negligible TV forces more than \(\lfloor\log_2 K\rfloor-f^2\) bits with overwhelming probability in any injective binary encoding of state. Here \(f=\lceil\log_2(k+1)\rceil\). No time lower bound or reversible-gate count follows.

First falsifiers. The h=p clock restriction need not cover every prescribed data endpoint. h<p does not have a pivot in every clock column. The U distribution need not be uniform on its reachable endpoints at an arbitrary cut. The coefficient-one statistical error can fail for approximate product mixtures as in [proof-state-01](proof-state-01.md). Check that a K-point nonuniform diagonal target is handled by its maximum atom and no lower bound for individual positive states is assumed.
