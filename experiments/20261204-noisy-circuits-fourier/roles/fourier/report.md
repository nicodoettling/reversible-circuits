# Fourier and butterfly connection audit

Verdict: **keep as an analytic and attack framework**. A generic identification
of local same-product rewrites with FFT butterflies is **refuted**. Exact
connections exist for Boolean linear circuits, endpoint convolution, and LPN
correlation attacks. None proves hardness of a new compact-circuit ensemble.

This is a proof-oriented report. No sampler was implemented or changed; no
Monte Carlo evidence or new cryptographic security estimate is used. All
elementary formulas below have direct proofs. Literature claims are restricted
to the two primary sources specified at the end.

## 1. Models, interface and what a move acts on

Products of group elements act rightmost first. The project's transposition
word is `(t_1,...,t_m)` with product `t_1...t_m`. A Hurwitz move is

\[
 (a,b)\longmapsto (b,b^{-1}ab),\qquad
 b(b^{-1}ab)=ab.
\]

It acts on **gate labels in a factorization** and preserves the exact product.
For all-transposition words the conjugate is again one transposition. A
same-product heat-bath move replaces a consecutive block by another block of
the same length and endpoint; its target is the uniform fixed-length bridge,
subject to the usual irreducibility qualifications.

An ordinary FFT butterfly acts on **numerical coefficients**, for example

\[
 (u,v)\longmapsto(u+\omega v,u-\omega v).
\]

It is a step in evaluating a basis transformation. It does not generally
preserve a product of gate labels. In an abelian group Hurwitz is merely
`(a,b)->(b,a)`, whereas Fourier butterflies still combine numbers. This is a
decisive boundary case against a generic equivalence. Hurwitz's braid
relations alone do not supply a Fourier algorithm.

Over the field F_2, the displayed plus/minus FFT butterfly has two identical
outputs, so it is not invertible. A binary XOR butterfly such as
`(u,v)->(u,u+v)` is an invertible CNOT; the similarity of circuit diagrams
does not identify the two arithmetic operations.

There is a second gate-library caveat: the NCT library is not closed under
single-gate conjugation. With `a=CNOT(1->2)` and `b=CNOT(2->3)`,
`b a b = CNOT(1->2) CNOT(1->3)`, which is not one NCT gate. Thus the literal
transposition Hurwitz chain does not automatically become a fixed-length NCT
chain. General same-product resampling can still be defined separately.

## 2. Exact Walsh duality for reversible linear circuits

Let `x,s` be n-bit column vectors, let A be invertible over F_2, and define
the permutation operator `U_A|x> = |Ax>`. Let H be the normalized Boolean
Walsh transform with entries `H_{s,x}=2^{-n/2}(-1)^{s^T x}`. These are
operators on a `2^n`-dimensional vector space, not n-by-n binary matrices.

**Proved identity:**

\[
 H U_A H=U_{A^{-T}}.
\]

Indeed its entry `(u,v)` equals

\[
 2^{-n}\sum_x(-1)^{v^T x+u^T Ax}
 =\mathbf 1\{v=A^T u\}.
\]

For a CNOT `A=I+e_t e_c^T`, the inverse transpose is
`I+e_c e_t^T`: in the Walsh basis control and target reverse. This is an
exact useful correspondence between primal data and dual parity checks.

The correspondence does not preserve the full NCT gate library:

- Translation `X_b|x>=|x+b>` satisfies
  `H X_b H|s>=(-1)^{s^T b}|s>`: NOT becomes a diagonal sign operator.
- Let T be Toffoli with controls x_1,x_2 and target x_3. Direct summation gives
  `(H T H)_{u,v}=0` unless `u_3=v_3`. In the block `u_3=v_3=0` it is the
  identity. In the block `u_3=v_3=1`, every entry is `+1/2` except those with
  `(u_1+v_1,u_2+v_2)=(1,1)`, which are `-1/2`. For example

\[
 H T H|001\rangle
 =\tfrac12(|001\rangle+|101\rangle+|011\rangle-|111\rangle).
\]

Hence this conjugate is not a classical permutation. The formula can be used
as mathematical change of basis or as a quantum operator identity; it is not
a classical compact implementation of a full Walsh table.

## 3. Convolution and noise have a genuine Fourier description

For probability measures on a finite group G, set
`(mu*nu)(g)=sum_h mu(h)nu(h^-1 g)` and
`mu_hat(rho)=sum_g mu(g)rho(g)` for a representation rho. Directly expanding
the independent product `XY` proves

\[
 \widehat{\mu*\nu}(\rho)=\widehat\mu(\rho)\widehat\nu(\rho).
\]

In a nonabelian group the Fourier coefficients are matrices; convolution is
block diagonalized rather than always scalar diagonalized. For a uniform
conjugacy class of transpositions, Schur's lemma makes each irreducible block
scalar, with multiplier `chi_rho(tau)/dim(rho)`. Independent endpoint noise
therefore has an exact representation-theoretic damping description.

For independent binary errors `e_i~Bernoulli(eta)`, let `beta=1-2eta`. Their
Walsh characteristic function is particularly simple:

\[
 \mathbb E[(-1)^{h^T e}]=\beta^{\operatorname{wt}(h)}.
\]

The proof is multiplication of one-coordinate expectations. This explains
why high-weight parities lose their signal rapidly.

These observations concern distributions of **endpoints** or noisy observed
vectors. Our same-product moves leave the endpoint unchanged and act on an
entire factorization fiber. Diagonalizing the endpoint walk does not
diagonalize that conditional word chain. A comparison or decomposition
theorem is still needed. The transposition mixing theorem does not follow
from an FFT speedup, and its converse supplies no compact-circuit hardness.

## 4. The direct LPN connection is Fourier search and cancellation

For ordinary LPN samples `(a_i,b_i)`,

\[
 b_i=a_i^T s+e_i\pmod2,
 \qquad a_i\text{ uniform},\quad e_i\sim\mathrm{Bernoulli}(\eta).
\]

The expected correlation with candidate z is beta if `z=s` and zero
otherwise. Given Q samples, define the signed histogram
`f(a)=sum_{i:a_i=a}(-1)^{b_i}`. Its unnormalized Walsh transform is exactly

\[
 \widehat f(z)=\sum_{i=1}^{Q}(-1)^{b_i+a_i^T z},
\]

the correlation score for every secret candidate simultaneously. A full
Walsh butterfly network computes these scores in `O(k 2^k)` additions for
k secret bits, after building the histogram, using `O(2^k)` entries. The
integer entries need `O(log Q)` bits. This is exponential in k; it is fast
in the length of the explicit table, not polynomial in the compact secret
description.

BKW cancellation first XORs selected equations to zero blocks of their
coefficient vectors. XORing q distinct original samples produces error
`e_1+...+e_q` of bias `beta^q`, hence correctness probability
`(1+beta^q)/2`. If a sample is reused twice it cancels: q must count original
noise variables with odd multiplicity. Distinct derived samples can also be
correlated when they share originals; their individual bias does not justify
an independent-sample concentration bound.

Thus BKW balances cancellation of secret coordinates against attenuation of
the remaining signal. A Walsh transform can finish a smaller residual
search. This is the meaningful butterfly/noise connection: an **attack
mechanism**, not evidence that local scrambling produces cryptographic
hardness. See BKW section 1.1 and Levieil--Fouque section 3, Theorem 2 and its
proof, for the historical algorithmic connection. No contemporary optimal
parameter estimate is asserted here.

## 5. A proved test for public linear butterfly encoders

This is a separate, fully specified distribution. Let the public matrix
`A in F_2^{ell x k}` be supplied by a complete public circuit description;
draw uniform `s in F_2^k`, independent Bernoulli(eta) coordinates of e, and
publish `y=A s+e`. Compare with uniform y in `F_2^ell`, with the same A in
both worlds. Fix `0<eta<1/2` independently of the security parameter lambda.

**Proved Fourier formula:**

\[
 \mathbb E[(-1)^{h^T y}]
 =\mathbf1\{A^T h=0\}\,\beta^{\operatorname{wt}(h)}.
\]

Proof: independence factors the expectation into a uniform-secret character
sum and the noise coefficient computed above. No hardness assumption enters.

Consequently, a polynomial-time algorithm finding a nonzero dual check h of
weight w yields the test `h^T y=0` with distinguishing advantage
`beta^w/2`. A single challenge already has this advantage. Independent
challenge blocks with fresh errors permit statistical amplification, but
are not needed to refute negligible advantage. An efficiently found
`w=O(log lambda)` check is enough for inverse-polynomial advantage when eta
is constant. Existence of a sparse check without an efficient finding
algorithm does not establish this attack.

Now take `A=B J`, where `J s=(s,0^{ell-k})` and public invertible B is a
depth-d network of disjoint two-wire invertible linear gates. Assume
`0<=k<ell`, polynomial ell, and a public circuit of polynomial size. For
every padded coordinate j>k, define the row `h^T=e_j^T B^-1`. It is nonzero,
computable by reversing the circuit, and

\[
 h^T A=e_j^T J=0,\qquad \operatorname{wt}(h)\le2^d.
\]

The support bound follows by induction: each backward layer can at most
double the number of input coordinates on which one output depends. This
proves a constant-advantage attack at constant depth, and an
inverse-polynomial attack whenever `2^d=O(log lambda)`. It **does not**
exclude all standard depth-`log ell` butterflies, where the bound can be ell.
At those depths sparse checks or decoding algorithms require a further
ensemble-specific analysis; failure of this test is not a hardness argument.

Noise placement matters. If instead

\[
 y=B(Js+e),
\]

then the public inverse B reveals every noisy padded bit directly.
For any j>k, `(B^-1 y)_j=e_j` has bias beta, at every depth. Adding sparse
noise before a public reversible butterfly does not hide these constraints.

Boundary cases: at eta=1/2 all these noise coefficients vanish and y is
exactly uniform; at eta=0 the dual constraint is exact. If k=ell and A is
invertible, uniform s already makes y exactly uniform at every eta, so this
decision experiment is vacuous and there is no nonzero dual check. The
argument is for linear encoders; it does not extend automatically to
Toffoli or other nonlinear circuits. In every case the secret and error
realizations are values outside the public encoder description; publishing
literal gates that directly encode their bits would be a different interface
with possible immediate syntax leakage.

## 6. What remains unproved

The first missing security claim is specific: after fixing a public compact
encoder ensemble and its parameters, prove a reduction from an established
assumption, or explicitly conjecture hardness of distinguishing its noisy
codewords from uniform despite the complete encoder description. One must
rule out efficiently found sparse dual checks and structured decoding; a
mixing theorem for factorization words cannot replace this obligation.

No new hardness conjecture is promoted by this report. Standard LPN remains
a concrete baseline; a butterfly restriction changes its matrix ensemble
and requires new justification. A proposed noncommutative noise model needs
its own representation, noise law, interface, and elementary invariant tests.

## 7. Sources, dependencies and verdict ledger

Primary sources were checked on 2026-12-04:

1. A. Blum, A. Kalai, H. Wasserman, *Noise-Tolerant Learning, the Parity
   Problem, and the Statistical Query Model*, JACM 50(4), 506--519 (2003),
   [author-hosted PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Noise-Tolerant_Learning.pdf),
   section 1.1 and the original algorithm discussion. Used only for the
   cancellation/noise tradeoff and historical BKW connection.
2. E. Levieil, P.-A. Fouque, *An Improved LPN Algorithm*, SCN 2006,
   [author-hosted PDF](https://www.di.ens.fr/~fouque/pub/scn06.pdf), section 2,
   Lemma 1, and section 3, Theorem 2 proof (PDF pages 6 and 10 respectively,
   counted from one). Used for the explicit Walsh final stage. Section 4
   separately warns about independence after unrestricted sample reuse.

No full independent audit of either paper's algorithmic complexity theorem
was performed. Our elementary identities and dual-check attacks do not rely
on such a theorem.

| Claim | Status | Dependency / limit | Action |
| --- | --- | --- | --- |
| Hurwitz moves are FFT butterflies | Refuted as a generic identity | Abelian-group boundary case; different state spaces | Reject identification |
| Walsh conjugation sends A to inverse transpose | Proved | A invertible and linear over F_2 | Keep exact connection |
| NOT and Toffoli stay classical permutations in Walsh basis | Refuted | Explicit phase / four-term formulas | Keep closure warning |
| Fourier multiplication analyzes independent endpoint noise | Proved | Group convolution conventions fixed above | Keep; no word-chain transfer |
| Full Walsh secret search is polynomial in k | Refuted | Table has 2^k entries | Retain parameter distinction |
| Public shallow padded linear encoders resist LPN tests | Refuted in stated depth range | Explicit dual checks; constant eta | Reject those ensembles |
| All logarithmic-depth butterfly encoders are insecure | Unresolved here | Shallow support bound insufficient | Do not infer |
| Local transposition mixing proves compact noisy-circuit hardness | Unresolved; no reduction supplied | Different object and parameterization | Do not promote |

Small and boundary checks were analytic: abelian Hurwitz, one CNOT, one NOT,
one three-wire Toffoli, a single padded coordinate, depth zero, eta=0,
eta=1/2, and square invertible encoders. No numerical experiment was needed
for these exact identities. The transposition-specific `m` odd, `m=0`,
`m=2`, and `N=2` cases are unchanged because this report changes no sampler
claim or implementation.
