# Q215 checkpoint: use the spelling at the accumulator steps

Role 2, 146675c with direct drafts. [Q215](../xor-slice.md),
[scope](../table-only-scope.md). Separate pending report finished
in [inside-priorities](inside-priorities.md): the priority change
can occur once per row **inside** the frame proof, not with
private priority seeds still needed. That transfer still needs
the bottom publication, and does not supply a cover here.

[Current proof](adaptive-xor.md). I get a constructive partial
result **using the reusable polynomial-source interpretation of
the cover**, not simply a menu already supplied for P. No new
premise is proposed. For a fixed polynomial number of updates,
the auxiliary queries are actual polynomial-length spellings.
One changes a random accumulator bit by a random linear form
of the source at a shifted address. The other accumulator bits
enter the address. This last dependence is essential for writing
linearly many check bits at polynomial private price. Each update
uses one sparse triple on the active slice rather than separate
actions for all the preceding check values.

Even with q=2^(2e) alternatives, random fair replacements at a
fraction p0 of addresses smooth the label distribution after
O(e^2/p0) steps. This uses contraction of pair averaging on a
cube; a fixed-mask rank calculation would not work. A clipped
vote over **row masses** then selects actual P outputs off a
fraction p0+2^(-7e), for arbitrary fixed inverse polynomial p0
in n. No q is lost on this error term. Including the printed
selection, this gives a compared low-label check word at a
slightly reduced saving, with a precise bias on Q215's actual
uniform seed law.

Two gaps remain. The procedure uses covers on the polynomially
enlarged sources, not just the original cover. More importantly
its guaranteed bias is not enough for K=2^(8e+O(log n)).
The direct check needs error O(e/K) even to get twice blind by
this estimate. The schedule for that error is no longer of
polynomial length in n. No unrestricted comparison is claimed.
