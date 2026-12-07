# Mathematical and editorial audit

Date: 2026-12-07. Role: definition and proof audit. Scope: the interleaved-fault
history-recovery draft and its December 6 reports. This is correlated internal
review, not independent referee certification. No experimental claims were
rerun. Only this role directory was edited.

## Overall finding

The focused theoretical claims are sound under their displayed hypotheses.
The current manuscript is an audit note rather than a cryptography paper. It
mixes model definitions, status qualifications, exact finite results, proof
arguments and repository administration. A paper can substantially shorten the
sentences without weakening any statement by separating these functions.

The central security assumption remains unresolved. It must not be presented
as a theorem, as a consequence of mixing, or as an indistinguishability
obfuscation assumption. The proved conclusions are attacks on easy cases, an
endpoint-counting bound, a conditional implication to one-way functions, and
an algebraic interpretation of a separate linear model.

## Definitions and quantifiers to repair

1. Define a general scheme before its recovery game. The scheme fixes the
   gate alphabet and its encoding, the source sampler, the public-program
   sampler, the parameter functions, and the fault law. A generic unspecified
   scheme does not support a single hardness assumption. State the actual
   assumption only after fixing the NCT instance.
2. Define probabilistic polynomial time and negligible functions once. Specify
   whether adversaries are uniform algorithms or nonuniform circuit families.
   The existing claim is about classical uniform PPT algorithms; do not silently
   strengthen it while editing.
3. Give each gate's action explicitly. For positive-control NCT, a gate with
   target j and control set S, where |S| is 0, 1 or 2 and j is not in S, maps
   x_j to x_j xor product_{i in S} x_i and fixes every other wire. Sort controls
   and fix a total order on gate descriptions. This defines the gate IDs and
   the lexicographic block order used later.
4. Define a word, its length, its evaluated permutation, and rightmost-first
   composition. Keep circuit composition distinct from composition of maps on
   gate words. Define Phi_R=Phi_T composed with ... composed with Phi_1.
5. Define the same-product fiber as an explicit finite set before describing
   its rank rotation. The current text introduces the fiber informally while
   simultaneously using ranks, IDs and modular arithmetic.
6. Define the source family as the image of the source map. The verifier takes
   the source seed, checks its format and replays its image. Efficient source
   recognition and witness extraction are additional hypotheses for the
   backward attack; they do not follow from efficient sampling. The palindrome
   source meets both requirements.
7. State independence in the generator. The source, program instructions,
   chosen fault slots and replacement gates are sampled independently except
   for the requirement that fault slots are distinct. Within an instruction,
   the window range depends on its chosen length.
8. Define fault patterns, simultaneous replacement order, and malformed-input
   rejection before the verifier. Exactly t marked faults are generated, but
   any explanation using at most t marked faults is accepted. Marked no-ops
   are allowed. Faults occur after instructions 1 through T-1 only.
9. Define Hamming distance, the reachable endpoint set, and the uniform
   comparison law before using them in propositions. Define the binary field,
   standard basis vectors and Hamming weight in the separate linear section.
10. The formal game should include n and all public parameters in a single
    instance object. This avoids switching between V(R,Y,...) and adversaries
    receiving additional source descriptions and budgets.

## Proof details worth retaining or clarifying

### Bounded rejection and the one-way-function reduction

The reduction is sound using a negligible-distance coupling. Couple an ideal
range sampler to the bounded sampler by exposing the same rejection attempts.
The two outputs coincide unless a draw exhausts its allocated attempts.
At most J draws, each with k=n+ceil(log_2 J)+40 attempts, give failure
probability at most J 2^{-k} <= 2^{-n-40}. Thus the generated distributions
are negligibly close.

An individual range draw is uniform conditional on its own success. It does
not follow that the entire adaptive generator, conditioned on overall success,
has exactly the ideal law. For example, the number or size of later ranges
can depend on earlier program choices. The original noisy-history note says
that the intended law is obtained conditional on success; replace that phrase
in any derivative manuscript with the coupling argument above. Exact equality
of the conditioned global laws is unnecessary.

Use a fixed-length random tape with padded unused fields. On failure return
a distinct tag together with the tape. On success return a success tag and
the public instance. A preimage of a successful output always gives a valid
source and fault history. An inverter's success on the failure branch is at
most the negligible failure probability. Consequently, a nonnegligible
inversion probability implies a nonnegligible recovery probability.

### Fixed-budget attack

The claimed bound is

    poly(n,m,T) sum_{j=0}^t binom((T-1)m,j) d^j.

For each selected slot the inverse search guesses the overwritten symbol.
The symbol observed at that point in the backward trace supplies the forward
replacement symbol. Undo the replacements before undoing that time's public
instruction. At time zero, recognize the source and extract its witness.
This explicitly explains why guesses of both old and new symbols are
unnecessary. The result is polynomial for constant t and polynomial-size
alphabet, schedule and source-recognition algorithms.

The statement that constant m admits polynomial-time dynamic programming is
also correct: its state space has d^m elements, and a transition can be
enumerated between pairs of words with the correct Hamming replacement cost.
Keep this as a short boundary remark, or include this argument when stating
it as a formal proposition.

### Volume bound

The proof legitimately applies to every deterministic public program, even
noninvertible ones. Delete marked no-ops from each history. For a history with
j effective faults there are binom(L,j) slot choices and at most (d-1)^j
successive replacement choices. Distinct histories may collide, which only
strengthens the upper bound.

At the fixed schedule, t=floor(m/16), L<m^3=8n^6 and d>=n^3/4 yield

    (Ld)^t d^{-m/2} <= (L/d^7)^{m/16}
                         <= (2^17 n^{-15})^{m/16}.

This is negligible for n>=4 as n grows. The restriction n>=4 belongs in the
statement. Small support does not prove hard membership or hard recovery.

### Linear model

Declare the state dimension and the dimensions of H_0 and M_s. The model is
binary and addition is modulo two. Each fault is a bit flip, so its replacement
semantics differ from the NCT gate-replacement experiment. The syndrome matrix
is public and structured. The equivalence is a proved reformulation of this
separate model, not a transfer of an LPN or random-code security theorem.

## An elementary counterexample that can replace experimental evidence

The theory paper can show that moving faults to the endpoint changes the
error model without quoting the three finite experiment counts.

Take an alphabet containing two commuting NOT gates a and b on different
wires. Encode a by 0 and b by 1. Let m=6, T=3, and let the source family be
all words (u,reverse(u)) with u in {0,1}^3. Let Phi_1 hold. Let Phi_2 rotate
the lexicographic rank by one in the same-product length-three fiber of the
first block. Let Phi_3 apply the same map to the last block.

The length-three block map K is

| x | K(x) |
|---|---|
| 000 | 011 |
| 001 | 010 |
| 010 | 100 |
| 011 | 101 |
| 100 | 111 |
| 101 | 110 |
| 110 | 000 |
| 111 | 001 |

Each fiber is determined by the parity of the number of b symbols. The table
is therefore exactly the required cyclic rotation. Equivalently,

    K(x)=A x + 011,
    A = [[1,1,0],[0,1,0],[0,1,1]] over F_2.

The linear map A commutes with reversal. Every clean endpoint (v,w) therefore
satisfies

    w = reverse(v) xor 101.

Starting from 000000, replace its second symbol by 1 just after Phi_1. The
faulty endpoint is (100,011). Its required second block under the clean-code
relation would be 100. All three disjoint mirror-pair equalities fail. A
single terminal replacement fixes at most one such equality, so the distance
to the entire clean endpoint set is exactly three. One interleaved fault
thus escapes even the terminal radius-two neighborhood.

This counterexample is in the general model with a two-NOT alphabet. It is
not an experiment in the full NCT alphabet or the frozen n>=4 schedule.
All statements follow directly from the displayed map and source relation.

## Separation of experimental results

Move these items out of the theory narrative:

- The 72/65/72 neighborhood-separation counts and their seeds.
- The 768 certificate checks, 7936 enumerated histories per program, nine
  meet-in-the-middle comparisons and 3376 syndrome checks.
- The n=4/5 full-table runs, recovered fault counts, inverse mismatches,
  fixed-point/cycle/character diagnostics and 0/9 limited-decoder outcome.
- Backend implementation details, exact commands, Python versions, commit
  hashes, raw-data paths, inventory and project-map disposition.

The companion experiment document should preserve all negative findings and
state that a zero/one-fault attack failing on two/three-fault samples provides
no positive evidence for growing-budget hardness. Explain that full 2^n-entry
tables implement finite tests; the theoretical local comparison uses at most
30 active wires and is polynomial in n with a large constant.

The theory paper should retain the local-efficiency lemma, exact attack
statements, essential boundary cases and a short pointer to the experimental
document. Do not remove substantive hypotheses merely to shorten sentences.

## Approximate-obfuscation scope, if included

The existing focused proof does not formalize approximate indistinguishability
obfuscation. If the revised paper includes the later conversation, label it a
separate prospective direction. Define the output evaluator, logical input
distribution, correctness probability and equivalent-circuit indistinguishability
game. Approximate correctness does not replace computational indistinguishability.
Recovery hardness alone implies neither property. Generic function-changing
faults give no correctness theorem. A proposed compiler must test correctness
on logical inputs with its declared workspace initialization, rather than
uniformly over irrelevant dirty workspace states.

## Claim inventory

| Claim | Status | Necessary hypotheses | Editorial action |
|---|---|---|---|
| Efficient verification | Proved | Polynomial source seed, total efficient updates and fault replay | State after verifier definition |
| NCT rank update is efficient | Proved | Fixed window length at most five; compact gate alphabet | Separate lemma using active wires |
| Fixed-budget recovery | Proved | Invertible public updates; efficient source recognition/extraction | Preserve complete bound and hypotheses |
| Coordinate-program recovery | Proved | Palindrome source; coordinate permutations; T>=2 | Separate explicit easy family |
| Transported faults need not remain local | Proved | Invertible updates; general local word maps | Add the elementary counterexample above |
| Negligible uniform endpoint mass | Proved | Fixed schedule and palindrome source | Keep counting proof; avoid security inference |
| Joint-law hiding implies recovery hardness | Conditional | Additional unproved decisional indistinguishability plus counting bound | Label as a separate implication |
| Recovery hardness implies an OWF | Conditional with proved reduction | Frozen strong average-case search assumption | Clarify bounded-rejection coupling |
| Linear recovery equals structured syndrome decoding | Proved | Separately defined binary linear model | Keep only if it serves the main narrative |
| Growing-budget NCT recovery hardness | Unresolved | Frozen complete generator and any-witness interface | One clearly numbered assumption |
| Approximate computational iO | Unresolved prospective direction | Separate correctness and equivalent-source hiding properties | No implication from recovery hardness |
| Reported finite outcomes | Exact finite or empirical, as appropriate | Recorded parameters and backend | Separate experimental document |

Suggested paper order: introduction and contributions; preliminaries; the
public-program recovery model; concrete NCT candidate and assumption; attacks
and counting bounds; the conditional one-way-function construction; optional
separate discussion of approximate obfuscation; conclusion with the exact open
security claim. The experimental document can use its own numbering and link
back to the model definitions.

## Second-phase deliverable: sampler theory sections

The user subsequently clarified that the intended paper combines the existing
sampler manuscript with the cryptographic material. The coordinator assigned
four existing theory sections for concrete revision. This worker created full
revised copies under `proposed/` and did not edit the manuscript originals:

- `conductance_obstruction.tex`: 42 initial prose replacements. Defines the
  support graph, component counts, squares, profiles, falling factorials,
  ribbon maps and character notation before their local uses. Separates proof
  steps into shorter sentences. Makes the stationary start distribution
  explicit and removes internal audit-history prose from the narrative.
- `rare_cap_mixing.tex`: 15 initial replacements. Defines a b-slot kernel and
  recalls the capped event. Distinguishes starts drawn from the conditioned
  trap law from starts drawn from the full uniform law. Retains the exact
  parameter band, small stationary mass, nonreversible escape argument and
  limitations at linear and quadratic lengths.
- `growing_windows.tex`: 17 initial replacements. Defines ideal-update cost,
  endpoint fibers, block lengths and conditional cut flow. States the
  accuracy range explicitly. The base-length proof now treats a zero
  comparison constant before dividing by it. The comparison inequalities
  remain unconditional; rapid mixing still requires an unproved polynomial
  base-fiber bound.
- `quadratic_diagnostics.tex`: 22 initial replacements. Defines derangements,
  the relabeling action and orbit weights, gate multiplicities, gatewise word
  conjugation and fixed-point notation. Shortens the density, path-flow and
  variance arguments. Retains every negative or unresolved conclusion.
- `experimental_additions.tex`: comments record the extraction review and its
  origins. No empirical passage was found in the four sections. The exact
  theoretical diagnostics remain in the paper.

A few further short edits define ribbon-map corners and replace unexplained
uses of tensorization and lumpability by their concrete roles in the proofs.
The revised files use sentence-case section titles.

### Shared preliminaries requested from the coordinator

Define the following before these sections: total-variation distance;
worst-case mixing time; the spectral-gap convention for reversible chains;
Dirichlet form and variance; the Poincare and indicator variational bounds;
the notation for restrictions and quotients. The conductance section locally
defines its directed cut flow, conductance, support profile and component
counts. The quadratic section defines its quotient action and stationary
weights. Standard asymptotic notation and natural logarithms should have one
global convention.

### Preservation checks

For all four proposed copies, a direct comparison with the originals confirms:

- every `\label{...}` is unchanged and remains in the same order;
- every displayed `\[...\]` equation is unchanged after whitespace removal;
- the sequence of all `\begin{...}` and `\end{...}` environments is unchanged;
- each complete file has balanced brace counts.

No numerical experiments were rerun. These are exposition edits, not changes
to sampler logic. Full compilation is delegated to the coordinator after
integration with the other sections and shared preamble. The edits do not
constitute a new mathematical certification of the archived conductance and
mixing proofs.
