# Q89 checkpoint: two distinct simulations

20 December 2026. [Q89](../two-column-shift.md), [December B](../plan.md).
Internal constructive proof audit only. Target: the full encoded records
for two equal Boolean tables (not bit recovery or the NCT handoff).
All ordinary terms below are the explicit conditional inputs of Q89.

* Sections 2-3: the source incidence of each row is linear in both
  tags with coefficients P A_g and Q A_g. The remaining factors,
  including the destination at a one-leaf root, use independently
  generated data. The plaintext columns depend on P,Q and the common
  public matrices, not t or b. At the product switch the offset
  must be inserted into both the second tag and all its source uses.
  Nothing at this stage needs an unencoded challenge label.
* Section 4 starts on the actual programmed law, with the short
  coefficients back. At fixed coefficients the map (P,Q) -> (W,alpha_a)
  has determinant 1 per coordinate, even at b_a=t=0. Other rows
  use only W. For unencoded row data the changes in the two column
  centers are (-t e_a(j), e_a(j)). Conditional on all but the boxes,
  the joint cost is bounded by the stated sum over j. Pay this
  only at either end of the unencoded comparison, not in its middle.
* The simulator there receives the selected row's public matrices,
  inner bit strings and raw outer labels, not its secret. Compute
  qhat using the common truth table; its definition is total even
  for inconsistent row data. Reconstruct the other rows from the
  same public matrices and encode only after this postprocessing.
  The simulated columns need not be independent of that row.

No blocking error found so far. The lift guarantee is not exact.
Next: check explicit rates and a change of publication addressing
the column contribution without assuming an additional comparison.
