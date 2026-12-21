# Target-dependent pricing checkpoint

21 December 2026, 146675c with the experiment delta.
[Q143 audit](q143-audit.md), [Q142 audit](q142-audit.md).
The moment method can keep all the second moments of a fixed
pilot. This does not solve the question of *which paths to
keep*. Q143 Section 6 applies even if the later signed fit is
perfectly adaptive. The new proposal is to take the target
linear price into the recursion **before any pruning**.

At remaining length t maintain an outer polytope of suffix
matrices. Ask if the price can be high there. If not, stop
that subproblem. If so, try the genuine first-gate choices;
move their effect onto the price in the dual action. After
all fail, a low upper bound on this price is a valid new
inequality at length t. It is shared across every prefix
that later asks about that length. This is not a marginal
solution pretending to be a program: a positive answer
always has an actual path. No search over signs at each layer.

Use thresholds increasing very slightly with length. A
completed failure that was not already certified must cut
a feasible matrix off by the threshold increment. At the root
the true endpoint is in the convex hull, so complete failure
is impossible. Need bounds on repeated new cuts at a given
length, not on all paths in the full recursion tree. A naive
packing argument lives in dimension about N^2 and does not
suffice. Seek a sharper adaptive pruning theorem or a way of
using many separated failed cuts positively.

**Recorded outcome.** [The capped search](adaptive-price.md)
gives actual Q142 experiments or a certified sequence at one
length, including a bounded weak feasibility implementation.
[Exact overlay](adaptive-overlay.md) gives unconditional
target-dependent signals at a larger scale than fixed-point
conditioning and removes concentrated signed prices. The
[checks](adaptive-results.json) exercise only the local claims.
The missing bound on certified cuts for diffuse prices is
unresolved; these notes do not prove unrestricted comparison B.
