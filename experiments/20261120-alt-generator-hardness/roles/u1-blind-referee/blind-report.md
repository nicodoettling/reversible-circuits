# U1 blind referee report (u1-blind-referee)

Date 2026-11-20.  Repository commit 4e5bd9e, branch
research/alt-generator-hardness-20261120.  Python 3.14.4, standard library only.

Blind boundary: under the run directory I read only `u1/statements.md`.  I did
not read other roles, the coordinator directory, the claim ledger, other
experiments, the project map, the manuscript or notes.  Items marked "author
only" (A7, C5(i)) are skipped; the E5 abelian instance is included.

Status labels follow AGENTS.md: proved / conditional / empirical /
conjectured / refuted / unresolved.  "Exact check" means an exact
integer/rational computation; it supports but never replaces a proof of a
universal claim.

Conventions: `n := N - m + 1`; `(x)_j = x(x-1)...(x-j+1)`; `M = N(N-1)/2`;
`(-1)!! = 1`.  Products act rightmost first (irrelevant for identity words,
because `t_1...t_m = id` iff `t_m...t_1 = id`).

## 1. Verdict table

| statement | verdict | repaired form / constants |
|---|---|---|
| A1 | true as stated (proved) | needs `N >= m` (stated in the preamble) |
| A2 | true as stated (proved) | `c = 1/4`, `C = 1.04`: `TV(U,D) <= 1.04 m^2/N` for all even `m >= 2`, `N >= 4m^2`. Sharper, for `0 < c <= 1/4` and `N >= m^2/c`: `TV <= exp((2/3 + c''/4) m^2/(N-m+1)) - 1`, `c'' = c/(1-c/2)`; `C(c) -> 2/3` as `c -> 0`. The range contains every pair with `m <= N^(1/4)`. |
| A3 | true once stated (proved) | `TV(U,Q) <= TV(U,D) + 1 - Q(A) <= 1.54 m^2/N` for `N >= 4m^2`; `TV(U,Q) >= 0.27 m(m-2)/N` for `m >= 4`; two-sided bounds on `Q(Omega^c)`; `N*TV(U,Q) -> m(m-2)/3`, `N*Q(Omega^c) -> m(m-2)/6` |
| A4 | sharp: yes (proved) | `TV(U,D) >= 0.27 m^2/N` for `m >= 4`, `N >= 4m^2`; `lim N*TV(U,D) = 2m(m-2)/3` for fixed even `m` (0 for `m=2`), with exact `1/N` corrections |
| A5 | conclusion true (proved) | exact sampler with expected cost `<= m*lambda/(1-m/N) + m*ceil(log2 m)` bits (`N = 2^lambda`), `<= 2m*lambda*N/(N-m) + m*ceil(log2 m)` (general `N`); every exact fair-coin sampler for `D` has unbounded worst case (non-dyadic law; sole exception `(N,m) = (2,2)`, and trivially `m = 0`); a trial budget `12m+16*lambda` plus an identity fallback gives worst-case `poly` time, identity output always, extra TV `<= 2^-lambda` |
| A6 | resolved (proved) | see section 2.6 |
| B1 | true as stated (proved) | |
| B2 | true as stated (proved) | the root condition `f(e)=e'` is superfluous; one-directional label-preserving maps suffice for one inclusion |
| B3 | radius `2r+1` optimal (proved, witness) | witness `Z_{2r+2}` vs `Z_{2r+3}`; with directed out-balls only `m <= r+1` holds (tight); no extra hypothesis needed for non-injective `phi` or non-symmetric `phi(S)` |
| B4 | true; exact condition found (proved) | equality for all lengths `<= m` iff `ker(pi)` meets `{ev_G(w): |w| <= m}` only in `e`. `ker(pi) cap B_m = {e}` is sufficient; necessary when `phi(S)` is closed under inverses, not necessary in general (witness) |
| B5 | true only after repair (proved) | the precise content is: `U_S(m;id)` is a function of the labeled ball `B_floor(m/2)`; global parameters are invisible exactly to the extent they are not determined by that ball, and are fully visible when `diam <= m/2` |
| C1 | true as stated (proved) | |
| C2 | true (proved), with hidden hypotheses | the "consequently" clause is meaningful only for uniform algorithms (for a fixed library a non-uniform finder hard-wires a relation whenever `delta > 0`); sampler and finder classes must match |
| C3 | efficiency is needed (counterexample models) | conditional on a PRG: a sampler that outputs only `T`-words yet is computationally indistinguishable from `U` with `delta ~ 1`; unconditional against fixed-size circuits. Weakest surviving form: replace `delta` by `U(Omega \ T')` for an efficiently decidable `T' >= T cap Omega` |
| C4 | true after repair (proved) | needs a family indexed by `lambda`, efficient `T`, and "finder" in the infinitely-often sense; explicit `q`-sample terms in section 4.4 |
| C5(ii) | computed and bounded (proved + exact checks) | `delta <= TV(U,D) <= 1.04 m^2/N`; `delta >= 0.27 m(m-2)/N` (`m>=4`, `N>=4m^2`); `lim N*delta = m(m-2)/3`, half of `lim N*TV(U,D)`; `T` decidable in `O(m^3)` |
| C5(iii) | consequence stated (proved) | `Omega \ T` words are exactly nontrivial relations, equivalent to collisions of the 4-letter Cayley hash modulo free reduction; C2 makes "good exact sampler" imply "collision finder with success `>= delta - eps`"; says nothing about the positive 2-letter hash at bounded length |

## 2. Statement A

### 2.0 Common lemmas

For a word `w` in `T_N^m` let `Gamma(w)` be the multigraph on `[N]` with one
edge `{a,b}` per letter `(a b)`.  Its components with at least one edge have
`v_i` vertices and `k_i` letters; `V(w) = sum v_i` is the number of touched
points.

**L1 (factorisation; proved).**  Letters in different components are disjoint
transpositions and commute, so adjacent swaps sort `w` into the concatenation
of its component subwords without changing `ev(w)`.  The component products
have disjoint supports, so `ev(w) = id` iff every component subword is an
identity word.

**L2 (connected support; proved).**  If an identity word of length `k` has
connected support on `v >= 2` points, then `k` is even and `k >= 2(v-1)`.
Proof: let `pi_j = t_1...t_j`, `kappa_j` = number of components of the graph of
the first `j` letters on the `v` points, `c_j` = number of cycles of `pi_j` on
those points.  Each cycle of `pi_j` lies inside a component.  Multiplying by
`t_j = (a b)` merges or splits one cycle (`c` changes by `-1` or `+1`).  If
`a, b` lie in different components, they lie in different cycles, so `c` and
`kappa` both drop by 1.  Exactly `v-1` steps are of this kind.  Since
`c_0 = c_k = v`, the other `k-(v-1)` steps must contribute `+(v-1)`, so
`k-(v-1) >= v-1`.  Parity: `id` is even.

**L3 (proved).**  For `w` in `Omega(N,m)`: `V(w) <= m`, with equality iff
`w` is in `A(N,m)`.  Proof: `V = sum v_i <= sum (k_i/2 + 1) = m/2 + c` and
`c <= m/2` since every `k_i >= 2`.  Equality forces every `k_i = 2` and
`v_i = 2`, i.e. every component is one transposition used twice: that is
`A(N,m)`.

**Counting objects (definitions).**  `a(m,V)` is the number of identity words
of length `m` on point set `[V]` touching every point.  `h(k,v)` is the number
of those with connected support (`k` letters, `v` points).  `b0(K,W)` is the
number of spanning identity words on `[W]` of length `K` with no component
equal to a doubled transposition.  By relabelling,
`|Omega(N,m)| = sum_V C(N,V) a(m,V)`.  By L1 and the exponential formula
(vertices and positions both labelled),

```text
sum_{K,W} b0(K,W) x^W y^K/(W!K!) = exp( H'(x,y) ),
H'(x,y) = sum_{(k,v) != (2,2)} h(k,v) x^v y^k/(v!k!).
```

### 2.1 A1: true (proved)

Every letter of a word in `A(N,m)` commutes with every other letter, so the
word can be sorted to `t_1 t_1 t_2 t_2 ... = id`.  The word determines the
perfect matching of equal positions (`(m-1)!!` choices) and the injective
assignment of pairwise disjoint transpositions to the `m/2` pairs, which are
distinguishable position sets: `N(N-1)/2 * (N-2)(N-3)/2 * ... =
N!/((N-m)! 2^(m/2))` choices.  Equivalently `|A| = C(N,m) a(m,m)` with
`a(m,m) = m!^2/(2^m (m/2)!)`.  Exact check: brute-force enumeration for
`(N,m)` in `{(2,2),(3,2),(4,2),(4,4),(5,4),(6,4),(6,6)}` (`e1_counts.py`).

### 2.2 A2: true as stated (proved), explicit constants

**Exact expansion (proved).**  Every `w` in `Omega(N,m)` splits uniquely into
the positions `P` (`|P| = K`) and points `X` (`|X| = W`) of its nontrivial
components (`b0(K,W)` choices given `P` and `X`) and a trivial part, which is an
`A`-word on the remaining `m-K` positions and `m-K` points.  Hence with
`d := K - W = m - V`,

```text
|Omega(N,m)| = sum_{K,W} C(N,m-d) C(m,K) C(m-d,W) b0(K,W) a(m-K,m-K).
```

Divide by `|A| = C(N,m) a(m,m)`, using `C(N,m-d)/C(N,m) = (m)_d/(N-m+d)_d` and
`a(m-K,m-K)/a(m,m) = (m-K)!^2 2^K (m/2)_{K/2}/m!^2`:

```text
R(N,m) := |Omega \ A|/|A|
        = sum_{K>=4, W} b0(K,W)/(K!W!) * 2^K (m/2)_{K/2} / (N-m+K-W)_{K-W},
TV(U,D) = 1 - |A|/|Omega| = R/(1+R)      (D is uniform on the subset A).
```

Exact check: the identity was verified in exact arithmetic for all even
`m <= 30` on several `N`-grids (`a2_structure.py`).

**Upper bound (proved).**  We have `2^K (m/2)_{K/2} <= (2m)^{K/2}`, and this
vanishes for `K > m`.  Also `(N-m+d)_d >= n^d` with `n = N-m+1`.  Since `exp(H')`
has nonnegative coefficients and `K <= m` involves only components with
`k <= m`,

```text
R <= exp(Phi) - 1,   Phi := sum_{k=4..m, k even} sum_v h(k,v)/(v!k!) (2m)^{k/2} n^{v-k}.
```

If `n >= m^2/c''`, write `(2m)^{k/2} n^{v-k} = (m^2/n) 2^{k/2} m^{k/2-2} n^{-(k-v-1)}`.
Then use `n^{-(k-v-1)} <= (c''/m^2)^{k-v-1}`, valid because `k-v-1 >= 0` by L2.
The exponent of `m` becomes `2v - 3k/2 <= 2 - k/2 <= 0`, and `m >= k`, so

```text
Phi <= Gamma(c'') m^2/n,
Gamma(c) := sum_{k>=4 even} sum_{v=2}^{k/2+1} 2^{k/2} c^{k-v-1} k^{2v-3k/2} h(k,v)/(v!k!).
```

**Evaluation of Gamma (proved: finite exact computation plus analytic tail).**
`Gamma(c) = sum_j g_j c^j` has nonnegative coefficients.  The only `c^0` term is
`(k,v) = (4,3)` with `h(4,3) = 24`, giving `g_0 = 2/3`.  Further coefficients
are `g_1 = 131/576`, `g_2 = 421/7776`, `g_3 = 0.01013`, `g_4 = 0.00158`, and so
on (`gamma_series.json`).  `h(k,v)` was computed exactly for `k <= 60` from
`|Omega(u,k)|`, `u <= 32`, which were obtained by two independent methods: the
character formula and an elementary conjugacy-class walk.  Both agree
(`verify_classdp.json`).  For the tail `k > 60` I use
`h(k,v) <= |Omega(v,k)| <= (v(v-1)/2)^(k-1)`, because the last letter is forced.
For `c <= 1/3` consecutive crude terms in `v` grow by a factor `>= 16`, so the
`v`-sum is at most `(16/15)` times the `v = k/2+1` term.  That term,
`tau(j)` with `j = k/2`, has the exact ratio

```text
tau(j+1)/tau(j) = c (j/(j+1))^(j-1) ((j+2)/j)^(2j-1) (j+1)(j+2)/(8j(2j+1))
               <= (c e^3/16) e^(3/(2j)) (1 + 3/j + 2/j^2)
```

(elementary inequalities `ln(1+x) >= x - x^2/2` and `ln(1+x) <= x`; the closed
form was verified exactly for `j < 400`, see `a2_tail_check.json`).  At
`c'' = 2/7` this gives

```text
Gamma(2/7) = 0.7363136712820978 (exact partial sum k <= 60) + tail <= 2.2e-15.
```

Since `(Gamma(c) - 2/3)/c` is nondecreasing, `Gamma(c) <= 2/3 + c/4` for
`0 <= c <= 2/7`.

**Theorem A2 (proved).**  Let `0 < c <= 1/4`, `c'' = c/(1-c/2)`.  For every
even `m >= 2` and every `N >= m^2/c`:

```text
TV(U(N,m),D(N,m)) <= exp(Gamma(c'') m^2/(N-m+1)) - 1 <= C(c) m^2/N,
C(c) = Gamma(c'') exp(c'' Gamma(c'')) / (1 - c/2).
```

Here `m <= m^2/2 <= cN/2` gives `n >= N(1-c/2)` and `m^2/n <= c''`, and
`e^x - 1 <= x e^x`.  Numerically:

| c | c'' | Gamma(c'') upper bound | C(c) upper bound | c' (A4) |
|---|---|---|---|---|
| 1/4 | 2/7 | 0.736314 | **1.0386 -> C = 1.04** | 0.2701 |
| 1/8 | 2/15 | 0.697978 | 0.8172 | 0.3037 |
| 1/16 | 2/31 | 0.681568 | 0.7352 | 0.3190 |
| 1/64 | 2/127 | 0.670262 | 0.6828 | 0.3298 |
| 1/1024 | 2/2047 | 0.666889 | 0.6677 | 0.3331 |

Range: `m <= N^(1/4)` with `m >= 2` gives `N >= m^4 >= 4m^2`, so the
`c = 1/4` range contains all such pairs.  Nothing blocks the sharper form:
the shape `m^2/N` is attained (A4), and the leading constant `2/3` is sharp as
`m -> infinity`, `m^2/N -> 0`.  Exact check (empirical, not a proof): over
`2 <= m <= 60` and `N` from `4m^2` to `10^9`, the largest observed
`N*TV/m^2` is 0.6444.

### 2.3 A3: statement and proof (proved)

`Q` puts mass `1/((m-1)!! M^(m/2))` per compatible matching.  A word has
`prod_tau (mult(tau)-1)!!` compatible matchings, or none if some multiplicity
is odd.  On `A` the count is exactly 1, so `Q(.|A) = D` and

```text
TV(D,Q) = 1 - Q(A),   Q(A) = (N)_m/(N(N-1))^(m/2),
1 - Q(A) <= C(m/2,2) (4N-6)/(N(N-1)) <= m(m-2)/(2N)   (union bound over pairs of pairs).
```

**Theorem A3.**  For even `m >= 2` and `N >= 4m^2`:

```text
TV(U,Q) <= TV(U,D) + 1 - Q(A) <= 1.04 m^2/N + m(m-2)/(2N) <= 1.54 m^2/N;
TV(U,Q) >= U(identity words with an odd multiplicity) >= (m(m-2)/(3N)) e^{-Phi}
        >= 0.27 m(m-2)/N.
```

For every `N >= 2` and even `m >= 2`, the following two-sided bound holds.
Here `Z` is the number of pairs of matched pairs whose transpositions
intersect.  The lower bound uses the event "`Z = 1`, the two pairs cross, and
they share exactly one point", on which the product is a 3-cycle.  The upper
bound uses that `Z <= 1` with no crossing intersecting pair forces an identity
word.

```text
m(m-2)(N-2)/(6N(N-1)) - (m(m-2))^2/(4N^2) <= Q(Omega^c)
       <= m(m-2)(4N-6)/(24N(N-1)) + (m(m-2))^2/(8N^2).
```

The inputs are: `E[#crossing pairs of pairs] = m(m-2)/24` (count:
`C(m,4)(m-5)!!/(m-1)!!`), `P(two uniform transpositions share exactly one
point) = 4(N-2)/(N(N-1))`, and `E[Z(Z-1)] <= (m(m-2)/(2N))^2`.

**Limits (proved, fixed even `m`).**  Split `Omega` into: `A`; `D1`, the
`V = m-1` words whose 3-point component is "doubled", i.e. `xxyy` or `xyyx`
(12 of the 24 connected words); `D2`, the other `V = m-1` words, which have
letters of multiplicity 1; and the rest, which has `U`- and `Q`-mass
`O(N^-2)`.  `U` and `Q` are both uniform on `A` and on `D1`.  To first order:
`U(A) = 1 - 2m(m-2)/(3N)`, `U(D1) = U(D2) = m(m-2)/(3N)`,
`Q(A) = 1 - m(m-2)/(2N)`, `Q(D1) = m(m-2)/(3N)`, `Q(D2) = 0`, and
`Q(Omega^c) = m(m-2)/(6N)`.  Hence

```text
N*TV(U,Q) -> m(m-2)/3,   N*Q(Omega^c) -> m(m-2)/6,   N*(1-Q(A)) -> m(m-2)/2.
```

So the triangle bound is not tight (asymptotic constant `1/3` against
`2/3 + 1/2`).  `Q` is closer to `U` than `D` is.  Exact check (`q_t_enum.py`,
`q_t_enum12.py`): exact `TV(U,Q)` and `Q(Omega^c)` for `2 <= N <= 12`,
`m <= 12`, and polynomial-in-`N` formulas for `m <= 12`.  The values agree with
the limits at `N = 10^9` to 7 digits.  No violation of the two-sided bounds
occurred on `4 <= N < 200`, `m <= 10`.

### 2.4 A4: sharp; the limit (proved)

From the exact expansion, all terms of `R` are nonnegative.  The `(K,W) = (4,3)`
term is `b0(4,3)/(4!3!) * 2^4 (m/2)(m/2-1)/n = 2m(m-2)/(3n)`.  Therefore

```text
TV(U,D) = R/(1+R) >= (2m(m-2)/(3n)) e^{-Phi} >= (m^2/(3N)) e^{-Gamma(c'') c''}   (m >= 4).
```

For `c = 1/4` this gives `c' = e^{-0.2104}/3 >= 0.27`.  Limit: a nontrivial
component has `v_i <= k_i - 1`, with equality only at `(k,v) = (4,3)`.  So
`d = K - W = 1` occurs only for `(K,W) = (4,3)`, and all `d >= 2` terms are
`O(n^-2)` for fixed `m`.  Hence

```text
lim_{N->inf} N * TV(U(N,m), D(N,m)) = 2m(m-2)/3      (m=2: 0; 4: 16/3; 6: 16; 8: 32; 10: 160/3; 12: 80).
```

The exact series at `N = infinity` (`a2_structure.json`) gives
`N*TV = 16/3 - 106/(9N) + 682/(27N^2) + ...` for `m = 4`,
`16 - 110/N + ...` for `m = 6`, and so on for every even `m <= 30`.  The
empirical minimum of `N*TV/m^2` over `4 <= m <= 60`, `N >= 4m^2` is 0.3222,
consistent with `c' = 0.27`.

### 2.5 A5: sampler, cost, conclusion (proved)

**D-SAMP.**
1. Build a uniform perfect matching: pair the smallest unmatched position with
   a uniform choice among the other `r-1` unmatched ones (`r = m, m-2, ..., 2`).
2. Draw distinct points `x_0..x_{m-1}`.  Each trial draws `ceil(log2 N)` bits
   and accepts iff the value `x < N` and `x` is unused.
3. Write `(x_{2j} x_{2j+1})` at both positions of the `j`-th pair.

Each `A`-word arises from exactly `2^(m/2)` point sequences and one matching,
so the output is exactly `D`.  Exact check: enumeration for 8 cases up to
`(8,6)`, plus chi-square tests on 3 seeds (`a5_sampler.json`).

**Cost (fair bits).**  A uniform value below `k` uses `ceil(log2 k)` bits per
trial and succeeds with probability `> 1/2`.  Expected bits:

- `N = 2^lambda`: `sum_{i<m} lambda N/(N-i) + sum_{k=3,5,..,m-1} ceil(log2 k) 2^ceil(log2 k)/k`
  `<= m*lambda/(1-m/N) + m*ceil(log2 m)`.  This is within `O(m log m + m^2 lambda/N)`
  of the entropy `log2|A| = log2((m-1)!!) + log2((N)_m) - m/2`.
- General `N`: `<= 2m*lambda*N/(N-m) + m*ceil(log2 m)`.

Expected time is `O(m(lambda + log m))`.  Empirical means match the exact
expectations for `lambda` in {8,16,32,64}.

**Worst case.**  Unbounded, necessarily.  `|A(N,m)|` is not a power of 2
unless `(N,m) = (2,2)` or `m = 0`: for `m >= 4`, `(m-1)!!` is odd and at least
3; for `m = 2`, `N(N-1)/2` is a power of 2 only for `N = 2`.  A sampler halting
within `B` fair bits outputs only multiples of `2^-B`.

**Truncation.**  Use a global budget of `T = 12m + 16*lambda` trials and output
the identity word `((1 2))^m` on exhaustion.  For `m <= N/2` every trial
succeeds with conditional probability `>= 1/4`, so

```text
P(abort) <= P(Bin(T,1/4) < 3m/2) <= exp(-(3m/8 + lambda)) <= 2^-lambda,
```

with worst-case cost `<= (12m+16*lambda)*lambda` bits.  By coupling,
`TV(D, P_trunc) <= P(abort)`.

**Conclusion (proved).**  Let `m <= lambda^a` with `m` even, and let `lambda`
be large enough that `4m^2 <= N`.  Since `N > 2^(lambda-1)`,

```text
TV(U(N,m), P_trunc) <= 1.04 m^2/N + 2^-lambda <= (2.08 lambda^{2a} + 1) 2^-lambda,
```

which is negligible.  `P_trunc` runs in worst-case `poly(lambda)` time and
outputs an identity word on every execution.  For odd `m`, `U` is undefined
(`Omega = empty`).

### 2.6 A6: boundary cases (proved; values exact)

| case | Omega | A, D | Q | TV values |
|---|---|---|---|---|
| `m = 0` | `{empty}` | `A = {empty}`, A1 formula gives 1 | point mass | all TV = 0 |
| `m = 2` | `{tt}`, size `M` | `A = Omega`, `D = U` | `Q = U` | `TV(U,D) = TV(U,Q) = Q(Omega^c) = 0` for all `N >= 2`; this is why A4 needs `m >= 4` |
| odd `m` | empty (parity) | undefined | undefined (no perfect matching) | `U` undefined |
| `N < m` (even `m`) | nonempty, e.g. `t^m` | `A` empty, `D` undefined; A1 needs `(N)_m = 0` | defined | e.g. `TV(U(3,4),Q(3,4)) = 4/9`, `Q(Omega(3,4)^c) = 2/9` |
| `N = 2` | `{(12)^m}` | only `m = 2` | `Q = U` | 0 |
| `N = 3` | `3^(m-1)` (even `m >= 2`) | only `m = 2` | | `TV(U,Q)`: m=4: 0.4444, 6: 0.6765, 8: 0.7403, 12: 0.7628 |

`|Omega(3,m)| = (3^m + 3^m)/6` by the character formula; it matches the
tables.

## 3. Statement B

**B1 (proved).**  The prefix products `g_0 = e, ..., g_m = e` form a closed
walk.  In the undirected graph `d(e,g_i) <= i` (forward along the walk) and
`d(e,g_i) <= m-i` (backward along the walk).  So
`d(e,g_i) <= min(i,m-i) <= floor(m/2)`.  This holds with no assumption on
`phi`.  With directed distance it fails: `Z_n`, `S = {a}`, word `a^n`.

**B2 (proved).**  Let `m <= 2r+1`, so `floor(m/2) <= r`.  For `w` in `Omega`,
B1 puts the walk in `B_r`.  The hypothesis maps it, edge by edge, to a labelled
walk in `Cay(G')` from `f(e)` back to `f(e)`, so `ev'(w) = e'`.  The reverse
inclusion follows in the same way with `f^{-1}` and B1 in `G'`.

- The root condition `f(e) = e'` is never used, because closedness of the
  image walk suffices.
- For one inclusion, a single map `f: B_r -> G'` that preserves labelled
  edges in one direction is enough; it need not be injective, surjective or
  root-preserving.

**B3 (proved, witnesses).**

- **Optimality.**  Take `Z_{2r+2}` versus `Z_{2r+3}` with `a -> +1` (and
  optionally `b -> -1`).  The `r`-balls are both the path `-r..r` and are
  isomorphic.  The first difference is at `m = 2r+2`: `a^{2r+2}`.  Hence
  neither `2r+1 -> 2r+2` nor a smaller radius works in general.
- **Directed out-balls.**  With out-balls the conclusion holds exactly for
  `m <= r+1`, since prefixes `i <= m-1 <= r` stay in the out-ball.  This is
  tight: `Z_{r+2}` versus `Z_{r+3}`, `S = {a}`, first difference at `m = r+2`.
  So the undirected distance is essential for the `2r+1` range.
- **Non-injective `phi`, non-symmetric `phi(S)`.**  No strengthening is
  needed; B1 and B2 hold verbatim.
- **Possible weakening.**  For non-symmetric libraries, replace `B_r` by the
  return region `{g: d->(e,g) + d->(g,e) <= 2r+1}`, which is the union of
  closed walks through `e` of length `<= 2r+1`.  Shortest directed paths stay
  inside it.  For symmetric `phi(S)` it equals `B_r`.

**E4 (exact check, `b_examples.py`).**  First `m` with
`Omega != Omega'`, against the maximal radius `r` with isomorphic balls:

| pair | r | first differing m |
|---|---|---|
| `Z_6` vs `Z_7`, `a->+1, b->-1` (symmetric) | 2 | 6 |
| `Z_6` vs `Z_7`, `a->+1` (not inverse-closed) | 2 | 6 |
| `Z_6` vs `Z_7`, `a,b->+1, c->-1` (non-injective) | 2 | 6 |
| `Z_7` vs `Z_9`, `a->+1` | 2 | 7 |
| `S_4` (Coxeter `A_3`) vs `B_3` (order 48), Coxeter generators | 2 | 6, from `(s2 s3)^3` |

All pairs are consistent with B2 (first difference `> 2r+1`).

**B4 (proved).**  `ev_H(w) = pi(ev_G(w))` gives the inclusion.

- **Exact condition.**  Equality for all lengths `j <= m` holds iff
  `ker(pi) cap {ev_G(w): |w| <= m} = {e}`, since `w` lies in
  `Omega_H \ Omega_G` iff `ev_G(w)` is in `ker(pi) \ {e}`.
- **Distance condition.**  `ker(pi) cap B_m = {e}` is sufficient because
  `ev_G(w)` is in `B_{|w|}`.  It is necessary when `phi(S)` is closed under
  inverses, because then every element of `B_m` is a positive product of
  length `<= m`.
- **Not necessary in general.**  Witness: `Z_5 x Z_5 -> Z_5`, `(i,j) -> i+j`,
  `S = {a->(1,0), b->(0,1)}`.  The shortest kernel element `(1,-1)` has
  undirected length 2, yet the sets agree for `m <= 4` and first differ at
  `m = 5`.  With inverses adjoined they differ already at `m = 2`.

**B5 (true after repair; proved).**  Precise statement:

1. `U_S(m;id)` depends on `(G,phi)` only through `Omega_S(m;id)`.  By
   B1 and B2 this set depends only on the isomorphism type of the labelled ball
   `B_floor(m/2)`, and that radius is optimal (B3).
2. Order, spectral gap and diameter are in general not functions of that ball.
   For `Z_n` with `a->+1`, `b->-1`, all `n >= m+1` give the same
   `U_S(j;id)` for every `j <= m`.  Directly: a `+-1` word of length
   `j <= m < n` has product `0 mod n` iff its net displacement is 0.  For
   `n >= 2 floor(m/2) + 2` this also follows from B2.  Meanwhile `|G| = n`,
   the diameter `floor(n/2)` and the gap `1 - cos(2 pi/n)` are unbounded.  `S_4` versus `B_3` is a
   non-abelian instance.
3. Caveat that makes the informal reading false: if
   `diam Cay(G,S,phi) <= floor(m/2)`, the ball is the whole Cayley graph and
   every global parameter is determined by `U_S(m;id)`.  Once `m` exceeds the
   mixing time of an aperiodic walk, `|Omega_S(m;id)| ~ |S|^m/|G|` reveals
   `|G|` directly.  At `m = poly(lambda)` this is the generic situation for
   groups of diameter `O(lambda)` (expander-type Cayley graphs of order
   `2^{O(lambda)}`).  For `S_N` with `N = 2^lambda` (diameter `N-1`) the ball is
   a local object.

"Except through the relations of length at most `m`" is literally true but
tautological: `U_S(m;id)` is a function of the length-`m` relations alone.

## 4. Statement C

Throughout, `U` requires `Omega != empty` and `delta = U(Omega \ T)`.

**C1 (proved).**  Let `E = Omega cap T^c`.  Then `U(E) = delta` and
`P(E) >= U(E) - TV(P,U) >= delta - eps`.

**C2 (proved).**  `P(Omega) = 1`, so
`P(Omega \ T) = 1 - P(T) >= 1 - U(T) - eps = delta - eps`.  The inequality uses
only the advantage of the test `1_T`; efficiency of `T` matters only to make
`eps` a computational quantity.

The "consequently" clause: an efficient exact-identity sampler is an
efficient algorithm, so `P(Omega \ T) <= eta`.  Hence the efficient test `1_T`
has advantage `U(T^c) - P(T^c) >= delta - eta`.  Hidden hypotheses:
1. The sampler must belong to the algorithm class of the hardness assumption
   (same inputs, no trapdoor, same uniformity).
2. For a fixed public library the assumption is false against non-uniform
   algorithms whenever `delta > 0`, because one can hard-wire a word of
   `Omega \ T`.  So the assumption must be stated for uniform algorithms, or
   for randomly generated libraries.  This is the keyless-hash issue.
3. If the sampler is exact only with probability `1 - gamma`, subtract
   `gamma`.

**C3 (efficiency is needed; counterexample models).**
- **Model 1 (conditional on a PRG `G: {0,1}^lambda -> {0,1}^{2lambda}`).**
  Library `S = {0,1}`, `phi = e`, so `Omega = S^m` and `U` is uniform, with
  `m = 2lambda`.  Let `T = range(G)`, so `delta >= 1 - 2^-lambda`.  The sampler
  outputs `G(seed)`: always an identity word, always in `T`, and
  indistinguishable from `U`.  So `P(Omega \ T) = 0 < delta - eps ~ 1`, and
  `T` cannot be efficiently recognizable.
- **Model 2 (transposition library, conditional on a PRG with polynomial
  stretch).**  Run the truncated D-SAMP on pseudorandom bits and declare
  `T` to be its range (`|T| <= 2^lambda`).  The output is always identity and
  always in `T`, it is computationally close to `D` and so to `U`, and
  `delta >= 1 - 2^lambda/|A(N,m)| -> 1` for `m >= 2`, `N = 2^lambda`.
- **Unconditional (non-uniform, fixed-size distinguishers).**  Draw `K` words
  i.i.d. from `U` with `K = O(s log s/eps^2)`.  By Hoeffding and a union bound
  over the `2^{O(s log s)}` circuits of size `s`, some multiset fools all of
  them to within `eps`.  The sampler is uniform on that multiset (exact for
  `K` a power of 2), and `T` is the multiset.
- **Weakest surviving form (proved).**  Let `T'` be efficiently decidable with
  `T' >= T cap Omega` on `Omega`, or let `D'` be any efficient test that never
  accepts a `T`-word.  Then
  `P(Omega \ T) >= P(Omega \ T') >= U(Omega \ T') - eps_{T'}`.  C2 survives with
  `delta` replaced by `delta_eff = sup_{T'} U(Omega \ T')`.  For a randomized
  test with soundness error `gamma`, subtract `gamma`.  For the intended
  relation-based `T`, the test is efficient: free reduction runs in linear time,
  and `T` of C5(ii) is decidable in `O(m^3)` (section 4.5).

**C4 (true after repair; proved).**  Take a family indexed by `lambda` with
`T_lambda` decidable in `poly(lambda)` time.  The contract: uniform
`poly(lambda)` sampler on input `(1^lambda, public library)`, exact identity
output, advantage `<= eps` against efficient tests.  Let `U_T = U(.|T)`.
- (a) `TV(U, U_T) = delta` and `TV(U^q, U_T^q) = 1 - (1-delta)^q <= q*delta`,
  since `TV(P, P(.|E)) = 1 - P(E)`.  So `TV(P_samp, U_T) <= eps'` implies
  `TV(P_samp^q, U^q) <= q(eps' + delta)`.
- (b) Every contract sampler satisfies `P(Omega \ T) >= delta - eps`.  Then
  `q` independent runs find a word of `Omega \ T` with probability
  `>= 1 - (1 - delta + eps)^q`.  If the contract is stated for `q` samples with
  advantage `eps_q`, the test "some sample is outside `T`" gives
  `>= 1 - (1-delta)^q - eps_q`.
- (c) The dichotomy is exhaustive, but its second branch is infinitely-often.
  Either `delta` is negligible, or there is a polynomial `p` with
  `delta >= 1/p` infinitely often.  In the second case a contract sampler with
  negligible `eps` and `q = 2p*lambda` runs is a finder with success
  `>= 1 - e^-lambda` on those `lambda`.  Under an "eventually negligible
  `eta`" hardness assumption, no contract sampler exists unless `delta` is
  negligible.

"For each library and length" must be read as "for each family": negligibility
is asymptotic.

**C5(ii) (proved + exact checks).**
- **Upper bound.**  `A` is contained in `T` (sort, then cancel), so
  `delta <= U(Omega \ A) = TV(U,D) <= 1.04 m^2/N` for `N >= 4m^2`.
- **Lower bound.**  `D2` words have a letter of odd multiplicity and so are not
  in `T`, which gives
  `delta >= U(D2) >= (m(m-2)/(3n)) e^{-Phi} >= 0.27 m(m-2)/N`
  (`m >= 4`, `N >= 4m^2`).
- **Limit.**  `D1` words are in `T`, so `N*delta -> m(m-2)/3`, exactly half of
  `lim N*TV(U,D)`.
- **Exact value at `m = 4`.**  `delta(N,4) = 12C(N,3)/|Omega(N,4)|`.

`T` is decidable in `O(m^3)` time.  Work on traces (words modulo swaps of
adjacent disjoint letters).  Call a pair `i < j` cancellable if
`w_i = w_j` and every letter strictly between is disjoint from `w_i`.  Two
occurrences can be made adjacent iff they form such a pair.  Cancellation is
terminating and locally confluent: disjoint pairs commute, and chained pairs
`(i,j)`, `(j,l)` give trace-equivalent results.  By Newman's lemma the normal
form is unique, so greedy cancellation decides `T`.  Equivalent criterion,
used in the code: `w` is in `T` iff some matching of equal letters has every
crossing pair carrying disjoint transpositions.  Exhaustive rewriting
confirms it on 11 `(N,m)` cases.

Comparison with A: `delta = Theta(m^2/N)` is negligible at `m = poly(lambda)`,
`N >= 2^(lambda-1)`.  The first branch of C4 applies, the finder assumption is
vacuous for this `T`, and D-SAMP is itself a `T`-supported sampler within
`1.04 m^2/N` of `U`.  E5 table: section 5.

**C5(iii) (proved).**  Use the library `{a, a^-1, b, b^-1}` into `G`, with `T`
the freely trivial words (free reduction is a linear-time test).
- **Relations versus collisions.**  `w` lies in `Omega \ T` iff its free
  reduction is a nonempty relation.  Splitting the reduced relation as
  `u v^-1` with `|u| = ceil(len/2)` gives freely reduced `u != v` with
  `H(u) = H(v)` and `|u| + |v| <= m`.  Conversely, a nontrivial collision gives
  the relation `u v^-1`.  It can be padded with `x x^-1` pairs to a word of
  `Omega \ T` of length exactly `m` whenever `|u| + |v| <= m` and the parity
  matches that of `m`.
- **What C2 says.**  Every efficient exact-identity sampler that is
  `eps`-indistinguishable from `U` (even only against free reduction) finds a
  nontrivial collision of total length `<= m` with probability
  `>= delta - eps`.  Equivalently, collision resistance at success `eta`
  (uniform adversaries, keyless) forces advantage `>= delta - eta`.
- **What it does not say.**  It does not show that the hash is collision
  resistant.  It is vacuous below the girth (`delta = 0`).  It does not reach
  the positive two-letter (Tillich–Zemor style) hash at bounded length:
  replacing `x^-1` by `x^{ord(x)-1}` inflates the length by up to `ord(x)`,
  about `p`.
- **Illustration (`c5iii_cayley.json`, `SL_2(F_p)`,
  `a = [[1,2],[0,1]]`, `b = [[1,0],[2,1]]`).**  The first `m` with
  `delta > 0` is 5, 6, 9, 10 for `p = 5, 7, 11, 13`, from the relations
  `a^5`, `(ba)^3`, `aabaabaab`, `AAbaBBBabA` with collision pairs as listed.
  At `m = 24`, `delta = 0.90, 0.75, 0.38, 0.35`, tending to 1 for
  `m >> log p`.

## 5. Exact checks (E1–E5)

All of the following are exact integer or rational computations.  Floats are
shown for display only, and the exact rationals are in the JSON files.

**E1** `|Omega(N,m)|`.  Four methods were used: the character formula, the
conjugacy-class walk, a meet-in-the-middle group DP (`N <= 8`), and brute force
(tiny cases).  They all agree for `2 <= N <= 14`, even `m <= 14`.  The
regressions 27, 120, 3936 are reproduced.

| N | m=2 | m=4 | m=6 | m=8 | m=10 | m=12 |
|---|---|---|---|---|---|---|
| 3 | 3 | 27 | 243 | 2187 | 19683 | 177147 |
| 4 | 6 | 120 | 3936 | 140160 | 5039616 | 181401600 |
| 6 | 15 | 765 | 72315 | 10198665 | 1846162215 | 380074772565 |
| 8 | 28 | 2632 | 460768 | 124892992 | 47131849408 | 22836611906752 |
| 12 | 66 | 14256 | 5621616 | 3407317056 | 2913561009216 | 3326932836190656 |

(The full grid is in `e1_counts.json`.)

**E2** `TV(U,D)` for `N >= m` (exact in `a2_structure.json`): for example
`N=12`: m=4: 0.375, m=6: 0.7781, m=8: 0.9616, m=10: 0.9976, m=12: 0.99998.
`N*TV` against `N`:

| m | limit | N=64 | N=1024 | N=65536 | N=10^9 |
|---|---|---|---|---|---|
| 4 | 16/3 | 5.1553 | 5.3219 | 5.3332 | 5.3333 |
| 6 | 16 | 14.3849 | 15.8930 | 15.9983 | 16.0000 |
| 8 | 32 | 25.7463 | 31.5596 | 31.9931 | 32.0000 |
| 12 | 80 | 46.8243 | 77.1815 | 79.9550 | 80.0000 |
| 20 | 240 | 62.9799 | 215.0309 | 239.5822 | 240.0000 |
| 30 | 560 | 63.9979 | 434.2736 | 557.6915 | 559.9998 |

**E3** (exact, all `N >= 2` via `V`-coefficient polynomials, `m <= 12`):

| N | TV(U,Q) m=4 | m=6 | m=8 | Q(Omega^c) m=4 | m=6 | m=8 |
|---|---|---|---|---|---|---|
| 3 | 0.4444 | 0.6765 | 0.7403 | 0.2222 | 0.4000 | 0.5143 |
| 6 | 0.3137 | 0.6588 | 0.8665 | 0.1778 | 0.4124 | 0.6182 |
| 12 | 0.1852 | 0.4581 | 0.7046 | 0.1010 | 0.2672 | 0.4535 |

At `N = 10^9`: `N*TV(U,Q)` = 2.6667, 8.0000, 16.000, 26.667, 40.000, and
`N*Q(Omega^c)` = 1.3333, 4.0000, 8.0000, 13.333, 20.000, for `m = 4..12`.

**E5** transposition `delta` (exact, full grid `N <= 12`, `m <= 12`, in
`q_t_enum*.json`): for example `N = 12`: 0.1852, 0.4583, 0.7051, 0.8677, 0.9505
for `m = 4..12`; `N*delta -> m(m-2)/3`.  Abelian instance, `[7,4]` Hamming
parity check (`n = 3`, `k = 7`): `delta(4) = 24/43`, `delta(6) = 1560/2101`,
`delta(8) = 83664/102943`; for odd `m`, `T = empty` and `delta = 1`.  Extended
`[8,4]`: `delta(4) = 21/32`, `delta(6) = 105/128`.  Fourier and brute force
agree.  Every non-`T` identity word has a nonzero light codeword as its parity
vector.

## 6. Ambiguities and hidden hypotheses found

1. A2: the range `m^2 <= cN` must force `N >= m`, otherwise `D` is undefined.
   This needs `c <= 2`.
2. A1, A6: for `N < m` the formula needs the convention `(N)_m = 0`; for
   `m = 0` it needs `(-1)!! = 1`.
3. A3: `Q` is defined for every `N >= 2`, even `N < m`, but not for odd `m`.
4. A4: "fixed `m`" includes `m = 2`, where the limit is 0.  The lower bound
   genuinely needs `m >= 4`.
5. A5: "samplable in time poly" must mean worst-case time.  No exact
   fair-coin sampler for `D` has bounded worst case (except `(N,m) = (2,2)`),
   so a truncation with an identity fallback is required.  `m` must be even.
   `lambda = ceil(log2 N)` gives only `N > 2^(lambda-1)`.
6. B2: the root condition is superfluous.  "Hence `U = U'`" needs
   `Omega != empty`.
7. B: with a directed-distance ball, B1 fails and B2 holds only for
   `m <= r+1`.
8. B4: the natural distance condition is not necessary when `phi(S)` is not
   closed under inverses.
9. B5: as written it is either tautological (`U` depends only on the
   length-`m` relations) or false if read as "global parameters are irrelevant
   at `m = poly(lambda)`".  The global parameters are fully visible when
   `diam <= m/2`.  The meaning of `lambda` for a general group family is not
   specified.
10. C2: the hardness assumption for a fixed public library is meaningful only
    for uniform algorithms.  The sampler must lie in the same class.  The
    inequality does not use efficiency of `T`.
11. C3: the question is about arbitrary declared `T`.  For the intended
    relation-based sets `T` is efficiently decidable.
12. C4: "for each library and length" conflicts with negligibility.  The finder
    is infinitely-often unless `delta` is noticeable.  Efficiency of `T`
    (C3) is required.  "Fixed-library contract" is undefined; my reading is
    given in section 4.
13. C5(ii): "reducible by `tt = empty` and commutation" could mean one-way
    rewriting or the generated congruence.  I used one-way rewriting.  The two
    coincide by the right-angled Coxeter-group word-problem theory (Tits);
    that literature fact is not used in any of my results.
14. C5(iii): it is unclear whether the hash alphabet includes inverses.
    Collisions must be taken modulo free reduction, and the positive hash is
    not covered.
15. Conventions: Statement A is parameterised by `N`.  `m = poly(lambda)` means
    `m = polylog(N)`, and all efficiency claims are in `lambda`, not `N`.
16. C: `delta` and `U` are undefined when `Omega_S(m;id)` is empty (odd `m`
    in Statement A).

## 7. Files

- Scripts: `common.py`, `e1_counts.py`, `a2_structure.py`,
  `a2_tail_check.py`, `gamma_series.py`, `verify_classdp.py`, `q_t_enum.py`,
  `q_t_enum12.py` (multiprocessing, about 40 s), `a5_sampler.py`,
  `b_examples.py`, `abelian_instance.py`, `c5iii_cayley.py`, `make_tables.py`.
- JSON outputs: `<script>.json` for every script except `common.py` (a
  library) and `make_tables.py` (prints tables).

Every script is run as `python3 -B <script>` from this directory.  Seeds are
fixed in `a5_sampler.py` (several seeds).  No other randomness is used.
