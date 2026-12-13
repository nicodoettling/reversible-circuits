# V2. Pointwise endpoint counts and nearly full state

13 Dec 2026 UTC. [Statement](freeze-cut-01.md), SHA-256 aa57ab58d1a11320cc3654a1ecfd9d8987e10529d3a4340ba2adc6493f0859ff. **Proved** by author, pending nonauthor review. V2 is a supplementary consequence of [proof-law-01](proof-law-01.md) G, C, W and Z and a version of [proof-state-01](proof-state-01.md) for a nonuniform target. No algorithms or prior claims depend on it.

## Endpoint estimates

The K possible group elements at exponent \(t\bmod p\) are the \(p^{p-1}\) clock translations with coordinate sum \(-t\bmod p\), each with \(q^M\) possible data transformations. Write \(g=(P^t,d,\mathrm{data})\) for any such element, with \(d\) a translation vector, and let \(C_t(g)\) be the number of literal t-slot words representing g. For \(t\ge p\) every column occurs. With \(a_j\) the number of slots in column j, the clock constraints are
\[
 S_j-S_{j-1}=d_j+a_{j-1}\pmod p .
\]
They are consistent since \(\sum d_j=-t\), and choosing \(S_0\) determines the other sums uniquely. One fixed pivot slot per column solves that column after any choice of the other \(s_t=t-p\) indices. Thus exactly \(p^{t-p+1}\) schedules have this clock endpoint. Under their uniform law the nonpivot indices are iid uniform, including for nonunit \(t\bmod p\).

At each schedule with every class present there are \(q^{t-M}\) data solutions to the given endpoint. Solve all signed A, B and X pivots against their target sums and choose one Y to shift the resulting scalar to its target. On a schedule missing H classes, the same pivot count gives *at most* \(q^{t-M+H}\), since constraints without pivots may reject. The set of missing classes is contained in the set missing among the \(s_t\) free slots. The subset expansion and omission union bound from Z apply to precisely those independent slots. On averaging counts this gives
\[
 1-\beta(s_t)\le
 \frac{C_t(g)}{p^{t-p+1}q^{t-M}}
 =\frac{K C_t(g)}{(pq)^t}
 \le 1+\zeta(s_t),
 \qquad K=p^{p-1}q^M.
\]
At \(p\le t\le L-p\), inversion sends the exponent-t slice to the exponent-\((L-t)\) slice. The total number of bridges is \((pq)^L Z_r/K\). Therefore the prefix endpoint X under U obeys
\[
 \frac{(1-\beta(s_t))(1-\beta(s_{L-t}))}{Z_r}
 \le K\Pr_U[X=g]\le
 \frac{(1+\zeta(s_t))(1+\zeta(s_{L-t}))}{Z_r}=D_t,
\]
by multiplying the two endpoint counts and dividing by the total bridge count. In particular \(D_t\ge1\). These inequalities do not require uniformity on a fiber before conditioning or full support at short lengths. At \(t=p\) the lower bound is zero, as it must be in general. For example take g with translation \(d_j=-1\bmod p\) at all j and nonzero displacements on two distinct data classes. The clock condition at t=p forces equal indices throughout. No such word moves two classes. At \(t<p\) the proof lacks a free pivot for each omitted residue. All positive-length formulas remain separate from the empty return.

## Nearly full state

Use an arbitrary one-way sampler in the O1 model, with the entire public parameters fixed. It emits L symbols with word law of TV distance \(\delta\) from U. X is the product of its first t outputs. Let Z be the inverse product of the suffix, meaning the group inverse of the ordered suffix endpoint. The observation \((X,Z)\) on U is diagonal with each atom at most \(c=D_t/K\). The observed pair under the sampler is at distance at most \(\delta\) from that diagonal law by postprocessing.

At the cut after exactly t complete outputs, condition on any positive-mass state S including all information later available to the machine. The consumed tape strings ending at this cut form disjoint cylinders, since reaching the cut and consuming precisely that string are determined by the string itself. Conditional on each such cylinder the remaining bits are iid fair. Combining all histories with the same S and X leaves the same fresh tail law. Future computation depends only on S and that tail, so \(X,Z\) are conditionally independent given S. This argument uses no output rereading, coin rewind, external clock or private extra storage. Any prefetched bits, stateful tape position used later, buffers, inaccessible-to-the-observer but readable machine information and other similar state are charged. In the case of a randomized algorithm with additional randomness it must be obtained from the same one-way fair input.

At each positive state \(s\in B\) with mass p' and conditional distributions \(\mu,\nu\) for X and Z, the overlap with the target contributed by this state is at most \(\sum_g\min(c,p'\mu_g\nu_g)\), summing over the K possible diagonal labels. Indeed clipping at the actual target atom can only reduce each summand, and clipping a sum is subadditive. Put \(v_g=\min(1,\sqrt{p'\mu_g\nu_g/c})\) so \(\sum_g v_g\le \sqrt{p'/c}=x\) by Cauchy–Schwarz. Here \(x\le\sqrt K\le K\). The sum of squares is at most \(m+(x-m)^2\) for \(m=\lfloor x\rfloor\), by moving mass between any pair of fractional entries toward the larger until one is integral. Enlarging the sum to x if needed can only increase the extremum. For every integer \(j\ge1\),
\[
 m+(x-m)^2\le\frac{x^2+j(j+1)}{2j+1}.
\]
At integer x this follows from \((x-j)(x-j-1)\ge0\). On each intervening interval the left side is convex in \(x^2\), while the right side is affine there. Multiplying by c yields at most \((p'+cj(j+1))/(2j+1)\) overlap at state s. Charge the whole mass outside B. The total overlap is at least \(1-\delta\), hence
\[
 1-\delta\le 1-\Pr[S\in B]
  +\frac{\Pr[S\in B]+cj(j+1)|B|}{2j+1}.
\]
Rearrangement proves [V2](freeze-cut-01.md). This proof needs no promise of exact identity from the competitor. If exact identity always holds, each positive state's conditional laws must agree on one deterministic label by conditional independence. In that case the sharper \(\delta+c|B|\) follows by testing the set of at most \(|B|\) labels, but that step is invalid for a general approximate mixture. See [R1](proof-state-01.md) for explicit counterexamples and [J009](results-f2q-audit-01.json) for the corresponding finite uniform-target checks. No independent finite execution of V2 is claimed.

For \(p(1+f^2)\le t\le L-p(1+f^2)\) both \(\zeta\) terms are negligible uniformly since \(M,q\) are polynomial and \(e^{-f^2}\) is negligible. Hence \(D_t\le 1+\mathrm{negl}(k)\). Encode state injectively by binary strings and take B to consist of strings of length at most \(\lfloor\log_2 K\rfloor-f^2\). There are fewer than \(2K\,2^{-f^2}\) such strings. Apply V2 at \(j=1\). For negligible \(\delta\) the probability of B is negligible, even after summing over all the polynomially many indicated cuts. This is a simultaneous lower bound with overwhelming probability. The threshold is computable by ordinary integer bit lengths in polynomial time, if needed by an external monitor. Since
\[
 \log_2 K=\log_2 N+a\log_2 q-\log_2 p
 =n+a\log_2 q-\log_2 p-(n-\log_2 N),
\]
the lower bound is \(n+\Theta(k^2\log(k+1))\) in the sense that it exceeds n by at least that order for sufficiently large k. The last rounding correction is in \([0,1)\). A program may of course use much more. This refines the linear order already obtained from the clock alone. Neither this refinement nor O1 yields a leading-constant upper bound. Reopen for any change of the tape, observation, state timing, encoding, information access, clock slice or permitted competitor outputs.
