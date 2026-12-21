# Checkpoint: ordinary menus, parallel bits, smooth rivals

21 December 2026 on 146675c with direct drafts.
[Q112](../list-reduction.md), [trajectory](../binary-route/trajectory.md),
[sparse triple](../binary-route/fold.md), [contract](../plan.md).

Instead of walking P along a long path, ask for a menu on
**one ordinary permutation** packing t=O(log q) independent
linear output bits at shifted inputs. On a slice with many
available label bits, the sparse triple construction of
binary-route/fold Section 4 permits this in polynomial source
length for q=poly(n): duplicate the conditional triple for
each previous accumulator value. The other labels need not
be correct. The full actual permutation, including errors,
is common to equivalent source spellings.

For any distribution on true versus false pairs with
address density at most 1/p relative to uniform, pack t
independent examples. A uniformly randomized choice of the
two labels at each example hits a q-list with probability
at most q (3/4)^t after random linear projections. True
labels hit except for the uniform miss fraction times p^(-t).
Switch one position. Implement the others by rejection
sampling on blocks with common shifts, varying the low
shift with the queried slot so that every other example
depends only on the high block. This gives a cheap vote
with advantage of order p^(t-1)/t on that distribution.

Next: account for the actual printed tests, smooth boosting
and exact assembly. For now the useful p is N^(-Omega(1/t)).
This would improve the intermediate polynomial-path rate,
but does not meet the constant-exponent objective when q
grows. No unconditional source of menus.
