# Q190. A short list of real words with exact action moments

21 December, direct drafts on 146675c. [Plan](plan.md),
[Q186](uniform-word.md), [score oracle Q187](word-filter.md),
[Q189](word-refit.md). **Author result on a search subroutine.
The unrestricted score guarantee remains open.** No assumption.
Use Q189's n,N,h,g,S, alphabet and chronological conventions.
All indices, bit costs and work below are bounded poly(N)
at fixed exponents. A list is an internal search device; it
is not the printed response in Q186.

The graph version of the two-point dictionary was already
proved in [role 1's moment dictionary](
discovery-resume/moment-dictionary.md) Section 2; see also
[Q143](tuple-laws.md) Section 6. Here use *conditional*
columns. This permits signed transfer calculations for the
posterior without an explicit positive path graph, and a
choice of direction to keep an additional objective from
decreasing. Sections 2-3 apply this to refitting.

## 1. Conditional elimination

Let P be a nonnegative, nonzero rational weight on words
of length h. Let F_1,...,F_D and J be rational observables,
D polynomial. Suppose that for any prefix v one can compute
the sums on that prefix of

    P, P F_1, ..., P F_D, P J                                    (190.1)

in bounded polynomial time, with polynomial bit sizes.
For example all factors can be polynomial-width rational
matrix products (possibly signed, P nonnegative pointwise),
with polynomial bit-size entries. Use Q187's letter sums
and tensor products. In this example a polynomial bit
bound follows by clearing each layer's denominators
and counting the bits of a sum over at most exponentially
many terms of polynomial bit length.

There is a deterministic algorithm returning weights on
<=D+1 **actual words of positive P mass** matching all
the normalized expectations of F and not decreasing the
expectation of J. It need not enumerate all the words.

At a cut, keep weights summing to one on <=D+1 prefixes.
A prefix always denotes its original P-conditional suffix
law, not a resampled or truncated version. Start with the
empty prefix. Split every prefix by its next letter with
the original conditional probabilities, discarding zero
masses. This preserves all current expectations. For
each resulting prefix v form the column

    c_v = (1, E_P[F_1|v], ..., E_P[F_D|v]),   j_v = E_P[J|v].

Whenever the columns are dependent take a nonzero vector
z with sum_v z_v c_v = 0. Choose its sign so sum_v z_v j_v
is nonnegative. It has both signs by the first coordinate.
If a_v are the current weights, add

    min_(v:z_v<0) a_v/(-z_v)   times z

to the weights. This deletes at least one column, keeps
every F mean and does not decrease the objective. Reduce
until independent and repeat at the next cut. At depth h
all conditionals are point masses on actual words. The same
proof works when reducing the newly split children one at
a time, leaving the other parents' contributions unchanged.

**Bits.** There are O(hg(D+1)) children in total, with
polynomial-bit conditional ratios by (190.1). Splitting
can use a common denominator multiplied by the product of
the new ratios' denominators. For each dependence use a
minimal dependent family or the first dependent column
in a scan. Express it in a preceding independent family
and clear the coefficients to integers. By minors of the
cleared conditional matrix these integers have polynomially
many bits, independent of the current list weights. If
index i limits the move, multiply the common weight
denominator by |z_i|. Thus each operation adds at most
polynomially many bits, not a multiple of the previous
bit count. Gaussian elimination on the conditional columns
can likewise use ratios of minors. No optimization oracle,
sampling from P, or real arithmetic is needed.

## 2. What to match

For fixed positive integer q use all indicators

    1[(w(x_1),...,w(x_q)) = (y_1,...,y_q)]                       (190.2)

including repetitions. There are N^(2q) columns of data per
word, each indicator evaluated by q simultaneous points.
The output law has the same joint q-point action, hence
also all lower orders by summation. For q=2 it matches
E S^2 for *every* choice of initial and final signs.
This remains the case if the word is placed between two
arbitrary permutations, even chosen together at random
but independently of the word. Condition on the two
permutations, then change the initial and final functions.
For independent consecutive blocks replace each marginal
separately, one at a time; the same reasoning applies.
There is no assertion about substituting the same draw
at many dependent positions.

For a concrete use let P be a normalized path law,
X=S^2, mu=E_P X>0. Apply Section 1 to Q=P X/mu with
q=2, choosing J=X^2. The new list C satisfies

    E_C X = E_P[X^2]/mu = mu + Var_P(X)/mu,
    E_C[X^2] >= E_P[X^3]/mu.                                   (190.3)

Thus both the first updated mean and a lower bound for
the mean after the *next* size bias are retained. The next
mean is at least E_P[X^3]/E_P[X^2]. There is no similar
automatic guarantee for an unbounded sequence. Matching
q=2a preserves moments through order a of X, with a fixed.
One can also match selected other prefix-observable quantities,
such as acceptance of a particular small automaton.

For repeated whole-list updates, bit sizes need not be
multiplied by the number of columns each round. With
(190.2) the final columns are zero-one. Independent columns
at termination determine their weights from the required
means by solving a square nonsingular minor with the same
number of rows as surviving columns. If old weights have
common denominator A, the normalized posterior means have
a common denominator <= A N^2 since N^2 X is an integer
in [0,N^2]. The solve adds at most O((D+1) log(D+2))
bits by the determinant bound. This suffices for polynomial
rounds. But reweighting only an existing sparse list never
creates a word outside it, so this is not by itself a
general search strategy.

## 3. Creating new words by independent block replacement

Partition the slots into polynomially many consecutive
blocks. Suppose P is a product of block distributions P_i
given as small rational matrix products. Compute each
**block marginal** Q_i of Q=P X/mu. These have polynomial
contractions (190.1): sum all external letters in the
product for P X, absorbing the two outside contractions
at the boundary of the block. The product D of the Q_i
is in general not Q. It may recombine blocks in ways
never appearing in the high-score part of P. As in (189.1),

    log2(mu(D)/mu(P))
       = KL(Q || D X/mu(D)) + sum_i KL(Q_i || P_i).

This follows directly by taking Q expectation of the
log ratio; every positive-Q path has positive D mass.
Now shorten **each Q_i** by Section 1 with q=2. The
resulting independent product has exactly mu(D), not
necessarily the larger posterior mean (190.3).
It may contain exponentially many different words even
though each block menu is small. Round one menu at a time
by Q189's floor and best-supported-option rule; the score
is affine in each menu separately, so this cannot lower it.
The other menus can be contracted by their two-point
actions. This bounds all bit lengths over polynomial
rounds. All positive candidates are literal n-wire words.

As a result a blank sequence of such tests forces a
bounded cumulative sum of the displayed divergence terms
as in Q189. There is no proof of sufficient gain. In
particular, merely splitting a uniform start into two
independent long blocks can leave the other block almost
pair-uniform at either conditional score evaluation.
To renew menus one can change the partition and start
from the actual preceding product represented by a
polynomial-state machine. For a changed partition the old
law may be correlated across new blocks. Recompute the
actual score and keep the better law in that case; the
product divergence identity cannot then be invoked for
the proposal.

## 4. A boundary and finite evidence

Use three wires with the two low bits u and final bit t;
four slots for the algebraic normal form of the shift
t -> t XOR a(u), with no-op for a missing term. Compare
uniform a on the even and odd parity classes of its
four-bit truth table. Each pair of inputs sees at most
two table bits, so the two pair actions coincide.
Against the zero shift S is the mean of four signs.
On the even class two of eight tables have |S|=1,
the others zero. On the odd class |S|=1/2 always.
Both have mu=1/4 but after size bias the means are
1 and 1/4. Matching only pair moments can therefore
remove *every* perfect path. A fourth-moment objective
protects one further step as in (190.3), not all steps.

[Implementation](word_quadrature.py), [check](
check_word_quadrature.py), [record](word-quadrature-results.json),
[boundary check](check_word_refit.py). From the root on
146675c plus drafts, Python 3.14.4, standard library,
deterministic:

    python3 -B experiments/20261219-xio-direct/check_word_quadrature.py
    python3 -B experiments/20261219-xio-direct/check_word_refit.py

For the five-letter four-slot test, each slot may carry
any of no-op or the four terms. Conditional sums use
the sixteen possible accumulated shifts. Four bit
indicators and six pair products suffice, since each
pair event depends on at most two Boolean values.
Comparisons to 20,000 directly enumerated path terms
and 131,072 pair-action entries all passed. For each
of 16 target shifts the original uniform law reduced
from 625 paths to 11, improving E X^2 strictly.
The size-biased laws reduced to 7-9 words without
improving that moment: on their supports X is 1/4
or 1, so X^2=(5X-1)/4 is already fixed by E X.
This is finite arithmetic only, not a general score
guarantee or security test.
