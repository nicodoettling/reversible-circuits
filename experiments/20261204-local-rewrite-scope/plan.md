# Local-rewrite assumption: scope correction

Date: 2026-12-04. Starting commit: `374412dfd1ede8920b5275d210316f06997bbc91`.

Objective: respond to the objection that the noisy public encoder assumption
does not concern the project's local circuit moves. Define description-level
decision and search tasks, audit elementary exclusions, and keep their
security unresolved. This is a conceptual audit, not a new security benchmark
or a continuation of the encoder attack pass.

Target laws: two public iid palindrome seeds followed by the same specified
compact NCT local kernel; separately, the palindrome-source law after T
updates, optionally corrupted in at most t gate positions. Neither target is
silently identified with global uniform identity words.

Workers own `roles/decision` and `roles/search`, each with checkpoint and final
report. The coordinator audits the proofs, records a claim ledger, and checks
the smallest decisive algebraic cases. No external theorem is newly invoked.

Failure modes: semantic randomness substituted for description hiding;
arbitrary equivalent seeds in different components; untouched gate leakage;
confusing original-history recovery with any-witness search; permitting noise
tapes with unrestricted corruption; inferring hardness from slow mixing;
importing polynomial-in-N transposition results as polynomial-in-n compact
circuit results.

Deterministic check: `python3 -B experiments/20261204-local-rewrite-scope/check_paths.py`.
It checks the explicit palindrome connection, not a Markov sampler or security.
Parameters and Python version are recorded in `results.json`; no randomness
or nonstandard dependencies are used.
