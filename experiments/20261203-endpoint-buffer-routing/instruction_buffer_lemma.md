# Random instruction buffers: a quadratic drift and its scope

Status: **proved by the argument below**, with finite falsification checks.
This is an auxiliary coupling result, not a local word-chain mixing theorem.
Coordinator derivation and analytic excerpt audit by r3; no human or formal
certification. The exact test is `drift_check.py` and its saved output.

## Model and statement

A deck is a permutation p with p(j) the label at position j. An instruction
(i,j,eta) has independently uniform label i, position j, and transposition
eta. If i is not at j, exchange its current position with j; otherwise apply
eta. Use the same instruction on every deck. Each individual deck makes one
uniform transposition step: for any specified resulting swap, there are
exactly N^2 compatible instruction triples out of N^2 binom(N,2).

For two decks of the same parity let

    D(p,q) = N - number of cycles of p^{-1}q,
    c2(p,q) = number of 2-cycles of p^{-1}q,
    V(p,q) = D(p,q) + c2(p,q)/8.

For N>=3, independently sampled instructions satisfy

    E[V(p',q') | p,q] <= (1 - 2/(9N^2)) V(p,q).                 (IB.1)

Consequently, a length-r instruction string is simultaneously constant on
one initial parity class, except with probability at most

    N N! exp(-2r/(9N^2)).                                     (IB.2)

Here 'constant' refers to the resulting map on initial decks; each step
changes parity. This estimate is for fresh independent instructions, not for
instructions conditioned on every gate of a specified word.

## Proof of drift

Relabel so the reference deck p is identity, write q for the other deck,
b=D(p,q), s for the number of moved labels, n2=2c2, and nL=s-n2.
Set alpha=1/8 and

    L = sum over cycles of length ell>=3 of ell(ell-2) >= nL.

For an ordinary instruction both decks perform their forced swap. Put
k=q^{-1}(i). The relative output is (i j)q(k j), conjugate to
q(k j)(i j). Its cycle type is read by cutting the arrows at i,k,j.

- If i is fixed, or j is fixed while i is moved, the cycle type is unchanged
  (in the second case the fixed point and i exchange roles).
- If i,j lie in the same nontrivial cycle and j differs from i and k, D
  decreases by exactly two, and c2 can increase by at most two. There are
  exactly L such ordered pairs. The V decrease is at least 2-2alpha.
- If i,j lie in distinct nontrivial cycles of lengths u,v, those cycles
  become a fixed point and a cycle of length u+v-1. D is unchanged and c2
  decreases by 1_{u=2}+1_{v=2}. Summing these contributions gives
  2alpha n2(s-2)/N^2.

For each misplaced i, the two exceptional choices j=i and j=k are distinct.
Up to conjugation they first correct i by multiplying q by (k i), then apply
a uniform transposition. Correction reduces D by one; the following swap
can increase it by at most one. Thus D never increases. Correction changes
c2 by -1 for a 2-cycle, +1 for a 3-cycle, and zero otherwise. The final swap
creates at most two 2-cycles. A conservative total adverse contribution to
V is therefore alpha(2n2+6nL)/N^2. When i is fixed and j=i both decks apply
eta, which preserves the relative cycle type by conjugation.

Combining all classes,

    N^2 E[V-V'] >= (2-2alpha)L - 6alpha nL + 2alpha n2(s-3)
                >= nL + n2(s-3)/4
                >= s/4 >= b/4 >= (2/9)V.

For the penultimate comparison, a nonidentity even permutation has s>=3,
and if n2>0 then s>=4 (a single isolated 2-cycle has odd parity).
Also c2<=b, hence V<=9b/8. Equality p=q is absorbing. This proves (IB.1)
including the nonexpansion used above without a separate coupling theorem.

## Endpoint conditioning of a fresh buffer

If the output decks differ, V>=2. Initially V<2N. Iterating (IB.1), Markov's
inequality and a union bound over at most N! decks prove (IB.2).

The reference trajectory produces independent uniform transpositions.
Condition only on its endpoint h, of the appropriate parity. For r>=B,
CB.7 / (GW.1) gives probability at least 15/(8N!) for this endpoint. Hence

    Pr(not synchronized | endpoint h)
        <= (8/15) N (N!)^2 exp(-2r/(9N^2)).                    (IB.3)

For 0<epsilon<1 it suffices to take

    r >= max{B, (9/2)N^2 [2 log(N!) + log(8N/(15epsilon))]}.

Thus O(N^3 log N + N^2 log(1/epsilon)) gates suffice for a synchronizing
fresh buffer of any prescribed feasible product, including nonidentity.
The gate-word law before synchronization conditioning is exactly uniform
on that endpoint fiber. After conditioning the joint buffer/instruction
draw on synchronization, its marginal density relative to that law is at
most (1-epsilon)^{-1}. This is uniform in the requested endpoint, not in
each particular buffer word.

For N=2 each initial parity class is a singleton. Wrong-parity endpoints
are impossible. The estimate makes no assertion for m=0,2 or short minimal
factorizations. All costs are in N, not log N wires.

## A prescribed-word obstruction at N log N

Fix N>=5 and a=(12), and condition the reference word to be a^r. At every
step its N^2 compatible instruction triples are equiprobable. Each outside
label i occurs in exactly one compatible reference fallback: choose j at
its reference location and eta=a. Its conditional probability is 1/N^2.

Start another deck at a 3-cycle on three outside labels. Until one of those
three labels is chosen in a reference fallback, the relative discrepancy
is unchanged. Ordinary compatible instructions only involve the endpoints
of a; every other compatible fallback applies the same commuting swap.
The first possible change therefore has probability 3/N^2 per step, and

    Pr(synchronization for this pair | a^r) <= 3r/N^2.         (IB.4)

At r=C N log N this tends to zero, for every fixed C. This refutes a
uniform per-prescribed-word constant synchronization probability for these
instructions even though endpoint counts have smoothed.

More strongly, synchronization on the whole parity class requires at least
N-4 distinct outside labels to be selected by reference fallbacks. Otherwise
three untouched outside labels support a surviving 3-cycle. The number of
outside fallback events is Bin(r,(N-2)/N^2), giving the corresponding binomial
upper tail as an upper bound on grand synchronization. Neither statement
is a lower bound for heat-bath mixing, which can recolor squares.

## First unproved step

**Auxiliary-buffer localization lemma (unresolved).** Use a fresh buffer
of prescribed product from (IB.3) to realize the original local demand by
adjacent-pair moves at the original fixed word length. At every route cut,
encode the demand, auxiliary word and instructions into the physical word
and polynomial-size metadata with controlled multiplicity and density.

Drawing an auxiliary word does not physically install it. Installing it by
the ideal block update would assume the very comparison being proved.
The polynomial success probability for every original demand pair, obtained
by independently drawing its appropriate auxiliary buffer, resolves only
the probabilistic conditioning obligation. No route and decoder meeting the
displayed localization requirement is currently proved.

Nor can exceptional stationary mass simply be ignored. A set of mass delta
with exit rate eta can support a normalized indicator of order-one variance
and energy of order eta. A delta osc(f)^2 error cannot be absorbed into
Var(f) without an additional escape or restricted-Poincare estimate.
