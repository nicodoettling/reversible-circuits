# Q182 discovery checkpoint: learning a routed table

21 December 2026 on 146675c with the direct drafts. [Q182](
../phase-labels.md), [Q121](../universal-graph.md). Positive
table construction only, [December B](../plan.md). No change
to the question law. No all-input score theorem yet.

Split a question into R rows and C columns, both about sqrt(H).
Try different table-derived coordinate systems for the columns.
A hidden partition can use G much smaller than R shared charts,
its own unknown signed lookup on each chart, and an independently
programmed short routing of each row to chart bins. Neither
memberships, lookups, programs, nor the G charts are given.

For signed residuals, route one actual row as a candidate lookup
and try matching all rows to it. Within any true chart the sum
of these pair scores is exactly a squared norm. Greedy selection
of G candidates competes with the best G for this step. When
each bin gets at most L inputs in each row, normalization by L
is enough. This loses a factor L but can be repeated at a price
polynomial in L, even for exponential L with a small exponent.

Maintain a clipped integer walk towards the answer. Also allow
a step towards zero if the sign of the walk is overconfident.
When both improvements are small, the sign competes within an
additive error with the best hidden reader, not merely its
squared score. Both step maps are monotone. Trace a threshold
backwards, remembering only the first time its preimage becomes
constant. This gives reversible evaluation in the fixed slot
with logarithmic space in the number of rounds.

The open points are the connection from the full spelling promise
to a good latent routing, and the expense of masking high loads
anew at every round for arbitrary maps. A small chart menu is
not the same as a small menu of *joint* row assignments.
