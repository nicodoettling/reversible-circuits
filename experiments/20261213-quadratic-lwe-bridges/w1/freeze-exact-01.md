# W1 frozen extension E1

The definitions and conventions of [L1](freeze-law-01.md) apply unchanged. Separate expected-time statistical reference for \(r\ge1\). This extension has no cryptographic or resource separation claim. It need not terminate on every infinite tape.

Set \(m=(r-1)p\), \(H=M-d\), \(H_0\) the missing class count in the first m positions. Interpret \(0^0=1\). Draw \(u\in[0,M-1],v\in\{0,1\}\) with weights
\[
 \binom{M-1}{u}(q-1)^{u+v}(p-2u-v)^m.
\]
Exclude u uniformly chosen noncentral classes and, for \(v=1\), Y. Draw m independent indices uniformly avoiding these classes. Choose independent \(J\in\mathbb Z/p\) and complete the last row as in L1. Continue with probability \(q^{H-H_0}\). If Y occurs solve class pivots as in L1 on the present classes. Otherwise draw uniformly from the linearly closed assignments on those classes by the same noncentral pivot method and require center zero. On either rejection restart the entire independent trial. Generate uniform integer draws by rejection of out-of-range fair-bit batches.

The proposed output law is exactly U. The mean number of schedule proposals is \(\mathbb E_F[q^{H_0}]/\mathbb E_F[W/q^{L-M}]\), at most \((1+(q-1)e^{-(r-1)})^M\) if \(W\ge q^{L-M}\) holds. This implies expected polynomial bit time in k,n,L in the production quadratic regime. No polynomial mean at arbitrary small r is claimed. Check zero-length separately as the deterministic empty word. First falsifiers are direct small-mask probabilities including \(m=0\), Y absent, all classes absent in the free rows, the zero-rank branch, and character orders at \(q=4\).
