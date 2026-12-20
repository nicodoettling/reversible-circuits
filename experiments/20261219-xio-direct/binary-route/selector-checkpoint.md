# Exact selector checkpoint

20 December 2026. Target [Q76](../independent-batches.md).
**Constructive step:** two ordinary binary masked rows suffice
for an exact empty/singleton selector with negligible comparison
of the public setup. Use total width 2k and the ordinary comparison
at width k. One can insist on no errors on any prior set of <=k
coordinates: condition the top k secret coordinates by solving a
fresh full-row-rank random projection of the auxiliary coordinates,
and use the independent ordinary sample on the complement. Use
fresh matrices for the two factors. The second error is zero on
the first support, the marked bit is forced in both, and
r/sqrt(k)=o(k) gives negligible truncation loss. No existing
hidden operands are needed. Will specify the conditional generator
and its proof precisely in the final note.

The public setup does not include the two selector keys. Those
are private, as in [shares](shares.md); the computation still
needs joint protection with the seed change.
