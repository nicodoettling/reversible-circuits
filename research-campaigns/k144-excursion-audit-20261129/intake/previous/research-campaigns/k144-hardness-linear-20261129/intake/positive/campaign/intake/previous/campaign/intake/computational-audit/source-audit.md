# Source audit: the sympLPN / LSN paper, and what it supports (WP2)

Date: 2026-11-13. Unit WP2 of `plan.md`.

**Source.** Jonathan Z. Lu, Alexander Poremba, Yihui Quek, Akshar Ramkumar,
"Post-Quantum Cryptography from Quantum Stabilizer Decoding",
arXiv:2603.19110v1 [quant-ph], 19 March 2026. Local file
`Literature/2603.19110v1.pdf`, read as text with `mutool draw -F txt`. Page
numbers below are the printed ones.

**Audit depth.** Statements in Sections 3 to 6 were read in full and are
reported as printed. The proofs in Appendix C (Lemmas 4.3, 4.4, Theorem 5.2)
were **not** read. Results attributed to [KLP+25] (Khesin et al.) are
second-hand: that paper is not in the repository. Nothing below certifies the
paper's theorems; it records what they say and translates them.

## 1. Conventions of the paper (Section 3, pp. 13-15)

- The phase-free Pauli group `P_n` is `{I, X, Y, Z}^{⊗n}` multiplied modulo
  phase. `Symp : P_n -> Z_2^{2n}` puts on bits `j` and `j+n` the pair `(0,1)`
  for `X`, `(1,0)` for `Z`, `(1,1)` for `Y`, `(0,0)` for `I`, and
  `Symp(P_1 P_2) = Symp(P_1) + Symp(P_2)`; it is an isomorphism (p. 14).
- Symplectic product `(a_1, b_1) ⊙ (a_2, b_2) = a_1·b_2 + a_2·b_1`. Two
  phase-free Paulis commute if and only if the product is zero (p. 14).
- A Clifford modulo phases is a matrix in `Z_2^{2n x 2n}` preserving `⊙`
  (p. 14).
- Definition 3.1 (p. 14): a subspace is isotropic if it lies in its
  symplectic complement; a matrix is isotropic if its columns are pairwise
  symplectically orthogonal. Maximum isotropic dimension is `n`.
- Depolarizing noise `D_p^{⊗n}` (p. 15): independently on each qubit, no error
  with probability `1-p`, otherwise a uniform element of `{X, Y, Z}`. In
  symplectic form each pair `(e_i, e_{i+n})` is `(0,0)` with probability
  `1-p` and each other value with probability `p/3`.

## 2. Statements, as printed

| Item | Page | Content |
| --- | ---: | --- |
| Def. 3.3 `stateLSN(k,n,p)` | 15-16 | Input `(C, E C|0^{n-k}, psi>)`, `C` a uniformly random `n`-qubit Clifford, `E ~ D_p^{⊗n}`, `|psi>` Haar on `k` qubits. Output a state of average fidelity at least `1/2^k + 1/poly(n)` with `|psi>`. |
| Def. 3.4 `LSN(k,n,p)` | 16 | Input `([A | B], [A | B](r; y) + e)`, `A` in `Z_2^{2n x n}`, `B` in `Z_2^{2n x k}` uniformly random subject to `A` and `B` isotropic and `[A | B]` full rank; `r`, `y` uniform; `e ~ D_p^{⊗n}`. Output `y` with probability at least `1/2^k + 1/poly(n)`. |
| Thm. 3.5 (from [KLP+25]) | 16 | For `k = O(log n)`, efficient quantum reductions in both directions between `LSN` and `stateLSN`. |
| Def. 3.6 Decision `sympLPN(k,n,p)` | 16 | Distinguish with advantage `1/poly(n)` between `(A, Ax + e)` and `(A, u)`, `u` uniform in `Z_2^{2n}`, where `A` in `Z_2^{2n x k}` is a random full-rank isotropic matrix and `e ~ D_p^{⊗n}`. `sympLPN(n,p)` abbreviates `sympLPN(n,n,p)`. |
| Thm. 4.1 | 17 | An oracle for `sympLPN(n,p)` gives a polynomial-time algorithm for `LSN(k,n,p)` with one oracle call. |
| Def. 4.2, Lemma 4.3 | 19 | A sparse random symplectic matrix `C` ("symplectic hyperplane rotation") with `C f_1 = r` for uniform `r`; it maps a uniformly random basis of a random `(n-1)`-dimensional isotropic subspace orthogonal to `f_1` to within negligible distance of a uniformly random basis of a random `(n-1)`-dimensional isotropic subspace. |
| Lemma 4.4 | 20 | Noise symmetrization: if `e` vanishes outside a known set of `m = omega(log n)` qubits and is uniform on them, then for an efficiently samplable `e'` and a uniformly random qubit permutation `pi`, `pi(e + e')` is within negligible distance of `D_q^{⊗n}`, `q = m/n`. |
| Lemma 4.5 (from [KLP+25]) | 20 | `D_p * D_u = D_q` on one qubit for `u = (q-p)/(1 - 4p/3)`. |
| Thm. 4.6 | 20 | If `3/4 - p = Omega(1)`, an oracle for Decision `sympLPN(n-1, n, p + log^2 n / n)` gives a polynomial-time algorithm for Decision `sympLPN(n, p)` with one call. The proof shows that one of two explicit reductions works. |
| Constr. 5.1 | 22 | `Gen`: `A` random full-rank isotropic in `Z_2^{2n x n}`, `x` uniform, `e ~ D_p^{⊗n}`; `pk = (A, b = Ax + e)`, `sk = x`. `Enc(mu)`: `f ~ D_p^{⊗n}`, `ct = (f ⊙ A, f ⊙ b + mu)`. `Dec(u, c) = c + u·x`. |
| Thm. 5.2 | 22 | For every `delta > 0` there is `p = Theta(1/sqrt n)` making the scheme `(1-delta)`-correct. |
| Lemma 5.3 | 23 | A distinguisher between `(H, f ⊙ H)` and `(H, r)`, `H = (B | v)` with `B` random full-rank isotropic in `Z_2^{2n x n}` and `v`, `r` uniform, `f ~ D_p^{⊗n}`, yields a solver for Decision sympLPN with `n-1` logical bits. |
| Thm. 5.4 | 24 | An IND-CPA attacker yields a solver for Decision `sympLPN(n,p)` or for the `n-1` logical-bit variant. |
| Def. 6.1, Lemma 6.2 | 25 | A deterministic polynomial-time map sends uniform bits `s` in `Z_2^{4n^2}` to a statistically uniform full-rank isotropic `A`, with a randomized inverse. |

Remarks on the text itself:

- Definition 3.6 does not state the law of `x`; it is uniform wherever the
  problem is used (proof of Theorem 4.6, Construction 5.1).
- Lemma 5.3 and Theorem 5.4 print `sympLPN(n, n-1, p)`; the proof of
  Lemma 5.3 uses `A` in `Z_2^{2n x (n-1)}`, which is `sympLPN(n-1, n, p)` in
  the argument order of Definition 3.6. The source is inconsistent in the
  order of arguments, not in content.
- Theorem 4.1 is printed for all `k`; the overview (pp. 7-8) says the
  argument gives a non-negligible advantage because `k = O(log n)`.
- Stated context (pp. 8, 12-13): the reduction from `stateLSN` is known only
  for exactly `n` logical bits; search and decision `sympLPN` are not known
  to be equivalent; the PKE uses `p = O(1/sqrt n)` and its security is said
  to scale as `2^{Theta~(sqrt n)}`.

## 3. Translation into the definitions of this run

**T1. The group is abelian.** `P_n` is isomorphic to `(F_2^{2n}, +)`. So
Decision `sympLPN(k,n,p)` is the template D3 of `definitions.md` with

- `G = F_2^{2n}`, which is the L0 group in dimension `2n`;
- `T` = the `3n` single-qubit Paulis, so `ell_T` is the number of qubits on
  which a vector is nonzero (qubit weight, not Hamming weight);
- public pairs `A_(i,0) = 0`, `A_(i,1) = a_i`, the columns of `A`;
- noise: one uniform `T`-letter on each qubit of a `Bin(n,p)` random set;
- unstructured element uniform in `G`;
- a promise on the public elements: `A` is full rank and isotropic.

Status: **proved** by inspection. Ledger row C2 is therefore settled for L1
with a correction: *L1 as used by the paper is not a nonabelian rung.* It is
L0 in dimension `2n` with a different short-generator set and a promise on
the code. All of `proofs/l0-abelian.md` applies to it verbatim.

**T2. Where the symplectic form lives.** In the Pauli group with phases,
lifts of `u` and `v` commute if and only if `u ⊙ v = 0`. "`A` isotropic" says
that the public generators commute there: `C(k,2)` publicly checkable
relations of length four. At `k = n` the code `im A` equals its own
symplectic complement. The encryption scheme uses exactly this: a ciphertext
is the commutation pattern `f ⊙ (A | b)` of a fresh low-weight Pauli with the
public elements, and Lemma 5.3 identifies its pseudorandomness with sympLPN
for the `(n-1)`-dimensional isotropic code `im B ∩ v^⊥`. The non-commutative
structure enters only through this pairing and through the promise on `A`;
no word of non-commuting gates appears anywhere in the paper.

**T3. The identity word of an instance, and its regime.** By Remark A10, a
structured sample `(A, b)` is the library `{a_i} ∪ T ∪ {b}` together with
the identity word

```text
[a_i for x_i = 1] [the single-qubit letters of e] [b]
```

whose `T`-part has `Theta(sqrt n)` letters when `p = Theta(1/sqrt n)`. This
word is asymptotically unique among words with a comparably short `T`-part:
each nonzero vector lies in a uniformly random Lagrangian subspace with the
same probability `(2^n - 1)/(4^n - 1)` (the symplectic group is transitive on
nonzero vectors; verified for `n <= 3`), so the expected number of spurious
decodings with noise weight at most `w` is at most
`(2^n - 1) Vol(2w)/(4^n - 1)`, `Vol(r) = sum_{j<=r} C(n,j) 3^j`
(**proved**, first moment). Numerically (`results.jsonl`, record
`uniqueness_first_moment`, `p = 1/sqrt n`):

| `n` | `log_2` bound, `w` = mean | `log_2` bound, `w` = mean + 6 sd |
| ---: | ---: | ---: |
| 128 | -4.2 | +98.2 |
| 256 | -69.8 | +96.2 |
| 512 | -219.9 | +21.3 |
| 1024 | -581.4 | -251.7 |
| 4096 | -3076.2 | -2492.8 |

So uniqueness is an asymptotic statement; at `n <= 512` the first-moment
bound with a generous weight cap is not small.

Consequence: in the paper's regime the planted word is rare, the structured
library is statistically far from the unstructured one, and hiding is purely
computational. In the abundant regime of Theorem A7 it is the other way
round: planting is statistically quiet and no assumption is involved. **The
paper's assumption and the dense sampling target live in opposite regimes.**

**T4. LSN.** In the same language `LSN(k,n,p)` asks which coset `y` of the
Lagrangian code `im A` inside `im [A | B]` a noisy element lies in.

**T5. The paper's proof steps, compared with D1 and D2.**

| Step in the paper | Acts on | Counterpart here |
| --- | --- | --- |
| Random Clifford in `LSN`; hyperplane rotation `C` (Def. 4.2) | all public vectors and the sample at once | simultaneous relabeling by a group automorphism, one of the free moves of Lemma F. It is **not** a Hurwitz move, which conjugates one letter by its neighbour. It preserves every relation and isotropy; it does not preserve the noise law. |
| Noise symmetrization and depolarizing convolution (Lemmas 4.4, 4.5) | the noise component | flooding with fresh noise from a convolution-stable family, plus a random qubit permutation. It restores the exact noise law and erases the distortion left by `C`. This is the nearest thing to a heat-bath step, and it is statistical. |
| "One of two reductions works" (Thm. 4.6) | the reduction | none |
| Invertible sampling of isotropic matrices (Lemma 6.2) | the public key | an explainable way to generate a structured library from uniform bits |
| `Enc`: `f ⊙ (A | b)` | the commutator pairing | none among D1, D2 |

Verdict on the brief's third L1 test: **negative.** None of the paper's steps
is a computational move on words. They are statistical re-randomizations of
instances inside security reductions.

**T6. Shape.** The paper's objects are Shape I in the sense of
`proofs/l0-abelian.md` section 8: a keyed library with one planted relation,
and the planted word is the secret key, not an output. Ledger row C3 is
**settled as stated**: sympLPN is an H1-type assumption.

## 4. The transvection dictionary (the bridge to L2)

For `v` in `F_2^{2n}` let `T_v(w) = w + (v ⊙ w) v`. Exhaustively for
`n = 1, 2, 3` (`scripts/check_wp2.py`), and by a two-line computation in
general:

1. `T_v` is a symplectic involution; `T_u T_v = T_v T_u` if and only if
   `u ⊙ v = 0`; `C T_v C^-1 = T_{Cv}` for symplectic `C`.
2. The Hurwitz move on transvections is linear on labels:
   `(T_a, T_b) -> (T_b, T_{T_b(a)})`, that is `(a, b) -> (b, a + (a ⊙ b) b)`.
3. For pairwise orthogonal `a_1, ..., a_k`,
   `prod_i T_{a_i}^{x_i} = 1 + (sum_i x_i a_i a_i^T) Omega`, and the diagonal
   of the symmetric matrix `sum_i x_i a_i a_i^T` is the vector `A x`.
4. Such a product is the identity if and only if `sum_i x_i a_i a_i^T = 0`.
   For example the product over all seven nonzero vectors of an isotropic
   3-space is the identity (135 of 135 Lagrangian subspaces at `n = 3`),
   while no isotropic line or plane gives one.

Status: **proved** (algebra) with exhaustive small-case checks.

Reading. The vectors of the paper's group are the labels of the transvection
class of `Sp_2n(F_2)`. The additive codeword `Ax` of sympLPN is the image,
under a linear map, of the multiplicative codeword `prod T_{a_i}^{x_i}`. For
commuting transvections from one Lagrangian subspace, the group they generate
is the symmetric `n x n` matrices under addition, a single transvection is a
rank-one matrix, and a product of few of them has low rank. So the abelian
shadow of D3 at L2 is rank-metric decoding of a code spanned by rank-one
symmetric matrices. This is the sense, and the only sense, in which the paper
points at L2. Hardness of that shadow is **not assessed**.

## 5. Naive multiplicative transfers fail: three observations

Each tests one way of copying the paper's structure into a matrix group.

- **O1, short public generators can be peeled** (**empirical**, seeds 17,
  29, 43, 200 trials each). Take public transvections `T_1..T_k` of
  `GL_n(F_2)`, a secret `x`, noise `E` a product of `t` random transvections,
  and `Z = prod T_i^{x_i} E`. Decide `x_i = 1` exactly when left
  multiplication by `T_i` lowers `rank(Z - 1)`. Below the diameter this
  decodes `x` completely in 196-197 of 200 trials at `(n,k,t) = (16,8,4)`, in
  200 of 200 at `(24,12,6)`, and in 195-199 of 200 at `(24,16,8)`. Beyond the
  diameter, `(16,40,4)` and `(24,60,6)`, it fails (bit error rate 0.48 to
  0.50). Reason: transvection length is `rank(g-1)`, which is efficiently
  computable and additive on generic products below the diameter. In LPN the
  code generators are dense, far from the identity in the noise metric; a
  faithful analogue must keep that.
- **O2, commuting unipotent generators stay near the identity** (inequality
  **proved**; the comparison with a typical element is a standard fact not
  checked here). For pairwise orthogonal `a_i`,
  `rank(prod T_{a_i}^{x_i} E - 1) <= n + rank(E - 1)` in dimension `2n`. A
  uniformly random symplectic matrix should have `rank(g - 1)` close to `2n`.
  So "structured versus uniform in `G`" is decided by one rank computation
  unless the comparison class is redefined.
- **O3, a public commutative algebra is decodable** (**conjectured**, not
  checked). If the code is an abelian subgroup whose linear span is a
  commutative algebra given by generators, the algebra is public and linear
  algebra applies; for a torus this looks like decoding a Gabidulin-type
  code with known structure.

## 6. What this means for the programme

1. **The paper does not supply a non-commutative assumption.** sympLPN is an
   abelian decoding assumption with two symplectic decorations: a promise on
   the code and a noise metric. A "generalization to non-commuting gates" is
   a new assumption. Its link to the paper is the dictionary of section 4.
2. **Candidate assumption shapes for WP5**, none supported by the paper, each
   needing an attack pass in WP6:
   - **GA, dense public elements, short noise** (the AGENTS.md baseline):
     `Z = A_(1,x_1) ... A_(k,x_k) E` with the `A_(i,b)` uniform in `G` and
     `E` short. In a matrix group this is a nonlinear rank-metric decoding
     problem; O1 does not apply because nothing is short.
   - **GB, long subset products of short generators**: `k` well beyond the
     diameter, no noise. A Cayley-hash-type preimage problem.
   - **GC, noisy conjugated subgroup** in the style of `LSN`, with the
     comparison class chosen to avoid O2.
3. **Where such an assumption could do work for the sampling goal.** In the
   abundant regime a bounded number of identity words over a keyed library
   needs no assumption (A7), and a public random library admits no sampler
   under a decoding assumption (A6). What is left is narrow: (a) an unbounded
   supply of words over one keyed library; (b) making a keyed library pass
   for a simple public one; (c) targets below the dense regime. Items (b) and
   (c) are the user's open decisions 1 and 3 in `STATE.md`.

## 7. Checks

```sh
python3 -B experiments/20261113-computational-moves/scripts/check_wp2.py \
  --out experiments/20261113-computational-moves/results.jsonl
```

Commit `3299ecd`, Python 3.12.3, standard library, about 3 s. Exhaustive and
exact: the dictionary of section 4 for `n = 1, 2, 3` (all 3, 15, 63 nonzero
vectors; all isotropic subspaces). Seeded (17, 29, 43): the peeling
experiment of O1. The first-moment table of T3 is a closed-form evaluation.

## 8. Dependencies and limits

- Literature statements used: only those listed in section 2, as statements,
  not as verified theorems.
- Not audited: Appendix C; [KLP+25]; the paper's cryptanalysis section.
- The claim that a uniform symplectic matrix has `rank(g-1)` near `2n` (O2)
  and O3 are leads for WP3.
