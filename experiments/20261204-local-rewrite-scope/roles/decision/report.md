# Decision assumptions that actually involve local rewrites

Date: 2026-12-04. Verdict: **keep as a precise research question, not as a
validated assumption**. This report is a conceptual scope audit. No attack
benchmark, new external-source review, or parameter recommendation was made.

## 1. The mismatch in the present noisy-code candidate

The current candidate publishes a complete encoder `U` and either
`U(s,0) XOR e` or a uniform output string. Its object is a noisy codeword.
Replacing the public description of `U` by any equivalent circuit leaves its
codebook unchanged. Consequently the candidate does not say that local
rewrites hide a seed, conceal a short relation, or make an identity word look
uniform. There is no established implication in either direction.

The useful correction to the user's wording is that it is not simply a random
permutation output: the input lies in a public low-dimensional subspace, and
the noise is added after evaluation. Nevertheless, the concern about its
disconnect from local moves is mathematically correct.

## 2. A decision problem whose randomness consists of local moves

Fix a reversible gate alphabet `S_n`, a public length schedule `m(n)`, and one
fully specified efficiently implementable kernel `K` on literal gate lists.
Use the project rightmost-first product convention. Every transition must
preserve the complete computed permutation and length. For example, the
previous compact audit fixed lazy uniform same-product replacement in
nonwrapping windows of lengths `{2,3,4,5}` over NOT/CNOT/Toffoli instructions.
The target of the following game is a **sampler-defined output law**, not an
undeclared uniform law.

An admissible seed-pair generator outputs equal-length circuits `C_0,C_1`
computing the same permutation, together with auxiliary information `z`.
Publish both seeds and `z`. For a hidden bit `b`, publish the complete gate
list

    W <- K^{T(n)}(C_b, .).

**Conjectured, if adopted:** for the stated seed-pair law and polynomial
schedules, every classical polynomial-time distinguisher has negligible
difference between its acceptance probabilities in the two worlds.

The randomness being hidden is now the rewrite history and originating
description. The observer sees the entire rewritten circuit, not input/output
queries. The exact kernel, public alphabet, seed law, schedules, security
parameter, auxiliary information and efficient sampling implementation must
all be part of any eventual assumption.

There are two materially different strengths:

* **A specified random seed-pair family:** an average-case claim about that
  family. It must not be presented as security for chosen circuits.
* **Every efficiently chosen equivalent seed pair:** a compiler
  indistinguishability claim over the represented reversible functions. It is
  much stronger, similar in form to indistinguishability obfuscation on this
  restricted circuit domain. This report supplies no construction or security
  reduction for that claim.

Semantic equivalence alone need not put the seeds in the same communicating
class. If the statement restricts to a common class, the restriction must be
explicit. It is not enough to assert that all local transitions preserve
semantics.

For identity seeds alone, a seed-independent sampler can achieve seed hiding
trivially by ignoring its input and returning a fixed identity word. Thus the
fixed requirement `W <- K^T(C_b)` is substantive. Even with that requirement,
seed hiding is not automatically closeness to a uniform identity word.

## 3. What mixing would prove

**Proved, elementary:** if one common target `pi` satisfies

    ||K^T(C_b, .) - pi||_TV <= epsilon,  b=0,1,

then the two outputs have total variation distance at most `2 epsilon`.
Every distinguisher, including an unbounded one, has acceptance-probability
difference at most `2 epsilon`. This is a statistical theorem, not a
computational assumption.

Uniform rapid mixing in the *same* gate alphabet, kernel and state space can
therefore establish this decision property. Its running time must be
polynomial in the security parameter. Polynomial time in the explicit
permutation degree `N` is not polynomial in `n=log_2 N`; the existing
transposition theorem does not automatically give a compact-gate compiler.

**Unresolved:** computational seed hiding might hold at times before
statistical mixing, but such a claim says precisely that the residual
distinguishing information is computationally inaccessible. Slow mixing does
not establish this. It often supplies the opposite: a cut or invariant that
can be read efficiently from the gate list.

A precise useful warning is available. Let `A` be a set in a stationary chain,
let `Q(A,A^c)` be stationary one-step flow, and start from either `pi(.|A)` or
`pi(.|A^c)`. By a union bound and domination by `pi/pi(A)` or `pi/pi(A^c)`, the
test `W in A` has acceptance difference at least

    1 - T Q(A,A^c) [1/pi(A) + 1/pi(A^c)].

When membership is efficient and the seeds in this experiment can be produced
in the required model, a bottleneck gives a distinguisher. The formula does
not assert efficient conditional sampling or apply to every deterministic
seed; those are separate obligations.

## 4. Immediate falsification boundaries

### 4.1 Too few bounded local updates cannot hide chosen seeds

**Proved:** let each update alter at most `r` gate positions, and let `a,b` be
distinct involutions in the alphabet. For even `m`, both `C_0=a^m` and
`C_1=b^m` compute identity. After at most `T` updates, at most `rT` positions
can differ from their initial contents. If `rT<m/2`, the first output has
more than `m/2` occurrences of `a`, whereas the second has fewer than `m/2`.
Counting `a` therefore distinguishes perfectly, regardless of update
probabilities, laziness, or replacement rule. Repeated changes to one position
only strengthen the bound. This excludes these schedules for universal
chosen-seed hiding, but not every polynomial `T`.

### 4.2 Pure Hurwitz moves preserve an efficiently visible distinction

**Proved in the transposition model:** take `N>=3`,
`a=(1 2)`, `b=(2 3)`, and the equal-length identity words `aaaa` and `aabb`.
Their support graphs have a component on two versus three labels. Hurwitz
moves preserve the generated subgroup and its support-component data, so
the outputs remain perfectly distinguishable for all times. A global-label
conjugation would still preserve the different component sizes. This
example does not claim that compact NCT conjugation stays inside the NCT
alphabet, and it does not refute an orbit-breaking block heat bath.

### 4.3 Palindrome output versus a uniform identity word is different

The already-audited compact candidate is `C C^{-1}` followed by whole-word
heat bath, compared with uniform length-`m` identity words. It directly
concerns the identity-word construction, and is stronger/different than
hiding the choice between two particular seeds. Its short-time version is
already refuted by first/last-gate equality: for the exact kernel and
`T <= (m-4)/4`, acceptance difference is at least `53/220`.
General polynomial schedules remain unresolved, not newly supported by
renaming the assumption. See the [compact audit](../../../20261204-compact-assumption-audit/report.md).

The comparison law can be defined mathematically even when exact uniform
sampling is unavailable. An experiment that uses another heuristic sampler
as its null cannot silently claim to test the uniform comparison law.

## 5. Relation to the already-audited SCP refutation

The previous [paper audit](../../../20261204-compact-assumption-audit/roles/paper/report.md)
records that the split-circuit theorem attacks independent conditional
sampling of semantic halves. It does not directly identify the output law
of a whole-word local chain whose updates cross the midpoint.

The exact obstruction to the split proof shortcut can be stated without a
new literature claim. For an iid symmetric involution walk with endpoint law
`p_h(g)`, the midpoint endpoint of a uniform length-`2h` identity word has law

    p_h(g)^2 / p_{2h}(id).

An iid palindrome seed has midpoint law `p_h(g)`. Independently perfectly
randomizing the two halves while fixing their functions preserves this
wrong midpoint law. Whole-word rewrites can change that law; hence they
require their own analysis. The counting discrepancy alone is not claimed
to be an efficient compact-circuit distinguisher.

Neither the externally audited theorem nor this discrepancy establishes
history recovery for the whole-word chain. A distinguisher and a method for
finding any generating rewrite tape are different algorithms.

## 6. An explicit random-public-seed family and its boundary audit

The coordinator proposed the following narrower family after this report's
first draft. Sample independent uniform half-words `C_0,C_1` from `S_n^h`,
publish both palindromes `P_b=C_b C_b^{-1}`, and challenge with
`W <- K^T(P_b,.)` for a hidden bit `b`. Here `m=2h`, all gates are involutions,
and `K` is the specified lazy nonwrapping `{2,3,4,5}` same-product heat bath,
with infeasible lengths removed. This family fixes a concrete seed law;
its useful security schedule remains unresolved.

### 6.1 All palindrome seeds are in one communicating class

**Proved by an independent reconstruction of the coordinator's argument.**
For `C=(c_1,...,c_h)`, the central doubled gate `c_h c_h` can be slid left
past a gate `a` using

    (a,c_h,c_h) <-> (c_h,c_h,a).

Both triples have product `a`. Repeating `h-1` times yields

    (c_h,c_h,c_1,...,c_{h-1},c_{h-1},...,c_1).

Apply the same procedure to the remaining palindrome. There are exactly
`(h-1)+(h-2)+...+1=h(h-1)/2` slides, producing the adjacent-pair word

    (c_h,c_h,c_{h-1},c_{h-1},...,c_1,c_1).

Each pair can be replaced by any other doubled gate because both products
are identity. Thus two length-`2h` palindromes are joined by at most

    h(h-1)/2 + h + h(h-1)/2 = h^2

allowed updates. The case `h=0` is empty; `h=1` uses a single two-gate
refresh. Each specified transition has positive heat-bath probability, and
laziness can pad any shorter route to a desired larger exact number of steps.

This establishes a common communicating class for these seeds. It gives no
polynomial congestion bound, no useful lower bound on transition probability
along the whole path, and no global irreducibility theorem for all identity
words. It also gives no inversion algorithm for an arbitrary rewritten
output: the construction starts with a recognizable palindrome.

### 6.2 Short-time hiding fails for the actual iid public-seed experiment

**Proved by conditioning on the public seeds.** Let `d=|S_n|`, `h>=1`,
`R={r in {2,3,4,5}:r<=m}`, and

    p = (1/(2|R|)) sum_{r in R} 1/(m-r+1).

This is the probability that one step selects a nonlazy window containing
the first position: for each length only the window starting at position one
does so. Its value is independent of the current circuit. Let `q` be the
probability that this position is selected at least once within `T` steps.
Independent update choices give

    q = 1-(1-p)^T <= Tp.

The public initial first gates `a_0,a_1` are independent uniform instructions,
so `Pr[a_0 != a_1]=1-1/d`. On this event, test whether the final first gate
equals `a_0`. In world zero, acceptance is at least `1-q`; in world one,
acceptance is at most `q`. On `a_0=a_1`, use the same fixed decision in both
worlds. Therefore an explicit efficient distinguisher has
acceptance-probability difference at least

    (1-1/d) max(0, 2(1-p)^T-1)
      >= (1-1/d) max(0, 1-2Tp).

The total variation distance of the two joint distributions of public seeds
and challenge is at least this quantity. Under a uniform challenge bit,
success probability exceeds one half by at least half the displayed bound.
The maximum with zero can be implemented by taking the trivial fixed
decision if the promised lower bound is nonpositive.

This is an attack on the specified random seed family, unlike the
`a^m,b^m` worst-case counterexample above. It excludes short schedules but
does not identify a secure longer schedule. The argument does not require
that touching a position actually changes it; treating every selected
window as potentially changing it is conservative.

## 7. Recommendation and first missing obligation

Use **local-rewrite seed hiding** as a precise name for the decision direction,
but do not select a polynomial budget or label it credible merely because
the slow-mixing regime is known. The random palindrome pair above supplies
a seed distribution and a common communicating class. The first missing
obligation for that family is a parameter schedule that survives efficiently
visible gate statistics, locality bounds and the previously recorded
short-time attacks. More general seed families still require a separately
established or explicitly assumed common class.

If the intended object is a one-way problem rather than a pseudorandom
sampler, recovering **any** seed/history is a better separate statement than
requiring recovery of the original random tape. Fast mixing does not itself
invert a history, but no reduction to a known hard problem is supplied here.

Boundary cases: `T=0` exposes the seed; `m=0` is a singleton identity word;
the two-letter palindrome target is already uniform and has trivial
preimages; the transposition model has no odd identity length; compact NCT
has odd identity relations, so transposition parity cannot be imported.

## Claim ledger

| Claim | Status | Assumptions | Evidence/check | Action |
|---|---|---|---|---|
| Noisy public-code indistinguishability does not itself assert local-rewrite hiding | Proved scope distinction | Exact current definitions | Equivalent encoders have identical codebooks | Agree with user's main objection |
| Mixing to a common law implies seed hiding with TV at most twice mixing error | Proved | Same state space, kernel and target | Triangle inequality | Use only within its model |
| Local updates cannot hide `a^m` versus `b^m` if `rT<m/2` | Proved | Distinct involutions, even length, bounded changed positions | Count positions altered at least once | Exclude chosen-seed short schedules |
| Two palindrome seeds are connected by at most `h^2` same-product moves | Proved | Involutive alphabet, positive length-two/three transitions | Independently reconstruct pair extraction, refresh and reverse | Discharge common-class concern for this seed family only |
| Random public palindrome seeds leak their bit at short times | Proved | Uniform iid half-words, specified lazy kernel | Untouched boundary event and distinct initial gates | Exclude schedules by explicit `p,T,d` lower bound |
| Pure Hurwitz supports universal equivalent-seed hiding | Refuted | Transposition alphabet | `aaaa` versus `aabb` | Require an appropriate class or orbit-breaking moves |
| Slow mixing implies computational hardness | Unsupported | None supplied | Efficient-cut obstruction | Reject implication |
| SCP theorem directly breaks every whole-word rewrite generator | Unsupported attribution | No reduction supplied | Existing source audit distinguishes the laws | Retain exact scope |
| The compact whole-word local chain hides random public palindrome seeds at a useful polynomial time | Unresolved | Useful schedule and actual security argument still needed | No benchmark in this audit | Keep as an explicit research problem |

Only this role's checkpoint and report were written. No shared files, scripts,
raw numerical claims, package state, commits or pushes were changed.
