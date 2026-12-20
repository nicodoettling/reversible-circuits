# Two local choice layers: checkpoint

20 December 2026. December B, deterministic table-only route through
Q110. Work only with the known permutation records and public families
of literal positive words. No tests or external assumptions.

Proposal format: apply one arbitrary independently chosen local
permutation per input block, a common arbitrary cheap middle word,
then another independent permutation per output block. Blocks may
scatter across many opposite blocks. Enumerate local options, not
joint assignments. For weighted true-versus-rival scores, count per
vertex the possible true hits for each option. If the total compatible
choice count per true record is at most m, pruning options lighter
than tau/4 times their vertex mass leaves O(m/tau) per vertex, and
abstaining at deleted choices loses at most tau/2 globally. Wrong
votes removed do not hurt. The surviving score is bilinear over
the two vertex sets. I will check a deterministic rounding argument
for signed sparse rectangular scores, then the Q110 literal selector
and exponent budget. Coverage for arbitrary short endpoints is not
yet shown.
