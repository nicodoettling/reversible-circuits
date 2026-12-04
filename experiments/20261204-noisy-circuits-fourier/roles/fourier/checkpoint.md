# Fourier connection: halfway checkpoint

Status: analytical audit; no sampler changed and no new hardness theorem claimed.

The user means ordinary fast Fourier transform / butterfly operations. The exact
connections are basis change for linear Boolean circuits and Fourier analysis of
noise. Hurwitz rewrites preserve the product of adjacent gate labels; an FFT
butterfly combines numerical coefficients. In an abelian group Hurwitz reduces
to swapping factors, which already rules out a generic identification with FFT.

Proved directly: for the normalized Boolean Walsh matrix H and the permutation
matrix U_A of an invertible binary linear map, H U_A H = U_(A^-T). Thus a CNOT
reverses control and target in the Walsh basis. NOT becomes a diagonal phase;
Toffoli becomes a non-permutation operator. Fourier diagonalization concerns
endpoint convolution, not automatically the heat-bath chain on words.

For b=A s+e with independent Bernoulli(eta) error coordinates and uniform s,
the Fourier coefficient at h is 1[A^T h=0](1-2eta)^wt(h). Consequently an
efficiently found dual check of logarithmic weight already breaks negligible
distinguishability at constant eta<1/2. For A=B[I;0] with B a depth-d public
two-wire linear network, a row of B^-1 corresponding to a padded zero is such a
check of weight at most 2^d. This proves an attack on sufficiently shallow
encoders, not on all logarithmic-depth butterfly networks.

Primary sources checked: Blum--Kalai--Wasserman (2003), sections 1.1 and 3;
Levieil--Fouque (2006), sections 2 and 3 (especially their explicit use of the
Walsh transform for the final search). The report will distinguish noise bias
after XORing independent original samples from potentially correlated reuse.

Remaining work: assemble proofs, exact conventions and boundary cases, and a
short source-linked report; leave security of any new structured ensemble open.
