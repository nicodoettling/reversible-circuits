# Quadratic-length pseudorandom identity bridges

Authorized 13 December 2026 UTC: ONE 5-hour goal run, FOUR total
gpt-6.3-astra contexts with ultra effort, default service tier. Coordinator
plus three concurrent native workers, no grandchildren. ID
quadratic-lwe-bridges-20261213. Fresh session. No old goals or runs resumed.

## Frozen objective GQ

Construct a polynomial-time sampler of exact identity bridges of length
Theta(n^2) over a fixed public nonabelian gate library, computationally
indistinguishable from the uniform bridge distribution under a specified
LWE assumption, while retaining a provable resource advantage over statistical
sampling. Here n = ceil(log2 N) for the actual permutation domain of size N,
NOT the matrix row count called n in the Dec 12 work. Prioritize extending
the SAME C1 generators to many turns. Independently try the signed-rotation
library F2. A different fixed public nonabelian library is permitted.
Proper subgroups are intended here, not a claim about full S_N or A_N.
This allocation supersedes historical topic priorities, not proof standards.

Coordinator: create exactly ONE native goal with the full GQ objective above
at entry, without token_budget. Do not invent a CLI goal flag. If the tool is
unavailable, record the limitation and keep the identical research mission.
No competing worker goals. Record actual goal outcome; do not lower the bar
after a failed approach or mark unresolved math done at timeout.

### Contract

- Let k index a uniform family with n and k polynomially related both ways.
  Specify exact N, encoding, inverse, invalid points, clean ancillas, bit costs
  and generated group. Prove a nonempty growing sequence with explicit feasible
  L(k)=Theta(n(k)^2); ideally all feasible lengths in a quadratic band or more.
  State separately if extending to every wire count. Count actual ordered
  library symbols, not implementation gates. No dummy wires to rescale n,
  hidden setup, gate aliases, idle padding or free macros. Prefer distinct,
  equiprobable symbols from a polynomial-size alphabet fixed before randomness.
- Products act rightmost first. U is uniform on ALL length-L literal words
  evaluating to identity, with only the declared alphabet and length public.
  No promised parse, rotation, placement, action or intermediate returns.
  Strict uniform polynomial bit time in k,n,L including storage construction
  and precision; correct length and identity on EVERY tape including fallback.
  Separate expected-time or statistical-only variants. For every polynomial Q
  compare Q complete fresh outputs at the same parameters to Q iid U draws
  against uniform classical PPT, with negligible advantage in k. Prove an
  observable nonnegligible one-word TV gap (aim 1-negl). Give full hybrids,
  attack surface, public projections and explicit losses. Distinguish exact
  finite-noise DLWE assumptions from Gaussian and worst-case statements.
- Require a proved asymptotic resource gap versus ALL statistically close
  competitors in an explicit matched model. Prefer ordinary one-pass streaming
  space or the previous C1 private-tape online cell model. Count any retained
  state, entropy, communicated information, addresses, read access and
  preprocessing honestly. Specify allowed precision, order, coin access,
  advice, storage, transcripts and output access. Include statistical and
  seed-replay controls. No unqualified total-runtime claim from a probe bound.
  Explain exactly how the witness, correlations or regeneration enable savings
  and whether a generic PRG suffices. Substituting coins into an unchanged
  sampler or timing two programs is not a lower bound.

## Read and build on existing evidence

Read PROJECT_MAP.md, HANDOFF.md priority, GOAL_SPEC.md, AGENTS.md,
notes/alternative-generator-hardness-20261114.md and the local sampler skill
with sampling-problem and experiments references. Map coverage predates this.
Use mathematical-proof-audit and both audit-protocol and probability-regressions.
For focused literature dependencies check primary versions, theorem numbers,
parameters and corrections using built-in search. No broad survey.

Essential previous work is UNMERGED. Read via git show at local commit
dea2475d0444c358a4ef885e0f567034ed8a4198 on campaign/orbit-lwe-bridges-20261212;
pin that commit and record used paths and hashes. Start at
experiments/20261212-orbit-lwe-bridges/report.md and claim-ledger.md and
research-campaigns/orbit-lwe-bridges-20261212/reconciliation.md. Within that
experiment inspect coordinator/C1-statement.md, C1-proof-v1.md,
C1-probe-proof-v1.md, C1-W-statement.md, C1-W-proof-v1.md, w1/freeze-f2-01.md,
w1/proof-f2-01.md and the corresponding code, reviews and counterexamples.
Treat these as internally reviewed leads; reconstruct dependencies. Do not
change old branches, run prior scripts in place, or import old control files.

## Parallel routes

Start three fresh workers promptly (fork_turns=none or equivalent, explicitly
gpt-6.3-astra / ultra, inherit default tier). Give each deadlines, scope,
bounded-job rules and role directory. Record configured capacity and actual
starts. Recycle slots for fresh reviewers without exceeding four contexts.
No model/tier fallback or evasion. Keep W3 initially blind.

1. W1, unchanged C1: derive the global law at many turns and implement the
   statistical reference. Write a=k^2, p=2ak+4a+1, q as in C1,
   N=p^p q^(ak+a+1), n=ceil(log2 N). Try L=p ceil(n^2/p).
   At L=rp, test the clock constraint on sums S_j of the r indices at
   positions congruent to j modulo p: S_j-S_(j-1)=r mod p. It need not
   enforce r copies of the old order. Count coefficient completions of each
   schedule; try sampling all but one row of indices freely, handling the last
   row exactly. Bound exceptional missing-label mass AFTER weighting by the
   number of valid coefficients. Work first on tiny r=2,3 then growing r.
   Preserve exact cost and failure laws. Deliver explicit interfaces to root.
2. W2, unchanged F2: independently pursue streaming for L=d ceil(n^2/d),
   d=k^4, n=d log2 q0 with the old sign action. Try hidden cumulative vectors
   at successive d-letter boundaries starting and ending at zero. Are their
   differences, corrected for prefix signs, a bijective code of all bridges
   with the right sign law? Try retaining just two compressed LWE vectors
   at a time; prove the actual peak space including generation and carries,
   whole-word indistinguishability, TV and the midpoint lower bound for
   arbitrary statistical competitors. Test polynomially many blocks and
   the source quantifiers. Explicitly delineate freely rewindable coins,
   generic PRG regeneration and any additive explanation.
3. W3, blind referee: initially give only gate definitions, target, resource
   interfaces and operational instructions, not proof ideas, status or
   author code. Build independent small exact references. Compare actual
   products with full endpoint counts and rank/midpoint weights. Accept
   statement-only challenges, record inputs, counterexamples and scope before
   seeing solutions. Then review code, falsify claims and replay key tests.

Coordinator: own C1 long-word LWE embedding and lower bound in parallel with
W1. For a schedule of tags, eliminate linear return constraints and isolate
the central sum as a bilinear form between shear and translation histories
plus central coefficients. Test whether many interleavings supply a large
unit minor over Z/q (not a field). Can enough free A coefficients encode the
public matrix while leaving independent uniform null coordinates? Match the
whole ideal and prove any schedule-dependent split, addresses, public data
and induced probe problem give an honest lower bound, including approximate
competitors. Check possible side channels. If needed, design a different
family or pursue the witness/no-witness split on the same noisy input.
All proposed routes are conjectural. Revise on evidence.

Compulsory negative control: concatenating r closed p-letter words forces
the first p letters to close. Recheck at 2p whether arbitrary A-coordinate
shifts in the first block and opposite shifts in the second give a q^(ak)
injection relative to locally closed pairs. Test alignment, conjugation,
repeated offsets and every quantitative extrapolation. Uniform individual
blocks or random rotations do not establish the full joint target.

## Iteration, evidence and stopping

Freeze versioned laws and first falsifiers in the first 25 min. Aim for two
explicit candidates, resource comparisons and small exact tests by +75 min.
Review the frontier every 25-35 min and record decisions. At halfway save
reports and pivot workers with completed tasks to cross-checks, repairs or
a genuinely different approach. Once one route works, prioritize unchanged
long C1 and stronger, less specialized resource models, not cosmetic variants.
After a failure retain the witness, isolate the narrowest obstruction and
change the failed premise. Preserve a clear distinction between solving GQ
and the stronger unchanged-C1 objective.

No early scientific stop for a working sketch, length-only result, resource
upper bound, short length, new setup model, statistical comparator, first
referee wave or failed method. Early completion requires the full GQ theorem
for at least one family, actual code, parameter and resource accounting,
whole-word proof, tests and replays, closed dependency graph up to the named
assumption, blind reconstruction and exact-version nonauthor audit. Before
delivery also resolve the unchanged-C1 investigation to a reviewed result
or a precise tested obstruction with a serious alternative attempt. Avoid
forced idling. Absent completion continue adaptive research until wrap-up,
user stop or a real operational/integrity barrier. Only user accepts results.

Test tiny admissible and impossible lengths, all relevant endpoints and cuts,
word multiplicities, rotations, parity, projections, window statistics,
coefficient correlations, labels and multiple samples. Use independent
literal products and exact rational tests; distinguish surrogate fixtures
from production parameters. Check cap/overflow/all-zero/maximal tapes.
Use CP-1 when required. Audit all conditioning, stopping, transcript and
support arguments. Reopen dependents on any correction. Keep full referee
reports, failures and minority findings, including exact-version bindings.
Correlated model reviews are not external certification. Reproduce key tests
from committed bytes. Record commands, versions, seeds and raw results.

Write ONLY research-campaigns/quadratic-lwe-bridges-20261213/ (RECOVERY.md,
tasks, claims, dependency graph, reviews, job ledger, decisions, reconciliation)
and experiments/20261213-quadratic-lwe-bridges/ (plan.md, report.md, claim-ledger.md,
coordinator, w1, w2, w3 subdirectories, code, proofs and compact raw data).
Workers own separate directories; only coordinator integrates. Deliver a
short plain-language verdict with a table of n, L, gate count, cost, TV,
assumption, checks and first remaining gap per route. Maintain claim | status |
assumptions | evidence | independent check | action. Label claims proved,
conditional, empirical, conjectured, refuted or unresolved. Keep a portable
resume point with session ID. Coordinator alone may commit reviewed explicit
paths in these two isolated roots every 30 minutes and at coherent handoffs.
No push, merge, reset, branch switch, primary checkout, shared governance,
manuscript, skill or prior-run changes. No worker Git writes.

## Time and containment

Read CURRENT cap/run sidecars at entry and continuations. Relay absolute UTC
times to workers. One 18000-second allocation; stop new heavy work at +255
minutes, collect finals by +265, delivery from +270. Finish before graceful
shutdown. Checkpoint partial findings from the start. Never reset deadlines,
detach jobs, start other services, use remote compute, change model, restart,
enable managers or quota recovery, or continue after expiry. No MCP solvers,
package installs, config changes or sandbox weakening.

128 GiB aggregate, high 96 GiB, swap disabled. One coordinator-reserved math
job at a time; per-process RLIMIT_AS <=16 GiB, not a per-agent memory limit.
Follow the generated attempt prompt's actual bounded helper and sealed run.
First pass a tiny inert bounded check INSIDE the actual tool sandbox. All
math executions including inline checks, imports and replays use bounded.
Estimate states, bit sizes, peak memory and runtime before each. Unknown
cleanup is a blocker; retain failures and never infer success from partial
outputs. Do not equate time expiry or a clean process exit with goal success.
