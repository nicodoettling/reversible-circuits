# Halfway checkpoint: LPN circuit baseline

Status: a precise baseline and a useful fault-syndrome reformulation are available.

For `A in F_2^(r x k)`, the canonical NOT circuit `T_y(x)=x+y`, with
`y=As+e`, carries exactly the public information in an ordinary LPN sample.
There is an exact efficient conversion in both directions. The full circuit
description is safe to expose because it encodes only `y`, not the secret
factorization into selected column translations and noise.

More substantially, a public CNOT identity skeleton with designated hidden NOT
fault slots can realize any nonzero-column parity-check matrix `H`: conjugate
the single-wire NOT at slot `j` by a public linear map taking that wire vector
to column `H_j`. The net fault map is the canonical translation `T_(He)`.
For random full-rank `H`, distinguishing `(H,He)` from `(H,u)` is equivalent to
the full-rank generator-matrix version of decisional LPN by uniform coset
lifting. The original noisy gate list would reveal the fault locations and
must not be published; the full canonical endpoint circuit can be published.

Next: write exact reduction, parameter and identity-target limitations, noise
covariance under moves, and Toffoli non-extension. No sampler security claim is
being inferred from local mixing.
