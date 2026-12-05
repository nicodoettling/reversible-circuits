# Coordinator claim ledger

Status refers to the exact scoped statement, not security certification.
Evidence is relative to this directory unless a URL or other path is given.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| History search is equivalent to inversion of its sampler map | proved previously | Frozen relation and tagged negligible truncation | ../20261204-rewrite-history-attack/formalization.md | Coordinator re-read both reductions | Retain H as the OWF input, not a proved OWF |
| H is secure, including its nonuniform upgrade | conjectured / unresolved | Respectively uniform H or stronger H_nu | Prior attack report; report.md Section 1 | Adverse finite recovery counts retained | No secure parameters |
| Common-law epsilon mixing gives at most 2 epsilon description distinguishing advantage | proved | Same endpoint, common law, every supported start, independent fresh walk coins | roles/compiler/report.md Sections 1–2 | Coordinator triangle-inequality argument with auxiliary conditioning | Keep scoped implication |
| Boolean equivalence lifts to equality on every reversible wire state | proved | Common workspace dimensions; NCT, dirty flag and borrowed bit | roles/compiler/report.md Section 3; check_compiler.py | Coordinator cancellation proof and 6,160 exhaustive finite checks | Promote elementary compiler lemma |
| Broad local equivalent-description hiding gives Boolean iO | conditional | M_R covers all canonical lifts with polynomial padding/time | report.md Sections 2–3 | Coordinator checked exact equivalence and evaluator initialization | Label a strong new assumption |
| Some useful growing compact schedule satisfies M_R | conjectured | Chosen pairs, auxiliary data, compact complexity, required class coverage | report.md Section 2 | Identity-only, component and exponential-domain exclusions checked | First unproved local-mixing target |
| H gives watermarked signing capabilities | conditional | H in uniform PPT model; published OWF reductions | Goyal et al. Corollary 3.12; roles/watermark/report.md | Coordinator checked theorem text and signing-capability game | Keep direct application |
| H_nu plus nonparallelizing languages gives weak time-lock puzzles | conditional | Explicit nonuniform upgrade and NP_eta; polynomial minimum delay | Bitansky et al. Theorems 3.10–3.11; roles/delay/report.md | Coordinator checked weak generation work/depth and Definition 3.6 | Keep; no cheap sequential sender |
| H_nu plus broad M_R and NP_eta gives succinct time-lock puzzles | conditional | All three named inputs; all-circuit coverage via canonical lift | Bitansky et al. Theorems 3.4/3.7; report.md Section 4 | Independent-role gap resolved by coordinator compiler review | Keep composition, not a local-path lower bound |
| Our ordinary OWF plus M_R instantiates the checked PRF watermark theorem | unresolved | Checked route additionally requires injective OWFs | Cohen et al. Theorems 5.4/6.1; roles/watermark/report.md | Coordinator read exact injectivity and lunch-time restrictions | Do not omit extra assumption |
| A single hidden query trigger suffices for approximate unremovability | refuted at query-only extraction scope | Attacker may erase inverse-polynomial fraction of outputs | report.md Section 5 | Coordinator rederived random-subcube hit probability delta | Retain negative; no blanket code-aware impossibility |
| A common-fiber mixer preserves a syntax-only mark | refuted at fixed-key common-law scope | Two mark distributions have negligible TV distance | report.md Section 5 | Binary testing bound (1+delta)/2 | Semantic planting required for this route |
| Fast mixing or a long rewrite trajectory implies no parallel shortcut | refuted inference | No additional sequential premise | roles/delay/report.md | Direct independent-coordinate sampling and affine powering counterexamples | Keep sequentiality separate |

Finite checks are deterministic implementation checks, not asymptotic proof
by enumeration. The general compiler proof is algebraic. No sampler code was
changed, no new cryptographic attack benchmark run, and no manuscript theorem
or project-level mixing status upgraded.
