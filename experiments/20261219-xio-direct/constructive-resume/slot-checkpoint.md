# Role 2 checkpoint: Q182 slot

Reviewed Q182 Sections 3-5 against Q121 Sections 1-4,
Q130 Section 1 and Q24 Section 1. No blocking issue found.
The controlled pile operation must be conjugated with the
entire reversible computation (including its initial NOTs)
before taking the localization commutator. It is not necessary
to preserve the dirty slot during a partial computation.

New approach: a deterministic binary decision DAG, possibly
with shared tails, gets a single counter for unfolded path
prefixes. In topological order process all live prefixes at a
vertex as one interval; split by the predicate with a conditional
move and reassemble live intervals by unconditional rotations.
Target space log(number of syntactic paths), not a stack of
node names, and price additive in the graph. I am checking
how to find such representations from the Q121 table, without
being given a short spelling. See slot-dag.md.
