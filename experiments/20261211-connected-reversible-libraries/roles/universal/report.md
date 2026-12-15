# Universal-alphabet audit

Coordinator transcription of the worker's final analytic report. No worker
execution or filesystem inspection is claimed; no separate halfway file
was produced.

**Verdict: promote the no-isolated-state lemma, leave connectivity open.**

For the alphabet of all permutations supported on at most three wires,
including I, every adjacent pair has a nontrivial refactorization. On a
shared wire choose NOT X and use (g,h)->(gX,Xh). Both new gates remain
inside their original supports. Disjoint gates commute; one idle can swap
with the other gate, and II can become XX. This proves no isolated words
at any endpoint for m>=2. It does not bound the number of nonsingleton
components.

The alphabet contains NCT and is even on n>=4 wires, so the checked NCT
synthesis theorem identifies its generated group as A_(2^n). Every atom
has constant NCT cost since S_8 is fixed. These expressiveness facts do
not transfer uniform-fiber connectivity by themselves.

The old CNOT-cycle family also admits immediate creation of an idle:
two adjacent path gates use three wires, so replace (g,h) by (gh,I).
The ordinary Toffoli family has the shared-wire pair escape above.

The worker supplied the precise unresolved idle-creation lemma used in
proof.md: every identity word with no idle must be able to reach an idle
using bounded equal-length windows. Parking that idle at the boundary
then gives an induction. Neither this lemma, a constant-component theorem,
nor a counterexample for the enriched alphabet was proved.
