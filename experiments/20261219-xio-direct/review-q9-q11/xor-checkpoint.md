# Q48-Q49 audit checkpoint, 20 December 2026

**Keep, conditional.** [December B](../plan.md). The revised (49.0)
targets the Q48 table H0(key)+mode A, so the two inputs being compared
have *identical fixed tables*. This resolves the issue with a naive
expansion over repeated sharings of one garbling: telescope repetitions
before using the signed expansion, charging 3^P, not 3^(PL).
The small-set exposure and large-set conditional sampling arguments
check out. The supplied labeled keys, not just public columns, must
be present in each weak comparison.

Extension: iterate the equality compiler down to constant party count,
charging suffix estimates of accuracy 2^(-3P_i) at inner levels only.
For averaged public inputs, share the public coefficient columns by
polynomials of complementary degree at the last level. See
[proof](xor.md). No experiments, no construction presumed.
