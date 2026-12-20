# Q46-Q47 amplification checkpoint, 20 December 2026

**Keep for proof.** [December B](../plan.md), [alternating duals](rectangular.md).
Split each coordinate and each slot coefficient additively. Make one
cell per matrix coordinate and share tuple. Under a right transvection
targeting a from b, the changes are in column a's vector shares and
column b's coefficient shares, never both in the same cell. Couple
with one common selector per share index r: toggle vector share r by
c v_b and coefficient share r by c B_a. Their changes sum to zero
in group r. Pair the individual summands between cells using fresh
canceling edge masks with their own public columns, programmed for this
change. Left is the transpose rule. Each affected invocation then uses
one selector only. Conditional on the common data the parity mixture
difference factors exactly, unlike a general signed expansion.

To check: retain the common parity choice across all incident
publications while controlling its dimension cost; reprogram all
columns without unused seeds; separate ordinary accuracy from overlap.
No weak algorithm is presumed. No experiments.
