# Q14 internal review, 2026-12-19

**Keep the conditional reduction.** I obtain (14.2)-(14.4) and the
final price. No rate or algebra correction found. The open part remains
[Q14](../vanishing-cover.md):274-299 for the **new** templates: negligible
honest f0 and uniform o(1) total variation at the specified joint scope.
This is not a new premise. The only computational inputs used here are
Q9's stated independent comparisons, treated as black boxes. No external
result, general cover or NCT conclusion is certified here.

## Exposure and order

**Checked, Q14:109-196.** Fix the public layout and a subset U of size
r<=t. The first r nonconstant evaluation columns have determinant a
Vandermonde determinant times the product of the r nonzero points.
Hence exposed shares are product uniform even given the constants,
including the garbling seed. Interpolate the *multilinear lift* before
applying the binary linear projection: degree <=d1 t<P, and at zero
the result lies in the binary subfield. Pair masks cancel on every tape.

The exposure law gives **all Y tables in the selected square**, but
private inputs only for U there. Sample a shared incident seed only
once per unordered pair and row, including when both ends are exposed.
On the hidden vertices replace just a spanning tree's edge strings.
Neither endpoint's private seed record is then required: supply the
same challenge string at both ends. Tree incidence is a bijection onto
zero-XOR tuples by leaf elimination, including the empty tree on one
vertex. Thus conditional on the other data, hidden outputs are uniform
with XOR equal to F plus the exposed output XOR. Discard hidden shares
at this point, **before** changing the garbling coin array. Its challenge
need not supply the seed. With uniform coins the equal-function laws
agree by Q9 section 3. Forward and reverse cost at most 2 B P eps_u.

**Checked, Q14:54-77,198-242.** Freeze all party inputs on one endpoint,
not the weak tapes. Independent issuer randomness across parties gives
a tensor product even though inputs share edges and polynomial coins.
The norm of a tensor of signed differences is the product of its mass
norms, each <=2 delta. Delta must hold for fixed input vectors uniformly;
averaging over fresh Q12 coins is fine, averaging over correlated party
inputs before taking powers is not. Charge the discarded tail on both
sides. For a retained U expand to actual laws; replace C0 by S only
outside U at cost <=P beta on each side.

**Average back over the inputs before invoking (14.3).** This test has
the inputs to run B0 or C0 on U, and runs S elsewhere from each party's
Y and its unselected rows. It cannot hardwire a selected hidden input,
retain a private old-list check or use an active spelling in this step.
Generate unselected rows with their joint sharing law, independently
of the changed square. This yields exactly 2 P alpha + 2 D_t +
A_t (2 P beta + gamma). No signed sampling is needed.

Since t+1=ceil(n/d1), for positive delta eventually

    log2 D_t <= n + (n/d1) log2(2 delta) = -omega(n).

Zero delta gives zero tail. Even arbitrarily slow uniform vanishing
works for fixed d1. A_t<=3^n=N^log2(3), and J, q0 and the other losses
are polynomial in N. Use one enlarged nonuniform budget covering each
fixed term and its complete postprocessing, not one advice table over
input tapes. Neither a fixed constant TV nor a computational middle
gap yields this tail estimate.

## Parameters and cost

**Checked, Q14:33-41,81-107,142-152,244-332.** Choose the original
inner composition and d first, then m,k,u, then the longer fixed outer
composition and d1. Its stretch exponent >2048(d+1) gives log2 output
length >2b eventually even after rounding m. Only t and outer template
constants need d1; it never resets m. The party vector has
O(log n)(2^o(n)+u)+O(nu)<k=u^8 bits eventually. Use the same public
leaf indices across rows for a given party and column, not an address
multiplexer. Fixed-degree field operations and balanced mask parity
fit O(log n) depth. Pad to common inner tree shape for decoding.
M'=M poly(n)<=2^(2b) eventually, so original inner locality still
suffices; heavy coordinates plus party bits and k variables fit 3k.

Q12's joint switch must retain A0,W,V,G or compare the complete outputs
after the map. Only R needs correctness. With eta<=J f0 the two honest
fallback charges are <=2P eta per call, outside the signed expansion.
Use M' samples and fresh per-party dictionaries throughout. The line
cost with M' is multiplied by polynomial inner decoding, P=n parties,
and 2^o(n) outer specialization/decoding copies, not by A_t. Thus
xi=1/(8192(d+1)) still permits Q14:330 padding and full five-state
verification on all addresses, including direct fallback and the
finite table convention.
