# Endpoint smoothing used in correction routes

**Verdict: promote the exact route-counting and single-length comparison;
keep two partial local mechanisms; local mixing at N log N remains unresolved.**

The user's suggestion produces a concrete improvement to the proof route.
A correction buffer of length r>=B=ceil(8N log(N+1)) can be sampled among
all spellings of its required product. Counting both the endpoint words and
the correction makes every factor N!/2 cancel. State density is at most
kappa^2 and joint successive-state demand is at most kappa^3, kappa=17/15.
This gives a rigorous route through windows of length r+1 with no exponential
counting penalty. The remaining issue is local transport inside those windows.

## Target, conventions and exact kernels

The global research target is uniform ordered length-m transposition words
of product identity. The reduction proves a statement on every endpoint
fiber Omega_m(G), with uniform law pi_m,G, rightmost-first composition and
d=binom(N,2). P holds with probability 1/2, otherwise chooses one of m-1
nonwrapping adjacent pairs uniformly and replaces it by a uniform pair of
the same product. The project K345 holds with probability 1/2, otherwise
chooses uniformly among feasible lengths {3,4,5}, then uniformly among its
nonwrapping windows, and resamples its product fiber exactly. Neither kernel
is changed here. H_t in the proof is a separately declared nonlazy exact
length-(r+1) heat bath, used only as a reference demand.

All polynomial statements concern N,m, not log N wires. Odd identity fibers
are empty; m=0 is singleton; m=2 lies below this comparison; N=2 is singleton.
The new comparison assumes N>=3, r>=B, m>=r+1 and matching endpoint parity.
It does not cover short near-minimal connected factorizations.

## What is new

The complete route and proof are in
[the manuscript section](../../papers/transposition_identity_samplers/sections/endpoint_buffer_routes.tex).
For independent uniform X,Y, use

    W_t = Y[1:t] C_t X[t+r+1:m],     0 <= t <= q=m-r.

Choose each internal C_t uniformly with product
product(Y[1:t])^{-1} G product(X[t+r+1:m])^{-1}, independently conditional on
X,Y. The first and last buffers are the original parts of X and Y, so W_0=X
and W_q=Y exactly. Each step changes one length-(r+1) window. For G=id, the
whole hybrid is an identity circuit; the correction buffer itself generally
has nonidentity product. Arbitrary identity insertions need not repair this
mismatch and must not change the prescribed total length.

Equations EB.2--EB.3 prove the constant relative-density statements by exact
completion counts. They hold for the stationary demand averaged over X,Y,
not separately for every prescribed pair. Both endpoints and intermediate
states are valid circuits, but these are still ideal long-window replacements.

Define gamma_r as the minimum gap of P on all length-(r+1) endpoint fibers.
The new theorem proves

    gap(P_m,G) >= gamma_r r / [kappa^3 q(m-1) min(r,q)]
              >= gamma_r / [kappa^3 q(m-1)].

For q=1 the direct bound is gamma_r. Taking r=B means only one base length
B+1 is needed, instead of the earlier interval [2B,4B-2]. The polynomial
comparison loss is larger than in the old reduction; we do not claim a
uniformly sharper numerical bound. The ideal growing-window mixing theorem
was already known. The exact demand calculation and single-length premise
are the new content.

**First unproved lemma for this route:** gamma_B >= 1/poly(N), uniformly
over all endpoint permutations of the required parity. A sufficient local
flow must transport independent uniform words inside each base fiber with
polynomial congestion at every physical intermediate word. The demand is
exactly the Poincare demand, so endpoint counting has not supplied this lemma.

## Two partial local mechanisms and their limits

1. **Prescribed-gate exposure.** The r2 analysis proves a Hurwitz flow from
   the size-biased law lambda_b(U)=pi(U) M_b(U)/E M_b to the uniform law with
   first gate b. Every intermediate density is <=kappa d. At r=Theta(N log N),
   however, P(M_b>0)=Theta(log N/N); most buffers have no such gate. The missing
   transport is from the full uniform law to lambda_b. Moreover a buffer
   recycled after one exposure has a fixed final gate, so sequential density
   factors cannot be multiplied without control. A monochromatic word blocks
   Hurwitz-only exposure outside its subgroup; square recoloring escapes it.
2. **Fresh instruction buffers.** A new potential V=D+c2/8 proves independent
   common-instruction contraction at rate 2/(9N^2). The
   [complete auxiliary proof](instruction_buffer_lemma.md) gives simultaneous
   synchronization, after endpoint conditioning, at O(N^3 log N) length for
   fixed error. Jointly conditioning the fresh word and its instructions costs
   at most (1-epsilon)^-1 in marginal buffer density. This applies to every
   requested product. It does not install that buffer by local moves. The
   first unproved step is a fixed-length local route and decoder with polynomial
   physical congestion using the auxiliary certificate.

For these instructions a prescribed monochromatic word a^r has a surviving
outside 3-cycle until one of three labels is selected in a rare reference
fallback. Its synchronization probability is at most 3r/N^2. Thus per-word
success at C N log N cannot be substituted for the proved fresh-buffer law.
Ignoring exceptional stationary mass also cannot establish a gap without an
escape estimate: a rare trap can carry order-one normalized variance.

The [claim ledger](claim_ledger.md) retains these negative and unresolved
findings. None proves slow mixing in the N log N regime. The unconditional
dense sufficient threshold remains **C N^6 log N**, for even identity lengths.

## Exact validation

Deterministic standard-library Python 3.12.3, seed null, starting commit
efe2ad8ea422a05ffc0ed4dceb6b9e2ae41721fb. No stochastic convergence claim.

```sh
python3 -B experiments/20261203-endpoint-buffer-routing/check.py > experiments/20261203-endpoint-buffer-routing/results.jsonl
python3 -B experiments/20261203-endpoint-buffer-routing/drift_check.py > experiments/20261203-endpoint-buffer-routing/drift-results.jsonl
python3 -B experiments/20261203-endpoint-buffer-routing/exposure_check.py > experiments/20261203-endpoint-buffer-routing/exposure-results.jsonl
```

- Exact state and edge-demand formulas checked by endpoint marginal counts
  and explicit uniform corrections on S3,m4; S4,m4,6; plus nonidentity S3,m5,6
  and S4,m5. Length, product and changed-window constraints pass.
- All endpoint smoothing values at B..B+5 computed as exact rational numbers
  for N=3..6; the claimed bounds pass. Earlier rounded floating displays
  were replaced by exact fractions to preserve the strict nonuniformity.
- All 600 window-overlap normalizations for r=1..20, q=1..30 pass.
- All 65 even nontrivial cycle types through S10 pass literal enumeration of
  every (i,j,eta), including separate ordinary-cycle classification checks.
- Both reference phases of the monochromatic obstruction pass for N=5..10.
- All 48033 exposure paths and exact one/two-position moments pass across
  every endpoint fiber for S3,r4,5 and S4,r4,6.

These are finite falsification checks of the mechanisms. Universal claims
have the separate algebraic proofs above. No new Markov kernel is implemented,
so this pass does not assert new empirical mixing diagnostics.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Sliding random correction route | uniform endpoint-to-endpoint demand | yes for G=id; product G always | macro route can; local realization unproved | full state/edge laws and normalization | promote comparison; local implementation conditional |
| Hurwitz exposure | size-biased input to first-gate conditional fiber | preserves product | no | all small endpoint moments and bijections | keep scoped flow |
| Fresh instruction certificate | auxiliary uniform endpoint buffer with bounded density after conditioning | yes when chosen endpoint is id | not a word-chain kernel | literal drift and prescribed-word obstruction | keep auxiliary lemma; localization unresolved |

## Review and disposition

The coordinator plus three inherited-model workers handled counting, local
transport and coupling audit. Workers had no tools: they reviewed explicit
excerpts, returned analytic checkpoints/finals, and the coordinator transcribed
them under `roles/`. The coordinator inspected source dependencies, reconstructed
proofs and ran every script. This is correlated internal review, not independent
human, blind full-source, or formal certification. No broad literature review,
background campaign, commit or push was performed in this research step.

Durable integration: new manuscript section, rebuilt canonical PDF, HANDOFF,
project-map record and a reusable counting/conditioning workflow lesson.
See the [integration receipt](../../notes/project-map/integration-2026-12-03-endpoint-buffer.md)
for reviewed fingerprints, repository checks and the complete changed-file list.
