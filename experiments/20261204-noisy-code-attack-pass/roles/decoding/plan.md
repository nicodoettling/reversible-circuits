# Decoding attack worker

Frozen target: public n^3-gate random NCT U, k=floor(n/4), received vector
U(s,0)+e with e iid Bernoulli(1/16); compare independent uniform vectors.
Full circuit description is exposed. Coordinates 0 through k-1 carry s.

First attack: enumerate the exact 2^k codebook using bit-sliced evaluation;
compute exact nearest codeword and distance. Select a distance threshold on
training real/null samples; assess it and secret recovery on fresh holdout
samples. Multiple independently sampled circuits and data seeds. Identity
control checks a regime with an efficient direct attack. This is exponential
enumeration and cannot establish a polynomial break.

Second attack: bounded-error inverse membership. Search all output errors of
weight <=b, invert each candidate received vector in bit-sliced batches, and
test the zero input suffix. For fixed b this is polynomial, but its coverage
under constant-rate noise is exponentially small asymptotically. Measure
small finite-n practicality and compare exactly with Binomial(n,1/16) tail.

Adaptation: explore sampled-codeword / projected-index candidate decoding and
quantify its exponential costs, or a more useful polynomial structure if one
emerges. All choices, seeds, circuit fingerprints, command lines and timings
must be recorded. No imports beyond the standard library and frozen core.

Worker starts 2026-12-04 10:34 UTC. Parent's combined dedicated pass runs at
least through 10:53:34 UTC unless a general efficient break is established.
