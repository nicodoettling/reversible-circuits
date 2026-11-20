# Statement B (locality): exact statements and proofs

Role `u1-author-bc`, 2026-11-20.  Author proofs by one Fable 5.2 worker; no
cross-model review yet, so every `proved` below means "proved by the author".
Exact checks are in `check_b.py` / `check_b.json`; a finite check supports a
statement and never proves a universal one.

Status summary.  B1, B2 and the inclusion in B4 are **true as stated**.  The
answers to B3 are: the radius is optimal; the hypothesis of B2 is exactly
"the signed identity words of length at most `2r+1` coincide"; it is
necessary as well as sufficient when `phi(S)` is closed under inverses, and
not necessary otherwise; directed distance cannot replace undirected
distance; non-injective `phi` changes nothing.  B4 has a necessary and
sufficient kernel condition.  B5 is given a precise meaning and proved.  B6
is formulated and proved.

## 0. Conventions

`(S,G,phi)` is a library as in `u1/statements.md`: `S` a finite set, `G` a
group with identity `e`, `phi: S -> G` any map.  Nothing is assumed about
injectivity of `phi`, about `phi(S)` being closed under inverses, or about
`phi(S)` generating `G`.  `G` may be infinite.  The project convention
"products act rightmost first" plays no role in this file: only the abstract
group product is used, and `ev(w) = phi(w_1) phi(w_2) ... phi(w_m)`.

- `I_m = Omega_S(m;id) = { w in S^m : ev(w) = e }`.  `I_0` is the set
  containing the empty word.
- **Signed words.**  `S^± = S x {+1,-1}`; write `s` for `(s,+1)` and `s^-1`
  for `(s,-1)`.  A signed word is a finite sequence over `S^±`.
  `ev^±(s^-1) = phi(s)^-1`, extended multiplicatively.  A word over `S` is a
  signed word with all signs `+1` (a *positive* word).  The *formal inverse*
  `x^-` of `x = x_1 ... x_k` is `x_k^-1 ... x_1^-1` (reverse the order, flip
  each sign); `ev^±(x^-) = ev^±(x)^-1`.  `I^±_k` is the set of signed words of
  length `k` with `ev^± = e`.
- **Graph.**  `Cay(G,S,phi)` has an edge `(g,s)` from `g` to `g phi(s)` for
  all `g in G`, `s in S`.  `d` is the distance in the underlying undirected
  graph (`+infinity` between different components).  Left multiplication by
  a fixed element is a label-preserving automorphism, so
  `d(g,h) = d(e, g^-1 h)`.
- **Lengths.**  `l(g) = d(e,g)`.  Since an undirected path from `e` to `g` of
  length `k` is the same thing as a signed word `x` of length `k` with
  `ev^±(x) = g`,

  ```text
  l(g) = min { |x| : x signed, ev^±(x) = g },   l(g^-1) = l(g),   l(gh) <= l(g) + l(h).
  ```

  `l^+(g) = min { k : g in ev(S^k) }` (`+infinity` if there is none) is the
  directed distance from `e` to `g`.  `l <= l^+`, with equality for all `g`
  when `phi(S)` is closed under inverses.
- **Balls.**  `B_r = { g : l(g) <= r }` with the induced labeled edges
  `{ (g,s) : g in B_r, g phi(s) in B_r }`, rooted at `e`.
  `B^+_r = { g : l^+(g) <= r }` (out-ball), `B^-_r = { g^-1 : g in B^+_r }`
  (in-ball: the elements from which `e` is reached by a directed path of
  length at most `r`), `D_r = B^+_r ∪ B^-_r ⊆ B_r`.
- `phi(S)` is *inverse-closed* if for every `s in S` there is `s* in S` with
  `phi(s*) = phi(s)^-1`.
- A second library on the same symbols is `(S,G',phi')`; its objects carry a
  prime.

## 1. B1

**Proposition B1 (proved; true as stated, with a sharper form).**  Let
`w in I_m` and `p_i = ev(w_1,...,w_i)` for `0 <= i <= m`.  Then

1. `l^+(p_i) <= i` and `l^+(p_i^-1) <= m - i`;
2. `l(p_i) <= min(i, m-i) <= floor(m/2)`, so `p_i in B_floor(m/2)`;
3. with `r = floor(m/2)`: `p_i in B^+_r` if `i <= r` and `p_i in B^-_r` if
   `i > r`.  In particular `p_i in D_r`.

The bound `floor(m/2)` cannot be lowered in general.

*Proof.*  (1) `p_i` is a product of `i` elements of `phi(S)`.  Since
`e = p_m = p_i ev(w_{i+1},...,w_m)`, the inverse
`p_i^-1 = ev(w_{i+1},...,w_m)` is a product of `m-i` elements of `phi(S)`.
(2) `l(p_i) <= l^+(p_i) <= i` and `l(p_i) = l(p_i^-1) <= l^+(p_i^-1) <= m-i`.
The integers `i` and `m-i` sum to `m`, so the smaller is at most
`floor(m/2)`.  (3) If `i <= r`, use `l^+(p_i) <= i`.  If `i >= r+1`, then
`m - i <= m - r - 1 <= r` because `m <= 2r+1`; use `l^+(p_i^-1) <= m-i`.

Sharpness: in `Z` with `S = {a,A}`, `phi(a) = 1`, `phi(A) = -1`, the word
`a^k A^k` has length `m = 2k` and prefix `p_k = k` with `l(k) = k`.  In
`Z/m` with `m` odd and the same symbols, `a^m` is an identity word and
`p_{(m-1)/2} = (m-1)/2` has `l = (m-1)/2 = floor(m/2)`.  ∎

## 2. B2 and the exact form of its hypothesis

**Lemma 2.1 (closed signed walks stay in the ball).**  Let `x` be a signed
word of length `k` with `ev^±(x) = e`, and `q_i = ev^±(x_1 ... x_i)`.  Then
`l(q_i) <= min(i, k-i)`.  If `k <= 2r+1`, all `q_i` lie in `B_r`.  If
`k <= 2r`, then moreover `min(l(q_{i-1}), l(q_i)) <= r-1` for every
`1 <= i <= k`.

*Proof.*  `q_i` is the value of a signed word of length `i`, and
`q_i^-1 = ev^±(x_{i+1} ... x_k)` is the value of one of length `k-i`; use
`l(g) = l(g^-1)`.  For the last claim: if `i <= r` then
`l(q_{i-1}) <= i-1 <= r-1`; if `i >= r+1` then `l(q_i) <= k-i <= r-1`.  ∎

**Lemma 2.2 (transport).**  Let `V ⊆ G` contain `e`, and let `f: V -> G'`
satisfy `f(e) = e'` and

```text
(H)   for all g, h in V and s in S:   g phi(s) = h   implies   f(g) phi'(s) = f(h).
```

Let `x` be a signed word of length `k` whose prefix values `q_0,...,q_k` all
lie in `V`.  Then `f(q_i) = ev'^±(x_1 ... x_i)` for all `i`.

*Proof.*  Induction on `i`; `i = 0` is `f(e) = e'`.  If `x_i = s`, then
`q_{i-1} phi(s) = q_i` with both in `V`, so
`f(q_i) = f(q_{i-1}) phi'(s)`.  If `x_i = s^-1`, then
`q_i phi(s) = q_{i-1}`, so `f(q_i) phi'(s) = f(q_{i-1})`, that is
`f(q_i) = f(q_{i-1}) phi'(s)^-1`.  ∎

**Corollary 2.3.**  Let `f: B_r -> G'` satisfy `f(e) = e'` and (H) on
`V = B_r`.  Then

1. `f(ev^±(u)) = ev'^±(u)` for every signed word `u` with `|u| <= r`.
   Hence `f(B_r) = B'_r`, and `f` is the only map `B_r -> G'` with
   `f(e) = e'` and (H).
2. For every signed word `x` with `|x| <= 2r+1`: `ev^±(x) = e` implies
   `ev'^±(x) = e'`.  In particular `I_m ⊆ I'_m` for all `m <= 2r+1`.

*Proof.*  (1) The prefix values of `u` have `l <= |u| <= r`; apply Lemma 2.2.
Every element of `B_r`, respectively `B'_r`, is `ev^±(u)`, respectively
`ev'^±(u)`, for some `|u| <= r`.  (2) By Lemma 2.1 the prefix values lie in
`B_r`; by Lemma 2.2, `ev'^±(x) = f(q_k) = f(e) = e'`.  ∎

**Theorem B2 (proved; true as stated).**  Suppose there is a bijection
`f: B_r -> B'_r` with `f(e) = e'` such that for all `g,h in B_r` and
`s in S`: `g phi(s) = h` if and only if `f(g) phi'(s) = f(h)`.  Then
`I_m = I'_m` as subsets of `S^m` for every `m <= 2r+1`.  Consequently
`U_S(m;id)` and `U'_S(m;id)` are defined for the same `m <= 2r+1` and are
equal there.

*Proof.*  `f` satisfies (H), so `I_m ⊆ I'_m` by Corollary 2.3(2).  The
inverse bijection `f^-1: B'_r -> B_r ⊆ G` satisfies `f^-1(e') = e` and (H)
with the roles of the libraries exchanged: if `g' phi'(s) = h'` with
`g',h' in B'_r`, apply the "if" direction to `g = f^-1(g')`,
`h = f^-1(h')`.  So `I'_m ⊆ I_m`.  ∎

**Theorem B2' (proved; exact form of the hypothesis).**  For `r >= 0` the
following are equivalent.

- (i) There is a bijection `f: B_r -> B'_r` as in Theorem B2.
- (i') There is a map `f: B_r -> G'` with `f(e) = e'` such that for all
  `g,h in B_r`, `s in S`: `g phi(s) = h` iff `f(g) phi'(s) = f(h)`.
  (Neither injectivity nor the image is assumed.)
- (ii) `I^±_k = I'^±_k` for every `k <= 2r+1`.

When they hold, `f` is unique and is given by `f(ev^±(u)) = ev'^±(u)` for
signed words `u` with `|u| <= r`.

*Proof.*  (i) ⟹ (i') is trivial.

(i') ⟹ (i).  By Corollary 2.3(1), `f(B_r) = B'_r`.  Injectivity: let
`g != g'` in `B_r` with `f(g) = f(g')`.  At least one of them is not `e`;
by symmetry say `g != e` (if `g = e`, exchange the names).  Then `r >= 1`
and, taking the last step of a shortest signed word for `g`, there are
`q in B_r` and `s in S` with either `q phi(s) = g` or `g phi(s) = q`.  In
the first case `f(q) phi'(s) = f(g) = f(g')`, and the "if" direction applied
to the pair `(q, g')` gives `q phi(s) = g'`, so `g' = g`.  In the second
case `f(g') phi'(s) = f(g) phi'(s) = f(q)`, and the "if" direction applied
to `(g', q)` gives `g' phi(s) = q = g phi(s)`, so `g' = g`.  Both contradict
`g != g'`.

(i) ⟹ (ii).  Corollary 2.3(2) applied to `f`, and to `f^-1` as in the proof
of Theorem B2, gives both inclusions.

(ii) ⟹ (i).  For signed words `u, v` with `|u|, |v| <= r`,

```text
ev^±(u) = ev^±(v)  <=>  ev^±(u v^-) = e  <=>  ev'^±(u v^-) = e'  <=>  ev'^±(u) = ev'^±(v),
```

where the middle step is (ii) at length `|u| + |v| <= 2r`.  Hence
`f(ev^±(u)) := ev'^±(u)` is a well-defined injective map `B_r -> B'_r`; it
is onto `B'_r` and maps `e` (empty word) to `e'`.  For `g = ev^±(u)`,
`h = ev^±(v)` in `B_r` and `s in S`,

```text
g phi(s) = h  <=>  ev^±(u s v^-) = e  <=>  ev'^±(u s v^-) = e'  <=>  f(g) phi'(s) = f(h),
```

using (ii) at length `|u| + 1 + |v| <= 2r+1`.

Uniqueness is Corollary 2.3(1).  ∎

Remarks.

- The word "bijection" in B2 is redundant: (i') suffices.
- A map satisfying only the forward implication (H) gives the one-sided
  conclusion `I_m ⊆ I'_m`, `m <= 2r+1` (Corollary 2.3).  This is the form
  used for quotients in Section 4.

**Proposition B2'' (proved; even lengths need less).**  Let `r >= 1` and let
`P_r` be the rooted labeled graph with vertex set `B_r` and edge set
`{ (g,s) : g, g phi(s) in B_r, min(l(g), l(g phi(s))) <= r-1 }` (the union of
all undirected paths of length at most `r` from `e`).  The following are
equivalent: (a) there is a bijection `f: B_r -> B'_r` with `f(e) = e'` which
maps the edge set of `P_r` onto that of `P'_r`, that is, `(g,s)` is an edge
of `P_r` with head `h` iff `(f(g),s)` is an edge of `P'_r` with head `f(h)`;
(b) `I^±_k = I'^±_k` for every `k <= 2r`.  When they hold, `I_m = I'_m` for
all `m <= 2r`.

*Proof.*  (a) ⟹ (b).  Let `x in I^±_k`, `k <= 2r`.  By Lemma 2.1 every
step of the walk of `x` joins two vertices of `B_r` one of which has
`l <= r-1`, so it is an edge of `P_r` traversed forwards or backwards.  The
induction of Lemma 2.2 uses only the edges traversed, so
`ev'^±(x) = f(e) = e'`.  The same applies to `f^-1`.

(b) ⟹ (a).  Define `f(ev^±(u)) = ev'^±(u)` for `|u| <= r` exactly as in
Theorem B2'; well-definedness and injectivity use (b) at lengths `<= 2r`.
Applying the definition to shortest words shows `l'(f(g)) <= l(g)`, and by
symmetry `l'(f(g)) = l(g)`.  If `(g,s)` is an edge of `P_r` with head `h`,
write `g = ev^±(u)`, `h = ev^±(v)` with `|u| = l(g)`, `|v| = l(h)`; then
`|u s v^-| <= 2r` and `ev^±(u s v^-) = e`, so by (b)
`f(g) phi'(s) = f(h)`, and `min(l'(f(g)), l'(f(h))) <= r-1`.  The converse is
symmetric.  The final sentence follows from (b) because positive words are
signed words.  ∎

Theorem B2' and Proposition B2'' together say: **the signed identity words
of length at most `L` determine, and are determined by, the induced ball
`B_r` when `L = 2r+1` and the path ball `P_r` when `L = 2r`.**

## 3. B3: optimality, and which hypotheses can be changed

Throughout, `S = {a,A}` with `phi(a) = 1`, `phi(A) = -1` in `Z` or `Z/n` is
called the *cycle library* `C_n` (`C_0` for `Z`).  A signed word of length
`k` evaluates in `Z` to an integer `t` with `|t| <= k`, and in `Z/n` to
`t mod n`.  Hence

```text
(3.0)   C_n and C_n' (n, n' in {0} ∪ {2,3,...}, where 0 stands for Z) have the same signed
        identity words of length k whenever k < min{ n'' in {n,n'} : n'' != 0 }.
```

**B3(a) The radius is optimal (proved).**  For every `r >= 0`, `C_0` and
`C_{2r+2}` satisfy the hypothesis of B2 at radius `r` (by (3.0) with
`k <= 2r+1` and Theorem B2'), but `a^(2r+2)` lies in `I'_{2r+2}` and not in
`I_{2r+2}`.  A pair of finite groups: `C_{2r+2}` and `C_{4r+4}`.  So
"`m <= 2r+1`" cannot be replaced by "`m <= 2r+2`".

**B3(b) The induced edges on the sphere are needed exactly at `m = 2r+1`
(proved).**  For `r >= 1`, `C_0` and `C_{2r+1}` have the same signed identity
words up to length `2r` by (3.0), so their path balls `P_r` are isomorphic
(Proposition B2''), while `a^(2r+1)` separates `I_{2r+1}` from `I'_{2r+1}`.
With the path-ball hypothesis the conclusion of B2 holds for `m <= 2r` and
fails at `m = 2r+1`.

**B3(c) Converse when `phi(S)` is inverse-closed (proved).**

*Proposition.*  Assume `phi(S)` is inverse-closed.  Let `r >= 1` and
`I_m = I'_m` for all `m <= 2r+1`.  Then the hypothesis of B2 holds at radius
`r`.  For `r = 0` the same conclusion holds for arbitrary libraries.

*Proof.*  `r = 0`: `B_0 = {e}`, and the hypothesis of B2 says that
`phi(s) = e` iff `phi'(s) = e'`, which is `I_1 = I'_1`.

`r >= 1`: for each `s` fix `s*` with `phi(s*) = phi(s)^-1`.  Then
`s s* in I_2 = I'_2`, so `phi'(s*) = phi'(s)^-1`.  For a signed word `x` let
`x^+` be the positive word obtained by replacing each letter `s^-1` by `s*`.
Then `|x^+| = |x|`, `ev^±(x) = ev(x^+)` and `ev'^±(x) = ev'(x^+)`.  So for
`|x| <= 2r+1`: `x in I^±` iff `x^+ in I` iff `x^+ in I'` iff `x in I'^±`.
Theorem B2', (ii) ⟹ (i), finishes the proof.  ∎

So for inverse-closed libraries B2 is an equivalence:

```text
B_r ≅ B'_r (rooted, labeled, induced)   <=>   I_m = I'_m for all m <= 2r+1        (r >= 1).
```

*Corollary.*  If `phi(S)` is inverse-closed, `r_max` is the largest `r` with
`B_r ≅ B'_r` and `m*` is the first `m` with `I_m != I'_m`, then
`2 r_max + 2 <= m* <= 2 r_max + 3`.  Both values occur: `(C_0, C_{2r+2})`
has `r_max = r`, `m* = 2r+2`; `(C_0, C_{2r+1})` has `r_max = r-1`,
`m* = 2r+1`.

For arbitrary libraries the same window holds for the first length at which
the *signed* identity words differ (Theorem B2').

**B3(d) `phi(S)` not inverse-closed (proved).**

(d1) B2 remains true as stated: no proof above uses inverse-closure.

(d2) The hypothesis of B2 is then not necessary.  *Witness.*  `S = {a,b}`,
`G = (Z/n)^2` with `phi(a) = (1,0)`, `phi(b) = (0,1)`, and `G' = Z/n` with
`phi'(a) = phi'(b) = 1`, `n >= 2`.  A word with `i` letters `a` and `j`
letters `b` is an identity word of `G` iff `n | i` and `n | j`, and of `G'`
iff `n | i+j`.  For `1 <= m <= n-1` both sets are empty, so `I_m = I'_m` for
all `m <= n-1`; at `m = n`, `|I_n| = 2` and `|I'_n| = 2^n`.  But `B_1` has
`|{e} ∪ {±phi(a), ±phi(b)}|` elements, which is 5 for `n >= 3` and 3 for
`n = 2`, while `B'_1` has 3, respectively 2, so the balls of radius 1 are
not isomorphic.  The identity words agree up to length `n-1` although
`r_max = 0`.

(d3) *Exact criterion.*  Let `Loop_L` be the rooted labeled graph whose
vertices are the prefix values of the words in `I_0 ∪ ... ∪ I_L` and whose
edges are the edges traversed by these words.

*Proposition.*  `I_m = I'_m` for all `m <= L` if and only if there is a
bijection `f` between the vertex sets of `Loop_L` and `Loop'_L` with
`f(e) = e'` under which `(g,s)` is an edge of `Loop_L` with head `h` iff
`(f(g),s)` is an edge of `Loop'_L` with head `f(h)`.

*Proof.*  "If": a word in `I_m`, `m <= L`, is a closed walk at `e` in
`Loop_L`; its image is a closed walk at `e'` with the same labels in
`Cay(G',S,phi')`.  Symmetrically for `f^-1`.

"Only if": set `f(ev(u)) = ev'(u)` whenever `u` is a prefix of a word in
`I_m`, `m <= L`.  Well-defined: let `u_1 v_1 in I_{k_1}`,
`u_2 v_2 in I_{k_2}`, `k_1, k_2 <= L`, `ev(u_1) = ev(u_2)`.  Then
`ev(v_1) = ev(v_2) = ev(u_1)^-1`, so `u_1 v_2` and `u_2 v_1` are identity
words of `G`.  Their lengths sum to `k_1 + k_2 <= 2L`, so one of them has
length at most `L`, hence is an identity word of `G'`.  If it is `u_1 v_2`:
`ev'(u_1) = ev'(v_2)^-1 = ev'(u_2)`, the last step because
`u_2 v_2 in I'_{k_2}`.  If it is `u_2 v_1`:
`ev'(u_2) = ev'(v_1)^-1 = ev'(u_1)` because `u_1 v_1 in I'_{k_1}`.  The same
argument with the libraries exchanged gives a well-defined map in the other
direction, inverse to `f`.  If `u s v in I_m` then `u s v in I'_m`, so the
edge `(ev(u), s)` with head `ev(us)` maps to the edge `(ev'(u), s)` of
`Loop'_L` with head `ev'(us) = f(ev(us))`; symmetrically for `f^-1`.  ∎

The vertex set of `Loop_L` is `{ g : l^+(g) + l^+(g^-1) <= L }`, a subset of
`D_floor(L/2)`.  If `phi(S)` is inverse-closed, `Loop_{2r+1}` is the induced
ball `B_r` and `Loop_{2r}` is the path ball `P_r`.

(d4) *An intermediate sufficient condition.*  If there is a bijection
`f: D_r -> D'_r` with `f(e) = e'` and `g phi(s) = h` iff
`f(g) phi'(s) = f(h)` for all `g,h in D_r`, `s in S`, then `I_m = I'_m` for
all `m <= 2r+1`.  *Proof.*  By B1(3) the prefix values of a word in `I_m`
lie in `D_r`; apply Lemma 2.2 with `V = D_r` to `f`, and with `V = D'_r` to
`f^-1`.  ∎

The hypothesis of B2 implies this one: by Corollary 2.3(1) applied to
positive words and to formal inverses of positive words, the isomorphism
`f` of B2 maps `B^+_r` onto `B'^+_r` and `B^-_r` onto `B'^-_r`, and the "iff"
on `B_r` restricts to `D_r`.  It is strictly weaker.  *Witness.*
`S = {a,b}`, `G = F(a,b)` free, and `G' = <b> * <c | c^2>` (the free product
`Z * Z/2`) with `phi'(a) = cb`, `phi'(b) = b`; equivalently
`G' = F(a,b)/<<(a b^-1)^2>>`.  A positive word in `a,b` becomes, after
substituting `a = cb`, a word in `b` and `c` with no letter `b^-1` and no two
adjacent letters `c`; this is a normal form of the free product and the
positive word can be read back from it (each `c` together with the `b`
following it is an `a`).  So the positive monoid of `G'` is free on
`{a,b}`, as in `G`; nontrivial positive elements and nontrivial inverses of
positive elements are distinct (the exponents of `b` in the normal form are
positive, respectively negative), and for `g,h in D_r`, `g phi(s) = h` can
hold only in the forms `u s = u'` or `v^-1 s = v'^-1`, that is `v = s v'`,
with `u,u',v,v'` positive words, or `e phi(s) = phi(s)`,
`phi(s)^-1 phi(s) = e`.  All of these are identities between positive words
and hold in `G'` iff they hold in `G`.  Hence `D_r ≅ D'_r` for every `r`.
But `a b^-1 = c = b a^-1` in `G'` and `a b^-1 != b a^-1` in `G`, so
`|B'_2| < |B_2|`.  (Uses the normal form theorem for free products.
Machine check for `r <= 4`: `check_b.json`, `B3_D_r_versus_B_r`.)

**B3(e) Directed distance (proved).**

*Proposition.*  (1) If there is a bijection `f: B^+_r -> B'^+_r` with
`f(e) = e'` and `g phi(s) = h` iff `f(g) phi'(s) = f(h)` for all
`g,h in B^+_r`, `s in S`, then `I_m = I'_m` for all `m <= r+1`.  (2) The
bound `r+1` is optimal: `S = {a}`, `G = Z/(r+2)`, `G' = Z`,
`phi(a) = phi'(a) = 1` satisfy the hypothesis of (1), and `a^(r+2)` is in
`I_{r+2}` and not in `I'_{r+2}`.

*Proof.*  (1) For `w in I_m`, `m <= r+1`: `l^+(p_i) <= i <= r` for
`i <= m-1` and `p_m = e`, so all prefix values lie in `B^+_r`; apply
Lemma 2.2 with `V = B^+_r` to `f` and with `V = B'^+_r` to `f^-1`.  (2) In
`Z/(r+2)`, `B^+_r = {0,1,...,r}` and the induced edges are `i -> i+1` for
`0 <= i <= r-1` (the head `r+1` of the edge at `r` is not in the set).  The
same holds in `Z`.  ∎

Since `r+2 <= 2r+1` for `r >= 1`, **B2 becomes false if "distance in the
underlying undirected graph" is replaced by directed distance from `e`.**
Smallest witness: `r = 1`, `S = {a}`, `Z/3` against `Z`: both out-balls of
radius 1 are the single edge `0 -> 1`, and `aaa` is an identity word of
`Z/3` of length `3 = 2r+1`.

**B3(f) Non-injective `phi` (proved).**  No statement or proof above uses
injectivity.  The edges of `Cay(G,S,phi)` are labeled by symbols, so two
symbols with the same image give two parallel edges with different labels,
and for `r >= 1` the hypothesis of B2 forces `phi(s) = phi(t)` iff
`phi'(s) = phi'(t)` (both sides say that the edges `(e,s)` and `(e,t)` have
the same head).  What cannot be dropped is the labeling by the common symbol
set: an isomorphism of the induced balls as rooted directed multigraphs that
permutes labels gives only `|I_m| = |I'_m|` for `m <= 2r+1` (it maps closed
walks at the root bijectively), not `I_m = I'_m`.  Example: `S = {a,b}`,
`G = G' = Z/6`, `phi(a) = phi'(b) = 2`, `phi(b) = phi'(a) = 3`; the two
Cayley graphs are equal up to exchanging the labels, `aaa in I_3` and
`aaa` is not in `I'_3`.

**Summary of B3.**

| Question | Answer | Status |
| --- | --- | --- |
| Is `2r+1` optimal? | Yes, for every `r >= 0`; finite witnesses `Z/(2r+2)`, `Z/(4r+4)`. | proved |
| Exact content of the hypothesis | Equality of signed identity words up to length `2r+1` (Theorem B2'). | proved |
| Is the hypothesis necessary? | Yes if `phi(S)` is inverse-closed and `r >= 1`, or `r = 0`.  No in general: `(Z/n)^2` against `Z/n`. | proved |
| Can it be weakened? | For `m <= 2r`: path ball `P_r`.  In general: induced graph on `D_r = B^+_r ∪ B^-_r`; exact object `Loop_L`.  "Bijection" is redundant. | proved |
| Must it be strengthened? | No. | proved |
| Directed distance | Out-ball of radius `r` controls only `m <= r+1`; B2 is false with directed distance (`Z/3` against `Z`, `m = 3`). | proved |
| Non-injective `phi` | No change; the common labeling is essential. | proved |

## 4. B4: quotients

Let `pi: G -> H` be a homomorphism (surjectivity is not needed), `K = ker pi`
and `phi_H = pi o phi`.  Write `I^G_k`, `I^H_k` for the identity-word sets of
`(S,G,phi)` and `(S,H,phi_H)`, and

```text
sys^+(pi) = min { l^+(kappa) : kappa in K, kappa != e }     (positive systole),
sys(pi)   = min { l(kappa)   : kappa in K, kappa != e }     (undirected systole),
```

both `+infinity` if the set is empty.  `sys(pi) <= sys^+(pi)`, with equality
if `phi(S)` is inverse-closed.

**Proposition B4 (proved).**

1. `ev_H = pi o ev_G` on words, and `I^H_k = { w in S^k : ev_G(w) in K }`.
   Hence `I^G_k ⊆ I^H_k` for every `k`.
2. (Necessary and sufficient.)  For each `k`: `I^G_k = I^H_k` iff
   `K ∩ ev_G(S^k) ⊆ {e}`.  Consequently

   ```text
   I^G_k = I^H_k for all k <= m    <=>    K ∩ B^+_m(G) = {e}    <=>    m < sys^+(pi).
   ```

3. (Undirected form.)  `K ∩ B_m(G) = {e}`, that is `m < sys(pi)`, is
   sufficient for equality at all lengths up to `m`.  It is necessary if
   `phi(S)` is inverse-closed.  It is not necessary in general.
4. (Relation to B2.)  For `r >= 0`: `K ∩ B_{2r+1}(G) = {e}` iff the
   restriction of `pi` to `B_r(G)` is a bijection onto `B_r(H)` satisfying
   the hypothesis of B2, iff the hypothesis of B2 holds for the pair
   `(S,G,phi)`, `(S,H,phi_H)` at radius `r`.
5. (Quantitative.)  If `I^G_m` is nonempty,

   ```text
   TV( U_{S,G}(m;id), U_{S,H}(m;id) ) = 1 - |I^G_m| / |I^H_m| = Pr_{w ~ U_{S,H}(m;id)} [ ev_G(w) != e ].
   ```

*Proof.*  (1) `pi` is a homomorphism and `phi_H = pi o phi`.

(2) By (1), `I^H_k \ I^G_k = { w in S^k : ev_G(w) in K \ {e} }`, which is
empty iff no nontrivial element of `K` is the value of a positive word of
length `k`.  Taking all `k <= m` and noting `e = ev_G(empty word)` gives the
display; `B^+_m(G)` is the union of the sets `ev_G(S^k)`, `k <= m`.

(3) `B^+_m ⊆ B_m`, with equality when `phi(S)` is inverse-closed.  Not
necessary in general: the witness of B3(d2) is a quotient,
`pi: (Z/n)^2 -> Z/n`, `(x,y) -> x+y`.  Its kernel contains `(1,-1)`, of
undirected length 2, so `sys(pi) = 2`; every nonzero kernel element is
`(x, n-x)` with `1 <= x <= n-1` and has positive length `x + (n-x) = n`, so
`sys^+(pi) = n`, and equality holds for all `k <= n-1`.

(4) Suppose `K ∩ B_{2r+1}(G) = {e}`.  For a signed word `x` with
`|x| <= 2r+1`, `ev_H^±(x) = pi(ev_G^±(x))`; so `ev_G^±(x) = e` implies
`ev_H^±(x) = e`, and `ev_H^±(x) = e` implies
`ev_G^±(x) in K ∩ B_{2r+1}(G) = {e}`.  So condition (ii) of Theorem B2'
holds, hence (i), and the unique isomorphism is
`ev_G^±(u) -> ev_H^±(u) = pi(ev_G^±(u))`, that is `pi` restricted to
`B_r(G)`.  Conversely, if the hypothesis of B2 holds at radius `r`, then by
Theorem B2' the signed identity words coincide up to length `2r+1`; if
`kappa in K ∩ B_{2r+1}(G)`, write `kappa = ev_G^±(x)` with `|x| <= 2r+1`;
then `ev_H^±(x) = pi(kappa) = e`, so `ev_G^±(x) = e`, that is `kappa = e`.

(5) Both laws are uniform, on the nested finite sets `I^G_m ⊆ I^H_m`.  For
uniform laws on `A ⊆ B`,
`TV = (1/2) [ |A| (1/|A| - 1/|B|) + (|B| - |A|)/|B| ] = 1 - |A|/|B|`.  ∎

## 5. B5: what "no global parameter matters" means

For a library `L = (S,G,phi)` and `m >= 0` put

```text
R_m(L) = I_0 ∪ I_1 ∪ ... ∪ I_m          (the relations of length at most m; a subset of S^{<=m}),
Gamma_m(L) = F(S) / << R_m(L) >>,       psi_m : S -> Gamma_m(L) the canonical map,
```

where `F(S)` is the free group on `S` and `<< >>` denotes normal closure.
`(S, Gamma_m(L), psi_m)` is a library; it depends on `L` only through the
pair `(S, R_m(L))`.

**Proposition B5 (proved).**

1. (Determination.)  For every `k <= m`, `U_S(k;id)` is the uniform law on
   `R_m(L) ∩ S^k`.  So the family `(U_S(k;id))_{k <= m}` is a function of
   `(S, R_m(L))` and of nothing else.
2. (Universal model.)  `R_m(S, Gamma_m(L), psi_m) = R_m(L)`.  So the laws
   `U_S(k;id)`, `k <= m`, of `L` are those of the group presented by the
   relations of length at most `m`.
3. (The fibre.)  For a second library `L' = (S,G',phi')` the following are
   equivalent: (i) `R_m(L') = R_m(L)`; (ii) `I'_k = I_k` for all `k <= m`;
   (iii) there is a homomorphism `pi': Gamma_m(L) -> G'` with
   `pi' o psi_m = phi'` and `m < sys^+(pi')`.
4. (Global parameters are not determined.)  For `S = {a,A}`, every `m >= 0`
   and every `n > m`, the cycle library `C_n` and the library `C_0` of `Z`
   have the same `R_m`.  Their groups have order `n`, respectively infinite
   order; diameter `floor(n/2)`, respectively infinite; and the simple random
   walk on `C_n` has spectral gap `1 - cos(2 pi/n)`.  So at fixed `m` the
   order, the diameter and the spectral gap take infinitely many values on
   one fibre of `L -> (U_S(k;id))_{k <= m}`.

*Proof.*  (1) `I_k = R_m(L) ∩ S^k` for `k <= m` by definition.

(2) Let `rho: F(S) -> G`, `s -> phi(s)`.  Every word of `R_m(L)` is in
`ker rho`, so `rho` factors through a homomorphism
`pi: Gamma_m(L) -> G` with `pi o psi_m = phi`.  By Proposition B4(1) applied
to `pi`, `I^{Gamma_m}_k ⊆ I^G_k`.  Conversely, if `w in I^G_k` with
`k <= m`, then `w in R_m(L)`, so `w` is trivial in `Gamma_m(L)`.

(3) (i) ⟺ (ii) is the definition.  (i) ⟹ (iii): every word of
`R_m(L) = R_m(L')` is trivial in `G'`, so `s -> phi'(s)` induces `pi'` as in
(2).  If `kappa in ker pi'` and `kappa = ev_{Gamma_m}(w)` for a positive
word `w` with `|w| <= m`, then `ev'(w) = pi'(kappa) = e'`, so
`w in R_m(L') = R_m(L)` and `kappa` is trivial; hence `m < sys^+(pi')`.
(iii) ⟹ (ii): by Proposition B4(2) applied to `pi'`,
`I'_k = I^{Gamma_m}_k` for all `k <= m`, and `I^{Gamma_m}_k = I_k` by (2).

(4) By (3.0), for `k <= m < n` a word with `i` letters `a` and `j` letters
`A`, `i + j = k`, is an identity word of `C_n` iff `i = j`, as in `Z`.  The
diameter of the `n`-cycle is `floor(n/2)`.  The characters
`chi_j(x) = exp(2 pi i j x/n)` diagonalize the walk operator
`(Pf)(x) = (f(x+1) + f(x-1))/2` with eigenvalues `cos(2 pi j/n)`; the
largest eigenvalue below 1 is `cos(2 pi/n)`.  ∎

**What B5 says at `m = poly(lambda)`.**  For a family `L_lambda` and a
length `m(lambda)`: the comparison law `U_{S_lambda}(m;id)` of the Target
Contract is a function of the relations of `L_lambda` of length at most `m`,
and equals the corresponding law of the finitely presented group
`Gamma_m(L_lambda)`.  Two families with the same relations up to length
`m(lambda)` have identical comparison laws at all lengths up to `m(lambda)`,
whatever their orders, diameters and spectral gaps.  By Theorem B2' the same
data are encoded by the ball of radius `floor(m/2)`, which has at most
`sum_{i <= m/2} (2|S|)^i` elements.

**What B5 does not say.**

- It does not say that global parameters can always be varied.  If
  `R_m(L)` already presents the group generated by `phi(S)`, the fibre in
  (3) contains only that group (as a marked group), and every parameter is a
  function of `R_m`.  Example: `S_N` with all transpositions is presented by
  the relators `t t` and `t u t v` (`v = t u t`), all of length at most 4
  (standard Coxeter-type presentation; **literature fact, not verified
  here and not used**), so for `m >= 4` the group is determined by `R_m`.
- It says nothing about samplers.  Mixing of the unconditioned walk is a
  hypothesis of one sampling route (C-dense), not a property of the
  comparison law.
- Expander examples.  That expanding and non-expanding Cayley graphs can
  share `R_m` (large-girth quotients of a free group) is plausible from the
  literature on large-girth expanders; this is a **literature lead, not
  verified here**, and no statement in this file depends on it.

## 6. B6: the comparison principle

**Setting.**  The *target* library is `L = (S,G,phi)`.  The *model* library
is `M = (S,Gamma,psi)`, where `Gamma` is a group one understands explicitly:
a free group, a free product, a graph product, or `<S | R>` for a declared
list `R` of signed words.  `Rel_k(G) = I^±_0 ∪ ... ∪ I^±_k` is the set of
signed identity words of `L` of length at most `k`; `Rel_k(Gamma)` likewise.

*Definition.*  `L` and `M` **agree to radius `r`** if there is a bijection
`f: B_r(Gamma) -> B_r(G)` with `f(1) = e` and `gamma psi(s) = gamma'` iff
`f(gamma) phi(s) = f(gamma')` for all `gamma, gamma' in B_r(Gamma)`,
`s in S`.

*Definition.*  `L` is a **marked quotient** of `M` if there is a
homomorphism `pi: Gamma -> G` with `pi o psi = phi`.  If `Gamma = <S | R>`,
this holds if and only if `ev_G^±(rho) = e` for every `rho in R`
(von Dyck: the homomorphism `F(S) -> G`, `s -> phi(s)`, factors through the
normal closure of `R` iff it kills `R`); `pi` is then unique.

**Theorem B6 (proved).**

1. (Principle.)  If `L` and `M` agree to radius `r`, then
   `Omega^G_S(m;id) = Omega^Gamma_S(m;id)` and
   `U^G_S(m;id) = U^Gamma_S(m;id)` for every `m <= 2r+1` (the laws being
   defined for the same `m`).
2. (What "agree" means.)  `L` and `M` agree to radius `r` iff
   `Rel_{2r+1}(G) = Rel_{2r+1}(Gamma)`.  If `L` is a marked quotient of `M`
   via `pi`, this is equivalent to each of:
   - `ker pi ∩ B_{2r+1}(Gamma) = {1}`, that is `sys(pi) > 2r+1`;
   - `Rel_{2r+1}(G) ⊆ Rel_{2r+1}(Gamma)`: every signed word of length at most
     `2r+1` that is trivial in `G` is trivial in `Gamma`;
   - if `psi(S)` is inverse-closed: every positive word of length at most
     `2r+1` that is trivial in `G` is trivial in `Gamma`.
3. (Exact positive form.)  If `L` is a marked quotient of `M` via `pi`, then
   `Omega^Gamma_S(k;id) ⊆ Omega^G_S(k;id)` for all `k`, and equality holds
   for all `k <= m` iff `m < sys^+(pi)`.
4. (Certificate from a list of relators.)  Let `L` be a marked quotient of
   `M`, let `Lmax >= 0`, and let `Z` be a set of signed words such that
   - every nonempty *cyclically reduced* word of `Rel_Lmax(G)` is a cyclic
     rotation of a word of `Z` or of the formal inverse of a word of `Z`
     (cyclically reduced: `x_{i+1} != x_i^-1` for `1 <= i < k`, and
     `x_1 != x_k^-1`);
   - `ev_Gamma^±(z) = 1` for every `z in Z`.

   Then `Rel_Lmax(G) = Rel_Lmax(Gamma)`.  Hence `L` and `M` agree to radius
   `floor((Lmax-1)/2)` and `Omega^G_S(m;id) = Omega^Gamma_S(m;id)` for all
   `m <= Lmax`.  Conversely, if some cyclically reduced word of
   `Rel_Lmax(G)` is nontrivial in `Gamma`, then
   `Rel_Lmax(G) != Rel_Lmax(Gamma)`.
5. (Approximate form.)  If `L` is a marked quotient of `M` and
   `Omega^Gamma_S(m;id)` is nonempty, then with
   `a_m(gamma) = |{ w in S^m : ev_Gamma(w) = gamma }|`,

   ```text
   TV( U^G_S(m;id), U^Gamma_S(m;id) ) = 1 - |Omega^Gamma_S(m;id)| / |Omega^G_S(m;id)|
        = sum_{kappa in ker pi, kappa != 1} a_m(kappa)  /  sum_{kappa in ker pi} a_m(kappa).
   ```

   This is the quantity `delta` of Statement C for the declared-trivial set
   `T = Omega^Gamma_S(m;id)`.

*Proof.*  (1) Theorem B2.  (2) The first equivalence is Theorem B2',
(i) ⟺ (ii).  If `pi` exists then `Rel_k(Gamma) ⊆ Rel_k(G)` for all `k`
(`ev_G^± = pi o ev_Gamma^±`), so equality is the reverse inclusion; and
`Rel_{2r+1}(G) ⊆ Rel_{2r+1}(Gamma)` says exactly that no element
`ev_Gamma^±(x)`, `|x| <= 2r+1`, is a nontrivial element of `ker pi`.  If
`psi(S)` is inverse-closed, choose `s*` with `psi(s*) = psi(s)^-1`; then
`phi(s*) = pi(psi(s*)) = phi(s)^-1`, and replacing each letter `s^-1` by
`s*` turns a signed word into a positive word of the same length with the
same value in both groups.  (3) Proposition B4(1),(2) applied to `pi`.

(4) We show `ev_Gamma^±(x) = 1` for every `x in Rel_Lmax(G)` by induction on
`|x|`.  If `x` is empty this is clear.  If `x_{i+1} = x_i^-1` for some `i`,
deleting the two letters gives a shorter word `x'` with the same value in
`G` and in `Gamma`; `x' in Rel_Lmax(G)`, so `ev_Gamma^±(x') = 1`.  If
`|x| >= 2` and `x_1 = x_k^-1`, write `x = x_1 y x_1^-1`; then
`ev_G^±(y)` is a conjugate of `e`, so `y in Rel_Lmax(G)` is shorter and
`ev_Gamma^±(x) = ev_Gamma^±(x_1) ev_Gamma^±(y) ev_Gamma^±(x_1)^-1 = 1`.
Otherwise `x` is nonempty and cyclically reduced, hence a cyclic rotation of
`z` or `z^-` for some `z in Z`; the value of a cyclic rotation is a
conjugate of the value of the word, and the value of `z^-` is the inverse,
so `ev_Gamma^±(x) = 1`.  This gives `Rel_Lmax(G) ⊆ Rel_Lmax(Gamma)`; the
other inclusion holds because `pi` exists.  The rest follows from (2) with
`2r+1 <= Lmax`, and from the fact that positive words are signed words.  The
converse is trivial.

(5) Proposition B4(5) applied to `pi`, and
`Omega^G_S(m;id) = { w : ev_Gamma(w) in ker pi }` (Proposition B4(1)).  ∎

**How one certifies agreement in practice.**

- *Exhaustively.*  A nonempty cyclically reduced word `x in Rel_Lmax(G)` of
  length `k` splits as `x = u v^-` with `|u| = ceil(k/2)`,
  `|v| = floor(k/2)`, where `u` and `v` are freely reduced signed words,
  `u != v`, and `ev_G^±(u) = ev_G^±(v)`.  So the list `Z` is obtained from
  the collisions of `ev_G^±` among freely reduced words of length at most
  `ceil(Lmax/2)`; there are at most `2|S| (2|S|-1)^(j-1)` such words of
  length `j`.  Each `z` is then tested in `Gamma`, which needs a solution of
  the word problem of `Gamma` (free reduction for free groups; the
  algorithm of `proof-c.md`, Lemma T2(3), for commutation-and-involution
  relators).  The cost is exponential in `Lmax`: with a bounded alphabet it
  reaches `Lmax = O(log(budget))`, with an alphabet of size `poly(lambda)`
  only `Lmax = O(1)`.  It also needs equality tests in `G`; for permutations
  of `N = 2^lambda` points given by succinct gates, equality of two products
  is not decidable by evaluating at polynomially many points, so at
  cryptographic size exhaustive certification is unavailable even for
  constant `Lmax` unless the gates have a symbolic normal form.
- *Structurally.*  For `Lmax = poly(lambda)` one needs a proof that
  `sys(pi) > Lmax`.  Two generic shapes follow from B4: (alpha) a
  homomorphism `theta: G -> H` such that `theta o pi` has no nontrivial
  kernel element of length at most `Lmax` (then neither has `pi`, since
  `ker pi ⊆ ker (theta o pi)`); (beta) a factorization of `pi` through a
  group in which the image of `B_Lmax(Gamma)` can be computed, for instance
  integer matrices whose entries stay below `p/2` before reduction modulo
  `p`.  Neither is carried out here.
- *Scope.*  The certificate proves agreement of identity-word sets.  It does
  not provide a sampler for `U^Gamma_S(m;id)`; that is a separate property
  of `Gamma`.

**Worked instances (exact, from `check_b.json`).**

| Target `L` | Model `M` | largest `r` with agreement | first `m` with `Omega^G != Omega^Gamma` | shortest witness |
| --- | --- | ---: | ---: | --- |
| `S_3`, three transpositions | `W_3 = Z/2 * Z/2 * Z/2` | 1 | 4 | `(12)(13)(12)(23)` |
| `S_4`, six transpositions | `W_4` (involutions; disjoint ones commute) | 1 | 4 | `(12)(13)(12)(23)` |
| `SL_2(F_5)`, `a=[[1,1],[0,1]]`, `b=[[1,0],[1,1]]`, inverses | free group | 1 | 5 | `a^5` |
| `SL_2(F_7)`, same `a,b` | free group | 2 | 6 | `a b a^-1 b a b^-1` |
| `SL_2(F_13)`, `a=[[1,2],[0,1]]`, `b=[[1,0],[2,1]]`, inverses | free group | 4 | 10 | `a a a b^-1 a^-1 b b b a^-1 b^-1` |

The fourth row shows why the model must be chosen with care: the relation
`a b^-1 a = b^-1 a b^-1` holds for these two matrices over every ring, so
the free group is the wrong model for that pair at every `p`
(`proof-c.md`, Section 7).

## 7. Exact checks (E4)

Command, from the role directory, commit `4e5bd9e`, Python 3.14.4, standard
library, no randomness, about 8 s:

```sh
python3 -B check_b.py --out check_b.json
```

For each pair the script computes the largest `r <= r_cap` with isomorphic
induced balls (`r_max`), the first `m <= m_cap` with different identity-word
sets (`m*`), and the first length at which the signed identity-word sets
differ (`m±`).  It asserts `m* >= 2 r_max + 2` (B2),
`m± in {2 r_max + 2, 2 r_max + 3}` (B2'), and
`m* in {2 r_max + 2, 2 r_max + 3}` when both libraries are inverse-closed
(B3(c)).  All assertions pass.

| Pair | Libraries | inverse-closed | `phi` injective | `r_max` | `m*` | `m±` |
| --- | --- | --- | --- | ---: | ---: | ---: |
| P1 | `Z/6`, `Z/8`, `{a,A}` | yes | yes | 2 | 6 | 6 |
| P2 | `Z/5`, `Z/7`, `{a,A}` | yes | yes | 1 | 5 | 5 |
| P3 | `Z/8`, `Z`, `{a,A}` | yes | yes | 3 | 8 | 8 |
| P4 | `D_4`, `D_6`, two reflections | yes | yes | 3 | 8 | 8 |
| P5 | `S_3` transpositions, `W_3` | yes | yes | 1 | 4 | 4 |
| P6 | `S_4` transpositions, `W_4` | yes | yes | 1 | 4 | 4 |
| P7 | `Z/6`, `Z/8`, `{a,a2,A}`, `phi(a)=phi(a2)` | yes | **no** | 2 | 6 | 6 |
| P8 | `Z/2` with `a=b`, `(Z/2)^2` | yes | **no** / yes | 0 | 2 | 2 |
| P9 | `Z/7`, `Z/10`, `{a}` | **no** | yes | 2 | 7 | 7 |
| P10 | `(Z/5)^2`, `Z/5` with `a=b`, `{a,b}` | **no** | yes / no | 0 | 5 | 2 |
| P11 | `F_2`, `Z * Z/2`, `{a,b}` | **no** | yes | 1 | none up to 9 | 4 |
| P12 | `SL_2(F_p)` against the free group (four cases) | yes | yes | 1, 2, 2, 4 | 5, 6, 6, 10 | 5, 6, 6, - |

P10 and P11 show the gap between `m*` and `2 r_max + 3` that B3(d) predicts
for libraries that are not inverse-closed.  Further records in the JSON:
B1 on six libraries (every prefix inside `B_floor(m/2)`, and inside
`B^+_i ∩ B^-_{m-i}`); the out-ball witness `Z/(r+2)` against `Z` for
`r <= 6`; the path-ball witness `Z/(2r+1)` against `Z` for `r <= 5`; radius
optimality `Z/(2r+2)` against `Z` for `r <= 5`; the loop-graph criterion on
four pairs (isomorphic exactly for `L < m*`); `D_r ≅ D'_r` for `r <= 4` with
`B_2` not isomorphic to `B'_2` on P11; and five quotients (B4):

| Quotient | `sys^+` | `sys` | first `m` with `I^G_m != I^H_m` |
| --- | ---: | ---: | ---: |
| `Z/12 -> Z/6`, `{a,A}` | 6 | 6 | 6 |
| `(Z/5)^2 -> Z/5`, `{a,b}` | 5 | 2 | 5 |
| `S_4 -> S_3`, transposition symbols | 2 | 2 | 2 |
| `W_4 -> S_4`, transposition symbols | 4 | 4 | 4 |
| `D_6 -> D_3`, two reflections | 6 | 6 | 6 |

## 8. Dependencies and first missing steps

- Proved inputs used: elementary group theory; the normal form theorem for
  free products (only in the witness of B3(d4)); von Dyck's theorem (B6).
- No literature theorem is used in a proof except those two textbook facts.
  The two literature remarks in Section 5 are labeled and unused.
- Not proved here, and not claimed: any lower bound on `sys(pi)` for a
  concrete cryptographic library.  That is the first missing step for using
  B6 at `m = poly(lambda)`: *for the pinned library and its declared model
  `Gamma`, prove `sys(pi) > m(lambda)`, or compute the mass `delta` of
  Theorem B6(5)*.
