# O1. A strict one-way statistical control for C1

13 Dec 2026 UTC. Author proof of [freeze-stream-01](freeze-stream-01.md) for [c1_stat_stream_v1.py](c1_stat_stream_v1.py). **Proved** at author scope. Internal review is provisional. No computational assumption, rewindable coin access or read access to past output. Only the complete literal word and public parameters are disclosed. The claims concern polynomially bounded lengths. No conclusion about a cryptographic sampler follows from this control alone.

## O1a. Inputs and state

Use [L1](freeze-law-01.md) and [proof-law-01](proof-law-01.md) G, C, W and Z. Briefly \(a=k^2,\ p=2ak+4a+1,\ f=\lceil\log_2(k+1)\rceil,\ w=4f,\ q=2^w,\ M=ak+2a+1,\ N=p^p q^{ak+a+1},\ n=\lceil\log_2 N\rceil\) at positive integer k. Indices \(0,\ldots,p-1\) select the signed data lists A+, A−, B+, X+, B−, X−, Y. The last type has negative central sign. Other types are merged in classes ignoring signs. Every raw coefficient is in \(\{0,\ldots,q-1\}\). Products act rightmost first. The target U is uniform on every literal length-L identity over this alphabet. Feasible integer lengths are precisely \(L=rp\) with \(r\ge0\). Empty output at zero is exact. Reject invalid lengths. For positive r use
\[
 t=\min(r,1+f^2),\quad u=\lceil\log_2 p\rceil,\quad b=tu,\quad
 \kappa=k+\lceil\log_2(L+1)\rceil+8,\quad
 h=L-tp,\quad m=L-p.
\]
Let F be uniform on clock-valid schedules of indices. F is given by independent uniform J and first m indices modulo p, and the last p indices are forced by column sums \(S_j=J+rj\bmod p\). Column j contains positions congruent to j modulo p starting at position zero. The term r always counts *all* rows, including in the tail algorithm.

First analyze ideal uniform digits. Emit the first h indices as drawn and accompany each with an independent uniform coefficient. Track the residual column targets \(T_j=J+rj-\sum_{\ell<h,\ \ell\equiv j}i_\ell\bmod p\). For the data endpoint \((U_A,X,B,y)\), appending an X coefficient c of sign s in coordinate d increments \(X_d\) by sc and y by \(B_dsc\), in \(\mathbb Z/q\). A and B update their own displacements only. Y subtracts c from y. This is the exact forward update of already emitted products by the law in G. The prefix endpoint and T suffice for both branches below. Since h is divisible by p, local column numbers in the unprinted tail are unchanged.

Use the remaining \((t-1)p\) free indices and T to generate the last t rows, retaining a summary. For each of the ak A classes keep its last local position and the actual index there. Keep all non-A positions with their indices, in chronological order, subject to a cap \(4p\). The bad event is overflow or a missing class among the M classes in the tail. Even after overflow the first pass consumes all its free indices. There is no need to store the tail string. All recorded data are computed before printing any tail letter.

## O1b. Unconditional validity of fallback

If \(t=1\), then \(r=1\). The forced one-row schedule is a rotation of the increasing list, with every class present and fewer than \(4p\) non-A positions. The bad event is impossible. Otherwise \(t\ge2\). For a bad summary the correction has first tail row indices \(0,\ldots,p-1\), middle \(t-2\) rows all zero indices and last row indices \(T_j-j\bmod p\). Thus every column meets its residual sum. All coefficients are zero except in the first tail row. At each positive A, B and X index take the negative corresponding prefix displacement. All these coordinates close. Every B+ occurs before every X+, so at the X+ positions the running B is already zero. The new X shifts therefore have no effect on the existing center, which the single Y coefficient cancels by taking c equal to the prefix center y. No other data action affects this argument. Exactly L symbols have been emitted even on this branch, without changing any prefix symbol. This correction can use the unchanged prefix data read-only.

## O1c. Conditional law after a successful summary

Fix any positive-probability J, prefix with coefficients and successful summary in the ideal digit experiment. At this stage every tail schedule satisfying the residual sums is equally likely before conditioning on the summary. Indeed, the first \(t-1\) rows are free and the last is determined. Each solution has exactly one such free tuple. Given this summary, the compatible tail schedules are precisely the solutions of all three requirements below.

1. Recorded positions have the indicated indices, including the recorded signs.
2. Every other position z has an A index from a class whose recorded last position is strictly greater than z.
3. Each column j sums to \(T_j\) modulo p.

Necessity follows because all non-A indices and the last A of each class were recorded. For sufficiency, any such assignment maintains every recorded last A and creates no extra non-A positions. It reproduces all summary fields and the successful status exactly. This argument uses the realized summary, and never divides by a zero-probability success event. Conditional on it, the allowed index sets are now fixed at each position. The constraint set is a Cartesian product over columns. Hence the conditional tail law factors into independent uniform solutions in these column sets. At a partially revealed interleaving of columns, fixing the revealed symbols' indices restricts each corresponding factor and preserves this reasoning on nonempty fibers.

The last A, B, X and Y occurrences in this tail give one full pivot set. On this fixed schedule the uniform return law gives each tuple of \(L-M\) raw nonpivot values mass \(q^{-(L-M)}\), by the bijection in W. This includes the h printed prefix values. In particular every prefix choice of coefficients extends in exactly \(q^{tp-M}\) ways. The non-A coefficients in the tail can be solved from the recorded non-A sequence and the prefix endpoint before resampling the remaining A indices. Draw independent uniform nonpivot coefficients, forcing the last B and X in each class to cancel its current signed displacement. Keep the last Y provisionally zero. With the whole non-A sequence processed set this Y coefficient equal to the computed center. Y contributes by subtraction and no X or B update depends on y, so this is correct even if this Y precedes the final B or X. Chronological order of the non-A records is used by the implementation. A entries commute with this whole calculation.

For the A entries draw independent uniform nonpivot coefficients as they are printed. At a recorded last A use its sign s and current A displacement d to set \(c=-sd\bmod q\). No later entry can touch this class. Thus the sampler need retain only the A sums and the already computed non-A tail coefficients. With exact conditional index transitions, this joint procedure has precisely the law of completing the originally drawn F schedule on the success event with independent uniform nonpivots. In detail, the recorded non-A values are functions of fresh coins, prefix and summary alone. Each past A output uses only indices already exposed, the same summary and independent nonpivot coins. Given all these histories the next exact index transition still has the unrestricted uniform suffix count ratio within its column. Equivalently, preassign the nonpivot coins for each complete compatible schedule and then sum out the unused suffix. The index sampler does not inspect these coins. There is no postselection on the coefficient values.

## O1d. Counting and selecting a next index in linear space

At a query position and residual sum, subtract all still fixed indices of this column and list its unknown positions. For zero unknowns the count is the indicator that the residual is zero. For one it is the indicator that the residual index is allowed. For the other cases use the recurrence in \(\mathbb Z/p\) with allowed sets \(A_j\) in order in this column,
\[
 D_0(v)=1_{\{v=0\}},\qquad D_{j+1}(v)=\sum_{i\in A_j}D_j(v-i).
\]
Here \(D_j\) counts assignments to j unknown positions, by splitting at the last assigned index. The requested scalar is the final D at the adjusted sum. The scalar is between 0 and \(p^t<2^b\) since p is odd and greater than one. The naive table of p full counts need not be held.

Set \(V=4(b+1)\). Enumerate primes \(\ell\le V\) by trial division and use the largest power of each \(\ell\) at most V as a modulus. These are pairwise coprime. Their full product equals \(\operatorname{lcm}(1,\ldots,V)\) and exceeds \(2^b\). For a direct proof, \(v_\ell(d!)=\sum_{i\ge1}\lfloor d/\ell^i\rfloor\) by counting multiples. The valuation of \(\binom Vj\) is a sum of at most \(\lfloor\log_\ell V\rfloor\) nonzero terms, each equal to one, by taking differences of the three factorial floor sums. Hence every \(\binom Vj\) divides this lcm. Summing these binomial coefficients gives \(2^V\le(V+1)\operatorname{lcm}(1,\ldots,V)\), and \(2^{V-b}>V+1\) for \(b\ge1\). No prime distribution estimate is needed.

Stop when the partial product first exceeds \(2^b\). Recompute the DP modulo each selected modulus with two length-p residue vectors, retaining just the result at the requested sum. Given the recovered scalar modulo product P, represented by \(0\le x<P\), try \(x+Pd\) for digits \(0\le d<v\) modulo the next modulus v. Exactly one yields the new residue since \(\gcd(P,v)=1\). It is already in \([0,Pv)\). Start with \(P=1,x=0\). Final reconstruction is exact by the strict scalar bound, and the product is at most \(2^b V\). These moduli have no required relation to p or q.

At any reached unrecorded position, let C be the exact count in the current column from this position onward. It is positive initially because the summary arose from an actual solution. For each allowed i in ascending order, query the count \(C_i\) beginning one row later with residual sum reduced by i. Then \(\sum_i C_i=C\). Choose the first interval containing the rank, with interval lengths \(C_i\), and discard the residual rank. Using a uniform integer in \([0,C)\) gives the correct conditional ratio \(C_i/C\). Taking instead \(\lfloor Cx/2^{b+\kappa}\rfloor\) with \(0\le x<2^{b+\kappa}\) gives a legal rank on every tape, including both extremes and \(C=1\). Zero-count steps can never be chosen. Every chosen step leaves a positive completion count. Fixed positions are shared by all remaining solutions, so stepping through them is also safe. By induction every column ends with residual zero. Parts b and c then ensure a literal identity on every tape.

## O1e. Exact tape law, statistical error and repeated calls

In the actual algorithm let \(D=2^{u+\kappa}\). The \(m+1\) digits (J, free indices) are reduced modulo p from independent uniform integers in \([0,D)\). Thus their joint mass at a tuple z is
\[
 \prod_{\nu=0}^m \lambda(z_\nu),\qquad
 \lambda(i)=\frac{1+\lfloor(D-1-i)/p\rfloor}{D},\quad 0\le i<p.
\]
The fallback probability is the sum of these masses over tuples with a bad summary. Prefix coefficient choices are independent and cannot trigger fallback. Conditional on any reached history, at a step with counts \(C_i\), lower interval endpoints \(a_i=\sum_{j<i}C_j\), and \(R=2^{b+\kappa}\), the actual probability of i is
\[
 \frac{\lceil R(a_i+C_i)/C\rceil-\lceil R a_i/C\rceil}{R}.
\]
All free coefficient draws are exact uniform w-bit values. The actual law sums over original free tuples with their masses, prefix and nonpivot raw draws, and the above chronological transitions, or uses the deterministic correction after the prefix on a bad tuple. In particular the discarded A entries need not themselves be uniform conditional on a successful summary in the finite-precision experiment.

On a bad tuple the bit count is \((m+1)(u+\kappa)+hw\). On a good tuple with H unrecorded A positions it is
\[
 (m+1)(u+\kappa)+(L-M)w+H(b+\kappa),\qquad 0\le H\le tp.
\]
An ignored rank at \(C=1\) is included. Each reached finite history of the one-way fair tape leaves its unread suffix iid fair, as can be seen by conditioning on each particular consumed finite string. These counts include all draws. There is no retry or rereading.

For total variation, first consider the ideal algorithm with F and exact column ratios. Write
\[
 \alpha=(4a+1)/p,\qquad
 \zeta=(1+(q-1)e^{-(r-1)})^M-1 .
\]
By Z the U schedule and F have TV at most \(\zeta\). Couple them before seeing a summary. On matches with good summary use the same uniform completion on the originally drawn F schedule and the U schedule. Part c establishes equality in law of this ideal procedure with summary resampling on that branch. On unmatched schedules or bad F schedules charge the whole probability of the event. In particular there is no need to bound the U probability of a bad summary by an unweighted estimate.

Under F the \(s=(t-1)p\) free tail positions are iid uniform. Omitting any specified class from the whole tail requires it absent from these s positions, of probability at most \(e^{-s/p}\). Union over M classes. Overflow of the \(4p\) cap requires more than \(3p\) free non-A positions, since the forced row contributes at most p. The free indicators are independent with probability \(\alpha\). For \(s\ge3p\), union over subsets of \(3p\) free positions gives an upper bound
\[
 \binom{s}{3p}\alpha^{3p}\le(e(t-1)\alpha/3)^{3p}.
\]
This follows from \(\binom{s}{j}x^j\le(1+x)^s\le e^{sx}\) at \(x=j/s\). For \(s<3p\) overflow is impossible. Truncate the bound at one. Both omission and overflow were estimated before selecting any successful summaries.

Finally each reduced digit is within \(p/D\le2^{-\kappa}\) of uniform in TV, since each mass differs by at most \(1/D\). The rounded rank law differs from its uniform rank law by at most \(C/R\le2^{-\kappa}\), using the same rounding bound on preimage sizes. Selection of i cannot enlarge this distance. Couple reduced digits to ideal digits first, preserving the prefix coefficient draws on matches. Conditional on identical reached histories, couple ranks one at a time and use identical nonpivot values. Count only the first discrepancy. No estimate on the conditional density of the initial digits after a summary is needed. There are exactly \(m+1\) digit draws and at most tp rank draws, giving loss at most
\[
 (m+1+tp)2^{-\kappa}\le2L\,2^{-\kappa}\le 2^{-k-7}.
\]
This is a chronological coupling bound. CP-1 in [proof-law-01](proof-law-01.md) rules out replacing it by multiplication of selected marginal probabilities. Combining gives
\[
 d_{\mathrm{TV}}(\mathrm{O1},U)\le
 \zeta+M e^{-(t-1)}+\min(1,(e(t-1)\alpha/3)^{3p})+2^{-k-7}.
\]
Throughout every fixed band of positive quadratic lengths \(r=\Theta(k^3 f^2)\), eventually \(t=1+f^2\), and \(\alpha=O(1/k)\). Therefore the displayed loss is negligible in k, including the primary rounded length. For general short lengths the bound can be vacuous. In particular fallback may have appreciable probability at small k. Independent couplings for Q fresh calls give at most Q times this bound by a union bound, also after any common postprocessing or stopping at a cap of Q. No claim concerns disclosure of auxiliary state.

## O1f. Peak state and worst-case time

Use a uniform bit machine with public k and optionally L, with only left-to-right irrevocable access to write complete symbols and one-way fresh bits on demand. No advice, uncharged read-only precomputation, communication, returned output, externally stored state or time oracle is used. Compute production parameters as integers. Exact N by repeated schoolbook multiplications, then \(n=\operatorname{bitlength}(N-1)\) and \(L=p\lceil n^2/p\rceil\) if needed, uses \(O(n)\) bits and polynomial bit time. The larger parameter workspace can be reused.

For polynomially bounded L each index, position, address, iteration counter and coefficient has \(O(\log(k+1))\) bits. A constant number of length-p arrays for T, residuals, displacements, last A positions and signs, and all non-A indices, coefficients and metadata including \(4p\) capacity fit \(O(p\log(k+1))=O(n)\) bits. The two DP vectors take \(O(p\log(V+1))\) bits as packed residues or \(O(p\log(k+1))\) with ordinary addresses. One column list has at most t positions. The selected moduli cost \(O(V\log(V+1))\) bits. Reconstructed counts, products, ranks and the largest coin draws cost \(O(b+\kappa+\log(V+1))\) bits at a time, including temporary arithmetic with schoolbook multiplication and division. Here \(b,V=O(f^3)\) and \(\kappa=O(k+\log(L+1))\). There are only constantly many nested loop levels. The program can replace dictionaries and sets by ordered lists and scanning with an explicit length field, preserving the chronological non-A traversal and charging control and scratch bits. Thus no allocation of \(tp\) indices is needed. A test harness collecting output or generating seeded fixtures is separate from the machine.

There are at most \(tp(p+1)\) scalar count queries. Each costs \(O(t+V(tp^2+V))\) arithmetic and indexed-table operations by direct DP, including residue reconstruction and trial digits. Trial division for the moduli adds \(O(V^2)\) such operations. Remaining steps take polynomially many bounded loops over indices, positions, classes and input bits. Even replacing each arithmetic and indexed operation by \(O(n^2)\) bit steps using scans, schoolbook arithmetic and bounded counters gives a strict polynomial in k, n and L in the stated regime. This is a space control. No small leading constant, near-linear time, or runtime separation is asserted.

## Dependencies and falsifiers

G, C, W and Z in [proof-law-01](proof-law-01.md) are the only mathematical inputs from L1. The proof uses no external prime theorem and no LWE premise. The capacity test and missing-class criterion are both necessary for this implementation's declared branch contract. Count-query changes, a different summary or threshold, hidden access to the emitted prefix, variable precision, a different chronology or a change to the alphabet would reopen the associated conclusions. The matching statistical space order follows only in conjunction with a separately audited lower bound for the same model. The rejected v1 test tape is retained in [checkpoint-04](checkpoint-04.md). See [evidence-stream-01](evidence-stream-01.md) for the corrected tests and limits.
