# W1 supplementary profile 3. Attainment at a prescribed late cut

13 Dec 2026 UTC. Separate analytic result for [freeze-order-profile-01](freeze-order-profile-01.md), SHA-256 5eab25ab8c623de94787f9d522bd8f6fd532399f0de741cb8523c570deb0d632, statement 3 only. **Proved** by author, pending nonauthor review. No execution or implementation claim. No part of the main GQ, O2 or profiles 1 and 2 depends on this proof.

## Model and objective

Use [L1](freeze-law-01.md), [proof-law-01](proof-law-01.md) G, C, W and Z, and the final-slot write interface of [O2](../coordinator/C1-order-statement-v1.md). Each of the L literal symbols is printed once into its own slot. Only the complete word in slot order and the public parameters are observed. There is no readback or retrospective assistance. Mutable bits including coins, heads, any resumption control and computation buffers are charged at the cut. The machine may use larger polynomial state before or after it. Inputs are k and the same public feasible L in a fixed positive quadratic band. A predetermined polynomial-time function of these inputs gives \(p\le h=o(n)\). The cut is after exactly \(t=L-h\) writes, on every tape.

The goal is \(O(h\log_2(e n/h))\) charged bits at this cut, with a uniform strict polynomial bit-time algorithm returning a length-L identity on every tape and having negligible full-word TV. It does not aim for this cost at every cut of one program.

## Design

Throughout \(r=L/p,\ f=\lceil\log_2(k+1)\rceil,\ A_*=ak,\ q=2^{4f}\). Set
\[
 d=\max(1,\lfloor pf/h\rfloor),\qquad
 W=\lceil p/d\rceil,\qquad A_0=\lceil A_*/d^2\rceil,\qquad
 R_0=16fd^2,\qquad C=W R_0.
\]
Use the first W columns of the first \(R_0\) rows as candidate slots. Reserve the first \(A_0\) A classes as active. A marked slot is a candidate with either index of one of these active classes. The desired unprinted set P will consist of the first h marked slots in row-major order.

If \(R_0+2>r\), \(C<h\) or \(h<W+A_0\), use the fixed return repeating the increasing zero-coefficient period in ordinary order on the whole tape. These guards can be tested before generating any indices and are eventually inactive. Indeed \(d\to\infty\) since \(n=\Theta(pf)\) and \(h=o(n)\), while \(d\le f\) since \(h\ge p\). Hence \(R_0\le16f^3=o(r)\), \(C\ge16pfd\ge h\) and \(W+A_0\le p/d+A_*/d^2+2=o(p)\). For guard or other pre-output fallback the required cut state is just the loop control and position.

### Before the cut

Start with ideal independent uniform J and the first \(L-p\) indices as in F. Complete the last row. If there are fewer than h marks, use the fixed return. Otherwise form P. If \(P^c\) fails to contain all M classes, also use the fixed return. Neither criterion tests whether P covers the active classes. This distinction is essential.

For a successful prefix, all non-A and inactive A entries are in \(P^c\). Select one pivot there for every such class by its last position. Generate the nonpivot raw coefficients in these classes independently uniformly, solve all their signed displacement equations, then solve the last Y pivot for center zero. The order here is final slot order for computing B-before-X terms. No A coefficient contributes to the center. For the active classes draw every raw coefficient on \(P^c\) independently uniformly, with no pivot. Write all positions in \(P^c\) into their final slots. Save only

1. a rank of P among the h-subsets of the C candidates,
2. the original sums \(T_j=\sum_{i\in P,\ i\equiv j\bmod p}\mathrm{index}_i\bmod p\) for the W candidate columns,
3. the \(A_0\) target displacements \(v_a\) equal to the negatives of the signed coefficient sums of those classes on \(P^c\).

The last entry to be written in \(P^c\) can be kept as a single prepared symbol and address while all other work is erased, then emitted as the t-th output. The counters and flags needed at the cut have \(O(\log(k+L))\) bits. No P signs, indices or original suffix assignments are kept individually. J and the inactive column data are unnecessary. The rank can be obtained from ordinary binomial subset enumeration counts, by adding counts of skipped lexicographic branches. Its inverse uses the same counts after the cut.

### After the cut

Unrank P. In each occupied column, draw a fresh tuple of indices from the two signs of the active A classes, uniformly subject to the single prescribed sum \(T_j\bmod p\). Distinct occupied columns use independent draws. Existence follows from the original tuple on P. For ideal transitions use counts given by additive convolution over \(\mathbb Z/p\) with the active alphabet. With \(l\) positions in a column, begin at a single mass one at residue zero and iterate l times, each new mass at x summing the previous ones at \(x-i\) over active indices i. The desired total is the count at \(T_j\). Pick a rank in the resulting interval, and unrank by splitting lexicographically according to counts with one fewer position and the remaining residual. Retain the residual rank within the chosen branch. A column with a single slot poses no problem. The original sum forces a legal index. Columns without a slot have sum zero and are omitted.

If every active A class occurs in the redrawn tuple, choose all raw coefficients on P except the last of each class independently uniformly. Solve that last entry for the prescribed displacement \(v_a\) using its unit sign. All B, X and Y entries were already solved in \(P^c\), so the return is complete.

If an active class is missing after redrawing, discard **all** redrawn values on P before emitting any of them. Use the following deterministic correction. Choose one reserve slot in **each occupied column**, which is possible by definition even when the column has only one slot. If m columns are occupied, then \(m\le W\) so there are at least \(h-m\ge h-W\ge A_0\) nonreserved slots by the guard. Use distinct nonreserved slots anywhere in P for one positive index per active A class with coefficient \(v_a\). All other nonreserved slots get zero index and coefficient. In each occupied column set its reserve index to \(T_j\) minus the sum of its nonreserved indices there, reduced modulo p. Give this reserve coefficient zero. Reserve indices may be any literal tags and cannot change the data. A column with only one P slot devotes it entirely to meeting its clock sum. No per-column lower bound on nonreserved slots is needed. Thus the original final clock is restored and all data coordinates close.

Write the h constructed positions exactly once in either branch. There is no readback. The last correction handles even the case that an active displacement is nonzero while all redrawn tags miss that class. It does not require the corrected P to be reconstructible as first marks of the corrected word. On a failure branch this algorithm only needs to output a literal identity.

## Ideal comparison, including the selected history

Begin with F and the exact uniform conditional return coefficients. This comparison differs from U in TV by at most \(\zeta_r\) of L1, including schedules without a full set of classes. Estimate the additional error of the idealized construction on F.

All C candidates are free. The marked count Y has mean
\[
 \mu=C\,2A_0/p\ \ge\ 32 f A_*/d\ \ge\ (32/7)pf/d\ \ge\ (32/7)h
\]
for large k, using \(p\le7A_*\) and \(d\le pf/h\). Its failure probability is at most \(\exp(h-(1-e^{-1})\mu)\) by Markov's inequality applied to \(e^{-Y}\) and independence. Since all of the last \(r-1-R_0\) free rows lie outside P, the second failure probability is at most \(M\exp(-(r-1-R_0))\) by class omission there. Both are negligible.

Work in the schedule experiment F before imposing any coverage on P. Fix a positive history consisting of J, P, all indices in \(P^c\), and the sums T. Knowing P fixes the condition that each selected index is active, and that unselected candidates preceding the last selected one are inactive. There is no restriction on later candidates. Given the indices in \(P^c\), agreement of the completed last row restricts the missing indices precisely through the W sums T. Thus every assignment of active indices on P with those sums corresponds to one equally probable free tuple under F. The check of coverage on \(P^c\) is fixed by this history. The ideal redrawing kernel has exactly the conditional law of the original P labels. Prefix raw values in the algorithm rely only on this history and independent fair bits, so revealing them does not bias the redraw. No conditioning on active-class coverage in P is used to calculate the column probabilities.

In particular the joint schedule distribution on pre-cut success is unchanged by the ideal redraw. Under F, conditional on the marked/unmarked indicators of the C candidates, the selected h indices, if available, are iid uniform among the \(2A_0\) active tags. Thus the **unconditional mass** of having enough marks but missing any active class among the selected ones is at most \(A_0 e^{-h/A_0}\). This upper-bounds the joint mass of pre-cut success and a bad redraw by the conditional-law equality just proved, even though the same estimate need not hold at given T or given \(P^c\). For large k, \(A_0\le2A_*/d^2\) and \(h>pf/(d+1)\), whence
\[
 h/A_0\ge f d^2/(d+1)\ge fd/2 .
\]
This loss is negligible because \(d\to\infty\) and \(f=\Theta(\log(k+1))\). If h were merely a fixed fraction of n this last reasoning would not establish negligible error. O1 covers that different regime.

For any resulting schedule on both success events, each active class has a pivot on P and every other class has its pivot on \(P^c\). The free coefficient values generated on either side are exactly the independent uniform raw nonpivots for this pivot selection. The selected pivot signs determine unique values, and the scalar rule is identical to W in L1. The coloring of slots as printed or unprinted need not be public for this counting argument. Hence the successful part of the ideal law agrees with the comparison law on that event. A union bound over the three failures, plus \(\zeta_r\), suffices.

## Strict time, precision, cut state and scope

Take \(u=\lceil\log_2p\rceil,\ \kappa=k+\lceil\log_2(L+1)\rceil+8\). Use \(u+\kappa\) bits reduced mod p at each of at most L original digit requests. For an occupied column with C' valid active tuples use \(hu+\kappa\) fresh bits y and take rank \(\lfloor C'y/2^{hu+\kappa}\rfloor\). The count satisfies \(1\le C'\le p^h\le 2^{hu}\). Both extremal inputs and every intermediate input give a valid rank. Integer preimage counts differ by at most one, so each transition has TV loss at most \(2^{-\kappa}\). The original digit cost is paid before any selection. Couple subsequent conditional ranks only at identical histories, adding a loss for the first discrepancy at any of at most W columns. The full strict loss is bounded, for all sufficiently large k, by
\[
 \zeta_r + e^{h-(1-e^{-1})\mu} + M e^{-(r-1-R_0)}
  + A_0 e^{-h/A_0} +(L+W)2^{-\kappa}.
\]
It is negligible. Raw coefficients require exactly w fresh fair bits each when free. All histories leave an unused fair tail. No external generator, retry, reusable tape, branch-dependent rewind or additional assumption enters. Polynomially many independent calls have at most the sum of their TV errors.

For storage at the cut, \(C\le32pfd\) and \(h>pf/(d+1)\) give \(C/h\le32d(d+1)\). A rank uses at most \(1+h\log_2(e C/h)=O(h\log_2(e n/h))\) bits. The two arrays use \(Wu+A_0w=O(pf/d+f)=O(h)\) bits. A single prepared output position with its value, loop control, tape count and resumption metadata cost \(O(\log(k+L))=O(h)\). An early whole-word fallback can similarly clear all work before the cut and resume using only its control. Polynomial buffers at other times may be erased before committing the t-th write and allocated after that write. These are pointwise state estimates and not peak-space bounds.

Direct binomial integer ranking, computing the input-derived parameters, generating the initial schedule, product evaluations and erasure take strict polynomial time in k,n,L. Each occupied-column DP can store all rows, with at most \(p(h+1)\) entries of \(O(1+hu)\) bits, and use direct convolution and lexicographic counts. Even recomputation and scanning a polynomial number of such tables use only polynomial time and space. Addresses, temporary integer arithmetic and the largest coin draws cost polynomial space outside the specified cut. Every tape has finite length requirements, with zero and maximal fields valid. No claim concerns release of the order or prevention of side channels other than the stipulated charged model. Changing which coverage event is tested before the cut, reducing the reserve count without a replacement correction, or interpreting the cost as the peak would invalidate this proof.
