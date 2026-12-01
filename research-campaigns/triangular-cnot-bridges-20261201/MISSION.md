# Statistical Identity Bridges Beyond Transpositions

User authorized preparation and launch on 1 December 2026 UTC: ONE four-hour
goal run with FOUR TOTAL gpt-6.2-astra contexts, reasoning and collaboration
effort ultra, service tier default. Identifier: triangular-cnot-bridges-20261201.
One coordinator plus three workers. The final 30 minutes are for delivery.

This run follows the user's new statistical-sampling direction. FOR THIS RUN,
it supersedes the older default hardness/Kassabov and full S_N/A_N priorities
in AGENTS.md, HANDOFF.md and GOAL_SPEC.md. Proper classical reversible
subgroups are deliberately the study cases. It does NOT change the status of
any earlier claim or authorize a shared-governance rewrite. Do not resume
K144 construction work, transposition sampling, GL full-transvection mixing,
or the paused heat-bath campaign. No old goal is resumed or closed.

## G4: Frozen Main Objective

Develop and rigorously validate a sampler of the counting-uniform fixed-length
identity-word law for nearest-neighbor one-directional CNOT gates, with time
polynomial in the number of wires n, literal length L and log(1/epsilon), exact
identity and length on EVERY execution, and total variation at most epsilon.
Establish the star CNOT+NOT exact sampler as a control, then determine whether
its compression or another conditional recursion can solve the triangular
problem. If the main theorem remains open, isolate a precise missing law and
give checked limitations of named methods, not a generic sampling-hardness
claim. The star result and a failed recursion are nonterminal milestones.

Coordinator creates exactly ONE native goal with G4 and no token_budget;
workers create no goals. Do not weaken/replace the objective to declare success.
Record an actual native-goal limitation if unavailable; invent no CLI goal flag.

## Primary Model: Nearest-Neighbor Triangular CNOT

For n>=2, fix the literal alphabet
S_n = {g_i : 1<=i<n}, where g_i maps x_i to x_i XOR x_{i+1} and leaves all
other bits unchanged. On column vectors g_i=I+E_{i,i+1} over F_2. Symbols have
equal weights; no identity gate, repeated symbol labels, free swaps, ancillas,
extra all-pairs gates, hidden setup, or macros counted as single symbols.
Every symbol is its own inverse. The generated group is UT_n(F_2), to be
checked in the model note rather than confused with full GL_n or S_(2^n).
Domain size N=2^n; computational size is n=log2 N, not N.

Words are ordered lists (s_1,...,s_L); products s_1...s_L act RIGHTMOST FIRST.
Omega(n,L) contains all S_n^L words whose matrix product is I_n. Target
U(n,L) assigns each such literal word equal probability. Fix this convention
in incremental products, conditional counts, generation and independent tests.
Output L explicitly; time polynomial in L is appropriate, not in log L alone.

Check feasible lengths first. Empty word L=0 is a singleton. For n>=2, odd L
should be infeasible by the first-superdiagonal parity homomorphism, and every
even L is feasible via repeated adjacent g_1 pairs; prove and test these facts.
n=2 is a deterministic one-symbol control. n=1 has an empty alphabet and
only L=0 is feasible; reject other inputs cleanly. Do not add a lazy hold to
make an argument work without translating back to this literal law.

Input epsilon is a positive binary rational <1. Desired implementation is
strictly polynomial in n,L,log(1/epsilon), including integer bit sizes and fair
bits. An exact expected-polynomial variant is welcome but must be labeled as
such; an arbitrary rational choice cannot generally be exact with a fixed
bounded number of unbiased bits. A truncated implementation must bound TV and
use a genuine length-L identity fallback on EVERY branch. No incorrect-circuit
failure probability hidden inside the statistical error. State all regimes.

## Control Model: Star CNOT + NOT

d>=1 controls x_1,...,x_d and shared target z. Literal gates X_i flip x_i;
Y_i map z to z XOR x_i. There are exactly 2d equiprobable gates, no extra Z
gate. Target is counting-uniform over fixed-length literal identity words.
Products appear to admit the faithful affine representation
F_(a,b,c):(x,z) -> (x+a,z+b dot x+c), with a,b in F_2^d and c in F_2.
The order-dependent c term is essential, not a commuting parity-only model.

Provisional compression lead, NOT AN ACCEPTED THEOREM: coordinate permutation
symmetry may reduce completion counts to the four counts of coordinate pairs
(a_i,b_i) in {00,01,10,11} plus c, giving O(d^3) states. Derive the group law,
inverse, update direction and completion recurrence independently. Verify
that equivalence is a weighted lumping sufficient for literal sampling,
and select each actual labeled gate with its correct completion count. A
uniform compressed transition or a uniform orbit representative is not enough.
Prove bit complexity and exact/approximate primitive costs, boundaries and
all relevant feasibility rules. d=0 needs an explicit empty-library convention.

The star control's polynomial sampler does NOT complete G4. As soon as its
core proof and exact reference checks are frozen, transfer that role to
triangular compression, a counterexample to an insufficient statistic, or a
second genuinely different conditional-sampling route.

## Intake And Literature Dependencies

Read PROJECT_MAP.md before selecting subtargets. Then the user-priority
section of HANDOFF.md, GOAL_SPEC.md, AGENTS.md and project sampler skill with
sampling-problem/experiments references. The map is historical/stale for the
November work. Read mathematical-proof-audit and its audit-protocol and
probability-regressions. Honor this run-specific statistical target where it
supersedes historical default allocations, not the scope of past results.

Selected committed prior summaries are archived under this campaign's
intake/context/ with exact source commits and byte hashes. Full older evidence
remains at its original isolated branches/worktrees. These summaries are
context only, not load-bearing new mathematical assumptions. Recent K144
attempts yielded no viable full computational sampler; candidate-specific
obstructions do not imply this new model is hard. Earlier full-transvection
GL pilot failures concern a different alphabet and chain. Do not repeat their
analysis or transfer a negative worst-case gap to direct CNOT sampling.

Primary source lead: Peres--Sly, 'Mixing of the upper triangular matrix walk',
arXiv:1105.4402, https://arxiv.org/abs/1105.4402. It concerns an UNCONDITIONED
walk. Check its exact theorem, laziness/time convention and hypotheses before
using it. It is not a bridge theorem. Endpoint mixing, uniform group-element
generation, canonical synthesis and an iid prefix followed by an inverse
completion do not by themselves give uniform fixed-length literal bridges.
Use live search only for a named obligation, primary sources only. Avoid a
broad survey or infrastructure project. Do not conflate an efficient inverse
Doob formula with efficiently evaluable completion counts.

## Four Research Roles

Coordinator owns G4, dependencies, integration, resources, decisive independent
checks, probability/bit-complexity audit and scoped commits. Work locally on
the connection between a conditional row law and literal-word sampling.
Promptly start THREE fresh workers with explicit gpt-6.2-astra/ultra settings;
at most four total contexts including coordinator at any instant. Workers
spawn no descendants or other model/CLI sessions. Recycle completed slots
without evading actual runtime capacity. All retain default service tier.

1. r1-star: derive and implement the star exact sampler and the strict-time
   epsilon variant if needed. Expose which symmetries supply sufficient
   counts and why. After freezing the control, join the triangular frontier.
2. r2-triangular: independently derive a row/column extension recursion, or a
   different direct conditional algorithm. Write the actual conditioned law
   and costs before claiming an efficient sampler. Implement the smallest
   faithful version and isolate the first unproved step. Move among genuinely
   different methods when one has a decisive counterexample.
3. r3-reference: initially receive only model definitions, target, boundaries
   and requested claim statements, NOT the compression proposal or authors'
   proofs/confidence. Freeze a blind independent assessment and exact tiny
   reference plan before unblinding. Then audit current proof/code versions,
   multiplicities, rounding, fallback and counterexamples. Workers using the
   same model are correlated reviewers, not independent external certification.

Workers own only their role directories under the new experiment root. They
publish immutable halfway and final reports with full proofs and code, not
summary-only acceptances. They do not edit each other's files, shared
governance, HANDOFF, map, manuscript or skills, or stage/commit/push. Only the
coordinator integrates and creates commits confined to the two new roots.

## Adaptive Queue And Early-Completion Gate

Main triangular work starts in parallel; do not make all roles wait for the
star control. First-quarter checkpoints should expose the actual compressed
state, recurrence, reference counts and first missing conditional law.

- Star solved: finish nonauthor review and transfer effort to triangular
  sufficient statistics or a separate construction. No completion request.
- Proposed triangular statistic fails: preserve two concrete endpoints or
  histories with the same statistic but different completion laws; quantify
  what must be retained, and try a repaired or distinct recursion.
- A row recursion needs exponential state: prove that limitation for the
  specified representation, then investigate another representation, weighted
  interleavings, exact conditional substeps, or a controlled length regime.
- An endpoint mixing result is available: identify the specific extra
  conditional sampling/counting lemma needed. Do not simply cite mixing.
- A reviewer or worker finishes: recycle the slot for the next unclosed
  obligation or a blind exact-version check. Reports alone are nonterminal.

Successful EARLY completion requires a substantial reviewed positive theorem
for the PRIMARY triangular family with n growing, an explicit algorithm and
polynomial n,L,log(1/epsilon) bit-time and error bounds in a meaningful regime.
The all-feasible-length theorem is preferred. A uniform theorem for every
even L above an EXPLICIT polynomial threshold in n and log(1/epsilon) is a
meaningful regime. Do not substitute constant n, a small alphabet variant,
L=0/2 alone, full-group enumeration at n=O(sqrt(log L)), the star family,
another unconditioned walk theorem, or a conditional sampler with an
unimplemented exponentially expensive primitive.

Before early success require exact statements, closed load-bearing dependency
graph, complete nonauthor and blind review, boundary falsification, clean
reproduction of smallest decisive checks, and an integrated decision memo.
Checked limits of particular recursions remain useful but NONTERMINAL; they
do not refute the primary existence problem. Continue the adaptive queue
until genuine success, the external cap, explicit user stop, or an actual
operational/access/policy/integrity barrier. No busywork or false goal closure.
At cap deliver honest partial results with native G4 unresolved if needed.
No automatic restart, model substitution, quota resume, manager or successor.

## Verification Requirements

Use pure Python matrix/bit arithmetic and independent literal evaluators.
For star controls begin d=1,2,3 and tiny L; for triangular controls begin n=2,
3,4 and tiny even/odd L. Compare independent full endpoint-DP and literal
enumeration where feasible; include selected n=5 cases after state estimates.
Extend the tested range only when the estimator fits. No transposition S_3
checks are substitutes for these new gate libraries.

Check exact counts and per-prefix completion counts, matrix identity and
fixed literal length, per-position gate frequencies, repeats, gate totals,
prefix matrix entries and ranks, and relevant row/column correlations.
When practical validate every rank in a tiny conditional fiber. Empirical
histograms or one seed do not establish TV. Record raw exact rational data,
multiple stochastic seeds, commands, Python/dependency versions and source
hashes. Report the cost and completeness of each reference.

Every probability argument states the joint law, support and normalization
after conditioning; recurrence self-reducibility must use the actual prefix
law and gate multiplicities. Prove propagation of approximation error. Use
finite rational countermodels and CP-1 when sequential product/conditional
independence claims arise. Reopen every descendant of a corrected lemma and
obtain fresh exact-version nonauthor checks. Preserve full blind inputs and
referee reports, negative/minority findings and all failed methods.

## Containment, Time And Persistence

One 14,400-second allocation for the WHOLE team, with 1,800-second delivery
reserve. Read CURRENT run/cap sidecars at entry/compaction; give workers their
ABSOLUTE UTC boundaries. Stop new expensive jobs at start+3h15; worker reports
by start+3h25; delivery starts +3h30. Actual grace/hard cutoff comes from the
cap sidecar. Never reset the clock, detach jobs, start other services/tmux/model
sessions, move to remote compute or continue past this allocation.

128 GiB aggregate, high 96 GiB, swap disabled. ONE mathematical job at a time,
explicitly reserved by coordinator, per-process RLIMIT_AS at most 16 GiB;
this is not a separate native-agent RSS cap or summed process-tree budget.
Use the installed bounded helper with the CURRENT attempt's sealed run and
paths, as stated by the generated attempt prompt. Verify a tiny inert job
through the ACTUAL tool sandbox before mathematical executions. Every math
execution, research-code import, inline check or expensive test uses this
helper; read-only file and Git inspection does not. Estimate states, integer
bit lengths, runtime and memory before execution. No solver via external MCP,
package installs, host configuration edits or sandbox weakening. Primary-source
web research is allowed through available tools for named dependencies.

Save compact raw output to artifacts, not huge console streams. A bounded
confirmed-clean failed experiment is not campaign completion. Uncertain
cleanup is a real blocker; never accept partial outputs or retry unchanged.
Checkpoints every 30 minutes and meaningful handoffs. Coordinator may commit
only explicitly selected new-root files, overriding historical no-commit
instructions for coordinator alone. Preserve unrelated staging and immutable
intake. Supervisor checkpoint requests/hashes are not scientific acceptance.
No push, merge, reset, branch switch, primary-checkout edits or old-run control.

## Durable Deliverables

Write only research-campaigns/triangular-cnot-bridges-20261201/ and
experiments/20261201-triangular-cnot-bridges/. Campaign root holds RECOVERY.md,
tasks, claims/dependencies, failure registry, exact review bindings and a final
decision/reconciliation. Experiment root holds plan.md, report.md, claim-ledger,
role directories, proof/code, raw structured results and reproduction commands.
Keep claim | status | assumptions | evidence | nonauthor check | next action.
Report proved/conditional/empirical/conjectured/refuted/unresolved at exact
scope; internal reviews remain internal. Git provides provenance, not proof.

Deliver the star theorem/code, triangular algorithm or precise first gap,
checked limitation of each failed method, bit-cost/error bounds and a clear
next investigation. Do not update shared map/manuscript/skills during this
isolated run. Preserve exact session ID and resumption checkpoint without
authorizing a resume. A successful scientific gate or cap handoff is not an
automatic operator acceptance, publication or successor allocation.
