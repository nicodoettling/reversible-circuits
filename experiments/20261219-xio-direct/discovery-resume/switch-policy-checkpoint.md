# Raw pair switch search checkpoint

21 December 2026 on 146675c with the direct drafts.
[Q183](../slice-pairs.md), [December B](../plan.md).
Positive table synthesis only. Unrestricted coverage open.

Use the original word only to guarantee feasibility of a
joint flow problem. Open each possible letter into binary
switches, optionally controlled by a short projection of
the other wires. Retain the joint trajectory of the two
members of each scored pair. A setting shared by two
members at the same switch cannot be sampled twice.

For any common policy on the switches, exact calculation
of both terminal probabilities and successive fixing of
all the settings take polynomial time in N. To choose a
policy use the flows of successful pair paths: project
their decisions onto the common switch settings and
account for the lost correlations by local relative
entropy. This can ignore settings not read on a path.
The issue is whether one can systematically get the
loss small enough on enough pairs, while also paying for
the particular rivals. Feasibility alone is not that
bound. The policy need not remain a literal short source.
