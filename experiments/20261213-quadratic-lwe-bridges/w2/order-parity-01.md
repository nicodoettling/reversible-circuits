# F2Q-O v1 • parity refinement and exact finite test

This supplementary lemma strengthens [Section 1](proof-f2q-order-01.md), SHA-256 14badcb010e68af3ae9da3fa600459a254cff0878ba338206edb90457018622d. No modification to the original statement or proof. Use the same \(I,J,m,f,g,h,u,x,\Psi_h\) and letters v. Both I and J are nonempty.

**Claim.** \(U(E_{I,v})\le\Psi_h/2\). The factor \(1/2\) is sharp for this fixed set and fixed replacement inequality. Hence one may halve the first term in the adaptive-order bound of the frozen statement, leaving its TV charges unchanged.

**Proof.** The relative sign mask on J, the original xor the fixed replacement bits, is uniform on \(\{0,1\}^J\). Closure requires the mask to be even because the original sign parity is even. This costs \(1/2\). If \(g=0\) the split-column bound still applies for every sign pattern. If \(g\ge1\), for each full I column j, the final cyclic gap from its last occurrence to its first contains an occurrence of any chosen full J column. Its bit does not appear in the \(r-1\) nonwrapping interval tests for j. Consequently those tests remain jointly uniform conditional on even mask parity, by solving for this one unused bit. The per-column conditional probability of a constant relative parity is therefore unchanged, \(2^{1-r}\). The convexity argument in Section 1 applies with these conditional probabilities, proving the improvement. For \(d=2,\ I=C_0,\ J=C_1\) and every replacement letter \((0,0)\), there is no split column, only one full I column, and the full J column always satisfies its translation sum. Here \(u=1\), so every bound is an equality.

**Exact test formula.** Let \(N_v\) be the number of literal returns whose slots in J equal v, and let \(A_v\) count sign strings on I which, together with the signs of v, have even parity and satisfy all full J translation constraints using v. For each such sign choice all split and full I columns admit \(q^{t-m-f}\) choices of the missing raw entries in total. Each column meeting I forces precisely one entry with unit coefficient. Thus \(A_v=N_v/q^{t-m-f}\). Let \(C(z)\) count the full I columns whose prefix parities are constant relative to a mask z supported on J. This only uses the prefix xors of z in slot order.
\[
 |\Omega|\,U(E_{I,v})
   = A_v\sum_{\substack{z\in\{0,1\}^J\\z\ {\rm even}}}
            q^{d(r-1)-m}(2/q)^{f-C(z)} .
\]
Indeed each sign choice counted by \(A_v\) and each even mask specify a unique even original sign string. Given those signs, the split-column and doubling factors from Section 1 are exact, and the remaining conditions have already been imposed. This includes \(N_v=0\). The left hand count can independently be computed from direct literal returns by summing \(N'_a\) over all figures \((a,v)\) that are returns, where \(N'_a\) is the multiplicity of the I projection a among all literal returns. These two forms use different data and are a useful check on noncontiguous sets and composite moduli.

The refinement concerns the word-level inequality. It does not assert tightness of a union bound over all small states or all possible charged transcripts.
