# Q142 frequency and guarded transport audit

21 December 2026, 146675c with the experiment delta.
[Q142](../frequency-transport.md), SHA-256
d3a455aaf6a810240fd7eb3e59c77cfd81059490fc79265f3cf4e7a3d72b3170.
**Keep the transfer. No blocking mathematical error found.
One finite-check discrepancy, since fixed:** the first script
used a non-strict comparison where the proof correctly requires
a strict one.
Independent single-reader check, conditional on the public
experiment and the stated synthesis inputs, no unrestricted
coverage claim. Use positive distinct-wire n-bit NOT/CNOT/Toffoli,
rightmost gate first, N=2^n, any fixed polynomial bound s,
[December B](../plan.md).

**Recheck.** The updated note at SHA-256
0e5bbec91bec41ac03f1837a55143dece45c1bf9dd814b419c3e02f0b9f3da8a
records the fix. Reran the revised script at
45813f7ec1980af2c21c3fecbc33873ff8ccc3938515a4da3e197131339adfe3
with the same command below. It uses strict comparison and
reproduces the revised data byte for byte, with [true,false]
on the regression and unchanged earlier counts.

## Equality at the threshold

In [choose](../check_frequency_transport.py), the comparison
of 2*w*signed_count with t must use **>**, not >=. The
particular examples count wrong votes as zero and have no tie.
Here is a regression satisfying all the proof's conditions:
take W=8, P=identity, the other path one NOT. Give probabilities
20,12,17,15 over 64 to positive and negative identity, then
positive and negative NOT. For every x the two unsigned
frequencies are 1/2, and the signed values are 1/8 and 1/32.
Take K divisible by 32 as in the actual algorithm, and repeat
a block with counts 10,6,9,7 over 32 in the same order. All
prefix lengths in Section 2 are multiples of 32. The empirical
signed means are 1/8 and **1/16**, within 1/(4W). Both images
occur early and both receive scale 1/2. With >= the first
occurrence of **both** passes. The strict comparison in the
note rejects the NOT. W=8 can occur e.g. for n=8, eta=1/16.
This is an arithmetic check, not a large-n printer test.

## Sampling and literal tests

For either variable Z the bound on exp(a Z) before centering
gives 1+a E Z+a^2 p, hence exp(a^2 p) after centering. This
does not assume |Z-E Z|<=1. At the smallest r the signed
choice of |a| is 1/32. The one-tail exponents are at most
-K/16 for the first rule and -K/256 for the third. The
unseen-image probability for the second is <=exp(-K/2).
The O(N^2 (n+1)) union fits since K/256=16(n+1). All counts
are integer on the specified grid. Given the prefix of one
partially fixed path, compute its own three probabilities with
sign and unsigned suffix expectations. For each requirement
the other as-yet-unfixed draws in its prefix have their original
law. Adding *individual* failure probabilities is correct even
when the list prefixes coincide. The product denominator to
power K W^2 has polynomially many bits; conditional choices may
use reduced rationals. A minimizing positive-probability edge
exists. Thus no random tape is used in the compiler.

For p>=1/W, scale assignment gives p<=2 f<=4r, and r<=3p/2
unless default; default still gives r<=p. For p<1/W only
p<=4r is needed. The true answer is present in q_r and has
empirical signed mean >=3/(4W); any other image has mean
<=1/(2W). A unique first occurrence results, including the
f=1 case. The denominators W/2 for the approximate signed
expansion must be the *chosen normalization*; filling unused
weight by cancellation is important for a positive wrong entry.

The calls of [Q134](../component-probes.md) at a pinned c are
injective on the entire suffix. Equality to a proposed image
uses two words and poly(n) overhead. Scale membership takes at
most two comparisons; no earlier occurrence and signed threshold
take one each. In [Q141](q141-audit.md) use the bit bound for
**the full shifted integer**, say B=ceil(log2(4 t_r+2))+2 for
these counts. This includes subtraction for strict comparison
and exact tests at zero. Throughout, the modular cycles and
the four fresh labels fit in the m bits. Each controlled triple
costs (L+1)t_r 2^o(n). Since q_r t_r=K^2 W^2, summing over
the d+1 levels costs (L+1) W^2 2^o(n) per c, not a third W.

## Guard and final exponent

If the target wire is in the prefix, both endpoints of a
swap have identical prefix after deleting that wire. Thus a
test against the two deleted strings removes **both** ends
of every prohibited swap even when the deleted strings are
equal. For a suffix target use the unmodified prefix. Intersect
with the old controls and partition the complement into disjoint
subcubes. Overlapping positive and negative literals must be
merged or rejected before using the borrowed-wire rule. The
completed gate fixes both helpers, irrespective of how a
temporary borrowed bit moves during the implementation. For
a trajectory avoiding the helpers at the *original* gate
boundaries, induction gives the same trajectory in the guarded
word. This is the only agreement required.

Only selected trajectories contribute to the averaging
2(L+1)/(D-1). A dropped triple changes exactly three entries;
bi-invariance gives <=3e_c even with collisions. All retained
triples for this c are disjoint: their middle labels are
different images, none in a helper region. After replacing
both V factors the cost is <=6e_c. In the ideal product at
most e_c pairs involve a discarded input, and comparing
one transposition to another costs <=4, giving <=10e_c.
Summing distances over c does not require the nonideal
products to commute. Each factor is even for large n, so
the final sparse residual is even. This step does not depend
on the number of occurrences that were never selected.

For fixed rational 0<eta<=1/16 with L<=N^(eta/4), both D W^2
and N/D are O(N^(1-eta)). The modification, conjugation,
repetition over c and **one** repair per suffix direction
therefore cost N^(1-3 eta/4+o(1)), with room for polynomially
many products. [Q24 Section 2](../orbit-copies.md) applies to
P^(-1) with k=floor(eta n/2), d0=floor(k/100), taking the
suffix directions independent. Its second summand has saving
at least .22 k-O(1), the first d0; the latter is eta n/200
up to O(1), enough for the eta/400 announced. Invert back.
Deterministic verification, finite conventions, padded source
on failure and publication claims agree with Q32. As in Q141
one needs a finite public DAG of polynomial description bit
cost, not merely a small signed norm.

Python 3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_frequency_transport.py

The script, SHA-256
40ceb115ec8cdcc53b9d5f9cdbe91248c2cfca8bc3c6f4f1be78c2165a792704,
reproduced [the data](../frequency-transport-results.json)
byte for byte: 71,705 scale cases, 31,356 helper choices,
32,044 bad occurrences and 45 full conjugates. Its individual
gates are permutations, not an expansion of the mixed-control
or CRT implementations. The first unproved step is (142.1)
for a public generator on all short endpoints.
