# After Q206: full old corrections at every cut

21 December 2026 on 146675c with direct drafts.
[Q206](../corrected-tests.md), [opposite pencil](opposite-pencil.md),
[proof](overflow-refit.md). Positive construction only.

Write P for projection on **all** old zeros I, R=1-P,
D for multiplication by S^k, Y=R1. Before trying to store
a new compact function g, use the two-output linear map

    Lg=(Rg-RDPg, Rg).

It charges the actual part RDPg escaping I, not an upper
bound on the size of Pg. Indeed R(1-D)g is the first
output minus RDRg. Either Rg gives the Q206 ratio exit
or this last term has norm at most tau^k ||Rg||. Thus
correlation of Lg with (Y,0) gives a progress test. A
reserve-only subtraction misses the ability to cancel
across the boundary terms.

For prefix space times **the entire suffix**, optimize
the new ratio exactly. It is enough to project a small
space of known matrix products into the proposed domain;
the other directions add cost and no response. This
permits solving afresh for the whole rest of the word at
every cut, rather than truncating the same Y repeatedly.
The same fit can be used in the moving-window search.
No prior representation of the unknown solution is needed.
The missing bound is on the cumulative loss of this fit
or a way to turn an earlier temporary fit into a stored
one when many later reductions fail.
