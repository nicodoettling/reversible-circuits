# C1P-L v1 • statement-only challenge on the cost of matching either word law

For this secondary comparison use the private, static cell interface of [C1P v1](../coordinator/C1P-statement-v1.md) as amended in [C1P v2](../coordinator/C1P-statement-v2.md), all independent-tape restrictions included. Status and proof withheld. Permitted mathematical inputs are the following definitions, elementary finite probability, arithmetic, linear algebra and the good-schedule coordinates in the two statements. Determine whether the finite claims and their applications hold, including for errors, repetitions, private stopping and missing schedules.

Let q be an integer at least two. The first party chooses a public header P, a static array of \(D\ge1\) cells each in \(\mathbb Z_q\), and a vector \(B\). The second, with an independent tape and given P, adaptively reads cells and chooses \(X,Y\). Charge every address, including repetitions, as one read. No other communication or history. The header range is finite, split into Good and Bad, with a vector dimension \(\rho(P)\ge1\) at each good P. On Good the projected outputs are \((P,B,X,Y)\) with \(B,X\in\mathbb Z_q^{\rho(P)}\), \(Y\in\mathbb Z_q\). On Bad one may project to a single exceptional marker. Tapes can be private arbitrary random variables, protocols terminate and T counts the reads. The projected competitor law is within TV \(\delta\) of a target law \(\Pi\). No hardness or correctness premise for the competitor.

Write \(\gamma_\Pi=\Pi(\mathrm{Bad})\), \(\lambda_P=\Pi(P)\), \(H_P=q^{\rho(P)}\). For each positive good P assume \(\Pi[Y=BX\mid P]=1\) and
\[
  \max_{b,x}\Pi[B=b,X=x\mid P]\le \alpha_P/H_P .
\]
No further product premise on the target. For null good headers use \(\alpha_P=0\). For \(t\ge0\) integer, put \(K=(Dq)^t,\ A_*=\sum_{P\ {\rm good}}\lambda_P\alpha_P\) and \(S=\Pr[T\le t,P\text{ good}]\).

## Finite and asymptotic claims

1. \(S\le2\delta+\sqrt{S K A_*}\) and \(\Pr[T\le t]\le\gamma_\Pi+4\delta+K A_*\). Check the zero-read case and whether the coefficient on \(K A_*\) can decrease uniformly.
2. Applied to complete literal words in C1P v2, take \(\delta\) to be TV from either (a) U or (b) the **actual** noisy word law specified in that statement, including implemented dyadic digits and its fallback. In (a) one may take \(A_*\le q^{-R_0}\). In (b) one may take \(A_*\le(h+1)^{-R_0/2}\) and \(\gamma_\Pi\le\beta+2^{-k-8}\), where \(\beta=F[\mathrm{Bad}]\), \(h=f^2\), \(f=\lceil\log_2(k+1)\rceil\), and \(R_0\) and all other parameters are those of C1P.
3. At lengths in a fixed positive quadratic band with polynomial storage and negligible TV, every competitor in that model requires respectively \(\Omega(ar)\) and \(\Omega(ar\log\log k/\log k)\) reads with overwhelming probability. In (b) the implemented noisy scheme attains the latter order as a worst-case upper bound. These are unconditional statistical comparisons to the specified target. No lower bound is asserted against arbitrary computationally indistinguishable competitors, or on preprocessing, space or total runtime.
