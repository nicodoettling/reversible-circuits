# A computational noisy-code assumption built from local rewrites

Date: 2026-12-04. **Decision: prioritize the public noisy local-rewrite code
below as a concrete candidate for cryptanalysis. Security is conjectured and
unvalidated.** Its definition and elementary reductions are checked. The dense
transposition theorem motivates the encoder but supplies no security reduction.

The new feature is that local rewrites change the codeword's literal gate
coordinates, and noise is applied to those coordinates. This addresses the
earlier objection that equivalent descriptions of a semantic encoder leave its
codebook unchanged. It also avoids assuming indistinguishability for arbitrary
equivalent circuits.

## 1. Frozen definition

The security parameter is the wire count n>=4. Use each distinct positive-control
NOT, CNOT and Toffoli instruction once, with unordered Toffoli controls. Write
S_n for this alphabet and d=(n^3-n^2+2n)/2. Products act rightmost first. Fix

    h=n^2,  m=2h,  T=m^2,  t=floor(m/16).

These are testable nominal parameters, not a secure parameter recommendation.
The model is polynomial in n, m and T; no 2^n permutation table is part of the
asymptotic algorithm. Full gate descriptions and the program below are public.

For a length-r block u, let F(u) be the lexicographically ordered set of
length-r words with the same product. If u has rank j and |F(u)|=M, define
the public local operation

    u -> F(u)[(j+a) mod M].

Here a is a public offset. This operation is an exact bijection for every a:
the inverse subtracts a inside the same fiber. It preserves the entire computed
permutation. Local equality is checked on at most 6r<=30 active wires.
Enumerating d^r replacements is polynomial in n for fixed r<=5, with a large,
impractical conservative exponent.

Sample a public program R of T independent steps: hold with probability 1/2;
otherwise select r uniformly from {2,3,4,5}, a uniform nonwrapping window, and
an independent uniform b-bit offset, where

    b = n + ceil(log2 T) + ceil(log2(d^5)) + 40.

Let Phi_R be their composition. It and its inverse are public algorithms. Define

    Code_R = { Phi_R(C C^-1) : C in S_n^h }.

Because all alphabet gates are involutions, C^-1 is the reversed gate list.
The code has exactly d^h words, and every codeword computes identity. The
claimed clean target conditional on R is uniform on Code_R. No claim is made
that it is uniform on the full identity fiber.

Compare these two joint distributions:

    Planted: R as above; C uniform in S_n^h; W=Phi_R(C C^-1).
             Choose t distinct positions uniformly and replace their gates
             independently uniformly in S_n, obtaining Y. Publish (R,Y).

    Null:    R with the same law; U uniform in S_n^m. Publish (R,U).

Replacements may coincide, so the actual error count is at most t.

**Conjecture (decisional noisy local-rewrite code).** Every uniform classical
PPT adversary has negligible acceptance-probability difference between these
two distributions as n grows. Nonuniform or quantum security would require
separately stated stronger quantifiers. This conjecture is not derived from
the earlier history assumption H; neither direction between them is proved.

## 2. What is proved

**The clean marginal is the existing local process, up to negligible error.**
For exact equality, replace the b-bit offset by a uniform integer modulo
L=lcm(1,...,d^5). Every possible M divides L, so the next rank is uniform in
its fiber. Averaging the resulting public program gives exactly the half-lazy
same-product heat bath K^T. The LCM has polynomial bit length.

For the frozen short offset above, each residue distribution has variation
distance at most M/2^b from uniform. Stepwise coupling bounds the entire
trajectory discrepancy by T d^5/2^b<=2^(-n-40). Every individual public program
remains exactly bijective and exactly preserves functionality; the approximation
concerns only the averaged transition law.

This couples the new construction to the actual local heat bath, rather than
to independently sampled semantic halves. It does **not** make a mixing theorem
a security theorem: the adversary sees R, whereas the mixing statement averages
R away. Applying the same construction to a matching transposition alphabet
recovers that model's heat-bath marginal, but importing its dense polynomial-in-N
bound into compact NCT would additionally change both alphabet and scale.

**Statistical separation and soundness.** For every fixed R, let

    V_d(m,t) = sum_{j=0}^t binom(m,j)(d-1)^j.

Since Phi_R is bijective, |Code_R|=d^h. A union bound gives

    Pr_U[dist_H(U,Code_R)<=t]
       <= d^(-h) V_d(m,t)
       <= 2^m d^(t-h)
       <= 2^m d^(-7m/16) = epsilon_n.

This is negligible for the frozen schedule. It requires neither unique decoding
nor disjoint balls, and it does not count all identity words. Planted samples
always lie in this neighborhood, so the two joint laws have total variation
distance at least 1-epsilon_n. Computational indistinguishability here would
hide an information-theoretically sparse set, as in noisy-code assumptions.

**Conditional one-way-function consequence.** Suppose a decoder, given (R,Y),
returns any C' for which dist_H(Phi_R(C'C'^-1),Y)<=t with probability delta.
Run it and check the claimed distance. The resulting distinguisher has
advantage at least delta-epsilon_n. Therefore the decisional conjecture implies
hardness of finding *any* nearby codeword, not merely the planted one.

The deterministic map from a uniformly random sampler tape to (R,Y) is then
one-way. Any preimage supplies such a C'. Conversely, any accepted C' can be
encoded into a preimage by extending its discrepancy positions to t marked
positions and using coincident replacements at the extras. Fixed-length tapes
and a distinct negligible-abort tag handle uniform sampling exactly as in the
existing history-map formalization. No secrecy of R, unique witness, or
trapdoor is assumed. The construction alone supplies no public-key encryption,
general obfuscation, or sequentiality theorem.

**A precise LPN benchmark.** Replace gate symbols by bits and Phi_R by a uniform
public L in GL(2h,2). The redundant source Jx=(x,x) maps to Gx, where G=LJ is
a uniform full-column-rank 2h-by-h binary matrix. Given G, an invertible
completion L can be sampled independently of x and the noise. With Bernoulli
bit-flip noise the joint experiment is decisional LPN conditioned on full
rank; rank failure for an unrestricted uniform matrix is at most 2^-h. Our
fixed-budget replacement noise is a distinct variant. The actual NCT encoder
is nonlinear and preserves semantic identity, so this benchmark is an exact
analogy, **not an LPN security reduction**. See the independently checked
[decision report](roles/decision/report.md), Section 3a.

## 3. Attacks and first unproved step

Proved exclusions:

- No noise: invert Phi_R and test for a palindrome; advantage is 1-d^-h.
- Constant t: enumerate the V_d(m,t) repairs, invert and test. This is polynomial
  for fixed t, even when T grows.
- Too few rewrites: inverse propagation increases discrepancy support by at
  most four per step, so the planted inverse is within t+4T of a palindrome.
  A uniform inverse has Binomial(h,1-1/d) mismatched mirror pairs. With
  t<=m/16 and T<=m/32 this gives an overwhelming distinguisher.
- Only commutations and square refreshes: clean gate multiplicities stay even;
  t substitutions create at most 2t odd-multiplicity symbols. The null has
  m-O(n) such symbols with high probability: the number of equal-label pairs
  has mean and variance O(n), and each pair accounts for at most two missing
  odd-multiplicity symbols. Chebyshev's inequality gives the stated attack.
  The full NCT moves have no global nonconstant additive gate-count invariant,
  but that does not prove that the chosen T destroys the finite-time bias.

The first unproved step is security of the **joint** law (R,Y) at the frozen
growing schedule. Priority attacks are public inverse error propagation,
odd-multiplicity and positional bias, constraint-based decoding using the
public program, and semantic fixed-point/cycle/character tests after faults.
No attack campaign at that schedule was conducted in this turn. Finite tests
below validate the definition, not security. The Canetti/SCP split-to-global
premise is not used; avoiding the scope of its known refutation is not evidence
that this new joint-law assumption is secure. The primary paper explicitly
limits its direct attack to SCP: [Zhandry, 2026/3120](https://opencryptology.org/2026/3120).

## 4. What to retain from the older search assumption

A cleaner companion to H asks that no PPT algorithm find *any polynomial-length*
local proof from any palindrome to the sampled clean word. The attacker is
not restricted to the generator's exact T-step budget. This is stronger than
H and implies its OWF consequence. It is equivalent to proof search from one
fixed public palindrome, because all palindromes connect in at most h^2 steps.
It remains a separate conjecture, not a consequence of mixing.

One substantive negative result narrows its scope. For a literal list of point
transpositions on n-bit labels, every length-m identity word has a deterministic
local route to a fixed palindrome in at most (m^2-m)/2 Hurwitz/square moves.
Sweep a vertex until an adjacent square appears, move that square to the end,
refresh it, and repeat. If the sweep found no square, its single remaining
vertex-incident factor would contradict identity. At residual length L this
costs at most 2L-3 moves; summing proves the bound. Hence even the old T=m^2
history assumption is false in that literal alphabet. This is compatible with
slow or fast mixing: easy routing says nothing about congestion.

NCT is different because conjugation need not keep a gate in the alphabet.
A single ancilla-free point transposition is also odd, while all n>=4 NCT
gates are even. Thus merely naming a domain of size 2^n does not create
compact cryptographic hardness. The full proof and exact checks are in the
[search report](roles/search/report.md). A separate hidden-point input-hiding
candidate is retained, without promotion, in the [candidate report](roles/candidate/report.md).

## 5. Evidence and integration verdict

All three final role reports were read. The coordinator independently rederived
the bijection, offset coupling, noise-volume bound, decoder reduction, inverse
support-growth bound, linear benchmark, and point-transposition sweep.

`audit.py` independently enumerates every word in S_3,m=4; S_4,m=4; S_4,m=6,
checking public-program invertibility, product preservation and exact code size:
48,033 words total. It recovers the standard identity counts 27,120,3936.
The worker's finite NCT checker was rerun: 768 exhaustive n=2 word/program
pairs, 180 n=3/4 random round trips, exact code sizes and radius-one union
bounds. The point-normalization checker was rerun on every standard small
identity word and three 128-bit-label tests. These are standard-library Python
3.12.3 checks with recorded fixed seeds; the NCT backend uses full truth tables
only for finite diagnostics. No sampler security conclusion follows.

**Keep:** a concrete computational candidate with an exact code size, direct
local-move connection, LPN benchmark and conditional OWF consequence.
**Reject:** noiseless/short-program/commutation-only variants and literal
point-transposition history hardness. **Unresolved:** a secure growing NCT
parameter regime. No manuscript security claim, commit or push is made.
