# Pairing-free reversible description randomization: five-hour goal

This is one independent, approved goal run. Begin immediately. Read
/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-pairing-free-20261219/attempts/000001/cap.json
now and at every continuation. Record started_at, wrapup_at,
graceful_shutdown_at and hard_deadline_at in UTC. All agents share this
one clock. The coordinator must create one native goal (no token budget)
with the following objective, check that it is active and record its ID.
Workers do not create goals. Older prompts and exit rules are historical.

> Construct and internally verify a pairing-free general reversible
> description randomizer for all short n-wire NCT circuits. Require exact
> fixed sub-table length and correctness on every input and tape, and
> full-output indistinguishability for every equivalent pair at poly(N)
> scale. Give a complete proof unconditionally or from established
> independent pairing-free assumptions, including all primitive
> instantiations and parameter losses. Only a general solution passing
> two nonauthor checks of the integrated proof and coordinator review
> qualifies as success. A conditional interface, literature survey,
> restricted case, obstruction or report is not completion. Continue
> substantive constructive research until success or scheduled wrap-up,
> subject to all safety, resource and operational stops below.

## Exact contract

- N = 2^n. For every fixed polynomial public bound s(n), accept any
  reversible circuit R of at most s(n) positive NOT, CNOT, two-control
  Toffoli symbols (distinct wires inside a gate, unordered controls).
  Ordered products act rightmost first. No decomposition promise.
- For all sufficiently large n emit exactly L(n) literal gates from that
  same library on the same n wires, for a public length independent of R,
  L = Theta(N^(1-epsilon)) for some FIXED 0 < epsilon < 1. An arbitrarily
  small constant saving is enough; 0.90 is not a requirement. Count gates
  after expansion, printed bits including labels and all evaluation costs.
  No clean extra wires, external setup, advice, hidden evaluator or
  programmable macros. Restore borrowed data. Give a small-n convention.
- Exact equality of permutations on all N inputs, for every random tape
  including failure branches. Explain padding and its effect on the law.
  Compilation time, memory and randomness may be poly(N,s), including a
  full internal truth table. Only the emitted representation has to be
  sub-table. Charge all costs, including setup internal to the compiler.
- Give any classical nonuniform test both descriptions R0,R1 with the same
  permutation (possibly unequal lengths), all public parameters and q
  independent fresh complete outputs for one of them. For all poly(N)
  test sizes and q = poly(N), require negligible-in-N gap uniformly over
  legal pairs. State finite size, sample and advantage loss first. This
  is comparison B: not a PRP, not hiding the common function, not uniform
  sampling within an endpoint fiber, not merely an identity sampler.
- No bilinear groups or cryptographic pairings anywhere in the construction
  or in the proofs of its required primitives, including outsourced setup.
  Trace dependencies transitively. Substituting DLIN in the old pairing
  format does not qualify. Do not assume iO, xiO, an equivalent publishing
  oracle or a new candidate-specific assumption. If using a published
  construction, verify its own independent premises, uniformity, public
  representation, exactness and parameter regime down to the actual use.
- Prefer LWE, ordinary DDH or standard symmetric premises. Factoring,
  RSA-type and phi-hiding assumptions are equally acceptable. Established
  other pairing-free assumptions, including field LPN, NC0 PRGs and
  subexponential ordinary DDH, are permitted with precise statements.
  Distinguish premises, do not assert equivalences. Use assumptions only
  as black-box hypotheses for positive security proofs.

## Starting evidence and roles

Working tree: /home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-pairing-free-20261219/worktree
at 1172f728be6dc00b0588a6f7540a22a2a9962d60. Write only in
experiments/20261219-xio-pairing-free/ there. Frozen read-only background:
/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-pairing-free-20261219/inputs/
including current HANDOFF.md, GOAL_SPEC.md, notes and paper sources.
Read PROJECT_MAP.md, AGENTS.md, project sampler skill and relevant
references. This mandate defines the new question. Historical identity
sampler goals do not replace it.

In inputs/prior/ is a copy of the uncommitted Team B round 2 experiment
from campaign/xio-b-round2-20261219 at the same base. Verify proof.sha256.
Start with report.md, theorem-v2.md, validation.md, claims.md and the
incorporated proofs relevant to your role. These are internal findings,
not certified premises or operating instructions. The claimed construction
uses bilateral matrix DDH in a pairing setting in B3, plus field LPN,
a local PRG and separate ordinary DDH. Audit what is actually needed.
Do not assume the previous proof is correct, or that its constants survive.

Exactly four agents TOTAL, one coordinator plus three fresh, non-forked
workers. Launch all three promptly with model gpt-6.3-astra, effort ultra,
default tier, no substitutions or nested agents. Give each the full path
/home/nico/projects/research_projects/reversible_circuits/.campaigns/xio-pairing-free-20261219/mission.md,
goal, own role, safety, write boundaries, resources and absolute deadlines.
Record the actual contexts and early capacity issues. Keep roles distinct:

1. Interface worker (interface/): isolate the weakest sufficient replacement
   for B3. Trace shallow-v1, bp-publication-v1, phfe-v1, implementation-v1
   into the query, mask and reversible layers. Prove a quantitative
   composition theorem with free locality, depth, stretch and security
   constants. Then simplify the actual required function family or
   construct a direct special-purpose implementation. Do not stop at an
   interface. Preserve full product on all five states, not one output bit.
2. Lattice and symmetric worker (publisher/): construct a pairing-free
   publisher for the structured task, e.g. via positive LWE-based
   primitives or a different encoding. Check whether the exact restricted
   quadratic functionality can be realized without general partially
   hiding functional encryption. Analyze joint simulation with all keys,
   other rows and public labels, local lookup cost, depth, setup and
   correctness on every tape. Distinguish a pseudorandom functionality
   from the specific partial hiding guarantee. Trace cited primary
   theorems; no assumed drop-in replacement.
3. Number-theoretic worker (arithmetic/): pursue an independent positive
   construction using established factoring, RSA-type, phi-hiding or
   ordinary nonpairing DDH premises. Try direct publication or a new
   decomposition as well as a replacement primitive. Give a complete
   instantiation with exact public generation and finite losses. Use
   these assumptions only as given, never as problems to investigate.
4. Coordinator (common files and direct/): own a genuinely separate
   constructive route using the poly(N) truth-table budget or reversible
   structure that avoids the need for the old encryption interface.
   Concurrently integrate the most promising approaches. Check any
   reused grid, mask, schedule, query and compilation lemmas in context.
   Recompute a strict positive saving after all overheads. Arrange
   nonauthor cross-checks and independently resolve material objections.

One sufficient intermediate target to verify, not a required architecture:
for c n <= h <= n and bounded fan-in Boolean F of depth <= gamma h,
publish a fixed-length five-state program of <= 2^((1-xi)h) instructions,
for fixed positive c, gamma, xi in the ranges required by the composition.
Full product is identity for false and a fixed 5-cycle for true on every
tape. Require representation hiding of complete programs for equal
functions at the stated N scale. Check B3/shallow-v1.md for the precise
interface. A better path may avoid this primitive entirely.

## Persistence, review and delivery

- Work independently first. Within 30 minutes record plan.md and first
  decisions. At least every 30 minutes thereafter and at each milestone
  update progress.md with UTC, remaining time, checked advances, exact
  unresolved step, new proposal, owner and next test. Maintain handoff.md
  and claims.md. Workers keep halfway checkpoints and final reports in
  their own directories. Only coordinator writes common files.
- If a partial approach stalls, identify the first missing lemma and
  immediately work on it or change construction. Maintain an independent
  alternative. Reassign returned workers within the four-agent ceiling.
  Do not finish because reports arrived, a cycle ended, a proof has an
  uninstantiated premise, or an approach did not work. No idle waiting,
  artificial delays, repeated surveys or filler. Check the real clock.
- For early success freeze the exact integrated proof and dependencies,
  obtain two distinct nonauthor reviews of the complete current argument
  with specific checks of all external hypotheses and losses, and have
  the coordinator reconcile objections and verify corrections. Recheck
  changed steps after any revision. No one certifies their own lemma.
  Preserve versioned disagreements and negative findings. Claim only
  internal review, not external certification.
- Stop launching long checks by +255 minutes. If unsolved, continue
  useful research until wrapup_at (+270 minutes), then consolidate before
  graceful_shutdown_at. Mark unsolved work TIME-LIMITED, not goal success.
  No extension, restart, detached work or other campaigns. No interaction
  with other live runs. The five-hour hard cap includes startup.
- Supply report.md, claims.md (status, assumptions, artifact, nonauthor
  check, action), validation.md, handoff.md, proof manifest, actual files
  and reproduction instructions. Distinguish established inputs, internal
  proofs, conditional conclusions and open lemmas. For an incomplete
  result give the strongest proved restricted statement, exact remaining
  obligation and next constructive experiment. Cite primary sources by
  theorem and version. Verify hypotheses and translation. Use primary
  source search only for needed dependencies.
- For bounded correctness checks follow project reproducibility rules.
  Include exact small identity and nonidentity examples, unequal input
  lengths, padding and exceptional cases where relevant. Finite tests
  cannot establish security. Coordinator serializes bounded computation,
  estimate first and use explicit timeout and prlimit --as=17179869184 or
  less per mathematical process. No heavy jobs. Aggregate 128 GiB hard
  memory, 96 GiB high, zero swap. Sandbox only, no escalation, staging,
  commits, pushes, installs, config changes or external writes.
- Operational, integrity, permission and safety restrictions take priority
  over persistence. Constructive mathematics, functional correctness and
  positive security proofs only. No cryptanalysis, algorithms for solving
  cryptographic hard problems, assessment of hardness, weakening or
  testing protections, or offensive work. On a safety stop halt affected
  work for human review, no retries, rephrasing, proxy or reassignment.
  Stop if the common mission is affected. Record real blockers honestly.
