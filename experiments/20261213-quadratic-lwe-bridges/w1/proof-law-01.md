# C1 many-turn bridge law

13 Dec 2026 UTC. Author proof 01 for [L1](freeze-law-01.md), [E1](freeze-exact-01.md) and [V1](freeze-marginal-01.md). Status **proved** at author scope and **PROVISIONAL** pending nonauthor review. These claims are unconditional. They supply a statistical reference and input laws for the separate resource and cryptographic arguments. No acceptance or hardness claim follows from the reference alone. The alphabet and literal order are exactly those of L1, taken from the Dec 12 C1 definitions at the [pinned commit](inputs-01.txt). The deductions below do not assume any previous sampler theorem.

## G. Group, implementation and length

The translation, shear and central part of a word is of the form
\[
 (u,z,v)\longmapsto (u+U,z+X,v+Bz+y).
\]
Rightmost-first multiplication adds the U, X, B coordinates and gives central coordinate \(y+y'+BX'\). Inversion takes \((-U,-X,-B,-y+BX)\). Zero and unit z inputs suffice to read all parameters. The clock elements have the form \(t\mapsto P^b t+t_0\) with \(\sum_j (t_0)_j=-b\bmod p\). Composition preserves this condition. The linear part has exact order p. The inverse shifts by \(P^{-b}\) after subtracting \(t_0\).

The zero-coefficient gates act purely on the clock. The product of gate 1 with the inverse of gate 0 at coefficient zero translates by \(e_0-e_1\). Conjugating by gate 0 rotates that difference, giving every adjacent difference. Summing and taking integer multiples gives every zero-sum vector over \(\mathbb Z/p\), by expressing it in the differences \(e_j-e_0\). Powers of gate 0 supply every shift exponent and an allowed translation at each. At a fixed index, composing the c gate with the inverse of the zero gate generates each pure data update. Hence the group is the full direct product in L1 and has order \(p^p q^M=Nq^a<N^2<N!/2\) since \(N\ge6\). A unit shear and its matching unit horizontal translation do not commute. Different indices give distinct clock offsets. Different coefficients at the same index give distinct data actions, using \(z_j=1\) for B. In particular zero data displacement does not make a letter idle. All \(pq\) symbols have weight \(1/(pq)\). The generated group lies in the alternating group here. The pure clock generators have their actions repeated on an even number of data fibers, and each pure elementary data action has an untouched even-size R coordinate giving an even number of identical permutations.

Use \(\lceil\log_2 p\rceil\) bits per canonical clock residue and w bits per data coordinate. The extra encodings from values at least p in any clock coordinate are fixed pointwise by all forward and inverse circuits. This gives a faithful action on N valid labels. Equivalently, on exactly n input bits encode the valid points as \(0,\ldots,N-1\) by mixed radix and fix the remaining labels. Repeated ordinary division and multiplication by the radices converts each way in \(O(n^3)\) Boolean gates by schoolbook arithmetic. No change to N or the length criterion is made by either encoding. The gate inverse reverses the data sign and subtracts the clock offset before rotating back. For the residue encoding, fixed-letter evaluation and inverse require \(O((p+ak+1)\log^2(pq))\) Boolean gates by copying, validity checks, arithmetic and a final validity multiplexer. Record each Boolean result in fresh clean work bits using NOT, CNOT and Toffoli, XOR the output into a fresh register, reverse the workspace computation, swap registers and XOR the inverse computed from the new input into the other register by the same method. This clears all temporary and old-input bits. Costs in elementary reversible gates and clean ancillas have the same polynomial upper bounds. These costs do not add symbols.

The shift exponent forces \(p\mid L\). A single increasing clock period with zero coefficients is a return by the calculation in C below. Repetition and the empty word suffice for every nonnegative multiple. Thus 0 is feasible and 1,2 are impossible, with odd p feasible. For production \(p=\Theta(k^3),\ w=\Theta(\log(k+1))\), \(n=\Theta(k^3\log(k+1))\), and \(n^2\le p\lceil n^2/p\rceil<n^2+p\). The exact n can be computed as the bit length of \(N-1\) using polynomial-size integers. For any fixed \(0<c<C\), the same asymptotic statements on long bridges hold uniformly over multiples in \([cn^2,Cn^2]\), since \(r=\Theta(k^3\log^2(k+1))\). There is no claim of covering every wire count.

## C. Unweighted clock schedules

Set \(r=L/p\ge1\). Number positions from 0. For a schedule of indices \(i_\ell\), each offset at position \(\ell\) is shifted by \(P^\ell\) from the earlier factors. Let \(S_j=\sum_{\ell\equiv j\bmod p}i_\ell\). The displacement in coordinate j is
\[
 S_j-S_{j-1}-r\bmod p.
\]
It vanishes exactly for \(S_j=J+rj\bmod p\) with \(J=S_0\). The cyclic boundary is satisfied since \(rp=0\bmod p\). This imposes no invertibility of r or primality of p. For fixed J and any choice of one distinguished position in each residue, the other \(m=L-p\) indices are free and the distinguished ones are unique. This is a bijection from \(p^{m+1}\) tuples. The first m letters can serve as the free positions. At \(r=1\) this gives precisely the p rotations of a single increasing period. At \(r=2,\ p=7,\ J=0\) the row of seven zeros followed by \(0,2,4,6,1,3,5\) already gives a different clock return.

Call the uniform law of these schedules F. The number of valid literal words with a given schedule determines its actual weight under U.

## W. Coefficient multiplicities

The \(M-1\) noncentral classes are the A, B and X coordinates, with the two signs merged. Y forms the remaining class. Within each noncentral class the sum of the signed coefficients must vanish. Writing \(b_\ell,x_\ell\) for the signed values of B and X letters with matching local coordinates, the remaining central condition is
\[
 \sum_{j=0}^{a-1}
 \sum_{\substack{\ell<t\\ \ell\ {\rm of\ type}\ B_j\\ t\ {\rm of\ type}\ X_j}}
 b_\ell x_t
 \ -\sum_{t\ {\rm of\ type}\ Y} c_t = 0\pmod q .
\]
This sign and order follow from the product \(BX'\) in G. The \(r=1\) canonical B+,X+,B−,X− lists give \(BX\) after matching the two B and X lists. Reversal changes the sign, unless the two values coincide modulo q.

Let d be the number of present classes. Choose one pivot occurrence of each present noncentral class. Every choice of all other raw coefficients determines the pivot in its class uniquely by multiplying the negative remaining signed sum by that pivot's own sign. This works over R, as both signs are units. If Y occurs, also set aside any Y pivot. Once all noncentral pivots have been solved and the other Y entries chosen, set the Y pivot equal to the center computed with this pivot zero. The decoder is bijective by restriction to the free literal positions, including when a pivot occurs earlier than the terms needed for its computation. This gives \(W=q^{L-d}\).

For the remaining case we first identify the bilinear form without Y on the linearly closed data. Work on one coordinate j. Terms with other coordinates do not contribute to this coordinate's sum. If one type is missing its contribution is zero. Otherwise the cyclic word on B and X, ignoring signs, has \(m_j\ge1\) alternating runs of each type. It may be rotated to start at a B run. To see the invariance directly, moving the first B past the rest loses \(b\sum x=0\), and moving the first X to the end gains \(x\sum b=0\). Within each run replace one signed coefficient by the run sum, retaining the others, an invertible linear operation. Let \(b_i,x_i\) be the successive alternating run sums in that rotation, numbered 1 to \(m_j\). The last of each is determined by the two linear equations. The contribution now equals
\[
  \sum_{i=1}^{m_j-1} u_i x_i,\qquad
  u_i=b_1+\cdots+b_i .
\]
The term at \(i=m_j\) vanishes. Recovering the first \(m_j-1\) B sums by differences proves that the indicated coordinates, together with all within-run residuals, are a bijective linear chart. The transformations of B and X are separate. A missing-type coordinate only has the signed sum constraint for each type that is present.

Thus, summing over j, the contribution is a dot product of two uniform independent \(\rho\)-vectors on the uniform linearly closed assignments, where \(\rho=\sum_j(m_j-1)_+\) and \(m_j=0\) for missing-type coordinates. All unused free variables are independent uniform as well, because this is a bijective change of finite product coordinates. The chart also applies to the bilinear contribution when Y occurs and a Y pivot absorbs it. No field-rank assumption was used.

For Y absent there are \(q^{L-d}\) linearly closed assignments. For a fixed left vector u let t be the minimum 2-adic valuation of its entries capped at w, using \(t=w\) for zero or empty u. The dot product with a uniform right vector is uniform on the subgroup \(2^t R\). Indeed all values lie there and an entry of valuation t generates the subgroup when \(t<w\), so all fibers have equal size by translation. The zero probability is \(2^t/q\). Since \(\Pr[t\ge i]=2^{-i\rho}\) for \(1\le i\le w\), expansion of \(2^t=1+\sum_{i=1}^t 2^{i-1}\) gives
\[
 W=q^{L-d-1}\left(1+\sum_{i=1}^w 2^{i-1-i\rho}\right).
\]
For \(\rho=0\) this gives all \(q^{L-d}\) assignments, even when \(L=d\). In general \(L-d\ge2\rho\) in the Y-absent case by the chart. The integer divisions in the implementation are exact. These counts apply even to exceptionally sparse schedules, without rejecting any possible word from U.

## Z. Change of measure

Let \(H=M-d\), \(H_0\) the number of classes missing among the first m free indices, \(D_{\bf i}=W/q^{L-M}\) and \(Z_r=\mathbb E_F D_{\bf i}\). Since \(H\ge1\) when Y is absent, W gives
\[
  1\le D_{\bf i}\le q^H\le q^{H_0},\quad
  C(r)=|\Omega(rp;1)|=p^{(r-1)p+1}q^{rp-M}Z_r,\quad
  \frac{U_{\rm schedule}({\bf i})}{F({\bf i})}=\frac{D_{\bf i}}{Z_r}.
\]
In particular \(Z_1=1\). Conditional on a schedule, U is uniform on its W completions.

For any s fixed iid free indices and any fixed subset of j classes, let t be the number of literal indices these classes occupy. The chance all are missing equals \((1-t/p)^s\le e^{-sj/p}\), with \(t\ge j\) and \(0^0=1\). Expanding \(q^{H_0}=\prod_{\alpha}(1+(q-1)1_{\alpha\ {\rm absent}})\) over all subsets, for \(s=m\) this yields
\[
  1\le Z_r\le\mathbb E_F q^{H_0}
  \le (1+(q-1)e^{-m/p})^M=1+\zeta(m).
\]
There is no assertion of independence between label-absence events. The probability of any absence among s free positions is at most \(\beta(s)=\min(1,M e^{-s/p})\) by the union bound. The common mass of U schedules and F is at least \(1/Z_r\) because \(D_{\bf i}\ge1\). Thus their TV is at most \(1-1/Z_r\le\zeta(m)\). For arbitrary schedule Bad of F mass b, \(U(\mathrm{Bad})\le b+\zeta(m)\). This strengthens L1 even for b=1. On a nonempty good set having all classes present the weight is constant, so the two conditional schedule laws coincide there. With \(m/p=r-1\) at quadratic lengths, the bound \(\zeta(m)\le\exp(M(q-1)e^{-(r-1)})-1\) is negligible in k, as is \(\beta(m)\).

An exact full-group reference for any cut at h uses the endpoint counts \(C_j(g)\) defined by \(C_0(g)=1_{g=1}\), \(C_{j+1}(g)=\sum_{s\in S}C_j(gs^{-1})\). Each concatenated return has unique halves. The endpoint mass equals \(C_h(g)C_{L-h}(g^{-1})/C(r)\), with independent uniform conditional fibers whenever this is positive. Storing all layers costs \(O((L+1)|G|)\) counts. Computing them takes \(O(Lpq|G|)\) additions of \(O(1+L\log(pq))\)-bit integers plus group operations and indexing. This may be exponential in n. The reference scripts instead fix a clock pattern and enumerate the much smaller data permutations on toy instances. No uniformity of arbitrary reachable endpoints is assumed.

## S. Strict statistical sampler

[Implementation](c1_law_v1.py). The routine sample rejects infeasible input lengths explicitly. Return the empty word for \(L=0\). For positive feasible lengths, generate the \(m+1\) digits (J, free indices) by capped rejection. Set \(u=\lceil\log_2 p\rceil\). For cap c, each trial uses u fresh bits. An equivalent experiment independently allocates c trials to every digit in advance, ignoring unused ones. In the actual implementation unused trials are skipped, which leaves the same law because any reached finite history of consumed bits leaves an iid tail. Within a digit the chance of exhaustion is \(x=(1-p/2^u)^c\). Each value below p has the same chance by summing disjoint first-success events, hence probability \((1-x)/p\). Consequently all digitisations together have failure probability
\[
  \epsilon=1-(1-x)^{m+1}\le(m+1)2^{-c}
\]
and conditional on success give F exactly. The fresh w-bit coefficients are independent of these outcomes.

If a digit exhausts, or a class is missing after the last row is completed, use \(w_0\), the repeated increasing clock word with all coefficients zero. With \(b=F(H>0)\), and \(G\) all words on schedules with full coverage, the exact output law for \(r\ge1\) is
\[
 (1-\epsilon)(1-b) U(\cdot\mid G)
   +\left[1-(1-\epsilon)(1-b)\right]\delta_{w_0}.
\]
Indeed last pivots in W give exactly one full return per free coefficient tuple. The good set has positive probability since \(w_0\) itself belongs to it. Its output mass includes both the fallback probability and its ordinary successful probability. Identity and length hold for every tape. By TV triangle inequality the error is at most \(\epsilon+b+U(G^c)\). A direct coupling also gives \(\epsilon+b+\zeta(m)\), by drawing an F schedule on digit success and coupling it to the U schedule before deciding whether to use the good decoder. A polynomial number Q of fresh calls at the same parameters incurs at most Q times the error by taking independent one-call couplings and bounding the union of mismatches. Adaptive stopping within Q and any common postprocessing cannot enlarge TV.

The default \(c=k\) in L1 gives negligible error asymptotically but can put nearly all mass on fallback at moderate k. Changing the explicit cap in statistical to \(c=k+\lceil\log_2(m+1)\rceil+t\) for any nonnegative integer t ensures \(\epsilon\le2^{-k-t}\). This does not change the separate schedule-weight loss. At cap zero the output is always \(w_0\) for \(r\ge1\).

The sampler consumes at most \((m+1)cu+(L-M)w\) bits for positive feasible L. Besides the integer parameter computation, the position and class arrays, endpoint and sums use \(O((L+p+M)\log(Lpq+2))\) bits with explicit polynomial addresses. Schoolbook parameter arithmetic, bounded rejection, repeated scans, modular multiplications and output assembly all take strict polynomial bit time in k,n,L for the stated caps. Even associative tables can be replaced by sequential scans of the indexed lists at polynomial overhead. The statistical claim prices all storage and assumes no resource savings. No calls to the expected-time routines enter this computation.

## E. Exact expected-time variant

[Implementation](c1_exact_v1.py). For the E1 trial let
\[
 T=\sum_{u=0}^{M-1}\sum_{v=0}^{1}
       \binom{M-1}{u}(q-1)^{u+v}(p-2u-v)^m
   =p^m\mathbb E_F q^{H_0}.
\]
The equality follows from the same subset expansion as in Z, keeping the exact number of indices occupied by each subset. Each ordinary class has two indices and Y has one. A uniform integer in \([0,T)\) picks a bucket by its mass. Within a positive bucket, taking the residual integer modulo \(\binom{M-1}{u}\) gives a uniform subset rank because this number divides the bucket size. The lexicographic subset decoder splits at the number of subsets containing each next item. Zero-mass buckets are skipped. A blocked alphabet of size p can only occur when \(m=0\), requiring no free digit. For exact integer draws, each fresh bit batch has acceptance probability above one half or the outcome is deterministic. The geometric series over disjoint first successes gives exact uniformity and mean fewer than two batches. These facts apply conditionally on every positive-mass history selecting a call, as its tape prefix is already consumed and the remaining bits are fresh.

For a particular m-tuple, each excluded subset lying in its absent classes contributes \((q-1)^{u+v}/T\) to its probability after the allowed digit probabilities cancel. Summing gives \(q^{H_0}/T\). The independent J and clock bijection make the proposal density relative to F equal to \(q^{H_0}/\mathbb E_F q^{H_0}\). Continue only if all \(w(H_0-H)\) fresh bits are zero, with the empty check always true. This thins by \(q^{H-H_0}\). Then draw the \(L-d\) free literal coefficients and solve the present pivots. If Y occurs, the center is forced. Otherwise reject unless the center is already zero. Each particular valid word on this schedule is obtained on this trial with the same probability
\[
 \frac{q^{H_0}}{pT}\,q^{H-H_0}\,q^{-(L-d)}
    =\frac{1}{pT q^{L-M}} .
\]
This covers all valid words even on exceptional schedules. Thus acceptance probability is \(Z_r/\mathbb E_F q^{H_0}>0\). A failed trial discards everything, using an independent fresh tail for the next trial. Repeating from the start gives precisely U with mean \(\mathbb E_F q^{H_0}/Z_r\le1+\zeta(m)\) proposals. The uncapped algorithm terminates almost surely. It can fail to terminate on a specified infinite tape, unlike the strict sampler. The exact_turns entry point bypasses the mask trial for \(r=0,1\) by using the empty word or a direct uniform J and uniform free coefficient tuple at one turn. The mean proposal formula applies to the trial algorithm itself.

The normalizer, masses and intermediate binomial products have \(O(1+m\log p+M\log(q+1)+M)\) bits, using \(T\le p^m q^M\). Integer arithmetic on these sizes, enumerating \(2M\) buckets, subset unranking, generating at most m allowed digits and solving the data coordinates have polynomial expected bit cost per trial, with polynomial working memory. Summing the expected conditional costs over the geometric number of trials gives expected polynomial bit time in the production quadratic regime. No claim is made for worst-case bit time or polynomial expectation at arbitrary short lengths.

## V. Joint observations and endpoints

Fix any h positions leaving at least one unused position in each residue. Choose a clock pivot outside the observed positions in every residue. Then under F the observed indices are iid uniform, and the remaining \(s=L-p-h\) free indices stay iid uniform at every assignment to the observed ones. With probability at least \(1-\beta(s)\) these s indices cover all classes. On this event the unobserved data slots can absorb every prescribed assignment of observed coefficients via pivots in the unobserved slots. For each fixed observed assignment there are \(q^{L-h-M}\) such completions on that schedule. In general, if the unobserved slots lack b classes, at most \(q^{L-h-M+b}\) completions are possible, because each present pivot can be solved at most one way and any missing constraints can only reject. The b missing classes are a subset of those missed by the s free indices. Taking expectations as in Z and dividing by \(C(r)\) gives the exact comparison
\[
 \frac{1-\beta(s)}{Z_r}
 \ \le\ \frac{U(\text{specified h symbols})}{(pq)^{-h}}
 \ \le\ \frac{1+\zeta(s)}{Z_r}.
\]
TV is at most \(1-(1-\beta(s))/Z_r\le\beta(s)+\zeta(L-p)\) by the common lower mass. The restriction on unused positions is material. In particular at one turn, two positions need not be independent and their index difference is fixed. At r turns, fixing two complete clock columns inconsistently gives zero target mass.

For \(p\le h\le L-p\), apply this to the first h positions. Under iid alphabet draws, every residue-column index sum of the prefix is independent uniform mod p, since its column is nonempty. The prefix displacement is the cyclic differences of these sums minus the fixed vector of preceding-column counts. The difference map has kernel the p constant vectors and image all zero-sum vectors by solving the recurrence. Thus the clock endpoint is uniform over \(p^{p-1}\) possibilities at exponent \(h\bmod p\). This alone gives a \(\beta(L-p-h)+\zeta(L-p)\) bound for its marginal under U. More sharply, without data observations, the F clock alone has this exact uniform endpoint by C, so its U marginal error is at most \(\zeta(L-p)\).

For iid symbols, except on schedules of probability at most \(\beta(h)\), every class is present in the prefix. Conditional on such a prefix schedule, every data endpoint has exactly \(q^{h-M}\) coefficient preimages by the same pivot operation as W with arbitrary right hand sides. Replace the exceptional data endpoints by independent uniform elements. The resulting data endpoint is uniform conditional on every schedule, hence independent of the clock. Under U the whole prefix endpoint is therefore within \(\beta(L-p-h)+\zeta(L-p)+\beta(h)\) of the stated uniform law by triangle inequality. These bounds are negligible at the midpoint. The corresponding prefix-window and endpoint conclusions hold for every fixed cyclic position by conjugation.

For a fixed full-coverage U schedule with each A coordinate appearing on both sides of the midpoint, choose the A pivots on the suffix. All A prefix coefficients are independent uniform, giving independent uniform prefix shifts. This remains true if only other classes are missing, because the A equations are separate from the center. For \(h=\lfloor L/2\rfloor\) in the long regime, the chance of missing some A class on either side under F is at most
\[
 ak\left(e^{-2h/p}+e^{-2(L-p-h)/p}\right),
\]
using just the free positions of the two halves. Add \(\zeta(L-p)\) to transfer to U. This proves the separate A assertion of L1.

## R. Concatenation and rotation controls

At one turn \(C(1)=p q^{p-M}\). Every cyclic shift preserves closure since \(gh=1\) if and only if \(hg=1\), and is a bijection on literal words. At \(r\ge2\) there are exactly \(C(1)^r\) aligned concatenations, by unique division into consecutive p-letter blocks. The probability under U is
\[
 C(1)^r/C(r)=\left(p^{1-p}q^{-M}\right)^{r-1}/Z_r
       \le q^{-(r-1)ak}.
\]
For the elementary injection behind the last inequality, take any such concatenation and choose \(r-1\) independent shift vectors in \(R^{ak}\). The final vector is their negative sum. In each block add its vector to the literal A+ coefficients, which all occur once, regardless of that block's initial offset. A is a commuting direct factor and its shifts add to zero, so the resulting word closes. The A displacement of each specified block recovers its vector. Undoing the additions recovers every original block, even with repeated offsets and zero vectors. This proves injectivity for a fixed alignment and gives the requested \(q^{ak}\) factor at two turns.

A cyclic shift of a concatenated return need not preserve its original alignment. The union over all shifts uses at most p distinct alignments since a shift by p permutes whole blocks. Multiplying the probability by p gives an upper bound. Distinct alignments can overlap, for example on p-periodic repetition of a single closed block. If two successive closed p-blocks have different initial indices, a p-window strictly crossing that boundary cannot close because its indices fail the one-turn recurrence there. Equal initial indices merely remove this clock obstruction. Coefficients can still prevent closure, as when two increasing one-turn blocks have different common A values in their plus and minus lists and a cut separates those occurrences. Independent rotations of the original closed blocks still leave them closed at the aligned cuts.

For just a specified p-window of an r-turn return the complementary contiguous word must close, and conversely. Rotation and concatenation give probability
\[
 C(1)C(r-1)/C(r)=p^{1-p}q^{-M} Z_{r-1}/Z_r
   \in [p^{1-p}q^{-2M},\ p^{1-p}],
\]
since \(1\le Z_t\le q^M\). The event of any cyclic p-window return has probability at most \(Lp^{1-p}\), negligible at all polynomially bounded \(L\ge2p\) in production. At quadratic r the lower bound for a single window exceeds \(q^{-(r-1)ak}\) eventually, since \((p-1)\log p +2M\log q=\Theta(k^3\log(k+1))\) whereas \((r-1)ak\log q\) grows faster. Thus a direct extrapolation of the aligned exponent to one window is **refuted**. An efficient test can scan for such a window by evaluating at most L literal products, always detecting even a randomly rotated concatenation. Neither its one-block marginals nor introducing rotation proves a global bridge sampler.

## Dependency and regression record

G and C imply feasibility. G, C and W give Z. Z and the pivot bijection give S, E and V. C and Z give R, with a second injection proof of its coarser aligned bound. Only the bit-source assumption of independent fresh fair bits is used in S and E. CP-1 supplies a counterexample to multiplying marginal incidences after selecting a history. Its strict threshold is \(1/10\), initial incidences \(1/10,121/2000,21/2000\), posteriors \(21/2000,1/20,879/1000\) for the corresponding traces, and the specified joint match has mass \(21/2000>1/100\) despite second incidence \(21/221\). Selection loses compensating cylinders and changes normalization. The calculation in Z works on the original iid free positions for a fixed subset, then sums before any conditioning. S preallocates independent batches and E explicitly reweights the selected mask, thinning and central rejection. Neither observes latent cache status or refreshes a reused bit. At a rejection stopping time only the unread tail is used. CP-1 is reproduced in the finite tests.

The unresolved computational assumption and the sampler resource models are outside this proof. A change to the alphabet, observer, charged resource, coin source, slot convention, sampler branch or rank argument reopens any dependent claims. Finite tests are described separately and do not replace the deductions.
