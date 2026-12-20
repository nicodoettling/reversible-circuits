# Q112 union compiler: checkpoint

20 December 2026. December B, deterministic compilation from the N
known records. No tests or external assumptions.

The useful reduction seems to be to print the **whole union** of
a bounded-degree bipartite graph, not to choose one of its perfect
matchings. Split off a constant number c of bits on each side.
For each fixed pair of these prefixes, route edges as records on
the same n wires, replacing those bits by a local port number at
each end. Try all input and output ports by affine changes of the
printed word. This requires only constant list size. I am checking
the load, distinct-name and endpoint-rank details using
binary-route/row-route Sections 3-5.

A second step is table-only selection of the relation itself:
for each constant-size projection of the output and each pattern,
use all simple functions vanishing on the actual records having that
pattern. A witness that a pattern is forbidden is enough; there is
no need to interpolate the full output bit or know the order of
the choices. A bounded list allows an isolating projection for each
answer. The missing generality is to justify coverage of this
procedure or a broader reader for every short endpoint.
