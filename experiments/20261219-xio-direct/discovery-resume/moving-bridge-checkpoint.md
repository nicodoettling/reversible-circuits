# Checkpoint: flat frontier and moving bridges

21 December 2026 on 146675c with direct drafts.
[Q217](../marker-bath.md), [spatial issuer](spatial-issuer.md).

Use one letter for each prefix interval and each suffix
interval of the ordered high rows. Pass a single double swap
across the interface between two conjugates, the completed
part under V and the unfinished part under W. In the proof
the only moments with an empty part are the two end states.
The alphabet is closed for the needed conjugations even when
W,V are unexpanded earlier trials. This gives 4m+O(1) slots,
no poly(n) alphabet expansion between rounds, hence Theta(n)
wraps before Q185. It suffices to get o(1) rather than an
inverse power of N for one round.

For comparison, one can charge only actual evolving lines:
given a final [0,1] test, the predicted final value is a
bounded martingale on any coupled line evolving with the right
conditional kernel. The sum of conditional variances is <=1/4
per line even if recruited at an adaptive time. Thus one may
recruit new intermediaries, lose all the starting edges and
use different bridges every round. The remaining issue is
bounding the cost of enough moving paths; no full permutation
entropy or worst-component gap is needed by this argument.
