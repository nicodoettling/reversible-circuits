# Nonlinear benchmark and enrichment audit

Coordinator transcription of the worker's final analytic report. No worker
execution or filesystem inspection is claimed; no separate halfway file
was produced.

**Verdict: exact restricted benchmark; enriched universal candidate has
proved local escapes but unresolved global connectivity.**

Fredkin gates with one fixed common control and arbitrary pairs of data
wires give a faithful S_(n-1) action. Their identity-word fibers, uniform
laws, and heat-bath kernels are literally those of all transpositions on
n-1 labels. Three NCT gates implement one Fredkin, with the displayed
CNOT-Toffoli-CNOT formula. This model is nonlinear and noncommuting but
does not generate A_(2^n). Its source degree parameter is n-1, not 2^n.

The worker independently audited the full three-wire alphabet's universal
no-isolated-state proof, including disjoint supports, exactly one idle,
and two idle cases. A shared NOT gives a legal two-gate refactorization
on the original supports. Every m>=2 word has a distinct neighbor, but
there can still be multiple nontrivial components.

The group identification is S_8 at n=3 and A_(2^n) at n>=4, using the
NCT synthesis input. The constant implementation cost does not preserve
the original NCT uniform word law. No spin-sector connectivity or mixing
bound follows from the local escape theorem.
