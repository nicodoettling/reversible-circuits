# Public signals without a trace: checkpoint

2026-12-20, role 1 at 146675c. Q135 Section 1 with the exact
draft dimensions. The following search is aimed at arbitrary P.
No claim yet that the resulting parameter is small on all short
spellings.

Write X(a,x) for the *whole J-bit row*, splitting u into s state
bits a and the other raw bits x. A vertex is any public table of
this shape, not an alleged intermediate. Include all restrictions
of x (repeated over the fixed variables), zero and X. An edge
A -> B may permute a and XOR an arbitrary J-bit vector for each
a, controlled by any one subset H of x. For each fixed x_H match
the lists of A and B suffix tables over the other x coordinates.
The best XOR on a pair is the most common vector difference.
Minimum-cost perfect matching finds the best edge. Path errors
add on *whole rows* since the state at every stage remains a
permutation for each fixed x, starting uniformly. No J loss.
Edge prices 2^(s+|H|) exclude the J multiplier for a given mask:
compute the dot product with that mask *before* printing.

Hidden-state argument to check: for a layered permutation plus
payload accumulator, at each cut set all forgotten controls to a
single anchor assignment. The executed prefix is then only a
renaming and vector shift depending on the still-shared controls.
Thus restrictions of the final answer itself replace all hidden
suffixes. Even an approximate hidden representation should cost
at most two uses of each restricted error, with good anchors by
averaging. The algorithm need not know the order, overlaps, hidden
state names, phases, good anchors or original program. Look for an
arbitrary short path, not necessarily through monotone restrictions.

Compare directly with (U) in q135-unmasked.md: a path to zero
with row error e gives p>=1-e, even at e_vector=0. Need to check
the actual dirty input word price for the raw and masked versions
and whether a useful route exists at the Q135 exponent. Only the
last implication from unrestricted shortness is missing in this
strategy; do not assume it.
