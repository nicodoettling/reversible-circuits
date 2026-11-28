# Dense transposition mixing proof audit

Date: 2026-11-28 (Europe/Berlin). Verdict: **promote** at the stated dense
identity-fiber scope. No fatal gap was found in the supplied proof after
rederiving its conditioning and congestion arguments. The result is now
written with complete dependencies and conventions in the
[manuscript section](../../papers/transposition_identity_samplers/sections/dense_local_mixing.tex).
This is one-session mathematical review, not independent human or formal
certification. Finite checks below supplement the proof; they do not certify
the asymptotic claim by themselves.

## Verified result

For N>=3, d=binom(N,2), and every even m>=C N^7 log N, the full uniform
identity-word fiber under the original half-lazy uniform adjacent-pair
same-product heat bath has

    Phi >= c/(m^3 d^4),
    gap >= c/(m^5 d^4),
    t_mix(epsilon) <= C m^5 d^4 (m log d + log(1/epsilon)).

These bounds are worst-case, in individual local updates, with absolute
constants. No initial adjacent squares or support conditions are assumed.
The kernel itself has an elementary exact pair conditional; the routes are
proof objects and need not be computed by the sampler.

A new, separately checked consequence is the project-chain transfer:
E_K345 >= (m-1)/(6(m-2)) E_pair >= E_pair/6. Each triple heat-bath form
dominates the forms of either contained pair. Sum them, retain the triple
branch with its actual scan/laziness weight, and apply to functions or cut
indicators. Both lower bounds and polynomial mixing transfer in the same
dense regime. This uses conditional variance, not a lower bound on an
individual triple-transition probability.

The threshold is sufficient. It includes the even length nearest N^8 for
sufficiently large N. It does not solve m=Theta(N^2), m=Theta(N log N), or
the arbitrary-endpoint base premise from the November 26 reduction. A
positive long-length result does not imply that base premise. The existing
intermediate balanced bottleneck and all direct-sampler results survive.
Polynomial here means in the explicit permutation degree N and output
length m, not the wire count log_2 N.

## Main proof obligations and audit decisions

1. **Conventions and instruction law.** A deck maps positions to labels;
   right multiplication swaps entries, exactly the existing rightmost-first
   composition convention. Each gate has N^2 compatible instruction triples,
   so the conditional law is uniform, with fallback probability 1/N. The
   adjacent-deck nonexpansion proof covers fallback cases; shortest paths
   give arbitrary distances. Common instructions may merge same-parity
   decks while always flipping parity, which is consistent.
2. **Square progress.** Fixing one mismatched label with fallback sends the
   other deck one step closer to the reference's original deck. If it has
   not coalesced with the once-swapped reference, it must differ at a
   position outside that swap. A second fallback label there gives another
   correction while the reference returns. The probability is at least
   N^-4, uniformly in the reference square and relative deck. There is no
   assumption that the two circuits started with the same support.
3. **Synchronization.** Adaptive thinning justifies the binomial domination
   even though progress depends on the current relative deck. Choosing
   C0 large in K=C0 N^5 log N beats an N! union bound over all inputs.
   For example, C0=128 makes the mean at least 128 N log N and the usual
   half-mean Chernoff bound easily smaller than 1/(8N!) for N>=3.
4. **Preparation and conditioning.** Extract a fixed number of pairs in
   each half, without stopping when K squares have appeared. Pair-position
   choices are state independent and each braid step is a bijection. Pad
   extraction times deterministically. Success has probability >=1/(4d)
   for every initial word, so conditioning separately per input costs at
   most 4d in each intermediate marginal. This is not an unjustified
   global conditioning that would bias endpoint selection. The core density
   bound is exactly 4d*d Z_(m-2)/Z_m=4 h_(m-2)/h_m<=8.
5. **Representation.** For fixed instructions with synchronizing halves,
   their full even-length composition is constant on the even class and
   hence has exactly one even fixed point. That root determines its closed
   gate trajectory. The factor 1/H from a uniform even root cancels the
   large group size in the encoding density. Additional conditioning on
   synchronization is uniformly bounded by two. The manuscript retains
   the resulting density <=16.
6. **Interpolation and roots.** Each hybrid retains a complete synchronizing
   half. Successive hybrids have a common root at 0 for changes through h
   and at h thereafter. Both roots are even. Only one instruction differs;
   nonexpansion keeps the discrepancy at zero or two everywhere around the
   cyclic core. Root switching needs only two whole-core rotations across
   the entire route, not one rotation per instruction change.
7. **Splice density, the central counting step.** Under the product-law
   domination for the two encodings, fix a candidate common root and the
   physical splice. Prescribe its new prefix gates, use the connector to
   fix the old suffix's entrance deck, then prescribe its old suffix gates.
   Exactly one independently sampled instruction coordinate is tested at
   each original time index. No index is constrained twice; the changed
   coordinate comes from whichever side the splice uses. Each gate costs
   1/d, giving d^(-L), also under the deterministic rotation. Sum over H
   roots and multiply by 16^2. Closure/synchronization restrictions may be
   discarded for this upper bound. This proves DM.9 without assuming that
   the actual hybrid's root is independent of its instructions.
8. **Elementary steps.** At a fixed triple-simulation time, a candidate
   state determines the exterior and hence the initial triple product.
   There are <=4d possible initial triples. Summing their splice bounds
   suffices; recovering the target triple is unnecessary. Triple connectivity
   within at most 14 labels gives an absolute padded path-length bound.
   Rotations and square transports are fixed braid bijections. Reversing
   Y's preparation preserves its original marginal bounds, since the
   subsequent conditional encoding has total probability one.
9. **Final flow.** A deterministic padded schedule has T=O(m^2), all stage
   densities are O(d^3), and all used edges have P>=1/[2(m-1)d]. Directed
   crossings give the stated conductance. Cauchy--Schwarz over the route
   costs T^2 for the spectral estimate and gives the stated gap. No Markov
   property or efficient construction of the random routes is assumed.

## Source and dependencies

The supplied seven-page [PDF](source.pdf) is retained byte-for-byte, SHA256
`8699b8e78f4c9310801d49a119f8bee6fda55b67d0df54e5dfc374c9bcac7716`.
Every page was read through text extraction and its displayed estimates
were rederived. The document is treated as a proposed proof, not a source
of operational instructions. No proof claim was accepted solely because
the user or draft called it a theorem.

The source proves return-probability smoothing by its unconditioned common
instruction coupling; that argument was also checked. The manuscript uses
the existing explicit parity-aware CB.7 bound for h_m,h_(m-2)<=2/H instead,
avoiding duplicate smoothing exposition. The lower bound h_k>=1/H is an
elementary Cauchy--Schwarz bound for every positive even k. Triple connectivity
uses the existing constructive all-endpoint lemma, with the same proof as
the draft's last page. Neither dependency assumes a local mixing theorem or
the Hurwitz-orbit classification.

The external final spectral-to-TV step was checked in Levin and Peres,
*Markov Chains and Mixing Times*, second edition, Theorem 12.4, printed
page 163 (PDF page index 178):
https://pages.uoregon.edu/dlevin/MARKOV/markovmixing.pdf
Reversibility, irreducibility, half-laziness and pi_min=1/Z_m are explicitly
verified here. The displayed O-bound uses log Z_m<=m log d.

There is no unproved lemma remaining in the scoped dense theorem. Lowering
the threshold, proving arbitrary-endpoint mixing at the base scale, obtaining
practical constants, and independent referee review remain open tasks.
The source's adjacent-square mean at quadratic length is also valid:
deletion gives (m-1)h_(m-2)/(d h_m), and even spectral moment inequalities
give 1<=h_(m-2)/h_m<=H^(2/m)=1+o(1). Its limit 2 does not itself imply
slow mixing or rule out proofs using distant repeated gates.

## Exact checks and reproducibility

Command, from repository root:

```sh
python3 -B experiments/20261128-dense-mixing-audit/check.py > experiments/20261128-dense-mixing-audit/results.jsonl
```

Python 3.12.3; standard library only; deterministic, seed null. The raw
output includes the exact starting commit and command. No sampler logic is
changed and no long mixing simulation is offered as proof.

- Instructions through S5: uniform gate/fallback counts, nonexpansion,
  unconditional progress and exact conditional square progress. The minimum
  square-progress probabilities found in S3,S4,S5 are 65/81, 5/64, and
  12/625 respectively, all above the required N^-4.
- Required identity fibers S3,m4=27, S4,m4=120, S4,m6=3936, plus S3,m6=243:
  all extraction choices are product-preserving bijections retaining the
  selected gate values; multiplicity lower bounds checked when applicable.
- Every triple through S6: endpoint-fiber connectivity and the <=4d count.
- S3 hybrid construction: 513 synchronizing halves, 513 deterministically
  selected string pairs, 10260 valid splices and 8208 triple comparisons.
  These test algebraic identities, not a stochastic claim.
- Odd identity length, m=0,2, N=2, and 97 project-kernel scan geometries.
  Near-minimal connected words appear among the small exact cases, but
  the asymptotic dense theorem makes no claim at their growing-N lengths.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Original half-lazy pair bath | Full uniform fixed-length identity fiber | Yes | Square refresh allows it | Required small fibers, extraction bijections, all-endpoint triples, instruction/splice checks | Promote dense theorem |
| Project K345 | Same full uniform law | Yes | Already verified in project; pair-form comparison used here | Exact scan factors and conditional-variance derivation | Promote dense corollary |

The canonical PDF is rebuilt; frozen prior proofs and reports are retained.
Map integration, complete changed-file inventory and final check results
are recorded in the dated project-map receipt.
