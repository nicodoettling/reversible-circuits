# W1 checkpoint 06. C1 adaptive order, statement-only audit

13 Dec 2026 UTC 21:15. Binding [C1-order-statement-v1.md](../coordinator/C1-order-statement-v1.md), SHA-256 e0bb983624892d9400519f0f59867710b8858d488d2980a6968205dc6f3239f9, using [C1R-statement-v1.md](../coordinator/C1R-statement-v1.md), SHA-256 fab331015d76450de81b342271f33a208d489fafad6dd2f0551d4577675a493f. Same-lineage review. I have seen C1R, the general law, my endpoint and state results, and W3's related reports. I have not opened the C1-order proof. This report is an independent argument at statement scope, not a fully blind campaign review. No execution. The parent prompts follow verbatim.

> Please give a nonauthor check (new separate review file before your final) for coordinator/C1-order-statement-v1.md, once you have frozen your own test or argument I'll release proof for informed pass. No changes to your V2. Same mission and deadline. Thanks.

> Once your preliminary C1-order challenge is frozen, see coordinator/C1-order-proof-v1.md for informed review, SHA-256 78ef93597ff8eb96e8b97da9a018e618098ff6e29aab52b6a0eacca43260995a. Let me know if you find any mistake.

**Verdict.** The stated finite bound is **proved** in the stated channel model. It gives simultaneous \(\Omega(n)\) throughout every region \(h\ge c n\) for any fixed \(c>0\), including the midpoint. The sampler still has its space gap. Extending that asymptotic conclusion to every \(h\ge p\) is **refuted**, even with no help after the cut. In fact there are nearly uniform statistical machines with \(o(n)\) state at an adaptively ordered prescribed early cut \(p\le t=o(n)\). This does not refute the displayed inequality, which can be vacuous there. See section 4.

## 1. Prediction from the cut

Fix t publicly. Let P be the set of occupied slots, and v the vector of their signed A contributions in \(R^{ak}\). The label \(X=(P,v)\) need not be a public observable. Conditional on the entire cut history the future fair tape is iid, by the stopping-cylinder argument of [V2](proof-cut-01.md). This requires no independence of the *actual* past-to-future transcript from the history.

Fix a state z of the future machine and a particular fresh future tape. Feed any b-bit string as the received bits. Future queries, computational time, choices, and attempted writes are then determined. Include the label \((Q^c,-w)\) if the future produces \(L-t\) distinct valid slots Q and signed A sum w before requiring any more bits. Ignore impossible or nonterminating simulations. Include at most one label per string. On any actual continuation using at most b charged bits, its received transcript padded by arbitrary unused bits is one of these strings and yields its actual label. This uses precisely the stated known-width or self-delimiting decoding and lack of uncharged end signals. No efficiently executable enumeration is needed. The list has size at most \(2^b\). If the output is an identity then \(X=(Q^c,-w)\) since A is a commuting, independent data factor. This implication uses that every slot has one complete symbol, with no overwrite, erasure or omission. The order and timing of writes enter only through the specified channels.

For each z select at most \(2^b\) labels carrying the largest total mass of the joint past law \(\Pr[S=z,X=x]\). Any simulated list has at most that mass, because the future tape is independent of the past given z. Equivalently first average over the independent future tapes and then use the maximum over fixed lists. Any private randomness of a helper can be ignored in this bound since every possible short transcript is included. Union these fixed lists over the at most \(2^{s+1}-1\) states of length at most s. On summation the probability of success with small state and few received bits is bounded by the probability of the hidden label lying in this fixed union. The bound is an inequality of probabilities. The actual hidden label on a particular success need not lie in the maximizing lists.

Project to the public event E that *some* fixed listed pair \((P,v)\) has signed A sum v on slots P of the complete emitted word. The hidden-label event implies E regardless of order. Thus the original probability, allowing failures to close, is at most \(\Pr_U(E)+2\delta\). One loss pays for nonclosure, the other for E. Charging TV separately for each transcript or observing the actual writing sequence in E would be invalid.

## 2. Arbitrary fixed subsets

Extend F to words by choosing uniform valid coefficients conditional on each schedule. All such fibers are positive by [proof-law-01](proof-law-01.md) W. Its full-word TV to U is at most \(\zeta\) by Z and the common conditional kernels. Transfer E once. On a given schedule, A-class variables are independent under the signed zero-sum conditions, independently of everything else, including absent Y and the center condition. For each of the \(A_*=ak\) classes present on both P and \(P^c\), the A displacement on P is uniform, by one free entry on that side and a pivot on the other. On each remaining class this displacement must be zero. Thus with H classes absent from one side or the other the probability of any given v is at most \(q^{-A_*+H}\).

For j specified classes to have this defect, assign each one side on which it is missing, with at most \(2^j\) assignments. Each side contains at least \(h-p\) free positions. If \(j_1\) classes are required absent on P and \(j_2\) on its complement, independence of the two disjoint free sets bounds the probability by
\[
 e^{-2j_1(h-p)/p} e^{-2j_2(h-p)/p}=e^{-2j(h-p)/p}.
\]
Each A class occupies two distinct indices. The final row can only decrease this avoidance probability. Subset expansion gives \(\mathbb E_F q^H\le(1+2(q-1)e^{-2(h-p)/p})^{A_*}=\eta_h\). The union bound over the listed pairs thus proves exactly
\[
 \Pr[|S|\le s,\ \text{received bits}\le b]\le
 (2^{s+1}-1)2^b q^{-A_*}\eta_h+\zeta+2\delta.
\]
There is no union bound over all possible adaptive subsets. There is also no use of postselected independence or posterior avoidance estimates.

## 3. Asymptotic region, sampler and channels

With \(f=\lceil\log_2(k+1)\rceil,\ w=4f\), put \(n=\Theta(pf)\). If \(h\ge c n\) then \(2(h-p)/p\ge c' f\) for some \(c'>0\) eventually. Hence
\[
 q^{-A_*}\eta_h
 \le (2^{-4f}+2e^{-c'f})^{ak}=2^{-\Omega(n)} .
\]
Take \(s=b=\lfloor c'' n\rfloor\) for sufficiently small \(c''>0\). Sum over the polynomially many t in the indicated region. The entire sum remains negligible for quadratic L and negligible \(\delta\). This proves a simultaneous lower bound on \(|S|+\) received bits there, with overwhelming probability. For \(h\ge p(1+f^2)\), \(\eta_h=1+\mathrm{negl}\). At these cuts one can also bound the event with sum at most \(akw-f^2\) by a union over all possible allocations, because their number is polynomial. The original C1R and smaller variants do not need any assistance after the cut. Their order is legal and their observed law unchanged. Thus the gap survives in this enlarged model, at the same computational assumption. No conclusion for the signed rotation library is used.

The model must charge readback, end signaling, queries that retrieve history by changing future behavior through an uncharged channel, external coin positions consulted as history, and prior output used as an input. An uncharged old fair tape would defeat the result by replay, as in C1R. A sequence of nominally zero-bit replies followed by one answer whose index carries an arbitrary past message is another countermodel if end signals are free. The hypothesis on widths and all other signaling explicitly excludes it. Free future queries can carry arbitrary fresh information to the helper without evading the list bound.

## 4. Counterexample to the overly broad simultaneous region

Choose a predetermined efficiently specified \(p\le t=o(n)\), for instance \(t=p\). The following direct statistical sampler has **zero** received bits and \(o(n)\) readable state just after write t on every tape, with larger memory allowed earlier and later. It has negligible word TV at quadratic lengths and returns on every tape. This is a mathematical attack on an extension only, with no attack on the finite claim or the midpoint gap.

Set
\[
 d=\max(1,\lfloor pf/t\rfloor),\qquad
 W=\lceil p/d\rceil,\quad A_0=\lceil ak/d\rceil,\qquad
 R_0=16fd.
\]
Eventually \(d\to\infty\), \(d\le f\) and \(R_0+2\le r\). Use a deterministic increasing zero-coefficient return at any smaller parameters for which \(R_0+2>r\) or the required number of slots is unavailable. The candidates are the first W columns of the first \(R_0\) rows. Their number C satisfies \(16pf\le C\le32pf\). The marked indices are the two signs of each of the first \(A_0\) A classes.

First use ideal digits. Generate the candidate free indices iid uniform modulo p. Mark a slot when its index belongs to the designated set. The marked count Y has mean
\[
 \mu=C\,2A_0/p\ \ge\ (32/7)pf/d\ \ge\ (32/7)t
\]
eventually, by \(p\le7ak\) and \(d\le pf/t\). Since \(\mathbb E e^{-Y}\le\exp(-(1-e^{-1})\mu)\), the probability \(Y<t\) is at most \(\exp(t-(1-e^{-1})\mu)\), negligible. If this happens before any output use the deterministic return. Otherwise print the first t marked positions P in row-major candidate order, with fresh iid raw coefficients. Retain the combinatorial rank of the t-subset P among the C candidates, the index sums of only the W active columns and the signed sums of only the \(A_0\) active A classes. All other past work can be erased before committing the t-th output, keeping a single buffered position and symbol if needed. No past values are available through the output device. The retained rank requires
\[
 \left\lceil\log_2\binom Ct\right\rceil\le1+t\log_2(e C/t)=o(n)
\]
since \(C=O(n)\) and \(t=o(n)\). The sums cost \(O((W+A_0)\log(k+1))=o(n)\). Ordinary finite control and counters, including any needed tape head position, contribute \(O(\log(k+L))\) bits. A branch bit suffices to continue a deterministic fallback. Lexicographic ranking and unranking use ordinary binomial integer arithmetic in polynomial space and time before and after the cut.

From the rank recover P. At each unprinted candidate before the last mark in P, independently generate a uniform index outside the marked set. Every other unprinted free position receives an independent uniform index in all p possibilities. This is the exact conditional law of the unprinted free indices given P and all its printed values, since the event specifying the first t marks is precisely a product of marked and unmarked restrictions through the t-th success. Choose J independently and solve the final row using the retained column sums. The last \(r-1-R_0\) entire free rows remain independent, so failure of complete class coverage among unprinted slots has probability at most \(M e^{-(r-1-R_0)}\). On success, use uniform free raw coefficients and one pivot in the unprinted part of each class. A entries already printed affect the solution only through their retained signed sums. The other classes were never printed and entirely determine the center. Emit every remaining position once. On failure replace all unprinted indices by zero except an unused complete free row in increasing order and the final row solving the clock from the retained column sums. Set all new coefficients to zero except the positive A occurrences of that increasing row, with the negatives of the retained sums. This always closes, with no dependence on the discarded details.

To see the target law, start from F and compare to completing its schedule by uniform valid raw coefficients. On enough marks and complete unprinted coverage, the first t printed coefficients are independent uniform free variables since every class has an unprinted pivot. The conditional redrawing just described gives exactly the same joint ideal law on this event. Charge the two failure probabilities before any conditioning, plus the single \(\zeta\) transfer to U. A strict finite-bit implementation reduces independent \(u+k+\lceil\log_2(L+1)\rceil+8\)-bit fields modulo the requested alphabet size, \(u=\lceil\log_2 p\rceil\). Use a deterministic list of the complementary indices for restricted draws. The total additional error is negligible by sequential coupling over at most \(2L+1\) draws, at cost at most \(2^{-k-\lceil\log_2(L+1)\rceil-8}\) each. All conditional branches are defined on every tape and there is no clipping of inadmissible failures. The program can erase all surplus retained storage before its cut. The use of larger storage outside this cut is permitted by a pointwise tradeoff assertion.

This example explains why even correct whole-word near-uniformity need not force large state at the earlier cut t=p in the adaptive-order model. If the order must be literal and sequential the same early cut has the strong C1R lower bound. If a counterexample is requested only to the too-broad extrapolation, the single sequence \(t=p\) suffices.
