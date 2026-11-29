# Exact-version review v1

Reviewed r3 `hyperplane-obstruction-proof-v1.md`, SHA256
`d3076913006bd28c9edf69582e952096cd57807a32c3268df780d75f65c06577`.
This is correlated same-model review, not independent statistical certification.

## R3 proof and finite calculation alignment

No invalid step was found. The essential chain is: Hurwitz transport restricts
to a bijection of the hyperplane cut; rank-two refresh keeps both new images in
the original endpoint image span; if both new endpoint images stay in U then
the inverse transport also keeps every interior image in U. Conversely any new
endpoint outside U forces exit. Thus exact boundary flow is obtained from the
ordinary adjacent-pair conditional distribution. This justifies the exact flow
calculation in `check_v1.py`, which does not enumerate entire words.

The adjacent-pair completion formula uses cyclic rotation of product-I words;
this is a counting bijection, not a change to the noncyclic Markov kernel.
The symmetric even-step endpoint probability is maximal at identity by
Cauchy-Schwarz. Return-ratio log convexity is correctly oriented: a_j/a_(j-1)
increases, hence r_j=a_(j-1)/a_j decreases, giving r_j^j<=1/a_j. The eigenvalue1
provides a_j>=1/|H_U| even if the restricted alphabet does not generate H_U.
There is no adaptive-product inference and no unproved mixing input.

Finally, conjugation symmetry makes the first image uniform, proving cut mass
below1/2; positivity follows from an even repeated gate. The indicator Rayleigh
quotient therefore applies even if global K is reducible. The d32,m128 bound
is at admitted parameters and our exact integer check is aligned with it.
The script checks the sharper radical expression against1/4096; the author's
coarser power-of-two inequality further gives1/8192. Neither calculation is a
GL32 finite-state enumeration.

## Additional actual-start observation (new, pending fresh review)

For exact F1 and m=4d, d>=3, define B={words with image-span dimension<d}.
Then

    Pr[F1 in B]
      <= (2^d-1) ((2^(d-1)-1)/(2^d-1))^(2d-6)
      < 2^(6-d).

Proof: the iid prefix has length L=4d-(2d+6)=2d-6 and independent uniform
nonzero image vectors. Every proper image span is contained in a hyperplane.
There are2^d-1 hyperplanes, and each contains2^(d-1)-1 nonzero vectors.
Apply the union bound. Completion and doubled padding only append gates and
cannot shrink the image span. Conjugation applies one invertible map to all
image vectors and rotation only permutes them, so neither changes its rank.
For L>0 the hyperplane inclusion probability is strictly below2^-L; for L=0
(d3), the union expression is7<8, so the final strict inequality also holds.

This is a bound on the exact initialization, not its later dynamics. It does
not prove fast mixing and does not estimate stationary mass of B. It shows why
the worst-case hyperplane trap does not by itself establish failure of the
frozen-start sampler. Strict initialization is outside this statement unless
its separately proved coupling error is added. No finite experiment is needed
for this elementary union bound; boundary d3 is handled above.
