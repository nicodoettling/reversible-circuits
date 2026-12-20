# Q76 independent batch audit

20 December 2026. **Keep, conditional** on the unimplemented
[Q76](../independent-batches.md) Real/Sim task and the separate
ordinary inputs of the [array handoff](../binary-route/array.md)
(A) and [outer](outer.md). [December B](../plan.md), N=2^n,
same-wire positive NCT, rightmost first. No blocking issue found.
This is a proof check, not an assessment of those inputs.

## Laws and scheduling

* **Q76:70-88.** The scoring test gets the actual designated key
  and slot. The sign range costs a factor two. After simulation,
  the last stream occurs only via H, so replacing it gives a
  uniform column independent of the companions and the slot.
  The coefficient is for the mean over the slot, not the
  mean conditional on that slot being any particular value.
* **90-128.** log G=2 lambda b+o(n) fits even I=J/2 eventually.
  For fixed t,w a row occurs at the unique k=y-t x modulo S.
  Pairs sharing a batch have distinct x. A second meeting would
  give a nonzero multiple of S strictly smaller than S in
  absolute value. No primality or unit difference is needed.
  Across w the same groups can meet again at the same t; this
  does not affect a single row. All draws inside one batch are
  independent before conditioning on maps or success. This
  includes the guard, name and trial links because they use
  different groups and the schedule ignores the values. The
  smallest cyclic boundary T=2 also has distinct neighbors for
  an individual coordinate-link call.
* **132-158.** Change one whole row and reverse to Real before
  changing the next. At each challenge the designated slot fixes
  the cyclic shift, not any key value. Match every supplied tuple
  to its draw variables in that order; these variables are
  disjoint in this batch. Complete all remaining draws and use
  those same supplied values at every other incidence, across w
  and in the other already simulated target columns. The public
  representative choices are downstream. Thus no r-fold loss
  from fixing a slot. After the L switches the only uses of the
  target's private variables are the H tables. Replace each
  independent variable once, respecting aliases. Mixed rows
  need not be a valid whole source. The Q75 coupling fixes the
  full target columns, including unchosen and unguarded positions,
  not just the addressed answers. No need to compute private
  bank coins from a challenge. The displayed a_* and 2 I a_*
  follow.
* **160-198.** For accuracy transfer only a row's semantic decoder
  failure from its own selected slots and group tables. Ignore
  other representatives, public seeds not used as tables in this
  event, and all nonincident outputs. This justifies the extra
  F K eta: q seeds have no remaining key incidence here. Conditional
  on the target's draws, companion groups are disjoint across the
  L batches, so their ordered tuples are iid even for a fixed
  set of shifts. Now integrate the shifts, which are independent
  and uniform, **not fixed as advice in this marginal**. Conditional
  on the target H columns the row's signs therefore have the
  same f_m and independent samples. This is compatible with
  arbitrary within-batch correlation. Then integrate the target
  masks and q as in Q75, without conditioning on trial success.
  Coverage is charged per group, labels per row, D once; these
  are union bounds. Neither unconditional slot symmetry nor
  independence between the errors of different rows is needed.

## Physical placement

* **Q76:202-235.** For a fixed t every row selects one slot of
  one batch. At an instruction, split by option, branch and A5
  value, using the published cyclic shift to build the row
  flags. A row is tested once per alternative by a disjoint
  point list filtered by the pins. O(I) points for a global
  alternative and O(r) for a batch alternative suffice. Charge
  the latter over I/r batches. A public q flag is separate,
  one J-sized lookup per group per occurrence before subpower
  factors. All fixed-product tests are on completed A5 words,
  not tests of a single state. Include constants or an identity
  convention for dummy positions in the option accounting.
* **237-273.** Fix pins and high chunk bits. Distinct defined
  names in that chunk have distinct low b' bits, including when
  free name bits are nonconsecutive. The free name bits can be
  put in any fixed wire order. Complete each partial bijection
  separately; empty subsets give no activation. If two surviving
  group controls agreed on the remaining row bits, they would
  agree on the pinned bits as well and be the same group.
  Hence the controlled changes implement one permutation on
  selectors tensored with identity on the target. For a path
  swap, controlling on the group uses row wires only, while its
  other controls and changed bit are distinct free column wires.
  A target bit is a legal dirty spare by A Section 4, including
  on the inverse pass when its value may have changed. The spare
  is restored to its value **on entry to that pass**. No evenness
  of a column permutation is needed. When b'=0 there is at most
  one assigned name per chunk per group and no address move.
* The common-address program is between the forward change and
  its inverse. Only this whole conjugate restores the original
  selectors and represents a Boolean cycle for the outer AND.
  Its test against the original subset is therefore legitimate
  by the whole-product commutator rule. Gate afterward, not by
  testing original bits inside the changed-address program. For
  missing names the verified semantic decoder must also use zero
  (Section 5), not treat the dummy address as an actual answer.
  No chosen original name can activate two chunks.
* **275-320.** M/2^b'=2^o(n) uses the o(n) bound on further
  pins. With I within a factor two of J, the global term saves
  (1-omega)b, the batch term (lambda-alpha)b and group operations
  (1-2 lambda)b, up to o(n). Tuning lambda=(1+alpha)/3 balances
  the last two, giving min(1-omega,(1-2 alpha)/3). These physical
  objects are sampled once before placement. A Section 5's large
  tag restrictions and affine substitutions are **before**
  scalar issuance, not additional pins. A Sections 4,6 then use
  O(1)+O(log(width))=o(n) pins, substituting them in the same
  object. During address moves the enlarged target is disjoint
  from all free selectors, even for temporary borrowed positions.
  Compile the prescribed triple by two placements on chosen
  points. The resulting controlled actions restore all other
  points, and the final assignments have disjoint supports.
  Raw verification on every unpinned address covers all these
  substitutions. Only endpoint fallback costs 2 rho; all later
  placement, copies, inverse and realized repair are common
  computation. Thus A2 and A3 at chi<tau/2 have the stated scope.

Next: improve the table-only translated construction, independently
of these batch assumptions.
