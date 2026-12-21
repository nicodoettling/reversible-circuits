# Role 2 checkpoint: amplify an entire batch

20 December 2026. Base 146675c (direct work at 14fc7f8). Target
[December B](../plan.md), not the historical November identity goal.
Unrestricted problem unresolved. No new assumption.

The prior freeze-v2 proof in the location of the plan uses an excluded
step for the simultaneous key and ciphertext publication. I use neither
its theorem nor that implication. The approach here bypasses noisy
joint reading. It uses the independent Boolean generator interface in
[Q9](../common-affine.md), not a security game for an issuer.

**Direction.** Combine a batch as in [Q76](../independent-batches.md)
with a signed comparison as in [the one-key argument](../binary-route/paired-audit.md).
The latter explicitly leaves open what can be done without a public
setup independent of its inputs. Randomize **every** slot independently
by polynomial sharing before issuing a vertex, place the logical target
at a fresh random physical slot, and treat one whole batch, including
the other programs, as a single signed record. Given several independent
records at nonincident vertices one can interpolate the share inputs
of all the slots, not just of the target. Exposed vertices, edge seeds
and every other output must still be included at the assembly step.

**To check.** Amplify from constants without taking products of
superpolynomial total signed mass. Count the cost of the general
batch bank, including both slot-dependent choices and address scans.
At any accuracy fallback, the compiler has the entire original list
but a simulator lacks exactly one entry: replacing that one fallback
cannot require all companion rows to pass. Need an actual small
issuer, not just a sufficient comparison or a formula for the
unprotected read. See the accompanying report for terminal scope.
