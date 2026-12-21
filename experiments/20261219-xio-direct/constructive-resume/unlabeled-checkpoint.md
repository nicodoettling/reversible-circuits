# Q205 review checkpoint: order of erasure, selection and checking

Role 2 on 146675c with direct drafts. [Q205](../unlabeled-pairs.md),
[Q204](../common-weight.md), [prior audit](common-weight-checkpoint.md),
[contract](../plan.md). **Keep as a conditional transfer**. No
blocking error found in Sections 1-4. Below is a qualification
on what the distributional success alternative counts. This
is a proof audit, not a check of any implementation or an
assumption about the search. No new premise.

Use N=2^n, K=2^16, d=floor(n/K) or ceil(n/K), M=2^d,
B=2^floor(d/2), b=floor(d/8), J=2^b, q=2^20,
gamma=1/64, L=floor(J/(n+1)^2). All estimates are eventual
(b>=1, J even). Positive n-wire distinct-wire NOT, CNOT,
Toffoli words, unordered controls, rightmost acts first.
The matching algorithm is given only J distinct unordered
pairs with 2J distinct n-bit points, with the public bounds.
No assumption on its output on unpromised panels beyond
bounded work. A sign of length <=s(n) as in Q205 is an
existence promise; neither it nor its values may be used
as data in the panel search.

## 1. Dispersion

The trimming estimates use two different laws. The rival
array c is computed from v; rho, the block-label law for
sampling, is under w. Thus max rho<=B/M by the cap and
balanced block preimages, regardless of earlier choices.
The off-diagonal array c has no loops, total m<=1 and each
row and column sum <=1/B. Use a single 3-shear chart on
the d bits. For up to four distinct starting labels,
degree <=3 suffices for independent evaluations on any set
of distinct half-arguments (point indicators as in Q204).
The two failures to make the conditioning halves distinct
cost <=6/B + 6/(M/B); no conditioning on final distinctness
is needed for comparison with iid labels.

Consequently the squared two-norm of the bucket mass minus
the uniform law has expectation <=sum rho_z^2+O(1/B).
In expanding the squared mass of C, an overlap of the two
edges in any given roles has mass <=m/B. The total with
overlap is <=4m/B and for the rest two simultaneous bucket
equalities have probability 1/J^2+O(1/B). Subtract m^2/J^2,
not 1/J^2. The expected combined potential is therefore
O(J B/M + J^2/B)=O(M^(-1/4)), since B>=sqrt(M/2).
It eventually falls below the smaller of the two squared
targets. Cauchy uses J and J^2 respectively in **squared**
one-norm. A zero total m is harmless.

The O(d^4) coefficient bits are fixed by conditional means of
this potential. After forming the arrays (O(N M^2) rational
operations suffices), O(M^4) starting tuples and O(M^8) pairs
of states per shear suffice per conditional evaluation, times
poly(d) for the binary systems. The coefficient denominator
is dyadic with at most O(d^4) bits, multiplied by bounded
powers of common input denominators as in the Q204 audit.
Tuples with collisions are represented by their distinct
labels before the transfer, repeated half-arguments still
use shared coefficients. Hence deterministic cost is bounded
poly(N). For a balanced split f, the flat part of C vanishes
in f^T C f; its residual is bounded by the stated entrywise
one-norm. Add the separate diagonal <=1/q. This is valid for
all postselected balanced f without a union bound over them.

## 2. Honest panels and the uniform estimate

Each bucket has mass >=gamma/(16J) under w. Conditional
point probabilities are <=16JB/(gamma N); summing the
single-pair repeat risks gives <=16J^2 B/(gamma N)=o(1).
There are no cross-bucket repeats. On distinctness one bit
of the bucket index is constant on each pair and balanced
on the J pairs. Its polynomial cost is the current promised
source length plus the chart, in either orientation. Bucket
names are available only to the outer construction. Sorting
does not affect the score.

For a fixed H consider independent **two-point** observations,
one per bucket, before any discard. The pair product and
the pair mean are each in [-1,1]. Applying the stated
log-mgf argument to each statistic and using the Lipschitz
constant 2 of squaring there bounds failure by
4 exp(-J/(2*128^2)). No independence of the two statistics
is needed, and no assertion is needed that the empirical
squared mean is unbiased. The log word count is
O(log n + J log(n+2)/(n+1)^2)=o(J). This justifies (205.4)
for every adaptively selected length-L word, with the
unconditional exp(-Omega(J)) tail. An uncharged output
table used inside H would invalidate this count.

At D>=1/8 the guaranteed variance is >=13/128. Sorting
the **population** means of the returned sign, computed from
the known table, maximizes the balanced linear objective:
the shifted variables (1+f_i)/2 range over the unit box
with sum J/2. The fractional comparator (a_i-A)/2 for f
is feasible and has objective V/2. The loss under r rather
than uniform is <=1/128. Thus the checked signed mean is
>=11/256>gamma. One must still check this on the full table
on every attempted acceptance: the unobservable uniform
event is used for probability only.

## 3. Probability qualification and prices

For the worst-case promised-panel guarantee the distinct
and good event has probability 1-o(1); **multiply** this
by the success floor. For the average version require at
each reached call either success >=N^-C conditional on a
distinct panel, or probability >=N^-C of *joint* distinctness
and success before discarding. One may subtract the
exp(-Omega(J)) bad-estimate probability from that joint
success. Merely allowing success on repeated points to
count before subtracting an o(1) repeat probability would
not suffice for arbitrary C. This is how I read Q205's
discard and distributional alternative. A guarantee only
after averaging over unrelated earlier histories would
also not give the claimed bound per reached call. The updated
Q205 Section 1 states the qualification explicitly.

The dyadic caps for the 2J integer draws lose at most
2J 2^(-n^2) in total. The per-call chance of exhausting
ceil(4 n^2 N^C) fresh attempts is <=exp(-2 n^2) eventually.
Weights have the same rational cost as Q204. After a successful
check, f composed with h has fixed values on all proposed
labels; its potentially large table is generation data only.
The signed gain against v and the conditional rival law
therefore follows by precisely Q204 Section 3, not by using
w as the expert law.

Using the prior physical lemmas in Q204 Section 4 as inputs,
the reader exponent before prefixing is <=1/16+1/(8K)+o(1),
and the half scan adds 1/2, still strictly below 5/8. After
prefixing use the sum of lengths before the probe, giving
<=5/8+1/16+o(1) for the reader, with the same retained menu
and prefix invariant. The Q112 recursion has fixed depth
20K, so the number of reached searches is polynomial in N
and the enlarged source bound stays polynomial in n. Couple
equal tables with the same coins throughout. On success
the whole positive word is identical even at unequal source
lengths; the negligible failure probability covers the
verified source fallback and any polynomial in N number of
fresh calls including both descriptions as side information.
The Q204 eventual common length and finite exceptions are
unchanged.

**Remaining obligation:** the capped panel algorithm itself,
not chart generation, concentration or decoding. See
[unlabeled closure](unlabeled-closure.md) for a construction
and its remaining rank and separation gap.
