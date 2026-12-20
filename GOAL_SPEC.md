# Goal Specification: Randomized Reversible Circuits

## Current goal (2026-12-19)

Given a short reversible circuit R on n wires, randomize its description
while implementing exactly the same permutation, using a fixed public length
of order N^(1-epsilon) for N=2^n and constant epsilon>0. Seek computational
indistinguishability from the uniform word law at that endpoint. Also study
the weaker xiO-style comparison between equivalent inputs separately.

The [current contract and two research designs](notes/reversible-xio-20261219/README.md)
specify the basis, observer scale, size budget, and independent deliverables.
They supersede the identity-only default below, not the evidence for it.
Both investigations [launched on 19 December](notes/reversible-xio-20261219/RUNBOOK.md).
The designs do not establish either result.

## Assumption policy (2026-12-19)

For all project goals, exclude evasive LWE, decomposed LWE, evasive
inner-product functional encryption (including IND-evIPFE), and related
evasive-style assumptions. This applies to public- and private-coin
variants, uniform and nonuniform formulations, and dependencies inherited
through other primitives. Changing the name or restricting the sampler
does not make such a premise admissible.

Check the full dependency chain before selecting a construction. An
ordinary decision LWE premise does not by itself trigger this exclusion,
but proving only the precondition of an excluded implication is insufficient.
If a premise is borderline, leave it out pending explicit user approval.
This is a research policy, not a claim that any assumption has been refuted.

## Previous goal: hardness-grounded identity words

Date: 2026-11-20

The following is the November goal and its two reserve goals. It
replaces the mixing-only specification of 2026-08-11 as the default target,
following the user direction of 2026-11-14 recorded in `HANDOFF.md` and in
the [alternative-generator hardness brief](notes/alternative-generator-hardness-20261114.md).
The earlier specification, with its worker roles and run protocol, is
preserved in Git: `git show 502a6f0:GOAL_SPEC.md`.

This file records a goal.  It does not launch a run and it does not endorse a
hardness assumption.  The change of priority changes no mathematical status:
the reserve goals remain open.

## Decision Question

```text
Is there a gate library with succinct gates and an efficient sampler of exact
identity words of length polynomial in log N whose output is computationally
indistinguishable from the uniform identity-word law, under a named
assumption?
```

The user suspects that literal transpositions are poorly suited to this goal.
That is a motivation for comparing libraries, not a proved lower bound.
Kassabov's explicit bounded-size generating sets for symmetric and alternating
groups are the first candidate (arXiv:math/0503204, arXiv:math/0505624).

A useful outcome is one of:

- an explicit public model, one executable candidate sampler, and a
  falsifiable residual hardness question
- a checked obstruction, with a statement of whether it rejects one
  construction, one generator realization, or a parameter regime
- a reduction from a named assumption, or the first missing step of such a
  reduction stated as a standalone lemma

Do not replace this computational goal with statistical mixing of the
`GL_d(F_2)` transvection chain or of the `S_N` heat-bath chain.

## Target Contract

Fix the following before proposing a construction.

- **Security parameter.**  `lambda = ceil(log_2 N)`, where `N` is the
  permutation degree, unless another convention is declared.
- **Library.**  A finite set `S` of gate symbols, each with a declared
  permutation of the `N` points.  State the inverses, the symbol
  multiplicities and the composition convention.  The project default is that
  products act rightmost first.
- **Succinctness.**  Each symbol has a description of `poly(lambda)` bits.
  Evaluation and inversion on a `log N`-bit point label, and the
  reversible-circuit cost of a gate, are polynomial in `lambda`.  This must be
  checked: an explicit permutation of `N` points need not have a
  `poly(log N)` implementation.
- **Length.**  `m = poly(lambda)`.  Declare the admissible lengths and reject
  infeasible ones explicitly.
- **Output.**  An explicit length-`m` word whose product is the identity on
  every execution.
- **Comparison law.**  The uniform law `U_S(m;id)` on

  ```text
  Omega_S(m;id) = { (s_1,...,s_m) in S^m : s_1 ... s_m = id }.
  ```

  A noisy-bridge cover is a separate variant with its own correctness error
  and noise parameters.
- **Adversary.**  State whether it sees symbolic words, circuits,
  point-evaluation access or full permutation tables; whether it is uniform
  or nonuniform, classical or quantum; and how many samples it receives under
  the same public parameters.
- **Cost.**  The sampler runs in time polynomial in `lambda` and `m`.

The library is supplied under one of two contracts.  A result under one does
not transfer to the other.

- **F, fixed public library.**  `S` is fixed before the sampler's randomness
  and there is no trapdoor.  For every polynomial `q`, `q` independent sampler
  outputs are compared with `q` independent draws from `U_S(m;id)`.
- **K, setup-generated library.**  `Setup(1^lambda)` outputs a public library
  description `pk` and possibly a secret `sk`.  The pair of `pk` and `q`
  sampled words is compared with `pk` and `q` independent uniform identity
  words for that `pk`, under the same setup marginal.  Generating a new `pk`
  with every word answers a different experiment.

## Parameter Facts

- `log |S_N|` and `log |A_N|` are of order `N log N`.  A word of length `m`
  over an alphabet of size `D` reaches at most `D^m` group elements.  At
  `m = poly(log N)` the endpoint of the unconditioned walk is therefore far
  from uniform on `S_N` or `A_N`, whatever the expansion.
- The goal therefore lies below the statistically dense regime.  It asks for
  indistinguishability from the short-bridge law `U_S(m;id)`.  Statistical
  density is a hypothesis of one proof route, not an eligibility condition.
- Expansion of the Cayley graph concerns the unconditioned endpoint walk.  It
  implies neither efficient sampling of words conditioned to return to the
  identity nor computational hiding of a structured sampler's word law.
- Kassabov's generators are permutations of all `N` points.  They are not
  automatically small local gates on `log_2 N` wires.

## Evidence Baseline

Status on 2026-11-20.  Unless stated otherwise, results were produced and
reviewed by agents of one model.  None is externally certified.  Bracketed
names are records in [PROJECT_MAP.md](PROJECT_MAP.md).  The work of 2026-11-13
and 2026-11-14 is not yet in the map.

Leads, not audited inputs:

- Kassabov's two papers.  Only their abstracts were checked.
  Construction-level uniformity, representations, theorem hypotheses and gate
  implementation are dependencies to investigate [ALT-EXPANDER, `open`].
- The noisy permutation-code and relator-mixing proposals in `HANDOFF.md`
  [ALT-CRYPTO, `open`].

Refuted:

- Sparse replacement noise does not hide the two tested relator and path-star
  constructions [ALT-NOISE-ATTACK].
- Planted identity subsequences of polylogarithmic or `N`-gate size in an
  `N^2`-gate transposition host leak with inverse-polynomial advantage.  An
  `N`-gate host with a polylogarithmic plant is `unresolved`.  These are
  author arguments with exact checks and no independent review
  (`experiments/20261110-planted-scaling/`).
- In the `GL_d(F_2)` transvection pilot, candidate F1 (iid prefix with padded
  completion) always contains a cyclic adjacent duplicate and is
  distinguished efficiently.  Candidate K1 (generated library with an iid
  seed bank) is distinguished after two calls.
- The pilot's F2 kernel has worst-case spectral gap below `2^(3-d/2)` along
  `m=4d`, so it has no inverse-polynomial gap in `d` and `m`.
- From the computational-moves audit: a universal quiet-planting budget
  `t <= M-n`; reading unique decoding as a unique literal word; applying the
  abelian iid-library results to sympLPN verbatim; transferring the `GL`
  rank-length identity to `Sp`.

Proved, with limited reach:

- The general bridge lemmas of
  `experiments/20261113-computational-moves/proofs/c-dense.md`, read with the
  clarifications in `reviews/20261114-audit/` of that directory.  Once the
  base walk is mixed at the block length, a uniform identity word is close to
  an iid prefix followed by a uniform completion.  Statistically dense
  identity words over a polynomial-size library generating `S_N` or `A_N`
  need length `Omega(N)`.  The computational versions are equivalences
  between games and do not ground security.
- The F2 kernel (lazy nonlocal exact pair refresh over all transvections of
  `GL_d(F_2)`) is reversible for the uniform law.  For `d=2` its gap is
  exactly `1/m`.
- A balanced generated-library control in the same pilot samples exactly, but
  only for words of length three.

Conditional:

- In the abelian model `(F_2)^n` with a random public library, an
  identity-word sampler yields a light-codeword finder with a quantified
  success bound.  If light-codeword search is hard in a suitable window,
  which is unproved, a decoding assumption on a public library obstructs a
  sampler over that library instead of enabling one.

Source reading:

- sympLPN (`Literature/2603.19110v1.pdf`) is an additive assumption on an
  abelian group with a specific isotropic ensemble and noise.  It supplies no
  nonabelian word-sampler reduction and no reusable trapdoor.

Unresolved:

- Whether any library admits a construction meeting the target contract.  No
  hardness assumption is endorsed and no secure construction exists.
- For F2: convergence from its actual start, irreducibility for `d >= 3`, and
  every security claim.  These belong to the `GL` pilot and are not default
  work under this goal.

The pilot results are on the unmerged branches
`campaign/computational-candidates-20261114` at `3dab9e5` and
`campaign/f2-convergence-20261114` at `0165161`.  The pilot group fixes the
zero vector and is not `S_N` or `A_N`.

## Obligations

A run under this goal discharges one or more of the following, in order, for
one concrete generator family.  Kassabov's family is the first candidate.

- **H1, model.**  Specify the generators, inverses, symbol multiplicities,
  composition convention, admissible lengths, exact comparison law, and the
  library contract F or K.
- **H2, succinct evaluation.**  Check uniform evaluation and inversion on
  `log N`-bit point labels and the reversible-circuit cost of each gate.
  Declare what the adversary sees.
- **H3, construction and attacks.**  Give an actual identity-word
  construction.  Test it against the matched ideal bridge law: short
  relations, cancellation and padding syntax, public quotients and
  invariants, meet-in-the-middle recovery, and repeated samples under the
  same public parameters.  The hardness standard in `AGENTS.md` also applies.
- **H4, residual assumption.**  Name the search or distinguishing problem
  that remains after these attacks, with its distribution.  Seek a reduction
  from a known assumption, or an independently formulated assumption.

## Open User Decisions

Ask the user.  Do not settle these by default.

1. **Library contract.**  Whether F or K is the primary target.  The audit
   coordinator of 2026-11-14 recommended F as primary and K as a separately
   labeled alternative; see
   `experiments/20261113-computational-moves/reviews/20261114-audit/target-options-v1.md`.
   The user has not decided.  Until then, treat the two contracts separately
   and do not count a K result as solving F.
2. **Group coverage.**  Whether a library generating a proper subgroup of
   `S_N` counts toward this goal, for example `GL_d(F_2)` or a symplectic
   group acting on `N=2^d` points, or only libraries generating `S_N` or
   `A_N`.

## Acceptance Criteria

A run under this goal succeeds only if it produces at least one of:

- a fully specified model (H1, H2) for one generator family, with every
  literature input identified by source and exact result and its hypotheses
  checked
- an executable identity-word candidate with exact small-case diagnostics, an
  account of the attacks it survived, and a named residual problem (H3, H4)
- a checked obstruction that rejects a construction, a generator realization
  or a parameter regime
- a reduction, or a strictly narrower and falsifiable missing lemma together
  with a proved step toward it

A survey, an appeal to expansion, a bare pseudo-mixing assumption, a
restatement of sampler security as an assumption, or a failed attack offered
as evidence of hardness does not count.

Every proof claim must state assumptions and exceptional cases.  Every
computational claim must identify code and raw output.  Every literature claim
must identify a source and exact result.  Each claim is labeled as one of:

```text
proved | conditional | empirical | conjectured | refuted | unresolved
```

## Run Protocol

No run is authorized by this file.  Each run needs explicit user authorization
and its own brief under `notes/`, naming the obligations it targets, the
agents, the time budget and the directories it may write.  Experiment layout,
worker ownership and the coordinator's claim ledger follow `AGENTS.md`.

Stop a worker early when:

- a decisive counterexample invalidates its assigned route
- it has a complete theorem, obstruction, or strict reduction to report
- its next step requires a new external assumption or unavailable dependency
- its work has drifted into unrelated review or infrastructure

Expiration of a time budget leaves unresolved claims unresolved.

## Reserve Goal: Local Heat-Bath Mixing

This was the project's main target until 2026-11-14.  It is open and is not
the default allocation.  Do not resume the paused run
`experiments/20260811-polynomial-mixing-resolution/` without authorization.

```text
Does the lazy exact same-product {3,4,5} block heat-bath chain on
Omega(N,m) have mixing time polynomial in N and m?
```

### Target and Kernel

Let `T_N` be the set of transpositions in `S_N`.  The target is uniform on

```text
Omega(N,m) = { (t_1,...,t_m) in T_N^m : t_1 ... t_m = id }.
```

The primary regime is `N >= 3` and even `m >= 4`.  Odd `m` gives an empty
state space; `m=0`, `m=2`, and `N=2` are exceptional cases to state
separately.

Use one precise kernel in all proof and experiment reports.  Let

```text
R_m = {r in {3,4,5} : r <= m}.
```

For `r in R_m` and `1 <= i <= m-r+1`, let `H_{i,r}` replace positions
`i,...,i+r-1` by a uniformly random length-`r` transposition word having the
same ordered product as the old block.  Define

```text
K = (1/2) I
    + (1 / (2 |R_m|)) sum_{r in R_m}
        (1 / (m-r+1)) sum_{i=1}^{m-r+1} H_{i,r}.
```

The old block belongs to its conditional fiber, so every `H_{i,r}` is
well-defined.  Implementations must document whether permutations act on the
left or right and test that convention.

The uniform law `pi` on `Omega(N,m)` is reversible and stationary for
`K`.  Irreducibility, uniqueness, and convergence are separate issues.  Use
worst-case total-variation mixing:

```text
tau_mix(epsilon) =
    min{t : max_x ||K^t(x,.) - pi||_TV <= epsilon}.
```

The desired result is an explicit polynomial `p` such that, for all
nonexceptional `N,m`,

```text
gap(K) >= 1 / p(N,m),
```

or an equivalent polynomial bound on `tau_mix(epsilon)`.  State all
dependence on `N`, `m`, and `epsilon`.  Polynomial time in `N` is
exponential in the wire count `n=log_2 N` when the domain is
`{0,1}^n`.

### Evidence Baseline

Proved, at internal-audit scope:

- exact block heat-bath stationarity and reversibility
- direct exact conditional samplers for block lengths `4` and `5`
- pure Hurwitz confinement to weighted support-component orbits
- the feasible connected identity-component criterion:
  `k` even and `k >= 2(v-1)`
- macro-fiber factorization by labeled weighted support-component data
- irreducibility of `K` for `N >= 3` and even `m >= 4` [HB-IRRED].  The proof
  uses Ben-Itzhak--Teicher, arXiv:math/0110110v1, Theorem 3.4.  A nonauthor
  audit checked its hypotheses and the translation between its Hurwitz
  generator and the project's.  `m=2` has no allowed window and does not
  inherit irreducibility.

Conditional:

- `gap(K) >= gap(projection) * min gap(restriction) / 3` for the exact
  stationary-flow projection and its rejected-exit restrictions [HB-DECOMP].
  Both constituent gaps are unproved.
- base-scale and complete-pair reductions [HB-BASE].  They reduce the
  polynomial gap to a base gap that is still open.

Unresolved:

- No inverse-polynomial gap and no superpolynomial obstruction is established
  for the full chain [G-HEATBATH].
- An author counterexample to one cross-cell transport argument has not been
  audited [HB-M340].

Empirical only:

- finite checks in small `S_N,m` found no obvious support-size or
  weighted-component bottleneck
- representative same-product length-six fibers were connected under the
  tested local pair/block moves

These finite observations do not establish conductance bounds or polynomial
mixing.

### Remaining Obligations

Before any new run, reconcile the unaudited M340 obstruction and select one
quantitative obligation, as the map target T-HEATBATH requires.  Preserve the
kernel and normalization above.

- **Route A, projection and decomposition.**  Prove an inverse-polynomial gap
  for the projection and for every restriction in HB-DECOMP.  The mean-lift
  comparison of the 2026-08-11 specification is no longer a separate
  obligation.
- **Route B, large-block comparison.**  For a mesoscopic exact same-product
  block chain `K_L`, prove an inverse-polynomial gap for a useful `L=L(N,m)`,
  connectivity and polynomial-length randomized simulations of its
  transitions by local `{3,4,5}` updates, and polynomial comparison
  congestion.  Routing all flow through one canonical doubled-tree normal
  form is not an acceptable mixing proof.
- **Adversarial route.**  Search for a statistic or family of cuts with
  superpolynomially small conductance.  Prioritize sparse and near-minimal
  regimes, full-support fibers, component merge/split transitions, and any
  quantity that local windows change only rarely.  A proposed bottleneck must
  include its stationary mass and boundary-flow estimates, not just
  slow-looking traces.

Sampling `Omega(N,m)` by another algorithm supplies no gap bound for `K`.

## Reserve Goal: Statistical Sampling in the Transposition Model

Sample `Omega(N,m)` nearly uniformly, by any algorithm, in time polynomial in
`N` and `m`.  Samplers exist for short, sparse and dense lengths, and for
connected words at a cost exponential in the genus.  No all-length sampler is
established [G-ALL].  The ranked next steps are the map targets
T-SPARSE-EXACT-AUDIT, T-MASS, T-AUDIT, T-CONNECTED and T-FIXED-LENGTH in
[TARGETS.md](notes/project-map/TARGETS.md).  The successor campaign
`identity-bridge-next-20261106` is paused, and resuming it requires explicit
authorization.
