# Many local changes: checkpoint

20 December 2026. [Joint bases](joint-bases.md), [Q98](../slot-amplification.md).
Only forward generation on unrestricted raw formulas.

Use independent free blocks with a final ordinary block completing
the public column sum. In each free block take a fresh independent
source mask x_s for every row and compensate in evaluation with
the public offset X-x_s times that block's public column V_s.
The numerical comparison can then average over independent x_s;
the proof can retain x_s,V_s to simulate the offsets and final
block, while the actual program does not publish x_s.

Change a slot at the selected row to the gadget-tail label of
joint-bases (4). In its final bits use x_s G c_top plus independent
box noise directly, leaving its top contribution to V_s unchanged.
For *any* nonempty set of changes orient the top constraint at
the changed block with largest box. In that block the missing
quantity can be computed instead from the raw Y, the other
contributions and the public offsets. Make the box widths strictly
separated so that all preceding errors together are negligible
compared to the chosen box. In every other changed block the top
digits are free: G c_top is a fresh uniform public column, so the
bottom value is just an additional ordinary outgoing source label
after adjusting by the offset. Checking the resulting joint law,
the tensor step, and whether a partial estimator can suffice.
No single-block bound is assumed.
