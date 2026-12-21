# Coupled fan checkpoint

21 December 2026 on 146675c with direct drafts. [Q221
audit](q221-audit.md), [two-name blocks](two-name-refresh.md),
[Q220](../arc-balls.md).

Instead of charging a conflict to each pair of crossing arcs,
consider a center arc crossing arbitrarily many nested mirrors.
On the two sides of the center take the zero-center baselines
and allow a whole cube of noncrossing free changes. The active
constraint on each side is a single conjugation, not a condition
on its entire intervening product. A finite-state path counter
on marker images therefore counts that side and samples it
uniformly. Pick the orientation with probability proportional
to the count times the size of the opposite free cube, then
draw both sides. No small chance of a good dormant word enters.

This is exact for an arbitrary number of changes crossing a
double swap. The full T is not a double swap. The point now
is whether the marker count can be replaced by a coupled
calculation using the supplied trajectory, or several such
stars can be joined without taking all image products. This
is a forward construction only; no experiments or assumptions.
