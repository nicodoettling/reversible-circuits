# Opposite matching: path-adaptive program search

21 December 2026 on 146675c with direct drafts.
[Two fibers](two-fiber.md), [Q205](../unlabeled-pairs.md),
[proof](path-gram.md). Positive construction, no premise.

Use the actual unlabeled opposite pairs, a polynomial-size
path representation of a family of candidate words on all
n wires, and a final arbitrary bank-controlled sign. Instead
of fitting one sign table to the average matching, fit a
different vector table on every path jointly, in a linear
space of path functions. The tables must have a common
squared length **at each path**, possibly zero on most
paths. All these conditions are linear in a Gram matrix
and can be imposed via fourth moments of the features.

The proposed extraction first selects a real path by
conditional means of a signed surplus. Only then round the
vector table, by a random projection and affine threshold
coins on the other wires. This separates exponentially
rare path mass from the score of the resulting literal.

The planted short spelling alone does not give a short
feature list certifying a useful surplus. The next issue
is whether the adaptive table and the freedom in the path
distribution suffice to build such features. No all-panel
claim.

[Opposite pencil](opposite-pencil.md) pursues this directly
for the required laws. Penalizing the mean permits real
unbounded tables in the search, hence a single generalized
eigenvalue calculation per trial family. Refitting contiguous
sections with scattered restrictions changes the automata
themselves, with one additional joint solve allowed to exceed
the retained width. At a stop, no depth-p tree of such
replacements gives a high ratio. The full promise supplies
a width-one response of ratio 1/2, but the proof does not
connect it to these local and joint searches.
