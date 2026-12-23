# How distance, path search and decision fit together

**Verdict — promote for mathematical review.** Start with the [five-page guide](guide.pdf). The original search and decision assumptions remain open. The arguments here are submitted for review. They do not establish Boolean iO unconditionally. Only this experiment directory was added.

## The main connection

Let E denote the [paper's original average-case equivalence hypothesis](../../papers/transposition_identity_samplers/sections/stationary_evidence.tex), including the smaller stationary walk used to form its satisfiable formula. Let B denote hiding a single forced redraw at a uniformly chosen public mark before the ordinary walk. With the project direct-word and connected-prefix lemmas,
\[
   \boxed{\mathsf E\iff \mathsf B\ \land\ \mathsf{EFID}_{\rm str}.}
\]
Here the extra premise asks only for **some** two polynomial-size samplers with inverse-polynomial or larger statistical distance and computational gap at most \(2^{-u^\eta}\) for one fixed \(\eta>0\) at all polynomial sizes and all sufficiently large even indices \(u\). This is our quantitative variant of the classical terminology in [Brakerski, Canetti and Qian, ITCS 2023, p. 24:3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol251-itcs2023/LIPIcs.ITCS.2023.24/LIPIcs.ITCS.2023.24.pdf#page=3).

The forward direction uses the paper's erasure comparison. E supplies the hard pair by its two branches with opposite labels. For the [converse](equivalence.pdf#page=6), repeat the abstract samplers and apply a random affine condition to the first sampler's possible random tapes. This gives two samplers of formulas with almost opposite satisfiability labels. The computational cost is polynomial even at stretched-exponential precision. At the smaller width use B to obtain an indistinguishable pair with different products except for a tiny error. Such a pair has no path. Insert this alternative **only in the proof** of the outer equivalence comparison, then use B again. The actual experiment retains its original stationary inner sampler. This route uses no almost-everywhere UNSAT lower bound.

There is an [exact lower-rate consequence](equivalence.pdf#page=9). **Given B at the original rate and the project word lemmas**, existence of any strong one-way function, strong one-wayness of this particular F and negligible decision advantage in the original E experiment are equivalent. The external input is the [one-way-function to generator theorem of Haitner, Reingold and Vadhan, Theorem 6.1](https://iftachh.github.io/MyHomepage/papers/HillRevisted/HillRevisted_Full.pdf#page=25). It gives the needed negligible precision. The quantitative E conclusion needs the stronger assumption above.

### Which conclusion needs which assumption?

The [paper's original E](equivalence.pdf#page=2) compares equal products with unequal products. The separate **distance decision** compares two pairs of equal products using their rewrite distances. Both publish two full words. B compares two histories, with an additional public mark. The differences in labels and information are essential.

| Starting point | What follows | What is still needed |
|---|---|---|
| B and the project Boolean path theorem | [Boolean iO](guide.pdf#page=5) | Independent justification of B and independent review of the compiler |
| B and one sufficiently distant fixed padding per width | [Efficiently sampled ordinary near versus distant equivalent decision](equivalence.pdf#page=13), with the prefixes as advice | The prescribed single-instance distance lower bound |
| Hardness of finding a path on the ordinary input | One-wayness of F and a generator via the cited theorem | Search alone leaves ordinary recognition and the marked local comparison open |
| Independent code or encryption comparison plus average overlap | [Ordinary path hardness](blocks.pdf#page=6) and negligible one-sided recognition against unequal products | The estimate on the actual planted walk |
| The same comparison with a hard contradiction and overlap for the changed law | [Some indistinguishable connected far law](blocks.pdf#page=9) against the original near law | Efficient choice of the weights and local erasure |

For the independent route, the concrete next question is on [page 16 of the shorter-walk note](blocks.pdf#page=16). A successful result there would advance the search problem. The [separate signed prediction problem](decisions.pdf#page=3) would remain for B.

## The ordinary experiment

Use positive Toffolis with unordered controls on distinct wires acting rightmost first on every physical input. For even \(n\ge26\), \(d=n\binom{n-1}{2}\), \(M=2n^4+5\), \(T=M^3\). A legal edit changes any nonwrapping window of four letters at fixed product. Each ordinary attempt holds with probability \(1/2\), otherwise it selects a uniform window and an independent uniform ordered replacement including self. The positive law \(\mu\) releases an iid uniform initial word and the full word after \(T\) attempts. There is no conditioning on identity. All circuit bounds are classical nonuniform and polynomial in \(n\). An ordinary path may use at most \(T\) edits. A preimage of \(F(X,r)=(X,\mathsf{Walk}(X;r))\) and any such path are interchangeable in polynomial time up to negligible finite-tape error.

| Question | Strongest conclusion of this pass | Extra input or remaining step |
|---|---|---|
| Can an equivalent prefix remain distant after every suffix? | [One contradiction works against all satisfiable companion formulas and all suffixes](proof.pdf#page=12). Distance beats \(4T+n^a\) at any fixed exponent. | Short-proof lower bound or the stated almost-everywhere UNSAT lower bound. Plain NP ≠ coNP gives arbitrarily large polynomial intervals. |
| Can we remove a helping suffix? | [Yes at additive cost, even for two-sided contexts](equivalence.pdf#page=12). | Use length \(2M-l\) with exactly \(M-l\) fixed pairs after the prefix. This conversion adds at most \(M(M+1)\) steps. |
| Can a different computational hypothesis imply ordinary search hardness? | Yes under [weak failure on ordinary shorter words](blocks.pdf#page=4) or a [robust worst-case condition](transfer.pdf#page=22). | These premises still concern Toffoli words. There is no proof from ordinary NP ≠ coNP alone. |
| What does fixed-weight dual LPN give? | [Hard decision and search on planted inputs](proof.pdf#page=11). Both private witnesses are generated. | [Average overlap on shorter words](blocks.pdf#page=6) would transfer search to the ordinary walk. A stronger quadratic comparison for the original unheated plant is [false](transfer.pdf#page=10). |
| Does ordinary hard search imply hard decision? | [One-sided recognition is equivalent to existence of some hard negative law](transfer.pdf#page=24). It may be inefficient. | Search gives only one subclass of recognizers. [An explicit change of the joint far law](proof.pdf#page=17) leaves search untouched and makes decision easy. |
| Where is B? | [A paired negative condition](decisions.pdf#page=3) suffices for B at stretched-exponential precision. [Conditional on B and the word lemmas](consequences.pdf#page=13), existence of any strong OWF is equivalent to strong one-wayness of this particular F. | The ordinary OWF theorem gives negligible advantage. The project iO route uses the stronger rate and the separate Boolean compiler. |

## The distance target given B

Let \(D=d^M\) and \(R=\lceil\sqrt{T\ln D}\rceil=\lceil M^2\sqrt{\ln d}\rceil\). [Lemma 5](equivalence.pdf#page=10) gives a self-contained Chebyshev expansion for the lazy kernel, related to the [Varopoulos–Carne bound, Lyons and Peres, 2013 draft, §13.2](https://www.stat.berkeley.edu/~aldous/206-SNET/Papers/lyons_peres.pdf#page=492). From **every** starting word a path of length at most \(R\) to the sampled endpoint exists except with probability at most \(2/\sqrt D\). This supplies no algorithm for finding one.

[Theorem 6](equivalence.pdf#page=11) assumes B at rate \(2^{-n^\gamma}\) plus the project word lemmas. Suppose that at every large even width some two length-\(l\) connected prefixes with \(l\log n=o(n^\gamma)\) have distance above \(2R\) after at least an inverse-polynomial fraction of uniform common suffixes. Then E follows. Publish the suffix together with the endpoint from either prefix. The two small balls are disjoint on the good suffixes. Conditioning the B test on one prefix at a time bounds the computational gap by \(2(M-3)d^{2l}\beta_n\) at polynomial size overhead. This supplies the additional pair of Theorem 3.

For the stronger all-suffix conclusion, [Lemma 7](equivalence.pdf#page=12) gives a sufficient test on **one padded instance**. With \(P\) a list of \(M-l\) known equal pairs, a lower bound above \(H+M(M+1)\) on \(\operatorname{dist}_{2M-l}(UP,VP)\) suffices for distance above \(H\) under every common two-sided context of total length \(M-l\). The proof turns the spare pairs into the two contexts and their inverses, replays a proposed path once and undoes the setup. Use \(H=4T\) for the original target or \(H=2R\) for Theorem 6. The needed single-instance lower bound is still a hypothesis.

**For an explicit decision with equal products**, [page 13](equivalence.pdf#page=13) keeps the ordinary positive law. Given B, let \(U\) consist of equal pairs and let the connected prefix \(V\) have length \(l\le n^\alpha\) with \(\alpha<\min(1,\gamma)\). Subtract \((M-l)(M-l+1)+(l/2)(M+1)\) from the distance at the fixed padding. Above \(3R\), the two distances are at most \(R\) versus greater than \(2R\) except for the radius error. Above \(2T+\lceil T/2+\sqrt{Tn}\rceil\), cap the number of nonholds on the far side. This gives exact thresholds \(T\) versus \(2T\) with stretched-exponential computational gap and an efficient sampler given the prefixes. This route uses B directly. It does not need the Boolean compiler.

## Recommended target for search

Give a solver just two shorter words on the same wires. Draw \(U\) uniformly on \(W=n^3\) slots and run the very same walk for \(t=n^6\) attempts to get \(V\). Call this law \(\lambda\). If every polynomial-size solver fails with probability at least \(n^{-1/2}\) on this experiment, for **any one** of the following tasks, then success at ordinary full path recovery is negligible.

* Give any path of at most \(2T\) edits after choosing any two-sided padding to length \(M\).
* Give any polynomial-length refutation in the specified system with fresh definitions of the Boolean constraints for differing outputs.
* Recognize equal products under the requirement that no unequal pair is accepted.

[Theorem 2](blocks.pdf#page=4) works with all \(W=\lfloor n^{2+\sigma}\rfloor\), \(0<\sigma\le1\) fixed rational, and failure \(\eta_n\) satisfying \(\lfloor M/W\rfloor\eta_n/\ln n\to\infty\). Use one insertion of independent ordinary walks on disjoint blocks. The quadratic comparison below holds with \(C=t(M-3)/(W-3)\). On a successful recovery the histories of all but a requested block can be undone. Repeated trials turn a small but noticeable conditional success into high local success. On the other hand, missing the set of locally hard inputs independently in every block is very unlikely. This route uses neither B nor private schedule information.

**Independent assumption plus a single open mathematical estimate.** Start from the code or encryption comparisons below. On \(U\) select equal letters whose intervening gates avoid their wires, at most one pair per chunk of \(n\) slots. Replace enough of these pairs by the compiled identity prefix for the refutable branch of the comparison. Run another \(t\) attempts from the resulting word and release \(U\) and this endpoint. Call this law \(\nu\). [Corollary 4](blocks.pdf#page=6) requires just
\[
  \sum_{u,v}\min\{\lambda(u,v),\nu(u,v)\}\ge n^{-1/2}
  \qquad (W=n^3).
\]
The two start marginals agree. This is the **average** conditional overlap. Any test that never accepts different products must accept \(\nu\) only negligibly by the independent assumption. It therefore fails on \(\lambda\) sufficiently often for amplification. [Page 7](blocks.pdf#page=7) also gives a version with a pseudorandom generator when private refutations are unnecessary.

[Corollary 5](blocks.pdf#page=9) gives an existential decision consequence for the exact ordinary positive law. Add the hard contradiction to both planted systems and assume the overlap for that modified plant. Some law on connected pairs at distance greater than \(2T\) is then indistinguishable from the ordinary pair. Its density relative to the simulated negative law has a polynomial upper bound. Efficiently realizing the change of density and preserving the marked erasure needed for B remain open.

### What the overlap reduction preserves

[The sharper comparison](blocks.pdf#page=8) places one local negative at a uniform block among \(m=\lfloor M/W\rfloor\) blocks and uses the hidden time insertion below. Call this negative law \(\xi\), the local computational gap including defaults \(\delta\), and the overlap \(o\). Every test satisfies
\[
  \Pr_\mu[A]\le km\,\Pr_\xi[A]+km\delta+k(1-o)^m+\rho^k,
  \qquad \rho^2=\frac{8t(M-3)M\ln d}{(W-3)(\lfloor T/k\rfloor+1)}.
\]
Charge success to the first coordinate in the common mass of the local laws. The chance none exists is \((1-o)^m\). A verified path accepts no negative, so stretched-exponential precision for the independent comparison also gives [stretched-exponential search bounds](blocks.pdf#page=10) in the stated parameter range. For a general test we still need minimax and density adjustment. Those steps give a single law with negligible advantage.

### One geometric question with a near converse

[Theorem 9](blocks.pdf#page=14) gives a way to study overlap without constructing a sampler or a coupling. Use \(W=n^3\), \(h=\lfloor n^{55/8}\rfloor\) and the shorter ordinary and planted positive laws at time \(h\). This uses a longer permitted local time than the first example. Delete any fraction at most \(n^{-17/32}\) of all words and any sets of observations with combined probability below \(n^{-1/2}\) in those two experiments. Is there still a common start with two surviving endpoints joined in at most \(\lfloor n^{1/8}\rfloor\) parallel layers of fixed-product edits avoiding all deleted words, including at the endpoints?

An affirmative answer gives overlap at least \((1-1/\ln n)n^{-1/2}\) after \(\lceil h n^{-1/16}\rceil\) more attempts. Conversely, overlap \(n^{-1/2}\) at \(h\) suffices for the surviving connection with the deletion budget for observations reduced by \(n^{-17/32}\). This is an open property of the plant. [Page 11](blocks.pdf#page=11) also identifies a necessary nondeterministic certificate condition for the generator version. [Pages 12–13](blocks.pdf#page=12) give an alternative via partial couplings and a benchmark where that bound is unconditional.

**A necessary boundary.** At the stated width an \(O(n^{-2})\) fraction of words contains any window supported on at most seven wires. Delete them all. Remaining paths preserve the canonical trace under commutation and equal-pair cancellation by the computer-assisted classification. The [projected overlap](blocks.pdf#page=17) is therefore a necessary upper bound on the deletion threshold. Also, for the unequal-product construction, independent security implies overlap at most \(O(t/n^5)+\operatorname{negl}(n)\) after \(t\) local attempts. Local times \(o(n^{9/2})\) cannot suffice for the \(n^{-1/2}\) target.

## A smaller experiment with the original time horizon

The [local embedding](local.pdf#page=4) is a direct transfer for both search and two-sided decision. Read the schedule backwards from the leftmost \(n^3\) slots. Keep every window touching this interval. At each boundary crossing enlarge it by three slots. Stop after \(n^3\) crossings. Within the scanned segment the retained attempts can move ahead of the others by commuting disjoint windows.

The local challenge has \(4n^3\) slots, order \(n^6\) redraws and \(n^3\) public counts. These specify how many interior draws occurred between successive boundary crossings. Simulate the remaining prefix backwards by reversibility and the omitted steps forwards. The outer observer sees only the two full words. The resulting gap loss is exponentially small. The local search premise permits the solver to choose **any** suffix to length M and find any path of at most \(2T\) edits after appending it. A hard local decision alternative with distance greater than \(3T\) under every suffix gives an explicit hard negative law against the ordinary experiment, preserving efficient sampling. These local hardness statements are open.

For [B](local.pdf#page=7), reverse the two ordinary endpoints to make the extra redraw terminal. It then commutes with every omitted update. Two marked local variants on at most \(8n^3\) slots suffice. For search at interval scale \(q=o(n^{5/2})\), the support classification rules out the corresponding assumption. The proof does not settle \(q=n^3\).

The [second part](local.pdf#page=9) constructs many independent intervals by scanning within disjoint blocks. [Theorem 5](local.pdf#page=14) amplifies weak search failure and [Theorem 6](local.pdf#page=17) turns weak two-sided decision hardness into an existential hard negative law. These use public local counts. The shorter ordinary experiment above avoids them for search and uses a sharper bound when the overlap premise is available.

## A second transfer using a hidden insertion

For a transition rule \(L\) on the same full words, define the quadratic form
\[
  Q_L(f)=\sum_{x,z}L(x,z)(f(x)-f(z))^2.
\]
Let \(p_L(2T)\) be the best probability of producing **any** proof of at most \(2T\) edits on a uniform root and an \(L\) endpoint, allowing polynomial circuit overhead. If \(Q_L\le C Q_K\) for the actual ordinary kernel \(K\), then for every \(1\le k\le T\)
\[
 \boxed{\displaystyle
 p_{\rm ord}(T)\le k\,p_L(2T)+
       \left(\frac{8C M\ln d}{\lfloor T/k\rfloor+1}\right)^{k/2}.}
\]
The two public words fed to the ordinary algorithm have the correct length and the comparison bounds its success at the original time. For each block, take the common mass of ordinary transitions and transitions with a single hidden insertion. The uncovered mass contracts in an absolute matrix norm using entropy growth from every individual state. A positive telescoping sum charges the first common block to a reduction needing just one challenge. The unknown kernel may even depend on the prover. Its sampler and the common mass are never called.

**Concrete search premise.** Cycle through the four offsets, redrawing all disjoint windows at one offset independently in each of \(r=n^2\) rounds, with no extra holds. Assume negligible success at the \(2T\) path task given the two endpoints. The comparison holds with \(C=4r(M-3)\), including the noncommuting layers. Taking \(k=n\) suffices. The resulting success bound on the ordinary input is negligible. Stretched-exponential rates also transfer with an adjusted exponent.

**Robust worst-case alternative.** At \(r=\lfloor n^{6/5}\rfloor\) allow arbitrary legal choices at the same offsets. Fix any polynomial solver and any starting set of density at least \(n^{-a}\), for each fixed positive integer \(a\). Exclude arbitrary later words with total count across the layers at most the number of allowed starts divided by \(n^{1/5}\). Require **one** remaining legal history on which the solver fails to find any \(2T\)-step proof. At every large even width this premise suffices for strong one-wayness of F. At the same depth independent layer hardness implies the robust premise by a union bound. There is no assertion of that implication between different depths. The [weaker version](transfer.pdf#page=16) gives inverse-polynomial failure only.

**Weighted alternative.** At \(r=\lfloor n^2/(\ln n)^3\rfloor\) charge arbitrary nonnegative costs to later words and times with total budget half the size of the starting set. Require a failing history of cost below one. [Theorem 20](transfer.pdf#page=25) uses linear programming duality to pack these histories with \(O_a(\log n)\) congestion. As before, independent layer hardness at that depth implies the premise and the premise yields strong one-wayness of F.

**Boundary.** The eight-wire classification and a local probability argument give a polynomial path finder of success at least \(\exp(-O(r/n))\) for independent schedules through \(O(n\log n)\). At constant depth a dynamic program solves every supported instance. These results restrict the auxiliary hypotheses. Neither applies to the ordinary time \(M^3\).

## Two independent sources for the planted branch

The [encryption route](encryption.pdf#page=2) requires a public test for an opening as one and a short local refutation from the private key for encryptions of zero. Average correctness alone is insufficient. We verify the private proof condition on a simultaneous-correctness version of [Regev's subset encryption, Section 5](https://courant.nyu.edu/~regev/papers/qcrypto.pdf#page=32). The published security statement is uniform. Our polynomial-size nonuniform and stronger quantitative premises are explicit additional assumptions. This is a security implication. No hardness claim for these parameters is proved here.

The [exact premise](proof.pdf#page=7) compares \((H,He)\) and \((H,u)\) for uniform binary \(H\) of dimensions \((4s^2+1)\times6s^2\), a uniform weight-\(s\) error and an independent uniform syndrome. This is a specified parameter choice of the fixed-weight dual LPN family. We make no unconditional claim about it. The comparison builds two Boolean input laws, one with an explicit satisfying assignment and one with explicit disjoint parity contradictions. A controlled word uses zero tests on its work wires as part of the computed function. A local refutation with fresh gate definitions turns into a polynomial-length four-slot path. All edits preserve the permutation also on other initializations of work wires.

On the refutable side the sampler can exhibit a short path. On the satisfiable side it can exhibit a physical disagreement. To make both sides equivalent one can conjoin the same hard contradiction on disjoint variables. The satisfiable side then gives a robustly distant equivalent pair. This needs the extra lower bound. The code assumption alone does not produce those distances.

The unheated insertion concentrates the endpoint on a tiny set of syntactic prefixes. The full quadratic comparison must therefore fail. For \(k=\lfloor n^c\rfloor\), \(b=\lfloor T/k\rfloor\), a different sufficient estimate is
\[
  1-\operatorname{TV}(K^b(x,\cdot),LK^b(x,\cdot))\ge n^{-a}
\]
outside a negligible fraction of iid roots for some \(0\le a<c<12\). Then the residual is bounded by the exceptional fraction plus \(\exp(-\Omega(n^{c-a}))\). The [estimate](transfer.pdf#page=12) is open. It includes no quantification over algorithms.

[Theorem 21](transfer.pdf#page=28) shows what would upgrade numerical overlap to an efficient two-sided decision transfer. Find efficient binary tests on an ordinary block and on a simulated insertion block which select the same subprobability, up to a sufficiently small averaged error. The second test cannot use hidden challenge coins. Simulate the first selected block by rejection, using the walk backwards before the challenge. This gives the exact ordinary positive law against an efficient negative sampler. Numerical overlap supplies such tests without an efficiency bound. Their efficient implementation for the two planted examples remains open.

## The missing implication from search to decision

1. A verified path finder yields a Boolean test with no false positives. A one-sided test may recognize a true pair without knowing any path.
2. With the true law fixed, negligible acceptance of all one-sided tests rejecting every connected pair at distance greater than \(2T\) is **equivalent** to existence of some indistinguishable distribution on those negative pairs. This is a minimax statement for nonuniform circuits. The law can require inefficient sampling. [Theorem 18](transfer.pdf#page=23) gives a sufficient robust recognition hypothesis for it.
3. For the specific B assumption, choose a fixed window and a fixed involution of its product classes. Allow a score in \(\{-1,0,1\}\) with sum at most zero on two partnered false pairs. Its positive even part gives a one-sided recognizer. Its odd part is exactly the additional local prediction problem up to polynomial factors. For unequal products as false pairs the [decomposition](decisions.pdf#page=4) is \(P\le C\le L,\ \beta\le L\le C+2(M-3)\beta\) with polynomial overhead. Here P is path success, C is one-sided coverage, L is the paired score optimum, and \(\beta\) is the marked B gap. For connected distant pairs use the one-edit threshold adjustment in the theorem.
4. The earlier implication [from the particular average equivalence law to B](../20261221-200020-circuit-equivalence/proof.pdf#page=6) uses erasure of a chosen window. A minimax distribution need not have this property. The [Boolean iO implication](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) still relies on B with a stretched-exponential exponent and the separate project compiler theorem.

[Theorem 12](proof.pdf#page=17) refutes the distribution-free implication. It keeps the near experiment identical, changes the far experiment only, and preserves **both one-word marginals exactly**. On the modified law agreement of \(n\) inversion parities gives success at least \(1-e^{-\Omega(n)}\). The first word is left untouched. The sampler uses it to correlate independent order choices in isolated terminal redraws of the second word. The argument gives no decision rule for the original unmodified experiment.

### A prediction task on negative examples alone

[Theorem 4 and Corollary 5](orientation.pdf#page=9) assume an auxiliary hard positive versus negative decision and an additional smoothing bound. Among \(m^3\) blocks sample hidden insertion counts \(i^3\) with probabilities given by absolute Lagrange coefficients at zero. Their sum is at most six. Use the negative challenge at the first insertion and implement a coefficient's sign by an involution of the first word. The two prediction alternatives consist entirely of negative pairs. Under the two premises, predicting this local change is equivalent to B at stretched-exponential precision up to polynomial overhead. The local prediction guarantee remains open.

[Proposition 6](orientation.pdf#page=12) instead yields two genuine labeled samplers. With extra space between interpolation nodes the near sampler can use the exact ordinary law with probability \(1-O(n^{-\sigma})\). Dropping the remaining draws may cost inverse-polynomial error. For the planted application the stronger smoothing premise on [page 11](orientation.pdf#page=11) is unproved.

## Two useful secondary results

* [The canonical pair](decisions.pdf#page=9) of the stated local proof system and the promise of a short Toffoli path versus a disagreeing input reduce to one another with polynomial blowup. Both labels’ witnesses map forward. This is a worst-case statement. The positive input to the original stationary walk is special.
* [The single-mask alternative](consequences.pdf#page=9) starts from a pseudorandom generator, which strong ordinary search hardness supplies by an external theorem. At each index, if no mask has a short path certifying disjointness of two shifted ranges, a uniform mask gives a robust distant prefix except with probability at most \(2^{-j}\). If just one does, its path as advice gives an indistinguishable planted near-versus-unequal decision with sampler-known witnesses. It does not choose which alternative holds, nor does it give the ordinary affirmative distribution. [Pages 3–8](consequences.pdf#page=3) give a related version using uniform samplers and existential paths.

## Claim ledger

| Claim | Status | Assumptions | Evidence or artifact | Independent check | Action |
|---|---|---|---|---|---|
| Positive transfer with one hidden insertion | Proved author argument | Finite symmetric positive semidefinite K, stated comparison | [Theorem 1](transfer.pdf#page=2) | Exact noncommuting matrices, stochastic domination and residual powers | Promote for review |
| Depth-linear comparison | Proved author argument | Prescribed layers, independent redraws | [Proposition 5](transfer.pdf#page=7) | All 363 short products of three test projections | Keep |
| Ordinary weak and strong one-wayness | Conditional | Separate deletion or large-start hypotheses | [Theorems 13 and 15](transfer.pdf#page=16) | Disjoint packing and quadratic form checks on 1024 failure sets | Review assumptions |
| Shallow independent layer hardness | Refuted through \(O(n\log n)\) | Local classification | [Theorem 2](boundary.pdf#page=5) | Labeled counts, truth tables, actual fixed-length paths | Exclude these depths |
| Robust distance against all suffixes | Conditional | Propositional lower bound or stated worst-case assumption, project word lemmas | [Theorem 7](proof.pdf#page=12) | Suffix cancellation and disjoint-register isolation | Keep scopes |
| Guarded local proof simulation | Conditional on project word lemmas | Local deductions, fixed guard and sufficient public budget | [Theorem 2 and Lemma 3](proof.pdf#page=3) | Local gate equalities, all dirty inputs via linear basis, local deductions | Review full compilation |
| Planted computational comparison | Conditional | Specified dual LPN, guarded compiler, extra geometry for equal products | [Theorem 6 and Corollary 8](proof.pdf#page=11) | Small row laws, thresholds, coset identities | Keep scoped |
| Full comparison for the unheated plant | Refuted | Prefix length as specified | [Proposition 7](transfer.pdf#page=10) | Indicator of the output set and zero-time point mass | Reject |
| Typical-row overlap for that plant | Unresolved | No estimate proved | [Page 12](transfer.pdf#page=12) | Finite residual and quantile controls only | Open |
| One-sided recognition and existence of a negative law | Proved author argument | Nonuniform circuits, negligible accuracy | [Theorem 18](transfer.pdf#page=23) | Minimax and empirical rounding with explicit size loss | Keep |
| Signed local score and B | Proved inequalities | Negative-set thresholds as stated | [Theorem 2](decisions.pdf#page=3) | Rank involutions and 2526 ternary score controls | Keep |
| Ordinary F implies B | Unresolved | No reduction proved | [Discussion](decisions.pdf#page=12) | Changing only the joint law supplies a boundary case | Open |
| B plus existence of an OWF suffices for ordinary F | Conditional | Direct path and comparison lemmas, external OWF-to-PRG result | [Corollary 6](consequences.pdf#page=13) | Parameter and quantifier check | Keep rate explicit |
| E iff B and a quantitative classical pair | Conditional on project word lemmas | Direct construction and connected-prefix comparison | [Theorem 3](equivalence.pdf#page=6) | Hash moments, likelihood probabilities, entropy bounds | Promote for review |
| Local schedule transfer | Proved author argument | Counts exposed locally, suffix allowance for search | [Theorem 1](local.pdf#page=4) | 32,224 small schedules | Keep |
| Coupling with unchanged marginals | Proved construction | A far sampler with the indicated distance and initialization | [Theorem 12](proof.pdf#page=17) | Exact sign orbits and default case | Reject generic implication |
| Private proof for planted encryption | Conditional for hardness | Passive security with explicit size and rate, compiler | [Theorem 2](encryption.pdf#page=2) | Modular identities, interval bounds and boundary case | Keep |
| Efficient decision transfer by two flags | Conditional | Matched subprobabilities, high coverage, auxiliary hardness | [Theorem 21](transfer.pdf#page=28) | Exact simulated acceptance and normalization | Flags open |
| Cubic interpolation and local prediction | Proved reduction with two premises | Auxiliary gap and quantitative smoothing | [Corollary 5](orientation.pdf#page=10) | Noncommuting matrices and exact weights | Last prediction open |
| Multiple independent intervals | Proved author argument | Exact clocks and two-sided contexts | [Lemma 4 and Theorems 5–6](local.pdf#page=12) | Small schedule, interleaving and amplification enumerations | Keep |
| Weak failure on ordinary shorter words suffices for F | Conditional | Any one of three explicit lower bounds | [Theorem 2](blocks.pdf#page=4) | Tensor comparison and amplification checks | Promote for review |
| Average overlap with heated planted words | Unresolved | Code, encryption or generator premise for the application | [Corollary 4](blocks.pdf#page=6) | Chunk extraction and overlap inequalities only | Prioritize |
| Decision for exact ordinary versus some distant law | Conditional | Modified overlap, hard contradiction, independent comparison, project word lemmas | [Corollary 5](blocks.pdf#page=9) | Two-sided cancellation, distance budget, minimax bound | Efficient reweighting open |
| Stretched-exponential search from overlap | Conditional | Auxiliary security at the requisite rate | [Corollary 6](blocks.pdf#page=10) | First common coordinate expansion on 27,000 outcomes | Preserve rate |
| Surviving paths and overlap | Proved author argument | Fraction and time parameters of statement | [Theorem 9](blocks.pdf#page=14) | Exact minimum-cost covers on four-state examples | Open for actual plant |
| Smaller distance threshold for E | Conditional | B, stated word lemmas, polynomial fraction of good suffixes | [Theorem 6](equivalence.pdf#page=11) | Chebyshev expansion and radius checks | Promote for review |
| Two-sided padding at additive cost | Proved author argument | Same width, length increased by context size | [Lemma 7](equivalence.pdf#page=12) | Exact construction on 33,680 inputs | Keep |
| Explicit ordinary versus distant equivalent decision | Conditional | B and one fixed padded instance above the threshold | [Page 13](equivalence.pdf#page=13) | Distance budget, legal defaults and nonhold tail | Keep separate from E |
| Early-time overlap for the unequal-product plant | Refuted for target \(n^{-1/2}\) at \(t=o(n^{9/2})\) | Auxiliary security and finite classification | [Page 17](blocks.pdf#page=17) | Stationarity at the updated window, union bound | Exclude these times |

## Finite controls and reproduction

The final local verification reproduced all 287 records byte-for-byte, rebuilt all eleven PDFs with matching text, and checked that the 106 links to PDF pages resolve to existing files and valid page numbers in this workspace. The inventory covers every file added by this run. No production sampler changed. These are deterministic proof controls. There is no random seed. The universal four-letter statement uses the explicit bounded-support completeness proof in the [boundary note](boundary.pdf#page=3). The other checks do not prove any asymptotic security, proof lower bound, or mixing assertion. No complete implementation of the guarded compiler is claimed.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Guard and extension operations | All-input word identities | Checked | Inapplicable | 1536 assignments via register basis, 46080 local conjugation rows, 2401 bounded implications | Keep |
| Suffix and isolation | Temporary derivations | Checked | Inapplicable | 546 padded cancellation tests and 18960 isolation inputs | Keep |
| Matrix transfer | Finite Markov kernels | Product preserved in Toffoli test | Inapplicable | 243 five-slot words, comparison and survival inequalities for noncommuting and asymmetric examples, 21762 density caps | Keep |
| Trace reduction | Words connected by commutations and pairs | Checked | Inapplicable | All listed patterns on 7–12 wires and 21760 five-wire test words | Keep |
| Local schedule | Coupling of the exact T-attempt endpoint law | Product preserved | Inapplicable | 32,224 schedules and mark relocation with suffix checks | Keep |
| First selected block | Acceptance mass and rejection law | Abstract kernels | Inapplicable | 32 exact tests, including nonzero mismatch | Keep |
| Affine test | 3-CNF truth separation | Logical identities | Inapplicable | All small affine matrices, offsets and subsets plus 129 pairs of laws at each of four lengths | Keep |
| Independent intervals | Factorization with private traces | Checked for toy contexts | Inapplicable | 162,066 schedules, 28,812 interleavings, 65,812 success sets | Keep |
| Shorter ordinary walks | Tensor comparison and average overlap implication | Chunk moves checked | Inapplicable | Eight tensor checks, 9477 small chunk words and 1800 overlap estimates | Keep |
| First common coordinate | Product law domination | Abstract distributions | Inapplicable | 27,000 outcomes including zero and full overlap | Keep |
| Surviving connection | Time-shift inequalities | Abstract kernels | Inapplicable | 9216 exact deletion comparisons, including disconnected examples, plus numerical heat estimates | Keep |
| Endpoint radius and two-sided padding | Distance and word identities | Slides and pair changes checked | Inapplicable | 645 exact row bounds and 33,680 padding setups | Keep |

Base commit `2fd03c2d382715024983f6dbe1bc3a86f889259d`. Python 3.14.4, standard library only. pdfTeX 3.141592653-2.6-1.40.28 from TeX Live 2025/Debian. The log and square-root diagnostics have tolerances of \(10^{-14}\), \(10^{-13}\) or \(10^{-12}\) as recorded. Matrix inequalities use rational arithmetic and exact positive-semidefinite tests. Rounded residual values are display fields.

Run `bash verify.sh` here to regenerate the **287 records** in a fresh temporary directory, compare each raw file byte-for-byte, rebuild the eleven documents and check their text matches the archived PDFs. The script prints the temporary output path. The equivalent generation commands are below. They use no random seeds.

```sh
python3 -B check.py > results.jsonl
python3 -B check_more.py > more.jsonl
python3 -B check_transfer.py > transfer.jsonl
python3 -B check_packing.py > packing.jsonl
python3 -B local_patterns.py 7 > patterns.jsonl
python3 -B check_orientation.py > orientation.jsonl
python3 -B check_arithmetic.py > arithmetic.jsonl
python3 -B check_local.py > local.jsonl
python3 -B check_amplification.py > amplification.jsonl
python3 -B check_blocks.py > blocks.jsonl
python3 -B check_flags.py > flags.jsonl
python3 -B check_equivalence.py > equivalence.jsonl
mkdir -p /tmp/toffoli-22
for name in guide equivalence blocks local transfer proof orientation boundary encryption consequences decisions
do
    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/toffoli-22 "$name.tex"
    cp "/tmp/toffoli-22/$name.pdf" .
done
```

## File inventory

This run added only the following 49 files in this directory. The working tree had existing changes. They are outside this inventory. Relative links to earlier notes and the main paper assume the current repository directory structure.

| Document | Source | Subject |
|---|---|---|
| [guide.pdf](guide.pdf) | [guide.tex](guide.tex) | Five-page guide |
| [equivalence.pdf](equivalence.pdf) | [equivalence.tex](equivalence.tex) | Quantitative characterization and the original experiment |
| [proof.pdf](proof.pdf) | [proof.tex](proof.tex) | Guarded construction, distance, code and counterexample |
| [transfer.pdf](transfer.pdf) | [transfer.tex](transfer.tex) | Ordinary search, worst-case robustness, decision and efficient sampling |
| [blocks.pdf](blocks.pdf) | [blocks.tex](blocks.tex) | Weak failure on shorter words and average overlap |
| [local.pdf](local.pdf) | [local.tex](local.tex) | Interval embedding, amplification and bounded density for decisions |
| [encryption.pdf](encryption.pdf) | [encryption.tex](encryption.tex) | Alternative planted decision from provable correctness |
| [decisions.pdf](decisions.pdf) | [decisions.tex](decisions.tex) | One-sided and paired scores, canonical NP pair |
| [consequences.pdf](consequences.pdf) | [consequences.tex](consequences.tex) | Path removal and the consequences of strong F |
| [orientation.pdf](orientation.pdf) | [orientation.tex](orientation.tex) | Interpolation, local prediction and decision mixtures |
| [boundary.pdf](boundary.pdf) | [boundary.tex](boundary.tex) | Exhaustive local classification and shallow schedules |

| Script | Raw data | Records |
|---|---|---|
| [check.py](check.py) | [results.jsonl](results.jsonl) | 37 |
| [check_more.py](check_more.py) | [more.jsonl](more.jsonl) | 25 |
| [check_transfer.py](check_transfer.py) | [transfer.jsonl](transfer.jsonl) | 34 |
| [check_packing.py](check_packing.py) | [packing.jsonl](packing.jsonl) | 6 |
| [local_patterns.py](local_patterns.py) | [patterns.jsonl](patterns.jsonl) | 7 |
| [check_orientation.py](check_orientation.py) | [orientation.jsonl](orientation.jsonl) | 57 |
| [check_arithmetic.py](check_arithmetic.py) | [arithmetic.jsonl](arithmetic.jsonl) | 17 |
| [check_local.py](check_local.py) | [local.jsonl](local.jsonl) | 6 |
| [check_amplification.py](check_amplification.py) | [amplification.jsonl](amplification.jsonl) | 9 |
| [check_blocks.py](check_blocks.py) | [blocks.jsonl](blocks.jsonl) | 34 |
| [check_flags.py](check_flags.py) | [flags.jsonl](flags.jsonl) | 32 |
| [check_equivalence.py](check_equivalence.py) | [equivalence.jsonl](equivalence.jsonl) | 23 |

The three remaining files are [plan.md](plan.md), [verify.sh](verify.sh) and this [report.md](report.md).
