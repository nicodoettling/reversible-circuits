# Q188. A deterministic filter with a pathwise information bound

21 December, direct drafts on 146675c. [Q187](word-filter.md),
[Q186](uniform-word.md), [plan](plan.md). **Unconditional
algorithm and dichotomy; all-source utility open.** Use the
same score S, path alphabet G with no-op, length h, M=|G|^h,
T=h ceil(log2 |G|)+n^2 and Q186's d,p as Q187, d>=16
eventually. All letters are positive; time order internally
and rightmost first in the printed word. The table f fixes
the whole algorithm. No random damping, cancellations, rank
fitting or auxiliary public data.

## 1. Algorithm

Keep a distribution P_t on paths, initially uniform. Let

    mu_t = sum_w P_t(w) S(w)^2.

If mu_t >=16p^2, extract an actual word with |S|>=4p by
successively maximizing this conditional expectation as in
Q187 Section 2. Otherwise form the conceptual posterior

    Q_t(w) = P_t(w) S(w)^2 / mu_t.

There is always an exact witness and P_t has full support,
so mu_t>0. Fix a deterministic finite memory machine reading
the letters in time order. It may have different transitions
at each position, at most poly(N) states, and may be chosen
from the table and all previous results. Initially use just
the most recent k letters with |G|^k polynomial in N. Given
a path w, let u_j(w) be its state **before** letter j.

Fit a new generator D_t as follows, starting at that same
initial state and applying its transitions. At position j
draw the next letter from

    Q_t(w_j=g | u_j(w)=u).                                       (188.1)

Use uniform probabilities at unvisited states. Store the
conditional laws, not samples. Before rounding, it reproduces
all the one-step state-letter marginals of Q_t: induct on j,
using determinism of state update. For a suffix memory of k
letters this includes all consecutive k+1 letter marginals.

Round each transition distribution to denominator 2^b, with
2^b>=2h |G|, choosing the least such b. For probability v
allocate floor((2^b-|G|) v)+1 units, and put unused units on
the first symbol. Call the resulting path law D'_t. For every
w individually D'_t(w)>=D_t(w)/2, by multiplying the lower
ratios and using (1-1/(2h))^h>=1/2. Update

    P_(t+1) = (P_t + D'_t)/2.                                    (188.2)

This is a mixture of **whole path laws**, not a fresh coin
per position. If the T tests all fail give blank.

**Cost.** P_t has at most t+1 components. To calculate (188.1)
track a component state, two physical inputs acted on by the
same sequence of letters as in Q187, and the proposed memory
state. Impose the desired state and letter at the named step.
Products of these four polynomial dimensions are allowed.
The starting and final weights for the pair of addresses need
not be nonnegative; the result of the sum is nonnegative by
the definition of S squared. Repeated contractions for all
positions, states and letters are still polynomial time.
For extraction fix the chosen prefix in the sums and also
compute its unweighted probability. Every rounded generator
uses the same b-bit precision. Mixture coefficients have
O(T) bits and common denominators for the sums divide
M 2^(bh+T) N^2. The exact conditional ratios are only used
to round the next generator. This prevents a recurrent
denominator explosion. All costs are bounded poly(N) at
the fixed parameters. The output has length <=h<=L after
dropping no-ops, with the original last wire designated.

## 2. What blank forces

For any w with S(w) nonzero define the pointwise information
lost by the chosen memory, in bits, by

    I_t(w) = log2(Q_t(w)/D_t(w))
           = sum_j log2[
                Q_t(w_j | w before j) / Q_t(w_j | u_j(w)) ].

All factors along such a path are positive. Negative summands
are allowed. For any **exact** path |S(w)|=1 on a failed round,

    P_(t+1)(w) / P_t(w)
      >= (1 + 2^(-1-I_t(w))/mu_t)/2
      >= (1/2) max(1, 2^(2d-5-I_t(w))).

Consequently if the search finishes blank, every exact path
simultaneously satisfies

    sum_{t<T} max(0, 2d-5-I_t(w)) <= T+log2 M <= 2T.             (188.3)

Indeed P_0(w)=1/M and P_T(w)<=1. In particular at most
2T/(d-5) rounds have I_t(w)<=d. This uses the information
loss at the **same path** as the exact witness, not the
average loss at an unrelated random path. No probabilistic
exceptions occur. The exact input spelling may be used for
this calculation in a proof; it plays no role in the search.

One need not even fix the same spelling for the whole argument.
For any sequence of exact witnesses w_0,...,w_(T-1), replace
the right hand side of (188.3) by

    T+log2 M + sum_{t=1}^{T-1} log2(P_t(w_(t-1))/P_t(w_t)).      (188.4)

This follows by the same telescoping with different arguments
on the two sides at an interior time. In particular it costs
nothing to switch to a more probable exact spelling. The
variation is relevant when using different no-op locations
or equivalent fragments. The search does not have to find
these paths.

## 3. Other diagnostics

Let R be **any** proof-only distribution supported on exact
paths. Write H_R for Shannon entropy in bits and L_t(R)
for the expected length in bits under the unrounded
conditional code (188.1), i.e. E_R[-log2 D_t(w)].
A direct form of the same calculation is

    E_R I_t = L_t(R) - H_R - KL_2(R || P_t) + log2(1/mu_t).

Indeed E_R log2 P_t = -H_R-KL_2(R || P_t) and
Q_t=P_t/mu_t on the support. Thus a bound on code length
relative to the entropy of an ensemble of equivalent
spellings may suffice even without controlling individual
ones. Jensen and (188.3) imply that blank forces

    sum_t max(0, 2d-5-E_R I_t) <= 2T.

A different sufficient test uses the same machine before
rounding with complete suffixes: when Q_t is generated by
that memory, I_t=0 on every supported word. If this holds
in more than 2T/(2d-5) failed rounds the search cannot
finish blank. In particular the unrounded hypothesis at
every step implies a successful search. There is deliberately
no inference from the short length of the *source* to such
a property of the *posterior*.

For several candidate memories one can use a uniform mixture
of their rounded generators in (188.2). With K choices, replace
I_t by min_i I_(t,i) + log2 K in (188.3)-(188.4). The
component count is still polynomial for polynomial K, and
the extra denominator is just K for each such mixture,
not K^h. One can try both local suffixes and full trajectories
of a constant number of specified addresses, for example.
The transfer through Q186 only needs success on at least half
of its constructed inputs in each required orientation:
4p times that probability gives the required 2p. Proving
this coverage for all short sources, or a stronger property
of another filter that implies it, is open.

## 4. Reference implementation and unit checks

[Suffix implementation](word_marginals.py), [checks](
check_word_marginals.py), [record](word-marginals-results.json).
From the root on 146675c plus drafts, Python 3.14.4,
standard library and deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_word_marginals.py
```

The implementation uses the same suffix memory for each
component. It contracts prefix and suffix pair weights with
integer counts before dividing, rather than repeatedly
computing a separate sum for every marginal. The checks
independently enumerate 90,000 path-rounds, 18,240 local
marginals and 11,250 exact-path gain bounds across all
16 two-bit controls of Q187's four-slot example. At the
finite threshold |S|>=3/5 and four tests, suffix sizes
0,1,2 succeed for 0,2,14 of the 16 controls, respectively.
The absolute scores here are multiples of 1/2, so both this
threshold and Q187's 4/5 demand absolute score one. These
are local calculations, not an estimate of all-source
utility, a general monotonicity claim or a security test.
