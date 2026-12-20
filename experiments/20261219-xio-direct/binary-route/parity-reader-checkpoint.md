# Q83 checkpoint

20 December 2026. [Q83](../parity-reader.md), comparison B.
Internal constructive proof audit, no primitive assessment.

* Width repair: [plain-iid](../review-q9-q11/plain-iid.md) as
  written uses k^2+2k+1 columns for X, before W. Either increase
  the Q83 root width by one, or delete tensor position (1,1)
  from F, adding its coefficient to the first linear coefficient
  since a_1^2=a_1. Keep the final zero column and its coefficient
  one. Then X loses one column, and the good-rank kernel still
  has dimension k. This preserves the given Q83 leaf width.
* Sections 3 and 5 look consistent in the ideal laws. In Section 5
  the child label does not include the parent or the lifts. Draw
  incident context afresh for every conditional estimate. In
  Section 3 the public coins must also be simulated if the
  implementation shows them rather than just their outcomes.
* Proposed extension: first concentrate the leaf with one lift
  and a majority omitting marked trials, without splitting at that
  layer. Then use only three repetitions per share. This should
  give a sufficient gap proportional to (1-2c) tau^2 instead of
  the fourth power of (1-2c) tau. Checking constants and price.
