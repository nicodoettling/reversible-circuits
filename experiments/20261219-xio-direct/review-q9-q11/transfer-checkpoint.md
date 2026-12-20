# Checkpoint: rank drop

20 December 2026. **Keep, no blocking issue found.** Proof review
of [rank-drop](../binary-route/rank-drop.md), in the stated
[December B](../plan.md) table model. No experiments. Q45 reviewed
separately. This is not a claim for arbitrary low-degree graphs.

* Section 2, few columns: echelon leading terms survive multiplication
  by disjoint extra variables. At equal original degree an overlapping
  lower term loses degree; otherwise the first differing index is
  preserved. Thus the disjoint-support count bounds the number of
  different addresses, not the number of rows. The parity at each
  address may be compiled from the known remaining records.
* Many columns: choosing designated variables by frequency gives the
  t/l fraction of independent columns. For j>=2 the restriction cost
  is <=alpha_j delta_j n^j/1600, leaving more than the required 1/16
  coefficient after the 1/12 bound. For j=1 there is no restriction
  cost. Prefix ranks must choose p rows first, then pivot columns
  on **those rows**. The nonpivot assignment is in complement order;
  for fixed z the resulting selected equations have a unique pivot
  completion. The membership check and rank flags, not this completion,
  enforce the desired row subset.
* On the low-rank subset, h evaluation rows suffice also for tuples:
  the kernel dimension on the full tuple space is t(S-h). The image
  bound h rho_j n is <=lambda_j n^j/4. Hence S-h>=3 delta_j
  n^(j-1)/64, stronger than required. The ceiling in p makes the
  strict pointwise bound valid even for integral rho_j n. At j=1
  a nonempty exception would have S=h=1, impossible.
* Sections 3-4: the price of earlier rank flags is only 2^o(n),
  since they are tested on the current candidate, not re-enumerated.
  The allowance e<=sigma n/8 plus 8201 theta n leaves the claimed
  slack. In the quadratic improvement .24-.125>1/9 and
  2(1/9-2.01/32)>1/12. Both affine savings delta/24 and the
  disjoint-pair saving .2 delta/4 exceed delta^2/32. The three
  distinct pair displacement vectors in the example are the three
  units; every two-pair support has nonzero XOR. Execute the tail
  update before changing the first bit. In the independent-block
  contrast the tensor basis argument indeed gives only O_d(n^(d-1))
  possible rank loss. Neither example requires a statement about
  unobserved data.
