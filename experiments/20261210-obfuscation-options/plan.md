# Verifiable local rewrites and computational hiding: options

Date: 2026-12-10 (Europe/Berlin).
Start commit: recorded in run_manifest.md.

## Objective and scope

The user requests alternatives to the existing inverse-appending history and
noisy local-walk assumptions, after short-pattern attacks. This explicitly
authorizes a bounded cryptographic investigation, separate from the historical
mixing-only run in GOAL_SPEC.md. No sampler implementation or asymptotic mixing
claim is being changed.

User-confirmed interpretation: publish an executable full circuit, preserve its
function, hide which equivalent source produced it, and keep a polynomial-time
verifier for a supplied transformation certificate. The user explicitly chose
full-circuit indistinguishability obfuscation over I/O-only access.

Target distributions: compiler-defined output ensembles for equal-function,
equal-public-size compact reversible circuits, not uniform S_N bridges.
Products act rightmost first. Compact NCT gates act on n wires; computational
cost must be polynomial in n, circuit size, and the security parameter, not
in N=2^n. Any candidate kernel/schedule not fully specified remains a research
template, not a concrete hardness assumption.

## Bounded falsification checks added during the review

Deterministically enumerate point-transposition words through S4,m=6 to check
canonicalization and boundary counts; verify all 81 common-root paths between
nine length-four S3 palindromes; enumerate six small permutation masks to check
exact factorization and a branch-equality counterexample; and check a frozen
four-wire pair-macro example. These check elementary arguments and failures,
not computational security or a sampler's convergence. There is no random
seed because the checks exhaust their declared finite cases.

## Roles and deliverables

- `roles/attacks`: audit existing attacks and separate recovery, decision,
  obfuscation, and certificate privacy.
- `roles/local_candidate`: examine a computational rewrite assumption with
  richer certified transformations; identify exact missing steps and attacks.
- `roles/alternatives`: verify literature alternatives and their fit to this
  interface, using primary sources for named results.

Workers own only their role directory and write plan, halfway checkpoint,
and final report. The coordinator audits final reports, retains negative
findings, and writes a claim ledger and research report. This is a conceptual
investigation; no stochastic evidence is planned. Any nontrivial computation
must have reproducible code and machine-readable output.

## Failure modes and decision

Reject purported implications from source-recovery hardness to iO, from
efficient step verification to hidden certificates, or from endpoint hiding
to circuit-description hiding. Check public inverse programs, visible inverse
padding, uncorrected faults, local syntax, and the statistical-overlap barrier.
Boundary cases include constant history/error counts and explicit versus
succinct group representation. Verdicts are keep/reject/inconclusive for
research directions, never security certification.
