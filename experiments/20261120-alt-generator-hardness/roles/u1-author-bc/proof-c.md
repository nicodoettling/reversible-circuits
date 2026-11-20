# Statement C (sampler implies finder): exact statements and proofs

Role `u1-author-bc`, 2026-11-20.  Author proofs by one Fable 5.2 worker; no
cross-model review yet, so `proved` means "proved by the author".  Exact
checks: `check_c_transp.py`, `check_c_other.py` and their JSON outputs.  A
finite check never proves a universal statement.

Status summary.

- C1 and the first sentence of C2 are **true as stated**; they are one-line
  consequences of the definition of total variation and hold for arbitrary
  `T`.  For an exact-identity sampler the relation is an identity:
  `finder success = delta - (P(T) - U(T))`.
- The second sentence of C2 is true for **uniform** adversaries.  Against
  nonuniform adversaries its premise is false for every fixed library with
  `delta > 0`.
- C3: efficient recognizability of `T` is not used in the first sentence of
  C2, and is needed for the second.  The weakest replacement I can justify
  is an efficient one-sided test (Proposition C3.2).  In an oracle model
  where `T` is hidden, a sampler outputs only declared-trivial words, finding
  an identity word outside `T` is hard, `delta = 1/2`, and the sampler is
  indistinguishable from `U` (Proposition C3.4).  Whether this can happen
  for a concrete succinct library is **unresolved**; it is the project's
  decision question, and assuming it would be circular.
- C4 holds with the explicit error terms of Theorem C4.  As written it omits
  the hypothesis that `T` is efficiently recognizable; without it the second
  branch fails in the model of Proposition C3.4.
- C5(i): the audited form of Proposition A6 is C2 applied to each matrix `A`
  with `T` the all-even words, followed by `delta_A >= 1 - 2^n tau(m)` and
  an average over `A`.
- C5(ii): `delta(N,m) = (m(m-2)/(3N)) (1 + O(m^2/N))` with explicit
  constants for `N >= 16 m^2` (**proved**, Theorem T10); exact values on the
  grid `N <= 12`, `m <= 12`.
- C5(iii): finding an identity word of length `m` outside the freely trivial
  words is equivalent to finding a collision of the Cayley hash between two
  distinct reduced words of total length at most `m` and the same parity as
  `m` (Lemma H1).

## 0. Setting

For each value of the security parameter `lambda`:

- a library `L = (S,G,phi)` with a public description `desc` of
  `poly(lambda)` bits, from which symbols can be listed or sampled; a word is
  written with `m ceil(log_2 |S|)` bits;
- a length `m = m(lambda) <= poly(lambda)`; `W = S^m`;
- `Omega = Omega_S(m;id)`, assumed nonempty; `U` the uniform law on `Omega`;
- a set `T ⊆ W`.  `T ⊆ Omega` is **not** assumed; `T` enters only through
  events.  `delta = U(W \ T) = |Omega \ T| / |Omega|`.  When
  `Omega ∩ T` is nonempty, `U_T = U( . | T)` is the uniform law on
  `Omega ∩ T`.

The index `lambda` is suppressed.  All inequalities below hold for each
`lambda` separately unless a statement says "negligible" or "for all large
`lambda`".

**Algorithms.**  An algorithm is a probabilistic Turing machine that receives
`(1^lambda, desc)` and possibly further inputs.  *Efficient* means: running
time at most a fixed polynomial in `lambda` on every execution.  *Uniform*
means one machine for all `lambda`; *nonuniform* means a family of circuits
of polynomial size (equivalently, polynomial advice).  A sampler that is
efficient only in expectation, with expected time `t`, can be truncated at
time `t/gamma`; by Markov's inequality this changes its output law by at
most `gamma` in total variation, and every bound below then holds with
`gamma` added to the error.

**Sampler.**  A sampler `Samp` outputs an element of `W ∪ {bot}`; `P` is its
output law.  The adversary sees the symbolic word.  Three numbers:

```text
f = 1 - P(Omega)            correctness error; Samp is exact-identity iff f = 0
p = P(Omega \ T)            probability of outputting an identity word outside T
a = | P(T) - U(T) |         advantage of the single test "is the word in T"
```

**Game FIND(A).**  Run `w <- A(1^lambda, desc)`.  `A` wins iff
`w in Omega \ T`.  `Succ_A` is the winning probability.  `A` receives no
sample and no oracle: under a fixed public library everything a sampler
could use is already in `desc`.  The game does not require that anyone can
verify the win.

**Game DIST^q(Samp, D).**  Draw a bit `b`.  If `b = 0`, let
`w_1,...,w_q` be the outputs of `q` independent runs of `Samp`; if `b = 1`,
let `w_1,...,w_q` be independent draws from `U`.  `D` receives
`(1^lambda, desc, w_1,...,w_q)` and outputs a bit.

```text
Adv^q_D(Samp) = | Pr[ D = 1 | b = 0 ] - Pr[ D = 1 | b = 1 ] |.
```

The branch `b = 1` need not be efficiently implementable; it only defines
the advantage.  `D_T` is the one-sample distinguisher that outputs 1 iff its
input is in `T`; `Adv^1_{D_T}(Samp) = a`.

**Contracts** (from `GOAL_SPEC.md`, Target Contract).  *F*: `desc` is fixed
for each `lambda`, there is no secret, and a sampler *meets F* if it is
efficient, exact-identity, and `Adv^q_D(Samp)` is negligible for every
polynomial `q` and every efficient `D`.  *K*: `Setup(1^lambda)` outputs
`(pk, sk)`; `desc = pk`; all `q` words are produced under the same `pk`,
which `D` also receives.

**Assumption FIND-HARD(eta)**, for a function `eta(lambda)`: for every
uniform efficient algorithm `A` there is `lambda_0` with
`Succ_A(lambda) <= eta(lambda)` for all `lambda >= lambda_0`.

## 1. C1 (statistical)

**Proposition C1 (proved; true as stated).**  For every law `P` on
`W ∪ {bot}`,

```text
| P(Omega \ T) - delta | <= TV(P, U).
```

In particular, if `TV(P,U) <= eps` then the algorithm with output law `P`
outputs an identity word outside `T` with probability `p >= delta - eps`.
With `q` independent runs, at least one output is an identity word outside
`T` with probability `1 - (1-p)^q >= 1 - exp(-q (delta - eps))` when
`delta >= eps`.

*Proof.*  `Omega \ T` is an event and `U(Omega \ T) = delta`; total variation
is the largest difference of probabilities over events.  The runs are
independent, and `1 - x <= e^-x`.  ∎

No hypothesis on `T`, on efficiency, or on the correctness of the algorithm
is used.  C1 says that **statistical** sampling of `U` to within `eps` is at
least as hard as FIND with success `delta - eps`, for every `T` whatsoever.

## 2. C2 (computational)

**Lemma C2.1 (the accounting identity; proved).**  For every law `P` on
`W ∪ {bot}`,

```text
p = delta - ( P(T) - U(T) ) - f + P(T \ Omega),        0 <= P(T \ Omega) <= f.
```

Hence `delta - (P(T) - U(T)) - f <= p <= delta - (P(T) - U(T))`, and for an
exact-identity sampler

```text
p = delta - ( P(T) - U(T) ),        | p - delta | = a.
```

*Proof.*  `P(Omega ∩ T) = P(T) - P(T \ Omega)`, so
`p = P(Omega) - P(Omega ∩ T) = 1 - f - P(T) + P(T \ Omega)`.  Also
`delta = 1 - U(T)`.  Subtract.  `T \ Omega ⊆ W \ Omega` gives the bounds on
`P(T \ Omega)`.  ∎

**Theorem C2 (proved).**

1. (First sentence of C2; true as stated.)  If `Samp` is exact-identity and
   `a <= eps`, then `p >= delta - eps`.  More generally
   `p >= delta - a - f`.  Neither efficiency of `Samp` nor any property of
   `T` is used.
2. (Contrapositive.)  If `p <= eta`, then
   `P(T) - U(T) >= delta - eta - f`; so the test `D_T` has advantage at
   least `delta - eta - f`.
3. (Second sentence of C2.)  Assume FIND-HARD(eta), and assume membership in
   `T` is decidable by a uniform algorithm in time `poly(lambda)` given
   `desc`.  Then for every uniform efficient sampler `Samp` with correctness
   error `f` there is `lambda_0` such that for all `lambda >= lambda_0` the
   efficient uniform one-sample distinguisher `D_T` satisfies

   ```text
   Adv^1_{D_T}(Samp) >= delta - eta - f.
   ```

   In particular, if `delta - eta` is not negligible, no sampler meets
   contract F.

*Proof.*  (1), (2): Lemma C2.1.  (3) `Samp` receives exactly the input of a
FIND adversary and is efficient and uniform, so `p = Succ_Samp <= eta` for
`lambda >= lambda_0(Samp)`; apply (2).  `D_T` is efficient and uniform by
the hypothesis on `T`.  If `delta - eta > lambda^-c` for infinitely many
`lambda`, then `Adv^1_{D_T}` exceeds `lambda^-c` for infinitely many
`lambda` when `f = 0`, so the advantage is not negligible.  ∎

**Where each hypothesis is used.**

| Hypothesis | Used for | If dropped |
| --- | --- | --- |
| exact identity (`f = 0`) | converting `P(W \ T)` into `p` (Lemma C2.1) | subtract `f` |
| `T` decidable in `poly(lambda)` | only to make `D_T` an efficient distinguisher in part 3 | parts 1, 2 unchanged; part 3 gives an inefficient distinguisher; see Section 3 |
| efficiency of `Samp` | only to make `Samp` an admissible FIND adversary in part 3 | parts 1, 2 unchanged |
| fixed public library, no trapdoor | the sampler has no input beyond `desc`, so it is an admissible FIND adversary | under K with a secret `sk`, part 3 does not apply to a sampler that uses `sk` |
| uniform adversaries | the meaning of FIND-HARD | see below |

**Uniform versus nonuniform (proved).**  If `Omega \ T` is nonempty for a
given `lambda`, the algorithm that outputs a fixed word of `Omega \ T` wins
FIND with probability 1; as advice the word costs `m ceil(log_2 |S|)` bits.
So against nonuniform adversaries FIND-HARD(eta) with `eta < 1` is false
for every family with `delta > 0` infinitely often, and the second sentence
of C2 is then vacuous.  Under contract F the assumption must therefore be
stated for uniform adversaries (the situation of an unkeyed hash function),
or the library must be drawn from a distribution and the assumption stated
on average over it (contract K with no secret: `Setup` outputs only `pk`),
in which case nonuniform adversaries are meaningful.  Parts 1 and 2 are
statements about laws and hold in every model.

**Under contract K with a secret.**  Lemma C2.1 holds for each `pk`
separately.  So a keyed sampler whose `T`-test advantage is `a` still
outputs identity words outside `T` with probability at least
`delta - a - f`.  It is not a FIND adversary, because it uses `sk`; but every
party that sees `q` of its outputs then holds about `q delta` identity words
outside `T`.  An assumption used under K must therefore remain plausible
*given* such words; "identity words outside `T` are hard to find from `pk`
alone" does not constrain what an adversary can do after seeing samples.

**Amplification (proved).**  Assume `T` is efficiently decidable and `Samp`
is efficient and exact-identity.  The algorithm that runs `Samp` up to `q`
times and outputs the first word outside `T` is efficient for polynomial
`q` and wins FIND with probability `1 - (1-p)^q`.  Consequently, under
FIND-HARD(eta) with a constant `eta < 1`, every efficient exact-identity
sampler has `p <= ln(1/(1-eta))/q` for all large `lambda`, for every
polynomial `q`; that is, `p` is negligible.  So when `T` is efficiently
decidable, FIND-HARD with constant `eta < 1` already implies
`Adv^1_{D_T}(Samp) >= delta - negl` for exact-identity samplers.
(*Proof.*  `(1-p)^q >= 1 - eta` gives
`p <= 1 - (1-eta)^(1/q) <= ln(1/(1-eta))/q`.)

## 3. C3: is efficient recognizability of `T` needed?

**Proposition C3.1 (proved; what is and is not needed).**

1. The implication "`a <= eps` and exact identity imply `p >= delta - eps`"
   holds for every `T` (Theorem C2(1)).
2. The implication "`TV(P,U) <= eps` implies `p >= delta - eps`" holds for
   every `T` (Proposition C1).  Hence, for every `T`: under FIND-HARD(eta),
   every uniform efficient algorithm has `TV(P,U) >= delta - eta` for all
   large `lambda`.  The statistical obstruction never needs `T` to be
   recognizable.
3. What needs a test is the passage from "no *efficient* distinguisher has
   advantage above `eps`" to "`a <= eps`": it is valid when `D_T` is
   efficient, and Proposition C3.4 shows it can fail otherwise.

**Proposition C3.2 (proved; replacement hypothesis: a one-sided test).**  Let
`V` be a randomized algorithm from `W ∪ {bot}` to `{0,1}` and put

```text
sigma = sup_{w in T} Pr[ V(w) = 1 ]            (soundness error on declared-trivial words)
beta  = Pr_{w ~ U} [ V(w) = 1 ]                (mass of U that V certifies)
a_V   = | Pr_{w ~ P}[ V(w) = 1 ] - beta |      (advantage of V against the sampler).
```

Then `p >= beta - sigma - a_V - f`.  In particular, under FIND-HARD(eta), if
`V` is efficient and uniform, every uniform efficient sampler has
`a_V >= beta - sigma - eta - f` for all large `lambda`.

Special case: `V(w) = 1` iff `w` is not in `T+`, for an efficiently decidable
superset `T+ ⊇ T`.  Then `sigma = 0` and `beta = U(W \ T+) =: delta+`, so
`p >= delta+ - a_V - f`.

*Proof.*  Split the sample space into `Omega \ T`, `T`, and the rest, which
has `P`-mass at most `f`:
`Pr_P[V = 1] <= P(Omega \ T) + sigma P(T) + f <= p + sigma + f`.  And
`Pr_P[V = 1] >= beta - a_V`.  ∎

Remarks.  (a) `beta <= delta + sigma (1 - delta)`, so
`beta - sigma <= delta (1 - sigma) <= delta`: the replacement never gives
more than C2, and gives exactly C2 when `V(w) = 1` iff `w` is not in `T`.
(b) Tightness for a single test.  Suppose `beta >= sigma`, some word
`w_1 in Omega \ T` has `Pr[V(w_1) = 1] = 1`, and some word
`w_0 in Omega ∩ T` has `Pr[V(w_0) = 1] = sigma`.  The law that outputs
`w_1` with probability `p_0 = (beta - sigma)/(1 - sigma)` and `w_0`
otherwise has `f = 0`, acceptance probability
`p_0 + (1 - p_0) sigma = beta`, hence `a_V = 0`, and `p = p_0`.  So from
`a_V = 0` alone nothing better than `p >= (beta - sigma)/(1 - sigma)` can
follow; the bound of the proposition is within the factor `1/(1 - sigma)`
of that.  (c) "Weakest" is meant in this sense: the hypothesis asks for one
efficient event that contains no declared-trivial word, up to `sigma`, and
has noticeable `U`-mass.  I do not prove that no other kind of hypothesis
could work.

**Proposition C3.3 (proved; hidden `T`, public `Omega`).**  Let `Omega` be a
finite set with `K = |Omega|` even, `U` uniform on `Omega`, and let `T` be
uniformly distributed among the subsets of `Omega` of size `K/2`.  Let
`mu_0` be the law of `q` independent uniform samples from `T`, averaged over
`T`, and `mu_1 = U^q`.  Then

```text
TV(mu_0, mu_1) <= q(q-1)/K,
```

while for every fixed `T`: `delta = 1/2`, the sampler "uniform on `T`" is
exact-identity, has `p = 0`, and its `T`-test advantage is `1/2`.

*Proof.*  Both laws are invariant under the permutations of `Omega` acting
on all coordinates.  Hence, conditional on the event `E` that the `q`
coordinates are distinct, each is the uniform law on `q`-tuples of distinct
elements.  If two laws `mu, nu` agree conditionally on `E`, then for every
event `A`,
`mu(A) - nu(A) = mu(A|E)(mu(E) - nu(E)) + mu(A \ E) - nu(A \ E)`, which is
at most `nu(E^c)` if `mu(E) >= nu(E)` and at most `mu(E^c)` otherwise; so
`TV <= max(mu(E^c), nu(E^c))`.  By the union bound over pairs of
coordinates, `mu_1(E^c) <= C(q,2)/K` and `mu_0(E^c) <= C(q,2)/(K/2)`.  ∎

(Exact values for `K <= 16`, `q <= 4` are in `check_c_other.json`,
`C3_hidden_T`; for example `K = 8`, `q = 2`: `TV = 1/8`, bound `1/4`.)

So a distinguisher that has no information about `T` cannot use the
`T`-test, and nothing else distinguishes.  This already refutes the reading
of C2 in which "the single test has advantage at most `eps`" is replaced by
"every efficient test has advantage at most `eps`" without a hypothesis on
`T`.  But in this model `U` itself is easy to sample when `Omega` is, and
then FIND is easy by C1.  The next model removes that defect.

**Proposition C3.4 (proved; counterexample model: hidden `T` and hidden
`Omega`).**  Model `H(l, K)`: `W = {0,1}^l`; `Omega` is uniform among the
`K`-subsets of `W` (`K` even); `T` is uniform among the `K/2`-subsets of
`Omega`.  The sampler knows `T` and outputs a uniform element of `T`.
Adversaries are computationally unbounded, have oracle access to membership
in `Omega` ("is this word an identity word?") with at most `Q` queries, and
have no access to `T`.  Then, with probabilities taken also over
`(Omega, T)`:

1. the sampler is exact-identity and outputs only words of `T`; for every
   `(Omega,T)`, `delta = 1/2`;
2. every FIND adversary, even one that is also given `q` outputs of the
   sampler, wins with probability at most `(Q+1) K / (2^l - q - Q)`;
3. every `q`-sample distinguisher has advantage at most
   `q(q-1)/K + 2 Q K / (2^l - q - Q)`.

With `K = 2^(l/2)` and `l = 2 lambda`, both bounds are negligible for
polynomial `q, Q`.  So in this model FIND-HARD holds, an exact-identity
sampler is indistinguishable from `U`, `delta = 1/2`, and the conclusion of
the second sentence of C2 fails.  The only hypothesis of Theorem C2(3) that
is violated is the efficient decidability of `T` by the adversary.

*Proof.*  (1) is immediate.

Common step.  Let `X` be the set of values of the samples given to the
adversary (`|X| <= q`; `X` is empty if it gets none), drawn either from `T`
or from `Omega`.  In either case the joint law of `(Omega, T, samples)` is
invariant under the permutations of `W` that fix `X` pointwise, so
conditionally on the samples `Omega \ X` is uniform among the subsets of
`W \ X` of size `K - |X|`.  Fix the samples and the adversary's coins, and
consider the points outside `X` that it submits to the oracle, without
repetition.  As long as all earlier ones were answered "no", the next one is
determined, and it lies in `Omega` with conditional probability at most
`(K - |X|)/(2^l - |X| - Q) <= K/(2^l - q - Q)`.  Hence

```text
(*)   Pr[ some one of n submitted points lies in Omega \ X ] <= n K / (2^l - q - Q)      (n <= Q+1).
```

(2) Samples of the sampler lie in `T`, so an output in `X` does not win.  A
winning output is therefore a point of `Omega \ X`; count the output as one
more submitted point and apply (*) with `n = Q+1`.

(3) By (*) with `n = Q`, in each world the adversary queries a point of
`Omega \ X` with probability at most `Q K/(2^l - q - Q)`.  Outside that
event every oracle answer is the indicator of membership in `X`, so the
adversary's output coincides with that of an algorithm `D*` that sees only
the samples.  The laws of the sample tuple in the two worlds are invariant
under all permutations of `W` and therefore agree conditionally on
distinctness; as in Proposition C3.3 their total variation distance is at
most `q(q-1)/K`.  Add the two exceptional probabilities.  ∎

**Proposition C3.5 (proved; what a counterexample over a real library would
have to be).**  Suppose that for some family FIND-HARD(eta) holds and some
uniform efficient exact-identity sampler satisfies `Adv^1_D <= eps` for all
uniform efficient `D`.  Then:

1. `p <= eta` for that sampler: all but `eta` of its mass is on `T`;
2. every uniform efficient algorithm is at total variation distance at least
   `delta - eta` from `U` (Proposition C1), so `U` is not efficiently
   samplable to that accuracy;
3. for every efficient uniform one-sided test `V`,
   `beta_V - sigma_V <= eta + eps` (Proposition C3.2).

So, apart from `eta + eps`, none of the mass `delta` that `U` puts outside
`T` can be certified efficiently.  Such a sampler is exactly a
computationally indistinguishable sampler of identity words in a regime
where nontrivial relations are hard to find: the object asked for by the
decision question of `GOAL_SPEC.md`.

**Answer to C3.**

- Efficiency of the test for `T` is **not** needed for the first sentence of
  C2 or for C1.
- It **is** needed for the second sentence of C2: Proposition C3.4 is a
  model in which everything else holds and the conclusion fails.  The model
  is abstract (a triple `W ⊇ Omega ⊇ T` with oracle access); C1 to C4 use
  nothing about a library beyond such a triple, so no argument at that level
  of generality can remove the hypothesis.
- Replacement hypothesis: an efficient one-sided test with
  `beta - sigma` noticeable (Proposition C3.2); in particular an efficiently
  decidable superset `T+` of `T` with `U(W \ T+)` noticeable.
- **Unresolved:** whether a concrete succinct library, with `T` the support
  of an efficient sampler, realizes Proposition C3.5 with `delta - eta - eps`
  noticeable.  Assuming so is the statement "the sampler's output is
  pseudorandom" and is circular; assuming the opposite for every `T` would
  assert that the decision question has a negative answer.  Neither is
  claimed.
- For the declared-trivial sets of the run the hypothesis holds: reducibility
  by cancellation and commutation is decidable in `O(m^2)` symbol
  comparisons (Lemma T2), free reduction in `O(m)`, and the all-even test in
  `O(m log |S|)`.  For a general relator list `R`, "trivial in `<S | R>`" is
  a word problem and need not be efficiently decidable, and it need not
  coincide with "reducible to the empty word by length-nonincreasing
  moves"; then Proposition C3.2 with a decidable superset is the form to
  use.

## 4. C4: the dichotomy with explicit errors

**Theorem C4 (proved).**  Let `P` be the output law of a sampler with
correctness error `f`, `p = P(Omega \ T)`, `a = |P(T) - U(T)|`.  Let
`q >= 1`.

1. (Finder branch.)  `p >= delta - a - f`.  Among `q` independent outputs at
   least one is an identity word outside `T` with probability

   ```text
   1 - (1-p)^q  >=  1 - exp( -q (delta - a - f) )        if delta >= a + f.
   ```

2. (Negligible branch.)  If `Omega ∩ T` is nonempty,

   ```text
   TV(U, U_T) = delta,        TV(U^q, U_T^q) = 1 - (1-delta)^q <= q delta.
   ```

   Hence for every law `P'` and every distinguisher `D` on `q` samples,

   ```text
   | TV(P'^q, U^q) - TV(P'^q, U_T^q) | <= q delta,      | Adv^q_D against U  -  Adv^q_D against U_T | <= q delta,
   TV(P'^q, U^q) <= q TV(P', U_T) + q delta.
   ```

3. (`q`-sample form of the `T`-test.)  The distinguisher "some `w_i` is
   outside `T`" has advantage `|P(T)^q - (1-delta)^q|`.  If the sampler is
   exact-identity and `p <= eta <= delta`, this is at least

   ```text
   (1-eta)^q - (1-delta)^q  >=  1 - q eta - exp(-q delta).
   ```

*Proof.*  (1) Lemma C2.1; independence; `1-x <= e^-x`.  (2) `U_T^q` is the
uniform law on `(Omega ∩ T)^q ⊆ Omega^q`, and for uniform laws on nested
finite sets `A ⊆ B` the distance is `1 - |A|/|B|`; here
`|A|/|B| = (1-delta)^q`.  `1 - (1-delta)^q <= q delta` by Bernoulli.  The
remaining inequalities are the triangle inequality, the fact that an
advantage is bounded by total variation, and subadditivity of total
variation over products.  (3) Under `U^q` all `q` words are in `T` with
probability `(1-delta)^q`; under the sampler with probability `P(T)^q`, and
`P(T) = 1 - p` for an exact-identity sampler.  `(1-eta)^q >= 1 - q eta`,
`(1-delta)^q <= e^(-q delta)`.  ∎

**Dichotomy (proved, given Theorem C4).**  Fix a family of libraries, a
length `m(lambda)` and sets `T_lambda` **decidable in time `poly(lambda)`**.
Exactly one of the following holds.

- (I) `delta` is negligible.  Then for every polynomial `q`, `U^q` and
  `U_T^q` are at total variation distance at most `q delta`, which is
  negligible.  A sampler meets contract F for the comparison law `U` iff it
  meets it for `U_T`; a sampler within total variation `eps'` of `U_T` is
  within `eps' + delta` of `U`.  Sampling `U` is thereby reduced to sampling
  the uniform law on declared-trivial identity words.  When
  `T = Omega^Gamma_S(m;id)` for a model group `Gamma` of which the library
  is a marked quotient, `U_T = U^Gamma_S(m;id)` and `delta` is the distance
  of Theorem B6(5).
- (II) `delta` is not negligible: there are `c` and an infinite set `Lam`
  with `delta(lambda) >= lambda^-c` on `Lam`.  Then every sampler that meets
  contract F has `p >= delta - negl` (Theorem C2(1) with `eps = Adv^1_{D_T}`),
  hence `p >= lambda^-c / 2` for all large `lambda in Lam`; running it
  `lambda^(c+1)` times and returning the first word outside `T` gives an
  efficient uniform algorithm that wins FIND with probability at least
  `1 - exp(-lambda/2)` for all large `lambda in Lam`.  Equivalently: under
  FIND-HARD(eta) with `delta - eta` not negligible, no sampler meets
  contract F, and the distinguisher is `D_T`.

**What changes with `q` samples under the same fixed library.**

1. The comparison law is `U^q`.  "Negligible `delta`" must be read against
   `q`: the two laws `U^q`, `U_T^q` separate once `q delta` is of order 1,
   so (I) needs `delta` negligible, not merely small.
2. The finder's success is amplified from `p` to `1 - (1-p)^q`, and the
   `T`-test's advantage from `|p - delta|` to `|(1-p)^q - (1-delta)^q|`;
   with `q` of order `1/delta` samples a sampler with `p << delta` is
   distinguished with constant advantage.
3. FIND-HARD self-amplifies (Section 2), so `eta` can be taken negligible
   when `T` is decidable.
4. New tests exist that have no one-sample analogue: statistics of the
   *joint* behaviour of the nontrivial parts of several words (for example
   the number of distinct values `ev_Gamma(w_i) != 1` in a model group, or
   repeated parity vectors in the abelian model).  A sampler can match
   `P(T) = U(T)` exactly by mixing declared-trivial words with a small
   stock of nontrivial relations and still fail such a test.  Theorem C4
   does not cover these; they belong to the attack battery of unit U5.
5. Under contract F nothing else changes, because the sampler is public
   code and any party can produce samples.  Under contract K the samples are
   information: see Section 2.

**C4 as written.**  The statement in `u1/statements.md` omits the
hypothesis that `T` is efficiently recognizable.  Without it branch (II) is
false in the model of Proposition C3.4 (there `delta = 1/2`, a sampler is
indistinguishable from `U`, and it never outputs a word outside `T`).  With
the hypothesis it is the dichotomy above.

## 5. C5(i): the abelian model and Proposition A6

**Sources.**  `experiments/20261113-computational-moves/proofs/l0-abelian.md`
(Proposition A6, Lemmas A1, A3) and the audit
`reviews/20261114-audit/reconciliation-v1.md` with its R2 report
(`r2-abelian/report.md`, rows A1, A3, A6, A6c).  The audit accepted A6 as a
"scoped quantitative sampler reduction": correct identity outputs plus the
public parity test give success at least `1 - 2^n tau(m) - eps`, on average
over uniform `A`, useful only when that number is a meaningful success
level; "if correctness only holds with probability `1-f`, subtract `f` as
well"; "average joint indistinguishability of `(A,w)` suffices; a stronger
per-`A` advantage bound also suffices".  It rejected the unconditional
reading ("no efficient sampler of any kind"), Proposition A6' as a general
"factoring implies finder" claim, the scale claims attached to
`M = poly(n)`, and any reading for a fixed matrix.  Nothing below uses a
rejected item.

**Model** (as in `l0-abelian.md`, Section 0).  `G = F_2^n`; a library is a
matrix `A in F_2^{n x M}`; symbol `j in [M]` is translation by the column
`a_j`.  For a word `w in [M]^m`, `c(w) in F_2^M` is the parity vector of its
letter counts and `ev_A(w) = A c(w)`.  `m` is even.  `tau(m)` is the
fraction of words of `[M]^m` with `c(w) = 0`.
`lambda_y = 1 - 2 wt(y^T A)/M` for `y in F_2^n`, and
`theta_m(A) = sum_{y != 0} lambda_y^m >= 0`.  Audit-accepted inputs:
`|{w : c(w) = 0}| = tau(m) M^m` (A1) and
`|Omega_A(m;0)| = M^m (1 + theta_m(A)) / 2^n` (A3; valid for every `A`,
including rank-deficient ones).

**Instance of Statement C.**  For each `A`: library
`L_A = ([M], F_2^n, j -> a_j)`, `Omega_A = Omega_A(m;0)`, `U_A` uniform on
it, and

```text
T_ev = { w in [M]^m : c(w) = 0 }      (every symbol occurs an even number of times).
```

`T_ev` does not depend on `A`, is contained in `Omega_A` for every `A`, and
is decidable in time `O(m log M)`.

**Proposition C5.i (proved, given A1 and A3).**

1. `delta_A = U_A(W \ T_ev) = 1 - 2^n tau(m) / (1 + theta_m(A))`.  Hence
   `delta_A >= 1 - 2^n tau(m)`, with equality iff `theta_m(A) = 0`.
2. If `w in Omega_A \ T_ev`, then `c(w)` is a nonzero vector with
   `A c(w) = 0`, of Hamming weight at most `m` and congruent to `m` modulo
   2: a solution of the light-codeword search problem `LCS(n,M,m)` for `A`.
3. (C1.)  An algorithm whose output law `P_A` satisfies
   `TV(P_A, U_A) <= eps_A` yields such a codeword with probability at least
   `delta_A - eps_A >= 1 - 2^n tau(m) - eps_A`.
4. (C2.)  An algorithm with correctness error `f_A` and parity-test advantage
   `a_A = |P_A(T_ev) - U_A(T_ev)|` yields such a codeword with probability
   `p_A >= delta_A - a_A - f_A >= 1 - 2^n tau(m) - a_A - f_A`.
5. (Average over the library; this is A6 as accepted.)  Let `A` be uniform in
   `F_2^{n x M}` and let the algorithm receive `A`.  With
   `eps = | E_A P_A(T_ev) - E_A U_A(T_ev) |` (the advantage of the parity
   test against the joint law of `(A,w)`) and `f = E_A f_A`,

   ```text
   E_A[p_A] >= E_A[delta_A] - eps - f >= 1 - 2^n tau(m) - eps - f.
   ```

   Moreover
   `1 - 2^n tau(m) <= E_A[delta_A] <= (1 - tau(m)) / (1 + (2^n - 1) tau(m))`.

*Proof.*  (1) `U_A(T_ev) = tau(m) M^m / |Omega_A|`; insert A3; use
`theta_m(A) >= 0`.  (2) `A c(w) = ev_A(w) = 0`, `c(w) != 0` because
`w` is not in `T_ev`, and a word of length `m` has at most `m` letters with
odd count, their number being congruent to `m` modulo 2.  (3) Proposition
C1.  (4) Lemma C2.1.  (5) By Lemma C2.1 for each `A`,
`p_A >= delta_A - (P_A(T_ev) - U_A(T_ev)) - f_A`; take expectations and use
(1).  For the upper bound, `x -> 1/(1+x)` is convex on `x >= 0`, so
`E_A[1/(1+theta_m(A))] >= 1/(1 + E_A theta_m(A))`, and
`E_A theta_m(A) = (2^n - 1) tau(m)` (A3).  ∎

**Dictionary.**

| Statement C | Abelian instance | A6 as accepted |
| --- | --- | --- |
| library, contract | `L_A`; `A` uniform and public, no secret (K with `Setup` outputting only `pk = A`) | "receives the challenge `A`", "security quantified jointly over uniform `A`" |
| `T` | `T_ev`, decidable in `O(m log M)` | "the efficient test `[c(w) != 0]`" |
| `delta` | `delta_A = 1 - 2^n tau(m)/(1+theta_m(A))` | "mass of trivial words `2^n tau(m)/(1+theta_m(A)) <= 2^n tau(m)`" |
| FIND | output `w in Omega_A \ T_ev`; then `c(w)` solves `LCS(n,M,m)` | "yields a solution of `LCS(n,M,m)`" |
| `p >= delta - a - f` (Lemma C2.1) | per `A` | "success at least `1 - 2^n tau(m) - eps`", "subtract `f` as well" |
| averaging | `E_A` of the per-`A` inequality | "on average over `A`"; "average joint indistinguishability suffices" |
| FIND-HARD(eta) | average-case hardness of `LCS(n,M,m)` at success level `eta` | A6c: "only under a specified average-case LCS hardness assumption in parameters where `1 - 2^n tau(m) - eps` contradicts it" |

So A6 is not a separate argument: it is Lemma C2.1 for `T = T_ev`, the
inequality `delta_A >= 1 - 2^n tau(m)`, and an average.  The loss in the
second step is at most the gap between the two bounds in (5).

**Scope, as fixed by the audit.**  The statement is about the average over
uniform `A`.  It is vacuous when `2^n tau(m) + eps + f >= 1`.  It is not an
impossibility theorem: it obstructs a sampler only together with an
explicit average-case `LCS` hardness hypothesis whose success threshold is
below `1 - 2^n tau(m) - eps - f`; no such hypothesis is established here or
in the sources (**unresolved**).  For a fixed matrix the per-`A` inequality
(4) holds, but a hardness assumption for a fixed matrix must be uniform
(Section 2).

**Exact check (E5, abelian).**  `check_c_other.json`,
`C5i_abelian_instances`: for three matrices and all `m <= 8`, `|Omega_A|`
and `|T_ev|` by enumeration agree with A1, A3 and item (1), and every
identity word outside `T_ev` gives a nonzero codeword of weight at most `m`.
Example `n = 3`, `M = 6`, columns `001, 010, 100, 011, 101, 111`
(`d_min = 3`):

| `m` | `|Omega_A|` | `|T_ev|` | `delta_A` | `1 - 2^n tau(m)` |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 6 | 6 | 0 | `-1/3` |
| 4 | 168 | 96 | `3/7` | `11/27` |
| 6 | 5856 | 2256 | `75/122` | `149/243` |
| 8 | 210048 | 64896 | `378/547` | `1511/2187` |

`C5i_abelian_average_over_all_matrices`: enumeration of all matrices for five
parameter sets confirms (5) exactly; for example `(n,M,m) = (2,5,6)`:
`E_A delta_A = 0.73098`, lower bound `0.69152`, upper bound `0.74948`.

## 6. C5(ii): transpositions, `T` = reducible words

### 6.1 Definitions

`N >= 2`.  The alphabet is `T_N`, `M = C(N,2)`.  Two letters *commute* if
they are disjoint as 2-subsets of `[N]`; a letter does not commute with
itself.  Moves on words:

```text
(D)  delete two adjacent equal letters:        u t t v  ->  u v
(C)  exchange two adjacent commuting letters:  u s t v  ->  u t s v     (s, t disjoint).
```

`T(N,m)` is the set of words of `T_N^m` that can be brought to the empty
word by finitely many moves (D) and (C).  For even `m`,

```text
delta(N,m) = 1 - |T(N,m)| / |Omega(N,m)|.
```

(`T(N,m) ⊆ Omega(N,m)` by Lemma T5.)  For odd `m`, `Omega(N,m)` is empty and
`U(N,m)`, `delta(N,m)` are undefined.

Lemmas T1 to T3 hold for any alphabet `Sigma` with a symmetric irreflexive
relation `I` ("commute"); `T` denotes the set of words reducible to the
empty word by (D) and (C), and `W(Sigma,I) = < Sigma | a^2 (a in Sigma),
(ab)^2 ((a,b) in I) >` is the associated right-angled Coxeter group.

### 6.2 Structure of `T`

For a word `w = w_1 ... w_k`, a *valid matching* is a fixed-point-free
involution `mu` of the positions `{1,...,k}` such that

- (V1) `w_i = w_{mu(i)}` for all `i`;
- (V2) whenever two pairs `{i, mu(i)}` and `{j, mu(j)}` *cross* (exactly one
  of `j, mu(j)` lies strictly between `i` and `mu(i)`), the letters `w_i`
  and `w_j` commute.

Crossing is symmetric in the two pairs.

**Lemma T1 (matching criterion; proved).**  A word is in `T` if and only if
it has a valid matching.

*Proof.*  "If", by induction on `k`.  Let `{i,j}`, `i < j`, be a matched pair
with `j - i` minimal, and `a = w_i = w_j`.  For `i < l < j` the partner
`mu(l)` is outside `[i,j]` (otherwise `{l, mu(l)}` would have smaller span),
so `{l, mu(l)}` crosses `{i,j}` and `w_l` commutes with `a`.  Move the letter
at position `j` to position `i+1` by `j-i-1` moves (C) and delete the two
adjacent letters `a` by (D).  The result is `w` with positions `i, j`
removed; the relative order of the other positions is unchanged, so `mu`
restricted to them is a valid matching, and the induction hypothesis
applies.

"Only if", by induction on the number of moves in a reduction of `w` to the
empty word.  With no move, `w` is empty.  Otherwise let `w -> w'` be the
first move; `w'` has a valid matching `mu'`.  If the move is (D) at
positions `p, p+1`: add the pair `{p, p+1}` to the matching transported
from `w'`.  (V1) holds; no position lies strictly between `p` and `p+1`,
and `p, p+1` are either both or neither strictly between the two ends of
any other pair, so the new pair crosses nothing; crossings among old pairs
are unchanged.  If the move is (C), exchanging commuting letters `a, b` at
positions `p, p+1`: transport `mu'` by the transposition of positions
`p, p+1`.  (V1) holds.  Two pairs that cross in `w` either cross in `w'`,
and then their letters commute, or their crossing status differs between
`w` and `w'`; the latter requires that the relative order of two of their
four endpoints changed, so one pair contains `p`, the other `p+1`, and
their letters are `a` and `b`, which commute.  ∎

**Lemma T2 (closure, group, algorithm; proved).**

1. `T` is closed under (C), under insertion of two adjacent equal letters,
   and under (D).
2. `T` is exactly the set of words representing the identity of
   `W(Sigma,I)`.
3. Call a word *irreducible* if it has no two equal letters at positions
   `i < j` such that every letter strictly between them commutes with them.
   The following procedure decides membership in `T` with `O(k^2)` letter
   comparisons: start with the empty word `x`; for each letter `t` of `w` in
   order, if `x` contains an occurrence of `t` such that all later letters
   of `x` commute with `t`, delete that occurrence; otherwise append `t` to
   `x`.  Then `w in T` iff the final `x` is empty.  Throughout, `x` is
   irreducible and is obtained from the processed prefix of `w` by moves
   (C), (D).

*Proof.*  (1) If `w'` arises from `w in T` by (C), then `w' -> w` is also a
move (C), so `w'` reduces to the empty word.  If `w'` arises by inserting
`aa`, then `w' -> w` is a move (D).  Closure under (D): let
`w = u a a v in T` with the two letters `a` at positions `p, p+1`, and let
`mu` be a valid matching (Lemma T1).  If `mu(p) = p+1`, restrict `mu`.
Otherwise put `q = mu(p)`, `q' = mu(p+1)`; these are distinct, different
from `p, p+1`, and carry the letter `a`.  Define `mu*` on the positions
other than `p, p+1` by `mu*(q) = q'` and `mu* = mu` elsewhere.  (V1) holds.
For (V2), only the new pair `{q,q'}` against an old pair `{c,d}` (disjoint
from `{p,p+1,q,q'}`) needs proof.  For a position `z` not in
`{p,p+1,q,q'}` and positions `x != y` write `[z between x,y]` for the
indicator that `z` lies strictly between them; it equals
`[z < x] + [z < y]` modulo 2.  Since `p, p+1` are adjacent and `z` is
neither, `[z < p] = [z < p+1]`.  Hence, modulo 2,

```text
[z between q,q'] = [z < q] + [z < q'] = [z between p,q] + [z between p+1,q'].
```

Suppose `{c,d}` crosses `{q,q'}` and `w_c` does not commute with `a`.  By
(V2) for `mu`, `{c,d}` crosses neither `{p,q}` nor `{p+1,q'}`, so
`[c between p,q] + [d between p,q]` and
`[c between p+1,q'] + [d between p+1,q']` are even; adding,
`[c between q,q'] + [d between q,q']` is even, contradicting that exactly
one of `c, d` lies between `q` and `q'`.  So `w_c` commutes with `a`, and
`mu*` is a valid matching of `uv`.  By Lemma T1, `uv in T`.

(2) Let `≈` be the equivalence relation on words generated by (C), (D) and
insertion of `aa`.  It is a congruence, and the quotient monoid is a group
generated by `Sigma` in which `a^2 = 1` and `ab = ba` for `(a,b) in I`; since
`(ab)^2 = 1` is equivalent to `ab = ba` when `a^2 = b^2 = 1`, this group is
`W(Sigma,I)` and a word represents the identity iff it is `≈` the empty
word.  By (1), `T` is a union of `≈`-classes; it contains the empty word, so
it contains its class; and every word of `T` is `≈` the empty word.

(3) Invariant: `x` is irreducible, and `x` is obtained from the processed
prefix by (C), (D).  When `t` is appended to an irreducible `x`, a pair
violating irreducibility in `xt` must involve the last position, so it
consists of the last position and an occurrence of `t` in `x` after which
all letters commute with `t`; there is at most one such occurrence, since
`t` does not commute with itself.  If there is none, `xt` is irreducible.
If there is one, at position `i`, then `xt` is transformed by (C) and (D)
into `x` with position `i` deleted; call it `x'`.  `x'` is irreducible: a
violating pair `j < l` of `x'` with letter `b` is a pair of positions of `x`,
and if `i` lies between them then `t` commutes with the letter at `l`, which
is `b`, so the pair already violates irreducibility of `x`.  At the end `w`
is `≈ x`.  If `x` is empty, `w in T`.  If `x` is nonempty, `x` is not in
`T`: a word of `T` of positive length has a valid matching, and its pair of
minimal span violates irreducibility (proof of Lemma T1).  By (1),
`w` is not in `T`.  ∎

**Lemma T3 (point stacks; proved; used only by the scripts).**  Let
`Sigma = T_N`.  For a word `x` and `j in [N]` let `pi_j(x)` be the
subsequence of the letters of `x` that move `j`.

1. Two words are related by moves (C) iff they have the same `pi_j` for all
   `j`.
2. Two irreducible words representing the same element of
   `W_N = W(T_N, disjointness)` are related by moves (C).
3. Hence `w -> (pi_j(x_w))_j`, with `x_w` the output of the procedure of
   Lemma T2(3), is a complete invariant of the element of `W_N` represented
   by `w`.  Appending the letter `t = (i j)` changes it as follows: if the
   last entries of `pi_i` and `pi_j` are both `t`, remove them; otherwise
   append `t` to both.

*Proof.*  (1) A move (C) exchanges letters that never occur in a common
`pi_j`.  Conversely let `x, y` have equal projections; they have the same
length.  Let `a = x_1` and let `y_r` be the first occurrence of `a` in `y`.
If some `y_s`, `s < r`, did not commute with `a`, it would share a point `j`
with `a`, and `pi_j(y)` would begin with a letter other than `a` while
`pi_j(x)` begins with `a`.  So `a` can be moved to the front of `y` by moves
(C); remove the first letters and use induction.  (2) Let `x, y` be
irreducible and `≈`.  Then `x y^R` (`y^R` the reversed word) is `≈` the empty
word, hence in `T`.  If `x y^R` is nonempty, the pair of minimal span in a
valid matching has all intermediate letters commuting with its letter `a`;
it lies neither inside `x` nor inside `y^R` (both irreducible), so `a`
commutes with all later letters of `x` and all later letters of `y`: by
moves (C), `x` becomes `x' a` and `y` becomes `y' a`, where `x', y'` are
irreducible (as in Lemma T2(3)) and `x' ≈ y'`.  Induct on `|x| + |y|`.
(3) By (1), (2) and Lemma T2(3): the occurrence of `t` to be deleted is
followed only by letters disjoint from `t` iff it is the last letter moving
`i` and the last letter moving `j`.  ∎

### 6.3 Components and connected counts

For `w in T_N^m` the *support graph* has vertex set `[N]` and one edge per
letter.  A *component* of `w` is a connected component with at least one
edge; it has a vertex set `V` and a set `P` of positions; `w|P` is the
subword on `P`, a word over the transpositions of `V`.

**Lemma T4 (proved).**

1. `w in Omega(N,m)` iff every `w|P` has product the identity.
2. `w in T(N,m)` iff every `w|P` is in `T`.
3. Let `c(v,k)` be the number of words of length `k` over the transpositions
   of `[v]` with product the identity and connected support graph on all of
   `[v]` (`v >= 2`), `c_T(v,k)` the number of those in `T`, and
   `b(v,k) = c(v,k) - c_T(v,k)`.  Then `c(v,k) = 0` unless `k` is even and
   `k >= 2(v-1)`; `c(2,k) = c_T(2,k) = 1` for even `k >= 2`;
   `c(3,4) = 24`, `c_T(3,4) = 12`, `b(3,4) = 12`; and
   `c(v,k) <= C(v,2)^(k-1)`.

*Proof.*  (1) Letters of different components are disjoint and commute in
`S_N`, so the product of `w` is the product over components of the products
of the `w|P`, which act on disjoint sets `V`.  (2) "If": the union of valid
matchings of the `w|P` is a valid matching of `w`, because crossing pairs
from different components carry disjoint letters.  "Only if": a valid
matching pairs equal letters, hence positions of the same component, and
its restriction to `P` is valid.  (3) Parity: the sign of a product of `k`
transpositions is `(-1)^k`.  Lower bound: let `sigma_i = t_1 ... t_i` and
let `Gamma_i` be the graph with edges `t_1,...,t_i`.  Multiplying a
permutation by `(a b)` lowers its number of cycles by one if `a, b` are in
different cycles and raises it by one otherwise; `sigma_0 = sigma_k = id`,
so exactly `k/2` steps lower it.  Each cycle of `sigma_{i-1}` lies in a
component of `Gamma_{i-1}`, so a step whose edge joins two components of
`Gamma_{i-1}` is a lowering step; there are exactly `v-1` such steps.
Hence `k/2 >= v-1`.  `v = 2`: the only word is `t^k`.  `v = 3`, `k = 4`: let
`x,y,z` be the three transpositions.  Words with exactly two distinct
letters `x,y` and product the identity are `xxyy, yyxx, xyyx, yxxy` (the
words `xyxy, yxyx` equal `(xy)^2 != id`, and counts `(3,1)` give `xy`): 4 for
each of the 3 pairs, all in `T`.  Words with all three letters contain one
letter twice, say `x`; among the 12 arrangements of `x,x,y,z` exactly
`xyxz, xzxy, yxzx, zxyx` are the identity (`xyx = z`): 4 for each of the 3
choices of `x`, none in `T` because `y` occurs once.  The last bound: the
first `k-1` letters determine the last.  ∎

**Lemma T5 (proved).**  `A(N,m) ⊆ T(N,m) ⊆ Omega(N,m)`.  Every letter occurs
an even number of times in a word of `T`.  For `N >= m`,
`|A(N,m)| = (m-1)!! N! / ((N-m)! 2^(m/2))`.  Consequently

```text
delta(N,m) <= TV( U(N,m), D(N,m) ) = 1 - |A(N,m)| / |Omega(N,m)|        (N >= m, m even).
```

*Proof.*  Transpositions are involutions and disjoint ones commute, so moves
(C), (D) preserve the product: `T ⊆ Omega`.  They preserve the parity of
each letter count.  For `w in A(N,m)`, matching the two occurrences of each
letter is a valid matching (crossing pairs carry distinct disjoint
letters).  Counting `A(N,m)`: choose the perfect matching of positions
formed by equal letters (`(m-1)!!` ways) and an ordered list of `m/2`
pairwise disjoint transpositions for the pairs in order of first occurrence
(`N!/((N-m)! 2^(m/2))` ways); the word determines both.  `D` is uniform on
`A ⊆ Omega`, so `TV(U,D) = 1 - |A|/|Omega| >= 1 - |T|/|Omega|`.  ∎

### 6.4 Counting bounds

Fix `N >= 2`.  For `k >= 1` put

```text
g(k)   = sum_{v >= 2} C(N,v) c(v,k),          bad(k) = sum_{v >= 3} C(N,v) b(v,k),
A_j    = sum over set partitions pi of {1,...,j} of  prod_{blocks b of pi} g(|b|)       (A_0 = 1),
G_j    = sum_{k = 4, k even}^{j} (j/M)^(k/2) g(k) / k!.
```

`g(k) = bad(k) = 0` for odd `k`, `g(2) = M`, `bad(2) = 0`,
`g(4) = M + 24 C(N,3)`, `bad(4) = 12 C(N,3)`.  `G_j <= G_m` for `j <= m`.

**Lemma T6 (upper bound for `|Omega|`; proved).**  For even `j >= 0`,

```text
|Omega(N,j)| <= A_j <= (j-1)!! M^(j/2) exp(G_j).
```

*Proof.*  First inequality.  By Lemma T4(1) a word of `Omega(N,j)` determines
the set partition of its positions into the sets `P` of its components and,
for each block, a vertex set `V ⊆ [N]` and a connected identity word on `V`
of length `|P|`; the word is recovered from these data.  The number of
choices for a block of size `k` is `g(k)`.  (Dropping the condition that the
sets `V` are disjoint only enlarges the count.)

Second inequality.  Only partitions into blocks of even size contribute.
Let `X` be the union of the blocks of size at least 4 and `k = |X|`.  The
blocks of size 2 form a perfect matching of the other `j-k` positions,
with weight `M^((j-k)/2)`.  So

```text
A_j = sum_{k even} C(j,k) (j-k-1)!! M^((j-k)/2) a_k,
a_k = sum over set partitions of {1,...,k} into blocks of size >= 4 of prod g(|b|).
```

Grouping such partitions by their number `i` of blocks and ordering the
blocks,
`a_k / k! = sum_i (1/i!) sum_{k_1+...+k_i = k, k_l >= 4} prod_l g(k_l)/k_l!`,
which is the coefficient of `z^k` in `exp(Gser(z))`,
`Gser(z) = sum_{k >= 4} g(k) z^k / k!`.  Next,

```text
C(j,k) (j-k-1)!! / (j-1)!! = j (j-2) ... (j-k+2) / k!  <=  j^(k/2) / k!,
```

because `(j-1)!!/(j-k-1)!! = (j-1)(j-3)...(j-k+1)` cancels the odd-indexed
factors of `j(j-1)...(j-k+1)`.  Therefore

```text
A_j / ((j-1)!! M^(j/2)) <= sum_{k <= j} (j/M)^(k/2) [z^k] exp(Gser(z)) <= exp( Gser_j( sqrt(j/M) ) ) = exp(G_j),
```

where `Gser_j` is `Gser` truncated at degree `j`: the coefficients of
`exp(Gser)` up to degree `j` depend only on `g(k)`, `k <= j`, and all
coefficients are nonnegative.  ∎

**Lemma T7 (upper bound for `|Omega \ T|`; proved).**  For even `m >= 2`,

```text
|Omega(N,m) \ T(N,m)| <= sum_{k = 4, k even}^{m} C(m,k) bad(k) A_{m-k}
                      <= (m-1)!! M^(m/2) exp(G_m) [ m(m-2)(N-2) / (3N(N-1)) + E6 ],
E6 = sum_{k = 6, k even}^{m} (m/M)^(k/2) bad(k) / k!.
```

*Proof.*  By Lemma T4(2) a word of `Omega \ T` has a component whose subword
is not in `T`; take the one containing the smallest position among these.
Its subword is one of `bad(k)`-many choices for a given position set of size
`k` (`k >= 4`, since `b(2,k) = 0` and `c(v,2) = 0` for `v >= 3`).  The
remaining letters form an identity word of length `m-k` (Lemma T4(1)), one
of at most `A_{m-k}` by Lemma T6.  The data determine the word.  For the
second line use Lemma T6, `G_{m-k} <= G_m`, and the identity for
`C(m,k)(m-k-1)!!/(m-1)!!` from the proof of Lemma T6; the term `k = 4` is
`(m(m-2)/24) M^-2 12 C(N,3) = m(m-2)(N-2)/(3N(N-1))`.  ∎

**Lemma T8 (lower bound for `|Omega \ T|`; proved).**  For even `m >= 4` and
`N >= m-1`,

```text
|Omega(N,m) \ T(N,m)| >= 8 C(m,4) (m-5)!! N! / ( (N-m+1)! 2^(m/2) ).
```

*Proof.*  Choose 4 positions, 3 points, one of the 12 words of
`Omega(3,4) \ T` on these points (Lemma T4(3)) for the chosen positions, and
a word of `A(N-3, m-4)` on the remaining points and positions.  The result
is an identity word (Lemma T4(1)) containing a letter that occurs exactly
once, so it is not in `T` (Lemma T5); different choices give different
words.  The count is
`C(m,4) 12 C(N,3) (m-5)!! (N-3)! / ((N-m+1)! 2^((m-4)/2))`.  ∎

**Lemma T9 (tail; proved).**  Let `m >= 4` be even and `N >= 16 m^2`.  Then

```text
E6 <= E6c := sum_{k=6, k even}^{m} (m/M)^(k/2) (1/k!) sum_{v=3}^{k/2+1} C(N,v) C(v,2)^(k-1) <= 14.4 m^3 N / (N-1)^3,
G_m <= m^2 / N.
```

*Proof.*  `E6 <= E6c` by `b(v,k) <= c(v,k) <= C(v,2)^(k-1)` and
`c(v,k) = 0` for `v > k/2+1` (Lemma T4(3)).

Fix `k = 2j` with `3 <= j <= m/2`, and put
`t(v) = N^v C(v,2)^(k-1)/v!` for `3 <= v <= j+1`.  Then
`t(v+1)/t(v) = N ((v+1)/(v-1))^(k-1)/(v+1) >= N/(j+1) >= 2`, because
`N >= m+2 >= 2(j+1)`.  So `sum_v C(N,v) C(v,2)^(k-1) <= sum_v t(v) <= 2 t(j+1)`,
and with `(m/M)^j N^(j+1) = N (2m/(N-1))^j`,

```text
k-th term of E6c  <=  Ebar_j := 2N (2m/(N-1))^j alpha_j,        alpha_j = (j(j+1)/2)^(2j-1) / ( (2j)! (j+1)! ).
```

`alpha_3 = 6^5/(720*24) = 0.45`, so `Ebar_3 = 7.2 m^3 N/(N-1)^3`.  For `j >= 3`,

```text
alpha_{j+1}/alpha_j = (1 + 2/j)^(2j-1) (j+1)(j+2) / (8(2j+1)) <= e^4 (4/7) (j+2)/8 <= 3.9 (j+2),
```

using `(2j-1) ln(1+2/j) < 4`, `(j+1)/(2j+1) <= 4/7` and `e^4 < 54.6`.  If
`j+1 <= m/2` then `m >= 8` and `j+2 <= m/2+1 <= 5m/8`, so

```text
Ebar_{j+1}/Ebar_j <= (2m/(N-1)) 3.9 (5m/8) = 4.875 m^2/(N-1) <= 1/2,
```

since `N-1 >= 16m^2 - 1 >= 9.75 m^2`.  Summing the geometric series,
`E6c <= 2 Ebar_3 = 14.4 m^3 N/(N-1)^3`.

For `G_m` split `g(k) = M + sum_{v >= 3} C(N,v) c(v,k)`.  With
`z = m/M <= 1`: `sum_{j >= 2} M z^j/(2j)! <= M (z^2/24)/(1 - z/30)
<= (30/29) m^2/(24 M) = (5/58) m^2/(N(N-1))`, because
`(2j+2)!/(2j)! >= 30` for `j >= 2`.  The term `k = 4`, `v = 3` is
`(m/M)^2 C(N,3) = 2m^2(N-2)/(3N(N-1)) <= 2m^2/(3N)`.  The terms `k >= 6`,
`v >= 3` sum to at most `E6c`.  Hence, using `N >= 256`, and `m >= 6` when
`E6c != 0`,

```text
G_m <= (m^2/N) [ (5/58)/(N-1) + 2/3 + 14.4 (m/N) (N/(N-1))^3 ] <= (m^2/N) [ 0.001 + 0.667 + 0.152 ] <= m^2/N,
```

where `m/N <= 1/(16m) <= 1/96` and `(N/(N-1))^3 <= (256/255)^3 < 1.012`.  ∎

(The two inequalities of Lemma T9 are also verified exactly, with the crude
majorant `E6c`, for all even `m <= 60` and five values of `N >= 16m^2`:
`check_c_transp.json`, `F_tail_lemma`; the largest ratios are 0.27 and
0.71.)

### 6.5 The theorem

**Theorem T10 (proved).**  Let `m >= 4` be even and `N >= 16 m^2`.  Then

```text
(a)   |Omega(N,m)| <= (m-1)!! M^(m/2) exp(m^2/N),
(b)   (m(m-2)/(3N)) (1 - 2m^2/N)  <=  delta(N,m)  <=  (m(m-2)/(3N)) (1 + 14 m^2/N),
(c)   delta(N,m) <= TV( U(N,m), D(N,m) ) <= 3m^2/(2N).
```

In particular `(7/24) m(m-2)/N <= delta(N,m) <= (5/8) m(m-2)/N` in this
range, and for every fixed even `m >= 4`

```text
lim_{N -> infinity} N delta(N,m) = m(m-2)/3.
```

*Proof.*  Put `x = m^2/N <= 1/16` and
`rho = |A(N,m)| / ((m-1)!! M^(m/2)) = N!/((N-m)! (N(N-1))^(m/2))`.  Then
`rho >= prod_{i<m} (1 - i/N) >= 1 - m(m-1)/(2N) >= 1 - x/2`.

(a) Lemma T6 and Lemma T9.

(c) The first inequality is Lemma T5.  By (a),
`|A|/|Omega| >= rho e^(-x) >= (1 - x/2)(1 - x) >= 1 - 3x/2`.

(b), lower bound.  By Lemma T8 and (a),

```text
delta >= (m(m-2)/3) [ N(N-1)...(N-m+2) / (N(N-1))^(m/2) ] e^(-x),
```

using `8 C(m,4) (m-5)!!/(m-1)!! = m(m-2)/3`.  The bracket equals
`(1/N) prod_{i=2}^{m-2} (N-i) / ( N^(m/2-2) (N-1)^(m/2-1) )`, a ratio of
`m-3` factors over `m-3` factors each at most `N`, hence at least
`(1/N) prod_{i=2}^{m-2} (1 - i/N) >= (1/N)(1 - x/2)`.  So
`delta >= (m(m-2)/(3N)) (1 - x/2)(1 - x) >= (m(m-2)/(3N)) (1 - 3x/2)`.

(b), upper bound.  `delta <= |Omega \ T| / |A|`, so by Lemmas T7 and T9,

```text
delta <= e^x [ m(m-2)/(3N) + E6 ] / (1 - x/2),      E6 <= 14.4 m^3 N/(N-1)^3,   E6 = 0 if m = 4.
```

For `m >= 6`: `E6 / (m(m-2)/(3N)) <= 43.2 (m^2/N) (N/(N-1))^3/(m-2)
<= 10.93 x`.  The function `h(x) = e^x (1 + 10.93 x)/(1 - x/2)` has
nonnegative Taylor coefficients, so `(h(x)-1)/x` is nondecreasing, and
`h(1/16) < 1.85`; hence `h(x) <= 1 + 13.6 x` on `[0, 1/16]`.

The limit follows from (b).  ∎

**Corollary T11 (proved; comparison with Statement A).**  For even
`m >= 4` and `N >= 16m^2`:

1. `delta(N,m) <= TV(U(N,m), D(N,m)) <= 3m^2/(2N)`.  This is the shape asked
   for in A2 with `C = 3/2`, `c = 1/16`; it was obtained here independently
   of the author of Statement A.
2. `lim_N N TV(U(N,m), D(N,m)) = 2m(m-2)/3` for fixed even `m >= 4`: twice
   the limit for `delta`.  Reason: to first order `Omega \ A` consists of
   the words with one component on 3 points and 4 positions and all other
   letters in disjoint pairs; of the 24 connected identity words on 3
   points, 12 are reducible and 12 are not.

   *Proof.*  Lower bound: the construction of Lemma T8, with all
   `c(3,4) = 24` words on the three chosen points instead of 12, gives
   `16 C(m,4) (m-5)!! N!/((N-m+1)! 2^(m/2))` words of `Omega \ A` (each
   contains two distinct letters that are not disjoint).  As in the proof of
   Theorem T10(b), `TV(U,D) = |Omega \ A|/|Omega| >= (2m(m-2)/(3N))(1 - 3x/2)`
   for `N >= 16m^2`.  Upper bound: a word of `Omega` all of whose components
   have exactly 2 positions is in `A`; so the injection in the proof of
   Lemma T6 maps `Omega \ A` into the data with at least one block of size
   at least 4, and

   ```text
   |Omega \ A| <= A_m - (m-1)!! M^(m/2) = (m-1)!! M^(m/2) sum_{k=4, k even}^{m} m(m-2)...(m-k+2) M^(-k/2) a_k / k!.
   ```

   The term `k = 4` is
   `m(m-2) g(4)/(24 M^2) = 2m(m-2)(N-2)/(3N(N-1)) + m(m-2)/(12 N(N-1))`.  For
   fixed `m` the terms with `k >= 6` are `O(N^-2)`: `a_k` is a sum of
   products `g(k_1) ... g(k_i)` with `k_1 + ... + k_i = k` and all
   `k_l >= 4`, and `g(k') = O(N^(k'/2+1))` because `c(v,k') = 0` for
   `v > k'/2+1`; so each product is `O(N^(k/2+i))` with `i <= k/4`, and
   `M^(-k/2) a_k = O(N^(-k/2+i))`.  For `k = 6` only `i = 1` occurs, giving
   `O(N^-2)`; for `k >= 8`, `-k/2 + i <= -k/4 <= -2`.  Divide by
   `|A| = (m-1)!! M^(m/2) rho` with `rho -> 1`.  ∎

3. The law `U_T` (uniform on `T(N,m)`) is within `delta` of `U`, which is
   asymptotically half the distance of `D`.  `D` is exactly samplable;
   whether `U_T` is, is not needed and not addressed.

**Consequence for the dichotomy.**  With `N = 2^lambda` and
`m = poly(lambda)`, `N >= 16m^2` for all large `lambda` and
`delta(N,m) <= (5/8) m^2 2^(-lambda)` is negligible: the
transposition library is in branch (I) of Section 4.  Identity words outside
`T` exist (already at `m = 4`) and are trivial to find, but carry negligible
mass.

### 6.6 Exact values (E5)

Command (commit `4e5bd9e`, Python 3.14.4, standard library, no randomness,
about 145 s, peak memory 0.9 GiB):

```sh
python3 -B check_c_transp.py --out check_c_transp.json
```

`delta(N,m)`, exact rationals in the JSON (`E_grid`), six decimals here:

| `N \ m` | 4 | 6 | 8 | 10 | 12 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0.444444 | 0.641975 | 0.751715 | 0.819997 | 0.865518 |
| 4 | 0.400000 | 0.731707 | 0.878082 | 0.941786 | 0.971105 |
| 5 | 0.352941 | 0.701822 | 0.887596 | 0.959478 | 0.985163 |
| 6 | 0.313725 | 0.660444 | 0.869526 | 0.957323 | 0.986981 |
| 7 | 0.281690 | 0.619083 | 0.844277 | 0.948062 | 0.984934 |
| 8 | 0.255319 | 0.580457 | 0.816410 | 0.935287 | 0.980800 |
| 9 | 0.233333 | 0.545196 | 0.787795 | 0.920241 | 0.975101 |
| 10 | 0.214765 | 0.513269 | 0.759396 | 0.903636 | 0.968052 |
| 11 | 0.198895 | 0.484423 | 0.731749 | 0.885980 | 0.959807 |
| 12 | 0.185185 | 0.458345 | 0.705148 | 0.867666 | 0.950514 |

`delta(N,2) = 0` for all `N`.  Selected exact values:
`delta(3,4) = 12/27 = 4/9`, `delta(4,4) = 48/120 = 2/5`,
`delta(4,6) = 2880/3936 = 30/41`, `delta(5,6) = 732/1043`,
`delta(12,12) = 499099682980/525084096621`.  Closed form for `m = 4`
(checked for `N < 60`):
`|Omega(N,4) \ T| = 2N(N-1)(N-2)`, `|T(N,4)| = 2M^2 - M + M C(N-2,2)`.

Large `N` (same script, `E_large_N`; the inequalities of Theorem T10 and
Lemmas T6 to T9 are asserted exactly at each point):

| `m` | `N` | `N delta` | `m(m-2)/3` | ratio | `delta / TV(U,D)` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 256 | 2.64255 | 2.66667 | 0.99096 | 0.49975 |
| 6 | 576 | 7.93457 | 8 | 0.99182 | 0.50186 |
| 8 | 1024 | 15.86836 | 16 | 0.99177 | 0.50281 |
| 10 | 1600 | 26.44229 | 26.66667 | 0.99159 | 0.50334 |
| 12 | 2304 | 39.65583 | 40 | 0.99140 | 0.50368 |
| 12 | `10^6` | 39.99920 | 40 | 0.99998 | 0.50001 |

Connected counts `c(v,k)` and `c_T(v,k)` (`D_connected_counts`):

| `v` | `k=4` | `k=6` | `k=8` | `k=10` | `k=12` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 24 / 12 | 240 / 84 | 2184 / 540 | 19680 / 3540 | 177144 / 23820 |
| 4 | | 2880 / 624 | 131040 / 14544 | 4959360 / 277680 | 180686880 / 5140176 |
| 5 | | | 1008000 / 87120 | 142732800 / 4983120 | 15800400000 / 216434160 |
| 6 | | | | 783820800 / 25748640 | 275425920000 / 3014117280 |
| 7 | | | | | 1150082841600 / 13900703040 |

How the numbers were obtained, and what was cross-checked:

- `|Omega(N,m)|`, `N <= 12`: walk on cycle types, and independently the
  content formula `sum_lambda (f^lambda)^2 c(lambda)^m / N!`; both agree,
  and reproduce 27, 120, 3936.
- `|T(N,m)|`, `N <= 7`: number of closed walks of length `m` in `W_N`, as
  `sum_g a_{m/2}(g)^2` with the point-stack normal form of Lemma T3.
- Larger `N`: by Lemma T4 both `Omega` and `T` satisfy
  `|X(N,m)| = sum_V C(N,V) s_X(V,m)`, with `s_X(V,m)` the number of words in
  which every point of `[V]` is moved, and
  `sum_{V,m} s_X(V,m) x^V z^m/(V! m!) = exp( sum_{v,k} c_X(v,k) x^v z^k/(v! k!) )`.
  The script takes the logarithm for `V <= 7` and exponentiates to
  `V <= 12`.  Checks: the resulting `|Omega(N,m)|` equals the direct count
  for all `N <= 12`, `m <= 12`; the resulting `|T(N,m)|` equals a direct
  count in `W_8` (`m <= 10`) and `W_9` (`m <= 8`); `c(v,2v-2)` equals
  `(2v-2)! v^(v-3)` for `v <= 7` (Hurwitz's count, used only as a
  regression).
- Brute force over all words for `(N,m)` in
  `{(2,2),(2,4),(2,6),(3,2..6),(3,8),(4,2),(4,4),(4,5),(4,6),(5,4),(5,6),(6,4)}`:
  four procedures for membership in `T` agree on every word (point stacks;
  the algorithm of Lemma T2(3); search for a valid matching; and, for the
  smaller cases, exhaustive search over all sequences of moves (C), (D)),
  and no word of `T` fails to be an identity word.

### 6.7 Boundary cases and what is not proved

- `m` odd: `Omega(N,m)` is empty; `U`, `delta` undefined.
- `m = 0`: `Omega = T = {empty word}`, `delta = 0`.  `m = 2`:
  `Omega = T = {tt}`, `delta = 0`.
- `N = 2`: one letter; `Omega = T = {t^m}`, `delta = 0`.
- `N = 3`: no two letters commute; `T` is the set of words that reduce by
  (D) alone, the identity words of `Z/2 * Z/2 * Z/2`.
- `N < m`: no restriction in Lemmas T1 to T7; Lemma T8 needs `N >= m-1`;
  Theorem T10 needs `N >= 16m^2`.
- **Not proved:** any bound for `N < 16m^2` beyond Lemmas T5 to T8, which
  hold for all `N`.  On the grid `delta(N,m)` increases with `m` for each
  `N >= 3` and tends towards 1 (**empirical**).  The constant 16 and the
  constants 2 and 14 in Theorem T10 are not optimized.

## 7. C5(iii): two matrices and their inverses

### 7.1 Setting

`G` is a group and `g_1, g_2 in G`.  The library has four symbols
`S = {a, b, A, B}` with `phi(a) = g_1`, `phi(b) = g_2`,
`phi(A) = g_1^-1`, `phi(B) = g_2^-1`.  The *bar* involution exchanges
`a <-> A` and `b <-> B`, so `phi(bar s) = phi(s)^-1`.  A word is *reduced*
if it contains no factor `s (bar s)`.  *Free reduction* deletes such factors
until none is left; the result `red(w)` does not depend on the order of
deletions (uniqueness of reduced words in the free group `F(a,b)`; textbook
fact) and is computed in `O(m)` steps with a stack.  The *formal inverse*
`u^-` of a word reverses it and bars every letter.

```text
T_m = { w in S^m : red(w) is empty }          (freely trivial words).
```

`T_m ⊆ Omega_S(m;id)`.  `T_m` is the identity-word set of the model library
`(S, F(a,b))`, of which `(S,G,phi)` is a marked quotient (Theorem B6).
`t_m = |T_m|` is the number of closed walks of length `m` at a vertex of the
4-regular tree: `1, 0, 4, 0, 28, 0, 232, 0, 2092, ...`.

The **Cayley hash** of `(g_1,g_2)` on reduced words is `H(u) = ev(u)` for
reduced `u`.  (The hash functions of Zémor and of Tillich and Zémor use
positive words in two generators, that is `H` restricted to words over
`{a,b}`; LPS-type hashes use reduced words over a symmetric generating set.
This sentence is literature context, **not verified here**; nothing below
depends on it.)

### 7.2 Finder and collision finder are the same thing

**Lemma H1 (proved).**  Let `m >= 1`.  Each of the following objects can be
converted into each of the others in `O(m)` steps:

1. a word `w in Omega_S(m;id) \ T_m`;
2. a nonempty reduced word `r` with `ev(r) = e`, `|r| <= m` and
   `|r| ≡ m (mod 2)`;
3. two distinct reduced words `u, v` with `H(u) = H(v)`, `|u| + |v| <= m`
   and `|u| + |v| ≡ m (mod 2)`.

In (2) ⟹ (3) the pair can be taken balanced: `|u| = ceil(|r|/2)`,
`|v| = floor(|r|/2)`.

*Proof.*  (1) ⟹ (2): `r = red(w)`.  Deleting `s (bar s)` does not change the
value and lowers the length by 2; `r` is nonempty because `w` is not in
`T_m`.  (2) ⟹ (1): `w = r (aA)^((m-|r|)/2)` has length `m`, value `e`, and
`red(w) = r` is nonempty.  (2) ⟹ (3): write `r = u y` with
`|u| = ceil(|r|/2)` and put `v = y^-`.  Factors and formal inverses of
reduced words are reduced.  `H(u) = ev(u) = ev(y)^-1 = ev(v)`.  If `u = v`
then `r = u u^-`, in which the last letter of `u` is followed by its bar
unless `u` is empty; `r` is reduced and nonempty, a contradiction.
(3) ⟹ (2): `r = red(u v^-)` has `ev(r) = ev(u) ev(v)^-1 = e`,
`|r| <= |u| + |v|` and the same parity.  If `r` were empty, `u` and `v`
would represent the same element of `F(a,b)`, and two reduced words
representing the same element are equal.  ∎

**Proposition H2 (proved; what C1 and C2 say).**  Let
`delta_m = 1 - t_m / |Omega_S(m;id)|`.

1. `delta_m = TV( U^G_S(m;id), U^F_S(m;id) )` (Theorem B6(5)), and
   `delta_m = 0` iff `G` has no nonempty reduced relation of length at most
   `m` with the parity of `m`.
2. (C1.)  An algorithm whose output law is within `eps` of `U_S(m;id)` in
   total variation outputs, with probability at least `delta_m - eps`, a
   word from which a collision as in Lemma H1(3) is computed in `O(m)`
   steps.
3. (C2.)  A sampler with correctness error `f` whose free-reduction test
   ("is `red(w)` empty?") has advantage `a` yields such a collision with
   probability at least `delta_m - a - f`.
4. (C2, second sentence.)  Let `CR(m; eta)` be the assumption: every uniform
   efficient algorithm outputs a pair as in Lemma H1(3) with probability at
   most `eta`, for all large `lambda`.  By Lemma H1, `CR(m; eta)` is
   equivalent to FIND-HARD(eta) for `T = T_m`, with the same success
   probabilities.  Under `CR(m; eta)`, every uniform efficient sampler of
   words of length `m` with correctness error `f` is distinguished from
   `U_S(m;id)` by free reduction of a single sample, in time `O(m)`, with
   advantage at least `delta_m - eta - f`.

*Proof.*  (1) Theorem B6(5) and Lemma H1, (1) ⟺ (2).  (2) Proposition C1.
(3) Lemma C2.1.  (4) Theorem C2(3); `T_m` is decidable in `O(m)`.  ∎

**Reading.**

- *Which security notion.*  Collision resistance, for the hash on **reduced
  words over all four symbols**.  For a generating set closed under
  inverses this is the same problem as finding a short nontrivial
  factorization of the identity (Lemma H1, (2) ⟺ (3)).  It is not preimage
  resistance.  Second-preimage resistance is implied by collision resistance
  and does not suffice for the argument: the sampler's output gives a
  collision, not a second preimage of a prescribed message.  Collision
  resistance of the positive-word hash (`H` on words over `{a,b}` only) is
  implied by `CR` and is not known to imply it.
- *At which lengths.*  Total length `|u| + |v|` at most `m`, with the parity
  of `m`.  Equivalently, balanced collisions between reduced messages of
  length at most `ceil(m/2)`.  A hash with messages of length at most `L`
  corresponds to `m in {2L-1, 2L}`.
- *Which sampler.*  Every efficient exact-identity sampler of length-`m`
  words over the fixed public pair `(g_1,g_2)`, whether it is claimed to be
  statistically close to or computationally indistinguishable from
  `U_S(m;id)`, at every `m` for which `delta_m - eta` is not negligible.
  Nothing is obstructed where `delta_m` is negligible; in particular for
  `m` below the length of the shortest nonempty reduced relation of the
  right parity, `delta_m = 0` and `U_S(m;id)` is the uniform law on freely
  trivial words.
- *Direction.*  The implication is one way: collision resistance forbids
  the sampler.  A collision-finding attack on the hash does not produce a
  sampler of `U_S(m;id)`.
- *Adversary class.*  For one fixed pair of matrices the hash is unkeyed, so
  `CR` must be stated for uniform adversaries (Section 2).  For a pair
  drawn from a distribution, average over it.

### 7.3 The declared-trivial set must match the matrices

**Proposition H3 (proved).**  Over every commutative ring, the matrices
`a = [[1,1],[0,1]]`, `b = [[1,0],[1,1]]` satisfy

```text
a b^-1 a = b^-1 a b^-1 = [[0,1],[-1,0]].
```

Hence, for every prime `p`, the word `a B a b A b` is a nonempty cyclically
reduced identity word of length 6 in `SL_2(F_p)`: FIND for `T = T_m` is
solved by a constant word, padded by `aA`, at every even `m >= 6`, and
`CR(m; eta)` is false for this pair.

*Proof.*  `a b^-1 = [[1,1],[0,1]] [[1,0],[-1,1]] = [[0,1],[-1,1]]`, and
`[[0,1],[-1,1]] [[1,1],[0,1]] = [[0,1],[-1,0]]`.
`b^-1 a = [[1,0],[-1,1]] [[1,1],[0,1]] = [[1,1],[-1,0]]`, and
`[[1,1],[-1,0]] [[1,0],[-1,1]] = [[0,1],[-1,0]]`.  So
`a b^-1 a (b^-1 a b^-1)^-1 = a B a b A b` evaluates to the identity.  ∎

Computed: for `p in {5, 7, 13}`, `|Omega_S(6;id)| = 244 = 232 + 12`, so
`delta_6 = 3/61`; the 12 extra words are the rotations of this relator and
of its inverse.

For matrices obtained by reducing integer matrices modulo `p`, the right
declared-trivial set is therefore

```text
T^Z_m = { w in S^m : the product of the integer matrices is the identity matrix },
```

the identity-word set of the model group `Gamma = <g_1, g_2> <= SL_2(Z)`.
`T_m ⊆ T^Z_m ⊆ Omega_S(m;id)`; membership in `T^Z_m` is decidable in
time polynomial in `m` (the entries of a product of `m` generators have
`O(m)` bits); and all of Sections 1 to 4 apply with `T = T^Z_m`.  FIND then
asks for a word whose integer product is congruent to the identity modulo
`p` without being the identity.

**Remark H4 (conditional on a literature fact).**  The pair
`a = [[1,2],[0,1]]`, `b = [[1,0],[2,1]]` generates a free subgroup of
`SL_2(Z)` (Sanov; **not verified here**).  Granting this,
`T^Z_m = T_m`, and an entry-growth argument gives a certificate of the kind
(beta) of Theorem B6: each generator has maximal absolute column sum 3, so a
product of `k` generators has entries of absolute value at most `3^k`; if a
nonempty reduced word `r` of length `k` is the identity modulo `p`, then
`r - I` is a nonzero integer matrix divisible by `p` with entries of
absolute value at most `3^k + 1`, so `3^k + 1 >= p`.  Hence
`delta_m = 0` for `m < log_3(p-1)`.  The bound is far from sharp on the
computed instances.

### 7.4 Exact instances

`check_c_other.json`, `C5iii_cayley`: `|Omega_S(m;id)|` by a walk over the
group, `t_m` by a walk on the tree; Lemma H1 verified on every word of
length at most 6 to 8 and on all collisions among reduced words of length at
most 3.  `c` is the off-diagonal entry of the generators.

| `p` | `c` | group order | shortest nonempty reduced relation | `delta_6` | `delta_10` | `delta_20` | `delta_30` | `delta_40` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 1 | 120 | 5 | 0.0492 | 0.2403 | 0.7922 | 0.9655 | 0.9943 |
| 7 | 1 | 336 | 6 | 0.0492 | 0.2320 | 0.6972 | 0.9246 | 0.9852 |
| 13 | 1 | 2184 | 6 | 0.0492 | 0.2302 | 0.6601 | 0.8822 | 0.9655 |
| 7 | 2 | 336 | 6 | 0.0169 | 0.0831 | 0.5588 | 0.9084 | 0.9841 |
| 13 | 2 | 2184 | 10 | 0 | 0.0030 | 0.1794 | 0.6350 | 0.9106 |
| 31 | 2 | 29760 | 14 | 0 | 0 | 0.0055 | 0.0869 | 0.4087 |
| 61 | 2 | 226920 | 16 | 0 | 0 | 0.0004 | 0.0118 | - |

(`p = 7`, `c = 2`: the relation is `(ab)^3`.)  The table shows the three
regimes for a fixed pair: `delta_m = 0` below the first relation; then a
window in which `delta_m` grows; then `delta_m` close to 1.  How the window
scales with `p` is **not proved here**; the heuristic that the number of
reduced relations of length `k` is about `4 * 3^(k-1)/|G|` is a
**conjecture** and is not used.

## 8. The statements as written: verdicts and repaired forms

| Item | Verdict on the wording in `u1/statements.md` | Repaired or sharpened form |
| --- | --- | --- |
| C1 | true as written | holds for every `T` and every law `P`; exact identity not needed (Proposition C1) |
| C2, first sentence | true as written; the hypotheses "efficient" and "membership in `T` decidable" are not used | `p = delta - (P(T) - U(T))` exactly for exact-identity samplers; `p >= delta - a - f` in general (Lemma C2.1) |
| C2, second sentence | true for uniform adversaries; **imprecise**: against nonuniform adversaries the premise is false whenever `Omega \ T` is nonempty, so the sentence is vacuous | Theorem C2(3): uniform FIND-HARD(eta), `T` decidable, advantage of `D_T` at least `delta - eta - f` |
| C3 | answer: yes, in an oracle model | Propositions C3.1 to C3.5 |
| C4 | **imprecise**: omits "`T` efficiently recognizable"; without it the second branch is false in the model of Proposition C3.4; "for each library and length" must be read for a family | Theorem C4 and the dichotomy of Section 4 |
| C5(i) | consistent with the audit | Proposition C5.i |
| C5(ii) | - | `delta = Theta(m^2/N)` for `N >= 16m^2`, limit `m(m-2)/3` (Theorem T10); `delta <= TV(U,D)` with asymptotic ratio 1/2 |
| C5(iii) | **imprecise**: "collision resistance of the associated Cayley hash" must mean the hash on reduced words over all four symbols, total length at most `m`, parity of `m`; and for the usual pair `[[1,1],[0,1]]`, `[[1,0],[1,1]]` the freely trivial set is the wrong `T` | Lemma H1, Propositions H2, H3 |
| preamble of Statement C | **imprecise**: "reducible to the empty word by a declared set `R`" coincides with "trivial in `<S | R>`" for cancellation and commutation (Lemma T2) but not for arbitrary relators, where neither notion need be efficiently decidable | use Proposition C3.2 with a decidable superset when the word problem of `<S | R>` is not known to be easy |

No statement of C was found false in the sense of admitting a finite
counterexample.  The two imprecisions that matter for later units are the
uniformity of FIND-HARD under contract F and the recognizability hypothesis
in C4.

## 9. Dependencies and first missing steps

Proved inputs: elementary probability; uniqueness of reduced words in a free
group (Section 7); the audit-accepted Lemmas A1 and A3 of `l0-abelian.md`
(Section 5).  Regression only, not used in any proof: Hurwitz's count
`(2v-2)! v^(v-3)`; the content formula for the transposition walk.
Literature statements mentioned and **not verified**: Sanov's theorem
(Remark H4), the attribution of hash functions in Section 7.1.

Conditional statements: Theorem C2(3), Proposition H2(4), Proposition
C5.i with a hardness hypothesis.  Each is conditional on a FIND-HARD
assumption that is **not established and not endorsed** here.

First missing steps.

1. For C3: a concrete succinct library, a sampler, and a proof (or a named
   non-circular assumption) that the mass `U` puts outside the sampler's
   support is not efficiently certifiable while FIND is hard.  This is the
   decision question of `GOAL_SPEC.md`.  **Unresolved.**
2. For C5(ii): bounds on `delta(N,m)` when `N < 16 m^2`.  Not needed for
   `m = poly(lambda)`, `N = 2^lambda`.  **Unresolved**, with exact data for
   `N, m <= 12`.
3. For C5(iii): the growth of `delta_m` between the first relation and the
   dense regime for an explicit pair, as a function of `p`.
   **Unresolved.**
4. For the run (units U3 to U6): for the pinned library and its declared
   model group, either `delta` negligible at `m = poly(lambda)`, which by
   the dichotomy makes the regime a statistical control whenever the model
   law is samplable, or an efficient finder of relations outside the model.
   By Theorem C2 there is no third possibility for a sampler that meets
   contract F against a decidable `T`.
