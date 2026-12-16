# Logarithmic work on fixed-length bridges

Started 2026-12-16 22:00:35 UTC on local commit
08960f3f1381fe5248cd1397e5452f49a66a25e1.

## Target and model

Uniform ordered all-transposition words of prescribed length m and rightmost-first product g in S_N, including identity at every even m. Aim for worst-case polynomial mixing with a deterministic O(log(N+m)) bit budget per step on preallocated random-access memory, hence O(log N) for polynomial m. Separate the auxiliary state from its displayed word, count setup and space, and distinguish worst-case from expected work.

## Candidate

Keep a partition of the deck into groups with hidden internal assignments. A swap between groups can insert a member of the smaller into the larger. A tagged hold provides the missing insertion choice. Test whether a potential depending only on sorted group sizes upper bounds the lost factorials and permits sampling without an expensive fallback on rare records. Try to make the likelihood independent of the endpoint word. Complete a proposal with a bounded step clock and an in-place switch of the displayed buffer.

## Tests and failure modes

- Check potential inequalities on integer partitions with exact arithmetic, recording the worst cases. Verify the record and inverse on small degrees including ties and empty groups. Test every surviving history, including hold tags and incorrect swap counts.
- Exhaust S3 length four, S4 lengths four and six and smaller boundary inputs. Compare exact output probabilities including the normalization of every hold mask, and verify identity and support changes. Also test nonidentity products.
- Verify microstep invariance and mixing arguments separately. Check bias from runtime, invalid indices, auxiliary starting states and buffer switches. Use multiple seeds for code diagnostics and no empirical extrapolation.
- Investigate all-length guarantees and identify the first unresolved inequality. Retain failures, including any distinction between gates edited and computational work.

## Additional tests after the checkpoint

Check all sizes, including ties, against the new two-factor
supersolution. Test a flat rank interval with multiple encodings per
word. Check the uniform-output condition on the complete lifted state
and a non-lazy directed schedule with independent regeneration.
For the intermediate construction compare unrestricted and connected
counts to direct word enumeration for all endpoints through S4
length six. Test exact and deliberately padded profile cutoffs.
Determine the actual arithmetic cost in the address model separately
from the cost of the readable Python reference.
