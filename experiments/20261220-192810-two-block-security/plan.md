# Two-block variance and Assumption B

Created 20 December 2026 at 19:28 UTC. Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d, five earlier untracked 20 December notes present. This is a standalone positive security proof project.

## Target

The full public view of Section 53, Assumption B, on all ordinary positive Toffolis. Products act rightmost first. Even n at least 26, M = 2 n^4 + 5, w = M−3, T = M³. Initial word iid uniform, independent uniform marked start I. Hold with probability half and otherwise redraw a uniform nonwrapping window of four uniformly at its old product, including self. Compare the joint endpoints and I to the law with one compulsory initial redraw at I. Classical polynomial-size nonuniform circuits with a stretched-exponential error target. No noise. No changes to the underlying sampler.

## Obligations

- Prove a sufficient two-block inequality for computational scores on paths, with a precise error recurrence, quantifiers and constants. Keep an unrestricted statistical argument separate from the computational requirement. Check admissibility of honest continuations and stationary averaging when the initial word is public.
- Identify exactly what follows from stationarity. Prove a comparison for a separate, fully solvable kernel and retain all qualifications.
- Prove a native-kernel bound for interactions on well-separated window representatives, including exact schedule probabilities and what rank information may be public. Quantify a secure restricted view independently of any circuit assumption. This does not justify the original game unless the whole input view is retained.
- Compare constants with the required precision. Do not equate bounds for restricted observations with proofs of full security.

## Verification

Run python3 -B check.py > results.jsonl. Use deterministic standard-library arithmetic and exhaustive finite inputs for martingale and operator identities, schematic projections, independent first contacts, and rank averaging. Exercise endpoints, singleton digits, holds and coincident draws. Include a small all-state native gate check. Report statuses, dependencies and raw counts. No cryptographic attacks or searches for distinguishers.
