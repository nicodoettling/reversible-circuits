# Q146: independent check of rare good rows

21 December 2026 at 146675c with the experiment delta.
[Q146](../rare-rows.md), SHA-256
7cf88cc91c07680f23d9edbe8d66252228224a48e465607c666d3043154e15a6.
**Keep the transfer. No blocking error found.** Single-reader
audit, conditional on its cited implementation inputs. No proof
that a deterministic bank attaining (146.1) can be found for all
short endpoints. [Smaller unconditional result](rare-bank.md).

Use the [December B](../plan.md) target, positive distinct-wire
n-bit NOT/CNOT/Toffoli, rightmost gate first, N=2^n, arbitrary
fixed polynomial source bound s. Fix rational 0<lambda<=1/4,
positive integer c, r=floor(n/128), J=2^r, h=61r, H=2^h,
k=62r, l=63r, L=H/J, rho=(n+1)^(-c) and
tau=2^(-floor((1-lambda)r)). This is deterministic synthesis
for P, not uniformity on a fiber.

## 1. Questions and interpolation

* With g=ceil(log2(n+2)), p=ceil(r/g), R=p 2^g, Q146's
  q obeys q>=2^22 R rho^(-4) eventually, log q=O_c(log n).
  Thus q^p(q-1)=2^O_c(n), including even the last short
  chunk. A frame, an ambient direction with basis, a full
  affine chart of dimension 63 over E and any fixed number
  of these choices all cost O(n) bits. Even enumeration with
  the ignored bits, every address, every bit, both directions
  and every chart remains polynomial in N,s. No enumeration
  of arbitrary binary changes of basis is required here.
* Fix a good (F,u), a slot i and junk. The sign of m is fixed
  prior to selecting the trial. A single uniform shift makes
  the address tail uniform for this fixed input. For each
  nonzero t the point I+t(Z0-I) is uniform, so the raw mean,
  even keeping Z0=I, is at least rho. Dropping that event
  loses at most q^(-p). The chance of a nondegenerate line
  of mean >=rho/2 is at least rho/2-q^(-p)>=rho/4. Conditional
  on normalized direction and shift, the location t_* is
  uniform nonzero. After reindexing all readings, hence all
  lists and the fixed minimum-weight relation, are independent
  of t_*. This uses a **fixed** deterministic bank, not new
  responses fitted to the anchor. It does not condition on other
  slots, on the true reference, or on passing a trial test.
* Parseval over the q-1 nonzero forms gives squared sum
  q/(q-1) and list cap 32/rho^2. On the high-mean event at
  least a rho/4 fraction of the q-1 lists contain the true
  value, more than W=floor(rho q/64) locations. Also
  (W+1)^2/(2R)>32q/rho^2. Division in Y and additivity
  of weighted degree force a simple factor Y-d(T) by
  minimality; the derivative on that curve is nonzero
  as a polynomial, not necessarily at every point.
  At a simple point the [Q117](../compact-parity.md)
  truncated lift through degree R is unique. If the true
  factor is absent then even the initial substitution
  can pass at <=W locations. Empty lists permit a nonzero
  constant relation and no answer. Thus the expected ternary
  vote is >=rho/4-2W/(q-1)>=rho/8. This handles collisions
  and characteristic two, with no division by a zero derivative.
* The deterministic weighted selection is per frame and
  uses the **true** signed ternary votes. With step rho/32
  each round reduces total mass by factor <=1-rho^2/256.
  A nonpositive cumulative vote leaves weight at least
  exp(-T rho^2/1024); the logarithmic gap is at least
  3T rho^2/1024-ln N>0 at the stated T. A single set of
  trials therefore works for every good address. Rational
  comparisons with common denominators suffice. The selected
  trials need not retain any uniform-location law.

## 2. Incidence and projection

Consider a uniform ambient point x, uniform 63-direction S,
uniform 62-subframe C in S and uniform w=(u,i), then b=x-Cw.
For fixed C,w the offset is uniform before conditioning on x.
Conversely a uniform chart through x uses a uniform extra
column outside C and a uniform t coordinate; slicing at that
t gives exactly the stated b. This includes parameterization
dependent flags. A row flag is constant as i varies, even
if the projection has collisions. Averaging over all frames
of a fixed unpointed row thus loses no dependence on the
chosen x within it.

In the ambient space of size A=J^129, point-line-point
centered eigenvalue is (A/J-1)/(A-1)<=1/J. The squared
norm lost in averaging to an unpointed line is nonnegative,
so the point term costs <=mu/J. Conditional on x the
up-down operator on j-directions and down-up operator
are mixtures of identity with the **same** uniform proper
neighbor (intersection dimension j-1). The latter has
centered norm lambda_(j-1) by transposition of the incidence
matrix under uniform measures. Hence

    1-lambda_j >= (1-a)/(1-b) (1-lambda_(j-1)),
    a=(J-1)/(J^(j+1)-1),   b=(J-1)/(J^(130-j)-1).

Here lambda_j is the centered squared norm for averaging
up. Through j=62 we have a>=b and the product of 1-a
is J^j(J-1)/(J^(j+1)-1)>1-1/J. The conditional term is
therefore <=mu/J on averaging over x, since squaring a
conditional mean of a flag costs at most that mean. Total
variance, not a triangle inequality, gives 2mu/J.

Chebyshev below tau/2 costs <=8/(J mu)<=8 J^(-lambda).
Union over n bits and Markov leave at least half the spaces
with the stated 16n J^(-lambda) exception cap. The probability
of noninjectivity is <=2^(1+63r-n)=o(1), so both requirements
hold for some S, separately in each orientation. Do not
recompute incidence conditional on injectivity. Since pi
is onto and pi restricted to S is injective, each projected
coset has exactly 2^(129r-n) ambient coset lifts. Minimizing
exceptions over each such fiber preserves the cap. On each
lift a greedy chart covers >=tau/2 of any remaining
nonexceptional set in expectation; exp(-2(n+1)) N<1.

## 3. Literal costs and endpoint

Put eta=lambda/2048 and b0=floor(eta n/16). Then
l<=floor((1/2-eta)n) eventually. [Q135](../flat-vote.md)
Section 5 gives an l-coordinate map of rank >=l-3 on
the context of dimension <=n-b0. Its kernel fits into
n-l extra coordinates. Complete once before each chart
change; keep the actual t inside junk and the actual i
in the input to each [Q134](../component-probes.md) call,
including on inactive branches. Hardwire only query data
and apply equality gates outside the call. Specializing
both i and t inside the word would not justify injection.

For each trial the J versions of a reading are disjoint by
slot; supply line data with the same selection. Apply the
sign and the H-entry reference **after** this selection.
Q117 Section 5 uses ranks of polynomial binary matrices,
unit-denominator truncated lifting and Boolean depth
polylog(n), so expansion multiplies input prices by
2^o(n). With the number of trials polynomial, the cost is
(H+J(L+1)) 2^o(n), including the exact good flag. Across
charts overlaps may occur; use [Q141](../prefix-laws.md)
Section 3 on the count of true terms (or twice that count
minus one), not XOR. The modulus size parameter can use
the full integer bound plus one. The local register has
linearly many bits. The union has no false positive and
missing exceptional ones cost a single sparse scan.

Per bit the sum is bounded by

    2^o(n) [ 2^(n-k) tau^(-1) (2H+J) + N J^(-lambda) ]
      <= N 2^(-lambda n/128+o(n)).

[Q32](../fixed-subcubes.md) charges at most 2^(5b0+o(n))
times this plus N 2^(-b0/2+o(n)). The two savings in
units of lambda n are 1/128-5/32768 and 1/65536, both
strictly larger than 1/2^20. All per-bit and finite
overheads fit. With public ties, the verification, finite
startup conventions, maximum with s(n)+6 at n>=2, positive
padding of lengths two and five and n=0,1 conventions
are the Q32 ones. On passing tables there is exactly zero
full-word gap including unequal spellings and repeated
calls. This is not a comparison claim on failed tables.

## Reproduction

Python 3.14.4, standard library, no randomness:

    python3 -B experiments/20261219-xio-direct/check_rare_rows.py

[Script](../check_rare_rows.py), SHA-256
0ccc443bbc7f1ed872415a2acdd3710bc9d02e087701f86478c3e0bdb478814c,
reproduced [the data](../rare-rows-results.json) byte for
byte. There were 21,760 point-space pairs, 64 injective
spaces, 256 lifted cosets, 25 weighted cases (one missed
at 64, last success at 71) and 7,680 exponent cases. This
is not an independent implementation or a test of discovery.
