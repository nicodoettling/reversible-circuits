# Q95 midpoint: group by short suffix action

20 December 2026. [Q95](../row-certificates.md), [December B](../plan.md).
Internal Boolean reasoning. No obstruction found in Sections 1-3.
The guards have to use the actual row addresses. The shared
calculation must be a fixed circuit above parameter and data
lookups; its checks are composed with the chosen target's inverse
address map before expanding any column slots.

**Improvement.** For s requests to one known J-entry table F,
split off t low bits. At each corrected prefix p group the rows by
the low t bits y of their shift. For each y test by a disjoint
scan the requesting rows of this type and the corrected prefix.
AND that predicate with one literal lookup F(p,x+y) on the t low
column bits x, with y fixed. Sum by XOR. Across all y the guards
scan only s rows per p, and at most 2^t tables of 2^t entries are
needed. Price poly(n) J (s/2^t+2^t), giving poly(n) J sqrt(s)
in Q95. No polynomial truncation is needed.

The same calculation permits <=2^(c t) possible suffix functions
per prefix at price poly(n) J (s/2^t+2^(c t)), provided fixed-map
prefix tests and each suffix equality are cheap. In one slot with
M requesting addresses and r references, use one t throughout:
poly(n) J (M/2^t+r 2^(c t)), even when M>J. Next check oriented
compositions, unbalanced rows and an explicit same-wire application
with many independent fiber maps.
