# One-bit feedback cuts: checkpoint

20 December 2026. [Recursive cut](recursive-cut.md), [December B](../plan.md).
Use an address x and payload y, with free steps y += F(x) for
arbitrary tables, counting only x_i += y_j. Together these simulate
all NCT gates with constant counted cost by wire exchanges. If the
address observations on the records are specified at every cut,
the entire remaining synthesis is linear: prescribe the addressed
payload bit at each read, and the final displacement of every bit.
No agreement on the supplied tables themselves is needed.

Next check canonicalization on small intervals, and the stage at
which one can discard intermediate payload labels without invalidating
the other child. The latter requires a joint argument: agreeing only
on the address at one cut does not by itself identify the two
permutations at that cut. No unrestricted overlap claim yet.
