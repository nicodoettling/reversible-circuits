# Checkpoint

Completed exhaustive n=3 and n=4 word enumeration through length 5.
For n=3, relation span has rank 10/12, leaving length parity and semantic
Toffoli sign. For n=4, lengths 2..4 already give rank 27/28; length 5 leaves
only total-length parity. The 27-relation certificate passed an independent
checker on all 16 inputs (432 pairwise equality checks).

This negative attack result extends to every n>=4: restrict any putative
additive GF(2) gate-weight invariant to each four-wire subset. The certificate
forces its weights constant within the subset; overlapping subsets force
one global constant. Via gg<->hh length-2 moves, the same argument rules out
nontrivial additive gate-count invariants with values in any abelian group.

Exact full endpoint-fiber graph enumeration on n=2,m=8 gives 24 components
for 24 endpoints: no disconnected fibers. n=3,m=6 enumeration is running.
No claim of polynomial mixing or successful hiding follows from these tests.
