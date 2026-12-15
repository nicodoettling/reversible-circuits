# Independent audit of the odd-middle-deck reset proof

Date: 2026-12-15, 12:25 UTC. Source: ../reset_excursions/proof.md, read in full including its general-star extension. **Verdict: certify the distance-two reset/coalescence theorem at its stated constants; certify the N^(7/2) log N consequence using the simpler geodesic lifting below.** This is correlated internal mathematical review, not external certification.

## 1. Uniformity of the middle transposition

Start the reference at e, the discrepancy deck at q=r eta, and the middle deck at z=eta, with r fixed transposition and eta uniform. Then D(e,z)=D(z,q)=1. Every common map is nonexpansive and flips each deck's parity, so both odd distances stay exactly one. Consequently R=P^{-1}Z is always a transposition, and before coalescence it lies on a distance-two geodesic from P to Q.

I reconstructed the kernel on R. For R=a, each ordinary branch resets R to a uniform transposition, giving probability 2/N^2 to each output; the N fallback choices add 1/N to a. Disjoint R holds except for the two moved-label fallbacks, which send it to a. For overlapping R, the two ordinary orientations produce R and aRa, and the fallback counts give the displayed correction. The three column types sum to one exactly. Thus R is uniform at every deterministic time, including after Q has coalesced with P.

Independent finite check: audit_reset.py evaluates the literal DM.3 map on every compatible instruction triple at P=e, rather than calling the source's relative-kernel formulas. All rows and column sums passed for N=3,...,8; raw output is audit_reset_results.json. This supports, but does not replace, the three-case all-N algebra.

## 2. Birth events and their probabilities

Before coalescence q is either a three-cycle or two disjoint transpositions. For a geodesic transposition R, removing any moved vertex j outside R's endpoints leaves exactly R. There is at least one such vertex. If reference a overlaps R once, its reference fallback therefore produces the three-cycle aR, with support the three vertices in supp(a) union supp(R).

The unconditional overlap probability is c_N=2(N-2)/d>=2/N. The correct lower bound is

    P(birth at t) >= N^(-2) [c_N-P(T<t)]
                  >= N^(-2)(c_N-p),   p=P(T<=N^2).

This is sound: the proof uses the unconditional uniform R marginal and subtracts the entire earlier-stop event. It does not assert uniformity conditional on survival. If the bracket is negative, the desired final success estimate is already immediate or the lower bound is simply vacuous.

## 3. Virtual-triple coherence

A birth marks the whole three-cycle support and distinguishes the endpoints of the current prescribed edge a_t. Before the first collision of the three virtual marks, a reference fallback selects one of them with probability exactly 3/N^2. Conditional on avoiding that kill at the current step, the induced mark map has a location-independent law: fair collapse with probability (N^2-N)/(N^2-3), full swap otherwise. This validates the independent normalized-map construction.

The virtual continuation must remain defined after real erasure and after T; the source does so. Its success probability is bounded below uniformly in the third vertex by r_3^(N^2) h_t, where h_t concerns the distinguished edge under the independent normalized suffix. The first collision among three marks occurs no later than collision of the distinguished pair, and avoiding kills is required only before that first collision. Hence using the smaller factor r_3^(N^2) is safe.

The backward copying identity yields sum h_t>=(N^2+3)/2. Since (1-3/N^2)^(N^2)>= (2/3)^9>1/64 for N>=3, sum w_t>=N^2/128. Future certificates need not be mutually independent; linearity of expectation and their uniform conditional lower bounds are sufficient.

Until real erasure, ordinary updates between distinct cycles transport the three support marks injectively. A fixed-label reference fallback transports them by a full swap. A moved-label fallback selects a member of the entire three-cycle support and kills that certificate. An ordinary encounter in the marked cycle clears it; when marks are present this is necessarily a long-cycle encounter. The fair orientation is still unexposed at such an encounter, and at least one orientation contracts.

There is at most one active useful triple: a later moved-fallback birth would kill the prior triple. Thus each ordinary long encounter consumes at most one useful birth, and at most one active useful birth may be charged to T. This establishes U<=H+1_{T<=L} and EH<=2p without survival conditioning. Combining with EU>=(c_N-p)/128 gives p>=c_N/385>=1/(256N).

## 4. From a reset to arbitrary initial distance two

The existing forest argument may be stopped at the first ordinary encounter or first drop. Before this stop, no successful useful tag can disappear except at the stop; at most b+1 tags, including a possible stopping-step birth, are charged. Its prior expectation estimate consequently gives stop probability at least 1/33 within N^2 gates.

At that stopping instruction either there is a direct drop, or the ordinary-reset branch has residual r of length one and an auxiliary eta that is still fresh. Apply the reset lemma before exposing eta, including any immediate contraction from eta in its success event. Uniformity in every prescribed suffix permits a random stopping time and leaves N^2 further gates inside the 2N^2 horizon. Hence every initial distance-two pair coalesces in 2N^2 gates with probability at least 1/(8448N), and its mean coalescence time is at most 16896N^3.

The distinction between branching on the reset instruction and conditioning on its noncontracting output is essential. The source correctly uses the former.

## 5. A simpler lifting: no general-star extension is needed

**Lemma (proved).** Suppose every reference/other entrance pair at distance two, under the prescribed-reference instruction law, coalesces within B gates with probability at least p_*. Then every pair at positive even distance b drops by at least two within B gates with probability at least p_*.

Proof. Pick a deck Z on a shortest path from P to Q satisfying D(P,Z)=2 and D(Z,Q)=b-2. Apply the same instructions to all three decks. The P,Z pair satisfies the assumed distance-two theorem because the instructions are conditioned on the original reference P trajectory. Meanwhile nonexpansiveness gives D(Z_t,Q_t)<=b-2 at every time. Whenever P_t=Z_t, therefore D(P_t,Q_t)<=b-2. No conditioning on Z's generated gate word, and no separate coupling, is used.

With the audited distance-two result, take B=2N^2 and p_*=1/(8448N). This gives the desired b-independent progress directly. It does not require the general-star construction or its more elaborate multi-tag charging.

Combining with the existing b^2/(512N^2) success in N^2 gates, every block of 2N^2 gates has progress probability at least c max{b^2/N^2,1/N}. At radius phase r, until distance is at most r/2, use p_r=c' max{r^2/N^2,1/N}. O(r log N/p_r) blocks suffice for the usual binomial lower tail and union bound over at most 2N^(2r) current images. Thus the phase costs

    O(min{N^4/r,N^3 r} log N).

The dyadic sum is O(N^(7/2) log N): the crossover is r~sqrt(N), and both tails are geometric. Conditional-on-history restarting is legitimate because every future instruction remains independent with its prescribed gate law. The final radius at most one is zero by parity. Constants can retain total failure below 1/16, exactly as in the marked-forest phase argument.

This establishes true all-root synchronization, so the existing pointwise one-square preparation and RS.5 encoding interface apply at m>=C N^(7/2) log N. The quantitative tensorized gap improvement in this role is compatible with this smaller threshold.

## 6. General-star extension: retained supplementary finding

I also checked the new star invariant analytically. A moved fallback outside the core cuts only its selected vertex out of the core cycle. If a overlaps the core once and the update does not drop distance, its noncore endpoint lies outside the cut core-cycle. Any old leaf at that endpoint must therefore have been the removed vertex. After swapping by a, no surviving leaf equals the new leaf at the old common endpoint. This proves the claimed distinctness step.

The remaining star rules are consistent: ordinary encounters in the core cycle clear all tags; encounters elsewhere fix the core and its marks unless the process stops; moved fallbacks at a core endpoint kill every triple. The cardinality bound b-1 and stopping charge of b are sound. I found no flaw, but recommend using the simpler lemma in Section 5 for integration and retaining the star argument as supplementary evidence rather than adding an unnecessary dependency.

## Boundaries and scope

N=2 has no distinct same-parity distance-two pair. N=3 satisfies the constants and includes immediate success eta=r. Odd global identity lengths, m=0 and m=2 remain outside this auxiliary theorem. The new threshold is sufficient; it does not assert fast mixing at every smaller length, move the sparse bottleneck, or prove N^3 log N synchronization.
