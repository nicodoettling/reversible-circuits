# Options for verifiable full-circuit obfuscation

Date: 2026-12-10 (Europe/Berlin). **Verdict: keep a restricted constructive
benchmark and a computational rewrite research route; no secure general local
obfuscator is established.** The user confirmed that the desired interface is
full-circuit indistinguishability obfuscation (iO), not I/O-only access.

The recommended change of target is from **hard history recovery** to
**indistinguishability of complete executable outputs for chosen equivalent
inputs**. Existing recovery and noisy-code conjectures do not supply this.
For a new local-move proposal, test the latter property directly; use private
certificates to preserve verification without publishing the origin.

## 1. Exact target and existing evidence

Let lambda be a security parameter. Compact NCT circuits have n wires and size
s, both polynomially bounded in lambda. Products act rightmost first. Fix a
public normalization of input/output registers, padding, output budget and
ancillas. All-state permutation equality and equality only on clean work bits
are different contracts. The manuscript's canonical lift explicitly handles
all-state equality.

A randomized compiler S must run in polynomial time, return a polynomial-size
executable circuit, and preserve the declared function. For every equal-size,
equal-function pair C0,C1 and polynomial auxiliary string z, require

    (C0,C1,z,S(1^lambda,C0)) approximately_c (C0,C1,z,S(1^lambda,C1)).

Use polynomial-size nonuniform distinguishers for this strong version. Include
all released metadata, proof statements, seeds or programs in the public view.
Fresh compilation coins and an invertible rewrite history are private.
These are compiler-defined laws; no uniform identity-word target is assumed.
For general C this game is essentially iO itself, so calling it a new assumption
does not provide an independent foundation.

The [current hiding section](../../papers/transposition_identity_samplers/sections/cryptographic_hiding.tex)
already states this stronger premise and its conditional iO consequence. The
[history section](../../papers/transposition_identity_samplers/sections/cryptographic_history_recovery.tex)
instead defines a public-program interleaved-fault recovery problem. They must
remain separate. In particular:

- **Proved:** a public clean invertible program can be undone. This assertion
  concerns the cyclic-rank program, not every partial heat-bath transcript.
- **Proved, scoped:** the [compact short-time attack](../20261204-compact-assumption-audit/report.md)
  has advantage at least 53/220 at T <= (m-4)/4 for its actual planted process.
  It does not refute every polynomial schedule or imply history recovery.
- **Empirical:** the [terminal noisy-code audit](../20261205-public-rewrite-code-attack/report.md)
  finds odd-multiplicity leakage. Its growing-n planted-probability premise
  remains unresolved; its terminal noise is not interleaved noise.
- **Proved implication:** the [overlap barrier](../20261204-local-hiding-test/proof.md)
  makes broad polynomial statistical overlap imply NP=coNP. Short histories
  from arbitrary equivalent compiled circuits to a common word would certify
  Boolean equivalence in NP. This does not exclude computational hiding of
  statistically disjoint output laws.
- **External scoped refutation:** Zhandry attacks split-circuit pseudorandomness
  used in a reduction to random circuits, not every whole-word implementation.
  See the [primary abstract](https://eprint.iacr.org/2026/3120). We do not reuse
  the refuted split premise.

## 2. Option A: exact source erasure in a certified family

**Proved under the input interface; keep as a control construction.** Suppose
an input supplies a common literal representative B and a polynomial verified
history h from B to C. Let J(B;rho) return a fresh circuit Y and a verified
history h' from B to Y, with polynomial time and size. Publish only Y.

The private path C -> B -> Y is h reversed followed by h'. Its legality uses
reversibility of the rewrite relation. Because Y depends only on B and fresh
rho, its law is exactly independent of which C was supplied, even with common
auxiliary information about both candidates and their histories.

For W=C C^-1, repeatedly delete the central inverse pair. Exactly |C|
deletions reach the empty word. Fresh independent identity generation then
hides the original C exactly. This uses variable length; it is not the fixed
length K345 chain. At m=0 there is nothing to delete. NCT involutions make
C^-1 the reversed list; a general alphabet needs actual inverse gates.

This solves provenance hiding for certified identity sources, but not the
separate requirement that outputs look like an intricate natural identity
distribution. Even outputting one fixed identity circuit hides provenance.
Likewise, a nonidentity certified compiler family can use its known common
root, but an arbitrary pair C0,C1 with equal function need not supply that root
or a short path. In particular, C0 C1^-1 is not syntactically cancellable just
because C0 and C1 compute the same function.

**First missing obligation:** identify a useful input family with supplied
certificates and specify J's desired syntax distribution. Do not silently
upgrade this promise-class result to general iO.

## 3. Option B: enlarge the algebra of allowed local moves

### An exact positive benchmark

**Proved; keep.** Let G be a finite group with efficient direct representations,
multiplication, inversion and uniform sampling. The target for this option is
uniform on {(g1,...,gL) in G^L : g1...gL=p}. For an input a1...aL=p, independently
sample uniform R1,...,R_(L-1) in G, set R0=RL=1, and output

    bi = R_(i-1)^-1 ai Ri.

The product telescopes to p. Conversely any output in the fiber uniquely fixes
Ri=ai^-1 R_(i-1) bi. Thus the output is exactly uniform on that fiber and
independent of the original factorization. It can be generated by one
left-to-right sweep of adjacent moves

    (u,v) -> (u R, R^-1 v).

This is a nonstationary prescribed sweep, with no laziness or wrapping, not a
claim about the original local heat bath. L=1 gives the singleton (p); L=0 is
feasible only for p=1. The proof does not route a mixing comparison through a
canonical state or make a congestion claim.

Take G=GL(n,2), or its affine extension, for a real reversible-circuit control.
Matrices are polynomial-size, adjacent equality is checked by multiplication,
and deterministic Gaussian elimination synthesizes CNOT gates (plus NOTs for
affine offsets). Equal input functions therefore produce identical output
distributions after deterministic lowering as well. Exact uniform sampling
with fair random bits is expected polynomial time; bounded rejection gives a
negligibly perturbed bounded-time variant with exact functionality.

This is easy partly because affine functionality can itself be efficiently
recovered. Explicit point-transposition words are similarly easy to canonicalize:
evaluate on their at most 2m named endpoints, canonically order nontrivial cycles,
and choose a fixed transposition decomposition. Runtime is polynomial in m and
log N, even if N=2^n. Minimal length is at most m with matching parity, so common
length can be restored by square padding for N>=2. Identity at odd m is absent;
m=0 and N=2 are trivial. This argument proves semantic canonicalization, not
the required local route. Compact Toffoli circuits do not have sparse named
support of this kind.

### Where nonlinear extensions fail

Uniform full permutations on n bits require exponentially large direct tables.
Publishing the literal pieces R^-1, a and R exposes their syntax instead of
providing a hidden representation of their composed group element. PRP oracle
security alone says nothing about a publicly embedded key.

For branching programs, internal basis masks work exactly for a fixed read-once
variable order and equality of the full group-valued output: all-zero and
single-one evaluations establish that equivalent programs are in the same
masking orbit. They fail for repeated variables. Two levels with branches I/I
versus I/S at both levels, S a nonidentity involution, both compute identity
when the same input bit selects both levels. Equality of branches at a level
survives all shared left/right masks and distinguishes the two programs.
This does not yield general branching-program or NC1 obfuscation.

**First missing lemma:** a compact nonlinear representation in which the
published composed blocks hide their original decomposition, including all
cross-branch or syntax information. A hidden mask circuit alone is not enough.

## 4. Option C: computational hiding under richer certified rewrites

**Conjectured template; keep for targeted falsification.** Fix a concrete
randomizer S, a reversible polynomially verifiable rewrite relation, a common
encoding/size budget, and its supported circuit class. Assume only that outputs
from every certified neighboring pair are computationally indistinguishable,
with the pair, edge witness and arbitrary polynomial auxiliary data available.
For each fixed distinguisher and resource bound require one negligible bound
uniform over all these neighbors; average-edge security is insufficient.

**Conditional implication:** if C0=C^(0),...,C^(L)=C1 is a path of polynomial
total encoding size within the promise, the triangle inequality gives

    Adv_D(S(C0),S(C1)) <= sum_j Adv_D(S(C^(j)),S(C^(j+1))) <= L epsilon(lambda).

The same full path may be auxiliary input in both worlds. Nonuniform security
allows arbitrary polynomial paths; a uniform reduction needs an efficiently
available one. This is a path-restricted guarantee, not general iO. Asking for
polynomial such paths for every equivalent compact pair would hit the NP=coNP
barrier. Connectivity, path length and endpoint hiding are separate questions.

One way to broaden moves while keeping verification polynomial is to allow
replacement intervals supported on b <= c log2(lambda) wires. Equality of old
and new blocks is checked on 2^b inputs in time polynomial in lambda and their
encoded lengths. Crucially, enumerating d^r compact gate replacements when r
grows need not be polynomial. Verification is easier than conditional sampling.

As a concrete proposal on a changed alphabet, allow permutation-table macros
on W. Compute F, sample a uniform table P on W, and output the literal pair
(P,P^-1 F). This is an exact local refresh depending only on F,W. The factors
are correlated. It does not itself specify a global kernel, padding law,
stationarity target, or NCT implementation. Arbitrary table parity and dirty
ancilla behavior must be handled before lowering to the existing alphabet.

### A decisive obstruction to the naive macro kernel

**Proved, scoped; reject the adjacent-pair-only implementation.** Suppose an
update chooses an adjacent pair uniformly, holding if its actual wire-support
union exceeds k; otherwise it performs the table refresh above on that union.
Optional half laziness only reduces progress. Length stays four macros and
boundaries do not wrap. Choose k-wire sets A,B with |A union B|=k+1 and
full-support g_A,h_B. Compare the identity sources

    (g_A,g_A^-1,h_B,h_B^-1),  (h_B,h_B^-1,g_A,g_A^-1).

The middle pair cannot update. Until a sampled factor loses support, each
permitted refresh produces (P,P^-1) on its original A or B. The first macro's
support identifies the source. For Q=2^k, a uniform permutation omits a given
wire with probability (Q/2)!/Q!, because it must apply the same permutation
to the other wires for both values of that untouched wire. Therefore, for T
updates, the failure probability of the support invariant is at most

    delta = 2 T k (Q/2)! / Q!.

The source classifier has advantage at least 1-2 delta. At
k=ceil(c log2(lambda)), c>0 fixed, and polynomial T, delta is negligible, since
(Q/2)!/Q! <= (Q/2)^(-Q/2). Tables, support extraction and the attack are all
polynomial-size/time. This is not a claim for fixed k, where that negligibility
argument fails. Declared supports that never shrink give a permanent barrier.

Thus merely allowing bigger blocks is insufficient. A viable compiler must
also change or dissolve the exposed support partition, with certified expansion,
splitting, boundary-crossing and workspace rules. No repaired scheduler is
claimed secure here.

**First unproved security step:** negligible neighbor-source advantage for one
fully specified enriched compiler, after matching public output size and
interface. **First implementation step:** a move schedule that defeats the
support example while admitting polynomial generation and verification.

## 5. Option D: use an established cryptographic compiler

**Conditional on external assumptions; best match if general iO is mandatory.**
Jain--Lin--Sahai's [2021/1334 informal theorem](https://eprint.iacr.org/2021/1334)
gives general iO from subexponentially secure large-prime-field LPN at inverse
polynomial noise, polynomial-stretch NC0 PRGs, and DLIN in symmetric bilinear
groups. The earlier [2020 theorem](https://arxiv.org/abs/2008.09317) instead uses
SXDH, LWE, large-field LPN and NC0 PRGs. Neither is simply an assumption of
ordinary binary LPN or LWE alone. The checked abstracts specify the bundles;
this investigation does not reprove their constructions or assess practical
parameters.

Use C -> iO(C) -> a polynomial-time function-preserving compiler/randomizer.
**Proved closure fact:** any distinguisher after the latter postprocessing
could be composed with it to distinguish the iO outputs. Postprocessing must
use only that output, common parameters and fresh coins; source-dependent
annotations invalidate this simple argument.

Local rewrites can remain in the final postprocessing. However, the initial
iO transformation is not thereby a short path in the project's local relation.
A proof of correct execution of the obfuscator, with its input and coins as a
witness, is a different verification contract. Compiling its evaluator to a
reversible circuit preserves the logical function under an explicitly chosen
work-register convention, not automatically the original all-state permutation.

**First missing obligation:** decide whether verifiable compiler execution is
acceptable, or prove a polynomial local certificate for this compiler under
the intended semantics. No such certificate is supplied here.

A narrower alternative is [Wichs--Zirdelis compute-and-compare obfuscation](https://ieee-focs.org/FOCS-2017-Papers/3464a600.pdf)
under LWE: programs test f(x)=y, with enough conditional pseudo-entropy in y.
Theorem 1 checks a branching-program version; the introduction describes the
general-circuit extension. Replacing pseudo-entropy by mere unpredictability
requires additional assumptions in that source. This is a useful restricted
application, not arbitrary-circuit iO. Its correctness convention must also be
checked before claiming exact all-state reversible behavior.

## 6. Verification without publishing a recovery recipe

**Conditional tool, orthogonal to circuit hiding.** A bounded path defines an
NP relation. A verifier given its witness can replay or check local equalities
in polynomial time. If the recipient must verify without learning the path,
use an appropriate zero-knowledge proof system. The classical
[GMW result](https://www.wisdom.weizmann.ac.il/~oded/gmw1.html) supplies interactive
ZK for NP under one-way functions; a reusable noninteractive public certificate
needs its own proof system, setup and assumptions.

For example, the statement can tie Y to a hiding commitment to C, or assert a
path from either of two publicly named candidates. It must not identify the
selected candidate. The complete statement, commitment and Y still need a
joint hiding proof. ZK does not remove a two-gate or support distinguisher of Y.

Ordinary garbling and randomized encodings protect an encoded computation,
typically with an input-encoding interface. Reusable garbling exists, but its
tokens do not automatically become a public encoder for arbitrary future
inputs; see the [authors' publication record](https://dspace.mit.edu/entities/publication/34254c19-4094-4af5-94b3-812cae9bbbd4).
Likewise FHE leaves output decryption to be supplied. These are alternatives
if the interface changes, not a reduction for the confirmed public-circuit goal.

## 7. Recommended sequence and stopping conditions

1. Use common-root identity erasure and affine macro sweeps as **positive
   controls**. They separate origin hiding from natural-looking syntax.
2. Freeze one enriched compact compiler and its complete public view, then
   test **chosen neighboring pairs**, including cancelling pairs, equal-size
   resyntheses, nonlinear/affine patterns and different support partitions.
3. Keep exact logical correctness and private local certificates. Use ZK only
   if public verification without witness disclosure is required.
4. Reject a schedule on reproducible inverse-polynomial source leakage. Test
   adjacency, endpoints, odd gate counts, support, gate-type positions, rank,
   sampled finite differences, prefix behavior, direct inverse replay and
   meet-in-the-middle on a defined finite history/encoding. Full cycle types,
   support on the 2^n state space and characters are only tiny-case diagnostics
   unless a compact polynomial evaluator is provided. NCT sign for n>=4 is
   fixed even and cannot distinguish equal-function candidates by itself.
5. If general iO is essential now, use a verified cryptographic construction
   as the foundation. A new LPN/LWE-style conjecture is useful only after an
   explicit reduction simulates the **whole public circuit**, including syntax.

There is no claim that a longer walk, added errors, random relabeling, or
hard-to-find histories alone meet these conditions. Conversely, the current
short-time attacks do not establish impossibility for every polynomial compiler.

## 8. Audit, reproducibility, and project-state limitations

The coordinator read both current cryptographic sections, the named prior
reports, project navigation and workflow references, and checked the primary
source statements above. Three analytical workers returned conceptual reports
but had no executable tools. Their reports are preserved under `roles/`, with
this limitation and missing halfway artifacts explicit. This is correlated
internal reasoning, not independent human proof certification.

The coordinator reconstructed the common-root, group-sweep, hybrid and
support-cap arguments; corrected the worker's chronological/literal macro
ordering; and retained the negative macro and repeated-variable findings.
The deterministic [checker](check.py) evaluates 48,064 point-transposition words,
including S3,m4; S4,m4; S4,m6 and exceptional cases; checks 81 root paths; checks
36 direct table factorizations and 12 masked-program counterexamples; and
verifies a frozen four-wire macro example. All assertions passed. The full
proofs, not these finite counts, support the general elementary statements.
No production sampler changed and no asymptotic security experiment was run.

Command: `python3 -B experiments/20261210-obfuscation-options/check.py`.
Python 3.12.3, standard library only, deterministic exhaustive cases (no random
seed); commit and script hash are in [results.jsonl](results.jsonl).

Project-state disagreement: the historical GOAL_SPEC describes a mixing-only
run; the user's current instruction explicitly requests this separate
cryptographic investigation. The map also has **pre-existing evidence drift**:
validation flags 13 pinned manuscript sources, including the two current
crypto sections, despite an initially clean Git tree. Freshness reports 28
pre-existing changed manuscript/build artifacts plus this new directory.
The map's deterministic views still agree with its catalogue. We do not refresh
unreviewed source hashes or claim a clean map audit. This exploratory report
is not promoted into the manuscript, HANDOFF, or accepted map records.

See [claim_ledger.md](claim_ledger.md) for statuses and [changed_files.txt](changed_files.txt)
for every file added by this investigation. Final checks are recorded in
[run_manifest.md](run_manifest.md).
