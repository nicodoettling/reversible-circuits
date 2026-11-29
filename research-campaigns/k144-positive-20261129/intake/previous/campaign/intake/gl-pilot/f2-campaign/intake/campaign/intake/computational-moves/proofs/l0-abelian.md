# L0: the abelian rung `G = (F_2)^n` (WP1b)

Date: 2026-11-13. Author proofs by the loop agent; exact checks in
`scripts/check_l0.py`, raw output in `results.jsonl` (unit `WP1b`). No
independent review yet; read "proved" as "proved by the author".

Purpose: test every definition of `definitions.md` on the simplest group, and
record what the abelian case already decides about the programme.

## 0. Model

`G = F_2^n` acts on `N = 2^n` points by translation. A library is a matrix
`A` in `F_2^{n x M}`; symbol `j` in `[M]` is the gate `x -> x + a_j`
(simultaneous NOT on the wires in column `a_j`). Every gate is an involution.
For a word `w` in `[M]^m` let `c(w)` in `F_2^M` be the parity vector of its
letter counts. Then

```text
eval_A(w) = A c(w).
```

The model has E1, E2, E3, INV and, trivially, E4: conjugation is the identity,
so the Hurwitz move is the adjacent swap `(a, b) -> (b, a)`. `ker A` is a
binary linear code of length `M`; `d_min` is its minimum distance.

Two libraries are used: the **full standard library** `A = I_n` (`M = n`,
single-wire NOT gates), and a **restricted library**, a public matrix with
`M > n`, typically uniformly random.

`W_l(d; M)` is the number of words of length `l` over `M` letters whose
parity vector is a fixed vector of weight `d`. `tau(l) = W_l(0; M)/M^l` is
the probability that the simple random walk on the `M`-cube is back at its
start after `l` steps.

## 1. Dictionary

**Lemma A1.** `W_0(0) = 1`, `W_0(d) = 0` for `d > 0`, and

```text
W_l(d) = d W_{l-1}(d-1) + (M-d) W_{l-1}(d+1).
```

Equivalently `W_m(j; M) = 2^-M sum_i K_i(j) (M - 2i)^m` with the Krawtchouk
polynomial `K_i(j) = sum_s (-1)^s C(j,s) C(M-j, i-s)`. Consequently

```text
|Omega_A(m; g)| = sum_{c : A c = g} W_m(|c|; M),
```

and under `U_A(m; g)` the parity vector has law proportional to `W_m(|c|)`
on the coset `{c : A c = g}`, while given `c(w) = c` the word is uniform
among the `W_m(|c|)` words with that parity vector. Moreover
`tau(m) <= (m-1)!!/M^(m/2)`.

*Proof.* Condition on the first letter: it is one of the `d` letters that
must appear an odd number of times, leaving a target of weight `d-1`, or one
of the other `M-d`, leaving weight `d+1`. The closed form is the Fourier
expansion of the `M`-cube walk. The fiber statement follows from
`eval_A(w) = A c(w)`. For the last claim, every word with all counts even
admits a perfect matching of its positions into equal-letter pairs, and there
are at most `(m-1)!! M^(m/2)` (matching, labelling) pairs. ∎

**Lemma A2 (BRIDGE).** Given `M`, `m` and a target `c`, the following
procedure outputs each word with parity vector `c` with probability exactly
`1/W_m(|c|)`: keep the set `D` of coordinates where the current parity vector
differs from `c` (initially the support of `c`); with `l` letters left and
`d = |D|`, with probability `d W_{l-1}(d-1)/W_l(d)` output a uniform element
of `D` and remove it, otherwise output a uniform letter outside `D` and add
it. The table costs `O(m min(m, M))` integer operations on numbers of at most
`m log_2 M` bits.

*Proof.* A specific letter in `D` has probability `W_{l-1}(d-1)/W_l(d)`, a
specific letter outside `D` has probability `W_{l-1}(d+1)/W_l(d)`. Along any
word that ends at the target the product telescopes to
`W_0(0)/W_m(|c|)`. ∎

**Corollary A2' (full standard library is statistically trivial).** For
`A = I_n`, every fiber law `U(m; g)` is sampled exactly by BRIDGE with target
`g`, in time `poly(n, m) = poly(log N, m)`. The density defect satisfies

```text
n (1 - 2/n)^m <= theta_m <= exp(n e^(-2m/n)) - 1        (m even),
```

so the dense regime starts at `m = (n/2) ln n + Theta(n)`: dense words have
`Theta(log N log log N)` gates. This is a **statistical-global,
`M-polylog`** sampler in the dense regime. It is the control the brief asked
for: at L0 with the standard library nothing computational is needed.

*Proof of the bounds.* `theta_m = (1/2) sum_{i=1}^{n-1} C(n,i) (1-2i/n)^m`
for even `m` (the terms `i = 0, n` of the cube spectrum give the period-two
normalization). The terms `i = 1, n-1` give the lower bound. For the upper
bound pair `i` with `n-i` and use `C(n,i) <= n^i/i!`,
`(1-x)^m <= e^(-mx)`. ∎

**Lemma A3 (spectrum of a library).** For `y` in `F_2^n` let
`lambda_y = 1 - 2 wt(y^T A)/M`. Then
`p^A_m(g) = 2^-n sum_y (-1)^{<y,g>} lambda_y^m`, and

```text
theta_m(A) := 2^n p^A_m(0) - 1 = sum_{y != 0} lambda_y^m,
```

which is nonnegative for even `m`. For uniformly random `A` and even `m`,

```text
E_A[theta_m(A)] = (2^n - 1) tau(m) <= 2^n (m-1)!!/M^(m/2).
```

*Proof.* Characters of `F_2^n`. For fixed `y != 0`, `y^T A` is uniform in
`F_2^M`, and `E_z[(1-2|z|/M)^m] = tau(m)` by Lemma A1's closed form at
`j = 0`. ∎

Here `theta_m(A)` is normalized by `G`, not by the minimal `G_0`. A library
all of whose columns lie off one hyperplane through the origin is periodic
and has `theta_m(A) >= 1`; such libraries are included in the average.

So a uniformly random library of `M` gates has `E_A[theta_m(A)] <= eps^2`
once `m log_2(M/m) >= 2n + 4 log_2(1/eps)`. With `M = poly(n)` that is
`m = Theta(n / log n) = Theta(log N / log log N)`.

## 2. Hurwitz and local heat-bath moves do nothing useful at L0

**Proposition A4 (short words are trivial).** If `m < d_min(ker A)` then
`Omega_A(m; 0) = {w : c(w) = 0}`: every identity word has all letter counts
even, the fiber does not depend on `A`, and BRIDGE with target `0` samples it
exactly.

**Proposition A5 (confinement).** Let `2r < d_min(ker A)`. If `B, B'` in
`[M]^r` have `A c(B) = A c(B')`, then `c(B) = c(B')`. Hence every
product-preserving replacement of a block of length at most `r`, and every
Hurwitz move, preserves `c(w)`. The Hurwitz moves alone preserve the full
vector of letter counts.

*Proof.* `c(B) + c(B')` lies in `ker A` and has weight at most `2r`. ∎

Consequences, by Lemma P of `proofs/c-dense.md`:

- The parity vector is an efficiently computable invariant of the local chain
  with blocks of length at most `r`. If `ker A` has a nonzero codeword of
  weight at most `m` and parity `m`, the chain is reducible on
  `Omega_A(m; 0)`, and it is not pseudo-mixing to `U_A(m; 0)` from any start
  whose parity-vector law is wrong.
- At L0 a "computational Hurwitz" move cannot hide anything: the orbit of a
  word is its multiset of gates, a uniform shuffle reaches the uniform law on
  the orbit, and which relation (which codeword) is used is public.

So in an abelian model all of the difficulty is *which* codeword; none is in
the ordering. Any benefit from Hurwitz-type moves has to come from
non-commutativity.

## 3. Public random libraries: a sampler is a finder

Let `LCS(n, M, w)` be the search problem: given uniform `A` in
`F_2^{n x M}`, output a nonzero `c` with `A c = 0` and `|c| <= w`.

**Proposition A6 (sampler implies finder).** Let `m` be even. Under
`U_A(m; 0)` the mass of trivial words (`c(w) = 0`) is
`2^n tau(m)/(1 + theta_m(A)) <= 2^n tau(m)`. If an algorithm outputs identity
words over `A` and the efficient test `[c(w) != 0]` has advantage at most
`eps` against `U_A(m; 0)`, then its output yields a solution of
`LCS(n, M, m)` with probability at least `1 - 2^n tau(m) - eps`, on average
over `A`.

**Proposition A6' (factoring implies finder).** Let `F` be any algorithm,
deterministic or not, that on input `h` outputs a word of length `r` with
`A c = h` whenever one exists. Draw `B` uniformly in `[M]^r`, put
`h = A c(B)`, and output `c(B) + c(F(h))`. This is an element of `ker A` of
weight at most `2r`, and it is nonzero except with probability at most
`E_B[ max_c W_r(|c|) / |Omega_A(r; h)| ]`.

*Proof.* Given `h`, `B` is uniform on the fiber and independent of `F`'s
coins, so `c(B)` equals any fixed parity vector with probability at most
`max_c W_r(|c|)/|Omega_A(r; h)|`. ∎

So in the window where `LCS` is hard, a public random library admits no
efficient sampler of any kind for `U_A(m; 0)`, statistical or computational,
and no efficient factorization `F` at all: `PF0` is not merely unproved
there, it is unachievable. This is **conditional** on `LCS`.

What `LCS` is and is not: a solution `c` of weight `w` is a parity check
that distinguishes LPN samples `(A, s^T A + e)` at noise rate `eta` from
uniform with advantage `(1/2)(1 - 2 eta)^w`. So hardness of decision LPN with
`M` samples at a noise rate where `(1-2 eta)^m` is non-negligible implies
hardness of `LCS(n, M, m)`. The converse is not claimed, and at
`m = Theta(n / log n)` the relevant noise rate is so low that the implication
gives little. `LCS` in this range should be treated as its own assumption
(a `k`-XOR type search problem with `k = m`). The belief that it is
exponentially hard in `n` for `M = poly(n)` is a **literature lead, not
verified here**.

## 4. Planting is statistical, and has a sample budget

Fix even `m` and `t >= 1`.

- `Null_t`: `A` uniform in `F_2^{n x M}`; `w_1, ..., w_t` independent samples
  of `U_A(m; 0)`.
- `Planted_t`: `w_1, ..., w_t` independent uniform words in `[M]^m`; then
  `A` uniform on `{A : A c(w_i) = 0 for all i}`.

`Planted_t` is efficiently samplable: the rows of `A` are independent
uniform elements of the orthogonal complement of `span{c(w_i)}`.

**Theorem A7 (quiet planting).**

1. `TV(Planted_1, Null_1) = (1/2) E_A[ theta_A - tau(m) +
   2^n tau(m) (1 - theta_A)/(1 + theta_A) ]`, where `theta_A = theta_m(A)`
   and `A` is uniform. In particular

   ```text
   (2^n - 1) tau(m) (1 - 2^n tau(m)) <= TV(Planted_1, Null_1) <= (2^n - 1) tau(m).
   ```

2. For every `t`,

   ```text
   TV(Planted_t, Null_t) <= t (2^n - 1) sum_{k=0}^{t} C(t,k) tau(m(k+1))
                            + sum_{k=1}^{t} C(t,k) tau(mk).
   ```

3. If `t > M - n`, then `TV(Planted_t, Null_t) >= Pr[rank{c(w_i)} = t]
   (1 - 2^-t)`.

*Proof.* Both laws are supported on `{(A, w) : A c(w_i) = 0 for all i}`. With
`rho = rank{c(w_i)}`, the planted density is `M^(-mt) 2^(-n(M-rho))` and the
null density is `2^(-nM) |Omega_A|^-t` with
`|Omega_A| = M^m (1 + theta_A)/2^n`. Their ratio is

```text
null / planted = 2^(n(t - rho)) (1 + theta_A)^(-t).
```

(1) For `t = 1`: under `Null_1` the word is trivial with probability
`2^n tau/(1+theta_A)`, in which case `planted/null = (1+theta_A)/2^n <= 1`,
and nontrivial otherwise, in which case `planted/null = 1 + theta_A >= 1`.
So `2 TV = E_A[(1 - 2^n tau/(1+theta_A)) theta_A +
(2^n tau/(1+theta_A))(1 - (1+theta_A)/2^n)]`, which simplifies to the stated
expression. The upper bound uses `(1-theta)/(1+theta) <= 1` and
`E_A theta_A = (2^n-1) tau`; the lower bound uses
`(1-theta)/(1+theta) >= 1 - 2 theta`.

(2) `TV = E_Planted[(1 - null/planted)^+]`. On `rho = t` the ratio is
`(1+theta_A)^-t >= 1 - t theta_A`; on `rho < t` bound the positive part by
one. So `TV <= t E_Planted[theta_A] + Pr[rho < t]`. Given the words, the
rows of `A` are uniform on `V^perp`, `V = span{c(w_i)}`, so for `y != 0`
`y^T A` is uniform on `V^perp` and

```text
E[theta_A | words] = (2^n - 1) sum_{u in V} P^m_cube(0, u) = (2^n - 1) Pr[X_m in V],
```

`X_m` the `M`-cube walk at time `m`. Every element of `V` is
`c_I = sum_{i in I} c(w_i)` for some `I`, and `c_I` is distributed as the
cube walk at time `m|I|`, independently of `X_m`; hence
`Pr[X_m in V] <= sum_I tau(m(|I|+1))`. Likewise
`Pr[rho < t] <= sum_{I nonempty} Pr[c_I = 0] = sum_{k>=1} C(t,k) tau(mk)`.

(3) If `rho = t > M - n`, every planted `A` has rank below `n`, so some
`y != 0` has `lambda_y = 1` and `theta_A >= 1`; the ratio is at most
`2^-t`. ∎

Reading: in the dense regime, a library generated together with up to
`t <= M - n` identity words is statistically indistinguishable from a
uniform library with `t` uniform identity words. No computational assumption
is involved. The budget `t <= M - n` is sharp.

At cryptographic sizes (`results.jsonl`, record `planting_sizes`; least even
`m` with `(2^n - 1) tau(m) <= 2^-40`):

| `n = log_2 N` | `M` | `m` | `log_2` of the bound |
| ---: | ---: | ---: | ---: |
| 64 | `2^10` | 34 | -43.7 |
| 64 | `2^16` | 16 | -43.0 |
| 128 | `2^10` | 62 | -42.1 |
| 128 | `2^16` | 28 | -48.4 |
| 128 | `2^20` | 20 | -42.7 |
| 256 | `2^16` | 52 | -48.8 |
| 256 | `2^20` | 38 | -51.2 |

**Remark A7' (what planting really is).** With the library equal to the
whole group, `U_G(m; g)` is trivially samplable in any group with efficient
sampling, multiplication and inversion: draw `m-1` elements and solve for the
last. Theorem A7 is this triviality seen through a random sub-library: the
sampler chooses the gates it needs. It is a legitimate statistical sampler
for the joint object (library, words), and it is not a sampler for a fixed
public library.

## 5. Saturated libraries

**Proposition A8.** Let `eps = exp(M e^(-2m/M)) - 1 < 1`, which holds for
`m >= (M/2)(ln M + 1)`. Then
`W_m(j; M) = (1 ± eps) M^m / 2^(M-1)` for every `j` with `j ≡ m (mod 2)`,
and the following samples `U_A(m; g)` exactly for every library `A`: draw
`c` uniformly from the affine space `{c : A c = g, |c| ≡ m (mod 2)}`; accept
with probability `W_m(|c|) 2^(M-1) / ((1+eps) M^m)`; on acceptance run BRIDGE
with target `c`. The acceptance probability is at least `(1-eps)/(1+eps)`.

*Proof.* `P^m_cube(0,u) = 2^-M sum_z (-1)^{<u,z>} (1-2|z|/M)^m`. The terms
`z = 0` and `z = 1...1` give `2^(1-M)` when `|u| ≡ m`. The rest is at most
`2^(1-M) sum_{1 <= i < M/2} C(M,i)(1-2i/M)^m <= 2^(1-M)(exp(M e^(-2m/M)) - 1)`.
Accepted `c` has law proportional to `W_m(|c|)` on the coset, which is the
parity-vector law of `U_A(m; g)` by Lemma A1. ∎

So there are three length scales at L0 for a library of `M` gates:

| Scale | Length | Status for a public random library |
| --- | --- | --- |
| trivial | `m < d_min` | only all-even words; exact, vacuous |
| dense onset | `m ≈ 2n/log_2(M/m)` | from here nontrivial codewords dominate; no sampler while `LCS` is hard (A6) |
| saturated | `m >= (M/2)(ln M + 1)` | exact sampler for every library (A8) |

Between the end of the `LCS`-hard window and saturation, finding is easy
(Gaussian elimination gives a codeword of weight about `n/2`) and uniform
sampling is the Gibbs law of Lemma A1 on a random code. Whether that is
efficiently samplable is **unresolved** here. The gap between dense onset
and saturation is the L0 counterpart of the project's intermediate regime for
transpositions, where saturation of the `C(N,2)` gates happens near
`N^2 log N`; this is an analogy, not a transfer of any result.

## 6. D3 at L0 and what an instance is

**Remark A9 (D3 is decoding a random code).** Take `G = F_2^n`, `T` the unit
vectors, so `ell_T` is Hamming weight. With `a_i = A_(i,0) + A_(i,1)`, the
structured element is `sum_i A_(i,0) + sum_i x_i a_i + e`. Hence D3 is
exactly the decision problem for the random `[n, k]` code spanned by the
`a_i` with Hamming-weight noise, that is, decision LPN with a `k`-bit secret
and exactly `n` samples. The dictionary item for L0 is **proved** by
inspection.

**Remark A10 (an instance is a library with one planted identity word).** In
any group, the structured D3 pair `(A, Z)` is the statement that the library
`T ∪ {A_(i,b)} ∪ {Z^-1}` contains an identity word of the shape
`A_(1,x_1) ... A_(k,x_k) · (T-word of length ell_T(E)) · Z^-1`. D3 asserts
that a library with one planted word of this shape is indistinguishable from
one in which `Z` is fresh. So LPN-type assumptions speak about *libraries
with planted relations*, which is hardness source H1 of `definitions.md`.

## 7. The definitions at L0

| Notion | Full standard library `{e_i}` | Public random library, `M = poly(n)` |
| --- | --- | --- |
| `U(m; g)` | `n`-cube bridge | law `W_m(|c|)` on a coset of `ker A` |
| dense onset | `(n/2) ln n + Theta(n)` | `Theta(n/log n)` |
| exact sampler | BRIDGE, `poly(n, m)` | none while `LCS` is hard; exact when saturated |
| D1 (HB, PF) | realized perfectly | `F` at length `r` solves `LCS(n, M, 2r)`; unachievable in the hard window |
| D2 (Hurwitz) | adjacent swaps; orbit is the multiset of gates | the same; hides nothing |
| local heat-bath | swaps and pair refresh `(i,i) -> (j,j)`; irreducible | confined to one parity vector when `2r < d_min` |
| D3 | - | decoding a random linear code (A9) |
| C-dense | applies; completion is BRIDGE | applies; completion is the infeasible step |
| planting | not needed | statistical for up to `M - n` words (A7) |

Verdict for WP1b item (iii): **every definition is non-vacuous at L0**, and
they separate two worlds cleanly. With the standard library everything is
exact and statistical. With a public random library nothing efficient exists
in the hard window, conditionally on `LCS`, and there is no setting at L0 in
which a computational assumption *buys* a public-library sampler: the
assumption is an obstruction, not a resource.

## 8. What L0 fixes for the later rungs

Stated as consequences for the plan, each **conjectured** unless marked.

1. (proved at L0) Hurwitz-type moves carry no hiding power without
   non-commutativity. A computational analogue of Hurwitz moves is an
   L1-and-above question.
2. (proved at L0, conditional on `LCS`) A decoding-type assumption on a
   public library forbids a sampler over that library. An assumption-grounded
   sampler must therefore have one of two shapes:
   - **Shape I, keyed library.** The library is produced with planted
     relations, as part of the output or of a public key; the claim is that
     planted words look like uniform identity words over that library.
     Statistically this works for a bounded number of words (A7). An
     unbounded supply over one library needs a trapdoor that samples
     preimages; none is exhibited here.
   - **Shape II, public simple library.** Finding relations is easy and the
     only obstacle is the conditional law. L0 has no robust instance of this
     shape; it needs a nonabelian conjugation-closed library.
3. The full-group library is always trivial (A7'). The difficulty of a
   library sits between "a few random elements" (finding is hard) and "the
   whole group" (trivial). Where the transvection class sits is the question
   for WP3 and WP4.

## 9. Exact checks

```sh
python3 -B experiments/20261113-computational-moves/scripts/check_l0.py \
  --out experiments/20261113-computational-moves/results.jsonl
```

Commit `3299ecd`, Python 3.12.3, standard library, about 3 s. Seeds
`17, 29, 43, 101, 202` choose test libraries and one smoke test; every
asserted fact is exact.

- `W`: recursion against the Krawtchouk form (`M <= 6`, `m <= 8`) and against
  enumeration (`M <= 4`, `m <= 6`); the pairing bound on `tau`.
- BRIDGE: the exact output probability of every word, in 9 fibers and for
  every endpoint of the full library at `(n, m) = (3,4), (3,6), (4,6)`, equals
  one over the fiber size. Smoke test at `n = 64`, `m = 400`: identity ok.
- Lemmas A1, A3 on ten libraries (five seeded, five degenerate: repeated
  columns, a zero column, `I | I`, periodic, rank deficient) by enumerating
  every word of length 4 and 6.
- A4, A5 on a seeded library with `n = 8`, `M = 12`, `d_min = 5`: blocks of
  length 1 and 2 never change the parity vector; blocks of length 3 do (38
  syndromes with two parity vectors, difference weight 6). Identity words of
  length 6 fall into 5 parity classes (21792 trivial words of 24672).
- A7(1): enumeration over **all** matrices for 12 parameter sets up to
  `(n, M, m) = (3, 6, 6)` (262144 matrices): the enumerated distance equals
  the closed form, `E_A theta_A = (2^n-1) tau(m)` exactly, and both bounds
  hold. Example `(1, 8, 4)`: `TV = 0.04009`, bounds `0.03928` and `0.04297`.
- A7(2): enumeration over all matrices for five sets with `t = 2`; the bound
  holds (for example `(1, 8, 4)`: `TV = 0.0868`, bound `0.266`).
- A8: the cube bound and the acceptance bound for `M = 6, 8, 10, 12`.

Not checked numerically: A6 and A6' (reductions), A7(3), A9, A10.

## 10. Dependencies

Proved inputs: finite Fourier analysis on `F_2^M`; Lemma P of
`proofs/c-dense.md`. Conditional input: hardness of `LCS(n, M, m)`, used only
in the sentences marked conditional. No literature theorem is used in a
proof. First unproved step: whether the Gibbs law of Lemma A1 on a random
code is efficiently samplable between the `LCS`-hard window and saturation.
