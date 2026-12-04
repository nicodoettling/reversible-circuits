# Independent audit: recovering a local-rewrite history

## Target and convention

This is an analytical audit, not a sampling experiment. The adversary receives the **complete published gate list** and the public parameters. Let \(n\ge4\), let \(\mathcal S_n\) contain each NOT, CNOT, and Toffoli operation on valid wire placements once, and let \(d=|\mathcal S_n|\). All these gates are involutions. Products act rightmost first. Let \(m=2h\) and let \(T\) be the prescribed number of local updates. A uniform seed \(C\in\mathcal S_n^h\) determines the palindromic word \(C C^{-1}\). Each update is half-lazy; otherwise it chooses a feasible length from \(\{2,3,4,5\}\), a nonwrapping window, and a uniformly chosen same-product replacement of that length.

The inversion relation accepts **any** valid seed and sequence of at most \(T\) legal updates producing exactly the supplied gate list. Lazy updates pad shorter histories to exactly \(T\). A precise bit-level generator must also fix its finite random-choice encoding. Given a valid history, an encoding can be constructed efficiently because every constant-length replacement list can be enumerated in polynomial time. This audit assumes the encoding does not introduce an unrelated inversion problem.

The proposed hardness is an average-case, polynomial-time search claim on outputs of this generator. It is not hardness of evaluating the circuit (its value is identity), and not hardness of finding an equivalent circuit (the empty circuit suffices).

## Claim ledger

| Claim | Status | Assumptions | Evidence / independent check | Action |
|---|---|---|---|---|
| Zhandry's SCP counterexample provides a history-recovery algorithm for this generator | **Unresolved / not established by that paper** | None | Primary-source text, Sections 1 and 4, distinguishes split-conditioned versus global-conditioned words; no history is recovered | Do not say the candidate OWF was broken by this paper |
| Public reversibility alone gives an efficient inverse for the whole generator | **Unresolved; not justified by this observation** | None | A backward path must reach the special seed set within T steps; arbitrary predecessors need not do so | Explicitly distinguish local reversibility from recovering a seed |
| Constant T or constant m gives a polynomial-time inverter | **Proved** | Fixed absolute constant; explicit constant-size gate alphabet indexing | Enumerate backward paths of bounded depth, or enumerate the whole fixed-length word graph | Exclude these parameter regimes |
| Efficient bounded-length routing to any palindrome seed breaks the assumption | **Proved** | Route length at most T; route and local choices efficiently recoverable | Reverse the route, encode choices, pad with laziness | Make this a primary attack objective |
| Forward rapid mixing alone supplies such a route algorithm | **Unresolved / no implication supplied** | None | Mixing controls endpoint distributions, not constructive routes to a prescribed rare seed family | Do not use rapid mixing as an inversion theorem |
| Neither a concrete secure growing parameter regime nor a polynomial inversion attack for all polynomial m,T has been established | **Unresolved** | Public full descriptions, original random seed distribution | Scope of this audit | Retain only as an unvalidated candidate, not an accepted assumption |

## Why reversing updates is not an immediate break

For a word of length m, all one-step predecessors can be listed in polynomial time: at most
\[
  1+\sum_{r\in\{2,3,4,5\}:r\le m}(m-r+1)d^r
\]
candidates, before filtering for equal block products. Equality is testable on the union of wires touched by the old and new blocks, at most \(6r\) wires. This is a constant-size truth table for fixed r. Consequently, exhaustive predecessor search takes at most \(\operatorname{poly}(n,m)^T\) time. This is polynomial for constant T but does not establish a polynomial bound for a growing polynomial T. For constant m, the state space has at most \(d^m\) vertices, giving another polynomial inversion algorithm.

The correct seed test is syntactic palindromicity, since all gates are involutions. Semantically equivalent half-words do not automatically provide a generating tape: the second half must be converted into the syntactic reverse of the first by an allowed, sufficiently short history. That is exactly the missing search task.

## Seed rarity gives a precise limitation of backward random walking

Write \(\mu_m(\mathrm{id})\) for the return probability after m independent uniform gates and \(\pi\) for uniform identity words of length m. The seed set
\[
  B=\{C C^{-1}: C\in\mathcal S_n^h\}
\]
has exactly \(d^h\) elements, because its first h gates determine C. Therefore
\[
  \pi(B)=\frac{d^h}{d^{2h}\mu_{2h}(\mathrm{id})}
        =\frac{1}{d^h\mu_{2h}(\mathrm{id})}.
\]
This can be superpolynomially small even in compact parameter regimes. Here is a completeness-free combinatorial bound. There are
\[
  M_h=\prod_{j=0}^{h-1}(n-3j)\binom{n-3j-1}{2}
\]
ordered choices of h Toffoli gates with pairwise disjoint wire supports, for \(3h\le n\). For each unordered choice, every ordering of two copies of each gate is an identity word, since the gates commute and square to identity. There are \((2h)!/2^h\) such orderings. Distinct unordered gate sets give distinct words. Hence
\[
 |\Omega(n,2h)|\ge\frac{M_h}{h!}\frac{(2h)!}{2^h},\qquad
 \pi(B)\le\frac{d^h}{M_h}\frac{2^h h!}{(2h)!}.
\]
For \(h=\lfloor\sqrt n\rfloor\), the exact NCT alphabet size is \(d=(n^3-n^2+2n)/2\), and \(d^h/M_h=\exp(O(h^2/n+h/n))=\exp(O(1))\). Stirling's formula then gives \(\pi(B)\le\exp(-\Omega(\sqrt n\log n))\).

If the reverse walk starts at stationarity, the probability of hitting B within R steps is at most \((R+1)\pi(B)\), by stationarity and a union bound. This proves that simply starting with an approximately uniform identity word and running the public walk backward does **not** have a general polynomial success guarantee. It does not prove that the actual planted starting distribution is stationary, that its early reverse trajectory has this bound, or that more intelligent inversion is hard.

## Exact relevance of the new paper

The primary-source paper *Distinguishing Split Random Reversible Circuits* by Mark Zhandry was inspected through `/tmp/zhandry-2026-3120.txt`. Its first-gate test separates an ideal experiment that independently conditions two circuit halves around a chosen hidden cancellation from an ideal global conditional circuit distribution. The test uses a small set S associated with a chosen decomposition, or its nonuniform hard-coding. The paper explicitly says the attack is not directly an attack on the actual local-mixing construction.

The history-inversion candidate has neither independently resampled conditional halves nor an adversary-selected decomposition as part of its experiment. A seed is sampled randomly and the **whole word**, including windows across its midpoint, is mixed for finitely many steps. Thus the paper refutes a potential proof route or stronger split-randomness premise, not the stated inversion search claim. This distinction supplies no positive security evidence.

Even if a future experiment finds an efficient distinguisher for the finite-step generator versus uniform identity words, that alone does not provide an inverter. Indistinguishability and inversion are separate requirements. Conversely, an inverter is immediately fatal to the inversion assumption even if outputs look perfectly random.

## Recommended disposition

**Do not promote this to a cryptographic assumption yet.** The previous answer proposed a concrete average-case search problem but did not identify a defensible parameter regime, an independent reason for one-wayness, or a reduction from an established assumption. The new paper removes support for a nearby split-sampling justification, while leaving this narrower search problem open.

The decisive next attack target is a polynomial-time algorithm that takes a typical generated word to **any** palindrome seed within T legal moves, including cancellation/commutation elimination, gate-polynomial normal forms, and other constructive routing methods. No such general algorithm was proved or implemented in this audit. No lack-of-attack claim should be read as evidence of security.

## Dependencies and boundary checks

- Proved directly here: predecessor enumeration bound, constant-parameter inversion, seed-count identity, commuting-gate lower bound for the identity-word count, stationary hitting union bound.
- Source-dependent: the scope and stated limitations of Zhandry's SCP refutation.
- Unresolved: security for growing polynomial m,T; typical constructive inversion; whether the finite-step description distribution approaches the global conditional law.
- m=0: only the empty word, trivially invertible. m=2: every identity word is gg, hence already a seed. Odd m: not generated by this particular even-length planting rule; no assumption is asserted there. n<4: excluded from the intended group convention, but finite/constant-size domains cannot serve as asymptotic cryptographic security parameters.

No sampler logic was changed, no numerical evidence was used, and no global repository files were edited by this worker.
