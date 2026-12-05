# Frozen public local-rewrite code: finite attack plan

Target: planted joint law `(R,Y)` from the 2026-12-04 frozen definition,
compared with the identical public-program marginal and an independent uniform
gate list. Products act rightmost first. Distinct positive-control NCT alphabet;
`m=2*n*n`, `T=m*m`, `t=m//16`. Each independent program has half-lazy steps,
uniform lengths 2,3,4,5 and uniform nonwrapping window; offsets use exactly
`b=n+ceil(log2(T))+ceil(log2(d**5))+40` random bits. Local operations cyclically
shift rank in the full lexicographically sorted same-product fiber.

This is a finite cryptanalysis experiment, not an asymptotic security test.
Use n=4 and n=5 if resources permit. The full truth-table backend costs
exponentially in n. Examine public literal syntax, evaluated endpoint, and the
public inverse applied to the noisy word. Select simple threshold tests on a
training split and freeze them before independent fixed-seed heldout splits.
Retain all features and sample/program seeds, including negative findings.

Validation: independently enumerate n=2 fibers, check sampled n=4/n=5 fiber
contents, verify encoder/inverse round trips, confirm all clean endpoints are
identity. Expected failure modes include finite semantic leakage at small noise
counts and residual syntax/palindrome structure after inverse damage spreads.
No result at fixed n proves or disproves the growing security conjecture.

Extension requested by coordinator after the first finite signals: independent
confirmation batches retain all original training-frozen thresholds and add
40,000,000 to seed bases. A small n=6 pilot uses 8 training pairs and two
16-pair test batches, omitting public-inverse features to limit cost. A separate
32-trial n=4/n=5 and 16-trial n=6 diagnostic records every parity-changing
local move, enabling exact reconstruction of signed global odd-count changes.
