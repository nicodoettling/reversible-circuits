# Local-gate role report

Coordinator summary of the worker's completed analytic audit.

Verdict: **promote the supplied A3 support-rigidity theorem**. The initial
closure objection is resolved: saturated dependency cones force each
alternative factor's exact ordered support, and intersecting support groups
classifies its only freedom as an I/NOT gauge on each connector. Complements
preserve full dependence, so the lemma applies after overlapping updates.

For n>=2b+2 and positive multiples m of M_b=2(b+1)ord(V), the graph has at
least binom(n,2b+2)+1 components. Every constructed rigid component has
2^(m-1) states. This requires an available move length >=2 (and enough
slots); a pair toggle embeds in any larger available window. No Spin
theorem or n>6b restriction is needed for this unlabelled component bound.
Taking a multiple of M_b near n gives linear compact length.

Boundary attempts: the dependency bound is tight at path lengths one and
two; length b is still a proper path. Limits: one-slot-only updates have
singleton components, wrapping windows alter the gauge boundary, semantic
gate labels must be deduplicated, and arbitrary idle padding is not covered.
This gives a polynomial lower bound in n, not an exponential lower bound
for the full A3 alphabet, and no global exact count.

The worker separately reviewed the new disjoint-Toffoli-module argument.
It accepted the slice-bijection step, unique-predecessor step, and closure
under all short replacements. Ordered assignments are not overcounted by
cycle rotation because the literal starting gate is retained. It therefore
independently accepted the (qd)! lower bound at m=qdr=Theta_b(n).

All review was analytic on supplied excerpts. No worker filesystem reads,
written artifacts, or numerical tests are asserted.
