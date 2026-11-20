# U1 calibration: statements under test

Frozen 2026-11-20 by the coordinator.  Every statement below has status
`conjectured`.  Each is to be proved, refuted with a checked witness, or
repaired to the weakest correct form.  Nothing here is known to be true.

## Conventions

- `[N] = {1,...,N}`.  Permutations are maps on `[N]`; products act rightmost
  first.  `T_N` is the set of the `M = N(N-1)/2` transpositions of `S_N`.
- A *library* is a triple `(S, G, phi)`: a finite set `S` of symbols, a group
  `G`, and a map `phi: S -> G`.  Unless a statement says otherwise, `phi` need
  not be injective and `phi(S)` need not be closed under inverses.  For a word
  `w = (w_1,...,w_m)` in `S^m`, `ev(w) = phi(w_1) ... phi(w_m)`.
- `Omega_S(m;g) = { w in S^m : ev(w) = g }`.  `U_S(m;g)` is the uniform law on
  `Omega_S(m;g)` when that set is nonempty.
- Transposition model: `S = T_N`, `G = S_N`, `phi` the inclusion.
  `Omega(N,m) = Omega_{T_N}(m;id)` and `U(N,m)` is the uniform law on it.
- `TV` is total variation distance between laws on `S^m`.
- `lambda = ceil(log_2 N)`.  *Negligible* means smaller than every inverse
  polynomial in `lambda`, eventually.
- Random-bit model: independent fair bits.  State expected versus worst-case
  cost.

## Statement A (transposition control)

For even `m >= 2` and `N >= m`, let `A(N,m)` be the set of words in `T_N^m`
whose letters are `m/2` distinct, pairwise disjoint transpositions, each
occurring exactly twice.  Let `D(N,m)` be the uniform law on `A(N,m)`.

Let `Q(N,m)` be the law of the word obtained as follows: draw a uniform
perfect matching of the positions `{1,...,m}`, draw an independent uniform
transposition for each matched pair, and write each pair's transposition at
both of its positions.

- **A1.**  `A(N,m)` is a subset of `Omega(N,m)`, and
  `|A(N,m)| = (m-1)!! N! / ((N-m)! 2^(m/2))`.
- **A2.**  There are explicit constants `C, c > 0` such that for all even
  `m >= 2` and all `N` with `m^2 <= c N`,

  ```text
  TV(U(N,m), D(N,m)) <= C m^2 / N.
  ```

  If this shape cannot be proved, prove the best explicit bound whose range of
  validity contains all pairs with `m <= N^(1/4)`, and say what blocks the
  sharper form.  The bound must hold for every `(N,m)` in its stated range,
  not only asymptotically.
- **A3.**  State and prove the corresponding bound for `TV(U(N,m), Q(N,m))`.
  `Q` is not supported on identity words; quantify `Q(Omega(N,m)^c)`.
- **A4.**  Decide whether A2 is sharp: is there `c' > 0` with
  `TV(U(N,m), D(N,m)) >= c' m^2 / N` whenever `m >= 4` and `m^2 <= cN`?
  Determine `lim_{N -> infinity} N * TV(U(N,m), D(N,m))` for fixed `m`, if it
  exists.
- **A5.**  Give an exact sampler for `D(N,m)` and its cost in the random-bit
  model, for `N = 2^lambda` and for general `N`.  Conclude, or refute: for
  `m <= lambda^a` with fixed `a`, `U(N,m)` is within negligible TV of a law
  samplable in time `poly(m, lambda)` whose output has identity product on
  every execution.
- **A6.**  Boundary cases: `m = 0`, `m = 2`, odd `m`, `N < m`, `N = 2`,
  `N = 3`.
- **A7 (author only).**  Relation to the project records S-SPARSE and
  S-SPARSE-OLD in `notes/project-map/RESULTS.md`: say whether A2 follows from
  them, with which constants and onset, or whether a direct proof is needed.

## Statement B (locality)

Let `(S,G,phi)` be a library.  `Cay(G,S,phi)` is the directed multigraph on
`G` with one edge labeled `s` from `g` to `g phi(s)` for every `g in G` and
`s in S`.  Let `d(g,h)` be the distance in the underlying undirected graph and
`B_r = { g : d(e,g) <= r }`, taken with the induced labeled directed edges and
rooted at the identity `e`.

- **B1.**  For every `w` in `Omega_S(m;id)`, every prefix product
  `ev(w_1,...,w_i)`, `0 <= i <= m`, lies in `B_floor(m/2)`.
- **B2.**  Let `(S,G,phi)` and `(S,G',phi')` be two libraries on the same
  symbol set.  Suppose there is a bijection `f: B_r -> B'_r` with `f(e) = e'`
  such that for all `g,h in B_r` and `s in S`: `g phi(s) = h` if and only if
  `f(g) phi'(s) = f(h)`.  Then `Omega_S(m;id) = Omega'_S(m;id)` as subsets of
  `S^m` for every `m <= 2r+1`, and hence `U_S(m;id) = U'_S(m;id)`.
- **B3.**  Decide whether the radius in B2 is optimal, and whether the
  hypotheses can be weakened or must be strengthened (directed versus
  undirected distance, non-injective `phi`, `phi(S)` not closed under
  inverses).
- **B4.**  Quotients.  Let `pi: G -> H` be a surjective homomorphism and
  `phi_H = pi o phi`.  Then `Omega_{S,G}(m;id)` is contained in
  `Omega_{S,H}(m;id)`.  State and prove a condition on `ker pi` under which
  equality holds for all lengths up to `m`, and say whether it is necessary.
- **B5.**  State precisely, and prove, the sense in which at `m = poly(lambda)`
  no global parameter of `G` (order, spectral gap, diameter) affects
  `U_S(m;id)` except through the relations of length at most `m`.

## Statement C (sampler implies finder)

Fix a family of libraries `(S_lambda, G_lambda, phi_lambda)`, a length
`m = m(lambda)`, and for each `lambda` a set `T_lambda` of words in
`S_lambda^m`, called *declared-trivial*.  Intended examples: the words
reducible to the empty word by a declared set `R` of relations, such as
cancellation of `s s^-1` and commutation of declared commuting pairs; in the
abelian model, the words in which every symbol occurs an even number of times.
Write `U = U_S(m;id)` and `delta = U(T^c)`, the mass that the uniform
identity-word law puts outside `T`.

- **C1 (statistical).**  If the output law `P` of an algorithm satisfies
  `TV(P,U) <= eps`, then the algorithm outputs an identity word outside `T`
  with probability at least `delta - eps`.
- **C2 (computational).**  Suppose membership in `T` is decidable in time
  `poly(lambda)`.  If an efficient sampler outputs an identity word on every
  execution, and the single test "is the word in `T`" has distinguishing
  advantage at most `eps` between the sampler and `U`, then the sampler
  outputs an identity word outside `T` with probability at least
  `delta - eps`.  Consequently, under a fixed public library with no trapdoor,
  the assumption "no efficient algorithm outputs an identity word of length
  `m` outside `T` with probability more than `eta`" implies that every
  efficient exact-identity sampler is distinguished from `U` with advantage at
  least `delta - eta`.
- **C3.**  Decide whether efficiency of the test for `T` is needed in C2: can
  a sampler be computationally indistinguishable from `U` and still output
  only declared-trivial words when `T` is not efficiently recognizable?  Give
  the precise statement or a counterexample model.
- **C4 (dichotomy).**  For each library and length, either `delta` is
  negligible, in which case sampling `U` up to negligible error reduces to
  sampling `U` conditioned on `T`; or every sampler meeting the fixed-library
  contract is a finder of identity words outside `T`.  State this with
  explicit error terms, including `q` independent samples.
- **C5 (instances).**
  - (i) *(author only)* Abelian: `G = (F_2)^n`, `S` the columns of a public
    matrix.  Relate C1 and C2 to light-codeword search and to Proposition A6
    of `experiments/20261113-computational-moves/proofs/l0-abelian.md`, as
    corrected by
    `experiments/20261113-computational-moves/reviews/20261114-audit/reconciliation-v1.md`.
  - (ii) Transpositions, with `T` the set of words reducible to the empty word
    by `t t = empty` and commutation of disjoint transpositions.  Compute or
    bound `delta` and compare with Statement A.
  - (iii) A library of two matrices and their inverses, with `T` the freely
    trivial words.  State what C2 says about collision resistance of the
    associated Cayley hash function.

## Exact checks requested

- **E1.**  `|Omega(N,m)|` exactly, by two independent methods, for all
  `2 <= N <= 12` and even `m <= 12` at least.  Regression values:
  `|Omega(3,4)| = 27`, `|Omega(4,4)| = 120`, `|Omega(4,6)| = 3936`.
- **E2.**  Exact rational `TV(U(N,m), D(N,m))` on the same grid where
  `N >= m`, and as far beyond it as the methods allow.  Larger `N` matters
  more than larger `m`.  Tabulate `N * TV` against `N` for each fixed `m`.
- **E3.**  Exact `TV(U(N,m), Q(N,m))` and `Q(Omega^c)` for the cases small
  enough to enumerate.
- **E4.**  For Statement B: at least three pairs of libraries with isomorphic
  rooted labeled balls of some radius `r` but different groups.  Compare the
  identity-word sets for all `m <= 2r+1` and report the first `m` at which
  they differ.  Include one library with `phi(S)` not closed under inverses
  and one with non-injective `phi`.
- **E5.**  For Statement C: exact `delta` in instance C5(ii) on the E1 grid,
  and in one small abelian instance.
