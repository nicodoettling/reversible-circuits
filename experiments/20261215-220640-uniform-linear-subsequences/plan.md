# Uniform identity subsequences at linear length

Research started 2026-12-15 21:57 UTC, code work at 22:06 UTC, commit
c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b with the preceding 47 changed
files preserved. The primary target for each fixed host H is uniform on
its increasing m-position sets whose transpositions multiply to identity,
counting repeated spellings separately. Analyze performance for uniform
identity hosts of even length M=N^2 m or N^3 m and positive even m=Theta(N).
Rightmost-first products on N explicit labels. No local Markov kernel.

Test an arbitrary-order position proposal. A right Hurwitz passage exposes
a chosen physical letter without changing it. The residual host is
conjugated on one side. A second such passage acts on a fresh short
identity word, using a reverse substitution of a duplicate pair to bound
each possible emitted gate. Match equal emissions and correct the product
of local normalizers. Compare the exact target with clipping on a fixed
host before averaging. Track the cost of the short word separately.

Risks include an incorrect inverse or orientation, conditioning on a
particular witness, reweighting by the number of physical orders, charging
a large table to the wrong rare event and assuming scalar counts supply a
decoder. Enumerate small words and all tiny compatible choices, compare
against an independent witness count and complete distribution, check
boundary cases, and run fixed seeds on both host schedules. Distinguish
exact, approximate, conditional and empirical statements.

Further target from the proposal analysis. Certify the envelope for every
fixed host by grouping consecutive selected ranks, processing the positions
inside each group in arbitrary order, and summing upper bounds over the
delimiters. Use ordinary endpoint probabilities from the cycle recurrence
for this version. Budget the rare exact fallback separately. Test the
certified algorithm against complete tiny host laws before claiming it.
