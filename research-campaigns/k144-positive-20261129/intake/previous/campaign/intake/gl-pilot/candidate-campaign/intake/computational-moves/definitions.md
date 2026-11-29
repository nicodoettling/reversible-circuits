# Definitions: gate models, targets and computational moves (WP1a)

Date: 2026-11-13. Unit WP1a of `plan.md`. Status of this file: **definitions
and conventions**, plus pointers to the statements proved in
`proofs/c-dense.md`. A definition is not a claim that the object exists.
Nothing here asserts a hardness assumption or a secure construction.

## 0. Gate models

A **gate model** is a family, indexed by a security parameter `lambda`, of

- a finite set `S` of gate symbols with a declared permutation
  `ev(s)` of `[N]` for each symbol, `G = <ev(S)>`;
- words `w = (s_1, ..., s_k)` in `S^k` with
  `eval(w) = ev(s_1) ev(s_2) ... ev(s_k)`, the rightmost factor acting first;
- fibers `Omega_S(k; g) = { w in S^k : eval(w) = g }` and their uniform laws
  `U_S(k; g)`, defined only when the fiber is nonempty.

Every symbol has equal weight. Two symbols with the same permutation are two
symbols. `nu` is the law of `ev(s)` for uniform `s`, and `p_k = nu^{*k}` is the
law of `eval(W)` for `W` uniform in `S^k`, so
`|Omega_S(k; g)| = p_k(g) |S|^k`.

`N`, `|S|`, the word length `m` and all bit lengths are functions of
`lambda`. "Efficient" means polynomial in `lambda`; each result must say how
`lambda` relates to `log N` and `m`. In a succinct model one normally takes
`lambda = Theta(log N)`, and then a quantity that is inverse-polynomial in `N`
is negligible in `lambda`. In the explicit transposition model the project has
so far used `lambda = poly(N)`. These are different guarantees and must not
be mixed.

Properties a model may or may not have (each is checked per model in WP3):

| Tag | Property |
| --- | --- |
| E1 | uniform sampling from `S` in time `poly(log N)` |
| E2 | applying `ev(s)` to a point of `[N]` in time `poly(log N)` |
| E3 | **product-transparent**: a canonical succinct representation `rep(g)` of `g = eval(w)` computable in time `poly(k, log N)`; in particular the word problem `eval(w) = id` is efficient |
| E4 | **conjugation-closed**: a map `c(s,t)` on symbols, bijective in `s` for each `t`, with `ev(c(s,t)) = ev(t)^-1 ev(s) ev(t)`, efficient |
| INV | an involution `s -> s~` on symbols with `ev(s~) = ev(s)^-1`; then `iota(s_1..s_k) = (s_k~, ..., s_1~)` is a bijection of `S^k` with `eval(iota(w)) = eval(w)^-1` |
| COSET | a normal subgroup `G_0` and `a` in `G` with `ev(S)` inside `a G_0`; then `p_k` is supported in `C_k = a^k G_0` |

A model without E3 is **product-opaque**. COSET always holds with `G_0 = G`;
the useful choice is the smallest `G_0`. For a library of involutions,
`G_0 = <ev(s) ev(t)>` has index 1 or 2.

Under E4 the **Hurwitz move** `sigma_i : (.., a, b, ..) -> (.., b, c(a,b), ..)`
at positions `i, i+1` is a bijection of `S^m` that preserves `eval`, hence a
bijection of every fiber. The **heat-bath move** `H_{i,r}` replaces positions
`i..i+r-1` by a sample of `U_S(r; g)`, `g` the product of the old block.

## 1. Targets

- **statistical-global**: a sampler whose output law is within total variation
  `epsilon` of `U_S(m; id)`.
- **computational-global** (D0): an efficient `Samp(1^lambda)` with
  `eval(Samp) = id` always, and `Samp(1^lambda) ≈_c U_S(m; id)`.

`X ≈_c Y` means: every probabilistic polynomial-time distinguisher has
advantage `|Pr[D(X)=1] - Pr[D(Y)=1]|` negligible in `lambda`. Quantitative
statements use `(t, epsilon)`: distinguishers of size `t` have advantage at
most `epsilon`. The reference law `U_S(m; id)` need not be efficiently
samplable. A reduction that needs a sample from an ideal conditional law must
say how it gets one; "hardwire it" is a nonuniform assumption and is only
available when the needed sample does not depend on the challenge.

In a product-transparent model the distinguisher can test `eval(w) = id`, so
correctness with overwhelming probability is implied by security. In a
product-opaque model it is not, and correctness is a separate requirement.

Boundary cases: `U_S(m; id)` is undefined when the fiber is empty (for
example odd `m` for transpositions; in general when `a^m` is not in `G_0`).
`m = 0` is the empty word. For `N = 2` or `|S| = 1` every notion below is
trivial.

## 2. D1: computational heat-bath

A **refresh** at block length `r` is an efficient randomized `R` with
`R(B)` in `Omega_S(r; eval(B))` for every `B` in `S^r`.

Fix a reachable `g` and write `B*` for a sample of `U_S(r; g)`.

- **Stat** (computational stationarity): `R(B*) ≈_c B*`.
- **Forget**: `R(B_0) ≈_c R(B_1)` for all `B_0, B_1` in `Omega_S(r; g)`,
  against nonuniform distinguishers with one negligible bound for all pairs.
- **HB** (pseudo-uniform refresh): `R(B) ≈_c B*` for every `B` in
  `Omega_S(r; g)`, against nonuniform distinguishers, which may therefore know
  `B`.

Lemma H in `proofs/c-dense.md`: **HB is equivalent to Stat together with
Forget.** The exact heat-bath kernel is the only kernel with both properties
perfectly. A Hurwitz move has perfect Stat and no Forget. A deterministic
canonical factorization has perfect Forget and no Stat. This is the control
required by the brief: forgetting the old block is not the property wanted.

**Factorization form** (needs E3): `R(B) = F(rep(eval(B)))`. Forget is then
perfect, and HB at `g` says `F(g) ≈_c U_S(r; g)`. The average-case versions,
for `h` drawn from a declared law on `G`, are the ones used below:

- **PF0** (no sample): `(h, F(h)) ≈_c (h, B)`, `B ~ U_S(r; h)`. Since `h`
  is computable from the word, this is a statement about the word alone.
- **PF1[k, r]** (one true sample): `(B_1, F(eval(B_1))) ≈_c (B_1, B_2)` with
  `B_1` uniform in `S^k` and `B_2 ~ U_S(r; eval(B_1))`. The distinguisher
  holds one genuinely uniform factorization, of length `k`, of the same
  element.
- **PU2[r]** (pair): `(F(h), F'(h)) ≈_c (B, B')` for `h = eval(B)`, `B`
  uniform in `S^r`, `B' ~ U_S(r; h)`, with independent coins for `F, F'`.

The general, representation-free form replaces `F` by a **completion
sampler** `Comp(w_1)` that outputs a word in
`Omega_S(r; eval(w_1)^-1)` and may read the whole prefix:

- **PF[k, r]**: `(W_1, Comp(W_1)) ≈_c (W_1, B)`, `W_1` uniform in `S^k`,
  `B ~ U_S(r; eval(W_1)^-1)`.

Control for `PF`: `Comp(w_1) = iota(w_1)` (the mirror, `C C^-1`) is perfectly
correct and is distinguished with advantage close to one by testing
`w_2 = iota(w_1)`.

## 3. D2: computational Hurwitz, defined as pseudo-mixing

Let `M` be an efficiently simulable Markov kernel on a fiber `Omega` with
stationary law `pi` (in applications `pi = U_S(m; g)` and `M` is built from
moves that preserve it exactly: Hurwitz moves under E4, cyclic rotation when
`g = id`, exact small-block heat-bath where it is efficient).

- `M` is **`(T, t, epsilon)`-pseudo-mixing from a start law `mu_0`** if
  `X_T`, the chain after `T` steps from `X_0 ~ mu_0`, satisfies
  `|Pr[D(X_T)=1] - Pr[D(pi)=1]| <= epsilon` for every distinguisher of size
  `t`.

This is the computational analogue of a mixing-time bound: true mixing
implies it, and it can hold only if the chain has no efficiently computable
slow statistic. Lemma P in `proofs/c-dense.md` makes that precise: an
efficiently decidable set with small conductance, or an efficiently computable
invariant, is a distinguisher. Pseudo-mixing is an assumption class, not a
grounded assumption; it is named so that a candidate which relies on it says
so.

Two further notions are recorded but not developed in WP1a:

- **D2.a pseudo-conjugation.** When E4 fails, `(a, b) -> (b, W)` with `W` a
  short `S`-word for `ev(b)^-1 ev(a) ev(b)`. Length changes, so the target
  must be redeclared. This is the L3 route (Q2/Q3 of the research-questions
  note).
- **Free moves.** Lemma F: any efficient map that preserves `U_S(m; id)`
  exactly may be applied after any sampler without increasing any
  distinguisher's advantage. Hurwitz moves and rotations are therefore free
  post-processing in every construction.

Link between D1 and D2 (Lemma H, corollary): if `Can(g)` is an efficient
canonical word for `g` and `M` preserves `U_S(r; g)`, then
`R = M^T ∘ Can ∘ eval` has perfect Forget, and it has Stat exactly when `M`
is pseudo-mixing from the canonical start. So a computational heat-bath can
be assembled from a canonical form plus a pseudo-mixing public chain.

## 4. D3: decoding in reflection length (template only)

Group `G`, generating set `T` closed under inversion, `ell_T(g)` the
`T`-word length. Public elements `A_(i,b)` (`1 <= i <= k`, `b` in `{0,1}`),
secret `x` in `{0,1}^k`, noise `E` drawn from a declared law with small
`ell_T(E)`. Decide between

```text
(A, A_(1,x_1) ... A_(k,x_k) E)      and      (A, U),   U uniform in G.
```

The representation of group elements, the law of `A`, and what "uniform in
`G`" means under COSET are part of an instance. The dictionary to known
problems (Hamming weight and LPN at L0, qubit weight and sympLPN at L1, rank
of `g - 1` and rank-metric decoding at L2, Cayley distance at the
transposition baseline) is **conjectured** and is checked in WP1b, WP2 and
WP3. The L0 item is **proved** (`proofs/l0-abelian.md`, Remark A9: D3 at L0
is decoding a random linear code). In every group a structured D3 instance
is a library with one planted identity word of a prescribed shape (Remark
A10). One L2 item is already **verified on small cases** in WP1a: over `F_2`
the transvection length equals `rank(g - 1)` for every element of
`GL_2`, `GL_3`, `GL_4`.

Two different sources of hardness must not be conflated when D3 is used to
ground a sampler:

- **H1, finding is hard.** With a restricted or structured library, even one
  nontrivial identity word may be hard to find; a sampler then needs a
  trapdoor, and the assumption concerns the library. This is the shape of
  sympLPN.
- **H2, finding is easy but uniform sampling is hard.** With a full
  conjugation-closed library, identity words are trivial to find (`t t`) and
  the difficulty is the conditional law. The primitive is then PF/PU2 or
  pseudo-mixing, with no trapdoor.

## 5. D4: composition statements

Proved in `proofs/c-dense.md` (author proof with exact finite checks; an
independent review is recorded in the claim ledger):

- **C-dense** (statistical). Under COSET, with `k = m - r`,
  `TV(U_S(m; id), Q_{m,r})` has an exact formula and is at most
  `eps/(1-eps)` when `p_r` is pointwise `eps`-uniform on its coset, and at
  most `(chi_r/2 + 2 chi_k chi_r)/(1 - chi_k chi_r)` in terms of chi-square
  distances. `Q_{m,r}` is: iid uniform prefix of length `k`, then a uniform
  completion of length `r`.
- **Windows.** Every cyclic window of length `m - r` of a uniform identity
  word is within that same distance of iid uniform gates.
- **Counting bound.** `chi_j <= eps` forces `|S|^j >= |G_0|/(1+eps^2)`.
- **Computational C-dense.** The sampler `(W_1, Comp(W_1))` is secure for
  `U_S(m; id)` if and only if `PF[m-r, r]` holds, up to the statistical term.
  With INV and factorization form, `PF[k,r]` is `PF1[k,r]`; for `k = r`,
  `PF1` is equivalent to `PF0` together with `PU2`. These are equivalences,
  so none of them is by itself a grounding: each restates the security of a
  specific sampler. Their use is to say exactly what a candidate-specific
  reduction from D3 must prove.
- **C-local** (not proved; conditional). `T` steps of an HB-secure refresh at
  constant block size, composed with a mixing bound for the ideal local
  chain, would give a computational-global sampler with hybrid loss
  `T * epsilon`. The missing premise is the open polynomial mixing bound of
  the ideal chain. Nothing in this run may rely on it.

## 6. Dense regime (replaces the brief's proposed nontriviality criterion)

Let `S` be a library with INV, so `nu` is symmetric, and let `m` be even.
The **density defect** is

```text
theta_m = |G_0| p_m(id) - 1 = chi_(m/2)^2 >= 0,
```

so `|Omega_S(m; id)| = (1 + theta_m) |S|^m / |G_0|`. The **`eps`-dense
regime** is `theta_m <= eps^2`.

This replaces "pointwise mixing time" in `plan.md` for three reasons, all
proved in `proofs/c-dense.md`: it is exactly the regime in which the number
of identity words equals the naive count up to the factor `1 + eps^2`; in it
every cyclic window of length up to `m/2` of a uniform identity word is
within `(eps/2 + 2 eps^2)/(1 - eps^2)` of iid uniform gates, and if some
`m_0 <= m` is already `eps`-dense the same holds for windows of length up to
`m - m_0/2`; and it is the hypothesis C-dense needs. A regime with `theta_m`
large is recorded as a control, not as a milestone.

Consequence of the counting bound: the `eps`-dense regime requires
`m >= 2 log(|G_0|/(1+eps^2)) / log |S|`. For a library of polynomially many
gates generating `S_N` or `A_N` this is `m = Omega(N)` (transpositions:
`m >= (1 - o(1)) N`), so no sampler that writes its output can be sublinear
in `N` there. Statistically dense words in time `poly(log N)` need
`log |G| = poly(log N)`. This splits the programme into two tracks:

- **Track A, small groups** (`log|G| = poly(log N)`: L0, L1, L2, S1, S2).
  The dense regime is reachable in `poly(log N)` gates and the definitions
  above apply as written.
- **Track B, large groups** (L3: wire-local gates generating `A_(2^n)`).
  Words of `poly(n)` gates are never statistically dense; "nontrivial" can
  only mean that prefixes are computationally pseudorandom, the model is
  product-opaque, and a separate target discussion is needed before any
  construction.

Which track the user wants pursued first is recorded as an open decision in
`STATE.md`; it does not block WP1b to WP4.
