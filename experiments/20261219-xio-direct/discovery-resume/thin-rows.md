# One affine subsample per row, then print exact selection marks

2026-12-21, role 1 at 146675c. [Q139](../sampled-cut.md),
[set paths](unordered-samples.md), [Q110](../sorted-mixture.md).
**Keep: unconditional sampling, selection and local algorithms.
Conditional transfer, not a solution to general overlap.**

There is a different reason to forget the matching. It is
enough to hit an exponentially small fraction of blocks, with
no score at all on every other block. In particular the
most frequent wrong image can occur almost everywhere. Mark
the *winning blocks* from the public table and pay one bit
per block per word. No majority, inference of a rival label,
or accuracy of the solver outside the unordered sample is
required. The sample below has only O(1+H/n) distinct row
choices for an H-bit class; each expands independently to a thin affine
subflat. This is not a claim of O(1+H/n) **points**.

## 1. Parameters

Use the [December B](../plan.md) contract, positive distinct-wire
n-wire NOT/CNOT/Toffoli, rightmost gate first, N=2^n, any fixed
polynomial source bound s(n). Work at sufficiently large n. Fix
a rational 0<lambda<=1/64. Write

    r=floor(n/8),    J=2^r,     K=N/J,
    d=floor(lambda n),   M=2^(2d),    tau=2^(-d),
    a=floor(lambda n/1024),    gamma=2^(-a),
    alpha=min(1/16,20 lambda).

Partition by the first n-r bits into K parallel rows of J slots
each. No randomness in this partition. Fix the true permutation
P and a public class C of at most 2^H permutations containing P.
Take H a positive integer <=N^(.55) and

    h=ceil(4(H+n)/a),       D0=floor(h M tau / 2048).

For any set U of >K tau rows choose h different rows uniformly
without replacement (there are enough). Independently in each
chosen row mark M slots by the rule below. Take X the unordered
union of the marked points, Y=P(X). Only the pair of sets is
needed for the path task, not the pairing or any slot names on
Y. A permutation Q wins a row if it differs from P in <=tau J
positions there.

**Simultaneous guarantee.** Except with probability <=2^(-n),
every Q in C with

    |Q(X) minus Y| <= D0                                         (1)

wins at least gamma |U| rows of U. The same holds for any fixed
public U conditional on earlier history before the sample. In
particular choices of Q can depend on the entire marked sample,
not just the unlabelled outputs. We will not condition the
comparison on this good event.

### A short seed per row

Use a binary Toeplitz matrix A of size (r-2d) by r with
independent fair diagonals, conditional on full row rank, and
an independent uniform offset b of length r-2d. Mark j when
A j=b. There are exactly M marks, each with probability p=M/J.
For distinct j,j' the probability that both are marked is at
most 2p^2. Before conditioning A(j+j') is uniform: each row
uses a fresh diagonal at the first nonzero coordinate when
exposed in suitable order. The same argument for the transpose
and a union bound give rank failure <=2^(-2d). Now condition
and use independence of b. A seed has O(n) bits. A list of
accepted row names and seeds thus has O(H+n) bits, even when
the expanded sample has exponentially more points. No such
short representation of its image under P is asserted.

For every B of L slots the number Z of marks in B has mean
p L and variance <=2p L: conditional on A its mean is p L,
so conditioning on full rank increases the *unconditional*
pairwise-independent variance by at most 1/(1-2^(-2d)).
For clarity we use the safe bound **2p L** below.

## 2. Why spill between rows is allowed

Fix a candidate Q winning <gamma |U| rows of U. Write
pi=P^(-1) Q. With probability at most 2^h gamma^(h/2)
at least half the h rows are wins, by choosing the successful
indices in the draw without replacement. Otherwise fix these
row names; at least h/2 rows each have more than tau J moved
points. Call them bad.

There is a subcollection I of >=h/16 bad rows such that for
each i in I at least half the moved points in i have destination
in i itself or outside I. Indeed include each bad row independently
with probability 1/4. Conditional on inclusion of i, the expected
fraction pointing to a different included row is <=1/4, so
at least half the time that fraction is <=1/2. Discarding
offenders only helps. Taking the expected number retained
proves existence.

Expose all marks outside I. Their number is <=h M. Since pi
is a permutation, at most 4h M/(tau J)=o(h) rows have >tau J/4
moved points aimed at such marks. Discard those rows from I
for purposes of counting, but do not use their marks. There
remain >=h/32 rows i, each with a fixed set B_i of >=tau J/4
moved points whose destination is either unmarked outside the
original I or is in i. The argument does **not** condition
any of the retained rows on the random marks of another
retained row.

In such a row let L=|B_i|. With probability >=1-8/(p L)
at least p L/2 of its points are marked by the variance bound.
Points in B_i going to their own row with both ends marked
number in expectation <=2p^2 L, so the probability of >=p L/4
of these is <=8p. Thus except with probability

    8/(p L)+8p <= 32/(M tau)+8 M/J <= 2^(-d/2),

the row contributes at least M tau/16 distinct points of
X whose images under pi miss X. These tests are independent
over the retained rows, conditional on the outside marks.
Under (1) at most h/128 rows can contribute M tau/16 each,
so at least h/64 tests
must fail. The total failure probability over candidates is
at most

    2^H (2^h 2^(-a h/2) + 2^h 2^(-d h/128)) <= 2^(-n)

eventually. In particular fitting all selected points **as
a set** suffices. The power of two in M gives exponential
confidence in each independent row from pairwise moments,
not an assumed independence of slots or of spill events.

## 3. Adaptive covering and printing

Suppose we can return a common or statistically compared
candidate Q in C satisfying (1) on every such task. We use
the path format in Section 4 for explicit sufficient conditions.
Initialize U to all rows. While |U|>K tau, request a fresh
candidate as above. Scan the common P and Q to mark exactly
the winning rows of U; require at least gamma |U| wins and
retry with fresh row names and seeds on failure. Remove those
wins permanently. Within

    R=ceil((n+1) 2^a)

successful iterations the loop ends, since (1-gamma)^R<=
exp(-n-1). Preallocate n^2 trials per iteration. The chance
of no successful draw within an iteration is <=2^(-n^3)
from the conditional guarantee. Exact uniform row sampling
and matrix rank conditioning use bounded binary rejection,
at most n^2 attempts per draw of an integer or matrix,
with fallback on exhaustion. All exhaustion probabilities
together are negligible in N. Use the same error accounting
for a bounded number polynomial in N of adaptive candidate
calls: couple on the same history, compare the **entire**
new answers before tests, and charge failures separately by
a common dummy. In particular 2^(-n) alone would not have
been a negligible error bound.

Each iteration needs just one additional literal flag word.
Toggle a designated slot bit on the marked prefix strings,
using a disjoint scan and borrowing another slot bit, as in
[Q24 Section 1](../orbit-copies.md). Its cost is poly(n) K.
XOR with the corresponding input bit gives the flag. At most
one flag is true at any point; take that candidate's full
image, defaulting to the first if none. This is one-hot with
depth O(log(R+1)) and more precisely <=2 ceil(log2(R+1))+O(1)
using a binary De Morgan OR and the disjointness. Wrong answers
occur on <=2 tau N points, including uncovered rows.

For candidates of literal price <=N^(1-alpha), this fits
[Q110](../sorted-mixture.md) Sections 1-3: 2R<=N^(alpha/1000),
the depth is <=alpha n/16, poly(n) K<=N^(1-alpha), and
2 tau N<=N^(1-alpha/100) eventually. There is no need to test
which prediction equals P at execution time. Q110 supplies
an exact same-wire word of eventual common length
2^floor((1-alpha/20000)n). Verify and pad with its public
length maximum with s(n)+6, two- and five-letter identities,
and finite conventions (n=0 empty, n=1 parity). On any
failure use padded source. Thus on the stated condition
all tapes are exact, work is bounded poly(N,s), and output
distance is negligible in N with both equivalent spellings
given, including unequal lengths and poly(N) fresh calls.

## 4. Path size, time sharing, and first gap

Apply the core format in [the unordered note](unordered-samples.md)
with 0<=b<=floor(n/2), q=2^b, T,B,H=T B as there. Now q
may be exponential. The same bounds count all completions;
H<=N^(.55) eventually, and implementations cost poly(n,s) q
by the same borrowed-wire construction. The price and the
polynomial-in-N time bounds still hold. In particular b=0
needs only O(1+(s+1)log(n+2)/n) distinct sample rows.
For q near sqrt(N), h=O((s+1) q) and the number of marked
points is O((s+1) q 2^(2d)). For any specified eta of Q139,
choosing 2 lambda<eta makes this smaller than its sample
even at that q, in a different path format and with a
different final exponent. Repeated controls are unrestricted.

Use the exact set operation, or give each layer the error
budget floor(D0/T) as in the lossy variation there. The
one-layer algorithm is still polynomial by weighted matching.
All repetitions of a time interval are charged only **once**
against (1), as the child errors add within one returned
product. It suffices to attain the specified score overlap
on the resulting closed interval tasks, with all current
choices of U. The normalized middle set need not preserve
any row names, masks, or correspondence to a particular
row of P(X). There is no assertion it is itself a union of
affine subflats. The rule has to work after all replacements.

This last operation remains **unresolved**. The result uses
low entropy and injectivity to reduce the number of independent
challenges and permits both relative endpoint errors and
very weak coverage. It does not turn a short description of
the initial X into a method for choosing a common middle set.
Paying for arbitrary direct interpolation on all expanded
points would again outgrow the entropy count.

**Finite checks.** See [audit](q139-audit.md) for checkout
and command for [the script](check_time.py) and [raw counts](
time-results.json). For slot widths 3 through 6 and every
strictly smaller positive row count, 2,600 Toeplitz matrices
and 498 nonzero-difference cases checked rank failure and
conditional collision bounds. For the lossy variant on six
points: 46,080 greedy partial matchings and 3,696 equal-size
ball intersection cases. These checks do not establish the
asymptotic sampling or score bounds.
