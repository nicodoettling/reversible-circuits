# Q92 checkpoint: generating a compressed pad around one block

20 December 2026. [Q92](../rounded-offset.md), [December B](../plan.md).
Internal positive comparison only. No obstruction found in (92.2)
or (92.4): first reconstruct the shared pads from the supplied
uniform block, retaining every induced dependency. Change every
block of just one row; reindex the independent b_c and that row's
x_ic jointly. No other b_c use outside the offsets survives then.

**New construction in progress.** Use instead one common d by
(k+d ell) uniform matrix H at the source, k=d ell+4n^2.
Append just its ordinary noisy labels per row. For each local
t draw a k-column r of 2^(n^2)-boxes and a d ell-bit column c.
Let R_t^T=H(r;c) and synthesize the pad labels by the same
linear combination. This enlarges the lift only to
2^(2 n^2+O(log n)).

For comparison generation around supplied uniform pad targets
generate H=(B,G-B S) with B uniform and S fair bits; G is the
binary gadget. Draw r0 in the indicated boxes. For target R_t
put c=bits(R_t^T-B r0), r=r0+S c. Then H(r;c)=R_t^T exactly.
For independent uniform supplied targets, c is independent
uniform given all earlier coins. Translating all r boxes back
and replacing the generated H by uniform are cheap in joint TV.
This only uses a freshly generated public representation; the
matrix in the issuer challenge is never inverted. Next check
the full-context comparisons, row/column lookup costs and the
result with the task at L=J.
