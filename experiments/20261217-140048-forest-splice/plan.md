# A walk on a forest of circuit connections

2026-12-17, start at f6918c46e048339aa330fb67e978da69df5bcb6e
with the prior Sections 37 and 38 local changes retained. Target the
uniform law on all ordered words in transpositions, fixed even length,
identity endpoint and rightmost-first convention. Seek a combinatorial
model with visible circuit structure and no ranking of complete words.

Use the Section 36 marked-graph conversion only to connect smaller
closed diagrams through a new wire. Draw disjoint doubled edges
directly from common wire and time orders. The remaining subcircuits
are represented by rooted trees with even groups of time slots and
a descendant tag at each slot. Try to prove the forest identity with
two ancestral orders by counting, and derive local changes of orders,
tags, ports and division of a wire bundle. Test the cost of reconnecting
many components without resampling the rest of the circuit.

The crucial issues are exact stationary weights, reuse of shuffles
after re-partitioning, whether disconnected circuits are reachable,
whether every control can be updated in logarithmic bit work, whether
unseen choices cause dependencies, and the previous isolated-pair
obstruction. Compare literal words through N=4,m=6, both the forest and
conditional generation laws, explicit rewiring examples and tiny
transition weights. Include at least seeds 71, 991 and 1543 whenever
sampling. Keep readout and initialization costs separate.

## Additional direct test

Before closing the study, isolate the six-wire connection as a
standalone gate operation. Fold isolated pairs into one active cycle
and unfold it. Test for ambiguous reverse histories, including crossings,
an empty intermediate cycle, multiple eligible components, and missing
unused labels. Check all nontrivial transition weights against their
reverses on complete small fibers up to (6,6), and label acceptance
losses for sparse inputs. This test has no marked-graph dependency.
