# W1 informed review of O2 and supplementary state bounds

13 Dec 2026 UTC. Nonauthor **keep** for the coordinator's C1-order v1 proof. My [initial reconstruction](review-order-statement-01.md), SHA-256 84f43a658998f03a688ec078958a41d5a56664782dbcfc56720166fed28aea0b, was frozen before I opened that proof. It records both prompts, correlation and prior exposure. I have since also seen [W3's statement-only argument](../w3/15-C1-order-statement-review.md). Only the O2 proof and the elementary checks below are in scope. This is correlated internal review. The further profile statements 1 and 2 below are author arguments, pending nonauthor review. Statement 3 is addressed in a [separate proof](proof-order-late-01.md).

SHA-256 relative to the experiment root.

~~~
e0bb983624892d9400519f0f59867710b8858d488d2980a6968205dc6f3239f9  coordinator/C1-order-statement-v1.md
78ef93597ff8eb96e8b97da9a018e618098ff6e29aab52b6a0eacca43260995a  coordinator/C1-order-proof-v1.md
fab331015d76450de81b342271f33a208d489fafad6dd2f0551d4577675a493f  coordinator/C1R-statement-v1.md
04d72e202a5c7b4484fcd92fd23e806f64d0281a6b8f201fa3f0b26764cc278e  coordinator/C1R-proof-v1.md
c2c35b3b26619979f6ad8a8a56ead652fd505dca23007936361f230242627eb5  coordinator/C1-core-v1.md
3e82d082a1a872f472ad8522001ac3b2645458576491053e1b8776d4d682d0f9  coordinator/C1-small-proof-v1.md
bcf2a260d03c637a1f637695582e923e1b4a7c63d725936f16288b459c3bddba  w1/proof-law-01.md
5eab25ab8c623de94787f9d522bd8f6fd532399f0de741cb8523c570deb0d632  w1/freeze-order-profile-01.md
~~~

## Audit of the coordinator's O2

**Proved** under the specified model. O2a correctly bounds each fixed pair of slots and signed sum by integrating the exact coefficient kernel over F, including schedules without a Y. This permits exactly one schedule-TV charge over the entire union. The estimate uses the two literal signs per A class. There are no independent signs assumed after realization of the schedule. O2b's list can overcount impossible interactions, which only helps the upper bound. Each successful interaction with at most b bits is represented by at least one of the \(2^b\) padded strings, even if the answer lengths are variable, because all end and timing signals are charged unambiguously. Future write sets determine past slot sets under success, despite the adaptive order. Membership in the maximizing list need only upper-bound a probability, as the proof explains. The observer never receives that list, the adaptive trace or the cut state. CP-1's support-selection problem is avoided by bounding mass for a fixed union, using an independent fresh tape to generate candidate lists and the maximum over fixed lists per state.

The sentence about an optional polynomial cutoff on impossible simulations in O2b is applicable when a polynomial running-time cap is part of the actual model. For the stated strengthening to an unlimited suffix a list can instead be defined by the terminating simulations alone, as in my pre-release argument. This is an existence proof. No need arises to decide which impossible transcripts terminate.

O2c sums over a polynomial number of integer allocations of the cost and deep cuts, where \(\eta_h=1+\mathrm{negl}\). It explicitly limits its \(akw-f^2\) consequence to \(h\ge p(1+f^2)\), so the early-cut counterexample in my initial review presents no contradiction. The simultaneous interpretation uses charges on the same realization, without conditioning on a latent cut or adding past costs at one cut to those at another. Separate machines with no joint experiment have only their own marginal assertions until a coupling is specified. Chronological seed regeneration remains legal and pays no retrospective communication. Given the earlier C1-small and C1R conclusions, the resulting gap is unchanged. The computational comparison remains **conditional** on the exact named DLWE-S assumption, with only final words observed. Neither pseudorandom forward coins nor free access to an archive automatically satisfy the fresh-coin proof. An efficient monitor of a fixed efficient machine and its actual charged protocol can transfer the measured cost under the separate forward-tape assumption. The review does not give a new cryptographic reduction.

## Supplementary profile 1. Simultaneous lower bound

Use [freeze-order-profile-01](freeze-order-profile-01.md). **Proved** at author scope. In the proof of O2b we can replace the individual atom upper bound \(q^{-A_*}\eta_h\) by any valid uniform upper bound for the signed A sum on a fixed subset under V, the uniform schedule with uniform conditional return coefficients. By closure a subset and its complement have opposite sums, so it suffices to estimate the smaller side I of cardinality h. For each fixed I choose a clock pivot on the larger side in every column where possible. A column with no such pivot contains r slots of I. Thus the number of I pivots is at most \(\lfloor h/r\rfloor\). The clock bijection holds for this choice separately at every fixed I. At least \(h/2\) iid free indices lie in I and at least \(L/2-p\) in the complement. This choice does not assert independence from an algorithm-selected I.

Put \(A_*=ak,\ \alpha=(4a+1)/p\). The probability of any missing A class on the larger side is at most
\[
 A_*\exp[-2(L/2-p)/p]=\exp(-\Omega(p f^2))
\]
in the quadratic band. On the smaller side let H be the number of distinct A classes among its free slots only. For \(p\le h\le n/256\), write \(x=h/n\) and \(d_0=\lfloor A_*\sqrt x\rfloor\). Eventually \(\alpha\le\sqrt x\) uniformly since \(\alpha=O(1/k)\) and \(p/n=\Theta(1/f)\). For \(H\le d_0\) the free indices all belong to the non-A list or to some fixed list of \(d_0\) A classes. Union over these lists gives
\[
 \Pr_F[H\le d_0]\le\binom{A_*}{d_0}
       \big(\alpha+2d_0/p\big)^{h/2}
 \le (4\sqrt x)^{h/2}\le x^{h/8}.
\]
Here \(A_*\le p/2\le h/2\) absorbs the count of lists, and \(4\sqrt x\le x^{1/4}\) when \(x\le1/256\). A zero threshold causes no problem. Outside these two exceptional events more than \(A_*\sqrt x\) classes have a free slot on each side or are at least present on each side. Their independent uniform displacements bound the conditional maximum atom by \(q^{-A_*\sqrt x}\).

Consequently every fixed signed-sum atom on such a set is bounded by the sum of the preceding three estimates. The first is \(2^{-\Omega(n)}\). The second is \(2^{-\Omega(h\log_2(e n/h))}\). The third has the same upper order since \(A_*w=\Theta(n)\) and \(\sqrt x\log_2(e/x)\) stays bounded on \(0<x\le1\). For \(h\ge n/256\) use the O2 atom bound directly. Then \(2(h-p)/p=\Omega(f)\) eventually and
\[
 q^{-A_*}\eta_h
 \le (2^{-4f}+2\exp(-\Omega(f)))^{A_*}
 =2^{-\Omega(n)}.
\]
Together these give the atom bound \(2^{-c G(h)}\) for a fixed \(c>0\) uniformly in h for large k. Neither a data-law TV error nor the missing-class estimates are charged separately per actual adaptive trace. O2b applies to one fixed list union. Put \(s=b=\lfloor cG(h)/4\rfloor\) at each cut. The probability of sum at most \(\lfloor cG(h)/4\rfloor\) is at most \(2^{1-cG(h)/2}+\zeta+2\delta\). Summing over the polynomially many cuts gives a negligible failure bound, because \(G(h)\ge p\) and both additive errors are negligible. This proves profile 1. It asserts no lower bound for cuts with \(h<p\).

## Supplementary profile 2. Attainment at a prescribed early cut

**Proved** at author scope by the full construction in §4 of the [statement-only review](review-order-statement-01.md). To make the order quantitative, \(d=\lfloor pf/h\rfloor\) eventually there, \(C\le32pf=O(n)\), \(h=o(n)\), and \(d\to\infty\). Consequently
\[
 1+h\log_2(e C/h)=O(G(h)),\qquad
 (W+A_0)\log_2(k+1)=O(pf/d+f)=O(h).
\]
The bound on C in the cited proof includes the cost of choosing the subset adaptively. Merely storing an unsorted list of positions could cost too much. A lexicographic rank computed on the pre-cut side and a decoder on the post-cut side suffice. Alternatively a colexicographic rank can be accumulated as marks occur. No future channel from the prefix is necessary. A pre-cut R-row test can use bounded polynomial scratch, erased before the t-th output. The all-zero and maximal digit cases use the same successful-coverage or exact completion fallback logic. The early construction permits larger state before and after the chosen cut. For \(h=\Omega(n)\) the chronological O1 algorithm gives \(O(n)=O(G(h))\) throughout.

The statement-only proof, the above profile and the separate late proof are analytical. These are not new cryptographic candidates or executed algorithms. No finite executions or extra interpretation of the prior jobs are claimed. Reopen for altered pivot freedom, a missing closure equation, a different output access protocol, a trace observer or an uncharged retrospective channel.
