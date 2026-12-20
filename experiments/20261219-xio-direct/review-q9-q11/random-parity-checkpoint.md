# Q116 independent audit: checkpoint

20 December 2026. December B as in ../plan.md, same-wire positive NCT,
rightmost first. Scope: the implication in ../random-parity.md, not the
existence of its response algorithm.

* Sections 1-3: no blocking error found. Fix a node history and a training
  transcript ending just before a fresh trial. Its w is then fixed. For
  fixed phi and one address, M+e_i is uniform and the translated ignored
  suffix is independent uniform. Thus expected correctness with the true
  reference depends only on u. This is a marginal identity, not independence
  conditional on the child being viable. First take the unrestricted
  expectation, then subtract the entire probability of nonviability. After
  revealing the trial, only child coins need remain fresh for the subsequent
  success estimate.
* (116.4) charges T errors of child formulas per node, not J T: each child
  is evaluated once per address, by a bijection. The gate recurrence uses
  the same placement of the child outside the slot XOR.
* Clarify that child exhaustion discards that trial, not the entire parent;
  materializing a trial array does not expose future coins in the training
  filtration. Checking the printed counts is deterministic on the table.
* Next: check the whole-record switch and the printed exponents, and look
  for a simpler random-query interface.
