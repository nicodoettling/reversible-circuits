# Role 2 checkpoint: single-record comparison

146675c with direct drafts. [Contract](../plan.md),
[product reservoir](product-reservoir.md) Sections 3, 5 and 7.
**Partial; no viable complete comparison yet.** The one-column
implementation is useful quantitatively. The unresolved comparison
is not an assumption. No investigation of underlying premises.

* Real has no helper and starts fully populated. Print just
  Bsum=sum b_j mod q with one residue per address. The issued
  coefficients are canonical representatives of forward witnesses.
  A reduction at i uses the other witnesses and the unit on Bsum
  to reproduce exactly the same representatives. The simulator
  may produce b_i without any corresponding witness. This is a
  statement about a whole output, not merely about rounded bits.
  Use product-reservoir (7),(8), not linearity of the section.
* The concrete genuine b_i=Delta Y_i-u_i v_i has its witness (5).
  The direct proof costs 2 Ebox(n1,B0) plus the unpaid replacement
  of both auxiliary offsets with the aggregate product present.
  Equation (9) is a stronger sufficient comparison than needed.
  No calculation here establishes it. The comparison sees both
  inputs of the containing experiment.
* With -Z0 added to b_i on both branches the whole single-record
  comparison costs at most 2 Ebox(n1,B0)+tau by (11), including
  the resulting b_i. The genuine witness then only represents
  b_i+Z0. Printing Z0 as a compensating column is not justified
  in that coupling. A proof for this padded version would need a
  genuinely short joint representation or a different assembly.
* The group budget remains 1/(128*2^100) in the signed transfer,
  not a permissible final word gap. Exact input and tape bounds,
  ordinary parameters, scalar costs and conditional upper losses
  are as in product-reservoir Sections 1 and 6. No conclusion for
  unrestricted comparison B.

Next: work with the actual single-record output and freedom to
choose its public list and the address calculation together. In
particular do not insist that the comparison supply individual
outer products or openings of an ordinary response.
