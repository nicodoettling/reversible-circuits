# Aggregate columns: checkpoint

20 December 2026. [December B](../plan.md), [Q9](../common-affine.md).
Only constructive publication from the supplied data.

Work in binary, using the deterministic part of
[paired columns](paired-columns.md). For a public light dependency
index v, all ordinary first-order correction terms have support in
its public incidence set S_v. They have the form e_iv times a
polynomial of degree at most d-1 in the base row variables with
public address coefficients. Put *all* these columns in the global
dictionary before quotienting, not a separate quotient on each
overlapping S_v. This costs <=w (3k+1)^(d-1) extra rows. It removes
all single hits from the ordinary residual, on every tape.

The original independent pad can use dimension k^2, so its noise
also has rate 1/k. Alternatively use Q9's local generator on a
second independently sampled noisy seed for the pad, with the same
incidence lift on both sides. Check full simulation and price; do
not assume residuals on the two sides coincide. In particular a
per-column estimate alone is not simultaneous equality of laws.
