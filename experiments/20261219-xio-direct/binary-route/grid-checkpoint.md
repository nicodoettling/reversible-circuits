# Grid encoding checkpoint

20 December 2026. December B via [Q62](../grid-translation.md).
Constructive proof only. No change to the ordinary black-box premise.

**Candidate reduction.** Use one independent cell per j within a row
to supply the E raw garbling coins together. Scale the Q62 parameter
to fit; the bit cost is still 2^o(n). Use a fixed injective public
encoding that appends the degree <=3 binary features of the usual
representation. Each required monomial in extracted coins is a
linear form on that encoding. Split a prescribed form lambda between
public hashes a and a+lambda, using the same key at two different
calls. This is linear in the *new single-cell representation*, not in
independently sampled original coin bits.

**Pad connector.** For every payload hash a take two triangles of
calls with hashes a,h,a+h for a common independent h. Each triangle
has one shared pad key. Join copies at a and a+h by equal-hash pair
pads, and cyclically join the h ports across packets. Every call now
has two independent incident keys with its own single public hash.
The hash at any call is uniform. The triangle has exact cancellation;
the comparison for unexposed pads needs only joint extraction of
two independent random linear forms at each triangle. Connectedness
then gives the required even-parity law. Check the context, raw
extraction, and parameter scaling in the final note. The short
publisher itself is not supplied by this reduction.
