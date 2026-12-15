# Algebra role: independent audit of the rigidity obstruction

Status: final analytic report transcribed by the coordinator. Worker tools
were unavailable; no independent numerical run or halfway file is claimed.

**Verdict: promote the scoped fixed-length obstruction after exact checks.**

The role initially pursued a presentation-group route to a two-component
theorem. It did not establish the needed length-preserving normalization.
After receiving the path argument it independently audited the following:

1. Full dependency propagates through the single shared wire because the
   two new inputs and the tail inputs are disjoint.
2. The 2r+1 cone bound is structural. Equality forces all r competing gates
   to participate, each adding exactly two wires, so gates using fresh
   ambient wires or smaller supports are also ruled out.
3. Root-output saturation fixes h_1. At each subsequent position, the two
   exposed outputs force two support wires; root and suffix saturation
   force the third into the unique intersection of prefix and tail unions.
4. With supports fixed, cancellation leaves only a permutation of their
   one-wire intersection, hence an I/NOT gauge.
5. These complements preserve the full-dependence hypothesis, making the
   invariant valid after arbitrarily many heat-bath updates.

The role also proved the exact component size 2^(m-1): pair updates choose
each internal gauge independently, and equality of successive word entries
forces equality of the gauge bits. It confirmed the cyclic-window boundary
k=L-1 and both proposed fully dependent gates.

The presentation investigation supplied an auxiliary perfectness observation
but no fixed-length classification. That observation is not used as a proof
input or promoted in the main ledger: even a complete abstract presentation
would not override the explicit no-growth obstruction. The user conjecture
is decided by the circuit argument itself.

No uniform logarithmic-window polynomial-length order estimate was supplied.
The fixed-b assumption in the length conclusion is essential to the stated
proof and remains explicit in the final report.
