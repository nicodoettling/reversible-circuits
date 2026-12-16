# Second checkpoint

Consider N sheets on the left and N-1 sheets on the right, with a seam
between letters. Left letters are swaps, right letters are swaps and
holds naming one of the N-1 labels. Match any collection of whole cycles
of the two products with cyclic identifications. Every connected component
of the glued graph has to contain a positive even number of defects among
the marked left sheet, the right holds, and all unmatched cycles. Give each
component a bit. Use sign (-1)^(unmatched right cycles + holds). At the
two ends all signs are positive. They encode connected identities with an
initial mark and the positive decorated recurrence respectively.

Ordinary all-matched gates cross unchanged. On the other branches erase the
gate and if mixed, also remove the affected matching of cycles. In the
base graph all components have positive even numbers of defects except
one odd O. Write x,y for its numbers of unmatched left and right labels,
z=x-y. For every other E use x_E,y_E,z_E. Commands are pairs within
one side (including right singleton holds) versus pairs from opposite
sides. Opposite pairs correspond to a mixed gate splitting the larger
cycle to match the smaller, or a new equally matched cycle with a hold.
A pair must touch O. Cross-component pairs merge components, losing
one bit. After doubling, the count difference is exactly

    2 (binom(x,2) + binom(y,2) + y - x y) + sum_E z z_E = 0

because the total imbalance is one. This produces a local signed pairing
and a proof of equality without symmetric-function machinery. Need check
cycle matching orientation and all boundary cancellations. Critical open
step: choose the local pairing to bound the number of reflections, or
otherwise exploit the diagram for fast mixing.
