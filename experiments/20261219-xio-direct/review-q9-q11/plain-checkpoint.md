# Q82 checkpoint: single iid matrix, independent errors

20 December 2026. **Keep, conditional construction**, [December B](../plan.md).
Taking the proposed two complementary matrices of Q82 as a starting
point, the offset decomposition can be removed entirely if the new
task uses iid binary errors, rather than one point per square.
Only [Q8](../sparse-transfer.md) Section 1's ordinary comparison at
the **base width** is needed internally. The protected switch is
still a construction task, not a premise.

* Four slots, two using each matrix. At each address proposed
  by any of the four original error tapes, split the correction
  uniformly among four bits with that parity. At other addresses
  split as zeros. Every leg individually has a fair bit on a
  proposal, even at fixed base data. No truncation.
* Use four independent cycle masks with ordinary iid base noise
  everywhere. The error on one leg has iid rate
  (1-(1-p)^4 (1-2p)^2)/2, p the original rate. There is no
  occupancy test, deletion, or missing endpoint. Conditional
  sampling at a supplied leg only reweights 16 base error
  patterns and two adjacent mask bits locally; it does not
  condition a decision sample on its noise.
* Use one common iid M by k0 matrix for these masks and an
  independent iid M by (k0^2+k0+n^2) matrix per marginal
  coset draw. The issuer sees one concatenated iid matrix.
  Programming a marked share uses ordinary noise plus an
  independent translation. Given the common coset the two
  tensor masks are iid; two copies each give a fourth-power
  gain by Jensen. Rank failure can be paid unconditionally.

Next: full conditional draw, telescopes, literal price and
the remaining protected step in [plain-iid.md](plain-iid.md).
The older plain.md is unrelated and unchanged.
