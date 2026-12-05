# Candidate role plan

Date: 2026-12-04. Repository commit: b96b214f636af3e865bf3eb3bbf44859205d1a13.
Python: 3.12.3. Analytic investigation; no stochastic experiment or new sampler.

The user requests a natural computational assumption tied to local circuit
rewrites, with full descriptions public. The task supersedes the older
mixing-only restriction in GOAL_SPEC.md for this run.

Inspect the existing random-public-palindrome seed-hiding game and bounded
any-history search assumption. Seek a useful precise refinement, not a
restatement of broad circuit obfuscation. Separately audit a random hidden-point
oracle scrambled by the same local kernel, including its OWF implication and
simple full-description attacks.

Use the existing compact NCT alphabet and half-lazy exact same-product kernel
with r in {2,3,4,5}. Products act rightmost first. Target laws are explicit
sampler laws, never an asserted global uniform fiber. Parameters and certificate
lengths must be explicit. The output is a proof or obstruction, not finite
security evidence.

Expected failure modes: an arbitrary certificate budget creates artificial
hardness; sampled-seed recovery is mistaken for any-witness recovery; a
computational seed-hiding property that may hold statistically is mistaken
for a source of cryptography; point-oracle implementation leaks the point via
syntax, length or parity; algebraic circuit techniques are incorrectly applied
outside the Boolean domain.
