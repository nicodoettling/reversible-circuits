# Q160 and tree enlargement checkpoint

21 December 2026 on 146675c with the experiment delta.
[Q160 audit](q160-audit.md): keep Sections 1 and 2;
round the estimated CDF in the optional uniform variant.
The note also proves a bounded uniform recursive coin
for the inverse rank law using geometric proposals on
fresh lists of marks. No estimation or advice is needed.

For the [tile problem](tile-morphisms.md) allow an
arbitrary global D, and one arbitrary extra batch U.
Enlarge D to independent rowwise shifts in the span
of each row of D's tiles. Use a binary tree on the W
rows. At a node take the sum of these row spans below
it. Encode the quotient at the root and the difference
of the parent and child projectors on each child. The
latter lives in the parent span and kills the child span,
so is both cheap to describe by generator coefficients
and invariant. The input factor rank bounds every such
matrix separately. The spans telescope to the leaf
quotients. Pass the original normalized read through
this tree if it fits. When two supplied lists differ
by U modulo D it necessarily fits: in the enlarged
quotient that read is the image of one of the two.
Otherwise the original factor image is already common.
Convert back with one canonical common correction.

The [proof](tree-envelope.md) counts generators and
literal reader copies, including U. No assumption on
column contents. The price depends on effective row
width; it does not yet fit the full global width of Q160.
