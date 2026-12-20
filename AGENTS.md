# Agent Operating Guide

Current research navigation: read [PROJECT_MAP.md](PROJECT_MAP.md) before
selecting a research target. Its evidence-linked catalogue holds the exact
statements and scoped verdicts; the status summary below is a dated snapshot
and does not replace them. Follow
[the map update protocol](notes/project-map/UPDATE_PROTOCOL.md) when integrating
new results; a map entry is not independent proof certification.

Before selecting premises or preparing a run, apply the
[project assumption policy](GOAL_SPEC.md#assumption-policy-2026-12-19).
Include its exclusions in worker instructions and check indirect dependencies
before accepting a result. This policy supersedes older run instructions.

This repository studies sampling and hardness questions for reversible
circuits that compute the identity.  A circuit is an ordered word of gates,
and it computes the identity exactly when the product of its gates is the
identity.  For a gate library `S`, write

```text
Omega_S(m;g) = { (s_1,...,s_m) in S^m : s_1 ... s_m = g },
U_S(m;g)     = the uniform law on Omega_S(m;g).
```

The core historical model takes `S` to be all transpositions of `S_N`:

```text
Omega(N,m) = { (t_1,...,t_m) : each t_i is a transposition in S_N,
               t_1 ... t_m = id }.
```

The project has three separate questions.  Do not transfer a result from one
to another.

1. **Hardness-grounded identity words (current priority).**  Find a gate
   library with succinct gates and an efficient sampler of identity words of
   length polynomial in `log N` whose output is computationally
   indistinguishable from `U_S(m;id)` under a named assumption.  The user set
   this priority on 2026-11-14 and suspects that transpositions are poorly
   suited to it.  Kassabov's bounded-size expander generators for `S_N` and
   `A_N` are the first candidate.  `GOAL_SPEC.md` states the goal.
2. **Statistical sampling in the transposition model.**  Sample `Omega(N,m)`
   nearly uniformly, by any algorithm, in time polynomial in `N` and `m`.
   Samplers exist for short, sparse and dense lengths.  No all-length sampler
   is known.
3. **Local heat-bath mixing.**  Decide whether the lazy exact same-product
   block heat-bath chain with block sizes `{3,4,5}` mixes on `Omega(N,m)` in
   time polynomial in `N` and `m`.  The uniform law is reversible and
   stationary for this chain, and the chain is irreducible for `N >= 3` and
   even `m >= 4`.  Polynomial mixing is open.

Questions 2 and 3 are reserve targets.  The change of priority does not change
their mathematical status.

## Source of Truth

Before substantial work, read:

1. `PROJECT_MAP.md`
2. `HANDOFF.md`, starting with its dated current-priority section
3. `GOAL_SPEC.md`
4. `notes/alternative-generator-hardness-20261114.md` before work on the
   current priority
5. `.codex/skills/reversible-circuit-sampler/SKILL.md`
6. `.codex/skills/reversible-circuit-sampler/references/sampling-problem.md`
7. `references/experiments.md` before computational work, or
   `references/self-improvement.md` before changing the skill
8. only the manuscript sections relevant to the assigned task under
   `papers/transposition_identity_samplers/sections/`

Repository files are the durable project state.  Do not rely on an old
`/tmp/reversible_runs` directory unless the current run manifest names it.
When documents disagree, report the disagreement instead of silently choosing
the more convenient claim.

Campaign runs write to `campaign/*` branches checked out under
`.campaigns/*/worktree`.  Their results are not in this checkout or in the
project map until they are merged and integrated; cite the branch and commit
when using them.  The older sections of `HANDOFF.md`, the manuscript and the
project skill predate many later results.  The map's
[coverage page](notes/project-map/COVERAGE.md) lists the known disagreements.

## Current Research State

Snapshot of 2026-11-20.  The project map was consolidated on 2026-11-10 and
does not yet include the computational work of 2026-11-13 and 2026-11-14.
Nearly every result below was produced and reviewed by agents of the same
model.  Here `proved` means proved and accepted at that internal scope, not
externally certified.  The linked records hold the exact statements,
parameters and verdicts.  Bracketed names are map record IDs.

### Transposition model: statistical sampling

Proved:

- Exact same-product heat-bath updates are reversible for the uniform
  fixed-length bridge law.
- Pure Hurwitz walks are within-orbit samplers and are not global samplers for
  `Omega(N,m)` [O-HURWITZ].
- Direct exact conditional samplers for block sizes `r=4` and `r=5` passed
  the recorded small-case checks.
- A connected component on `v >= 2` vertices supports an identity word of
  length `k` exactly when `k` is even and `k >= 2(v-1)`.
- The state space conditional on labeled weighted support-component data
  factors into a color interleaving and connected identity-factorization
  problems.
- Global samplers cover three length regimes: exact for short words,
  `m <= A (log N)^2` [S-SHORT]; negligible error for sparse words,
  `m <= N^(2/3) ln N / 4` and `N` large [S-SPARSE]; near-uniform for dense
  words, `m` of order `N^2 log N` or more [S-DENSE].
- An exact sampler for connected identity words works at every genus `g`, at
  a cost exponential in `g` [S-GENUS-FPT].
- Low-genus and small-support policies lose almost all target mass on an
  explicit `m = N^(3/4)` subsequence [O-H0, O-GROW].

Unresolved:

- No sampler covers every length, and no hardness theorem explains the
  uncovered intermediate range [G-ALL].
- An exact sparse global candidate has unfinished review [P-SPARSE-EXACT].  Do
  not cite it as accepted.

### Local heat-bath chain

- `proved`: the chain is irreducible for `N >= 3` and even `m >= 4`
  [HB-IRRED].  The proof uses Ben-Itzhak--Teicher, arXiv:math/0110110v1,
  Theorem 3.4.  A nonauthor internal audit checked its hypotheses and the
  translation of conventions.  `m=2` has no allowed window and is excluded.
  The manuscript still states irreducibility as conditional.
- `conditional`: `gap(K) >= gap(projection) * min gap(restriction) / 3`
  [HB-DECOMP].  Neither constituent gap is proved.  A separate mean-lift
  lemma is no longer required.
- `unresolved`: no inverse-polynomial spectral-gap or mixing-time bound, and
  no superpolynomial obstruction, is proved for the full chain [G-HEATBATH].
  The long run on this question is paused.

Finite spectral gaps and conductance values are empirical or exact finite-state
facts, not asymptotic evidence strong enough to establish polynomial mixing.

### Computational and hardness direction

- `refuted`: sparse replacement noise does not hide the two tested relator
  and path-star constructions [ALT-NOISE-ATTACK].
- `refuted`: negligible security for planted identity subsequences of
  polylogarithmic or `N`-gate size in an `N^2`-gate transposition host; they
  leak with inverse-polynomial advantage.  An `N`-gate host with a
  polylogarithmic plant is `unresolved`.  These are author arguments with
  exact checks and no independent review
  (`experiments/20261110-planted-scaling/`).
- Computational-moves audit of 2026-11-14
  (`experiments/20261113-computational-moves/`, branch
  `research/computational-moves-20261113`):
  - `proved`: the general bridge lemmas.  One consequence is a counting
    bound: statistically dense identity words over a polynomial-size library
    generating `S_N` or `A_N` need length `Omega(N)`.  Density is a hypothesis
    of that proof route, not a requirement on computational targets.
  - `refuted`: a universal quiet-planting budget `t <= M-n`; reading unique
    decoding as a unique literal word; applying the abelian iid-library
    results to sympLPN verbatim; transferring the `GL` rank-length identity
    to `Sp`.
  - sympLPN (`Literature/2603.19110v1.pdf`) is an additive assumption on an
    abelian group.  It supplies no nonabelian word-sampler reduction and no
    reusable trapdoor.
- `GL_d(F_2)` transvection pilot of 2026-11-14 (unmerged branches
  `campaign/computational-candidates-20261114` at `3dab9e5` and
  `campaign/f2-convergence-20261114` at `0165161`):
  - `refuted`: candidate F1 (iid prefix with padded completion) always
    contains a cyclic adjacent duplicate and is distinguished efficiently.
    Candidate K1 (generated library with an iid seed bank) is distinguished
    after two calls.
  - `proved`: the F2 kernel (lazy nonlocal exact pair refresh) is reversible
    for the uniform law.  Its worst-case spectral gap is below `2^(3-d/2)`
    along `m=4d`, so it has no inverse-polynomial gap in `d` and `m`.  For
    `d=2` the gap is exactly `1/m`.
  - `unresolved`: convergence of F2 from its actual start, irreducibility for
    `d >= 3`, and every security claim.
- No hardness assumption is endorsed and no secure construction exists.
  Kassabov's generators have not been investigated beyond the brief.

Keep the parameterization explicit.  A bound polynomial in `N` and `m` for
`S_N` is not automatically efficient in the number `n=log_2 N` of wires
when the permutation domain is `{0,1}^n`.  The current priority measures cost
in the security parameter `lambda = ceil(log_2 N)` and the output length,
unless another convention is declared.

## Research Rules

- Declare the target distribution before proving or coding: global fixed-length
  uniform, Hurwitz-orbit uniform, a conditional fiber law, a sampler-defined
  stationary law, or an expected-length Gibbs law.
- Declare the gate library, its symbol weights and the group it generates.
  Do not transfer a result between libraries, or between a fixed public
  library and a setup-generated one.
- Keep three questions apart: mixing of the unconditioned endpoint walk,
  sampling words conditioned to return to the identity, and computational
  hiding of a structured sampler's word law.  Expansion of the Cayley graph
  answers neither of the last two.
- State the permutation-composition convention and the exact Markov kernel,
  including laziness, block-length probabilities, boundary handling, and the
  parameter regime.
- Label every material claim as `proved`, `conditional`, `empirical`,
  `conjectured`, `refuted`, or `unresolved`.
- Put every unproved hypothesis next to the result that depends on it.
- Do not claim global uniformity for a pure Hurwitz walk.
- Do not infer polynomial mixing from finite spectra, apparent convergence, or
  failure to find a bottleneck.
- When claiming a polynomial bound, name the variables and input model.
- Do not route all comparison paths through one canonical normal form unless a
  polynomial congestion bound is proved.  Existing work shows why this can
  incur exponentially large congestion.
- Treat a literature theorem as a dependency until its hypotheses,
  multiplication convention, and conclusion have been checked.  Record the
  exact source and theorem number.
- Prefer Python for exact small cases and diagnostics.  Use Magma only for
  group-theoretic spot checks that are awkward in Python.
- Use SAT or ILP only for a named finite encoding, such as bounded obstruction
  search or counterexample search.
- Do not spend a run on broad literature review or infrastructure unless it
  discharges a named obligation in `GOAL_SPEC.md`.

## Experiment Standard

Put each nontrivial experiment in:

```text
experiments/YYYYMMDD-short-slug/
```

Every experiment directory contains:

- `plan.md`: objective, target, tested claim, parameters, and expected failure
  modes
- the scripts or notebooks required to reproduce it
- machine-readable raw output such as `results.jsonl` or `results.csv`
- `report.md`: interpretation and a `reject`, `keep`, `promote`, or
  `inconclusive` verdict

Record the repository commit, exact command, parameter values, random seeds,
Python version, and nonstandard dependency versions.  A fixed seed is required,
but a stochastic conclusion should not depend on only one seed.

For sampler work, the report includes:

```text
candidate | claimed target | identity ok | crosses Hurwitz components |
exact diagnostics | verdict
```

Validate changed sampler logic on at least `S_3,m=4` and `S_4,m=4`; include
`S_4,m=6` when feasible.  Check word evaluation, prefix cycle types,
per-position edge frequencies, edge multiplicities, adjacent repeats, support
components, weighted-component invariants, and window product types as
appropriate.  For another gate library, validate against an exact bridge
reference on the smallest groups of that family and state the cost of the
reference.

## Proof Standard

A proof-oriented deliverable contains:

- a precise statement with all parameters, exceptional cases, and conventions
- a proof, or a clearly labeled obstruction
- a dependency list distinguishing proved inputs from conjectures
- the first unproved step, stated as a standalone lemma when possible
- a falsification attempt on boundary and minimal cases
- a manuscript-ready paragraph only when the claim is stable

Always check `m` odd, `m=0`, `m=2`, `N=2`, and near-minimal connected
factorizations when relevant.  These boundary cases belong to the
transposition model.  For another library, determine the feasible lengths
first: odd identity words can exist, for example for `GL_d(F_2)`
transvections with `d >= 3`.  Distinguish qualitative irreducibility from a
quantitative gap bound.  Symbolic checks and finite enumeration can refute a
universal statement but cannot prove it without a separate completeness
argument.

Preferred proof routes for the heat-bath mixing question are:

- Projection/decomposition: an inverse-polynomial gap for the exact
  stationary-flow projection and for every rejected-exit restriction,
  combined by the decomposition bound [HB-DECOMP].  No separate mean-lift
  comparison is needed.
- Large-block comparison: an inverse-polynomial gap for a useful ideal block
  chain, followed by randomized local simulation with polynomial congestion.
- Expander bridge benchmark: a separately declared generator model in which
  endpoint-conditioned bridge dynamics, rather than all-transposition support
  geometry, is the central issue.

## Hardness Standard

Hardness work must specify the group, representation, public structure, noise
model, parameter regime, and adversarial interface.  At minimum test sign,
cycle type, fixed points, support, low-dimensional characters,
meet-in-the-middle recovery, and syntax leakage.

For an identity-word target, also:

- Give an explicit identity-word construction before proposing its hardness
  assumption.  "The sampler looks uniform" is not a grounding.  Name the
  residual search or distinguishing problem and its distribution.
- State the comparison law, by default `U_S(m;id)` for the declared library
  and length, and state whether the library is fixed and public or generated
  by a setup algorithm.
- Include repeated samples under the same public parameters in the security
  game.
- Check short relations, cancellation and padding syntax, and public
  quotients and invariants against the matched ideal bridge law.
- Say whether a negative result rejects one construction, one generator
  realization, or a parameter regime.  Neither a failed attack nor expansion
  establishes hardness.

The historical baseline candidate is a noisy permutation-code problem:

```text
Given public A_{i,b}, secret x in {0,1}^k, and noise E near id,
distinguish Z = A_{1,x_1} ... A_{k,x_k} E from uniform in G.
```

This assumption alone does not produce pseudorandom identity words.  The
identity-circuit construction likely needs a second, explicit
equivalent-circuit or relator-mixing assumption.

## Multi-Agent Coordination

Each worker owns one role and one role directory.  Workers do not edit
`HANDOFF.md`, the manuscript, `AGENTS.md`, `GOAL_SPEC.md`, the project
skill, or another worker's directory.  Only the coordinator synthesizes
durable project changes.

Use two phases:

1. Independent work: each worker writes a halfway checkpoint and a final
   report in its role directory.
2. Audit and synthesis: after reports are final, the coordinator inspects the
   artifacts, resolves contradictory claims, reruns the smallest decisive
   checks, and writes a claim ledger.

The claim ledger has:

```text
claim | status | assumptions | evidence/artifact | independent check | action
```

The coordinator must retain negative and minority findings, not only results
supporting the preferred conjecture.  A worker's `promote` verdict is not
accepted automatically.

Unattended workers do not install system packages, change machine
configuration, commit, push, or request interactive permission.  They record a
missing dependency as a blocker and continue with work supported by the
existing environment.

## Repository Hygiene

- Keep large generated output outside Git unless it is compact and necessary
  for reproducibility.
- Update `HANDOFF.md` only for durable project-level conclusions.
- Update the manuscript only for results stable enough for human review.
- Update the project skill only for reusable workflow knowledge, then validate
  it as required by the self-improvement reference.
- Preserve unrelated user changes.
- Before finishing, run `git status --short` and report every changed file.
