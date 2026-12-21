# Checkpoint: overlapping parity sums for the middle coefficients

2026-12-20, 146675c. [Contract and target](plan.md). Work in progress;
no claim on all short sources.

Split the k row coordinates of a fixed Q121 question in half. Use
binary coefficients c(S) of the row answer f, with c(S) the parity of
f on the coordinate face supported on S. If T is contained in S,
first sum out all coordinates in T. The remaining lookup for c(S)
is a coefficient of the smaller aggregate. This is a parity of
precisely the original weighted records with those row tests deleted.

Group the S on **each half separately** by one contained T, chosen
offline by a covering of uniform subsets. Keep only the assigned
members of each group. Now Cartesian products of groups tile the
coefficient matrix with no overlaps. Factor each tile over F2 and
print products of two sums of monomials, paying for the sizes of
the two groups rather than fitting a new table on all addresses.

If translation rank of f is r, summing out t bits gives translation
rank at most r/2^t: each difference on its current translation space
squares to zero. A tile rank is bounded by the latter rank, since
coefficient extraction factors into independent row and column sums.
At middle weight 1/2, trying cores of density 1/3 suggests a rank
threshold near H^0.60, versus H^0.50 for one balanced matrix. More
importantly the individual aggregate ranks can be tested even with
no useful global rank. Still to check: full price, parameter slack,
scope of coverage, and whether the local condition can be weakened.
