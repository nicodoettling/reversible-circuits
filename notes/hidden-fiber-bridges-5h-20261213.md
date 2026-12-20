# Beyond space savings: pseudorandom bridges without a known statistical sampler

One fresh, bounded five-hour research attempt. ID hidden-fiber-bridges-20261213.
FOUR total gpt-6.3-astra contexts at ultra, default service tier: coordinator
plus three native workers. No grandchildren, other sessions or old goals.
No token budget. This is a research assignment, not a persistent retry loop.

## Question and bar for success

Find a fixed public nonabelian gate library and growing polynomial length
regime with an efficient computationally pseudorandom sampler of EXACT
identity bridges for which no efficient STATISTICAL sampler is currently
known. The hard part is the last clause. This supersedes historical topic
priorities for this run, not the proof and evidence rules.

1. For a uniform family indexed by k, give actual domain size N, wire count
   n=ceil(log2 N) polynomially related to k in both directions, L(k) growing
   and polynomial in n (quadratic is welcome, not required), explicit
   feasibility, encoding, bit costs, gate inverses and generated action.
   Distinct equiprobable succinct symbols from a polynomial-size library
   fixed before sampling. No secrets, setup randomness, advice, aliases,
   free macros or dummy wires. Prefer natural actions. Proper nonabelian
   subgroups count; do not imply a theorem for S_N or A_N.
2. Products act rightmost first. U is uniform on ALL ordered length-L
   literal words evaluating to identity on the entire domain, with no
   promised syntax, cut, witness, intermediate endpoint or clean ancilla.
   Give a strict uniform polynomial bit-time algorithm with valid length
   and identity on EVERY tape including any fallback. Show a nonnegligible
   one-word TV gap from U (aim 1-negl); prove computational indistinguishability
   from iid U for every polynomial number of fresh calls under the same
   public parameters, against uniform classical PPT seeing all symbols.
   Give concrete games, losses and a reduction to an independently motivated
   named assumption. Prefer standard assumptions, including LWE where apt.
   State any nonuniform strengthening. Renaming bridge security is not a
   reduction. Split exact versus approximate and statistical versus
   computational claims.
3. Look for ANY uniform classical polynomial-time statistical sampler
   for this SAME U with negligible TV in k. Count polynomial preprocessing,
   memory, random access, replay, reordering and arbitrary polynomial
   exponents; no streaming, cell, entropy or online restrictions. Include
   expected-polynomial algorithms and negligible invalid mass in the search;
   state exact conventions separately. Track tunable error and its bit cost.
   Inverse-polynomial TV alone need not suffice. An efficient statistical
   competitor disqualifies this family at these parameters, even if slower,
   even if discovered here. Save the algorithm and pivot.
4. "No known" is a dated, scoped search finding, never a proof of hardness.
   Require a repository and primary-source search log (queries, date, sources,
   exact theorem numbers, hypotheses and applicability), an independent
   constructive attempt to sample U, and a precise explanation of what
   defeats each plausible algorithm. If access or review is incomplete,
   qualify the finding. Seek a separate conditional sampling lower bound
   or reduction from a natural distributional task as a stronger result.
   Hard counting or recognition alone does not establish sampling hardness.

## Starting evidence and mandatory controls

Read AGENTS.md, PROJECT_MAP.md, HANDOFF.md priority, GOAL_SPEC.md,
notes/alternative-generator-hardness-20261114.md and the sampler skill
with sampling-problem and experiments. Follow mathematical-proof-audit
with audit-protocol and probability-regressions. The map predates these
leads. Read unmerged results via git show at the following local pins;
record source commits and paths. No prior checkouts or old run control data.

- campaign/quadratic-lwe-bridges-20261213 at 8aa18d0878d8b056ecb28743523cc386b17210af,
  experiments/20261213-quadratic-lwe-bridges/report.md, coordinator/C1-core-v1.md,
  coordinator/C1R-proof-v1.md and w2/proof-f2q-01.md. Reconstruct how both
  C1 and signed rotations admit polynomial statistical alternatives.
  These are negative controls for this NEW question, not failed space results.
- campaign/orbit-lwe-bridges-20261212 at dea2475d0444c358a4ef885e0f567034ed8a4198,
  experiments/20261212-orbit-lwe-bridges/report.md and coordinator/C1-proof-v1.md:
  one-turn clock. Do not extrapolate its literal order to many turns.
- campaign/triangular-cnot-bridges-20261201 at f64738793923698b05f25895a724bb24fe581f79,
  experiments/20261201-triangular-cnot-bridges/report.md and r2-triangular/extension-proof-v1.md:
  prescribed counting versus global sampling. For marginal/whole-word and
  syntax failures consult campaign/k144-hardness-linear-20261129 at 9fe399a
  and campaign/k144-excursion-audit-20261129 at de3cfb4, respective
  experiments/20261129-k144-*/report.md. Treat all as internal leads.

Immediate elimination rule: if a reduction feeds an efficiently samplable
null challenge through a positive efficient map that outputs U up to
negligible TV, that map IS a statistical sampler. Check all auxiliary
inputs, conditioning probabilities, success bias, restarts and calls.
Conversely a signed distribution identity is not a sampling algorithm.
Do not hybridize through unavailable ideal fillers without a proof.

## Team and live hypotheses

Start three fresh workers promptly, no forked turns, explicitly
gpt-6.3-astra / ultra with default tier. Give each the time, job and
ownership rules. Record actual capacity and starts. No substitutions.
Assign nonauthors to review frozen claims later. These leads are questions,
not premises or requirements to force a particular construction.

- Coordinator: build the word compiler and integrate. Can a uniform x
  satisfying a public universal predicate (coNP) be represented as the
  decoding of U, with equal or controlled literal multiplicities and
  efficient random encoding given valid x? Try the C1 affine clock at
  exactly one turn, consistency tags for repeated bit choices, and an
  additional permutation action testing every putative violation witness.
  Prove both directions on ALL points, including dirty scratch, invalid
  encodings and every rotation; count accidental accepts. Check generator
  distinctness, reversible implementation and noncommutation. Prove that
  a statistical word sampler would statistically sample the base law.
  Give W1 an interface early. A generic compiler alone is not the target.
- W1: try a dense but hard-to-generate base law. For an explicit injective
  one-bit-stretch PRG G let C be the complement of its image. Test
  U_all = (G(U_seed) + U_C)/2. Can one add a negligible-density, efficiently
  samplable pseudorandom set R so D = C union R has coNP membership, every
  real draw lies in D, and U_D is negligibly close to U_C? Try a sparse
  graph of iterated hardcore bits with a permutation endpoint, where
  nonmembership has an inverse witness. Check entropy, injectivity, the
  exact witness relation, explicit public parameters and TV. Prove the
  many-call step: naive signed tensor expansion can cost exponentially;
  scrutinize fixing other coordinates as advice under explicit circuit
  security versus a uniform reduction. The make-or-break task is a
  CONCRETE G without an easy uniform complement generator. Standard
  permutation-plus-hardcore graphs let one flip the predicted bit.
  Demonstrate this control. Check alternative dense ranges, near-regularity,
  structured edits, and the difference between finding one missing point
  and sampling the complement. Do not assume complement hardness by fiat.
- W2: independent construction not relying on the range compiler. Try a
  natural noncommuting action with a hard conditional law, e.g. two
  descriptions of the same endpoint, a hidden collision fiber or a
  syndrome with nonconstant completion counts. Seek a pseudorandom way
  to sample valid pairs without a sampler for typical fibers. Derive
  size bias and complete word probabilities before choosing a reduction.
  Try to invalidate it via symmetry, random preimages, independent null
  simulation, algebraic parametrization and syntax tests. Switch families
  if this collapses. Own the comparison against earlier native libraries.
- W3: independent statistical algorithm hunter. Initially receive only
  fixed target specifications, not proposed proofs. Derive references
  blind and try to sample each target. Then inspect constructions and
  reductions for implicit samplers. Test direct rejection, constructive
  complements, uniform witnesses versus uniform outputs, hidden setup,
  self-reduction, approximate counts, endpoint DP, recurrences, conditional
  simulation, mixing, reweighting and orbit methods. Quantify costs in k,
  not just N. Check primary sources for the closest known algorithms and
  record what they actually solve. Give falsifiers to authors promptly.

If a route fails, change the underlying distribution, not just the gate
names. If explicit instantiation remains blocked, pursue a rigorous partial
separation in a forward-query random injection model: can an algorithm
with only polynomial queries sample nearly uniformly outside a half-dense
image (even allowing the exceptional R), while the real distribution is
pseudorandom? Check fixed versus averaged oracles, advice, query access
via gate evaluations, and all repeated samples. Label any oracle result
separately. Never count it as a fixed explicit public library.

## Work cycle and stopping standard

- By +25 minutes freeze target cards and first falsifiers. By +75 seek
  two explicit constructions, costs and smallest reference checks. Every
  25-35 minutes log the changed evidence and decide keep, repair or pivot.
  At halfway each worker writes a checkpoint. Preserve negative results.
- After independent work freeze exact versions for nonauthor review.
  Exchange candidate laws and code, reconstruct decisive arguments and
  rerun the smallest checks from committed bytes. Audit dependencies,
  support, conditioning, transcript hybrids, parameter security, runtime
  tails and error propagation. If deriving a hardness contradiction from
  statistical sampling, explain why the same argument does not also
  distinguish the real sampler; specify any access to code or coins.
  Reopen dependent claims after corrections. Correlated model reviews
  are not external certification.
- Include independently evaluated tiny literal words and exact counts or
  rational probabilities. Check infeasible and boundary lengths, rotations,
  parity, equality patterns, public quotients, fixed points, low-dimensional
  invariants, prefix/window distributions, seed collisions, repeated calls
  and fallback tapes. Distinguish surrogate instances from real parameters.
  Run CP-1 where applicable. Log costs, commands, seeds, versions and raw data.
- No early completion for a compiler, conditional sketch, oracle result,
  search failure, restricted resource bound or first referee pass. Early
  scientific completion requires an explicit family passing all four tests,
  implemented sampler and reference, checked whole-word proof and losses,
  nonauthor statistical challenge, literature record, exact-version review,
  replays and a tested assessment of the other route. Otherwise continue
  productive work until wrap-up, user stop or a real operational barrier.
  Do not idle or claim success just because time elapsed.

## Artifacts and isolation

Write ONLY research-campaigns/hidden-fiber-bridges-20261213/ (RECOVERY.md,
tasks, decisions, dependencies, reviews, job ledger and reconciliation)
and experiments/20261213-hidden-fiber-bridges/ (plan.md, report.md,
claim-ledger.md, statistical-search.md, coordinator, w1, w2, w3 directories,
code, proofs and compact raw data). Workers own separate role directories,
write halfway and final reports and never make Git changes. Only coordinator
integrates and may checkpoint explicitly reviewed paths under these two
isolated roots every 30 minutes and at coherent handoffs. No push, merge,
reset, branch switch, primary checkout edits, previous run, governance,
manuscript or skill changes.

Deliver a plain-language answer and table per route: N, n, L, alphabet,
real cost, TV, assumption, best statistical algorithm and cost, verdict,
first unproved lemma and next experiment. Record claim | status | assumptions |
evidence | independent check | action. Label proved, conditional, empirical,
conjectured, refuted or unresolved. Keep minority findings, references to
exact versions and a portable resume point. If no survivor, give the most
general verified obstruction and one falsifiable next target.

## Time and containment

Read current cap/run sidecars at entry and continuations. Relay absolute UTC
times to workers. One 18000-second allocation; stop new heavy work at +255
minutes, collect finals by +265, delivery from +270. Finish before graceful
shutdown. Never reset deadlines, detach jobs, start other services, use
remote compute, change model, restart, enable managers or quota recovery,
or continue after expiry. No MCP solvers, installs, config changes or
sandbox weakening. Use built-in search for targeted primary-source checks.

128 GiB aggregate, high 96 GiB, swap disabled. One coordinator-reserved math
job at a time; per-process RLIMIT_AS <=16 GiB, not a per-agent memory limit.
Follow the generated attempt prompt's actual bounded helper and sealed run.
First pass a tiny inert bounded check INSIDE the actual tool sandbox. All
math executions including inline checks, imports and replays use bounded.
Estimate states, bit sizes, peak memory and runtime before each. Unknown
cleanup is a blocker; retain failures and never infer success from partial
outputs. A clean process exit is not mathematical success.
