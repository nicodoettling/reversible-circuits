# Q208. Paying for the number of large errors, not their magnitude

21 December, 146675c with direct drafts. [Contract](plan.md),
[Q206](corrected-tests.md), [Q207](batch-lift.md).
**Author algorithm and conditional transfer.** No new assumption.
The quantitative condition on the actual histories remains open.

## 1. Statement

Use the Q207 opposite-panel problem and counting inner product:
N=2^n, any fixed polynomial bound h>=1 on positive distinct-wire
NOT/CNOT/Toffoli words (internal blank, rightmost gate first).
Use a designated output wire, the Q206 centered score S,
tau=2^(-ceil(15n/32)), and k=1. Use the actual residual
Y=(Id-P_I)1, I=I_2(B), T=(Id-P_I)(1-S). Let y=||Y||^2>0.
Test for the literal exit on Y first. On a miss use any
computable Q207 proposal X(z) with

    E X = mu = T Y.

For example, Section 3 there gives one with one stored
width-one atom per chosen auxiliary string. Each realization
is in the span of transformed fresh tests. Use the **uncentered**
second-moment operator on the space of all gate paths,

    K=E X X^t,   eigenvalues l_1 >= l_2 >= ... >= 0,
    F=sum_i min(1,l_i/y).                                        (208.1)

The algorithm never forms K, never computes these eigenvalues
and is not given their eigenspaces. The original sufficient
budget d/y=tr(K)/y in Q207 can be much larger than F.

**Result.** For any fixed polynomial-in-N integer budget q>=1
with F<=q at the current round, select O(q log(2q)) realizations
giving an energy drop **strictly greater than 1/8** with
probability >=3/4, eventually. Each realization costs its actual
raw channels. Time and fresh caps are polynomial as in Q207.
There is no dependence in the number selected on the bit lengths,
the largest eigenvalue, or the ratio of largest to smallest
positive eigenvalue. The *work* does charge bit lengths.
Check the actual decrease before accepting.

We first remove some directions using actual tests. It suffices
to reduce the remaining second moment, not to recover the
original hidden solution or even approximate every original
test well. The next calculation is stated on real vectors; all
operations in the algorithm itself use rationals.

## 2. A random selection independent of the largest eigenvalue

Write p_z for the law of z. Start with no selected columns.
At stage i let P_i project onto the span of the i selected
realizations, Q_i=Id-P_i and

    D_i=E ||Q_i X||^2=tr(Q_i K Q_i).

If zero, stop and pad the remaining D's by zero. Otherwise
select a new column X(z) with probability

    p_z ||Q_i X(z)||^2 / D_i.                                   (208.2)

Take t=2q steps. With probability at least 7/8,

    D_t <= 192 q^2 y.                                           (208.3)

Here is a proof that avoids any dependence on the original
trace. The exact product identity is

    E product_(i=0 to t-1) D_i = t! e_t(K),                       (208.4)

where e_t is the elementary symmetric polynomial in the
eigenvalues. Indeed the D factors cancel the conditional
normalizations. The product of successive squared residuals
is the Gram determinant of the ordered selected columns, by
orthogonalization. Dependent tuples contribute zero, including
an early stop before t. Summing the determinants weighted by
the independent p_z's gives the right-hand side: take the
matrix with columns sqrt(p_z) X(z), expand each order-t
principal minor of its product with its transpose into
squares of minors, and then sum first over row sets. Each
unordered column set occurs in t! orders. The sum of principal
minors is the coefficient of x^t in det(Id+x K). This argument
is not an algorithm for evaluating a high-order moment.

Let r count eigenvalues >y. Then r<=q and the remaining sum
is <= q y by (208.1). On every history

    D_i >= sum_(j>i) l_j,

since a rank-i projector captures at most the sum of the i
largest eigenvalues (in the eigenbasis the diagonal entries
lie in [0,1] and sum to at most i). Thus the first r factors
in (208.4) are at least product_(j<=r) l_j together. The
rest are each >=D_t by nesting. On the other hand

    e_t(K)/y^t <= product_j (1+l_j/y)
                <= 2^r exp(q) product_(j<=r) (l_j/y).

Consequently

    E (D_t/y)^(t-r) <= t! 2^r exp(q) <= (24 q^2)^(t-r).

For the last inequality t=2q, t-r>=q and exp(1)<3.
Markov gives (208.3), also when r=0 or t exceeds the rank.
The large factors cancel by the *lower* bound on the first
traces, not by an upper bound on the original data.

## 3. Deterministic cleanup and a batch with a free head

Discard a trial exceeding (208.3). For any current P with
Q=Id-P, let W(z)=Q X(z), A=E W W^t, d=tr A. Until d<=2 q y,
choose a z of nonzero residual satisfying

    <W(z),A W(z)> / ||W(z)||^2 >= tr(A^2)/d.                     (208.5)

The right side is the ratio of sums with p weights.
Condition on auxiliary letters to keep the ratio at least
this large, discarding zero denominators. Adding the actual
column to P drops d by exactly the left-hand side, because
the new projector direction is W(z) normalized.

Decompose K into its first r eigendirections and the rest.
The latter part after Q still has trace <=q y. Therefore
the former part after Q has trace >=d-q y and rank <=q.
The trace of a product of two positive semidefinite matrices
is nonnegative; applying Cauchy-Schwarz to the former part
gives tr(A^2)>=(d-q y)^2/q. While d>2 q y the drop is at
least d/(4q). Use at most 4q ceil(log2(192q)) such steps:
starting at (208.3) this is enough. If d is still too high,
return blank for this trial rather than increasing the cap.

Freeze P. **Do not discard the known mean in its span.**
Use the Q207 batch with q independent draws of

    X'(z) = P mu + Q X(z).

It has mean mu and second moment about mu at most 2 q y.
Therefore (207.4) holds at delta=1/8 for tau<=1/4: in units
of y^2 its surplus is greater than or equal to

    (3/4)^2 - ((5/4)^2+2)/8 > 0.

Use conditional choice as in Q207 to realize these draws.
The term P mu and every P X(z) use only the already selected
columns. The final combination is thus in the span of the
images of all charged raw tests. It is not necessary to
store a single projection coefficient for a later round.
If d=0 the same argument works with just P mu.

## 4. Actual computation and use

For (208.2) compute prefix sums of p_z ||Q_i X(z)||^2 and
draw the successive letters with those conditional masses.
For (208.5), in particular, the numerator for a prefix v is

    sum_(z starts with v, z') p_z p_z' <W(z),W(z')>^2.

The full sum is tr(A^2). These are contractions of at most
two independent strings with a fixed number of copies of
gate paths. Use just the pair of auxiliary letters where the
same factors must agree in both copies of a squared inner
product. Apply P by the Gram matrix of an independent
sublist of the selected original X(z)'s. Never store the
iteratively projected W columns for these solves. Keep
the old I fixed throughout. These operations have the
polynomial bit and work bounds of Q207, with a fixed
additional level of Gram solves. No determinant of order
t over implicit data is requested.

For a maximum auxiliary alphabet size a and h sites, floor
the nonzero conditional probabilities to multiples of 2^-b,
assigning the remainder to the first positive letter. Take
b=ceil(log2(16 a h t)). Each transition has total variation
error <=a 2^-b and never selects a zero-mass letter, including
at tiny conditional probabilities. Coupling up to the first
difference costs <=1/16 overall. Thus actual success probability
under (208.1) is at least 7/8-1/16>3/4. The cleanup and final
batch are deterministic. As always the bounds and the success
test are public; an estimate of F is not used as a certificate.

At each round take for instance n^2 independent attempts from
the same input and use the first actual success. If at every
necessary nonexit history there is an offered proposal with
F<=q, conditional exhaustion has probability <=4^(-n^2).
Use a polynomial number of public proposals, their own
declared caps and Q207's O(h log |G|) accepted round limit.
As in Q206, the condition is needed on enough reached two-class
panels, not on all arbitrary matchings. The resulting transfer
would use the same eventual common length
2^floor((1-1/5120000)n), checks and fallback as Q206.
Those steps, not the energy bound alone, give the conditional
comparison of the full printed words with both spellings and
polynomially many calls.

**What is still needed.** The capped sum (208.1) must be
controlled for an actual menu at a fixed polynomial budget
on the necessary histories, or one needs a different exit.
One sufficient condition is an arbitrary (even unknown)
rank-r subspace leaving trace d outside, with r+d/y<=q:
projection onto the leading r directions minimizes that
trace. This permits superpolynomial leading variances. It
does not by itself control a long sequence of independent
directions. In particular a matrix product of small width
for each sample does not entail a small value of F for their
law. There is no claim of general comparison here.

## 5. Exact finite checks

[Reference](check_batch_deflation.py), [output](batch-deflation-results.json).
From 146675c with direct drafts, Python 3.14.4, standard library,
deterministic, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_batch_deflation.py

These are vector-law checks, not laws asserted to occur on
actual panels. A rotated four-dimensional law includes a
duplicate and a zero column. Enumerate all positive histories
through rank exhaustion, check the trace lower bound, (208.4)
through order five including the zero at order five, and the
per-choice decrease in (208.5). Separately take a diagonal
spectrum 2^256, 2^128 and sixteen times 1/32, y=1, F=5/2.
Group equal axes and enumerate the exact probability and
weighted trace-product recurrences for t=6. Check (208.4)
at each depth and (208.3) at termination. Only the displayed
tail probability is converted to a float. Finally run the
conditional-ratio cleanup on a diagonal law requiring three
removals at q=4. The checks do not prove the premise (208.1)
on any unrestricted family.
