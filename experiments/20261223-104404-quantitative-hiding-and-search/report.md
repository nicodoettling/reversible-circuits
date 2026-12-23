# Full exposure reduces to one disjoint swap or one hidden position

**Verdict — promote for mathematical review.** Start with the [36-page guide](guide.pdf), the [whole-record proof](whole.pdf) and the [search proof](position.pdf). These are author arguments. Independent mathematical review is pending. The original security assumption remains open. All changes in this run are confined to this directory.

## Conclusion of the run

[Theorem 1](whole.pdf) reduces Assumption B to predicting **one order bit from three complete wire records at one duration**. Draw the iid root \(X\) and its ordinary endpoint \(Y\) after \(T=M^3\) attempts. Uniformly reinterleave \(X\) at its per-wire orders, obtaining \(Z\), and make one ordinary attempt to obtain \(Z'\). Give the wire record of \(Y\) and the wire records of \(Z,Z'\) in random order. Security means success at most \(1/2+2^{-n^\gamma}\) for some fixed positive exponent against every nonuniform polynomial-size predictor, eventually at every even width.

This bound and B imply each other, separately for classical and quantum predictors on classical records. The proof removes all interleaving cuts from this game and drops the additional clock premise of the earlier argument. The principal new steps are [expansion for first and last contacts](contacts.pdf), [the conditional variance inequality](curvature.pdf) and [the transfer using two accuracy parameters](whole.pdf#page=3). These require independent mathematical review. The [two-record version](whole.pdf#page=8) retains a single moving cut with a short product on the initial side.

**The security gap remains.** This is an equivalence, with no derivation of the prediction bound from a standard assumption. The project compiler still requires a stretched-exponential advantage bound. Ordinary search hardness for some short path does not give the prediction bound. The positive-gate spectral estimate below concerns products of iid gates and supplies a separate guarantee for oracle queries to a hidden random mask.

## A gate-guessing game equivalent to B

[The gate-guessing theorem](guess.pdf) has one answer and an exact chance baseline. In a layout with three fields of length three and all others of length four, choose a neighboring triple and quadruple as on page 1. Draw their products and all other products from an iid word. At the boundary end of the quadruple, choose a gate uniformly among all \(r\) distinct feasible gate names. Fill the word uniformly given those data and run the ordinary walk for exactly \(T\). The observer receives the layout, the initial products and the terminal products in a fixed layout. **An upper bound of \(\mathbb E[1/r]+2^{-n^\gamma}\) on success for all polynomial-size nonuniform guessers is equivalent to B.** This is prediction above chance, not inversion of the entire walk. Uniform choice among names generally changes the initial word law.

For a completely [ordinary iid stationary trajectory](forecast.pdf) one can instead ask when a single gate is more likely to be \(T(1,2\to3)\) than indicated by its four-block product alone. The observer sees only the products. The score is selection times the centered indicator, averaged without conditioning on selection. A moving cut transfers this inequality to all ordinary windows. The [six exceptional starts](forecast.pdf#page=5) can borrow isolated gates from the exterior. No extra hint about the order in adjacent fields is needed. The question restricted to a single fixed four-slot phase remains separate.

[A second variant](longforecast.pdf) retains each wire's orders in blocks of \(\lfloor n^{1-\alpha}\rfloor\) slots, with a moving cut and at most one short product on the first word. The remote word has a fixed partition. It has the same two equivalences for every fixed rational \(0<\alpha<1\). Both results concern classical or quantum tests on classical data, depend on the earlier fixed-time transfer proofs, and leave the computational forecast bound open.

## Full linear block length at the same time

[The transfer argument](reach.pdf) upgrades the wire-record forecast, gate guessing and three-record games to blocks of \(n\) letters, or \(n^{1+o(1)}\), at the original \(T\). The first stage uses short signed averages whose absolute weights barely exceed one. The second stage carries an already small nonnegative score back in time with the relative time estimate and uses only stochastic steps. The new comparison permits \(Q\le n^{6+o(1)}\) in the two variance bounds. Earlier restrictions on field length in the individual notes state the reach of the earlier proofs.

## A sharp spectral gap for the actual positive gates

[The positive-Toffoli walk has gap Θ(1/n²)](optimal.pdf) on the alternating group of all weight-at-least-two strings. More generally the order is Θ(1/nᵏ) for any fixed k ≥ 2 positive controls. This uses [Note 115, Theorem 1.1](https://github.com/anthropics/crypto-notes/blob/main/notes/000115-reversible-circuits-spectral-gap/reversible-circuits-spectral-gap.pdf#page=1) on an unrestricted subcube. Choose k target bits and add independent random degree-k polynomials in the other bits. Every specified triple of active strings lands simultaneously in the subcube with the target bits all one with probability bounded below by a positive constant. Commuting projections then control entire layers of disjoint three-cycles, and six layers suffice for every even permutation.

For k = 2 a length-\(n^4\) iid mask has error \(2^{-\Omega(n^2)}\) against \(o(n)\) adaptive [classical or quantum queries](optimal.pdf#page=7), forward and inverse, on the active domain. This is a guarantee for the mask's permutation. It does not address exposure of the syntax or the fixed-product rewrite chain.

## What the linked results give for ordinary precision

* The earlier [positive-gate comparison](positive.pdf) places the gap between \(c/n^5\) and \(2/(n(n-1)(1-1/|D|))\) on the alternating group of the strings \(D\) of weight at least two, using [Note 115, Theorem 1.1](https://github.com/anthropics/crypto-notes/blob/main/notes/000115-reversible-circuits-spectral-gap/reversible-circuits-spectral-gap.pdf#page=1). A moving correction tracks the images of the \(n+1\) fixed states. Its [positive implementation](compile_active.py) costs \(O(n^2)\) per unrestricted three-wire gate. This walk multiplies permutations. B instead preserves them.
* [A alone hides arbitrary positive actions](action.pdf), one transformed key with full syntax, both directions, for each fixed polynomial length bound. The proof uses an iid suffix, applying the hidden-first-letter operation on a prefix at every step. The sharper gap then gives a strong PRP against adaptive classical oracle queries on \(D\). Compare [Note 127, Definition 6.1](https://github.com/anthropics/crypto-notes/blob/main/notes/000127-permutable-prp-from-owf/permutable-prp-from-owf.pdf#page=8). This is a fixed family of domains and an even action class. Revealing the original key would change the experiment.
* [A and B at ordinary negligible error](small.pdf) give public-key encryption of bits secure against adaptive chosen-ciphertext attacks, subject to the project path and separate mask theorems and [Note 33, Theorem 1.1](https://github.com/anthropics/crypto-notes/blob/main/notes/000033-pke-from-small-obfuscator/pke-from-small-obfuscator.pdf#page=1). A supplies a generator through inverse order bits. For the compressing obfuscator, fix a polynomial bound on compiler size first and then take a large enough constant times log size for the input length. The resulting path still has polynomial length. A is an extra security premise here. General iO from B alone currently uses a stretched exponent.

## A classical game with one answer for two paths

[The common-answer theorem](answer.pdf) draws two independent histories of \(2b\) attempts from the same iid root. A prover sees both histories and submits one word. An efficient randomized verifier then checks the word against just one uniformly selected history, using fresh private coins. The condition says that **the best prover matches or exceeds the acceptance rate of an ordinary honest continuation**, up to \(2^{-n^\eta}\). It may be unbounded, depend on the verifier and use any word.

At \(b=M^2\) this condition implies B at \(T=M^3\). At \(b=T\) it gives the same security at \(MT\). Allowing some polynomial duration, it is equivalent to B and also to one efficient prover working for all verifiers and witnessing two valid paths, apart from stretched-exponentially rare failures. This holds for ordinary randomized classical verifiers and, separately, quantum ones. The verifier sees the selected prefix in full. The continuation tape is used only for the separate feasibility check.

[Deleting null attempts](answer.pdf#page=6) unconditionally leaves enough space to reverse both paths and run a common fresh segment. [The acceptance inequality](answer.pdf#page=3) is the missing security condition. A verifier beats every common answer when the first two blocks contribute substantially more conditional variance than the last. Along an actual trajectory this yields a Fibonacci recurrence. The theorem converts the earlier coupling question into an explicit one-sided optimization problem.

## What holds for that game without any hardness premise

[Two histories can have an efficient common terminal](colors.pdf) at block length \(M^2\) if their verifiers see the terminal through specified adaptive queries. For instance, each history can choose a decision tree asking at each step whether the target of a gate lies in the first half of the wires, for up to \((1-\alpha)(\log_2 n)/2\) queries. The verifier knows its entire history. The strategy is known to the prover. Each observation agrees with an honest continuation up to stretched-exponential total variation. [The proof](colors.pdf#page=9) subtracts one unconditional transcript law from two conditional laws. A signed empirical distribution gives an efficient sampler at the full precision required.

[Even the exact name of a repeated gate](repeats.pdf) can be learned at one adjacent gap chosen **privately** after commitment, with a special symbol for unequal letters, when the block length is \(T\). The conditional probability of each specified pair \(gg\) is within 1% of \(1/d^2\) at each gap from almost all stationary roots at any fixed polynomial lag at least \(n^{10+\alpha}\). The [prover](repeats.pdf#page=7) can match each such observation at stretched-exponential precision. Both theorems supply legal paths from both histories and preserve the true permutation. They leave the complete terminal description open.

## A single sufficient condition without assuming time hiding

[The confidence theorem](confidence.pdf) observes one stationary trajectory at \(0,b,2b\). Exchange the first two snapshots according to a private fair coin. An observer can name the middle snapshot or abstain. Assume that for some \(\eta>0\), no polynomial-size observer can answer on at least \(2^{-n^\eta}\) of trials and get at least **two thirds** of those answers right. This remains a new computational premise.

* At \(b=M^2\) it gives B at \(T=M^3\). At \(b=T\) it gives the required marked hiding after \(MT\) attempts, still sufficient for the Boolean compiler. No separate unmarked time hypothesis enters this implication.
* For **some polynomial** spacing the condition is equivalent to marked hiding at **some polynomial** duration. One may alternatively forbid [nearly certain responses](confidence.pdf#page=6) on polynomially many independent triples sharing the same hidden coin.
* Use arbitrary polynomial-size quantum tests for quantum B. For classical B the equivalent condition uses only [two specified measurements](confidence.pdf#page=2) of ordinary classical procedures. A classical signed estimator represents their probabilities in expectation. The proof does not provide an ordinary classical response bit with that law.

The key is the [two-row variance table](confidence.pdf#page=4). If neither row yields a reliable answer, the first block contributes at most \(3/5\) of the second block's contribution up to a stretched-exponential allowance. The older two-block argument amplifies this along a single honest path. A proof of this confidence premise from a standard assumption remains open.

## The simpler equality problem

[One hidden pattern](point.pdf) suffices for the unequal branch of an average-case circuit-equivalence assumption. Take \(k=\lfloor n^\rho\rfloor\), \(l=2(k+1)^4\). Cancel adjacent equal letters to get the reduced list \(R\) of an iid word \(X\), conditioning only on having removed at least \(l\) letters. Give two words \(X,Y\). For equality draw \(Y\) by the usual walk from \(X\). Otherwise draw a uniform shorter word \(Q\) with the same reduced list, prepend the [explicit positive-Toffoli word](point_toggle.py) toggling one target on uniformly hidden \(x=z\) with two positive guards, and run the same walk. The permutations disagree on exactly a \(2^{-k-2}\) fraction of inputs.

**At the stated stretched precision, this assumption is equivalent to B and the small-margin worst-case SAT bound H**, separately for classical and quantum tests, subject to the project word lemmas. Its implication to B uses only the [square comparison](squares.pdf) and cancellation. The converse [isolates a witness and masks all variables](point.pdf#page=7). Squaring the difference of two acceptance means avoids a sign or multiplicity issue when isolation fails. B is used on the zero-witness and unique-witness cases. This is a conditional worst-case reduction. The construction of the decision samples needs no smaller walk, formula, or preliminary redraw layer.

[Free resampling](free.pdf) gives a separate two-word equivalence to B. Compare the ordinary stationary pair with one in which the source for the terminal is redrawn uniformly at its entire reduced list. The [tree sampler](sample_free.py) is exact. For example, `python3 -B sample_free.py 4 7 0 1 2` draws on four abstract involutions and gives the size of the specified fiber. Its target concerns cancellation only. The [transport proof](free.pdf#page=5) uses rare intervals of nested cancellations, reversible two-tile moves and a compact inverse record. It also permits shortening the word and inserting any sufficiently short prefix connected to equal pairs.

## An independent result at the same physical actions

[The verifier version](verifiers.pdf) preserves exactly the joint law of \(X\), both permutations and the label above. With a quantitative hard-core bit of an injective function this version has an efficient, secure sampler. A separate bounded-error worst-case SAT lower bound of \(2^{u^\kappa}\) gives a single secure law, possibly inefficient to sample. These conclusions need no B. The verifier version can even publish its verifier, prefix and ordinary walk history.

The **lists** have changed. On the equal branch the starting list for the terminal is a word for a false verifier followed by a fresh shorter realization at the reduced list. [Restoring just this branch to the ordinary stationary pair](verifiers.pdf#page=6) at the required computational precision is equivalent to B for suitable small pattern exponent, on the two-list view. The independent proof cannot supply this step.

## A chosen change and a precomputed inverse

[The parity tree](inverse.pdf) gives a transformed key that hides application of the pattern operation for a **public chosen address**. It uses a fixed register layout. One such operation moves \(2^{n-k-2}\) points. Both directions of the permutation are evaluable from the single issued key. For an inverse prepared at transformation time, an ordinary quantitative generator suffices. For a particular inverse factor prepared **before** the address is chosen, security is equivalent to B under the same generator hypothesis. With polynomially many chosen addresses the [even case](inverse.pdf#page=7) is independently secure, and the odd case again requires B. The base permutation can be made a strong PRP by composing it with an independent strong PRP.

This is a restricted construction in the one-key sense of [Note 127, Definition 6.1](https://github.com/anthropics/crypto-notes/blob/main/notes/000127-permutable-prp-from-owf/permutable-prp-from-owf.pdf#page=8). The correlation between a root parity and the syntax of one correct inverse is intentional. The example locates what ordinary key security alone leaves open. It does not show that a general-purpose permutable PRP implies B.

## A concrete condition on pairs of histories

[Matched paths](histories.pdf) can start from the two stationary neighboring words and end at exactly the same word. For prescribed prefix and suffix lengths with sum at most \(n^{10-\alpha}\), \(0<\alpha<1\), requiring each to look honest even with both those parts public is **equivalent to B**. The elementary construction uses a reverse prefix and a marked step in the private middle. Under B its proof uses the fixed-time estimate.

For **entire** tapes, [a sufficient condition](histories.pdf#page=5) asks whether any two efficiently recognized sets of histories with probabilities summing to more than \(1+2^{-n^\gamma}\) must contain a pair with identical public starts, mark and terminal. The unconditional excess bound is \(O(n^{-4}\sqrt{\log n})\). [If this condition fails despite B](histories.pdf#page=6), the disjoint image sets admit short nondeterministic verification and impose a lower bound on average separation error. [The finite minimax theorem](histories.pdf#page=8) gives one matching law fooling many tape tests when a larger circuit budget is available. It allows changing the marked-pair law, which is itself tested. The open implication from an independent assumption is not assumed.

## Products of growing fields at both ends

[The product theorem for a single swap](pruning.pdf) uses only products of contiguous fields at both ends. With fixed \(0<\alpha<1\), start at lengths of order \(n^{1-\alpha}\). Where the certificate fails, recursively report the two child records, stopping always at four. [The choice to split](pruning.pdf#page=3) is determined by the product. Make the same fixed disjoint swap across a uniform public cut between four-slot cells, with the last singleton allowed. The exterior includes the products at the exposed sides of the cut. Redraw uniformly at the filled record, run the ordinary walk for exactly \(T\), and give only the terminal product record.

Hiding this one bit is **equivalent to B**. There are \(O(n^{3+\alpha})\) root fields. [Only \(O(n^{2-\alpha})\) additional products](pruning.pdf#page=8) are needed except with failure exponentially small in \(n\). The extra subdivisions matter. A reduction for the large fixed fields alone is unresolved.

## Exact global sampling up to linear length

[The component theorem](trees.pdf) extends the global result below to \(m\le c n\) for an absolute \(c>0\). This is an existence result in expected polynomial bit time for exact sampling. No favorable practical constant or strict polynomial cap at stretched-exponential precision is claimed. [Every connected identity](trees.pdf#page=3) of length \(k\) uses at most \(k+1\) wires. Equality forces a doubled incidence tree. Two noncommuting chords cannot cross. [The chord recursion](trees.pdf#page=5) counts these trees through logarithmic size. [The assembly argument](trees.pdf#page=11) covers everything else with weighted proposals and verifies entire connected components. The Python sampler below implements the simpler square-root method only. The new [checks](check_trees.py) test the counting steps, with no claim of an optimized linear-length implementation.

## Exact global sampling on compact gates

[The global sampler](global.pdf) draws a uniform length-\(m\) positive-Toffoli identity word in expected polynomial bit time in \(n,m\) at \(m\le\sqrt n/32\). This is a separate unconditional sparse result. It includes odd lengths from five on at \(n\ge4\). It uses neither the compiler nor B. The [reference implementation](sample_identity.py) uses zero-based wires, rightmost gate first, and can be run with `python3 -B sample_identity.py 65536 8`. The method is rejection sampling. There is no worst-case time bound and runtime outside the sparse guarantee may be large.

The key count charges an exponential verification only to the number of distinct control pairs writing to a wire that is itself read. For \(n=4,m=5\), all 311,400 proposal descriptions yield precisely the 240 distinct identities among the 248,832 words, each exactly once. For \(n=5,m=4\), the count is 2,100. These checks are outside the sparse runtime range and test exactness only.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Component assembly | Global uniform positive-Toffoli words | Yes | Uses no Hurwitz orbit, all words have support | [Tree and assembly checks](trees.jsonl) | Promote for review |
| Weighted rejection on control pairs | Global uniform positive-Toffoli words | Yes | Not a Hurwitz walk, all words have support | [Multiplicity checks](global.jsonl) | Promote for review |
| Conditional linear extensions | Uniform certified product fiber | Fixed product, two reversed representatives give identity | No transposition orbit used | [Full classes](rigidity.jsonl) | Promote for review |

## A stronger conditional result

[The rigidity theorem](rigidity.pdf) uses a local support condition. Any two, three or four gate positions must involve at least twice as many wires as positions. Agreement on **all inputs of weights two and three** then forces the complete gate multiset and the order of every noncommuting pair, even for an arbitrary competitor without that support condition. The entire same-length product class has an exact expected-polynomial uniform sampler. The event holds with probability tending to one for iid \(k=o(n^{5/4})\), including every fixed multiple of \(n\). This improves the simpler certificate below.

## A conditional sampler directly on compact gates

[The sparse-input certificate](light.pdf) uses inputs of Hamming weights two and three. For every certified length-\(k\) positive Toffoli product, **all** representatives of that length are exactly the linear extensions of a recovered partial order. The [exact sampler](light.pdf#page=5) runs in expected polynomial time. A strict polynomial-time version has arbitrarily small prescribed variation. This applies to every incidence forest and to a class of products with cycles. For iid words with \(k/n\to c<\infty\), the pass probability tends to \(\exp(-5c^2-16c^3)\). In particular it tends to one at \(k=o(n)\).

An identity word made of two independent representatives with one reversed is uniform given that its left half has the prescribed product. Global uniformity would require sampling that product with the square of its representation count. Nonempty identity products themselves fail this certificate. The finite checks compare every full product class in the stated cases and include conservative rejections.

## A single disjoint swap with compressed endpoints

[The fixed-cut proof](seam.pdf) combines the disjoint swap and compression conclusions. Alternate short fields of length four storing only the product with long fields of length \(\lfloor n^{1-\alpha}\rfloor\) storing only the ordered wire lists, for fixed rational \(0<\alpha<1\). Choose a public uniform boundary. Prescribe \(gh\) or \(hg\) on the two slots meeting there with \(g=T(1,2\to3)\), \(h=T(4,5\to6)\). Give the exterior record. Reconstruct uniformly from the filled record, run the ordinary walk for exactly \(T\), and give only the terminal record. **Hiding this one bit is equivalent to B.**

At the product level the two factors change by insertion and cancellation of the same involution \(\Gamma=gh\). The [alignment proof](seam.pdf#page=5) connects the wires of the two proposed edits to a small component of nearby letters. All remaining letters in that neighborhood can pass the component freely. This brings a general four-letter edit to a short field at a cost that preserves stretched precision. The proof uses the fixed-time norm comparison and bypasses the earlier square identities.

## Main compression result at exactly one duration

[The three-record theorem](records.pdf) keeps **both endpoints compressed at the original \(T\)**. Fix any rational \(0<\alpha<1\). Cut the word into blocks of length \(\lfloor n^{1-\alpha}\rfloor\) at either of two public offsets. The record \(\mathcal R\) gives the ordered list on every wire separately in each block. Draw the ordinary pair \(X,Y\). Draw \(Z\) uniformly among interleavings consistent with \(\mathcal R(X)\). Make one ordinary attempt \(Z\to Z'\). Give just
\[
        \mathcal R(Y),\quad\mathcal R(Z),\quad\mathcal R(Z')
\]
with the last two fields in random order. Hiding that order at the manuscript's resources is equivalent to B. There is no public mark, time comparison or auxiliary observation.

An equivalent [unmarked stationarity question](records.pdf#page=2) draws independent uniform interleavings at both records of the original pair. Give the resulting two words either as drawn or after one private lazy attempt at one private random endpoint. The proof uses the [longer time estimate](analytic.pdf#page=3), [reverse-trajectory bound](interval.pdf#page=9) and a [new summation over times](records.pdf#page=8) in the proof alone. These reductions preserve polynomial size and a positive stretched exponent. Neither decision bound follows here from an independent assumption.

## The earlier direction argument

[The fixed-time result](analytic.pdf) removes the earlier margin for blocks of \(\lfloor n^{1-\alpha}\rfloor\) gates for any fixed rational \(0<\alpha<1\). Choose the first cut after a full block or one letter earlier. At exactly \(T\), take the ordinary pair \(X,Y\). Draw \(Z\) uniformly given the ordered wire lists of \(X\) within each block. Make one ordinary attempt to obtain \(Z'\). Give \(Y\) and just the two block wire records for \(Z,Z'\) in random order. Hiding that order at the manuscript's resources **is equivalent to B**. One can give only the wire record of \(Y\) too if the public time is uniform in \([T,T+\lceil n^\eta\rceil]\) for any fixed rational \(\eta>0\).

A [finite difference estimate](analytic.pdf#page=3) for symmetric lazy kernels moves security back by \(n^{10-\alpha}\) attempts in this regime. It uses the continuous semigroup only inside the proof and estimates the discrete correction separately. Under time hiding the same argument controls the [suffix variance](analytic.pdf#page=8) for efficient scores of sufficiently small final energy through that larger length.

## A sufficient direction test without time hiding

[The interval proof](interval.pdf) retains the wire lists in blocks of \(n\), using two public offsets. For a public random time \(s\) in \([T-n^{11},T]\) take an ordinary stationary pair \(X,Y\). Draw \(Z\) uniformly given the block wire lists of \(X\) and make just one ordinary attempt to obtain \(Z'\). Give the wire lists of \(Y\) and those of \(Z,Z'\) in random order. Hiding that order at the paper's resources **suffices for B at \(T\)**. One can instead use the single duration \(T-n^{11}\) if one keeps the remote list \(Y\) fully ordered.

The same argument permits an earlier margin \(\lceil n^{10+\eta}\rceil\) for any fixed \(0<\eta<2\). The converse starts at \(T\). The proof does not identify those times. It tracks the future conditional means of one test along the walk, and uses the [maximal inequality](interval.pdf#page=9) to charge the reverse entropy loss relative to its final squared norm.

## Earlier criterion with a clock and three wire records

[The later proof](whole.pdf) removes the extra clock premise in this subsection.

[The joint criterion](persistent.pdf) is equivalent to B at the original size, precision and time. The first premise hides \(T\) versus \(2T\) in an ordinary pair of complete words. For the other, form an ordinary pair \(X,Y\) at distance \(T\). Uniformly reinterleave \(X\) given its ordered wire lists to get \(Z\), then make one ordinary attempt to obtain \(Z'\). Give just the three wire records for \(Y,Z,Z'\). Hide whether the last two were exchanged. This requires neither the true gate orders between unrelated wires nor a public mark in the second premise.

The [weighted estimate](persistent.pdf#page=4) charges the entropy of an entire reverse trajectory relative to the mean square of a score which is stable along the path. This controls even very rare responses. The [conditional edge sampler](persistent.pdf#page=7) collapses the altered gates to one event, and samples the resulting partial orders in proportion to their numbers of extensions. Capped waiting times and rejection give stretched-exponential precision without needing exact counting. Both computational premises remain open.

## A conditional uniform sampler on compact words

[Record each wire's ordered gate list](trace.pdf). Given that record, a fresh uniform interleaving is a uniform linear extension and can be sampled to stretched-exponential precision in polynomial time. The sampler uses the path coupling of [Bubley and Dyer, Section 3, pp. 83–85](https://www.math.cmu.edu/~af1p/Teaching/MCC17/Papers/linext.pdf#page=3), with its hypotheses and proof checked on [pages 3–4](trace.pdf#page=3). **B is equivalent to indistinguishability of the original initial word and that fresh interleaving given the full terminal list.** It also suffices to do this separately inside blocks of length \(n\), at two specified offsets. This uniform sampler is for the prescribed wire orders. It does not sample the entire fixed-product class.

* [About \(M\log_2 n\) bits of order remain](trace.pdf#page=6) after the wire lists are given, up to \(O(M)\) bits, except with failure exponentially small in \(n\).
* For the actual walk at \(T=M^3\), [with those block records](trace.pdf#page=7), the terminal carries only \(O(n^{-1}\ln^2 n)\) additional nats about **all** that order, unconditionally. The statistical error of replacing the starting interleaving is \(O(n^{-1}\sqrt{\ln n})\).
* For a single global wire record, [successively revealing the cuts](trace.pdf#page=9) bounds that information by \(O(n^{7/3}\ln^{4/3} n)\). The computational bound at the compiler's precision remains open.

## Stronger recovery bound, even with the schedule

[The smooth entropy theorem](orders.pdf) gives \(M\log_2 n-O(M)\) bits of conditional min-entropy with exceptional probability \(\exp(-\Omega(n^2/\ln^5 n))\). It allows the full terminal, the wire lists in blocks of \(n\), a finer record with independently permutable groups, and even the hold and proposal locations. Redraw choices stay private. Any \(L\) guesses recover the initial word with probability at most that exceptional probability plus \(L\,2^{-M(\log_2 n-O(1))}\). The proof uses a hierarchy of intervals where disjoint gates can be permuted and pays for the swaps by averaging over the iid law.

[Without the schedule](orders.pdf#page=10), encode these orders by a factorial rank. Hiding the low \(M(\lfloor\log_2 n\rfloor-A)\) bits given the rest, for a sufficiently large fixed \(A\), is equivalent to B. A public random hash gives statistical security for almost that many bits. The hash can lose the particular bit used by the converse, so this is not a proof of B.

## The shortest local move

[Two adjacent gates on disjoint wires](swap.pdf) suffice. At a public uniform gap in \(M-2\) public iid gates, insert \(gh\) or \(hg\) with \(g=T(1,2\to3)\) and \(h=T(4,5\to6)\). Give the entire terminal list after the original walk. Hiding that order at the paper's resources is **equivalent to B**, with no change in any gate count. Average one extra ordinary proposal on two lists which differ by one such swap. [Exactly one proposal remains](swap.pdf#page=3), yielding a change of name for a repeated gate. This uses six disjoint helpers found in a short neighboring part of the iid exterior.

The [single-gate search version](swap.pdf#page=6) inserts only \(g\) at a private uniform gap, giving the interval of gaps reachable without crossing its three wires. Its random-guess baseline is \(9/n+O(n^{-2})\). The [squared posterior bias](swap.pdf#page=8) for the disjoint swap is \(O(n^{-8}\ln n)\) unconditionally. This extends the independent trial theorem below to \(n^8\) complete records for this choice of binary channel.

## A search problem with no public mark

[Where was the repeated gate inserted?](position.pdf) Fix \(g=T(1,2\to3)\). Draw a public list \(E\) of \(M-2\) independent uniform gates. Insert \(gg\) after a private uniform number \(J\) of letters, independently of \(E\). Run the ordinary walk for \(T\) attempts and give only \(E\) and its full terminal list \(Y\). The precise search bound
\[
           \Pr[\widehat J(E,Y)=J]\le1/(M-1)+2^{-n^\gamma}
\]
is **equivalent to B**. The baseline is the success of a random guess. [A balanced bit](position.pdf#page=10) defined using \(J\) and the public list works as well.

Sliding an equal pair preserves every multiplicity. The key [ten-row certificate](position.pdf#page=4) uses one extra ordinary attempt to convert indistinguishability under slides into a change of name at the left boundary. [Three patterns of seven repeated gates](position.pdf#page=7) then supply arbitrary helpers. The proof uses only a constant number of slots prescribed in an iid context at each comparison. The finite checker uses exact integer cancellation and reconstructs both orders of the forced words. During development its dictionary entry for \(L\) was mistyped and its reconstruction concatenated the two halves in the wrong order. Both checks are corrected and agree with the proof. Neither this calculation nor the earlier fixed-name result proves the computational bound independently.

## The fixed-name comparison

[One fixed choice of identity words suffices](squares.pdf). Set \(g=T(1,2\to3)\) and \(h=T(4,5\to6)\). Draw \(M-2\) iid gates, choose a uniform public insertion gap and insert \(gg\) or \(hh\) by a private fair bit. Give the entire outside list, the gap and the full result of the ordinary four-slot walk at time \(T\). Hiding this bit to stretched-exponential precision at polynomial size is **equivalent to B**. This applies to both classical and quantum tests on classical samples. It also gives a worst-case to average-case comparison for the position and the two gate names, with the outside data still iid. It gives no worst-case reduction from arbitrary SAT inputs.

The [three-gap identity](squares.pdf#page=4) compares ordinary walk averages by inserting squares at three positions and canceling unaffected proposals. An [additive relation](squares.pdf#page=6) then lets two [unique words with a common suffix](squares.pdf#page=7) eliminate every remaining local correction. A constant number of spare squares suffices to [extend this to the actual iid word](squares.pdf#page=9). This is an algebraic proof, independent of the twelve-wire computation and of any spectral estimate. The key input is that security at time T automatically gives security at time T+1.

The [earlier two-letter argument](pairs.pdf) also assumed hiding of adjacent commuting swaps. It uses a finite support classification, including all 6,396 four-letter representatives of two disjoint gates on twelve wires. The square proof removes both the extra assumption and that enumeration dependency.

## A direct search and prediction comparison

Take \(m\le n^5\) [independent copies of the repeated gate experiment](samples.pdf). Give an independent uniform public binary address \(a_i\) for each copy. Its choice of square is the bit \(a_i\cdot s\) of a common uniform secret. Give a one-way image \(f(s)\). The full record of each trial is public, with its own outside list, position and terminal list.

* [Any-preimage hardness](samples.pdf#page=5) is equivalent to ordinary quantitative one-wayness. The simulation also works on one worst-case satisfiable instance simultaneously for every planted witness.
* Predicting the bit at \(a_1+\cdots+a_t\) is equivalent to the [ordinary quantitative hard-core bit](samples.pdf#page=8) for every \(t\ge n^\eta\), \(\eta>0\). At \(1\le t=n^{o(1)}\) it is equivalent to that hard-core bit **and B**. All these equivalences are at stretched-exponential precision against polynomial-size circuits.
* The [single-square squared bias](samples.pdf#page=3) is \(O(n^{-5}\ln n)\) unconditionally. When the one-way image is omitted, for \(t=\lceil\log_2 n\rceil\) we obtain [unconditional prediction excess](samples.pdf#page=9) at most \(2^{-\Omega((\log n)^2)}\) even with \(n^5\) trials. A stretched-exponential upper bound at polynomial size would be equivalent to B.

## The independent prediction result

[The hard-core bit experiment](hardcore.pdf) uses \(n\) private fair choices \(Z\) at actual adjacent repeated pairs in an iid word. The observer \(V\) gets candidate names, all other initial gates and the complete terminal word. Given an independent uniform \(k\)-bit string \(s\), \(k=\lceil n^\alpha\rceil\), a public one-way image \(f(s)\), a uniform matrix \(A\), the mask \(u=Z+As\) and a direction \(r=A^\top h\), predict \(r\cdot s\). Each coordinate of \(h\) is one independently with probability \(p\), conditioned on nonzero. The direction is marginally uniform for every \(p\). There is no need to give \(h\) to the solver.

* [Any-preimage hardness survives this entire release](hardcore.pdf#page=6) under quantitative one-wayness at polynomial size, at every \(p\). There is also a [worst-case SAT statement](hardcore.pdf#page=10). Omitting the one-way image gives a statistical guarantee for a public random sketch of \(n-k\) independent linear forms.
* Given the ordinary quantitative Goldreich–Levin bit guarantee, [prediction is hard](hardcore.pdf#page=8) for every \(np\ge n^\eta\) with fixed \(\eta>0\). At \(p=1/n\) the prediction bound is equivalent to B. The [single exceptional Fourier term](hardcore.pdf#page=7) is the gap between the ordinary premise and the sparse result. Quantitative quantum one-wayness at polynomial size, or classical one-wayness with the indicated subexponential size bound, suffices for the ordinary premise. The classical source can be based on the stated worst-case assumption of Note 79.
* [The rate comparison](rate.pdf) narrows the gap. For sufficiently small fixed \(\eta>0\), take \(p=n^{-1+\eta}\) and \(q_0=(1-p)^n\). Under that ordinary premise, the prediction excess is at most [\(q_0 O(n^{\eta-5/2}\sqrt{\ln n})\)](rate.pdf#page=9) by a sharpened entropy and moment calculation. Replacing this polynomial saving by \(2^{-n^\gamma}\) for some positive \(\eta,\gamma\) would prove B. No matching lower bound is claimed. An [unconditional coupling](rate.pdf#page=2) leaves at most \(O(n^{4/5})\) possibly relevant choices except with probability \(e^{-\Omega(n^{4/5})}\).

[One uniformly chosen bit](hardcore.pdf#page=12) \(Z_i\) given \(V,i\) suffices for the equivalence to B. The other \(n-1\) candidate pairs remain public with their true choices hidden. In the matrix experiment the direction may be a single random row of \(A\), even without its index, under the same ordinary premise. The proof uses a [second moment](hardcore.pdf#page=11) of a projected test. The initial argument charged the approximation error once per parity, which need not give a small total. The correction tests parities through twice the projection degree to bound this second moment on the true distribution.

## A two-part route through ordinary walk duration

[The clock note of December 21](../20261221-141808-unmarked-clock/proof.pdf) already compares B with hiding the time between two unmarked ordinary endpoints at ordinary negligible precision or against larger tests. The new [shift comparison](time.pdf#page=5) equates hiding T versus T+1 with hiding T versus 2T even at the manuscript's resources. At those resources the clock implication to B still needs a second step.

* [B is equivalent to hiding time and a weak conditional Poincaré inequality](time.pdf#page=16). For an iid root \(X\) and two independent length-T endpoints \(U,\widetilde U\), compare the mean square difference of an efficient score \(h(X,\cdot)\) across these two endpoints with the same quantity across \(U\) and one further local step from \(U\). Any polynomial factor plus stretched-exponential additive error suffices alongside the clock assumption. Under B the factor T works.
* [Two independent continuations](time.pdf#page=10) give an exact alternative. In one branch the two length-T runs start at the public root, in the other they start at the same hidden word after T steps from that root. Compare the probability that a single test applied independently to each pair of root and endpoint accepts both times.
* [One shared hold coin](time.pdf#page=12) suffices even with two independent roots. Both individual pairs have exactly the ordinary length-T law. Only on a location collision at one private attempt among the first \(n^5\) do the two walks reuse the same hold decision. A sum of squares removes cancellation between locations. No schedule is disclosed.

[Sliding a window of length T along one stationary trajectory](geometry.pdf#page=2) proves the variance inequality unconditionally if either the score is symmetric or changes in both words count. The remaining case can be restricted to [centered scores](geometry.pdf#page=4) that are stable under walking the second word but nearly vanish in mean under walking the first. An alternative only requires the one-sided estimate for [a known fixed square](geometry.pdf#page=6) with public iid exterior, under time hiding.

[The hitting theorem](hitting.pdf#page=4) gives an unconditional fact about the actual local dynamics. From iid letters the walk visits every specification of any fixed number of slots in polynomial time, except with failure exponentially small in \(n\). This yields the [conditional one-sided estimate](hitting.pdf#page=5) for any score having one forcing pattern of bounded size at each public root, under time hiding. A test after averaging over a fresh entire walk need not have that property. This limitation prevents a conclusion for general B.

[The scale comparison](scales.pdf) splits the second condition into \(O(\log n)\) inequalities, each allowing a polynomial factor. Compare two independent endings after a common prefix against two endings sharing half the remaining attempts. The required relative inequality holds [unconditionally for every bounded score](scales.pdf#page=4) through suffix lengths \(n^{6-\eta}\), for each fixed \(0<\eta<1\). At the larger scales the [posterior overlap](scales.pdf#page=6) and [fresh conditional path](scales.pdf#page=8) comparisons would suffice. These are open sufficient conditions. Direct overlap fails for suffixes of length two even though the variance comparison holds there.

## A stronger bound on the late part of the walk

[The relative time theorem](bridge.pdf) improves the preceding suffix range to \(n^{10-\eta}\) without a time hypothesis, for every bounded score. On any symmetric half-lazy chain of \(N\) states, let \(p_t\) be the probability of any fixed event on the two endpoint states at lag \(t\), and set \(u=\ln(1/p_t)\) when positive. Then \(t|p_t-p_{t-1}|\le 12p_t\sqrt{u(\ln N+u)}\). The proof reads the same weighted path in both directions. The formulas include the nonuniform reversible version.

Under the unmarked time hypothesis with gap \(2^{-n^\gamma}\) at one step, for \(0<\gamma<1\), this controls the variation of smoothed tests for suffix lengths through order \(n^{10+\gamma/2}/\sqrt{\ln n}\). The [remaining variance comparisons](bridge.pdf#page=8) involve only longer suffixes. The diagnostic initially overflowed when converting very large horizons to binary floating point. The final threshold calculation uses decimal arithmetic with 500 digits.

## Can a predictor answer only when it is sure?

[Selective middle prediction](selective.pdf) is a new way to state the second premise alongside time hiding. Run one ordinary stationary path and take snapshots at \(0,T,2T\). Randomly exchange the first two slots by a fair coin. A predictor may abstain. Require that it cannot both answer with probability at least \(2^{-n^\eta}\) and be wrong on at most \(2^{-n^\lambda}\) of its answers, for some fixed positive \(\eta,\lambda\). This plus ordinary time hiding is **equivalent to quantum B**. For classical B, take [one specific measurement](selective.pdf#page=2) using a classical circuit inside a superposition. Its mean is a signed combination of ordinary classical test expectations. The argument does not implement its rare response by ordinary classical sampling. Both versions use only classical input triples. The [fixed confidence version](selective.pdf#page=7) with error at most a third works as well.

## The polynomial likelihood threshold is already strong

[The two-to-four block theorem](doubling.pdf) resolves the polynomial case left open in the earlier overlap analysis below. For \(n^\alpha\le L\le n^A\) and \(1\le C\le n^B\), a stretched-exponential tail \(e_C\) alone forces **statistical** marked hiding at a polynomial duration. Under the project's Boolean compiler and statistical collapse argument this implies \(\mathsf{NP}=\mathsf{coNP}\). This includes \(L=T,\ C=n^{100}\). No time-hiding premise is needed for this implication.

The [new argument](doubling.pdf#page=2) applies the relative time estimate to just the last block of reverse entropy. Data processing bounds its cost at every later time. Hence low row overlap, rare at lag \(2L\), stays rare at \(4L\). The earlier coupling then applies. The [short cycle](doubling.pdf#page=6) explains why small durations require care. At superpolynomial thresholds the number of coupling blocks need no longer be polynomial.

[The threshold distinction](alphabet.pdf) is necessary for general local chains. For any superpolynomial allowance there are irreducible projection walks on iid ternary words, with adjacent-pair and single-site redraws, having zero likelihood tail at every lag at least \(n^3\) but no stretched statistical hiding at any polynomial duration. The rare event is a prefix of zeros. The example uses a special boundary rule, outside the group model of B.

## Earlier geometric criterion

Take three successive samples \(U,X,V\) on an ordinary stationary trajectory, spaced by a polynomial \(L\ge T\). Write \(P=K^L\) and consider the probability
\[
             e_C=\Pr[P(X,V)>C P^2(U,V)].
\]
At \(C=n^{100}\), stretched-exponential smallness of this probability [would suffice given time hiding](overlap.pdf#page=9). It would also suffice to control the spread of two ordinary endpoint distributions as in the [one-root estimate](overlap.pdf#page=5).

At \(C=3/2\), the same tail bound is [equivalent to statistical hiding at some polynomial horizon](overlap.pdf#page=11), allowing a polynomial change of duration. The [coupling](overlap.pdf#page=3) tries repeatedly to make two continuations identical and controls how often they lose their common mass. Under the Boolean compiler the stronger bound would imply \(\mathsf{NP}=\mathsf{coNP}\). The new theorem above settles the implication of the larger ratio at long lags. Neither the larger-ratio estimate for the actual walk nor the time premise is proved.

## The precise link with decomposability

[The fixed-cut experiment](cut.pdf) changes two neighboring factors from \(Dg,gE\) to \(Dh,hE\). This inserts and cancels the **same fixed involution** \(\Gamma=gh\). Give the boundary, the triple products \(D,E\), and all other initial four-letter products. At the final cut E is the empty product. Fill all fields uniformly at the chosen products before walking and expose only the terminal products. Hiding this change is again equivalent to B. The [prefix permutation key](cut.pdf#page=6) translates it into an exact one-key comparison. Even ordinary pseudorandomness of the permutation would not supply the required security of the accompanying terminal record.

## Only products at both ends

[Only block products at both ends](products.pdf) are needed, at the exact original time. Starting at the first letter keep the products of consecutive groups of four and the single leftover letter in each word. Select a uniform adjacent pair of fields in the first record and disclose its index. Ask whether the pair was replaced by a fresh decomposition drawn at its local rewrite component, weighted by the number of ordered realizations. A single fair choice between two such decompositions suffices. Another equivalent test [fills the touched fields independently and applies one specified four-slot update](products.pdf#page=4). Neither version releases an ordered representative at either end. The [fixed-time extrapolation](products.pdf#page=7) costs at most two in total absolute weight over the whole iteration. The [joint likelihood argument](products.pdf#page=5) doubles the one-sided moment scale. This reduction works at one partition and requires no compiler theorem.

The initial proof allowed a public range of later walk lengths. Resampling the second word need not commute with its evolution. The revised argument uses squared interpolation nodes and a direct comparison of binomial tails to remove the extra time parameter. There is also a [growing packet version](products.pdf#page=10) at both ends. The ordinary four-slot walk is always unchanged.

## Keeping the terminal list in plaintext

[Four blocks suffice](four.pdf). Use the original stationary law and the initial products of a disjoint layer. Give independent candidate pairs at four blocks forming two neighboring pairs, which can be far apart. Keep all other choices private. B is equivalent to the [four-bit search bound](four.pdf#page=9) \(1/16+2^{-n^\gamma}\) on guessing the entire vector or to hiding every nonempty parity of these choices. Equivalently, resample every block of the displayed initial list to get \(Z\), then ask whether the observer can distinguish \((KZ,Y)\) from \((Z,KY)\). The proof projects onto a local set of coordinates and uses a variance inequality with a reference law that advances through time. This result improves the earlier growing-support requirement on the original law.

[Four choices also suffice with longer private orders](packets.pdf). Group successive blocks into packets of length \(b=n^{o(1)}\) divisible by four. For each packet with pairwise disjoint supports, disclose only its unordered gates. For the others keep the four-slot products. The same four-choice experiment is equivalent to B. If \(b=\Theta(n^c)\) for \(0<c<1/10\), a packet guarantee with exponent above \(6c\) suffices for B. On typical words the unselected disjoint packets carry at least \((1-o(1))M\log_2 b\) bits of order before observing the terminal. The first toy count overlooked a second disjoint gate set on the same wires. The corrected independent count gives 48 ordered disjoint words across two sets.

[Stationarity after erasing all representatives](stationarity.pdf) gives a separate equivalence. From a stationary pair \(X,Y\), replace every block of one phase in the displayed first word by a fresh representative of its product, obtaining \(Z\). Compare \((Z,Y)\) with \((KZ,Y)\), where the single extra step is ordinary and lazy. Give no mark and no original block orders. For the four phases, this is equivalent to B. The [local corollary](stationarity.pdf#page=10) uses one marked block with at most four additional letters of neighboring phase blocks in the original sampling law. The proof uses the spatial moment estimate but neither the signed prefix expansion nor the Boolean compiler.

**Only one marked candidate pair is needed under a specific small change to the private sampling law.** The observer gets the mark, its two candidates, the block products, uncovered letters and the terminal list. For each other block one specified quadruple has relative weight \(1-2^{-\lceil\log_2 n\rceil^2}\) and all others weight one, normalized within its product class. The [template](tilt.pdf#page=3) is a deterministic function of the initial permutation on the all-ones input. There is no exterior answer or extra seed. [Theorem 1](tilt.pdf) gives a two-way equivalence to B. The difference in the starting law is smaller than every inverse polynomial, but potentially much larger than the precision B requires. The exact zero-change question is open.

Fix any rational \(0<\alpha<1\). Choose a disjoint layer of four-slot blocks at one offset. Publish each block product, the uncovered letters and the full terminal list. At a fixed nonempty set of at most \(n^\alpha\) of those blocks, publish two independent representatives apiece. A private fair bit in each pair selects the input. All other representatives are private and fresh at their products.

**Assumption B is equivalent to hiding the parity of the selected bits** with stretched-exponentially small prediction excess at every polynomial circuit size, uniformly over sets and phases. This holds for classical or quantum tests in their respective versions. [Theorem 1 and Proposition 4](sparse.pdf#page=7) use no independent cryptographic assumption. The proof covers all initial gate indices becoming public again. The products are a substantial part of the public record.

A [single actual candidate pair](onebit.pdf) is enough with one extra yes-or-no question. Give an independent uniform reference word. Reveal whether any other disjoint window of the layer matches it exactly in all four slots. Alternatively, [give a reference sampled with no exterior matches](onebit.pdf#page=6) and omit the extra bit. In either case hiding the one marked choice is equivalent to B. The [majority version](onebit.pdf#page=7) asks whether the marked choice agrees with the private majority of the others. The guarantee with just the one candidate pair and no further information about other orders remains unresolved.

There is also a [classical whole-string search equivalent](sparse.pdf#page=9). For some fixed \(0<\alpha,\eta<1\), set \(k=\lfloor n^\alpha\rfloor\) and use exactly \(k\) selected blocks. The required probability of guessing the actual vector is at most \(2^{-k}(1+2^{-n^\eta})\). This is a relative bound. A generic \(2^{-\Omega(k)}\) upper bound does not suffice. The randomization from the worst-case vector to a uniform one is exact. It does not randomize arbitrary worst-case SAT instances into iid Toffoli words.

## Reuse and the high-weight side of the theorem

There is a [two-word time-direction formulation](direction.pdf). A deterministic involution J drawn from no extra coins changes at most one quadruple of a word, preserving the permutation. Start uniform, apply J and run the ordinary walk. Give the start and end in random order. Hiding which came first is equivalent to B with a constant loss going from time-direction hardness to B. The proof uses an [exact calculation under wire renaming](direction.pdf#page=6) and [many differing exterior targets](direction.pdf#page=4). The ordinary channel without J is exactly reversible. The different question about distinguishing lag T from T+1 at the same polynomial budget stays open.

The [four-word formulation](reuse.pdf) uses two iid initial words and two terminal words. The records share a hidden phase. Before the ordinary walks each makes a disjoint layer of optional redraws with private fair decisions. Compare independent decisions with reusing the first coin at each position independently with probability \(1/m\), for \(m\) positions. All redraw values and ordinary coins are independent. Detecting one reused decision **in expectation** is equivalent to B. One can instead [compare two retention rates in a single pair](reuse.pdf#page=4), or [use only the products and two terminal words](reuse.pdf#page=6).

For a single record, any private \(t\)-wise independent fair decisions for \(t=\lfloor n^\alpha\rfloor\) suffice to give the ordinary independent pattern's public law to stretched-exponential **statistical** error. An explicit [short seed](limited.pdf#page=4) uses \(O(t\log n)\) bits. Comparing reuse of exactly the same seed with fresh seeds in two independent records is again equivalent to B. [Theorem 4](limited.pdf#page=6) gives statistical hiding of every specified parity of more than \(t\) candidate choices. It also gives a deterministic public linear extractor losing only \(O(t\log n)\) bits. These results use the new signed approximation to the full law.

## What worst-case SAT buys

The [exact worst-case condition](margin.pdf) is a small-margin lower bound H for SAT. For some fixed \(\kappa>0\), every polynomial-size solver at each large length \(a\) has a circuit input of description length at most \(a\) with success at most \(1/2+2^{-a^\kappa}\). In either the classical or quantum model, under the project word lemmas, **E iff B and H**. In the quantum model H is equivalent to worst-case hardness of recovering a satisfying assignment at the corresponding success scale. Under B an equivalence gap \(g\) above the transfer errors supplies a [quantum solver](margin.pdf#page=8) for every satisfiable circuit of a smaller description bound \(u\) with success at least \(g^2/[256(u+1)]\). The solver does not need advice on the sign or midpoint.

Under the project direct-word and prefix lemmas, [Theorem 2](worstcase.pdf#page=5) proves **B iff the paper's original average-case equivalence hypothesis E** assuming an almost-everywhere nonuniform circuit SAT lower bound \(2^{a^\kappa}\) for some \(\kappa>0\). This has a separate quantum version. The ordinary endpoint map becomes quantitatively one-way under the same inputs. The proof uses B twice on single polynomial-size trials and amplifies outside them. It does not derive B from the SAT premise on its own.

The [separate perfect iO argument](worstcase.pdf#page=7) gives two efficient classical samplers of disjoint supports under quantitative perfect iO and this worst-case premise. Compare [Komargodski et al., Observation 2.1 and Lemma A.1](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/iO_NPvsBPP.pdf) for the zero-circuit inversion argument. The new [quantum expansion proof](expansion.pdf) adapts the next-block method of [Haitner, Reingold and Vadhan, Theorems 4.1 and 5.1](https://salil.seas.harvard.edu/sites/g/files/omnuum4266/files/salil/files/haitner.pdf), with phase sampling as in [Adcock and Cleve, Theorem 2](https://arxiv.org/pdf/quant-ph/0108095#page=6). It uses only polynomial quantum inversion size and stretched success. Consequently the converse for the explicit public function needs **no additional generator hypothesis** given the quantum SAT bound and the project Boolean compiler proof.

## Why the quantum query model matters

[Two coherent queries](replay.pdf) to the same table with fresh publicly decodable encodings preserve ordinary search hardness up to a factor four plus a stretched-exponential error. The raw records stay fixed. If the identical encodings can be replayed, preserving hardness of any given quantum one-way function is equivalent to quantum B, assuming that function's ordinary hardness. For worst-case SAT the replay guarantee is equivalent to quantum E under the project word lemmas. The [simulation](replay.pdf#page=4) handles arbitrary entangled workspace. The step from fresh to repeated encodings on the Toffoli records is open.

## The combined quantum conclusion

Under the project direct-word and prefix lemmas, [the quantum classification](classifications.pdf) gives \(\mathsf E_{\rm Q}\iff\mathsf B_{\rm Q}\land\exists f\,\mathsf{OW}_{\rm Q}(f)\). The extra condition can equally be quantitative one-wayness of the ordinary endpoint map \(F\). Under the additional project Boolean compiler theorem, \(\mathsf E_{\rm Q}\iff\exists k,p\,\mathsf{OW}_{\rm Q}(W_{k,p})\). Both equivalences are at stretched-exponential precision against polynomial-size nonuniform quantum tests on classical samples. Neither requires worst-case SAT hardness. Under the quantum SAT bound, these statements are also equivalent to quantum B. Hardness of any of the new public functions remains open.

## Model and dependency chain

At even \(n\ge26\), \(d=n\binom{n-1}{2}\), \(M=2n^4+5\), \(w=M-3\) and \(T=M^3\). Use positive Toffolis with distinct wires and unordered controls on all inputs. Products act rightmost first. Start with independent uniform letters. Each attempt holds with probability one half, else chooses an independent uniform nonwrapping window and redraws an ordered equal-product quadruple uniformly, including self. The extra initial update at the public mark in B is compulsory in the second arm. Both arms publish the original word, the mark and the full terminal word. All schedules are private except when publication is expressly stated. There is no conditioning on identity. Kernel products in the factorization act on row distributions from the right, in chronological order.

B uses nonuniform classical Boolean circuits of polynomial size in \(n\) and a single stretched exponent against all such sizes eventually. Its quantum version uses polynomial-size quantum circuits with classical descriptions, clean ancillas, a fixed finite inverse-closed gate set and classical challenges. The quantitative guarantees can lose a fixed factor in their exponents. The [manuscript](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex) reduces the Boolean iO gap to \(2^k h(S,m) d^m w\beta/(M-m+1)\) plus finite-tape error, for \(k\) inputs and the compiler parameters defined there. Its path theorem is an author dependency for that implication. The sparse reduction is independent of the Boolean compiler.

The [short product construction](linear.pdf) gives **linear maximum word length** throughout the Boolean compiler proof. The number of edits can still be \(2^k\operatorname{poly}(S+1,m)\). The key point is the [local change of register layout and product cut](linear.pdf#page=4) without expanding a full balanced tree. A [linear-length threshold](linear.pdf#page=7) then needs no accumulated context on a carry. The [conditional rate](linear.pdf#page=11) permits width of order \(((S+\lambda+2)\log(S+\lambda+2))^{1/\gamma}\) for \(0<\gamma\le 1\). This result does not assume that the full stationary chain mixes.

The [new threshold construction](threshold.pdf) reduces the maximum word length in the Boolean path proof from cubic to quadratic in the circuit description bound. It uses one guard for all outputs. The fixed-length simulation and ordered-product lemmas remain project dependencies. The [same method](threshold.pdf#page=8) applies to the direct clause-product word in E.

1. The [positive factorization](prefix.pdf) covers all but \(O(M e^{-cH})\) of the real fixed-time kernel by a subkernel starting with an independent compulsory redraw at each layer member with probability \(1/(64H+1)\). It works entrywise. Truncating a signed approximation in total variation would have been insufficient.
2. The [spatial moment theorem](locality.pdf) controls the likelihood of an entire initial layer given final observations including the schedule. The [extension to short groups](residual.pdf) handles the residual kernel in step 1 with a factor \(H^3\) and logarithms. A comparison in squared Hellinger distance along stationary paths is enough.
3. For each fixed product record and final state expand an arbitrary full test in the orthogonal projections of its independent representative variables. The positive part from step 1 damps degrees above \(k\) by \((1+1/(64H))^{-k}\). Cut off the high likelihood tail in step 2.
4. The naive absolute error from that cut would be too large after expanding the low-degree projection. [Lemma 2](sparse.pdf#page=3) bounds the projection's second moment on the true distribution with tests on at most twice as many positions. This and entrywise domination are the two ingredients that allow the cut. For \(H=\lceil n^\xi\rceil\) and \(k=\lceil n^{6\xi}\rceil\), a sufficiently small fixed \(\xi\) works at any stretched exponent.
5. [Prediction of one fair parity](sparse.pdf#page=7) and the [relative guessing criterion](sparse.pdf#page=9) follow by averaging the unselected representatives and filling out a vector with one parity constraint. Even one sampler of random set sizes and positions suffices at the stated precision.

## Independent sources and their limits

The [quantum search equivalence](quantum.pdf#page=7) removes the relative criterion by changing the solver's access. It permits coherent queries to a hidden random table with affine labels, or one state with private verification. The success bound for a polynomial number \(q\) of queries is \(2^{-m}+64q^2\beta_{\rm Q}+O(q^2\tau)\) for \(m\) secret bits and finite simulation error \(\tau\). A single test of gap \(g\) supplies success at least \(g^2\) by a two-query phase computation, with no reciprocal-bias factor in circuit size. A [public deterministic function](public.pdf#page=4) turns this into a question of quantum one-wayness on classical strings. Only correctness is needed for sufficiency. Its converse uses the project compiler and a quantitative quantum-secure doubling generator.

The most direct mathematical condition for a different hard source is the [signed histogram identity](public.pdf#page=2) with an efficient map to a preimage from the latent string. No such realization for an independently justified one-way function is known here.

The [encoded-orders theorem](masked.pdf) hides the same extra redraw when exact initial ranks are supplied under a short linear mask with a one-way image. It preserves publication of the initial permutation and even permits publishing the ordinary schedule. [Note 79, Definition 7.1 and Theorem 7.2(a)](https://github.com/anthropics/crypto-notes/blob/main/notes/000079-owf-from-worst-case-max-cut/owf-from-worst-case-max-cut.pdf#page=9) supplies the classical source under its stated worst-case weighted Max-Cut bound. The [worst-case SAT version](witness.pdf) has one possibly inefficient hard law. Opening the key restores full B when the schedule is omitted. Even the sparse equivalence still needs the hidden choices that this method encodes.

The [permutable-key alternative](links.pdf#page=3) asks for statistical matching of the **joint** law of two adjacent public programs. [Note 127, Propositions 8.4–8.5](https://github.com/anthropics/crypto-notes/blob/main/notes/000127-permutable-prp-from-owf/permutable-prp-from-owf.pdf#page=13) supplies one transformed-key comparison given a quantitative generator. The joint matching requirement for the original key is unresolved. A [converse for an augmented key](calibration.pdf) uses perfect iO and the generator. An independent proof for the unmodified family would be a separate route to iO. It does not give the native walk's distribution.

The linked notes were checked at the level of statements and parameter translation against the [repository snapshot](https://github.com/anthropics/crypto-notes/tree/a9d52cd52f439085d5bcb306a8c318cd258878e9). They are external dependencies. We have not independently certified their proofs or Lean projects. [Note 115, Theorem 3.2](https://github.com/anthropics/crypto-notes/blob/main/notes/000115-reversible-circuits-spectral-gap/reversible-circuits-spectral-gap.pdf#page=8) concerns the action of gates on tuples, whereas B concerns descriptions preserving the entire permutation.
## Claim ledger

All proofs below are author arguments for review. The finite computations are checks on identities and boundary cases, never security evidence on their own.

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Positive initial redraw subkernel at fixed time | Proved | Disjoint windows commute, idempotent kernels | [Theorem 1](prefix.pdf) | Exact coefficient recurrence, front insertion counts and union reconstruction | Promote |
| Conditional information bound after a short prescribed prefix | Proved | Uniform class heat baths, iid start | [Theorem 1](residual.pdf) | Mean bound by reversing a stationary path, local separation tests | Promote |
| Full B iff sparse representatives iff one parity | Proved reduction | No hardness hypothesis | [Theorem 1 and Proposition 4](sparse.pdf) | Exact projection checks on mixed class sizes including singletons | Promote |
| Full B iff relative whole-vector success | Proved reduction | Fixed small positive exponent for vector length | [Page 9](sparse.pdf#page=9) | 620 parity completion cases | Promote |
| Ordinary absolute search bound suffices | Refuted for general channels | Reveal the first choice | [Boundary example](sparse.pdf#page=9) | Blind success doubled | Reject general implication |
| Simulate the full terminal list with few adaptive reads | Proved | iid input for the budget only | [Theorem 1](erasure.pdf) | 138,240 tape comparisons and 331,776 schedule checks | Keep |
| Information, high-weight parities and linear secrecy | Proved | Disjoint hidden choices | [Theorem 2](layers.pdf#page=3), [locality theorem](locality.pdf) | Exact decision trees, posterior factorizations including noncommuting examples | Keep |
| Smooth entropy of initial orders | Proved | Specified block products and multisets | [Theorem 1](entropy.pdf) | Upper level sets and height equation | Keep |
| Square-root scale for information tails | Proved | Same heat baths | [Theorem 1](tails.pdf) | Repeated-observation reference calculation | Superseded by locality |
| Quantum B iff coherent search or state conversion | Proved reduction | Quantum tests with classical descriptions | [Corollary 6 and Theorem 7](quantum.pdf#page=7) | Finite phase identities, query-degree calculations | Promote |
| A specific quantum one-way function implies B | Conditional | Stated quantitative inversion bound on this function | [Public function](public.pdf) | All preimages and tree puncture cases | Hardness open |
| Security of the encoded display | Conditional | Quantitative OWF in the stated model, or worst-case source | [Theorem 2](masked.pdf#page=3), [verifier version](witness.pdf) | Row Fourier coefficients, residue classes and isolation checks | Keep separate from B |
| Permutable point-swap keys plus joint simulation yield iO | Conditional | Simulation, quantitative security and Boolean path theorem | [Theorem 3](links.pdf#page=4) | All 675 three-wire pairs and 20,736 four-wire words to class representatives | Missing simulation |
| Converse with extra issuing program | Conditional | Quantitative exact iO, generator and base point swaps | [Theorem 1](calibration.pdf) | 46,656 source equivalences and two offset laws | Calibrate |
| Four words and private redraw decisions | Proved reduction | None | [Theorem 1](reuse.pdf) | 200 exact covariance examples | Promote |
| High-weight privacy and short fresh seeds | Proved | iid native word, private patterns | [Theorems 2–4](limited.pdf) | Binary fields of sizes four and eight, all small-set restrictions | Promote |
| B implies original E and ordinary path hardness | Conditional | Nonuniform SAT lower bound, project direct and prefix lemmas | [Theorem 2](worstcase.pdf#page=5) | Both branches, three-tape preimage checks, threshold inequalities | Promote |
| Quantitative quantum one-wayness implies quantitative expansion | Proved reduction | Nonuniform quantum tests, classical functions | [Theorem 1](expansion.pdf) | 8,136 prefix-guess checks, column order, linear hashing | Promote |
| Quantum E iff one-wayness of some public family W | Conditional on project word and Boolean compiler proofs | No worst-case assumption for this equivalence | [Proof](classifications.pdf) | Generator range condition and size accounting | Promote |
| Quadratic peak with simultaneous Boolean outputs | Proved relative to the project word lemmas | Ordered products, labels, transport and padding | [Theorem 1](threshold.pdf) | 43,690 increments, 1,835,008 all-state comparisons, 3,456 clause cases | Promote |
| Linear maximum word length throughout Boolean compiler proof | Proved relative to shared output argument and fixed-length simulation | Local cuts and short threshold derivations | [Theorem 1](linear.pdf) | 1,275 free reductions, 699,050 increments, 1,835,008 simultaneous output and 221,184 nonlinear atom comparisons | Promote |
| E iff B with the worst-case small-margin SAT premise | Proved relative to the project word and comparison lemmas | Each model separately, with search characterization in the quantum model | [Theorems 1 and 2](margin.pdf) | 273 isolation cases, 5,328 signed amplitudes and 80 padding checks | Promote |
| B iff time direction for one stationary channel | Proved reduction | Ordinary law followed or preceded by deterministic J | [Theorem 1](direction.pdf) | 40,320 reduced-field renamings, 7,505 extractor cases, 481,073 rank and 18,432 schedule comparisons | Promote |
| One pair and one match bit, conditioned references or majority agreement | Proved reduction | Sparse theorem for native stationary law | [Theorem 1 and vote proposition](onebit.pdf) | 1,256 no-hit inversions, 137 restricted-class cases, 49 coefficients and 4,369 flips | Promote |
| One candidate pair with all exterior orders private | Proved reduction | Stated tiny change in sampling probabilities, sparse theorem | [Theorem 1](tilt.pdf) | 3,609 fixed-coordinate cases, 40,320 relabelings, 609 inversions, 720 normalized classes and 4,323 truncations | Promote |
| B iff one-step stationarity after layer resampling | Proved relative to spatial moment theorem | Unmodified stationary law | [Theorem 1](stationarity.pdf) | 2,072 variance checks, 56 crossings, 96 unrollings and 240 interpolations | Promote |
| Four candidate pairs suffice, or predict which endpoint received one update after erasure | Proved relative to spatial moment theorem | Original stationary law | [Main theorem](four.pdf) | 1,776 variance estimates, 1,152 local projections, 192 candidate identities and 1,235 layouts | Promote |
| Four choices from longer packets | Proved relative to the moving-reference and locality arguments | Subpolynomial packet length or specified exponent tradeoff | [Theorem 1](packets.pdf) | 126 swap checks, 2,401 words, 125 probabilities and 623 finite channels | Promote |
| Fresh coherent encodings preserve search hardness, replay adds B | Proved reduction | Quantum model and specified access | [Theorems 3 and 4](replay.pdf#page=5) | 4,150 characters, 1,296 matrix units, 16,384 adaptive cases, 600 affine means | Promote |
| B iff one local change to the products with both endpoints compressed | Proved relative to the spatial moment theorem | One partition, exact original time | [Theorem 1](products.pdf) | 6,804 actual width-three words, 288 likelihood ratios, 72 variances, 1,470 polynomial identities and 5,709 clock ratios | Promote |
| B iff two-letter hiding | Proved relative to finite classification | Original four-slot dynamics | [First proof](pairs.pdf) | 435,600 twelve-wire pairs, 7,600 candidate words, 1,090 gathering layouts | Superseded by the square theorem |
| B iff one choice between fixed squares | Proved reduction | Original four-slot dynamics, iid exterior | [Theorem 1](squares.pdf) | 124,928 proposal placements, 625 cut placements, unique nine-wire chain and 2,048 context substitutions | Promote |
| One fixed change at a cut of compressed endpoints | Proved relative to products theorem | Field refresh as specified | [Theorem 1](cut.pdf) | 1,680 crossing swaps, 5,000 key identities and 1,296 gap comparisons | Promote |
| Dense hard-core directions from ordinary security, sparse prediction equivalent to B | Proved relative to signed approximation and square theorem | Quantitative ordinary hard-core bit for upper bounds, ordinary one-wayness suffices for inversion | [Theorems 2 and 4](hardcore.pdf#page=6) | 4,096 matrix sign identities, 1,210 selection weights, 15,552 paired coefficients, 800 projected squares, 2,626 tie and bit cases | Promote |
| Leading exponential prediction rate with polynomial saving | Proved conditional bound | Same hard-core assumption, unconditional statistical component | [Theorem 1](rate.pdf) and [Appendix A](rate.pdf#page=9) | 2,596 drift states, 7,560 layouts, 195 exact residual identities, 2,457 cube inequalities | Promote |
| Hardness of search and dense prediction with up to n^5 independent square trials | Proved relative to the ordinary premises, sparse converse uses square theorem | Private schedule, iid addresses, one ordinary quantitative hard-core bit for prediction | [Theorem 1](samples.pdf) | 128 moments, 30,212 matrix cases, 1,998 backward laws, 19,682 couplings | Promote |
| Time shift, two continuations, one shared coin, conditional variance | Proved reductions | Clock alone at the paper's size and precision remains open. Time plus weak conditional inequality is equivalent to B | [Time note](time.pdf), [Theorem on page 16](time.pdf#page=16) | 1,404 polynomial identities, 6,144 conditional comparisons, 819 share decisions | Promote |
| Conditional variance controlled by both local energies, one-sided criterion at a single known square | Proved reductions | Reversibility for the two-sided bound, time assumption for localization | [Theorem 1](geometry.pdf), [known-square condition](geometry.pdf#page=6) | 4,056 paths, 540 transition probabilities, 2,048 scores and 625 common components | Promote |
| All constant-size prescriptions visited from iid start, one-sided variance for scores with a short certificate | Proved hitting bound, conditional variance application | Time premise only for the application | [Theorem 3](hitting.pdf#page=4), [application](hitting.pdf#page=5) | 4,715 layouts and 54,810 three-wire paths with 165,348 nonloop edits | Keep |
| Comparing two independent endings with endings that share their first half | Proved equivalent together with clock hiding | Polynomial size and stretched precision | [Theorem 1](scales.pdf) | Binomial ratios, posterior identity and sparse support example | Promote |
| One constant likelihood threshold is equivalent to statistical hiding at some polynomial time | Proved. Conditional collapse under the Boolean compiler | Threshold strictly between one and two, ordinary trajectories | [Corollary 3](overlap.pdf#page=11) | Stationary couplings and nine-cycle check | Promote |
| Selective prediction of the middle of three snapshots together with time hiding | Proved equivalent | Quantum tests or the stated restricted measurement with classical time hiding | [Theorem 1](selective.pdf) | 2,048 Boolean pair tests and 441 abstention laws | Promote |
| Guessing the unmarked insertion gap of one fixed repeat is equivalent to B | Proved relative to the square theorem | Original stationary exterior and exact horizon | [Theorem 1](position.pdf) | Integer cancellation in 200 terms, both unique configurations and 24,804 balanced-label coefficients | Promote |
| A single fixed disjoint adjacent swap is equivalent to B | Proved relative to the square theorem | iid exterior, original time | [Theorem 1](swap.pdf) | Proposal types, boundary gathers, insertion intervals and entropy checks | Promote |
| Fresh uniform interleaving from the wire lists characterizes B | Proved relative to fixed disjoint swaps, entropy bounds unconditional | iid original word and ordinary terminal | [Theorem 1](trace.pdf) | 978 fibers, 15,024 couplings, 7,680 marginal bounds | Promote |
| With a public schedule the initial order retains smooth min-entropy within a linear loss | Proved relative to the local mean and propagation lemmas | Privacy of redraws | [Theorem 1](orders.pdf) | 16,301 record classes, 13,764 paths, 759 entropy examples | Promote |
| B iff unmarked time hiding and a direction comparison on three wire records | Proved reduction | Fiber coupling, fixed swap, one-step clock implication | [Theorem 1](persistent.pdf) | Conditional reversal, collapsed edge enumeration and estimator moments | Promote |
| Three wire records over a short interval, or one earlier time with the remote list | Proved sufficient conditions | Direction hiding at the indicated earlier durations, fiber sampler and disjoint swap | [Theorem 1](interval.pdf) | Proposal enumeration across cuts, maximal and reference norm bounds | Promote |
| B iff a direction test at exactly T, with length n^(1−α) wire records | Proved reduction | Martingale contraction and sector calculation, remote list fully exposed | [Theorem 1](analytic.pdf) | Exact remainders and four-state matrix differences | Promote |
| B iff direction hiding with only three wire records at one exact lag | Proved reduction | Conditional edge sampler, fiber comparison, disjoint swap, analytic and trajectory estimates | [Theorem 1](records.pdf) | 630 interpolation moments, 147 shifted intervals, 9 exact matrix cases | Promote |
| One fixed disjoint boundary swap with both endpoints compressed | Proved reduction | General one-time transfer, support tree estimate | [Theorem 1](seam.pdf) | 35,676 legal swaps and reconstruction on 8,748 cases | Promote |
| Exact uniform sampling of the full length-k product class on certified inputs, pass probability exp(−5c²−16c³) for k/n→c | Proved | Positive Toffoli promise, linear extension sampler | [Theorem 1](light.pdf) | 281,466 words and 28,976 passing products, exact residual mixture | Promote |
| Full product fiber recovered whenever any two to four gates use at least twice as many wires | Proved | Length and positive-Toffoli realization promise | [Theorem 1](rigidity.pdf) | All 216,000 words at n=6 and k=3 and a 14-letter width-eight check | Promote |
| Exact global positive-Toffoli identity law at m≤√n/32, including feasible odd lengths | Proved | Unique descriptions, recurrence on control groups, weighted verification | [Theorem 1](global.pdf) and [code](sample_identity.py) | Full classes on 12 small cases, 2,160 symbolic checks and weighted counts at three sparse sizes | Promote |
| Exact global sampling at positive linear density | Proved in the note | Positive Toffolis, absolute small constant, expected bit time | [Theorem 1](trees.pdf) | Native identities through length six at widths three to five, through four at six and seven, tree and chord counts | Promote for review |
| Compact products for a fixed disjoint swap | Proved relative to the record and rigidity proofs | Balanced subdivision on failure, polynomial classical and quantum tests | [Theorem 1](pruning.pdf) | Different subdivisions on same exterior and two independent identity counts | Promote for review |
| Pair-dependent tapes with a common end | Proved relative to fixed-time estimate for the partial-history equivalence | Full tapes need extra collision bounds | [Theorems 1 and 4](histories.pdf) | Conditional bridge, finite thresholds and all disjoint boxes of 687 map pairs | Promote with size caveat |
| Resampling at the freely reduced list | Proved relative to the single-square proof | Iid native initial law, inverse records for exceptional gaps | [Theorems 1 and 4](free.pdf) | Complete word sets and inverse tile operations, including empty targets | Promote for review |
| Equality with one uniform hidden pattern iff B and worst-case SAT margin hardness | Proved relative to word calculus, free resampling and square theorems | No compiler theorem needed for the equivalence | [Theorem 1](point.pdf) | Padded and unpadded words, all small witness sets and signed clause identity | Promote for review |
| Hard verifier variant with the same pair of actions | Proved conditional independently of B | Injective quantitative hard-core bit for efficient sampling, or strong worst-case SAT for a possibly inefficient law | [Theorem 1](verifiers.pdf) | All small actions and 65,808 Boolean response tables | Promote variant only |
| Output-permutable key with a precomputed inverse factor | Proved relative to the square result | Quantitative generator, optional independent strong PRP | [Theorem 1 and Corollary 3](inverse.pdf) | All nonempty address sets for one to three bits | Promote for fixed coordinates |
| Relative time difference for arbitrary endpoint events, suffix comparison to near n^10 | Proved | Reversible chain, half hold. Longer range uses the time premise | [Theorems 1 and 3](bridge.pdf) | Two path divergences and direct finite sums | Promote |
| Polynomial likelihood threshold at a long lag forces statistical hiding at some polynomial horizon | Proved relative to the block coupling. Collapse conditional | L between positive powers of n, stretched tail, compiler only for collapse | [Theorem 1](doubling.pdf) | Triple data processing, reverse costs and short cycles | Promote |
| Arbitrary superpolynomial allowance still suffices for general local statistical hiding | Refuted for iid projection chains | Adjacent ternary redraws and final boundary rule, no group structure | [Theorem 1](alphabet.pdf) | Exact prefix energies and transition probabilities | Keep the distinction |
| Three snapshots with selective two-thirds confidence at spacing M² imply original B. Same premise at some polynomial spacing iff marked hiding at some polynomial time | Proved relative to the stated measurement model | Quantum tests or two specified coherent measurements of classical means | [Theorem 1](confidence.pdf) | Exact variance table and repetition | Promote |
| Classical optimum for a shared answer suffices for B at M² block size. At some polynomial block size equivalent to an efficient prover with valid paths and to B at some polynomial time | Proved relative to the response inequality | Fresh private check after one answer, both prefixes iid given root | [Theorem 1](answer.pdf) | Exact optimization and delayed recurrence | Promote |
| Statistical common answer for adaptive partial observations on a terminal with complete prefix supplied | Proved | Fixed color partitions, all nonempty joint cells of mass at least n^(−1+α), tree known | [Theorem 1](colors.pdf) | Conditional probabilities, empirical cancellation and exact interleavings | Promote |
| Conditional probability of every named adjacent repeat and statistical common answer for one private query at block length T | Proved | Long lag and stationary roots, single terminal query | [Theorems 1 and 2](repeats.pdf) | Finite native energy, segment and placement tests | Promote |
| Positive-Toffoli permutation walk gap between Ω(n⁻⁵) and O(n⁻²) | Conditional on Note 115, Theorem 1.1 | n ≥ 14, alternating on strings of weight at least two | [Theorem 1](positive.pdf) and [implementation](compile_active.py) | All inputs of 113 positive translations across five widths | Promote for review |
| A implies an output-permutable strong PRP on the active domain for every polynomial positive word bound | Conditional | A for single-key security, Note 115 for the classical oracle guarantee | [Theorems 1 and 2](action.pdf) | Single-window TV and exact four-letter expansion | Promote for review |
| A and B at ordinary negligible precision imply adaptive chosen-ciphertext secure public-key encryption | Conditional | Project path and separate mask theorems, Note 33 Theorem 1.1 | [Theorem 1](small.pdf) | Address action and length checks, matched Definitions 7.12 and 12.1 | Promote for review |
| Sharp Θ(n⁻ᵏ) gap for k positive controls and Oₖ(nᵏ(nq+s)) letters for q classical or quantum queries at 2⁻ˢ | Conditional on Note 115, Theorem 1.1 | k fixed at least two, n ≥ max(4k+3,k+14), 2q ≤ active count minus two for quantum | [Theorem 1 and Corollary 4](optimal.pdf) | Triple rank, all even permutations through 9 points, dirty toggles through k=7 | Promote for review, supersedes earlier gap |
| Predictability of a single boundary gate from products only is equivalent to B at T | Proved reduction | Moving three short fields, joint-product transfer | [Theorem 1](forecast.pdf) | 2,187 seven-slot cuts, seven grid sizes and 720 helper transports | Promote for review |
| One fixed gate forecast still suffices after erasing most interleavings on both sides | Proved reduction | Arbitrary fixed α in (0,1), trace filling and fixed-time transfer | [Theorem 1](longforecast.pdf) | Conditional fibers on repeated and overlapping names, every cut up to the listed lengths | Promote for review |
| Guessing a uniformly selected feasible gate above chance is equivalent to B | Proved reduction | Product or wire version, exact ordinary forecast experiments | [Theorem 1](guess.pdf) | Conditional success identities, unbalanced priors and ties | Promote for review |
| Wire fields of length n or n¹⁺ᵒ⁽¹⁾ at exactly T | Proved transfer | Two variance bounds with Q ≤ n⁶⁺ᵒ⁽¹⁾, stationarity after filling | [Theorem 1](reach.pdf) | Exact extrapolation, exponent slacks and mean preservation | Promote for review |
| First and last contact graph expansion | Proved | iid triples, length Θ(n^{1+ξ}), 0<ξ<1/10 | [Theorem 1](contacts.pdf) | 217,485 cuts, including disconnected examples | Promote for review |
| Variance at whole wire records with an exceptional term | Proved | iid marginals, conditionally uniform on records, conditional second moment bounds | [Theorem 1](curvature.pdf) | Triple kernels, 33,864 dependency graphs including disconnected cases | Promote for review |
| B iff one orientation bit on three whole wire records | Proved relative to the variance theorem and earlier transfer inputs | One duration, no extra clock condition, classical or quantum on classical data | [Theorem 1](whole.pdf) | Density norms and both parameter scales | Promote for independent review |
| Independent standard assumption implies original B | Unresolved | No such implication proved | [Guide](guide.pdf) | Checked which initial choices the encoded comparison hides | Open |

## Reproduction

Base commit `2fd03c2d382715024983f6dbe1bc3a86f889259d`. Run `bash verify.sh` inside this directory. The script runs `python3 -B check_NAME.py` for each listed diagnostic and compares the output byte for byte with the corresponding JSONL. It also executes `latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir="$out" "$doc.tex"` for every paper in a new temporary directory. It checks warnings and compares extracted text with `pdftotext -layout`. The diagnostic parameters and small control examples are recorded in the source files and raw rows. Python 3.14.4, standard library only. All enumerations are deterministic. The supplemental global checks use the recorded fixed seeds 274, 1827 and 2326. Numerical inequalities use the indicated tolerances. TeX Live 2025/Debian, pdfTeX 1.40.28, Latexmk 4.87, Poppler 26.01.0. No production sampler or manuscript was changed.

| Diagnostic | Raw output | Rows | Finite domain |
|---|---|---:|---|
| [Quantum controls](check_quantum.py) | [results.jsonl](results.jsonl) | 6 | Zero to two secret bits, small tables, interpolation and tag openings |
| [Adaptive reading](check_erasure.py) | [erasure.jsonl](erasure.jsonl) | 5 | Local identities, controlled shuffles, histories, drift and a three-proposal schedule |
| [Order entropy](check_entropy.py) | [entropy.jsonl](entropy.jsonl) | 5 | Five-label censoring, repeated gates, binary maps, affine isolation |
| [Information](check_locality.py) | [locality.jsonl](locality.jsonl) | 5 | Binary and \(S_3\) posteriors, mean identities, moment constants |
| [Masking](check_masked.py) | [masked.jsonl](masked.jsonl) | 3 | Small rectangular matrices, Boolean functions up to three bits and residue classes |
| [Local interpolation](check_links.py) | [links.jsonl](links.jsonl) | 5 | Two to seven address bits, physical widths three and four, quadratic maps |
| [Augmented keys](check_calibration.py) | [calibration.jsonl](calibration.jsonl) | 5 | \(S_3\) and fixed leaf values with one to four bits |
| [Initial redraws](check_prefix.py) | [prefix.jsonl](prefix.jsonl) | 3 | 691 exact count checks, 22,620 retained front words and 77,972 proposal locations |
| [Sparse projections](check_sparse.py) | [sparse.jsonl](sparse.jsonl) | 6 | One to four blocks of at most three representatives and exact vector completion |
| [Reuse](check_reuse.py) | [reuse.jsonl](reuse.jsonl) | 6 | Covariance, thinning and exactly one versus mean one |
| [Limited independence](check_limited.py) | [limited.jsonl](limited.jsonl) | 6 | Four or eight positions, one to three independent positions |
| [SAT reduction](check_worstcase.py) | [worstcase.jsonl](worstcase.jsonl) | 3 | Three-tape maps, 17-point probability grid and binary trial counts |
| [Quantum expansion](check_expansion.py) | [expansion.jsonl](expansion.jsonl) | 5 | One to three input bits, 20 column layouts, 162 subprobability hash identities |
| [Thresholds](check_threshold.py) | [threshold.jsonl](threshold.jsonl) | 3 | Comparisons up to seven input bits, 17-wire two-output words, three-variable clauses |
| [Short products](check_linear.py) | [linear.jsonl](linear.jsonl) | 4 | Products through 52 labels, thresholds through nine bits, two outputs and a nonlinear clause |
| [SAT margins](check_margin.py) | [margin.jsonl](margin.jsonl) | 3 | Nonempty witness sets through three bits, eight-step grid of acceptance probabilities, even padding |
| [Time direction](check_direction.py) | [direction.jsonl](direction.jsonl) | 4 | Fields through 12 bits, classes through 99, all eight-wire relabelings on two real words with reduced fields, isolated updates |
| [One exterior bit](check_onebit.py) | [onebit.jsonl](onebit.jsonl) | 4 | Alphabets two through five, heterogeneous support, all majority levels through twelve votes |
| [Private orders](check_tilt.py) | [tilt.jsonl](tilt.jsonl) | 4 | Fixed coordinates on eight bits, reduced template, alphabet sizes two to eight, through 22 matches |
| [Resampled stationarity](check_stationarity.py) | [stationarity.jsonl](stationarity.jsonl) | 3 | Noncommuting eight-state chain through seven times, signed recurrences and every interpolation coefficient |
| [Four blocks](check_four.py) | [four.jsonl](four.jsonl) | 4 | Moving norms on the eight-state chain, all 48 literal tests, heterogeneous blocks and layouts up to sixteen positions |
| [Long packets](check_packets.py) | [packets.jsonl](packets.jsonl) | 4 | Four to seven positions, twelve physical wires, disjoint probabilities and five-value probability grid |
| [Quantum encodings](check_replay.py) | [replay.jsonl](replay.jsonl) | 5 | Fields of orders four and eight, two addresses with workspace, four candidate answers, eight affine secrets |
| [Both endpoints](check_products.py) | [products.jsonl](products.jsonl) | 6 | All three-wire positive Toffoli words at lengths five and eight, eight-state example, twenty interpolation degrees, shifted binomials |
| [Two-letter moves](check_pairs.py) | [pairs.jsonl](pairs.jsonl) | 5 | Twelve-wire support, 64-slot frame and gathering on four short lengths |
| [Square choice](check_squares.py) | [squares.jsonl](squares.jsonl) | 5 | Four formal letters, five cut labels, 512 full nine-wire inputs and 88 frame sizes |
| [Two factors](check_cut.py) | [cut.jsonl](cut.jsonl) | 3 | Five lengths with all offsets, six wires, 81 pairs of binary laws |
| [Hard-core directions](check_hardcore.py) | [hardcore.jsonl](hardcore.jsonl) | 5 | Binary three-by-two matrices, one to ten positions, paired characters, projected squares and partner refresh |
| [Rate comparison](check_rate.py) | [rate.jsonl](rate.jsonl) | 5 | Four to 25 slots, seven aligned sites, clocks through five steps, residual observations through ten bits, all nonempty subsets of cubes up to three bits |
| [Independent records](check_samples.py) | [samples.jsonl](samples.jsonl) | 5 | One to four records, one to three address bits, all three-by-three tables with entries 0 to 2, actual three-wire local fibers and the drift check |
| [Time and variance](check_time.py) | [time.jsonl](time.jsonl) | 3 | Two noncommuting heat baths on three states, all 512 Boolean joint tests at 1, 2, 4 and 8 steps, up to three start locations, scalar grids |
| [Moving pairs](check_geometry.py) | [geometry.jsonl](geometry.jsonl) | 2 | Three states, all trajectories with lags one to four, binary scores, two-point mixtures with prescribed common mass |
| [Prescribed letters](check_hitting.py) | [hitting.jsonl](hitting.jsonl) | 2 | All placements up to 12 slots and all three-wire words and prescriptions through six slots |
| [Suffix scales](check_scales.py) | [scales.jsonl](scales.jsonl) | 4 | 1,540 binomial ratios, 189 overlap coefficients, 2,268 variance tests, 540 bridge atoms and 6,651 cube cases |
| [Overlap and coupling](check_overlap.py) | [overlap.jsonl](overlap.jsonl) | 2 | 2,520 stationary permutation couplings, 4,566 retained mass bounds, 270 endpoint-size checks and nine-cycle example |
| [Selective answers](check_selective.py) | [selective.jsonl](selective.jsonl) | 2 | 2,048 pair tests, 2,016 nonzero rates, 441 two-label laws with abstention |
| [Hidden insertion](check_position.py) | [position.jsonl](position.jsonl) | 5 | 200 window terms, exact eight- and nine-wire uniqueness in both directions, 19 gadget comparisons, 24,804 parity coefficients |
| [Disjoint swap](check_swap.py) | [swap.jsonl](swap.jsonl) | 4 | 1,183 windows, 45,864 orders, 1,584 gathers, 16,137 interval tests and 12 numerical entropy checks at absolute tolerance 1e-14 |
| [Wire-list interleavings](check_trace.py) | [trace.jsonl](trace.jsonl) | 2 | 5,460 words, 978 fibers, 15,024 coupling edges, 256 information laws and 7,680 marginal bounds at absolute tolerance 1e-14 |
| [Conditional permutations](check_orders.py) | [orders.jsonl](orders.jsonl) | 2 | 21,840 words, 16,301 classes, 13,764 paths, 7,536 bit flips, 759 entropy examples at tolerance 1e-12 |
| [Persistent scores and reconstruction](check_persistent.py) | [persistent.jsonl](persistent.jsonl) | 3 | 26,282 proposals on three Toffolis, 27 lazy four-state paths and 720 capped waiting-time cases |
| [Short interval](check_interval.py) | [interval.jsonl](interval.jsonl) | 3 | 76,527 crossing proposals, 486 martingales and 900 energy comparisons |
| [Longer extrapolation](check_analytic.py) | [analytic.jsonl](analytic.jsonl) | 3 | 3,125 sector cases, 640 circle points, 800 interpolation and 3,888 matrix comparisons |
| [One-lag transfer](check_records.py) | [records.jsonl](records.jsonl) | 3 | 3,150 coefficients, 1,036,553 time pairs and 9 centered matrix tests |
| [Boundary swap](check_seam.py) | [seam.jsonl](seam.jsonl) | 3 | 87,341 positions, 19,440 candidate routes and 8,748 record cases |
| [Sparse input certificate](check_light.py) | [light.jsonl](light.jsonl) | 24 | Widths 2–7, exhaustive through stated lengths 0–4, 107,406 ordered pairs, 27 triangle assignments, 576-step correction |
| [Improved product test](check_rigidity.py) | [rigidity.jsonl](rigidity.jsonl) | 10 | Exhaustive over the declared native alphabets through width seven and one 14-letter alphabet on eight wires |
| [Global identity sampling](check_global.py) | [global.jsonl](global.jsonl) | 17 | Complete counts for 12 (n,m) choices, 35 string tables and seeds 274,1827,2326 for supplemental checks |
| [Support components](check_trees.py) | [trees.jsonl](trees.jsonl) | 13 | All indicated identities and control witnesses, 31 weighted counts, five oriented trees and two root normalizations |
| [Adaptive product records](check_pruning.py) | [pruning.jsonl](pruning.jsonl) | 4 | Exact parity product aggregation on eight disjoint gates and native four-wire products with split 3+5 vs 4+4 |
| [Matching histories](check_histories.py) | [histories.jsonl](histories.jsonl) | 4 | Three-state walk with two marks, 44,032 paths, 687 map pairs, 15,625 pairs of quarter-grid scores |
| [Free conditional sampling](check_free.py) | [free.jsonl](free.jsonl) | 9 | Free products with two to four letters, lengths through nine, exact decoding, tile swaps and density ratios |
| [Hidden-pattern toggle](check_point.py) | [point.jsonl](point.jsonl) | 10 | All witness sets up to three bits, clause factors, scores and direct toggle tests up to 15 pattern bits |
| [Verifier release](check_verifiers.py) | [verifiers.jsonl](verifiers.jsonl) | 6 | All tiny actions and phase identities at one, two and three witness bits |
| [Parity tree switches](check_inverse.py) | [inverse.jsonl](inverse.jsonl) | 4 | All 273 nonempty sets through three address bits, complete frontier bits and signed gap checks |
| [Event and path laws](check_bridge.py) | [bridge.jsonl](bridge.jsonl) | 3 | 31,116 weighted cases including zeros, 43,770 suffix comparisons, 15 threshold checks |
| [Overlap transfer](check_doubling.py) | [doubling.jsonl](doubling.jsonl) | 3 | 1,680 triple bounds, 84 explicit path comparisons, three cycles, six thresholds |
| [Ternary projections](check_alphabet.py) | [alphabet.jsonl](alphabet.jsonl) | 5 | Four prefix sizes and 189 interval estimates |
| [Selective confidence](check_confidence.py) | [confidence.jsonl](confidence.jsonl) | 3 | 2,187 score rows, 480 repeated responses and 15 recurrences |
| [Common answer](check_answer.py) | [answer.jsonl](answer.jsonl) | 8 | 4,374 optimized scores, 891 amplification checks and five disjoint-window counts |
| [Adaptive colors](check_colors.py) | [colors.jsonl](colors.jsonl) | 4 | 38,553 interleaving comparisons, 29 energy examples and small adaptive tests |
| [Named repeats](check_repeats.py) | [repeats.jsonl](repeats.jsonl) | 7 | All n=3 words at lengths 4–7, 290 segments, 8,416 placements, 85 gap ranges |
| [Positive translations](check_positive.py) | [positive.jsonl](positive.jsonl) | 5 | Widths 10, 13–16, full truth tables for sparse cycles, controlled gates, raw and corrected edges |
| [Hidden letter](check_action.py) | [action.jsonl](action.jsonl) | 6 | All gates on 4,5,6,8,10 wires and all four-letter lists on four wires |
| [Generator](check_small.py) | [small.jsonl](small.jsonl) | 11 | Slice address lengths 2–7, seed budget at 26,64,128,256,1024 wires. Small widths need not fit |
| [Sharp gap](check_optimal.py) | [optimal.jsonl](optimal.jsonl) | 20 | All active triples at listed n=5–8, layer decomposition of all even permutations on 3–9 points, guard and odd relation identities for k=2–7 |
| [Boundary forecast](check_forecast.py) | [forecast.jsonl](forecast.jsonl) | 9 | Width three, grids with 3–64 fours and exceptional windows in both directions |
| [Wire-record forecast](check_longforecast.py) | [longforecast.jsonl](longforecast.jsonl) | 16 | Three letters on six wires through length eight, field layouts at eight word lengths |
| [Gate guessing](check_guess.py) | [guess.jsonl](guess.jsonl) | 9 | Width three product fibers through length four and six-wire trace fibers through length seven |
| [Longer reach](check_reach.py) | [reach.jsonl](reach.jsonl) | 12 | Five interpolation lengths, three exponent choices, three-state chain at lags 8,16,24,32 |
| [Online coloring](check_contacts.py) | [contacts.jsonl](contacts.jsonl) | 3 | Cut, conflict, decoding, endpoint and variance checks at lengths 8, 10, 12 |
| [Adjacent derivatives](check_curvature.py) | [curvature.jsonl](curvature.jsonl) | 12 | Eight exact triple matrices, all meeting graphs on 3–6 positions |
| [Whole records](check_whole.py) | [whole.jsonl](whole.jsonl) | 12 | Three parameter scales, nine exact pair density comparisons |

## File inventory

All files added by this run are listed below. The [full update inventory](files.md) includes the earlier manuscript, map and December 20–22 studies in this push.

- [plan.md](plan.md) · [report.md](report.md) · [verify.sh](verify.sh)
- [guide.tex](guide.tex) · [guide.pdf](guide.pdf)
- [sparse.tex](sparse.tex) · [sparse.pdf](sparse.pdf) · [check_sparse.py](check_sparse.py) · [sparse.jsonl](sparse.jsonl)
- [reuse.tex](reuse.tex) · [reuse.pdf](reuse.pdf) · [check_reuse.py](check_reuse.py) · [reuse.jsonl](reuse.jsonl)
- [limited.tex](limited.tex) · [limited.pdf](limited.pdf) · [check_limited.py](check_limited.py) · [limited.jsonl](limited.jsonl)
- [worstcase.tex](worstcase.tex) · [worstcase.pdf](worstcase.pdf) · [check_worstcase.py](check_worstcase.py) · [worstcase.jsonl](worstcase.jsonl)
- [classifications.tex](classifications.tex) · [classifications.pdf](classifications.pdf)
- [expansion.tex](expansion.tex) · [expansion.pdf](expansion.pdf) · [check_expansion.py](check_expansion.py) · [expansion.jsonl](expansion.jsonl)
- [prefix.tex](prefix.tex) · [prefix.pdf](prefix.pdf) · [check_prefix.py](check_prefix.py) · [prefix.jsonl](prefix.jsonl)
- [residual.tex](residual.tex) · [residual.pdf](residual.pdf)
- [locality.tex](locality.tex) · [locality.pdf](locality.pdf) · [check_locality.py](check_locality.py) · [locality.jsonl](locality.jsonl)
- [quantum.tex](quantum.tex) · [quantum.pdf](quantum.pdf) · [check_quantum.py](check_quantum.py) · [results.jsonl](results.jsonl)
- [public.tex](public.tex) · [public.pdf](public.pdf)
- [masked.tex](masked.tex) · [masked.pdf](masked.pdf) · [check_masked.py](check_masked.py) · [masked.jsonl](masked.jsonl)
- [witness.tex](witness.tex) · [witness.pdf](witness.pdf)
- [links.tex](links.tex) · [links.pdf](links.pdf) · [check_links.py](check_links.py) · [links.jsonl](links.jsonl)
- [calibration.tex](calibration.tex) · [calibration.pdf](calibration.pdf) · [check_calibration.py](check_calibration.py) · [calibration.jsonl](calibration.jsonl)
- [permutable.tex](permutable.tex) · [permutable.pdf](permutable.pdf)
- [erasure.tex](erasure.tex) · [erasure.pdf](erasure.pdf) · [check_erasure.py](check_erasure.py) · [erasure.jsonl](erasure.jsonl)
- [layers.tex](layers.tex) · [layers.pdf](layers.pdf)
- [entropy.tex](entropy.tex) · [entropy.pdf](entropy.pdf) · [check_entropy.py](check_entropy.py) · [entropy.jsonl](entropy.jsonl)
- [tails.tex](tails.tex) · [tails.pdf](tails.pdf)
- [threshold.tex](threshold.tex) · [threshold.pdf](threshold.pdf) · [check_threshold.py](check_threshold.py) · [threshold.jsonl](threshold.jsonl)
- [linear.tex](linear.tex) · [linear.pdf](linear.pdf) · [check_linear.py](check_linear.py) · [linear.jsonl](linear.jsonl)
- [margin.tex](margin.tex) · [margin.pdf](margin.pdf) · [check_margin.py](check_margin.py) · [margin.jsonl](margin.jsonl)
- [direction.tex](direction.tex) · [direction.pdf](direction.pdf) · [check_direction.py](check_direction.py) · [direction.jsonl](direction.jsonl)
- [onebit.tex](onebit.tex) · [onebit.pdf](onebit.pdf) · [check_onebit.py](check_onebit.py) · [onebit.jsonl](onebit.jsonl)
- [tilt.tex](tilt.tex) · [tilt.pdf](tilt.pdf) · [check_tilt.py](check_tilt.py) · [tilt.jsonl](tilt.jsonl)
- [stationarity.tex](stationarity.tex) · [stationarity.pdf](stationarity.pdf) · [check_stationarity.py](check_stationarity.py) · [stationarity.jsonl](stationarity.jsonl)
- [four.tex](four.tex) · [four.pdf](four.pdf) · [check_four.py](check_four.py) · [four.jsonl](four.jsonl)
- [packets.tex](packets.tex) · [packets.pdf](packets.pdf) · [check_packets.py](check_packets.py) · [packets.jsonl](packets.jsonl)
- [replay.tex](replay.tex) · [replay.pdf](replay.pdf) · [check_replay.py](check_replay.py) · [replay.jsonl](replay.jsonl)
- [products.tex](products.tex) · [products.pdf](products.pdf) · [check_products.py](check_products.py) · [products.jsonl](products.jsonl)
- [pairs.tex](pairs.tex) · [pairs.pdf](pairs.pdf) · [check_pairs.py](check_pairs.py) · [pairs.jsonl](pairs.jsonl)
- [squares.tex](squares.tex) · [squares.pdf](squares.pdf) · [check_squares.py](check_squares.py) · [squares.jsonl](squares.jsonl)
- [cut.tex](cut.tex) · [cut.pdf](cut.pdf) · [check_cut.py](check_cut.py) · [cut.jsonl](cut.jsonl)
- [hardcore.tex](hardcore.tex) · [hardcore.pdf](hardcore.pdf) · [check_hardcore.py](check_hardcore.py) · [hardcore.jsonl](hardcore.jsonl)
- [rate.tex](rate.tex) · [rate.pdf](rate.pdf) · [check_rate.py](check_rate.py) · [rate.jsonl](rate.jsonl)
- [samples.tex](samples.tex) · [samples.pdf](samples.pdf) · [check_samples.py](check_samples.py) · [samples.jsonl](samples.jsonl)
- [time.tex](time.tex) · [time.pdf](time.pdf) · [check_time.py](check_time.py) · [time.jsonl](time.jsonl)
- [geometry.tex](geometry.tex) · [geometry.pdf](geometry.pdf) · [check_geometry.py](check_geometry.py) · [geometry.jsonl](geometry.jsonl)
- [hitting.tex](hitting.tex) · [hitting.pdf](hitting.pdf) · [check_hitting.py](check_hitting.py) · [hitting.jsonl](hitting.jsonl)
- [scales.tex](scales.tex) · [scales.pdf](scales.pdf) · [check_scales.py](check_scales.py) · [scales.jsonl](scales.jsonl)
- [overlap.tex](overlap.tex) · [overlap.pdf](overlap.pdf) · [check_overlap.py](check_overlap.py) · [overlap.jsonl](overlap.jsonl)
- [selective.tex](selective.tex) · [selective.pdf](selective.pdf) · [check_selective.py](check_selective.py) · [selective.jsonl](selective.jsonl)
- [position.tex](position.tex) · [position.pdf](position.pdf) · [check_position.py](check_position.py) · [position.jsonl](position.jsonl)
- [swap.tex](swap.tex) · [swap.pdf](swap.pdf) · [check_swap.py](check_swap.py) · [swap.jsonl](swap.jsonl)
- [trace.tex](trace.tex) · [trace.pdf](trace.pdf) · [check_trace.py](check_trace.py) · [trace.jsonl](trace.jsonl)
- [orders.tex](orders.tex) · [orders.pdf](orders.pdf) · [check_orders.py](check_orders.py) · [orders.jsonl](orders.jsonl)
- [persistent.tex](persistent.tex) · [persistent.pdf](persistent.pdf) · [check_persistent.py](check_persistent.py) · [persistent.jsonl](persistent.jsonl)
- [interval.tex](interval.tex) · [interval.pdf](interval.pdf) · [check_interval.py](check_interval.py) · [interval.jsonl](interval.jsonl)
- [analytic.tex](analytic.tex) · [analytic.pdf](analytic.pdf) · [check_analytic.py](check_analytic.py) · [analytic.jsonl](analytic.jsonl)
- [records.tex](records.tex) · [records.pdf](records.pdf) · [check_records.py](check_records.py) · [records.jsonl](records.jsonl)
- [seam.tex](seam.tex) · [seam.pdf](seam.pdf) · [check_seam.py](check_seam.py) · [seam.jsonl](seam.jsonl)
- [light.tex](light.tex) · [light.pdf](light.pdf) · [check_light.py](check_light.py) · [light.jsonl](light.jsonl)
- [rigidity.tex](rigidity.tex) · [rigidity.pdf](rigidity.pdf) · [check_rigidity.py](check_rigidity.py) · [rigidity.jsonl](rigidity.jsonl)
- [global.tex](global.tex) · [global.pdf](global.pdf) · [sample_identity.py](sample_identity.py) · [check_global.py](check_global.py) · [global.jsonl](global.jsonl)
- [trees.tex](trees.tex) · [trees.pdf](trees.pdf) · [check_trees.py](check_trees.py) · [trees.jsonl](trees.jsonl)
- [pruning.tex](pruning.tex) · [pruning.pdf](pruning.pdf) · [check_pruning.py](check_pruning.py) · [pruning.jsonl](pruning.jsonl)
- [histories.tex](histories.tex) · [histories.pdf](histories.pdf) · [check_histories.py](check_histories.py) · [histories.jsonl](histories.jsonl)
- [free.tex](free.tex) · [free.pdf](free.pdf) · [sample_free.py](sample_free.py) · [check_free.py](check_free.py) · [free.jsonl](free.jsonl)
- [point.tex](point.tex) · [point.pdf](point.pdf) · [point_toggle.py](point_toggle.py) · [check_point.py](check_point.py) · [point.jsonl](point.jsonl)
- [verifiers.tex](verifiers.tex) · [verifiers.pdf](verifiers.pdf) · [check_verifiers.py](check_verifiers.py) · [verifiers.jsonl](verifiers.jsonl)
- [inverse.tex](inverse.tex) · [inverse.pdf](inverse.pdf) · [check_inverse.py](check_inverse.py) · [inverse.jsonl](inverse.jsonl)
- [bridge.tex](bridge.tex) · [bridge.pdf](bridge.pdf) · [check_bridge.py](check_bridge.py) · [bridge.jsonl](bridge.jsonl)
- [doubling.tex](doubling.tex) · [doubling.pdf](doubling.pdf) · [check_doubling.py](check_doubling.py) · [doubling.jsonl](doubling.jsonl)
- [alphabet.tex](alphabet.tex) · [alphabet.pdf](alphabet.pdf) · [check_alphabet.py](check_alphabet.py) · [alphabet.jsonl](alphabet.jsonl)
- [confidence.tex](confidence.tex) · [confidence.pdf](confidence.pdf) · [check_confidence.py](check_confidence.py) · [confidence.jsonl](confidence.jsonl)
- [answer.tex](answer.tex) · [answer.pdf](answer.pdf) · [check_answer.py](check_answer.py) · [answer.jsonl](answer.jsonl)
- [colors.tex](colors.tex) · [colors.pdf](colors.pdf) · [check_colors.py](check_colors.py) · [colors.jsonl](colors.jsonl)
- [repeats.tex](repeats.tex) · [repeats.pdf](repeats.pdf) · [check_repeats.py](check_repeats.py) · [repeats.jsonl](repeats.jsonl)
- [positive.tex](positive.tex) · [positive.pdf](positive.pdf) · [compile_active.py](compile_active.py) · [check_positive.py](check_positive.py) · [positive.jsonl](positive.jsonl)
- [action.tex](action.tex) · [action.pdf](action.pdf) · [check_action.py](check_action.py) · [action.jsonl](action.jsonl)
- [small.tex](small.tex) · [small.pdf](small.pdf) · [check_small.py](check_small.py) · [small.jsonl](small.jsonl)
- [optimal.tex](optimal.tex) · [optimal.pdf](optimal.pdf) · [check_optimal.py](check_optimal.py) · [optimal.jsonl](optimal.jsonl)
- [forecast.tex](forecast.tex) · [forecast.pdf](forecast.pdf) · [check_forecast.py](check_forecast.py) · [forecast.jsonl](forecast.jsonl)
- [longforecast.tex](longforecast.tex) · [longforecast.pdf](longforecast.pdf) · [check_longforecast.py](check_longforecast.py) · [longforecast.jsonl](longforecast.jsonl)
- [guess.tex](guess.tex) · [guess.pdf](guess.pdf) · [check_guess.py](check_guess.py) · [guess.jsonl](guess.jsonl)
- [reach.tex](reach.tex) · [reach.pdf](reach.pdf) · [check_reach.py](check_reach.py) · [reach.jsonl](reach.jsonl)
- [contacts.tex](contacts.tex) · [contacts.pdf](contacts.pdf) · [check_contacts.py](check_contacts.py) · [contacts.jsonl](contacts.jsonl)
- [curvature.tex](curvature.tex) · [curvature.pdf](curvature.pdf) · [check_curvature.py](check_curvature.py) · [curvature.jsonl](curvature.jsonl)
- [whole.tex](whole.tex) · [whole.pdf](whole.pdf) · [check_whole.py](check_whole.py) · [whole.jsonl](whole.jsonl)
