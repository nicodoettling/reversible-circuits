# Statistical attack plan

Started 2026-12-04 10:34 UTC. Parent pass minimum end: 10:53:34 UTC.

Frozen target: public n^3-gate type-uniform NCT circuit U, uniform secret of
k=floor(n/4) bits padded with zeros, iid output Bernoulli(1/16) errors;
compare y=U(s,0)+e to uniform n bits. Products/evaluation follow core.py.

Test raw output Fourier coefficients of degrees 1, 2, and sampled degree 3;
select a signed top feature using training real-vs-null data and measure it on
independent holdout. Test inverse-U coordinates, inverse suffix weight and
exact suffix-zero membership. Separate the finite-n zero-error mass
(15/16)^n from possible additional signal. Broaden to suffix-weight tails,
nearest public training codewords and selected multiple-feature scores if
time permits. No numpy/scipy/solver assumptions; bit-sliced stdlib arithmetic.

Independent circuit and sample seeds; identity, shallow, noiseless controls;
uniform-vs-uniform placebo. Use n=24,32,48,64,96,128 where feasible. Every run
records wall time, all seeds, code fingerprint and full parameters. Training
selection does not authorize an uncorrected multiple-feature claim on holdout.

Finite empirical signals are not an asymptotic break. In particular known
inverse exact-membership advantage at least (15/16)^n is exponentially small
and small secret spaces give finite codebook bias. No installs/shared edits.
