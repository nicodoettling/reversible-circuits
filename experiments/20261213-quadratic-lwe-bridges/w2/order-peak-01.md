# F2Q-O v1 • near-full peak at the cut with one untouched column

**Proved by the author** under [F2Q-O](freeze-f2q-order-01.md). This corollary uses [the adaptive word-event proof](proof-f2q-order-01.md), SHA-256 14badcb010e68af3ae9da3fa600459a254cff0878ba338206edb90457018622d, and [the parity refinement](order-parity-01.md), SHA-256 4e1bd1b75d5eb856a21a623faa4a87ab9df43671649b31835ed440a176e7a09c. No change to those proofs or to the earlier role report.

Suppose \(d\ge2,\ r\ge2\). At the cut after t writes, let \(G_t\) be the number of columns \(C_j\) with no slot written yet. For any \(0<t<L\) and nonnegative integers s,b the stronger event satisfies
\[
 \Pr[G_t=1,\ |S_t|\le s,\ B_t\le b]
 \le (2^{s+1}-1)2^b\Lambda+2\delta,\qquad
 \Lambda=\tfrac12\left[(2/q)^{d-1}(1-2^{1-r})+2^{1-r}\right].             \tag{P}
\]
Here \(S_t\) is the state at that cut. \(B_t\) charges all information received from the past after that cut in the supplementary communication model and is zero for a plain one-way writer. As before reduce \(2\delta\) to \(\delta\) for exact closure.

Indeed, in Section 2's averaging step at fixed t,z, maximize jointly over success of closure, the response threshold **and** \(G_t=1\) on the past. This is a restriction on past histories, not extra knowledge or an additional input for the future machine. For the selected tape retain only terminal paths consistent with some such past. Every resulting past set I has exactly one untouched column, so \(g=1\) and \(m+f=d-1\). These identities follow from the terminal path itself since J is its exact complementary set of slots. By the conditional split and full-column calculation in Section 1 with the parity factor, each replacement event has U-mass at most
\[
 \tfrac12 q^{-m}\big[(2/q)^f(1-2^{1-r})+2^{1-r}\big]\le\Lambda.
\]
Use the same single union of word events and two TV charges as in Section 2. In particular no TV comparison is made on \(G_t\) itself, which is hidden from the observer. This proves (P).

In a single run charged at each cut as stated, \(G_0=d,\ G_L=0\) and each write decreases \(G_t\) by zero or one. Therefore there exists a cut with \(G_t=1\) on every tape. The cut is allowed to be random. A union over deterministic t and over all threshold splits \(s=0,\ldots,z_*,\ b=z_*-s\) gives the finite bound
\[
 \Pr\big[\exists\,t:\ G_t=1,\ |S_t|+B_t\le z_*\big]
 \le (L-1)(z_*+1)\big[2^{z_*+1}\Lambda+2\delta\big].
\]
The statement for several cuts requires the interface and charges at each such cut in the same execution. In the absence of postcut help this is automatic. This argument neither conditions the ideal on a hidden schedule nor lets a random cut serve as advice.

In production with \(d=k^4,\ w=\lceil\log_2(4k)\rceil,\ q=2^w,\ n=dw\), polynomial r in a fixed positive quadratic band has \(r=\Theta(dw^2)\). Choose
\[
 z_*=(w-1)(d-1)-\lfloor\log_2 k\rfloor^2
     = n-d-w+1-\lfloor\log_2 k\rfloor^2=n-o(n).
\]
For large k the threshold is nonnegative, the first term after the unions is negligible since \(r\gg n\), and the TV term is negligible for negligible \(\delta\). Thus every negligible-TV competitor needs **at least \(n-o(n)\) peak bits with overwhelming probability**, or that much state plus subsequent help at a cut with one untouched column. This improves the midpoint result for peak space. It makes no claim that an arbitrary fixed cut always has this stronger threshold.

The earlier exact U sequential comparator achieves \(n+O(\log(k+L))\) live bits in a packed representation and is legal also in the arbitrary-order model. This establishes the leading asymptotic constant for statistical peak space at quadratic length. The lower bound tolerates nonidentity mistakes and all adaptive slot permutations in the stated observation model. The short-r counterexample in Section 4 remains valid, since the \(2^{1-r}\) term in (P) then need not beat the state exponent.
