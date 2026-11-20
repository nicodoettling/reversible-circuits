# Statement A (transposition control): theorems and proofs

Role `u1-author-a`, run `experiments/20261120-alt-generator-hardness`, unit U1.
Statements under test: `u1/statements.md`, Statement A (A1 to A7).

Status labels follow `AGENTS.md`.  `proved` below means: a complete proof is
written in this file by the author.  It has not yet been reviewed by another
model family; the coordinator decides the ledger status.  Everything that is
only checked by computation is labelled `empirical`, and what is neither is
labelled `conjectured` or `conditional`.

Target distributions.  `U(N,m)`: the global fixed-length uniform law on
`Omega(N,m)`.  Comparison laws: `D(N,m)` (uniform on `A(N,m)`), `Q(N,m)`
(matching law, not supported on identity words).  No Markov chain and no
mixing statement occurs in this file.

## 0. Results

Throughout: `m = 2n >= 2` is even, `N >= 2`,

```text
W      = |Omega(N,m)|
N'     = N - m + 1                      (used only when N >= m)
rho    = 2 m (m-2) / (3 N')
TV     = TV(U(N,m), D(N,m))             (defined when N >= m)
(x)_j  = x (x-1) ... (x-j+1)            falling factorial, (x)_0 = 1
rise(x,j) = x (x+1) ... (x+j-1)         rising factorial, rise(x,0) = 1
h(v,k) = number of words of length k over T_v with product id whose
         support graph is connected with vertex set [v]        (Section 3)
```

(In this table `#X` is the number of elements of `X`.)

| # | claim | status | where |
|---|---|---|---|
| A1 | `A(N,m)` is a subset of `Omega(N,m)`; `#A(N,m) = (m-1)!! (N)_m / 2^n` | proved | Prop. 2.1 |
| – | `TV = 1 - #A(N,m) / W` for `N >= m` | proved | Lemma 2.2 |
| A2/A4 | for all `N >= m`: `rho/(1+rho) <= TV <= M1(N,m)`, `M1` an explicit finite sum | proved | Prop. 4.1, Thm. 5.3 |
| A2 | for `N >= 4m^2`: `TV <= rho < (2/3) m^2/N`; the constant `2/3` is best possible | proved | Thm. A.8 |
| A2 | for `N >= 4m^2`, by the first-moment method alone: `TV <= rho (N/(N-m+2))^3 + 6.3 m(m-2)(m-4)/N'^2 <= min{ rho (1 + 14 m/N), (3/4) m^2/N }` | proved | Thm. 6.4 |
| A2 | for `N >= 2m^2`: `TV <= m^2/N` | proved | Thm. 6.5 |
| A2 | constants `(c,C) = (1/4, 2/3)` and `(1/2, 1)`; for all `N >= m`: `TV <= 2 m^2/N`; for `m <= N^(1/4)`: `TV <= (2/3) m^2/N <= (2/3) N^(-1/2)` | proved | Cor. 6.6, Thm. A.8 |
| A4 | sharp: `TV >= m^2/(3N+m^2)` for `m >= 4`, so `TV >= (4/13) m^2/N` when `N >= 4m^2`; `TV = 0` for `m = 2` | proved | Thm. 7.1 |
| A4 | `lim_{N->oo} N * TV = 2m(m-2)/3` for every fixed even `m`; uniformly `rho/(1+rho) <= TV <= rho` for `N >= 4m^2` | proved | Thm. 7.1, Thm. A.8 |
| A3 | `Q(A) = q_A = (N)_m/(N(N-1))^n`, `Q` conditioned on `A` is `D`, `TV(Q,D) = 1 - q_A <= m(m-2)(2N-1)/(4N(N-1))` | proved | Prop. 8.2 |
| A3 | `E1 (1 - m(m-2)(2N-3)/(4N(N-1))) <= Q(Omega^c) <= E1 = m(m-2)(N-2)/(6N(N-1))`, equality for `m = 4` | proved | Prop. 8.4 |
| A3 | for `N >= 4m^2`, `m >= 4`: `(m(m-2)/(3N)) (1 - (3/4) m^2/N) <= TV(U,Q) <= (m(m-2)/(3N)) (1 + 6.8 m^2/N)`; `N*TV(U,Q) -> m(m-2)/3` | proved | Thm. 8.6 |
| A5 | exact sampler for `D`; expected bits `lam*2^lam*sum_{j<m} 1/(N-j) + (matching part) <= lam m 2^lam/N' + (m-2) ceil(log2(m-1))`; worst case unbounded, necessarily for `N >= 3` | proved | Props. 9.1, 9.2 |
| A5 | for `m <= lam^a`: `U(N,m)` is within negligible TV of a law samplable in (expected, or after truncation worst-case) time `poly(m,lam)`, identity product on every execution | proved | Thm. 9.4 |
| A6 | boundary cases `m = 0`, `m = 2`, odd `m`, `N < m`, `N = 2`, `N = 3` | proved | Section 10 |
| A7 | A2 does not follow from the statements S-SPARSE / S-SPARSE-OLD; it follows from two lemmas inside the S-SPARSE-OLD proof plus a bound on connected counts | proved (the negative part), conditional (the bound obtained with the imported DYZ majorant) | Section 11 |
| – | `TV <= rho` also for `m <= N < 4m^2` | conjectured, empirical support | Section 12 |
| – | `sup_{N >= m} N*TV/m^2 = 2/3` (not attained); proved: the supremum over `N >= 4m^2` is `2/3`, and over `N >= m` it lies in `[2/3, 2]` | conjectured, empirical support | Section 12 |
| – | for every even `4 <= m <= 200` and every `N >= (5/4) m^2`: `TV <= m^2/N` | proved for this finite set of `m` by exact computation (computer-assisted) | Section 12 |

**Main theorem (A1, A2, A4 as proved).**  Let `m = 2n >= 2` be even and
`N >= m`.  Put `N' = N-m+1` and `rho = 2m(m-2)/(3N')`.  Then:

1. `A(N,m)` is a subset of `Omega(N,m)`, `|A(N,m)| = (m-1)!! (N)_m/2^n`, and
   `TV(U(N,m),D(N,m)) = 1 - |A(N,m)|/|Omega(N,m)|`.
2. `rho/(1+rho) <= TV(U(N,m),D(N,m)) <= M1(N,m)`, with `M1` as in Theorem 5.3.
3. If `N >= 4m^2`: `TV <= rho`, hence `TV < (2/3) m^2/N`; no constant smaller
   than `2/3` is possible in A2 (Theorem A.8).  The first-moment method alone
   gives, on the same range,
   `TV <= rho (N/(N-m+2))^3 + 6.3 m(m-2)(m-4)/N'^2 <= min{ rho (1 + 14m/N), (3/4) m^2/N }`
   (Theorem 6.4).
4. If `N >= 2m^2`: `TV <= m^2/N`.  Without any further condition: `TV <= 2m^2/N`.
5. If `m >= 4`: `TV >= m^2/(3N+m^2)`.  For fixed `m`:
   `N * TV -> 2m(m-2)/3` as `N -> oo`.

Items 1, 2, 4, 5 and the second half of item 3 are proved in Sections 2 to 7
(first-moment method).  The first half of item 3 is proved in Appendix A
(exponential formula), which also contains an independent second proof of
A2 on `N >= 4m^2` with `C = 4/5`.

No hypothesis other than those displayed is used; no asymptotic notation
hides a constant; every bound holds for every `(N,m)` in its stated range.

Nothing in Statement A was found to be false as written.  Three points need a
precise reading and are fixed below: the formula in A1 for `N < m` (read
`N!/(N-m)!` as `(N)_m = 0`), the restriction `m >= 4` in A4 (for `m = 2` the
distance is 0), and "samplable in time `poly`" in A5 (an exact sampler for
`D(N,m)` cannot have a bounded worst-case number of fair bits when `N >= 3`).

## 1. Conventions

- `[N] = {1,...,N}`; permutations are maps on `[N]`; products act rightmost
  first: `ev(w) = w_1 w_2 ... w_m`, `ev(w)(x) = w_1(w_2(...w_m(x)))`.
- `T_N`: the `M = N(N-1)/2` transpositions of `S_N`.  For a finite set `V`,
  `T_V` is the set of transpositions of `Sym(V)`.
- `Omega(N,m) = { w in T_N^m : ev(w) = id }`, `U(N,m)` uniform on it.
- Added convention: for laws `P, P'` on a finite set,
  `TV(P,P') = max_E |P(E) - P'(E)| = sum_w (P(w) - P'(w))^+`
  `= (1/2) sum_w |P(w) - P'(w)|`.
- Added convention: `(-1)!! = 1`, `(2j-1)!! = 1*3*...*(2j-1)`; so
  `(2j)! = (2j-1)!! 2^j j!`.
- Added convention: `lam = ceil(log2 N)`, so `2^(lam-1) < N <= 2^lam` for `N >= 2`.
- The scripts name the points `0..N-1`; nothing else differs.
- A word `w` is an identity word if and only if its reversal is one
  (`ev(reversal) = ev(w)^(-1)`), so no count below depends on the
  multiplication convention.

## 2. Claim A1 and the form of the distance

**Proposition 2.1 (A1).**  Let `m = 2n >= 2` and `N >= 2`.

1. `A(N,m)` is a subset of `Omega(N,m)`.
2. `|A(N,m)| = (m-1)!! (N)_m / 2^n`.  In particular `A(N,m)` is empty exactly
   when `N < m`, and for `N >= m` this is `(m-1)!! N! / ((N-m)! 2^(m/2))`.

*Proof.*  (1) Let `w` be in `A(N,m)`.  Any two letters of `w` are equal or
disjoint, hence commute.  Rearranging the letters, `ev(w)` is the product of
the squares of the `n` distinct letters, which is `id`.

(2) A word of `A(N,m)` is the same thing as a pair `(S,f)`: a set `S` of `n`
pairwise disjoint transpositions and a map `f: [m] -> S` all of whose fibres
have size 2 (`S` is the set of letters and `f(i) = w_i`).  An injective
`m`-tuple `(x_1,...,x_m)` of points gives the ordered tuple
`((x_1 x_2),...,(x_{2n-1} x_{2n}))` of pairwise disjoint transpositions; every
ordered tuple of `n` pairwise disjoint transpositions arises from exactly `2^n`
injective point tuples, and every set `S` from `n!` ordered tuples.  So there
are `(N)_m / (2^n n!)` sets `S`.  For a given `S` there are `m!/2^n` maps `f`.
Hence `|A(N,m)| = (N)_m m! / (4^n n!) = (m-1)!! (N)_m / 2^n`, using
`m! = (m-1)!! 2^n n!`.  QED

For later use: the same count gives

```text
|A(N,m)| = m! (N)_m / (4^n n!).                                   (2.1)
```

**Lemma 2.2.**  If `N >= m`, then `TV(U(N,m), D(N,m)) = 1 - |A(N,m)|/W`.

*Proof.*  `D(w) - U(w) = 1/|A| - 1/W >= 0` on `A(N,m)` and `D(w) = 0` off
`A(N,m)`.  So `TV = sum_w (D(w)-U(w))^+ = |A| (1/|A| - 1/W)`.  QED

Equivalently `TV = U(Omega(N,m) \ A(N,m))`.  With `theta = W/|A(N,m)| >= 1`,
`TV = 1 - 1/theta`.

## 3. Support graph, components, connected counts

For a word `w = (t_1,...,t_k)` over `T_N` let `supp(w)` be the set of points
moved by at least one letter, and `G(w)` the multigraph with vertex set
`supp(w)` and one edge `{a_i,b_i}` for every position `i`, where
`t_i = (a_i b_i)`.  A *component* of `w` is a connected component `C` of
`G(w)`; its *type* is `(v,k)` with `v = |C|` and `k` the number of positions
`i` with `t_i` contained in `C`.  `w|_C` is the subword of the letters
contained in `C`, in the order of `w`.

**Lemma 3.1 (joins and cuts).**  Let `sigma` be a permutation of a finite set
and `(a b)` a transposition of that set.  Write `c(.)` for the number of
cycles, fixed points included.  If `a, b` lie in different cycles of `sigma`,
then `c(sigma (a b)) = c(sigma) - 1`; if they lie in the same cycle, then
`c(sigma (a b)) = c(sigma) + 1`.

*Proof.*  `sigma' = sigma (a b)` agrees with `sigma` except that
`sigma'(a) = sigma(b)` and `sigma'(b) = sigma(a)`.  If the cycles are
`(a x_1 ... x_p)` and `(b y_1 ... y_q)`, then `sigma'` has the single cycle
`(a y_1 ... y_q b x_1 ... x_p)` on their union.  If the common cycle is
`(a x_1 ... x_p b y_1 ... y_q)`, then `sigma'` has the two cycles
`(a y_1 ... y_q)` and `(b x_1 ... x_p)` on it.  All other cycles are
unchanged.  QED

**Lemma 3.2 (parity and support bound).**  Let `v >= 2`, `k >= 1`, and let
`u = (t_1,...,t_k)` be a word over `T_v` with `ev(u) = id` whose graph `G(u)`
is connected with vertex set `[v]`.  Then `k` is even and `k >= 2(v-1)`.

This is the "only if" direction of the project input "a connected support
component on `v >= 2` vertices supports an identity word of length `k` exactly
when `k` is even and `k >= 2(v-1)`".  The repository states it in
`papers/transposition_identity_samplers/sections/theoretical_status.tex`
(Lemma "Feasible identity components", proof sketch that cites the bound as
standard) and in `experiments/20260922-sparse-global-sampler/proof.md`,
Section 1.  It is reproved here; the "if" direction is not used.

*Proof.*  Put `sigma_0 = id` and `sigma_i = t_1 ... t_i = sigma_{i-1} t_i`.
By Lemma 3.1, `c(sigma_i) = c(sigma_{i-1}) -+ 1`; call step `i` a *join* in
the first case and a *cut* in the second.  As `sigma_k = sigma_0`, the numbers
of joins and cuts are equal, so `k = 2 * (number of joins)` is even.

Let `G_i` be the graph on the vertex set `[v]` with edges `t_1,...,t_i`, and
`kappa_i` its number of connected components (isolated vertices included), so
`kappa_0 = v` and `kappa_k = 1`.  Every transposition `t_j`, `j <= i`, maps
each component of `G_i` to itself; hence so does `sigma_i`, and every cycle of
`sigma_i` lies inside one component of `G_i`.  Now `kappa_i >= kappa_{i-1} - 1`,
and `kappa_i = kappa_{i-1} - 1` exactly when the two points of `t_i` lie in
different components of `G_{i-1}`.  In that case they lie in different cycles
of `sigma_{i-1}`, so step `i` is a join.  Since `kappa` drops from `v` to `1`,
at least `v-1` steps are joins.  Hence `k >= 2(v-1)`.  QED

**Lemma 3.3 (components).**  Let `w` be a word over `T_N` with components
`C_1,...,C_c`.

1. `ev(w) = ev(w|_{C_1}) ... ev(w|_{C_c})`, the factors commute, and
   `ev(w|_{C_i})` fixes every point outside `C_i`.
2. `ev(w) = id` if and only if `ev(w|_{C_i}) = id` for every `i`.
3. Conversely, let `V_1,...,V_c` be pairwise disjoint subsets of `[N]`, let
   `(B_1,...,B_c)` be a partition of the position set `[m]` into non-empty
   blocks, and let `u_i` be a word of length `|B_i|` over `T_{V_i}` with
   `ev(u_i) = id` and `G(u_i)` connected with vertex set `V_i`.  Writing the
   letters of `u_i` into the positions of `B_i` in increasing order gives a
   word `w` in `Omega(N,m)` whose components are exactly `V_1,...,V_c`, with
   `w|_{V_i} = u_i`.

*Proof.*  (1) Letters contained in different components have disjoint
supports and commute.  Sorting the letters of `w` by the index of their
component with adjacent swaps of out-of-order letters (which always belong to
different components) does not change the product and preserves the order
inside each component.  The support of `ev(w|_{C_i})` is inside `C_i`.
(2) follows from (1) because the factors act on pairwise disjoint sets.
(3) `G(w)` is the disjoint union of the connected graphs `G(u_i)`, so its
components are the `V_i`; then use (2).  QED

**Corollary 3.4.**  Let `w` be in `Omega(N,m)`.

1. Every component of `w` has a type `(v,k)` with `k` even, `k >= 2`,
   `2 <= v <= k/2 + 1`; in particular `v <= k`, and `|supp(w)| <= m`.
2. `w` is in `A(N,m)` if and only if every component of `w` has type `(2,2)`.
   A component with `k = 2` has type `(2,2)`.

*Proof.*  (1) By Lemma 3.3(2), `w|_C` is an identity word over `T_C` with
connected graph on `C`; apply Lemma 3.2 after renaming `C` as `[v]`.  From
`k >= 2(v-1)` and `v >= 2`: `k >= 2` and `v <= k/2+1 <= k`.  Summing `v <= k`
over the components gives `|supp(w)| <= m`.
(2) A component of type `(2,2)` is a pair `{a,b}` carrying exactly two letters,
both equal to `(a b)`.  If all components have this type, the letters are `n`
distinct pairwise disjoint transpositions, each used twice.  Conversely, in a
word of `A(N,m)` the two points of each letter form a component with exactly
two letters.  If `k = 2` then `v <= 2`.  QED

**Definition.**  For `v >= 2`, `k >= 1`:

```text
h(v,k) = #{ u in T_v^k : ev(u) = id, G(u) connected with vertex set [v] }.
```

By relabelling, `h(v,k)` is also the number of such words over `T_V` for any
`v`-set `V`.

**Lemma 3.5 (connected counts).**

1. `h(v,k) = 0` unless `k` is even and `k >= 2(v-1)`.
2. `h(2,k) = 1` for every even `k >= 2`.
3. `h(3,4) = 24`.
4. `h(v,k) <= C(v,2)^(k-1)` for all `v >= 2`, `k >= 1`.

*Proof.*  (1) is Lemma 3.2.  (2) `T_2` has one element.  (3) Let
`u = (t_1,...,t_4)` be a word over `T_3`.  The permutation `t_1 t_2 t_3` is
odd, and the odd elements of `S_3` are its three transpositions.  So
`ev(u) = id` holds for exactly one `t_4`, namely `t_4 = t_1 t_2 t_3`: there
are `27` identity words of length 4 over `T_3`.  Two distinct transpositions
of `S_3` share a point and cover `[3]`, so `G(u)` is connected with vertex set
`[3]` unless `u` uses a single transposition.  The three constant words are
identity words.  Hence `h(3,4) = 27 - 3 = 24`.
(4) On `{u : ev(u) = id}` the map `u -> (t_1,...,t_{k-1})` is injective,
because `t_k = (t_1 ... t_{k-1})^(-1)`.  QED

Remark (not used).  Hurwitz's formula gives `h(v,2v-2) = (2v-2)! v^(v-3)`.
It is confirmed by `check_counts.py` for `v <= 12` (`empirical` here); no
proof below depends on it.

## 4. Lower bound

**Proposition 4.1.**  Let `m = 2n >= 4` and `N >= m`.  Let `B(N,m)` be the set
of words in `Omega(N,m)` having one component of type `(3,4)` and `n-2`
components of type `(2,2)`.  Then `B` is disjoint from `A`,

```text
|B(N,m)| = rho |A(N,m)|,      rho = 2 m (m-2) / (3 (N-m+1)),
```

and consequently `theta >= 1 + rho` and

```text
TV(U(N,m), D(N,m)) >= rho / (1 + rho).
```

For `m = 2` the same inequality holds trivially (`rho = 0`).

*Proof.*  Disjointness is Corollary 3.4(2).  By Lemma 3.3 a word of `B` is the
same thing as a quadruple: the set `P` of the 4 positions of the letters of
the `(3,4)` component (`C(m,4)` choices), its vertex set `V_0` (`C(N,3)`
choices), the subword on `V_0` (`h(3,4) = 24` choices), and the remaining
subword, which is a word of length `m-4` over `T_{[N] \ V_0}` all of whose
components have type `(2,2)`; by Corollary 3.4(2) and Proposition 2.1 there
are `(m-5)!! (N-3)_{m-4} / 2^(n-2)` of those (for `m = 4` this is 1, the empty
word).  Therefore

```text
|B| / |A| = C(m,4) * C(N,3) * 24 * (m-5)!! (N-3)_{m-4} 2^n
            / ( 2^(n-2) (m-1)!! (N)_m ).
```

Use `C(N,3) (N-3)_{m-4} = (N)_{m-1}/6`, `(N)_{m-1}/(N)_m = 1/(N-m+1)`,
`(m-5)!!/(m-1)!! = 1/((m-1)(m-3))`, `C(m,4) = m(m-1)(m-2)(m-3)/24`:

```text
|B| / |A| = [m(m-1)(m-2)(m-3)/24] * 24 * 4 / ( 6 (m-1)(m-3) (N-m+1) )
          = 2 m (m-2) / (3 (N-m+1)).
```

Finally `W >= |A| + |B|`, so `theta >= 1 + rho` and
`TV = 1 - 1/theta >= rho/(1+rho)`.  QED

## 5. Upper bound for all `N >= m`: a first-moment bound

For `w` in `Omega(N,m)` and integers `v >= 2`, `q >= 1`, let `X_{v,q}(w)` be
the number of components of `w` of type `(v,2q)`.  Put `Z(j,l) = |Omega(j,l)|`
for `j >= 2`, and `Z(j,0) = 1`, `Z(j,l) = 0` for `j <= 1`, `l >= 1` (words over
an alphabet with no transposition).

**Lemma 5.1 (marking identity).**  For `2 <= v <= N` and `1 <= q <= n`,

```text
sum_{w in Omega(N,m)} X_{v,q}(w) = C(N,v) C(m,2q) h(v,2q) Z(N-v, m-2q).
```

*Proof.*  The left side counts pairs `(w,C)` with `w` in `Omega(N,m)` and `C`
a component of `w` of type `(v,2q)`.  Such a pair determines the vertex set
`V_0 = C`, the set `P` of the `2q` positions of the letters contained in `C`,
the subword `w|_C` (a connected identity word on `V_0`, by Lemma 3.3(2)), and
the complementary subword `w''`, which is an identity word of length `m-2q`
over `T_{[N] \ V_0}` (again Lemma 3.3(2); it is the product of the other
component subwords).  Conversely any such quadruple `(V_0, P, u, w'')` defines
a word `w` (write `u` into the positions of `P` and `w''` into the others).
`G(w)` is the disjoint union of `G(u)` and `G(w'')`, so the components of `w`
are `V_0`, of type `(v,2q)`, and the components of `w''`; all component
subwords are identity words, so `w` is in `Omega(N,m)` by Lemma 3.3(2).
The two maps are inverse to each other.  The numbers of choices are `C(N,v)`,
`C(m,2q)`, `h(v,2q)`, `Z(N-v,m-2q)`.  QED

**Lemma 5.2 (incidence inequality).**  Let `N >= m = 2n`, `1 <= q <= n` and
`0 <= v <= N`.  Then

```text
Z(N-v, m-2q) * C(m,2q) * (2q-1)!! * rise(N',2q) / 2^q  <=  C(n,q) * W.
```

*Proof.*  Fix a `v`-subset `V_0` of `[N]`.  Consider all triples `(w'', P, f)`:

- `w''` is an identity word of length `m-2q` over `T_{[N] \ V_0}`
  (`Z(N-v,m-2q)` choices);
- `P` is a `2q`-subset of `[m]` (`C(m,2q)` choices);
- `f` is a word of length `2q` formed by `q` distinct pairwise disjoint
  transpositions, each used exactly twice, all supported in
  `[N] \ supp(w'')`.

By Corollary 3.4(1), `|supp(w'')| <= m-2q`, so at least `N-m+2q` points are
available for `f`; by Proposition 2.1 the number of words `f` is at least
`(2q-1)!! (N-m+2q)_{2q} / 2^q`, and
`(N-m+2q)_{2q} = (N-m+2q)(N-m+2q-1)...(N-m+1) = rise(N',2q)`.  So the number of
triples is at least the left side of the claim.

Map a triple to the word `w` of length `m` that carries `f` in the positions
of `P` and `w''` in the other positions, both in increasing order.  The
letters of `f` are disjoint from the letters of `w''`, so
`ev(w) = ev(w'') ev(f) = id` (Proposition 2.1(1)): `w` is in `Omega(N,m)`.
Each of the `q` transpositions of `f` is a component of type `(2,2)` of `w`
(its two points meet no other letter).  The triple is recovered from `w` and
from this set of `q` components: `P` is the set of their positions, `f` the
subword on `P`, `w''` the rest.  A word of length `m` has at most `n`
components of type `(2,2)`.  Hence every `w` has at most `C(n,q)` preimages,
and the number of triples is at most `C(n,q) W`.  QED

**Theorem 5.3 (first-moment bound).**  Let `m = 2n >= 2` and `N >= m`.  Then

```text
TV(U(N,m), D(N,m)) <= M1(N,m)
   := sum_{q=2}^{n} sum_{v=2}^{q+1}  C(N,v) h(v,2q) 4^q (n)_q / ( (2q)! rise(N',2q) ).
```

(`M1(N,2) = 0`.)

*Proof.*  By Lemma 2.2 and Corollary 3.4, `TV` is the `U`-probability that
some component has a type different from `(2,2)`; such a type is `(v,2q)`
with `q >= 2` and `2 <= v <= q+1` (and `q <= n`, `v <= N`).  By the union
bound and Lemma 5.1,

```text
TV <= sum_{q=2}^{n} sum_{v=2}^{q+1} E_U[X_{v,q}],
E_U[X_{v,q}] = C(N,v) h(v,2q) * C(m,2q) Z(N-v,m-2q) / W
```

(terms with `v > N` vanish on both sides).  By Lemma 5.2,
`C(m,2q) Z(N-v,m-2q)/W <= C(n,q) 2^q / ((2q-1)!! rise(N',2q))`.  Finally
`(2q-1)!! = (2q)!/(2^q q!)` and `C(n,q) q! = (n)_q` give
`C(n,q) 2^q/(2q-1)!! = 4^q (n)_q/(2q)!`.  QED

Remarks.  (i) `M1` is exact to first order: its `(v,q) = (3,2)` term is
`rho * (N)_3 / ((N'+1)(N'+2)(N'+3))`, while Proposition 4.1 gives
`TV >= rho/(1+rho)`.  (ii) `M1(N,m)` can exceed 1 when `N` is not much larger
than `m`; then it says nothing.  (iii) For every single pair `(N,m)`,
`M1(N,m)` is a finite sum of explicit rationals once the integers `h(v,2q)`
are bounded by Lemma 3.5(4).

## 6. Closed forms (claim A2)

Split `M1 = M1^(2) + T'`, where `M1^(2)` is the `q = 2` part and `T'` the part
with `q >= 3` (empty unless `m >= 6`).

**Lemma 6.1 (leading term).**  For `N >= m >= 4`,

```text
M1^(2) = rho * N (N-1) (N - 15/8) / ( (N'+1)(N'+2)(N'+3) )  <=  rho * ( N/(N-m+2) )^3.
```

*Proof.*  For `q = 2`: `4^2 (n)_2/4! = 16 n(n-1)/24`, and
`sum_v C(N,v) h(v,4) = 24 C(N,3) + C(N,2)` by Lemma 3.5.  Hence

```text
M1^(2) = 16 n (n-1) [ C(N,3) + C(N,2)/24 ] / rise(N',4)
       = 4 m (m-2) * N (N-1) (8N - 15) / ( 48 N' (N'+1)(N'+2)(N'+3) )
       = [2 m (m-2)/(3N')] * N (N-1) (N - 15/8) / ( (N'+1)(N'+2)(N'+3) ).
```

For the inequality use `N-1 <= N`, `N-15/8 <= N`, `N'+2 >= N'+1`,
`N'+3 >= N'+1`, and `N'+1 = N-m+2`.  QED

Define, for even `k >= 6`,

```text
b_k = 2^(k/2) C(k/2+1, 2)^(k-1) / ( (k/2+1)! k! ).
```

**Lemma 6.2.**  `b_6 = 18/5`, and for every even `k >= 6`

```text
b_{k+2}/b_k = (1 + 4/k)^(k-1) (k+2)(k+4) / (16 (k+1))  <  e^4 (k+1)/16.      (6.1)
```

*Proof.*  `b_6 = 2^3 6^5/(4! 6!) = 62208/17280 = 18/5`.  With `u = k/2+1`:
`C(u+1,2)/C(u,2) = (u+1)/(u-1) = (k+4)/k` and `C(u+1,2) = (k+2)(k+4)/8`, so

```text
b_{k+2}/b_k = 2 ((k+4)/k)^(k-1) ((k+2)(k+4)/8)^2 / ( (k/2+2)(k+1)(k+2) )
            = (1 + 4/k)^(k-1) (k+2)(k+4) / (16 (k+1)).
```

Further `(1+4/k)^(k-1) = (1+4/k)^k k/(k+4) <= e^4 k/(k+4)`, so
`b_{k+2}/b_k <= e^4 k(k+2)/(16(k+1)) < e^4 (k+1)/16`, as `k(k+2) < (k+1)^2`.  QED

**Lemma 6.3 (tail).**  Let `m = 2n >= 6` and `N >= m`.  Put

```text
z := m N / N'^2,     eta := (n+1)/N,     rbar := (54.6/64) z (m+1)^2 / m.
```

If `rbar < 1`, then

```text
T'  <=  3.6 m (m-2) (m-4) (N/N')^4 / ( N'^2 (1-eta) (1-rbar) ).
```

(`eta < 1` holds automatically, since `n+1 < m <= N`.)

*Proof.*  For `3 <= q <= n` let `T'_q` be the `q`-part of `T'`, and put
`k = 2q`, `u = q+1`.

(a) `rise(N',2q) >= N'^(2q)`.
(b) `C(N,v) <= N^v/v!` and `h(v,k) <= C(v,2)^(k-1)` (Lemma 3.5(4)).
(c) Put `g(v) = N^v C(v,2)^(k-1)/v!` for `2 <= v <= u`.  For `3 <= v <= u`,
`g(v-1)/g(v) = ((v-2)/v)^(k-1) v/N <= u/N <= eta`.  So
`g(v) <= eta^(u-v) g(u)` and `sum_{v=2}^{u} g(v) <= g(u)/(1-eta)`.

Therefore, using `4^q = (2m)^q/n^q` and the definition of `b_k`,

```text
T'_q <= 4^q (n)_q N^(q+1) C(q+1,2)^(2q-1) / ( (2q)! (q+1)! N'^(2q) (1-eta) )
      = tau_q := [ (n)_q / n^q ] * b_{2q} * N * z^q / (1-eta).
```

For `3 <= q <= n-1`, by Lemma 6.2 with `k = 2q`,

```text
tau_{q+1}/tau_q = ((n-q)/n) (b_{2q+2}/b_{2q}) z
                < (e^4/16) z (2q+1)(n-q)/n
               <= (e^4/16) z (2n+1)^2/(8n) = (e^4/64) z (m+1)^2/m < rbar,
```

because `(2q+1)(2n-2q) <= ((2n+1)/2)^2` (the product of two numbers with sum
`2n+1`) and `e^4 < 54.6`.  Hence `T' <= sum_{q=3}^{n} tau_q <= tau_3/(1-rbar)`,
and

```text
tau_3 = [(n)_3/n^3] (18/5) N z^3/(1-eta)
      = ((m-2)(m-4)/m^2) * 3.6 * m^3 N^4 / ( N'^6 (1-eta) ).               QED
```

So for all `N >= m` (with `rbar < 1` when `m >= 6`) Theorem 5.3 and Lemmas
6.1, 6.3 give the closed form

```text
TV <= P2(N,m) := rho (N/(N-m+2))^3
                 + [m >= 6] * 3.6 m (m-2) (m-4) (N/N')^4 / ( N'^2 (1-eta) (1-rbar) ).   (6.2)
```

(For `m = 2`: `TV = 0 = P2`.  For `m = 4`: `TV <= M1 = M1^(2)`.)

**Theorem 6.4 (claim A2 on `N >= 4m^2`).**  Let `m >= 2` be even and
`N >= 4m^2`.  Put `N' = N-m+1`, `rho = 2m(m-2)/(3N')`.  Then

```text
(a)  TV(U(N,m), D(N,m)) <= P(N,m) := rho (N/(N-m+2))^3 + 6.3 m (m-2) (m-4) / N'^2,
(b)  P(N,m) <= rho (1 + 14 m/N),   and   P(N,m) <= rho (1 + 2.2 m^2/N) if m >= 4,
(c)  P(N,m) <= (3/4) m^2 / N.
```

In particular claim A2 holds with `c = 1/4` and `C = 3/4`.

*Proof.*  (a) By (6.2) it suffices to show, for `m >= 6`, that `rbar < 1` and
`3.6 (N/N')^4/((1-eta)(1-rbar)) <= 6.3`.

- `N'^2 >= (4m-2) m N` for `N >= 4m^2`: at `N = 4m^2`,
  `(4m^2-m+1)^2 - (4m-2) 4m^3 = 9m^2 - 2m + 1 > 0`, and the derivative in `N`
  of `(N-m+1)^2 - (4m-2) m N` is `2(N-m+1) - (4m-2)m >= 4m^2 + 2 > 0`.  So
  `z <= 1/(4m-2)` and `rbar <= (54.6/64)(m+1)^2/(m(4m-2))`.  The function
  `(m+1)^2/(4m^2-2m)` decreases in `m` (its derivative has the sign of
  `2 - 10m`), so for `m >= 6`: `rbar <= (54.6/64)(49/132) < 0.3167`.
- `(m-1)/N <= (m-1)/(4m^2) <= 5/144`, so `N/N' = 1/(1-(m-1)/N) <= 144/139`;
  `eta <= (m/2+1)/(4m^2) <= 1/36`, so `1/(1-eta) <= 36/35` (both `(m-1)/m^2`
  and `(m/2+1)/m^2` decrease for `m >= 2` and are evaluated at `m = 6`).
- `3.6 (144/139)^4 (36/35)/(1 - 0.3167) < 3.6 * 1.1848 * 1.4635 < 6.243 < 6.3`.

(b), case `m >= 6`.  Put `eps = (m-2)/(N-m+2)`, so `N/(N-m+2) = 1 + eps`.
Since `N-m+2 >= 4m^2-m+2 > 4m(m-2)`, `eps < 1/(4m) <= 1/24`, and
`(1+eps)^3 = 1 + eps(3 + 3 eps + eps^2) <= 1 + 3.127 eps`.  Also
`eps <= (m-2)/N'`, and `6.3 m(m-2)(m-4)/N'^2 = rho * 9.45 (m-4)/N'`.  Hence

```text
P <= rho [ 1 + (3.127 (m-2) + 9.45 (m-4))/N' ] <= rho [ 1 + 12.577 m/N' ]
  <= rho [ 1 + 12.577 (144/139) m/N ] <= rho (1 + 13.03 m/N),
```

using `N/N' <= 144/139`.  This is at most `rho(1 + 14m/N)`, and, because
`m/N <= m^2/(6N)`, at most `rho (1 + 2.2 m^2/N)`.

(b), case `m = 4`.  `P = rho (1+eps)^3` with `eps = 2/(N-2) <= 1/31`
(`N >= 64`), so `(1+eps)^3 <= 1 + 3.098 eps = 1 + 6.196/(N-2) <= 1 + 6.4/N`,
which is below `1 + 14 m/N` and below `1 + 2.2 m^2/N`.  Case `m = 2`: `P = 0`.

(c), case `m >= 6`.  `rho = (2/3)(m^2/N)(1 - 2/m)(N/N')`, with
`N/N' <= 1/(1 - 1/(4m)) <= 24/23` and `m/N <= 1/(4m)`.  By (b),

```text
P <= (2/3)(m^2/N) (1 - 2/m)(1 + 3.2575/m) (24/23).
```

Now `(1 - 2/m)(1 + 3.2575/m) = 1 + 1.2575/m - 6.515/m^2 <= 1 + 1.2575^2/(4*6.515)
< 1.0607` (the maximum of `a x - b x^2` is `a^2/(4b)`).  So
`P <= (2/3)(1.0607)(24/23) m^2/N < 0.738 m^2/N`.

(c), case `m = 4`.  `P <= rho (1 + 6.4/N) <= 1.1 rho` and
`rho = (16/3)/(N-3) <= (16/3)(64/61)/N`, so `P <= 6.16/N < 0.39 m^2/N`.
Case `m = 2`: `P = 0`.  QED

Numerically (`check_tv_bounds.py`, even `m <= 3000`, exact rationals) the
largest value of `P N/m^2` on the range is `0.6866` (at `m = 22`, `N = 4m^2`)
and the largest value of `(P/rho - 1)/(m/N)` is `12.44`; the constants `3/4`
and `14` are what the written estimates give.

**Theorem 6.5 (claim A2 on `N >= 2m^2`).**  Let `m >= 2` be even and
`N >= 2m^2`.  Then `TV(U(N,m), D(N,m)) <= m^2/N`.

So claim A2 also holds with `c = 1/2` and `C = 1`.

*Proof.*  For `m = 2`, `TV = 0`.  Let `m >= 4`; we use (6.2).

Step 1 (`P2` is defined).  For `N >= 2m^2`: `N'^2 >= (2m-2) m N`; indeed at
`N = 2m^2`, `(2m^2-m+1)^2 - (2m-2) 2m^3 = 5m^2 - 2m + 1 > 0`, and the
derivative in `N` of `(N-m+1)^2 - (2m-2) m N` is
`2(N-m+1) - (2m-2)m >= 2m^2 + 2 > 0`.  So `z <= 1/(2m-2)` and
`rbar <= (54.6/64)(m+1)^2/(m(2m-2))`.  The function `(m+1)^2/(2m^2-2m)`
decreases in `m` (its derivative has the sign of `2 - 6m`), so for `m >= 6`:
`rbar <= (54.6/64)(49/60) < 0.697 < 1`.

Step 2 (monotonicity).  For fixed `m`, `N * P2(N,m)` is non-increasing in `N`
on `N >= 2m^2`.  Indeed `N/N'`, `N/(N-m+2)`, `1/N'`, `eta = (n+1)/N` and
`z = m (N/N')/N'` are non-increasing in `N`, hence so are `rbar`,
`1/(1-eta)`, `1/(1-rbar)`; and

```text
N rho (N/(N-m+2))^3 = (2/3) m (m-2) (N/N') (N/(N-m+2))^3,
N * (second term of P2) = 3.6 m (m-2)(m-4) (N/N')^5 / ( N' (1-eta)(1-rbar) ).
```

So it suffices to prove `P2(2m^2, m) <= 1/2`.

Step 3 (`4 <= m <= 18`).  Direct evaluation of (6.2) at `N = 2m^2`
(decimals rounded up; `check_tv_bounds.py` recomputes them exactly):

```text
m            4        6        8        10       12       14       16       18
P2(2m^2,m)   0.22320  0.44844  0.46085  0.45086  0.43868  0.42772  0.41839  0.41055
```

For instance `m = 6`, `N = 72`, `N' = 67`: `rho = 48/201`, first term
`(48/201)(72/68)^3 = 0.283476`; `z = 432/4489`, `eta = 1/18`,
`rbar = (54.6/64)(432/4489)(49/6) = 0.670489`, second term
`3.6*48*(72/67)^4/(4489 (17/18)(1-rbar)) = 0.164960`.

Step 4 (`m >= 20`), for any `N >= 2m^2`.

- `(m-1)/N <= (m-1)/(2m^2) <= 19/800`, so `N/N' <= 800/781 < 1.02433`.
- `eta <= (m/2+1)/(2m^2) <= 11/800`, so `1/(1-eta) <= 800/789 < 1.01395`.
- `rbar <= (54.6/64)(441/760) < 0.49505`, so `1/(1-rbar) < 1.98040`.
- First term: `rho (N/(N-m+2))^3 <= (2/3)(m^2/N)(N/N')^4 < (2/3)(1.10094) m^2/N
  < 0.7340 m^2/N` (using `rho = (2/3)(m^2/N)(1-2/m)(N/N')` and `N-m+2 > N'`).
- Second term: `m(m-2)(m-4)/N'^2 <= m^3/N'^2 = (m^2/N)(m/N)(N/N')^2
  <= (m^2/N)(1/40)(1.04926)`; so it is at most
  `3.6 * 1.10094 * 1.01395 * 1.98040 * 0.0262315 * m^2/N < 0.2088 m^2/N`.

Sum: `P2 < 0.9428 m^2/N <= m^2/N`.  QED

**Corollary 6.6.**

1. For every even `m >= 2` and every `N >= m`: `TV(U(N,m),D(N,m)) <= 2 m^2/N`.
2. For every even `m >= 2` and `N` with `m <= N^(1/4)`:
   `TV <= (3/4) m^2/N <= (3/4) N^(-1/2)`.
3. Let `lam = ceil(log2 N)`.  If `m <= lam^a` and `2^(lam-1) >= 4 lam^(2a)`,
   then `TV <= (3/4) m^2/N < (3/2) lam^(2a) 2^(-lam)`.  For fixed `a` this is
   negligible in `lam`.

(By Theorem A.8 the constant `3/4` in items 2 and 3 can be replaced by `2/3`.)

*Proof.*  (1) If `N >= 2m^2` use Theorem 6.5.  Otherwise `2m^2/N > 1 >= TV`.
(2) `m <= N^(1/4)` gives `N >= m^4 >= 4m^2` because `m >= 2`; then use
Theorem 6.4(c) and `m^2 <= N^(1/2)`.  (3) `N > 2^(lam-1) >= 4 lam^(2a) >= 4m^2`.
QED

Example.  For `m = 4` everything is explicit: by Corollary 3.4 the component
types are `{(2,2),(2,2)}`, `{(3,4)}`, `{(2,4)}`, so
`W = (3/4)(N)_4 + 4 (N)_3 + (N)_2/2` and

```text
TV(U(N,4), D(N,4)) = (16N - 30) / (3N^2 + N - 12),
```

e.g. `17/20` at `N = 4` and `497/6170` at `N = 64` (both confirmed by literal
or exact computation).

## 7. Sharpness and the limit (claim A4)

**Theorem 7.1.**

1. For every even `m >= 4` and `N >= m`:
   `TV >= rho/(1+rho) >= m^2/(3N + m^2)`.  Hence, if moreover `m^2 <= c N`,
   then `TV >= m^2/((3+c) N)`.  So A2 is sharp up to the constant:
   `c' = 1/(3+c)` works.  On the range `m >= 4`, `N >= 4m^2`:
   `4/13 <= N TV/m^2 <= 3/4` (and `< 2/3` by Theorem A.8); on the range
   `m >= 4`, `N >= 2m^2`: `2/7 <= N TV/m^2 <= 1`.
2. For `m = 2`: `TV = 0` for every `N >= 2`, so the restriction `m >= 4` in A4
   cannot be dropped.
3. For every even `m >= 4` and `N >= 4m^2`:
   `1 - rho <= TV/rho <= 1 + 14 m/N`.
4. For every fixed even `m >= 2`:
   `lim_{N -> oo} N * TV(U(N,m), D(N,m)) = 2 m (m-2)/3`.
5. (Uses Theorem A.8.)  For `N >= 4m^2`: `rho/(1+rho) <= TV <= rho`, and
   `sup { N TV/m^2 : m even, N >= 4m^2 } = 2/3`, not attained.

*Proof.*  (1) Proposition 4.1 and `rho >= 2m(m-2)/(3N) >= m^2/(3N)` for
`m >= 4` (as `2(m-2) >= m`); `x -> x/(1+x)` is increasing.  (2) `Omega(N,2)`
is the set of words `(t,t)`, which is `A(N,2)`.  (3) Lower bound:
`1/(1+rho) >= 1 - rho`.  Upper bound: Theorem 6.4(a),(b).  (4) For `m = 2`
both sides are 0.  For `m >= 4`: `N rho -> 2m(m-2)/3` and `rho -> 0`,
`m/N -> 0` as `N -> oo`; apply (3).  (5) The two bounds are Proposition 4.1
and Theorem A.8; `N rho/m^2 = (2/3)(1-2/m)(N/N') < 2/3` because
`m(m-1) < 2N`, and by (4) the values `(2/3)(1-2/m)` are approached.  QED

## 8. The matching law `Q(N,m)` (claim A3)

The sample space of `Q(N,m)` is the set of pairs `(mu,tau)`: `mu` a perfect
matching of `[m]` and `tau` a map from the `n` pairs of `mu` to `T_N`.  All
`(m-1)!! M^n` pairs are equally likely.  The output is the word `w(mu,tau)`
with `w_i = tau(pair of mu containing i)`.  `Q` is defined for all `N >= 2`.
Put `q_0 = 1/((m-1)!! M^n)`.

**Lemma 8.1 (weights).**  For a word `w` over `T_N` of length `m`, let
`c_t(w)` be the number of occurrences of `t`.  The number of pairs `(mu,tau)`
with `w(mu,tau) = w` is `prod_t (c_t(w)-1)!!` if all `c_t(w)` are even, and 0
otherwise.  So `Q(w) = q_0 prod_t (c_t(w)-1)!!` in the first case.

*Proof.*  `w(mu,tau) = w` holds exactly when `mu` pairs only equal letters and
`tau` is the common letter of each pair.  Such `mu` are the unions of perfect
matchings of the level sets `{i : w_i = t}`.  QED

**Proposition 8.2 (`Q` against `D`).**  Let `N >= m`.  Then `Q(w) = q_0` for
every `w` in `A(N,m)`, and

```text
Q(A(N,m)) = q_A := (N)_m / (N(N-1))^n = prod_{j=0}^{n-1} (1 - 2j/N)(1 - 2j/(N-1)),
Q( . | A(N,m)) = D(N,m),          TV(Q(N,m), D(N,m)) = 1 - q_A,
x - x^2/2 <= 1 - q_A <= x,        x := m (m-2) (2N-1) / (4 N (N-1)).
```

*Proof.*  In a word of `A` all multiplicities are 2, so `Q(w) = q_0`
(Lemma 8.1).  Then `Q(A) = q_0 |A| = (N)_m/(2M)^n` by Proposition 2.1.
`TV(Q,D) = sum_{w in A} (1/|A| - q_0) = 1 - q_A`.  The numbers `2j/N` and
`2j/(N-1)`, `0 <= j <= n-1`, lie in `[0,1]` (as `2j <= m-2 <= N-2`) and add up
to `(1/N + 1/(N-1)) n(n-1) = x`.  For numbers `x_i` in `[0,1]`,
`1 - sum x_i <= prod (1-x_i) <= exp(-sum x_i)`, and `1 - e^(-x) >= x - x^2/2`.
QED

**Lemma 8.3 (crossing lemma).**  Two pairs `{a<b}`, `{c<d}` of a matching
*cross* if `a<c<b<d` or `c<a<d<b`.  Let `(mu,tau)` be such that `tau(p)` and
`tau(p')` commute for any two crossing pairs `p,p'` of `mu`.  Then
`w(mu,tau)` is an identity word.

*Proof.*  Induction on `n`; `n = 0` is the empty word.  Take a pair
`p = {a<b}` of `mu` with `b-a` minimal.  No pair of `mu` lies inside the open
interval `(a,b)` (it would be shorter).  So every position `i` with `a<i<b`
belongs to a pair with exactly one end in `(a,b)`, which crosses `p`; by
hypothesis `w_i` commutes with `s = w_a = w_b`.  Moving the letter at position
`b` to the left next to position `a` does not change the product, and
`s s = id`.  Hence `ev(w)` equals the product of the word with positions
`a,b` deleted, which is `w(mu',tau')` for the matching `mu' = mu \ {p}` on the
remaining positions (deleting positions preserves the crossing relation among
the remaining pairs).  QED

**Proposition 8.4 (mass outside the identity words).**  Let `N >= 2`,
`m = 2n >= 2`, and `E1 := m (m-2) (N-2) / (6 N (N-1))`.  Then

```text
E1 * ( 1 - m (m-2) (2N-3) / (4 N (N-1)) )  <=  Q(Omega(N,m)^c)  <=  E1,
```

with `Q(Omega^c) = E1` for `m = 4`, and `Q(Omega^c) = 0` if `m = 2` or `N = 2`.

*Proof.*  Number the pairs of `mu` by increasing minimum: `p_1,...,p_n`, and
write `tau_i = tau(p_i)`; the `tau_i` are independent uniform transpositions,
independent of `mu`.  For `i<j` let `E_ij` be the event "`p_i,p_j` cross and
`tau_i,tau_j` share exactly one point".  Two transpositions fail to commute
exactly when they share exactly one point; for a given `s` there are
`2(N-2)` such `t`, so this has probability `2(N-2)/M = 4(N-2)/(N(N-1))`.  For
four positions `a<b<c<d`, the pairs `{a,c}`, `{b,d}` both belong to a uniform
perfect matching with probability `1/((m-1)(m-3))`, so the expected number of
crossing pairs of pairs is `C(m,4)/((m-1)(m-3)) = m(m-2)/24`.  Thus
`sum_{i<j} P(E_ij) = (m(m-2)/24) 4(N-2)/(N(N-1)) = E1`.

Upper bound: by Lemma 8.3, `w` not in `Omega` implies that some `E_ij` occurs;
union bound.

Lower bound: let `O_qr` (`q<r`) be the event "`tau_q, tau_r` are not
disjoint", and `G_ij = E_ij \ union_{ {q,r} != {i,j} } O_qr`.  On `G_ij` every
`tau_q` with `q` not in `{i,j}` is disjoint from all other letters; it commutes
with everything and its two occurrences cancel.  What remains is the word
`(s,t,s,t)` with `s,t` sharing one point, whose product `(st)^2` is the square
of a 3-cycle, not the identity.  So `G_ij` is contained in `{w not in Omega}`.
The events `G_ij` are pairwise disjoint (on `G_ij`, `{i,j}` is the only pair of
indices with non-disjoint letters).  For `{q,r} != {i,j}`, one index, say `r`,
is outside `{i,j}`; conditionally on `mu` and on all `tau` other than `tau_r`,
`tau_r` is uniform, so `P(E_ij and O_qr) = P(E_ij) o_N`, where
`o_N = 1 - C(N-2,2)/C(N,2) = 2(2N-3)/(N(N-1))`.  Hence
`P(G_ij) >= P(E_ij) (1 - C(n,2) o_N)` and
`Q(Omega^c) >= E1 (1 - C(n,2) o_N)` with
`C(n,2) o_N = m(m-2)(2N-3)/(4N(N-1))`.

For `m = 4` there is one pair of pairs, `G_12 = E_12`, so equality holds.  For
`m = 2` every word is `(t,t)`; for `N = 2` there is one transposition.  QED

**Lemma 8.5.**  Of the `24` words counted by `h(3,4)`, exactly `12` use all
three transpositions of `S_3` (multiplicities `2,1,1`); the other `12` have
multiplicities `2,2`.

*Proof.*  A non-constant word of length 4 over three letters has multiplicity
pattern `(3,1)`, `(2,2)` or `(2,1,1)`.  Pattern `(3,1)`: the four arrangements
of `s,s,s,t` contain two adjacent `s`; cancelling them leaves `st` or `ts`,
not the identity.  Pattern `(2,2)`: for each of the 3 unordered pairs `{s,t}`,
the arrangements `sstt, ttss, stts, tsst` have product `id` and `stst, tsts`
have product `(st)^2` or `(ts)^2`, the square of a 3-cycle.  That gives 12
identity words.  The remaining `24 - 12 = 12` have pattern `(2,1,1)`.  QED

**Theorem 8.6 (`U` against `Q`).**  Let `m = 2n >= 2`, `N >= m`, and write
`TV_D = TV(U(N,m),D(N,m))`.

```text
(a)  Q(Omega^c) <= TV(U,Q) <= TV_D + 1 - q_A.
(b)  TV(U,Q) <= Q(Omega^c) + max(TV_D - (1 - q_A), 0)/q_A + m(m-2)/(4N(N-1)).
(c)  TV(U,Q) >= (rho/2)(1 - TV_D).
(d)  If m >= 4 and N >= 4m^2:
       (m(m-2)/(3N)) (1 - (3/4) m^2/N) <= TV(U,Q) <= (m(m-2)/(3N)) (1 + 6.8 m^2/N),
     so TV(U,Q) <= (9/10) m^2/N on this range.
(e)  For fixed even m:  N TV(U(N,m),Q(N,m)) -> m(m-2)/3  and
     N Q(N,m)(Omega(N,m)^c) -> m(m-2)/6   as N -> oo.
```

The lower bound `TV(U,Q) >= Q(Omega^c)` holds for every `N >= 2`.

*Proof.*  (a) `TV(U,Q) >= Q(Omega^c) - U(Omega^c) = Q(Omega^c)`; the upper
bound is the triangle inequality with Proposition 8.2.

(b) `TV(U,Q) = sum_w (Q(w)-U(w))^+ = Q(Omega^c) + sum_{w in Omega} (Q(w) - 1/W)^+`.
Let `Omega_2` be the set of identity words in which every occurring
transposition occurs exactly twice.  On `Omega_2`, `Q(w) = q_0` (Lemma 8.1), so

```text
sum_{w in Omega_2} (Q(w) - 1/W)^+ = Q(Omega_2) (1 - 1/(q_0 W))^+ <= (1 - 1/(q_0 W))^+ ,
1/(q_0 W) = |A|/(q_A W) = (1 - TV_D)/q_A.
```

So this sum is at most `max(TV_D - (1-q_A), 0)/q_A`.  The remaining part of
the sum, over identity words with `Q(w) > 0` outside `Omega_2`, is at most
the `Q`-mass of these words.  Each of them contains a transposition at least
4 times (all multiplicities are even by Lemma 8.1), which requires
`tau_q = tau_r` for some `q<r`; this has probability at most
`C(n,2)/M = m(m-2)/(4N(N-1))`.

(c) `TV(U,Q) = sum_w (U(w)-Q(w))^+ >= U({w in Omega : Q(w) = 0})`.  Let
`B_odd` be the set of words of `B(N,m)` (Proposition 4.1) whose `(3,4)`
component uses three distinct transpositions.  Two transpositions occur once
in such a word, so `Q(w) = 0` (Lemma 8.1).  By Lemma 8.5 and the count in
Proposition 4.1, `|B_odd| = |B|/2`.  So
`TV(U,Q) >= |B|/(2W) = (rho/2)|A|/W = (rho/2)(1 - TV_D)`.

(d) Put `Pm = m(m-2)/N` and `s = m^2/N <= 1/4`; note `Pm <= s`, `N >= 64`.

Lower bound: by (c), `rho >= (2/3) Pm` and `TV_D <= (3/4) s` (Theorem 6.4).

Upper bound, from (b), term by term.

- `Q(Omega^c) <= E1 <= Pm/6` (Proposition 8.4).
- `rho = (2/3) Pm N/N'` and `N/N' = 1 + (m-1)/N'`.  Since `N' >= 4m(m-1)`,
  `N/N' <= 1 + 1/(4m)`, so `(m-1)/N' <= (m/N)(N/N') <= (s/m)(1+1/(4m))
  <= (17/64) s`.  With Theorem 6.4(b): `TV_D <= (2/3) Pm (1 + 0.2657 s)(1 + 2.2 s)
  <= (2/3) Pm (1 + 2.612 s)` (using `s <= 1/4` for the `s^2` term).
- By Proposition 8.2, `1 - q_A >= x - x^2/2` with `Pm/2 <= x <= (Pm/2)(127/126) < 1`;
  as `x - x^2/2` is increasing on `[0,1]`, `1 - q_A >= Pm/2 - Pm^2/8 >= Pm/2 - Pm s/8`.
  So `TV_D - (1-q_A) <= Pm [(2/3)(1 + 2.612 s) - 1/2 + s/8] <= Pm [1/6 + 1.8664 s]`.
- `q_A >= 1 - x >= 1 - 0.504 s >= 0.874`, so `1/q_A <= 1 + 0.504 s/0.874 <= 1 + 0.5767 s`
  and `max(TV_D-(1-q_A),0)/q_A <= Pm [1/6 + 1.8664 s][1 + 0.5767 s]
  <= Pm [1/6 + 2.2317 s]` (again `s <= 1/4` for the `s^2` term:
  `1.8664 + 0.5767/6 + 1.8664*0.5767/4 < 2.2317`).
- `m(m-2)/(4N(N-1)) = Pm/(4(N-1)) <= Pm s/63` (as `1/(N-1) <= (64/63) s/m^2
  <= (4/63) s` for `m >= 4`).

Sum: `TV(U,Q) <= Pm [1/3 + (2.2317 + 1/63) s] <= Pm [1/3 + 2.2476 s]
<= (Pm/3)(1 + 6.8 s)`.  With `s <= 1/4` this is at most `0.9 Pm <= 0.9 m^2/N`.

(e) The first limit follows from (d), the second from Proposition 8.4.  QED

Reading.  To first order `Q` is twice as close to `U` as `D` is
(`m(m-2)/(3N)` against `2m(m-2)/(3N)`), but `Q` outputs a non-identity word
with probability about `m(m-2)/(6N)`.  `D` is `Q` conditioned on the event
that the `n` transpositions are distinct and pairwise disjoint.

## 9. Exact sampler for `D(N,m)` and its bit cost (claim A5)

Random-bit model: the algorithm reads independent fair bits one at a time;
its cost `B` is the number of bits read.

**Sampler `SampleD(N,m)`** (`2 <= m <= N`, `m` even, `lam = ceil(log2 N)`).

1. *Points.*  For `j = 0,...,m-1`: repeat "read `lam` bits as an integer
   `x` in `{0,...,2^lam - 1}`" until `x < N` and `x` differs from the `j`
   points accepted so far; accept `x` as `x_{j+1}`.  (Points are named
   `0..N-1` here.)
2. *Matching.*  `free = (1,...,m)`.  For `i = 1,...,n`: remove the smallest
   element `a` of `free`; let `s = |free|` (so `s = m-2i+1`); draw `r`
   uniform in `{0,...,s-1}` by repeating "read `ceil(log2 s)` bits as an
   integer" until the value is `< s` (no bits if `s = 1`); remove the element
   `b` of rank `r` from `free`; record the pair `p_i = {a,b}`.
3. *Output.*  The word with the transposition `(x_{2i-1} x_{2i})` at both
   positions of `p_i`, `i = 1,...,n`.

**Proposition 9.1.**  (1) The output law of `SampleD(N,m)` is exactly
`D(N,m)`.  Every output lies in `A(N,m)`, hence is an identity word.

(2) The expected number of bits is

```text
E[B] = lam 2^lam sum_{j=0}^{m-1} 1/(N-j)
       + sum_{s in {3,5,...,m-1}} ceil(log2 s) 2^ceil(log2 s) / s
     <= lam m 2^lam / N'  +  (m-2) ceil(log2(m-1)).
```

For `N = 2^lam`: `E[B] <= lam m + lam m(m-1)/(2N') + (m-2) ceil(log2(m-1))`;
with probability at least `1 - m(m-1)/(2N)` step 1 reads exactly `lam m` bits.
For general `N`: `2^lam < 2N`, so `E[B] < 2 lam m N/N' + (m-2) ceil(log2(m-1))`.

(3) `B` is unbounded: `P(B > L) > 0` for every `L` (when `m >= 2`, `N >= 2`).

(4) The expected running time is polynomial in `m` and `lam`: an expected
number `O(m)` of trials (for `N >= 2m`, say), each handling `lam`-bit
integers and one dictionary look-up, plus `O(m^2)` list operations.

*Proof.*  (1) In step 1, given `x_1..x_j`, each trial is uniform on
`{0..2^lam-1}` and is accepted exactly when it lies in the set of the `N-j`
remaining points; the accepted value is uniform on that set.  So
`(x_1,...,x_m)` is a uniform injective `m`-tuple.  In step 2 the rank `r` is
uniform, so `b` is uniform among the free positions; a perfect matching `mu`
of `[m]` is produced by exactly one sequence of choices, with probability
`prod_i 1/(m-2i+1) = 1/(m-1)!!`; and `p_1,...,p_n` are the pairs of `mu` in
increasing order of their minima.  Steps 1 and 2 use disjoint bits, so
`(x,mu)` is uniform on a set of size `(N)_m (m-1)!!`.  The output map sends
`(x,mu)` to a word of `A(N,m)`, and each `w` in `A(N,m)` has exactly `2^n`
preimages: `mu` is the matching of the equal letters of `w`, and the letter
of `p_i` determines the set `{x_{2i-1},x_{2i}}`, which can be ordered in two
ways.  Hence `P(w) = 2^n/((N)_m (m-1)!!) = 1/|A(N,m)|` (Proposition 2.1).

(2) The number of trials for `x_{j+1}` is geometric with success probability
`(N-j)/2^lam`, mean `2^lam/(N-j)`, each costing `lam` bits; the draw from
`{0..s-1}` costs `ceil(log2 s)` bits per trial with success probability
`s/2^ceil(log2 s) > 1/2`.  For the bound use `N-j >= N'` and
`ceil(log2 s) 2^ceil(log2 s)/s < 2 ceil(log2(m-1))` for the `n-1` values of
`s`.  For `N = 2^lam`: `sum_{j<m} N/(N-j) = m + sum_j j/(N-j) <= m + m(m-1)/(2N')`,
and step 1 has no rejection unless two of `m` independent uniform points
coincide, which has probability at most `C(m,2)/N`.

(3) The second point is rejected with positive probability at each trial.
(4) is a count of operations.  QED

**Proposition 9.2 (limits for exact sampling).**

1. For `N >= 3` and even `2 <= m <= N`, `|A(N,m)|` is not a power of two.
   Consequently no algorithm that reads at most `L` fair bits on every
   execution (for any fixed `L`) has output law exactly `D(N,m)`: for an
   exact sampler the worst-case cost is necessarily unbounded, and only the
   expected cost can be bounded.
2. Every algorithm that halts with probability 1 and has output law exactly
   `D(N,m)` satisfies `E[B] >= log2 |A(N,m)|`.

*Proof.*  (1) If at most `L` bits are read, the output is a function of an
`L`-bit string (pad with unread bits), so every output probability is an
integer multiple of `2^(-L)`.  If the law is `D`, then `1/|A| = j/2^L`, so
`|A|` divides `2^L`.  But `(m-1)!! (N)_m = 2^n |A|` and `(N)_m` is divisible by
`N(N-1)`; for `N >= 3` one of `N, N-1` is odd and at least 3, so an odd prime
divides `2^n |A|`, hence divides `|A|`.
(2) Let `S` be the string of bits read until halting.  The possible values
form a prefix-free set and `P(S = sigma) = 2^(-|sigma|)`, so the entropy of
`S` is `sum_sigma 2^(-|sigma|) |sigma| = E[B]` bits.  The output is a function
of `S`, so `log2 |A| = H(D) <= H(S) = E[B]`.  QED

Remark.  `log2 |A(N,m)| = log2 (N)_m + log2 (m-1)!! - n`.  For `N = 2^lam`,
`N >= 4m^2`, `SampleD` therefore uses at most
`(m-2) ceil(log2(m-1)) + n + lam + 1` bits more than the lower bound in
expectation (the optimum, within 2 bits of the entropy, is given by the
Knuth-Yao theorem, which is not used here).

**Truncated sampler `SampleD_r`.**  Run `SampleD(N,m)` but allow each
rejection loop at most `r` trials; if some loop fails `r` times, output the
fixed word `w_0 = ((1 2),(1 2),...,(1 2))` of length `m`.

**Proposition 9.3.**  Let `N >= 4m^2`, `r >= 1`.

1. Every output of `SampleD_r` is an identity word.
2. It reads at most `r (m lam + (n-1) ceil(log2(m-1)))` bits on every execution.
3. Its output law is `D_r = (1 - p_r) D(N,m) + p_r delta_{w_0}` with
   `p_r <= (3m/2)(17/32)^r`, and `TV(D_r, D(N,m)) <= p_r`.

*Proof.*  (1) `w_0` has even length.  (2) At most `r` trials per loop, `m`
loops of `lam` bits and `n-1` loops of at most `ceil(log2(m-1))` bits.
(3) The number of trials of a loop is independent of the accepted value, and
the acceptance probability of each loop does not depend on earlier accepted
values; so conditionally on no failure the output has law `D`.  A point trial
succeeds with probability `(N-j)/2^lam > N'/(2N) >= (1/2)(1 - (m-1)/(4m^2))
>= 15/32`; a matching trial with probability `> 1/2`.  Union bound over the
`m + n - 1 < 3m/2` loops.  QED

**Theorem 9.4 (conclusion of A5).**  Let `a > 0` be fixed, `lam = ceil(log2 N)`,
`m` even with `2 <= m <= lam^a`, and assume `2^(lam-1) >= 4 lam^(2a)` (true for
all large `lam`).  Then:

1. `TV(U(N,m), D(N,m)) < (3/2) lam^(2a) 2^(-lam)`, and `D(N,m)` is sampled
   exactly by `SampleD` in expected time and expected bit cost polynomial in
   `(m,lam)`: `E[B] < 2 lam m N/N' + (m-2) ceil(log2(m-1)) <= 2.2 lam m + m (log2 m + 1)`.
2. With `r = 2 lam`, `SampleD_r` reads at most
   `2 lam (m lam + (n-1) ceil(log2(m-1)))` bits on every execution, and
   `TV(U(N,m), D_r) <= (3/4) m^2/N + (3m/2)(17/32)^(2 lam) < 2.4 lam^(2a) 2^(-lam)`.

Both laws are supported on identity words, and both bounds are negligible in
`lam`.  So the conclusion asked for in A5 holds, in the expected-time reading
with the exact law `D(N,m)` and in the worst-case-time reading with `D_r`.

*Proof.*  (1) Corollary 6.6(3) and Proposition 9.1; `N/N' = 1/(1-(m-1)/N)
<= 16/15` because `(m-1)/N <= (m-1)/(4m^2) <= 1/16`, and
`ceil(log2(m-1)) <= log2 m + 1`.  (2) Proposition 9.3, the triangle inequality,
`N > 2^(lam-1)`, `(17/32)^2 < 1/2` and `3m/2 <= (3/4) m^2`:
`(3/2) m^2 2^(-lam) + (3/4) m^2 2^(-lam) < 2.4 lam^(2a) 2^(-lam)`.  QED

## 10. Boundary cases (claim A6)

- `m = 0`.  `Omega(N,0)` contains only the empty word.  Statement A defines
  `A(N,m)` for `m >= 2`; with the natural convention `A(N,0) = {empty word}`
  the formula of A1 gives `(-1)!! (N)_0/2^0 = 1` and all distances are 0.
- `m = 2`.  `Omega(N,2) = {(t,t)} = A(N,2)`, of size `N(N-1)/2 = 1!! (N)_2/2`.
  `U = D = Q`, all distances are 0, `rho = 0`, `M1 = 0`.  A2 holds trivially.
  A4's lower bound fails, which is why A4 is stated for `m >= 4`.
- Odd `m`.  A product of `m` transpositions has sign `(-1)^m`, so
  `Omega(N,m)` is empty; `U(N,m)` does not exist, and `A(N,m)`, `D`, `Q` are
  not defined (`m/2` is not an integer, no perfect matching).  No claim.
- `N < m` (even `m >= 4`).  `A(N,m)` is empty (it needs `m` distinct points),
  so `D(N,m)` and `TV(U,D)` do not exist; the count in A1 is `(N)_m = 0`,
  whereas the expression `N!/(N-m)!` is undefined.  `Omega(N,m)` is non-empty
  (`N >= 2`) and `Q(N,m)` exists.  Example: `N = 3`, `m = 4`:
  `Q(Omega^c) = 2/9 = E1`, `TV(U,Q) = 4/9` (exact enumeration).  The ranges
  of Theorems 6.4 and 6.5 exclude `N < m`.
- `N = 2`.  One transposition `t`; `Omega(2,m) = {t^m}` for even `m`.
  `A(2,2) = Omega(2,2)`, `TV(U,D) = 0`; `A(2,m)` is empty for `m >= 4`.
  `Q(2,m) = U(2,m)`, so `TV(U,Q) = 0 = Q(Omega^c)` (and `E1 = 0`).
- `N = 3`.  `|Omega(3,m)| = 3^(m-1)` for even `m >= 2` (the last letter is
  determined by the others, as in Lemma 3.5(3)).  `A(3,2) = Omega(3,2)` (3
  words, distance 0); `A(3,m)` is empty for `m >= 4`.
- `N = m` (the smallest `N` for which `D` exists).  `|A(m,m)| = (m-1)!! m!/2^n`,
  `rho = 2m(m-2)/3`, and `TV >= rho/(1+rho)` is close to 1.  Example
  `N = m = 4`: `TV = 17/20`, lower bound `16/19`.
- `m <= N < 2m^2`.  Only Proposition 4.1, Theorem 5.3 (which may exceed 1),
  the closed form (6.2) when `rbar < 1`, and the trivial bound
  `TV <= 1 < 2m^2/N` are proved.

All cases above were also checked by literal enumeration
(`check_counts.py`, `check_q.py`).

## 11. Relation to S-SPARSE and S-SPARSE-OLD (claim A7)

Sources read: `notes/project-map/RESULTS.md` (anchors `s-sparse-old`,
`s-sparse`), `experiments/20260922-sparse-global-sampler/proof.md` (SG-T1.v1),
`experiments/20260922-sparse-boundary/proof.md` (SB-T1.v1).  Their status in
the map is `accepted-inherited`; nothing in them was re-audited here.

What the records state.  With `P = N+m+2` and
`K = max{v <= N : v^(2v) <= P^4}`, the samplers H1 and H0 are exactly uniform
on the sets of identity words all of whose components have `v <= K` (H1),
respectively `g <= 1` or `v <= K` (H0), where a component of type `(v,k)` has
genus `g = (k-2v+2)/2`.  Their running time is polynomial in `N` and `m`
(expected `O(P^20)` bit time).  S-SPARSE-OLD: for even `m` with `m^3 <= N^2`
the TV distance to `U(N,m)` is at most `eta(N)`, where `eta(N) = 1` for
`N < 2^160` and `exp(-(ln N)^2/(10 ln ln N))` above.  S-SPARSE: the same for
`m <= N^(2/3) ln(N)/4` with `eta(N) = 1` for `N < 2^2048` and
`exp(-(ln N)^2/(48 ln ln N))` above.

**Does A2 follow from these two statements?  No** (`proved`).

1. Wrong direction.  `A(N,m)` is the set of identity words all of whose
   components have type `(2,2)`, i.e. `v = 2`, `g = 0` (Corollary 3.4).  Since
   `K >= 2`, `A(N,m)` is contained in the support of H1, which is contained in
   the support of H0.  For a uniform law on a subset `X` of `Omega`,
   `TV = 1 - |X|/W`.  Hence `TV(U,D) >= TV(U,H1) >= TV(U,H0)`: an upper bound
   on the errors of H1, H0 gives no upper bound on `TV(U,D)`.
2. Different size of error.  By Theorem 7.1, `TV(U,D) >= m^2/(3N+m^2)` for
   `m >= 4`, which is inverse-polynomial in `N`, while `eta(N)` is smaller
   than every inverse polynomial in `N`.  No bound of the S-SPARSE form can
   hold for `D`.
3. Onset.  Below `N = 2^160` (respectively `2^2048`) both records assert only
   the trivial bound 1, whereas A2 is required for every `(N,m)` in its range.
4. Cost model.  H0/H1 run in time polynomial in `N`; for `N = 2^lam` this is
   exponential in `lam`.  The conclusion of A5 needs `poly(m, lam)`, which
   `SampleD` has and H0/H1 do not.

**Does A2 follow from the proofs behind the records?  Yes.**  The proof of
SG-T1.v1 contains, for `m = 2k <= N` and `D_SG = N-m+1` (their `D`; here `N'`):

```text
(SG-1)  E X_{v,q} = C(N,v) [C_SG(v,2q)/(2q)!] S(N-v,k-q)/S(N,k)     marking
(SG-4)  S(N-v,k-q)/S(N,k) <= 4^q q! C(k,q) / D_SG^(2q)              fresh-pair incidence
(SG-3)  C_SG(v,2v-2+2g)/(2v-2+2g)! <= v^(v-3) b_v^g/g!,  b_v = (v^3-v)/36
```

with `C_SG(v,l) = h(v,l)` and `S(j,i) = Z(j,2i)/(2i)!`.  (SG-1) is Lemma 5.1
and (SG-4) is Lemma 5.2 with `D_SG^(2q)` in place of `rise(N',2q)` (SB-T1.v1,
Section 4, notes the rising-factorial form).  Both are elementary.  Section 5
was written after reading these files and uses the same mechanism; its
proofs are self-contained and were checked on enumerated data
(`check_counts.py`, C6).  Appendix A is a different route, found before
reading them, and does not use (SG-1) or (SG-4).  S-SPARSE
applies the two lemmas to the event "some component has more than `K`
vertices"; applying them to the event "some component is not of type
`(2,2)`" gives Theorem 5.3.  What is then needed is a bound on the connected
counts `h`:

- with the elementary bound of Lemma 3.5(4): Theorems 6.4 and 6.5, constants
  `(c,C) = (1/4, 3/4)` and `(1/2, 1)`, in the form `TV <= rho (1 + 14 m/N)`,
  no onset (`proved` here);
- with (SG-3), which S-SPARSE-OLD imports from Dubrovin-Yang-Zagier and which
  is not reproved here (`conditional`): summing over the genus as in SB-T1.v1
  (FG),

  ```text
  TV(U,D) <= S_DYZ(N,m) :=
     sum_{v=2}^{k+1} C(N,v) v^(v-3) (k)_{v-1} (4/N'^2)^(v-1) (1 + (v^3-v)/(9 N'^2))^(k-v+1)
     - N (N-1) k / N'^2 ,
  ```

  for all even `m = 2k <= N` (the subtracted term is the `(v,g) = (2,0)`
  term).  Its `(3,0)` term is `(2/3) m(m-2) (N)_3/N'^4`: the same leading
  constant `2/3`.  There is no onset: the thresholds `2^160` and `2^2048`
  come only from asking for a superpolynomially small error with the cutoff
  `K`, not from the lemmas.  Because (SG-3) has no `v^v` loss, `S_DYZ` stays
  useful for smaller `N` than the elementary closed form (6.2).  Evaluated
  exactly (`check_tv_bounds.py`, `4 <= m <= 40`): `S_DYZ N/m^2` is at most
  `0.887` for `N = m^2`, `0.688` for `N = 2m^2`, `0.657` for `N = 4m^2`,
  `0.634` for `N = 1000 m^2`.  The
  inequality (SG-3) itself holds on the exact table of `h(v,k)` for
  `v <= 31`, `k <= 60` (`empirical`, 465 cells, equality at `g = 0`).  A
  uniform closed-form evaluation of `S_DYZ` was not carried out.

Answer to A7.  A direct proof is needed for the statement of A2, because the
recorded theorems concern larger sampler classes, a different notion of
negligible, and a trivial bound below a huge onset.  The proof needs no new
idea beyond two lemmas already used inside S-SPARSE-OLD; with the elementary
count bound it gives `(c,C) = (1/4, 3/4)` and `(1/2, 1)` unconditionally and
without onset, and with the imported DYZ majorant it would give the same
leading constant `2/3` on a wider range.  The sharp constant
`(c,C) = (1/4, 2/3)` of Theorem A.8 does not come from this mechanism at all
(a first-moment bound is at least `rho`); it uses the exponential formula of
Appendix A.

## 12. What is not proved

1. `conjectured`: `TV(U(N,m),D(N,m)) <= rho` for all even `m` and all
   `N >= m`.  Proved: for `N >= 4m^2` (Theorem A.8).  The statement is trivial
   when `rho >= 1`, i.e. `N' <= (2/3) m(m-2)`.  Open: the window
   `(2/3) m(m-2) + m - 1 < N < 4m^2`.  `empirical`: true in every cell
   computed (656 grid cells with `m <= 60`, `N` up to `2^128`, and all `N`
   from `m` to `6m^2` for `m <= 16`).  In the data `TV/rho` lies between
   `0.9204` and `0.9213` at `N = 4m^2` for `4 <= m <= 60` and increases
   towards 1 as `N` grows.
2. `conjectured`: `sup_{N >= m} N TV/m^2 = 2/3`, not attained.  Proved:
   the supremum over `N >= 4m^2` equals `2/3` and is not attained
   (Theorem 7.1(5)); over all `N >= m` it is at most `2` (Corollary 6.6).
   Computer-assisted for a finite set of `m`: for every
   even `4 <= m <= 200` and every `N >= (5/4) m^2`, `TV <= m^2/N`.  Reason:
   the bound `M1bar(N,m)` obtained from Theorem 5.3 and Lemma 3.5(4) is a
   proved upper bound for each pair; `N M1bar(N,m)` is non-increasing in `N`
   for fixed `m` (each term is a constant times
   `N (N)_v / rise(N',2q)` with `v+1 <= 2q`; pair the numerator factors
   `N, N, N-1, ..., N-v+1` with the denominator factors
   `N'+v, N'+v-1, ..., N'`; each quotient is `(y+d)/y` with `d >= 0`, hence
   non-increasing in `N`, and the unpaired denominator factors increase);
   and exact evaluation at `N = ceil(5m^2/4)` gives
   `M1bar <= 0.927 m^2/N` for these `m`.  This covers finitely many `m`; no
   uniform estimate at `N = (5/4) m^2` was written down.
3. What limits the proved statements, and the first missing step.
   (i) All closed forms use the count bound `h(v,k) <= C(v,2)^(k-1)`
   (Lemma 3.5(4)) for the large components.  Compared with Hurwitz's formula
   it is too large by a factor of order `(e^2 v/16)^v` at `k = 2v-2`.  In
   Section 6, Lemma 6.3 controls the tail only when `rbar < 1`; for large `m`
   this means `N > 0.86 m^2`, and for small `m` more is needed (for `m = 6`
   it fails at `N = m^2`).  In Appendix A the tail (Lemmas A.4, A.7) needs
   `e^4 m^2/(16 N') < 1` with room; `N >= 4m^2` is what was used.
   (ii) Every first-moment bound satisfies `M1 >= rho`.  So Section 5 cannot
   prove `TV <= rho`, and it is void near `N = (2/3) m^2`, where `rho` is
   about 1.  Only the second-order argument of Appendix A (which bounds
   `theta` and uses `TV = 1 - 1/theta`) can reach the conjectures, and for
   `N < 4m^2` it needs a count bound without the loss in (i).  The first
   missing step is such a count bound (stand-alone lemma, not proved here):

   > **Lemma M.**  For all `v >= 2`, `g >= 0`:
   > `h(v, 2v-2+2g) <= (2v-2+2g)! v^(v-3) ((v^3-v)/36)^g / g!`.

   This is (SG-3) of Section 11 (imported there from Dubrovin-Yang-Zagier;
   it holds on the exact table for `v <= 31`, `k <= 60`).  With Lemma M,
   Theorem 5.3 gives the bound `S_DYZ` of Section 11, and (A-1) gives a bound
   on `theta` whose tail converges as soon as `m/N'` is small.  Whether this
   proves `TV <= rho` on the whole open window was not examined.
4. Not attempted: a closed formula for `W = |Omega(N,m)|`; any statement
   about `m^2 >> N`.

## 13. Dependencies, falsification attempts, checks

Dependencies of the proved claims.  Sections 2 to 10 and Appendix A use only
elementary facts proved in the text: the join/cut lemma (3.1), the sign of a
transposition, `1 - sum x_i <= prod(1-x_i) <= exp(-sum x_i)` on `[0,1]`,
`(1+4/k)^k <= e^4`, geometric series, and the numerical value `e^4 < 54.6`
(Appendix A also uses `e^(32/9) < 35.01`).  No literature theorem is used.
Theorem A.8 depends on Section 3, Lemma 6.2 and Appendix A only; Theorems
6.4 and 6.5 do not depend on Appendix A.
The project input "`k` even and `k >= 2(v-1)`" is reproved (Lemma 3.2).  The character formula
for `|Omega(N,m)|` and the Hurwitz and DYZ formulas appear only in numerical
cross-checks and in the conditional part of Section 11.

Falsification attempts (all exact arithmetic; `python3 -B`, Python 3.14.4,
standard library; commit `4e5bd9e`).

| script | what it tests | result |
|---|---|---|
| `check_counts.py` -> `out_counts.json` | `W` by four methods on `2<=N<=12`, even `m<=12` (regressions 27, 120, 3936); A1 by literal enumeration; Lemma 3.2, Corollary 3.4, the component formula, Lemmas 5.1 and 5.2, Proposition 4.1 on every identity word of 15 cells (up to 5 039 616 words); `h(v,k)` table and literal `h`; Lemma A.6 (class counts of `S_4`) | all ok |
| `check_tv_bounds.py` -> `out_tv.json` | exact `TV` on 656 cells (`m<=60`, `N` up to `2^128`) and all `m<=N<=6m^2` for `m<=16`; Prop. 4.1, Thm. 5.3, Lemma 5.2, Lemmas 6.1 to 6.3, Thms. 6.4, 6.5, 7.1; arithmetic of Thms. 6.4 and 6.5 for even `m<=3000`, including the table and the monotonicity used for Thm. 6.5; every step of Appendix A, including Thm. A.8 (`TV <= rho` on all 330 exact cells with `N >= 4m^2`, closed-form chain for even `m <= 3000`); Section 11 numbers | all ok |
| `check_q.py` -> `out_q.json` | literal enumeration of `Q` on 38 cells and an exact pattern method for all `N` (`m <= 8`); Lemmas 8.1, 8.3, 8.5, Props. 8.2, 8.4, Thm. 8.6 | all ok |
| `sampler_d.py` -> `out_sampler.json` | bijection of Prop. 9.1 exhaustively; bit-level exhaustive law of `SampleD_r`; seeded Monte Carlo (4 seeds) for bit cost; Prop. 9.2(1) for `3<=N<200` | all ok |
| `check_constants.py` -> `out_constants.json` | the 95 numerical inequalities used without displayed computation in Thms. 6.4, 6.5, 8.6, 9.4 and Appendix A (arithmetic only) | all ok |

Boundary and minimal cases examined: `m = 0, 2`, odd `m`, `N = 2, 3`,
`N < m`, `N = m`, `N' = 1`, near-minimal connected words (`k = 2v-2`,
compared with Hurwitz's formula for `v <= 12`), and the boundaries
`N = 2m^2`, `2m^2 +- 1`, `4m^2`, `4m^2 +- 1`.  A finite check can refute but
not prove the universal statements; the proofs are Sections 2 to 10.

## Appendix A. The exponential-formula bound: a second proof of A2, and the sharp constant

Part I proves A2 on `N >= 4m^2` again, with `C = 4/5`, by a route different
from Sections 5 and 6 (the exponential formula instead of a first-moment
bound).  It shares with the main proof only Section 3 and the ratio formula
(6.1).  Part II uses the same route to prove the sharp bound `TV <= rho` on
`N >= 4m^2` (Theorem A.8), which the first-moment method cannot give.  Apart
from Theorem A.8 and the places where it is quoted, nothing in Sections 0 to
13 depends on this appendix.

### Part I. Second proof of A2

Put `a(v,k) = h(v,k)/(v! k!)`; so `a(2,2) = 1/4`, `a(2,4) = 1/48`,
`a(3,4) = 1/6` (Lemma 3.5).

**Lemma A.1 (counting formula).**  For `N >= 2`, `m >= 0`,

```text
W = m! sum_{c>=0} (1/c!) sum_{ ((v_1,k_1),...,(v_c,k_c)) : k_1+...+k_c = m }
        (N)_{v_1+...+v_c}  prod_i a(v_i,k_i),
```

the inner sum over all `c`-tuples of pairs with `v_i >= 2`, `k_i >= 1`.

*Proof.*  By Lemma 3.3, `Omega(N,m)` is in bijection with the set of unordered
families `{(B_i, V_i, u_i)}` as in Lemma 3.3(3).  Ordered families with block
sizes `k_i` and vertex-set sizes `v_i` number
`[m!/prod k_i!] [(N)_V/prod v_i!] prod h(v_i,k_i)`, `V = sum v_i` (ordered
partitions of `[m]`; ordered families of disjoint subsets, obtained by cutting
an injective `V`-tuple into consecutive pieces; connected identity words).
Each unordered family with `c` members has `c!` orderings.  QED

**Theorem A.2.**  Let `m = 2n >= 2`, `N >= m`, and

```text
R(N,m) := sum_{k=4, k even}^{m} (2m)^(k/2) sum_{v=2}^{k/2+1} a(v,k) N'^(-(k-v)).
```

Then `theta <= 1 + ((m-2)/m)(exp(R(N,m)) - 1)`, hence
`TV <= ((m-2)/m)(exp(R(N,m)) - 1)`.

*Proof.*  Only tuples with `k_i` even and `2 <= v_i <= k_i/2+1 <= k_i`
contribute (Lemma 3.5(1)); for them `V <= m <= N` and
`(N)_m = (N)_V (N-V)...(N-m+1) >= (N)_V N'^(m-V)`.  So, with
`f_k := sum_{v=2}^{k/2+1} a(v,k) N'^v` and `F(x) := sum_{k=2, even}^{m} f_k x^k`,

```text
W <= m! (N)_m N'^(-m) sum_c (1/c!) sum_{k_1+..+k_c=m} prod f_{k_i}
   = m! (N)_m N'^(-m) [x^m] exp(F(x)).
```

`f_2 = N'^2/4`.  Write `F(x) = N'^2 x^2/4 + R(x)`, `R(x) = sum_{k=4}^{m} f_k x^k`,
and `exp(R(x)) = sum_j r_j x^j` (`r_j >= 0`, `r_0 = 1`, `r_j = 0` for odd `j`
and for `j = 2`).  Then
`[x^m] exp(F) = sum_{j even} r_j (N'^2/4)^((m-j)/2) / ((m-j)/2)!`.  Dividing by
`|A| = m! (N)_m/(4^n n!)` (2.1):

```text
theta <= sum_{j=0, even}^{m} r_j (2/N')^j (n)_{j/2}.                     (A-1)
```

For `j >= 4`: `(n)_{j/2} <= n(n-1) n^(j/2-2) = ((m-2)/m) n^(j/2)`.  With
`x_0 := (2m)^(1/2)/N'` (so `(2/N')^j n^(j/2) = x_0^j`):

```text
theta <= 1 + ((m-2)/m) sum_{j=4}^{m} r_j x_0^j <= 1 + ((m-2)/m)(exp(R(x_0)) - 1),
```

and `R(x_0) = sum_k (2m)^(k/2) N'^(-k) f_k = R(N,m)`.  Finally
`TV = 1 - 1/theta <= theta - 1`.  QED

**Lemma A.3 (series).**  Let `m >= 6` be even and `0 < z <= 1/(4m-2)`.  With
`b_k` as in Section 6,

```text
sum_{k=6, k even}^{m} b_k z^(k/2)  <=  5.3 z^3.
```

*Proof.*  For `6 <= k <= m`: `z <= 1/(4k-2)` and `k/2-3 >= 0`, so
`b_k z^(k/2) <= z^3 lam_k` with `lam_k := b_k (4k-2)^(-(k/2-3))`.  It remains
to show `sum_{k>=6, k even} lam_k <= 5.3`.  First values, from (6.1) (exact
rationals; decimals rounded up in the last digit):

```text
b_6  = 18/5                                                 lam_6  = 3.6
b_8  = b_6 (5/3)^5 (8*10)/(16*7)   = 6250/189    = 33.0688  lam_8  = b_8/30    = 1.102294
b_10 = b_8 (3/2)^7 (10*12)/(16*9)  = 421875/896  = 470.8427 lam_10 = b_10/38^2 = 0.326069
b_12 = b_10 (7/5)^9 (12*14)/(16*11)              = 9285.916 lam_12 = b_12/46^3 = 0.095401
```

Tail.  By (6.1) and `(1+4/k)^(k-1) <= e^4 k/(k+4)` (proof of Lemma 6.2),
`b_{k+2}/b_k <= e^4 k (k+2)/(16 (k+1))`.  Further

```text
lam_{k+2}/lam_k = (b_{k+2}/b_k) (4k-2)^(k/2-3) / (4k+6)^(k/2-2)
                = (b_{k+2}/b_k) (4k+6)^(-1) (1 - 8/(4k+6))^(k/2-3)
               <= (b_{k+2}/b_k) (4k+6)^(-1) exp( -(4k-24)/(4k+6) ).
```

For `k >= 12`: `(4k-24)/(4k+6) = 1 - 30/(4k+6) >= 4/9`, and
`k(k+2)/((k+1)(4k+6)) < 1/4` (because `4k^2+8k < 4k^2+10k+6`).  Hence, for
every even `k >= 12`,

```text
lam_{k+2}/lam_k < e^4 e^(-4/9) / 64 = e^(32/9)/64 < 35.01/64 < 0.548.
```

So `sum_{k>=12} lam_k <= lam_12/(1-0.548) <= 0.095401/0.452 < 0.211065`, and
`sum_{k>=6} lam_k < 3.6 + 1.102294 + 0.326069 + 0.211065 = 5.239428 < 5.3`.
QED

(`check_tv_bounds.py` confirms (6.1), the ratio bound for `12 <= k <= 398`,
and the partial sum `sum_{k=6}^{400} lam_k = 5.16312...`.)

**Lemma A.4.**  `R(N,m) = 2m^2/(3N') + m^2/(12 N'^2) + T`, where `T` is the part
with `k >= 6`; and `T <= 5.5 m^3/N'^2` if `m >= 6` and `N >= 4m^2`.

*Proof.*  The `k = 4` part is `(2m)^2 [a(3,4)/N' + a(2,4)/N'^2]`.  For
`k >= 6`, `u = k/2+1`: by Lemma 3.5(4), `a(v,k) <= C(v,2)^(k-1)/(v! k!)`; the
terms `g(v) = C(v,2)^(k-1) N'^v/v!` satisfy `g(v-1)/g(v) <= u/N' <= eta :=
(m/2+1)/N'`, so `sum_v g(v) <= g(u)/(1-eta)` and the `k`-part of `T` is at most
`b_k m^(k/2) N'^(1-k/2)/(1-eta) = N' b_k y^(k/2)/(1-eta)` with `y = m/N'`.  For
`N >= 4m^2`: `N' > m(4m-1)`, so `y < 1/(4m-1) < 1/(4m-2)` and Lemma A.3 gives
`T <= 5.3 N' y^3/(1-eta) = 5.3 m^3/(N'^2 (1-eta))`; and `N' >= 23 m` gives
`eta <= (1/2 + 1/6)/23 = 2/69`, `5.3 (69/67) < 5.5`.  QED

**Corollary A.5.**  For even `m >= 2` and `N >= 4m^2`:
`TV <= (4/5) m^2/N`, and `TV <= rho (1 + 2.2 m^2/N)` if `m >= 4`.

*Proof.*  Let `t = m^2/N'` and `Rb = 2t/3 + t/(12N') + 5.5 t m/N'` (last term
only if `m >= 6`).  By Lemma A.4, `R(N,m) <= Rb`, so by Theorem A.2
`TV <= ((m-2)/m)(exp(Rb) - 1)`.  For `0 <= x < 2`,
`exp(x) - 1 = sum_{i>=1} x^i/i! <= x sum_{i>=0} (x/2)^i = x/(1 - x/2)`.

Case `m >= 6`.  `t <= m^2/(4m^2-m+1) = 1/(4 - 1/m + 1/m^2) <= 36/139 < 0.259`
(the middle expression decreases in `m` for `m >= 2`), and `N'/N >= 139/144`
(as in the proof of Theorem 6.4).  With `1/N' = t/m^2` and `m/N' = t/m`:

```text
Rb = t [ 2/3 + t/(12 m^2) + 5.5 t/m ] <= t (0.6673 + 1.4245/m) <= 0.9048 t <= 0.2344,
exp(Rb) - 1 <= Rb/(1 - 0.1172) <= 1.1328 Rb,
((m-2)/m)(0.6673 + 1.4245/m) = 0.6673 + 0.0899/m - 2.849/m^2 <= 0.6673 + 0.0899^2/(4*2.849) < 0.6681.
```

Hence `TV <= 1.1328 * 0.6681 t < 0.7569 t <= 0.7569 (144/139) m^2/N < 0.785 m^2/N`.
For the second claim, `((m-2)/m)(2t/3) = rho`, so
`TV <= rho [Rb/(2t/3)] / (1 - Rb/2)` with

```text
Rb/(2t/3) = 1 + t/(8 m^2) + 8.25 t/m <= 1 + 1.3785 t,
1/(1 - Rb/2) = 1 + (Rb/2)/(1 - Rb/2) <= 1 + 0.4524 t/0.8828 <= 1 + 0.5125 t,
(1 + 1.3785 t)(1 + 0.5125 t) <= 1 + (1.891 + 0.7065 * 0.259) t <= 1 + 2.074 t <= 1 + 2.149 m^2/N.
```

Case `m = 4`.  `N' >= 61`, `t <= 16/61`, `Rb = t(2/3 + 1/(12N')) <= 0.6681 t <= 0.1753`,
`TV <= (1/2) Rb/(1-Rb/2) <= 0.3662 t <= 0.3662 (64/61) m^2/N < 0.385 m^2/N`, and
`TV/rho <= (1 + t/128)(1 + 0.3662 t) <= 1 + 0.375 t <= 1 + 0.394 m^2/N`.
Case `m = 2`: `R = 0`.  QED

`check_tv_bounds.py` verifies (A-1), the two inequalities after it, Lemmas A.3
and A.4 and Corollary A.5 in exact rational arithmetic on the same grid
(checks K2 to K7 and the series constants).

### Part II. The sharp constant

**Lemma A.6 (connected counts at `k = 6`).**  `h(2,6) = 1`, `h(3,6) = 240`,
`h(4,6) = 2880`; hence `a(2,6) = 1/1440`, `a(3,6) = 1/18`, `a(4,6) = 1/6`.
Moreover `|Omega(4,6)| = 3936`.

*Proof.*  `h(2,6) = 1` by Lemma 3.5(2).  As in Lemma 3.5(3), a word
`(t_1,...,t_6)` over `T_3` is an identity word exactly when
`t_6 = t_1 ... t_5` (an odd permutation of `[3]`, hence a transposition); so
there are `3^5 = 243` identity words, of which only the 3 constant words are
not connected on `[3]`: `h(3,6) = 240`.

`|Omega(4,6)|`.  For a cycle type `X` of `S_4` let `u_i(X)` be the number of
words `(t_1,...,t_i)` over `T_4` with `t_1 ... t_i` of type `X`.  By Lemma 3.1,
for a permutation `sigma` of type `X` the number of transpositions `(a b)`
such that `sigma (a b)` has type `Y` is:

```text
from 1^4   : 6 to 2.1^2
from 2.1^2 : 1 to 1^4   (a, b the two points of the 2-cycle)
             4 to 3.1   (one point of the 2-cycle, one fixed point)
             1 to 2^2   (the two fixed points)
from 3.1   : 3 to 2.1^2 (two points of the 3-cycle)
             3 to 4     (the fixed point and a point of the 3-cycle)
from 2^2   : 2 to 2.1^2 (the two points of one 2-cycle)
             4 to 4     (one point of each 2-cycle)
from 4     : 4 to 3.1   (two cyclically adjacent points)
             2 to 2^2   (two opposite points)
```

Hence, writing `u_i` as a vector over `(1^4, 2.1^2, 3.1, 2^2, 4)`:

```text
u_0 = (1, 0, 0, 0, 0)          u_3 = (0, 120, 0, 0, 96)
u_1 = (0, 6, 0, 0, 0)          u_4 = (120, 0, 864, 312, 0)
u_2 = (6, 0, 24, 6, 0)         u_5 = (0, 3936, 0, 0, 3840)
```

and `|Omega(4,6)| = u_6(1^4) = u_5(2.1^2) * 1 = 3936`.

By Corollary 3.4 the multiset of component types of a word of `Omega(4,6)`
is `{(4,6)}`, `{(3,6)}`, `{(2,6)}` or `{(2,2),(2,4)}` (the `k_i` are even with
sum 6, `2 <= v_i <= k_i/2+1`, and `sum v_i <= 4`).  By Lemma 3.3 the numbers
of words are `h(4,6)`, `C(4,3) h(3,6) = 960`, `C(4,2) h(2,6) = 6`, and
`6 * C(6,2) = 90` (an ordered pair of disjoint transpositions, 6 choices, the
first at 2 of the 6 positions and the second at the other 4).  So
`h(4,6) = 3936 - 960 - 6 - 90 = 2880`.  QED

**Lemma A.7 (tail from `k = 8`).**  Let `m >= 8` and `N >= 4m^2`.  Then

```text
T8 := sum_{k=8, k even}^{m} (2m)^(k/2) sum_{v=2}^{k/2+1} a(v,k) N'^(-(k-v))  <=  74 m^4 / N'^3.
```

*Proof.*  As in the proof of Lemma A.4, the `k`-part of `T8` is at most
`Ebar_k := b_k m^(k/2) N'^(1-k/2)/(1-eta)` with `eta <= 2/69`, and
`Ebar_{k+2}/Ebar_k = (b_{k+2}/b_k) y` with `y = m/N' < 1/(4m-1)`.  First,
`Ebar_8 = b_8 m^4/(N'^3 (1-eta)) <= (6250/189)(69/67) m^4/N'^3 <= 34.06 m^4/N'^3`.
By (6.1), `b_10/b_8 = (3/2)^7 (120/144) <= 14.2384` and
`b_12/b_10 = (7/5)^9 (168/176) <= 19.722`; and for even `k >= 12` with
`k+2 <= m`, `Ebar_{k+2}/Ebar_k < (e^4/16)(k+1)/(4m-1) <= (e^4/16)(m-1)/(4m-1)
< e^4/64 < 0.8532`.  Therefore:

- `m = 8`: `T8 <= Ebar_8`;
- `m = 10` (`y < 1/39`): `T8 <= Ebar_8 (1 + 14.2384/39) <= 1.3651 Ebar_8`;
- `m >= 12` (`y < 1/47`):
  `T8 <= Ebar_8 [ 1 + (14.2384/47)(1 + (19.722/47)/(1 - 0.8532)) ] <= 2.169 Ebar_8`.

In all cases `T8 <= 2.169 * 34.06 m^4/N'^3 <= 74 m^4/N'^3`.  QED

**Theorem A.8 (sharp bound).**  Let `m >= 2` be even and `N >= 4m^2`.  Then
`theta <= 1/(1-rho)`, that is

```text
TV(U(N,m), D(N,m))  <=  rho  =  2 m (m-2) / (3 (N-m+1)).
```

Consequently `TV < (2/3) m^2/N` on this range.  The constant `2/3` is best
possible in A2: for every `C < 2/3` and every `c > 0` there are pairs with
`m^2 <= cN` and `TV > C m^2/N`.

*Proof.*  For `m = 2`, `theta = 1`.  Let `m >= 4`.  Put `t = m^2/N'` and
`R_1 = 2t/3`, so `rho = pi_1 R_1` with `pi_1 = 1 - 2/m`; put
`pi_2 = pi_1 (1 - 4/m)` and `pi_3 = pi_2 (1 - 6/m)` (`pi_2 = 0` for `m = 4`,
`pi_3 = 0` for `m <= 6`).  Since `m^2/(4m^2-m+1)` decreases in `m`, `rho < 1`.

Step 1 (from (A-1)).  `(2/N')^j (n)_{j/2} = x_0^j prod_{i=0}^{j/2-1} (1 - 2i/m)`.
The product is `pi_1` for `j = 4`, `pi_2` for `j = 6`, and at most `pi_3` for
`8 <= j <= m` (its factors lie in `[0,1]`, as `2i <= j-2 <= m-2`).  Also
`r_4 = f_4` and `r_6 = f_6`.  Let `A4 = f_4 x_0^4`, `A6 = f_6 x_0^6` (zero if
`m = 4`) and `T8 = sum_{k=8}^{m} f_k x_0^k` (zero if `m <= 6`; this is the `T8`
of Lemma A.7), so that `R := R(N,m) = A4 + A6 + T8`.  Then, by (A-1),

```text
theta <= 1 + pi_1 A4 + pi_2 A6 + pi_3 sum_{j=8}^{m} r_j x_0^j ,
sum_{j>=8} r_j x_0^j = exp(R) - 1 - A4 - A6 = T8 + sum_{i>=2} R^i/i! <= T8 + (R^2/2)/(1 - R/3)
```

(for `0 <= R < 3`, because `i! >= 2 * 3^(i-2)` for `i >= 2`).  Hence

```text
theta - 1 <= pi_1 A4 + pi_2 A6 + pi_3 [ T8 + (R^2/2)/(1 - R/3) ].            (A-2)
```

Step 2 (values).  `A4 = R_1 (1 + 1/(8N'))` (Lemma A.4).  By Lemma A.6,
`A6 = (2m)^3 [1/(6N'^2) + 1/(18N'^3) + 1/(1440N'^4)] = (4m^3/(3N'^2)) omega`
with `omega := 1 + 1/(3N') + 1/(240N'^2)`.  By Lemma A.7, `T8 <= 74 m^4/N'^3`.

Step 3 (reduction).  `pi_1 A4 = rho + rho/(8N')` and
`rho/(1-rho) >= rho + rho^2`.  So `theta - 1 <= rho/(1-rho)` follows from

```text
rho/(8N') + pi_2 A6 + pi_3 [ T8 + (R^2/2)/(1 - R/3) ]  <=  rho^2 = pi_1^2 R_1^2.
```

Divide by `pi_1 t^2` and use `N' t = m^2`.  With `R = R_1 (1 + eps')`,
`eps' = t/(8m^2) + (2t/m) omega + T8/R_1 <= t/(8m^2) + (2t/m) omega + 111 t^2/m^2`,
the inequality to prove becomes `Y := c_1 + c_2 + c_3 + c_4 <= (4/9) pi_1`, where

```text
c_1 = 1/(12 m^2),
c_2 = (1 - 4/m) (4/(3m)) omega,
c_3 = (1 - 4/m)(1 - 6/m) T8/t^2  <=  (1 - 4/m)(1 - 6/m) 74 t/m^2,
c_4 = (1 - 4/m)(1 - 6/m) (2/9) (1 + eps')^2 / (1 - R/3).
```

Step 4 (cases).

- `m = 4`: `Y = c_1 = 1/192 <= 2/9`.
- `m = 6` (`N' >= 139`): `Y = 1/432 + (1/3)(4/18) omega < 0.0024 + 0.0743 < (4/9)(2/3)`.
- `8 <= m <= 18` (`N' >= 249`, `t <= 64/249 < 0.2571`, `omega < 1.0014`):
  `c_1 < 0.0014`; `c_2 < 0.0835` because `(m-4)/m^2 <= 1/16`;
  `c_3 < 74 * 0.2571 * 0.0024 < 0.0457` because `(m-4)(m-6)/m^4 <= 24/10^4`
  for `m = 8, 10, ..., 18` (the values are `8/4096`, `24/10^4`, `48/20736`,
  `80/38416`, `120/65536`, `168/104976`); `eps' < 0.18` (its three terms
  decrease in `m`; at `m = 8`, `t = 0.2571` they are below `0.0006`,
  `0.0644`, `0.1147`); so `R < (2/3)(0.2571)(1.18) < 0.2023` and
  `(2/9)(1+eps')^2/(1-R/3) < 0.3318`; with
  `(1-4/m)(1-6/m) <= (14/18)(12/18)`: `c_4 < 0.1721`.  So
  `Y < 0.3027 < 1/3 <= (4/9) pi_1`.
- `m >= 20` (`N' >= 1581`, `t <= 400/1581 < 0.2531`, `omega < 1.00022`):
  `c_1 < 0.00021`; `c_2 <= (4/(3m)) omega < 0.06669`; `c_3 <= 74 t/m^2 < 0.0469`;
  `eps' < 0.0432`; `R < 0.1761`; `c_4 <= (2/9)(1+eps')^2/(1-R/3) < 0.257`.  So
  `Y < 0.3708 < 0.4 <= (4/9) pi_1`.

In every case `R < 3`.  This proves `theta <= 1/(1-rho)`, and
`TV = 1 - 1/theta <= rho`.

`rho < (2/3) m^2/N` is equivalent to `(m-2) N < m (N-m+1)`, i.e. to
`m(m-1) < 2N`, which holds.  Optimality: by Theorem 7.1(4), for fixed `m`,
`N TV/m^2 -> (2/3)(1 - 2/m)`; given `C < 2/3` and `c > 0` choose `m` with
`(2/3)(1-2/m) > C` and then `N` large.  QED

`check_tv_bounds.py` verifies Step 1 (H1), the values of Step 2 (H2, H3), the
inequality of Step 3 with the closed forms for even `m <= 3000` (H4), and
`TV <= rho` on every exact cell with `N >= 4m^2` (H5: 330 grid cells and the
dense scan); `check_counts.py` C7 recomputes Lemma A.6 by enumeration;
`check_constants.py` recomputes the decimals of Step 4.
