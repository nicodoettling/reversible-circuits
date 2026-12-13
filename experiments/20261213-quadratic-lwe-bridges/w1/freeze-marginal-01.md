# W1 frozen extension V1

Use the L1 definitions, for r≥1. Put \(Z_r=\mathbb E_F[W/q^{L-M}]\), \(\zeta(s)=(1+(q-1)e^{-s/p})^M-1\), \(\beta(s)=\min(1,M e^{-s/p})\) for \(s\ge0\). Proposed bounds, including at the boundary when the constants can be vacuous.

* For any h fixed positions leaving at least one unused position in each clock residue, and every assignment of h literal symbols to them, write \(s=L-p-h\). The likelihood ratio of their joint U law to iid alphabet symbols lies in
\[
 [(1-\beta(s))/Z_r,\ (1+\zeta(s))/Z_r].
\]
The TV distance is at most \(\beta(s)+\zeta(L-p)\).
* For \(p\le h\le L-p\), compare the h-prefix endpoint under U with the uniform distribution on the \(p^{p-1}q^M\) group elements with clock exponent \(h\bmod p\). Their TV is at most \(\beta(L-p-h)+\zeta(L-p)+\beta(h)\). Both errors are negligible for midpoint cuts at quadratic length.
* Let \(D=p^{1-p}q^{-M}\). The aligned all-block closure probability is \(D^{r-1}/Z_r\), and the analogous event up to cyclic rotation has probability at most \(pD^{r-1}/Z_r\). A fixed p-window closes with probability \(D Z_{r-1}/Z_r\) when r≥2, between \(D/q^M\) and \(p^{1-p}\). In particular all polynomially many windows can be tested for closure. Extrapolating the much stronger aligned bound \(q^{-(r-1)ak}\) to one fixed window fails as r grows.
* First falsifiers are a fully fixed residue preventing clock completion, a suffix missing Y, two equal or unequal offsets, and arbitrary single-window closure at the quadratic length. V1 strengthens L1 without changing its statistical program.
