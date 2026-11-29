# C-dense and the elementary lemmas behind the definitions (WP1a)

Date: 2026-11-13. Author proof by the loop agent. Exact finite checks:
`scripts/check_cdense.py`, raw output in `results.jsonl` (unit `WP1a`).
Review status is tracked in `claim-ledger.md`; until a review is recorded
there, read every "proved" below as "proved by the author".

Notation and gate-model properties (E3, E4, INV, COSET) are those of
`definitions.md`. All groups and sets are finite.

## 0. Setup

`S` is a set of symbols, `ev : S -> G`, `nu` the law of `ev(s)` for uniform
`s`, `p_k = nu^{*k}`, so `|Omega_S(k; g)| = p_k(g) |S|^k`.

**COSET.** `G_0` is a normal subgroup of `G`, `a` is in `G`, and `ev(S)` lies
in `a G_0`. Put `C_k = a^k G_0`. By normality `(a G_0)^k = a^k G_0`, so `p_k`
is supported in `C_k`. Let `u_k` be the uniform law on `C_k`, and for `g` in
`C_k`

```text
delta_k(g) = |G_0| p_k(g) - 1,       E_{u_k}[delta_k] = 0.
```

Norms are taken in `L^q(u_k)`:
`d_k = (1/2)||delta_k||_1 = TV(p_k, u_k)`, `chi_k = ||delta_k||_2`,
`eps_inf(k) = ||delta_k||_inf`. Then `d_k <= 1`, `d_k <= chi_k/2`, and
`1 + chi_k^2 = |G_0| sum_g p_k(g)^2`.

Fix `m >= 1`, `0 <= r <= m`, `k = m - r`, and assume `p_m(id) > 0` (so
`a^m` is in `G_0`).

Two laws on `S^m` together with a failure symbol:

- `U = U_S(m; id)`.
- `Q = Q_{m,r}`: draw `W_1` uniformly from `S^k`; let `h = eval(W_1)^-1`; if
  `Omega_S(r; h)` is empty output the failure symbol; otherwise draw
  `W_2 ~ U_S(r; h)` and output `(W_1, W_2)`.

## 1. Exact formula

**Lemma 1.** Let `U_1` be the law of the first `k` symbols under `U`. Then

```text
TV(U, Q) = TV(U_1, Unif(S^k))
         = (1/2) sum_{g in G} p_k(g) | p_r(g^-1)/p_m(id) - 1 |,
```

and `p_m(id) = sum_g p_k(g) p_r(g^-1)`.

*Proof.* Fix `w_1` in `S^k` with `g = eval(w_1)`. It has exactly
`p_r(g^-1)|S|^r` completions `w_2` with `(w_1,w_2)` in `Omega_S(m; id)`.
Summing `U(w) = 1/(p_m(id)|S|^m)` over them gives
`U_1(w_1) = |S|^-k p_r(g^-1)/p_m(id)`; summing over `w_1` gives the
convolution identity. If `p_r(g^-1) > 0`, both `U` and `Q` are uniform on the
completions of `w_1`, with total masses `U_1(w_1)` and `|S|^-k`, so these
words contribute `|U_1(w_1) - |S|^-k|` to `sum |U - Q|`. If
`p_r(g^-1) = 0`, `U` puts no mass on extensions of `w_1` and `Q` puts mass
`|S|^-k` on failure from this prefix; the contribution is again
`|U_1(w_1) - |S|^-k|` with `U_1(w_1) = 0`. Hence
`2 TV(U,Q) = sum_{w_1} |U_1(w_1) - |S|^-k|`, which is both the middle and,
after grouping prefixes by `g`, the right-hand expression. ∎

**Lemma 2 (normalized form).** Under COSET, inversion maps `C_k` bijectively
onto `C_r`. With `delta~_r(g) = delta_r(g^-1)` for `g` in `C_k`,

```text
delta_m(id) = E_{u_k}[ delta_k * delta~_r ],
TV(U, Q)    = E_{u_k}[ (1 + delta_k) | delta~_r - delta_m(id) | ] / ( 2 (1 + delta_m(id)) ).
```

*Proof.* For `g = a^k x`, `x` in `G_0`: `g^-1` is in `G_0 a^-k = a^-k G_0 =
a^r a^-m G_0 = a^r G_0`, using normality and `a^m` in `G_0`. The map is a
bijection because both cosets have `|G_0|` elements. Then
`1 + delta_m(id) = |G_0| p_m(id) = E_{u_k}[(1+delta_k)(1+delta~_r)]`, and the
two cross terms vanish because `delta_k` and `delta~_r` have mean zero under
`u_k`. Substituting `p_k = (1+delta_k)/|G_0|`,
`p_r(g^-1) = (1+delta~_r(g))/|G_0|` and `p_m(id) = (1+delta_m(id))/|G_0|`
into Lemma 1 gives the formula. ∎

## 2. The C-dense theorem

**Theorem (C-dense).** Assume COSET and `p_m(id) > 0`.

1. (pointwise) If `eps = eps_inf(r) < 1`, then `Q` never fails,
   `(1-eps)/(1+eps) <= U(w)/Q(w) <= (1+eps)/(1-eps)` for every `w` in
   `Omega_S(m; id)`, and `TV(U, Q) <= eps/(1-eps)`.
2. (chi-square) If `eta = chi_k chi_r < 1`, then
   `TV(U, Q) <= (d_r + eta (1 + d_k))/(1 - eta) <= (chi_r/2 + 2 eta)/(1 - eta)`.

*Proof.* (1) `p_r > 0` on `C_r`, so by Lemma 2 every prefix has a completion.
`delta_m(id) = E_{g ~ p_k}[delta~_r(g)]` lies in `[-eps, eps]`, and
`U(w)/Q(w) = U_1(w_1) |S|^k = (1 + delta~_r(g))/(1 + delta_m(id))`. By
Lemma 2 in the form
`TV = E_{g~p_k}|delta~_r(g) - delta_m(id)| / (2(1+delta_m(id)))`, the
numerator is at most `2 eps` and the denominator at least `2(1-eps)`.

(2) By Cauchy-Schwarz and Lemma 2, `|delta_m(id)| <= ||delta_k||_2
||delta~_r||_2 = eta`. Since `1 + delta_k >= 0`,

```text
E[(1+delta_k)|delta~_r - delta_m(id)|]
   <= E|delta~_r| + |delta_m(id)| + E|delta_k delta~_r| + |delta_m(id)| E|delta_k|
   <= 2 d_r + eta + eta + 2 eta d_k .
```

Divide by `2(1 + delta_m(id)) >= 2(1 - eta)`. The second inequality uses
`d_r <= chi_r/2` and `d_k <= 1`. ∎

## 3. Auxiliary facts about the unconditioned walk

**Lemma 3 (pointwise from chi-square).** Under COSET, for `j = j_1 + j_2`
and `g` in `C_j`,

```text
delta_j(g) = E_{h ~ u_{j_1}}[ delta_{j_1}(h) delta_{j_2}(h^-1 g) ],
```

so `eps_inf(j) <= chi_{j_1} chi_{j_2}`. If `nu` is symmetric
(`nu(x) = nu(x^-1)`, for example under INV), then
`|G_0| p_{2j}(id) - 1 = chi_j^2`.

*Proof.* `p_j(g) = sum_{h in C_{j_1}} p_{j_1}(h) p_{j_2}(h^-1 g)`, and
`h -> h^-1 g` is a bijection from `C_{j_1}` onto
`a^{-j_1} G_0 a^j G_0 = C_{j_2}`. Multiply by `|G_0|`, expand, and drop the
mean-zero cross terms. Cauchy-Schwarz gives the bound, the second factor
having norm `chi_{j_2}` by the bijection. If `nu` is symmetric then `ev(S)`
meets both `a G_0` and `a^-1 G_0`, so `a^2` is in `G_0` and `id` is in
`C_{2j}`; moreover `p_j(h^-1) = p_j(h)`, and at `g = id`, `j_1 = j_2 = j` the
expectation is `E[delta_j^2]`. ∎

**Lemma 4 (monotonicity).** `chi_{k+1} <= chi_k`.

*Proof.* `delta_{k+1}(g) = E_{s}[delta_k(g ev(s)^-1)]` for `g` in `C_{k+1}`.
By Jensen, `delta_{k+1}(g)^2 <= E_s[delta_k(g ev(s)^-1)^2]`. Average over
`g` in `C_{k+1}`; for each `s`, `g -> g ev(s)^-1` is a bijection onto
`C_k`. ∎

**Corollary D (dense regime).** Let `nu` be symmetric, `m` even,
`theta_m = |G_0| p_m(id) - 1 = chi_{m/2}^2`. If `theta_{m_0} <= eps^2 < 1` and
`m >= m_0`, then with `r = m_0/2`:

```text
TV(U_S(m; id), Q_{m,r}) <= (eps/2 + 2 eps^2)/(1 - eps^2).
```

*Proof.* `chi_r <= eps`, and `chi_k <= chi_r` by Lemma 4 since
`k = m - r >= r`. Apply part 2 of the theorem with `eta <= eps^2`. ∎

**Corollary W (windows).** Cyclic rotation
`(s_1, ..., s_m) -> (s_2, ..., s_m, s_1)` is a bijection of
`Omega_S(m; id)`, because `s_2 ... s_m s_1 = ev(s_1)^-1 (s_1 ... s_m) ev(s_1)`.
So under `U` every cyclic window of `k = m - r` consecutive symbols has law
`U_1`, and by Lemma 1 its distance from `Unif(S^k)` is exactly `TV(U, Q_{m,r})`.
Shorter windows are marginals and are at least as close. In the setting of
Corollary D, every cyclic window of length at most `m - m_0/2` is within
`(eps/2 + 2 eps^2)/(1 - eps^2)` of iid uniform gates.

**Proposition N (counting bound).** If `chi_j <= eps` then
`|S|^j >= |supp p_j| >= |G_0|/(1 + eps^2)`. Hence, for symmetric `nu` and even
`m`, `theta_m <= eps^2` forces

```text
m >= 2 log( |G_0| / (1 + eps^2) ) / log |S| .
```

*Proof.* `1 = (sum_{g in supp} p_j(g))^2 <= |supp p_j| sum_g p_j(g)^2
= |supp p_j| (1 + chi_j^2)/|G_0|`. ∎

**Corollary N1 (transpositions).** For all transpositions of `S_N`,
`|G_0| = N!/2` and `|S| = N(N-1)/2`, so the `1/2`-dense regime needs
`m >= 2 ln(N!/2.5)/ln(N(N-1)/2) = (1 - o(1)) N`. A sampler that writes a
dense-regime word in this model takes time `Omega(N)`. The same counting
gives `m = Omega(N)` for every library of at most `N^c` symbols with
`|G_0| >= N!/2`, with a constant depending on `c`. Likewise, a dense-regime
word of `poly(log N)` symbols with `poly(log N)`-bit descriptions requires
`log |G_0| = poly(log N)`.

Numerical values of the bound (`results.jsonl`, record
`symmetric_counting_bound`): `m >= 0.745 N` at `N = 10`, `0.901 N` at
`N = 10^3`, `0.951 N` at `N = 10^6`.

## 4. Computational consequences

A distinguisher is any function to `{0,1}`; advantage of `D` between `X` and
`Y` is `adv_D(X, Y) = |Pr[D(X)=1] - Pr[D(Y)=1]|`.

**Theorem C (computational C-dense).** Let `Comp` map each `w_1` in `S^k` to a
random element of `Omega_S(r; eval(w_1)^-1)` or to failure, and let
`Samp = (W_1, Comp(W_1))` with `W_1` uniform in `S^k`. For every `D`,

```text
| adv_D(Samp, U_S(m; id)) - adv_D(Samp, Q_{m,r}) | <= TV(U_S(m; id), Q_{m,r}).
```

`adv_D(Samp, Q_{m,r})` is exactly the advantage of `D` in the game
`PF[k, r]` of `definitions.md`. So `Samp` is secure for `U_S(m; id)` if and
only if `PF[k, r]` holds, each up to the additive term bounded in the C-dense
theorem.

*Proof.* The ideal side `(W_1, B)` of `PF[k, r]` has law `Q_{m,r}` by
definition, and `|Pr[D(U)=1] - Pr[D(Q)=1]| <= TV(U,Q)`. ∎

**Remark C1 (one-sample form).** Assume INV. `B_1 = iota(W_1)` is uniform in
`S^k` and `eval(B_1) = eval(W_1)^-1 = h`. If `Comp(w_1) = F(rep(h))`, then
`PF[k, r]` is the statement `(B_1, F(eval(B_1))) ≈_c (B_1, B_2)`,
`B_2 ~ U_S(r; eval(B_1))`, which is `PF1[k, r]`.

**Proposition C2 (`PF1 = PF0 + PU2` at `k = r`).** Assume INV and E3. Let
`h = eval(B)` for `B` uniform in `S^r`, `B' ~ U_S(r; h)`, and `F, F'`
independent runs. For a class of distinguishers closed under composition with
`F` and `eval`:

- if `F(h)` is `e_0`-indistinguishable from `B` (this is `PF0` for
  `h ~ p_r`) and `(F(h), F'(h))` is `e_2`-indistinguishable from `(B, B')`
  (`PU2[r]`), then `(B, F(h))` is `(e_0 + e_2)`-indistinguishable from
  `(B, B')` (`PF1[r, r]`);
- if `PF1[r, r]` holds with `e_1`, then `PF0` holds with `e_1` and `PU2[r]`
  with `2 e_1`.

*Proof.* Given `X` in `S^r`, the map `X -> (X, F(eval(X)))` sends `B` to
`(B, F(h))` and `F'(h)` to `(F'(h), F(h))`. So `PF0` gives
`(B, F(h)) ≈ (F'(h), F(h))` with loss `e_0`, and `PU2` gives
`(F'(h), F(h)) ≈ (B, B')` with loss `e_2`, using that `(B, B')` is
exchangeable. Conversely, dropping the first coordinate of `PF1` gives `PF0`
(the second coordinate of `(B, B')` is uniform in `S^r`); then
`(F'(h), F(h)) ≈ (B, F(h))` by the map above with loss `e_1`, and
`(B, F(h)) ≈ (B, B')` by `PF1`. ∎

**Remark C3 (no reduction to the unaided form).** `(B, iota(B'))` has law
exactly `Q_{2r,r}` (iid half, then a uniform completion), not `U_S(2r; id)`.
So `PU2[r]` says that the symmetric sampler `F(h) iota(F'(h))`, `h ~ p_r`, is
secure for `U_S(2r; id)` up to the additive term `TV(U_S(2r; id), Q_{2r,r})`
of the C-dense theorem (for example `2/15` for `S_4`, `r = 2`). *Corrected
2026-11-13: the earlier claim "exactly `U_S(2r; id)`" was refuted by the R1
reviewer's checker.* Theorem C and
Proposition C2 are therefore equivalences between restatements of sampler
security; none is a grounding. The argument does **not** derive `PF1` from
`PF0` alone: that would need a reduction to produce a true sample of
`U_S(r; h)` for the challenge's `h`, which is the missing primitive itself.
Whether `PF0` implies `PF1` for natural `F` is **unresolved**; no separating
example is known to the author.

**Lemma F (free moves).** Let `M` be a randomized map on `Omega_S(m; id)`
with `M(U) = U` in law. For every sampler output `X` and every `D`,
`adv_D(M(X), U) = adv_{D∘M}(X, U)`. In particular `TV(M(X), U) <= TV(X, U)`,
and if `M` is efficient then `X ≈_c U` implies `M(X) ≈_c U`.

*Proof.* `Pr[D(U)=1] = Pr[D(M(U))=1] = Pr[(D∘M)(U)=1]`. ∎

Maps that preserve `U_S(m; id)` exactly: cyclic rotation (always); Hurwitz
moves and their inverses (E4); `iota` (INV); simultaneous relabeling of all
symbols by a bijection of `S` induced by an automorphism of `G`; exact
heat-bath on any block.

**Lemma H (heat-bath = stationary + forgetful).** Fix `g` and `r`, let
`B*` ~ `U_S(r; g)`, and let `R` map `Omega_S(r; g)` to itself. For a fixed
class of distinguishers:

- if `adv(R(B*), B*) <= e_1` (Stat) and `adv(R(B_0), R(B_1)) <= e_2` for all
  `B_0, B_1` (Forget), then `adv(R(B), B*) <= e_1 + e_2` for every `B` (HB);
- if `adv(R(B), B*) <= e` for every `B`, then Stat holds with `e` and Forget
  with `2e`.

*Proof.* For the first claim,
`|Pr[D(R(B))] - Pr[D(B*)]| <= |Pr[D(R(B))] - E_{B*}Pr[D(R(B*))]| +
|Pr[D(R(B*))] - Pr[D(B*)]|`; the first term is an average over `B_1 = B*` of
differences each at most `e_2`. For the second, Forget is the triangle
inequality and Stat is the average over `B = B*`. ∎

If both hold perfectly, the law of `R(B)` does not depend on `B` and is
stationary, hence equals `U_S(r; g)`: the exact heat-bath kernel is the only
one. A bijection preserving the fiber has `e_1 = 0` and, when the fiber has
more than one element, `e_2 = 1`. A deterministic `R` that depends only on
`g` has `e_2 = 0` and `e_1 = 1 - 1/|Omega_S(r; g)|`.

**Corollary H1.** Let `Can(g)` be a fixed word in `Omega_S(r; g)` and `M` a
kernel preserving `U_S(r; g)`. `R = M^T ∘ Can ∘ eval` has `e_2 = 0`, and its
Stat advantage equals the pseudo-mixing advantage of `M` after `T` steps from
the point mass at `Can(g)`.

*Proof.* `R(B*)` has the law of `M^T(Can(g))`. ∎

**Lemma P (what breaks pseudo-mixing).** Let `M` have stationary law `pi` on
`Omega`, `A` a subset with `pi(A) > 0`, `pi_A = pi(. | A)`, and
`Phi(A) = Pr_{X_0 ~ pi_A}[X_1 not in A]`.

- If `mu_0 <= C pi_A` pointwise, then
  `Pr_{mu_0}[X_T not in A] <= C T Phi(A)`, so the indicator of `A`
  distinguishes `X_T` from `pi` with advantage at least
  `pi(A^c) - C T Phi(A)`.
- If `I` is a function with `I(X_1) = I(X_0)` almost surely, then for every
  set `Z`, `Pr[I(X_T) in Z] = mu_0(I in Z)`, and the advantage is at least
  `|mu_0(I in Z) - pi(I in Z)|`.

So an efficiently decidable low-conductance set, or an efficiently computable
invariant whose start value is atypical, refutes pseudo-mixing from that
start.

*Proof.* `Pr_{pi_A}[exists t <= T : X_t not in A] <=
sum_{t=1}^T Pr_{pi_A}[X_{t-1} in A, X_t not in A] <=
sum_t Pr_{pi}[X_{t-1} in A, X_t not in A]/pi(A) = T Phi(A)`, using
`pi_A <= pi/pi(A)` and stationarity. Multiply by `C` for `mu_0`. The second
item is immediate. No reversibility is used. ∎

## 5. Boundary cases and falsification attempts

- `r = m`: the prefix is empty and `Q = U`; the formula gives `0`.
  `r = 0`: `Q` is an iid word and fails unless it is an identity word;
  the formula gives `1 - p_m(id)`. Both are asserted in the checker.
- `m` odd with period two, or more generally `a^m` not in `G_0`: `U` is
  undefined and nothing is claimed. Aperiodic libraries (`GL_3`, `GL_4` over
  `F_2`) are checked at odd `m` as well.
- `N = 2` and `F_2^1`: `|S| = 1`, `G_0` trivial, every `delta_k = 0`,
  `TV = 0`. Checked.
- `S_3` and `GL_2(F_2)`: `p_r` is uniform on its coset for every `r >= 1`,
  so `TV = 0` for every even `m` and `1 <= r <= m`. Checked.
- A prefix with no completion: `S_4`, `m = 4`, `r = 1` has failure mass
  `4/9` and `TV = 4/9`; the formula and the literal enumeration agree.
- The pointwise bound is vacuous until `eps_inf(r) < 1` and the chi-square
  bound until `chi_k chi_r < 1`; the checker asserts each only when its
  hypothesis holds. For `r = m/2` the chi-square bound is nearly tight on
  the larger cases (`GL_4(F_2)`, `m = 20`: `TV = 8.504e-4`, bound
  `8.544e-4`).
- Proposition C2's exchangeability step: `(B, B')` is exchangeable because
  `Pr[B = b, B' = b'] = |S|^-r / |Omega_S(r; eval b)|` whenever
  `eval b = eval b'`, which is symmetric in `(b, b')`. *Corrected
  2026-11-13:* the earlier reason, "uniform on pairs of words with equal
  product", is false; pair masses depend on the fiber size (R1 reviewer's
  checker).

Not covered: non-normal coset structure (COSET is a hypothesis, not derived
for arbitrary `S`); libraries with repeated or weighted symbols beyond the
equal-weight convention; any statement about efficiency of sampling
`U_S(r; h)`.

## 6. Exact checks

Command (repository root, commit `3299ecd`, Python 3.12.3, standard library,
no randomness):

```sh
python3 -B experiments/20261113-computational-moves/scripts/check_cdense.py \
  --out experiments/20261113-computational-moves/results.jsonl
```

Models: transpositions of `S_2 .. S_6`; unit vectors of `F_2^n` for
`n = 1, 3, 6, 10`; transvections of `GL_n(F_2)` for `n = 2, 3, 4`. For every
model and every `2 <= m <= kmax`, `0 <= r <= m` the script computes
`TV(U, Q_{m,r})` exactly from Lemma 1 and asserts: the convolution identity;
support in `C_k`; both bounds of the theorem whenever their hypotheses hold;
Lemma 3 including the return identity; Lemma 4; Proposition N; and that the
least dense `m` respects the counting bound. For the tiny cases it enumerates
every word and asserts that the literal `TV(U,Q)`, the prefix-marginal
distance, and the distances of two rotated windows all equal the formula.
Mandatory counts `27`, `120`, `3936` are reproduced. All assertions pass.

Selected exact values:

| Model | `m` | `r` | `TV(U, Q)` |
| --- | ---: | ---: | --- |
| `S_3` | 4 | 2 | 0 |
| `S_4` | 4 | 2 | 2/15 |
| `S_4` | 4 | 1 | 4/9 (failure mass 4/9) |
| `S_4` | 6 | 3 | 20/369 |
| `F_2^3` unit vectors | 6 | 3 | 14/549 |
| `GL_3(F_2)` transvections | 4 | 2 | 116/651 |

Least even `m` in the `eps`-dense regime and the counting lower bound:

| Model | `eps^2 = 1/4` | `1/100` | `1/10^4` | counting bound at `1/4` |
| --- | ---: | ---: | ---: | ---: |
| `S_4` transpositions | 4 | 8 | 12 | 2.52 |
| `S_5` | 8 | 12 | 18 | 3.36 |
| `S_6` | 10 | 16 | 26 | 4.18 |
| `F_2^6` unit vectors | 8 | 16 | 28 | 3.62 |
| `F_2^10` unit vectors | 18 | 32 | 52 | 5.22 |
| `GL_3(F_2)` transvections | 6 | 8 | 14 | 3.22 |
| `GL_4(F_2)` transvections | 8 | 12 | 18 | 4.16 |

Side observation, **empirical** and finite: on `GL_n(F_2)`, `n = 2, 3, 4`,
the library word length of every element equals `rank(g - 1)`, the diameter
is `n`, and `chi_k^2` contracts by about `1/9` (`n = 3`) and `0.184`
(`n = 4`) per step. These are finite facts; no asymptotic statement about
`GL_n(F_2)` is inferred from them here.

## 7. Dependencies and first unproved step

Proved inputs used: none beyond finite group theory, Cauchy-Schwarz and
Jensen. No literature theorem, no mixing bound, and no historical
irreducibility claim is used.

First unproved step for the programme, stated as a standalone problem:

> **Problem PF.** Exhibit a product-transparent gate model in the dense
> regime with `log |G| = poly(log N)`, and an efficient `F`, such that
> `PF1[r, r]` (equivalently `PF0` and `PU2[r]`) follows from an assumption
> that is stated without reference to `F`'s output being pseudorandom; or
> show that for a named natural model an efficient exact sampler for
> `U_S(r; h)` exists, in which case no assumption is needed there.
