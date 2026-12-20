# Unit phase: signed cancellation checkpoint

20 December 2026. [Q91](../unit-phase.md), [December B](../plan.md).

For a Q56-style last call with uniform A,y,u and mode a, give
the issuer just A and the leading bit column b=top(y). Suppose
only mode zero has positive sine correlation against Au, and
make no utility demand in mode one. Within a fixed leading-bit
cell use the next two bits of y_i to multiply the returned sign
in expectation by

    (1, 1-sqrt(2), 1-sqrt(2), 1).

The polynomial with these coefficients vanishes at exp(pi i/4);
consequently the mean signed first harmonic of y_i is zero even
given b. No independence of the issued sign from b is needed.
The multiplier has positive mean 1-1/sqrt(2), transferring
ordinary utility. Dyadic approximation suffices.

The comparison then involves independent uniform keys u,u' and
the one bit top(A(u-u')) per row, up to the negligible cost of
dropping the outer box at the bit boundaries. Checking the
two initial step sizes of Q91 and the constant-gap recursion
with polynomial dimension. No full short issuer claimed.
