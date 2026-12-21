# Weighted discovery checkpoint

21 December 2026 on 146675c with the experiment delta.
[Q163 audit](q163-audit.md): keep the conditional transfer
at u>=T^(-1/20) by the strict five-label carry schedule.

Separate deterministic question for [Q158](../load-bands.md).
The following work uses no random input law or secret setup.
Pool one signed partial permutation list per dyadic a, with
total weight <=K/a and mean absolute load <=K a. Require a
unit **sum** of true signals over pools and small wrong
signals separately within each pool. No individual row is
assigned a public cap. A dense pool draws one piece; a sparse
pool activates independently at scale D K a, paying for the
rare overloaded and conflicted rows. A second conjugation
selects the first successful pool without repeating that
test per occurrence. [Transport](pooled-transport.md) gives
price 2^o(n) (L+1) D^2 K^2 plus repairs.

[Discovery](pooled-search.md): linear pricing on signed pools,
and an alternative table-only square-energy search. A score
on the graph of one word need only have cheap nested level
sets. The threshold expansion charges its RMS up to a
sqrt(n+1) factor. At the current price optimize the fitted
scores of **all** leaves of an adaptive matched tree at once,
or extract an actual word by a quadratic bound computed on
two synchronized trajectories. No load or score table is
printed. Every unrestricted short endpoint supplies the
existential witness to a successful price; the search is
not shown to discover such a witness for every price.

[Two-sided pooling](two-sided-pooling.md) adds two independently
programmable matched trees around one moving middle. Intersection
masses change with the path. Conditional quadratic prices and
one-leaf optimization work on dense interaction graphs without
a bag hypothesis. A further public observer can select a common
rare class before fitting, with no inverse-mass work. The
existence of a useful class remains open. See also the separate
[Q164 arithmetic review](q164-audit.md); no dependence on that
partial issuer is used for discovery.
