# Third checkpoint

Use the graph of evolving cycles. It has ordered trivalent split and
join vertices, N unit sources and sinks, and a choice of one of w
marks on an internal edge of flow w. Order both siblings. Decorate by
a bit flow from the source N to sink N. There are 2^g choices for a
connected identity where g=m/2-N+1. The marked edges form a path
between the special leaves and disjoint cycles. On the lower side each
hold is a bivalent vertex with one marked and one ordinary edge. The
marked subgraph has paths pairing the holds and unmarked components
are forbidden. After matching powers of two for ordering there should
be a factor sqrt(2) per hold.

Keep the ordinary subgraph. At a marked vertex with ordinary incoming
flow a or outgoing flow b, the marked edges represent a quadratic
boson current. Commuting a source a past an adjacent sink b yields
positive terms, a single vertex of charge a-b with multiplicity a+b,
or a double-edge scalar at a=b. The distinguished unit path is a
highest-weight state of weight one. Its vacuum counterpart has linear
terms weighted by sqrt(2). Seek a direct positive correspondence by
commuting adjacent unlike charges in polynomial time. Critical issue
is preserving connectivity when a zero charge becomes a scalar.
