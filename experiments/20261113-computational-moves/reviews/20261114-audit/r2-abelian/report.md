# R2 Complete Abelian Audit Report

Frozen input: commit `733b2649eabe9a59af5a000a614245023680a704`.
Date: 2026-11-14. Role: R2, nonblind and correlated same-model review.
Source hashes and exposure are in input-manifest.md. No canonical input was
edited. This report is a review of that exact version, not final project
certification or a fresh-review certificate for any proposed repair.

## Decision And Scope

**REJECTED as a combined A1-A10 package without qualifications.** Several
elementary counting, bridge-law, Fourier, and exact planting statements
survive. The universal density lower bound has explicit small counterexamples;
the claimed sharp quiet-planting budget is false; and the factorization
obstruction and LPN dictionary are overclaimed without additional hypotheses.

`ACCEPT-scoped` below means the stated mathematical subclaim was checked in
the explicitly restricted model. It does not import acceptance of general
lemmas, an unproved hardness assumption, an unspecified algorithmic primitive,
or a newly suggested repair. `REJECTED` distinguishes false statements from
invalid implications; `UNRESOLVED` identifies the missing premise. The ledger
bundles some true and false subclaims, so a single undifferentiated label would
lose material information.

This is a foreground review, not a campaign. No descendants, installations,
commits, pushes, or map edits were made. Following the user's final direction,
new searches stopped after the concrete counterexamples and complete report
obligations were covered. No asymptotic classification was attempted.

## Frozen Model And Quantifiers

The input is an explicit n-by-M binary matrix; symbols are labeled columns,
not distinct group elements. Zero and duplicate columns are allowed. A word
has ordered product `A c(w)` in the translation group on `2^n` points.
Rightmost-factor-first is consistent with XOR. Use `M>=1`, `m>=0`; where
needed `n>=1`. Tests also include the trivial ambient dimension n=0.
Define `d_min({0})=infinity` when discussing an injective library.

`U_A(m;g)` is defined only if its fiber is nonempty. The public-A sampler
reduction concerns an algorithm that receives the challenge A and outputs
correct words over that A, with security quantified jointly over uniform A.
It is not a claim for every fixed matrix, for an adversarially selected
matrix, or for a word-first generated matrix distribution. Average-A hardness
does not become an unconditional hardness theorem for a named fixed library.

Complexity is measured in input/output bit lengths, in particular nM input
bits and m log M output bits, with independent unbiased bits as randomness.
Exact sampling is allowed expected polynomial time, not silently bounded
worst-case time. Security in a parameter lambda requires explicit n(lambda),
M(lambda), m(lambda), t(lambda), and an error negligible in lambda. A numerical
error 2^-40, or a fixed density tolerance, is not by itself an asymptotic
negligibility assertion.

## Claim-Addressed Verdicts

| Claim | Verdict on intake version | Exact scope / required action |
| --- | --- | --- |
| A1 | ACCEPT-scoped | Recurrence, cube Fourier expansion, fiber counts and conditional parity law for M>=1, feasible targets; pairing bound for even m, with (-1)!!=1 at m=0. Odd m has tau=0; the matching proof is not an odd-length proof. |
| A2 | ACCEPT-scoped law; UNRESOLVED as unqualified bounded-time primitive | BRIDGE telescopes correctly when W_m(weight c)>0. Table cost is an integer-operation count, not a fair-bit runtime bound. Exact implementation has expected polynomial bit cost. |
| A2' | REJECTED displayed universal lower bound; ACCEPT-scoped sampler | Full standard library is exactly samplable on nonempty fibers in expected poly(n,m) time. Lower bound fails for n=1 and for n=2,m=0. Cutoff interpretation is for growing n at fixed density tolerance. |
| A3 | ACCEPT-scoped identities and expectation; REJECTED unrestricted length-scale reading | Fourier formula holds even with rank deficiency and zeros. Evenness gives nonnegativity. Mean bound is not a per-library bound; M=poly(n) alone does not imply onset Theta(n/log n). |
| A4 | ACCEPT-scoped | Below d_min, every identity parity is zero. Odd m then gives an empty fiber, not a sampler with a defined target. m=0 is the empty word. |
| A5 | ACCEPT-scoped confinement; REJECTED unqualified reducibility / wrong-law consequence | Block parity preservation and Hurwitz multiset preservation are correct. Reducibility needs at least two feasible parity classes; one matching nonzero codeword suffices at even m, not odd m. Pseudo-mixing requires a nonnegligibly biased efficient event, not just unequal laws. |
| A6 | ACCEPT-scoped quantitative sampler reduction | Correct identity outputs plus the public parity test give success at least 1-2^n tau(m)-eps. It is useful only when this is a meaningful LCS success guarantee. |
| A6' | ACCEPT-scoped displayed bound; REJECTED 'any factoring implies finder' consequence | Conditional independence is valid for F(A,h) with independent coins and no access to B. Its max-parity upper bound can exceed 1. A positive/nonnegligible lower bound is an additional obligation. |
| A6c | UNRESOLVED hardness premise; ACCEPT-scoped conditional implication | A6 rules out public-library samplers only under a specified average-case LCS hardness assumption in parameters where 1-2^n tau(m)-eps contradicts it. No such hardness theorem is certified here. |
| A7(1) | ACCEPT-scoped | Exact TV formula and both bounds for even m, including m=0, uniform unconditioned A, and the specified joint distributions. |
| A7(2) | ACCEPT-scoped | Displayed t-dependent bound for every finite t>=1, even m; it can be vacuous. It is not a theorem that all t<=M-n are quiet. |
| A7(3) | ACCEPT-scoped inequality | Valid with rank-event probability under the planted word law. It gives no unconditional lower bound if this probability is zero or small. Its condition is sufficient, not a sharp boundary. |
| A7 prose / ledger A7 | REJECTED sharp-budget and general quietness assertion | Exact counterexamples at t=M-n; even parities occupy dimension M-1. Single-sample density does not imply joint quietness up to the alleged budget. |
| A7' | ACCEPT-scoped, not a reduction | Full-group alphabet with one symbol per element is trivial for m>=1 using m-1 samples and final inverse. m=0 is separate. This does not identify word-first sublibrary planting with fixed-public-library sampling. |
| A8 | ACCEPT-scoped counting / rejection law; UNRESOLVED literal primitive and empty targets | Saturation estimate is valid for feasible augmented affine spaces. 'Every library' does not mean every endpoint. Irrational envelope and exact fair-bit cost need specification; rational replacement is given separately below. |
| A9 | ACCEPT-scoped algebra; REJECTED unconditional identification with random [n,k] ordinary LPN | Random code needs a distributional premise; ordinary LPN additionally needs independent Bernoulli noise and a uniform secret. Code dimension is rank, not necessarily k. |
| A10 | ACCEPT-scoped existential relation | Correct ordered identity relation using a T-word for E. Does not prove hardness, uniqueness, efficient recovery of the noise word, or equality with A7's planted distribution. |
| A11 / first unproved step | UNRESOLVED | Intermediate weighted random-code sampling remains unresolved, but it is not the only missing premise: hardness, resource model, repeated-sample setup and distributional dictionary also need closure. |

The A5 ledger row incorporates A4; the ledger has no standalone A4 entry.
The section 7 table and section 8 programme consequences inherit every
restriction above. Their 'statistical for up to M-n words' and unrestricted
factorization conclusions must not survive by reference to the valid formulas.

## Counting, Bridge, And Cube Boundaries

A1 is an exact partition: each parity c has W_m(weight c) words and its
endpoint is Ac. Condition on the first symbol to obtain the recurrence; expand
the walk in the 2^M cube characters to obtain the Fourier formula. Impossible
weights or parities have zero counts. At d=0 or M the zero coefficient terms
are interpreted as zero, not as evaluations at an undefined weight. The
pairing proof applies to even m. For m=0 the count is one; a table integer
requires at least one bit, so the literal 'at most m log_2 M bits' should read
O(1+m log(M+1)), including M=1.

For A2, write d_l for remaining mismatch weight. A specific chosen symbol has
probability `W_(l-1)(d_(l-1))/W_l(d_l)`. The product is exactly `1/W_m(|c|)`.
Zero-denominator branches are excluded by feasibility. Feasibility is
`|c|<=min(m,M)` and `|c| congruent m mod 2`, for M>=1. The implementation
checks positive counts during the loop but does not explicitly reject an
invalid nonzero target when m=0 until its final assertion. This is not a
sampler for an empty fiber. Its rejection loop for the complement is used only
on a positive-probability nonempty-complement branch.

For the standard library and even m, the normalized defect is

```
theta_m = 2^(n-1) W_m(0;n)/n^m - 1
        = (1/2) sum_(i=1)^(n-1) C(n,i) (1-2i/n)^m.
```

This uses minimal period-two G_0 of order 2^(n-1), unlike A3's ambient
normalization. The identity is correct at m=0 with eigenvalue^0=1.

**R2-CUBE:** n=1 has theta_m=0 for every even m>=0, but the claimed lower
bound `n(1-2/n)^m` equals 1. At n=2,m=0, theta=1 and the claimed lower bound
equals 2. At n=2, even m>=2, theta=0 and the lower bound is 0. The proof
double-counts the middle level when n=2 and includes nonexistent nontrivial
levels when n=1. For n>=3 the lower argument is valid. The upper bound
survives for n>=1 and even m>=0. These are false-statement counterexamples,
not merely untested cases.

At fixed small density tolerance and n tending to infinity, the familiar
`(n/2) ln n + O(n)` onset is consistent with the surviving bounds. Its
additive constant depends on the requested error. Negligible-in-n tolerances
need a growing error allowance in m; the fixed-error length description is
not a negligible-error theorem.

## Rank, Parity, And Degenerate Libraries

For A3 let r=rank A and P be the even subspace of F_2^M, dimension M-1.
The generated translation group has order 2^r, not necessarily 2^n. The
minimal even-step subgroup is A(P), with

```
s := dim A(P) = rank([A; 1 ... 1]) - 1.
```

The ambient defect `2^n p_m(0)-1` can never be small at even m if s<n:
the endpoint walk stays in a subgroup of order 2^s. The character formulas
in A3 remain valid, but the density normalizations must not be interchanged.
The all-zero library has r=s=0, all words evaluate to zero (also at odd m),
and ambient theta=2^n-1. A zero symbol is legal; it is not an empty alphabet.
For M=0 there are no positive-length words; the only word is empty at m=0,
and the displayed normalized walk formulas involving division by M do not
apply. This case needs a separate definition, not substitution into A3.

The A3 expectation uses uniform unconditioned A, so it includes deficient
and periodic matrices. Its stated sufficient inequality follows from the
pairing bound `(m-1)!! <= m^(m/2)` at even m>0. It is a bound on a mean.
For example `Pr_A[theta>eta] <= E theta/eta`, not a claim that every A has
small defect. Conditioning A on full rank or generation changes that mean.

The sentence 'M=poly(n) gives Theta(n/log n)' needs a superlinear polynomial
regime. With M=2n the threshold, when attainable, is of order n, not
n/log n. With M=n+1, tau(m)>=2^(1-M) at all even m, so the mean defect is at
least `(2^n-1)2^-n`, near 1; no small-mean-density onset exists. These
observations refute the universal polynomial-library interpretation without
questioning the explicit sufficient inequality.

At saturation, endpoint reachability is the consistency of

```
[A; 1 ... 1] c = [g; m mod 2],
```

not merely g in im A or full rank A. **R2-REACHABILITY:** A=[1,1], n=1,
m=4, g=1 has rank A=1 and g in im A, but no parity-compatible c and no word.
A=[0,0], m=3,g=0 has two compatible parity vectors and eight words; g=1
is impossible. At short lengths affine consistency alone is insufficient:
A=I_4,m=2,g=1111 has its unique affine c=1111 but W_2(4)=0. Saturation
removes this last weight obstruction, not the affine-consistency obstruction.
For A=I_n, ordinary parity-compatible endpoints still require |g|<=m.

## Confinement And Search Reductions

A4 follows since a nonzero feasible identity c would have weight<=m<d_min.
At odd m this proves emptiness, not an all-even sample. A5 follows because
the difference of same-length block parities is a kernel element of weight
at most 2r. Hurwitz is adjacent symbol swapping, hence its exact orbit is
the multiset of labeled symbols, also when some columns coincide.

At even m, zero parity is feasible and any nonzero codeword of even weight
at most m supplies a second feasible class by adding symbol pairs. Then
confinement proves reducibility for a chain using only these moves.

**R2-ODD-CONFINEMENT:** n=4,M=5, columns (1,2,4,8,15) have kernel
{0,11111} and d_min=5. At m=5,r=2, 2r<d_min and a nonzero codeword of
matching parity and weight exists, but there is only one feasible parity
class. Its 120 words are all permutations of the five symbols; adjacent
swaps, which are valid length-two replacements, connect every word.
Thus the stated reducibility consequence without an even-m restriction is
false. This does not refute the confinement proposition itself.

The invariant pseudo-mixing assertion needs more care: for an efficient
event Z in parity space, the advantage is exactly the discrepancy between
the start and stationary probabilities of Z. A fixed wrong parity is an
efficient equality test when its missing target mass is nonnegligible.
Arbitrary distinct parity laws need not have a nonnegligible, efficiently
recognizable discrepancy. A start within negligible TV of stationarity can
have a 'wrong' parity law and already satisfy computational pseudo-mixing.
Inherited Lemma P gives the quantitative event bound, not the stronger prose.

For A6 the trivial parity probability is exactly
`2^n tau(m)/(1+theta_A)`, at most `2^n tau(m)` for even m. The efficient
test c!=0, correctness Ac=0 and |c|<=m give the finder reduction without
an ideal sampler in the reduction. If correctness only holds with probability
1-f, subtract f as well. Average joint indistinguishability of (A,w) suffices;
a stronger per-A advantage bound also suffices. A negligible eps alone does
not help if 2^n tau(m) is near or above one.

For A6', condition on A,h. Uniform B in [M]^r conditioned on h is uniform
on that fiber, and independent factorizer coins remain independent. Therefore

```
Pr[c(B)=c(F(A,h)) | A,h]
   <= max_(c:Ac=h) W_r(|c|) / |Omega_A(r;h)|.
```

This proves the displayed weaker bound with max over all c. The conclusion
is useful only if its average is bounded away from one (or gives the exact
success level prohibited by a named LCS assumption). For the weaker global
maximum its average is
`|supp p_r^A| max_c W_r(|c|)/M^r`; it can exceed one. Even r additionally
gives max W_r=W_r(0), so 2^n tau(r) is a sufficient upper bound, but its
smallness is not implied by density at the different length 2r.

**R2-FACTORING:** the already recorded 8-by-12 d_min=5 library (columns in
regressions-final.jsonl) has 67 reachable two-letter syndromes. Store the
first of the 144 ordered pairs for each syndrome: this is a correct length-2
factorizer on every reachable h. Every B and F(h) have the same parity, so
the finder always returns zero, and there is no nonzero kernel vector of
weight<=4. The displayed collision upper bound is 67/12>1, legitimately
vacuous. Choosing uniformly from each stored list instead even realizes the
exact PF0 law for h~p_2. More generally this lookup is polynomial for any
fixed r; no blanket obstruction to 'any factorization' follows.

The sampler impossibility A6c survives only conditionally on an explicit
LCS(n,M,m) average-case hardness hypothesis and a contradictory success bound.
The factorization impossibility needs the extra collision-entropy premise
above. Existence of solutions, allowed failure probability, input size,
parameter growth, and adversary class must all be part of that hypothesis.

The LPN connection is one-directional and needs independent Bernoulli(eta)
noise, independent of A and the finder, usually 0<=eta<1/2. For a found
nonzero c of weight w, inner product with a noisy sample cancels the secret
and has zero probability `(1+(1-2eta)^w)/2`. A successful randomized finder
therefore gives advantage at least p(1-2eta)^m/2 when it succeeds with
probability p and w<=m; on failure the test can use a fair coin. Both this
factor and p must be nonnegligible to contradict LPN. No ordinary decision
LPN assumption is known or certified by this report for the claimed window.

## A7: Exact Formulas Survive; The Budget Does Not

Let rho=rank of the t parity vectors. With q denoting a uniform word law,
both joint distributions have common support because even m gives at least
one identity word for every A. Their pointwise ratio is exactly

```
Null_t / Planted_t = 2^(n(t-rho)) (1+theta_A)^(-t).
```

This remains correct at rank-deficient and zero matrices and at m=0.
There is no hidden independent-samples-under-posterior assumption: under
Null_t the words are independent conditional on A; under Planted_t the words
are independent before A is generated, not generally after conditioning on A.
Confusing these two conditionings would invalidate the argument, but the
displayed proof does not do so.

For t=1 split on c=0, using theta_A>=0 and theta_A<=2^n-1. The absolute-value
signs in the proof are correct. The resulting exact formula and upper/lower
bounds in A7(1) are valid, even when its lower bound is negative. They also
give TV=0 at m=0, as required.

For A7(2), on rho=t use `(1+theta)^(-t)>=1-t theta`; bound the other event
by one. Given all words, rows of A are uniform on V-perp. A nonzero row
combination y^T A is uniform there, and the cube Fourier transform gives

```
E[theta_A | words] = (2^n-1) Pr[X_m in V].
```

This equality is for fixed words; the subsequent sum over subsets is an
upper bound because different subsets may give the same vector. In the next
averaging step, X_m is independent of the initially generated words, so
`Pr[X_m=c_I]=tau(m(|I|+1))`. Rank failure is likewise a union bound over
nonempty subsets. No false product estimate is used. The argument and
displayed inequality survive the new t=3,4 enumerations.

A7(3)'s argument is also valid: on rho=t>M-n, rank A<n, so theta_A>=1
and the ratio is at most 2^-t. Its rank probability is with respect to
the planted iid words. If t>M-1 then that rank event is impossible for
even-word parities, so the bound is zero. The text must not read it as an
unconditional positive lower bound.

**R2-JOINT, exact small counterexample:** n=1,M=4,m=8,t=3=M-n gives

```
TV = 550700607 / 1073741824 = 0.512879907...
single-sample upper bound = 65/512;
A7(2) upper bound = 33387448835/8589934592 > 1.
```

The finite inequality is correct and vacuous here; the appended quiet-budget
reading is not a consequence of it. At n=1,M=5,m=40,t=4=M-n, exact TV is
0.5619764324... . Full fractions are in the machine-readable output.

**R2-BUDGET, much smaller one-sample error:** n=1,M=17,m=1000,t=16=M-n
has single-sample upper bound within 10^-30 of 1/65536, but joint TV is
greater than 0.6103096260. The following exact rational calculation proves
the lower bound; it is not a Monte Carlo estimate or an inference from a
floating-point simulation.

Put L=M-1. First consider uniform parity vectors in the even subspace P.
The rank law of a uniform new vector in dimension d satisfies
`Pr[dependent | rank r]=2^(r-d)`. Under the planted law let rho be the word
rank and s the rank of the induced n-by-(L-rho) row matrix. Conditional on
rho, that matrix is uniform. Its endpoint mass is 2^-s, so

```
TV_saturated = E_(rho,s)[ (1 - 2^(t s - n rho))^+ ].
```

The script evaluates these finite rank recurrences in exact rationals and
cross-checks their approach against the literal small-matrix enumerations.
For finite m=1000 define
`e=2^16 W_1000(0;17)/17^1000-1`. The cube spectrum gives 0<=e<10^-30
and a pointwise relative error at most e from uniform parity on P. Therefore
planted joint TV changes by at most t e/2; null joint TV changes by at most
t e/(1-e), by conditioning each parity distribution on ker A intersect P.
The conditional arrangement law for a given parity tuple is the same in
both models, so this parity computation lifts to actual words. The exact
`TV_saturated - t e/2 - t e/(1-e)` exceeds 0.6103096260. Its full rational
value, e, and comparison loss are in R2-BUDGET.

The defect here is not merely the one-symbol offset in a proposed threshold.
The even subspace has dimension L; on rho=t>L-n, A restricted to P has rank
less than n. Then some nonzero y has y^T A equal to zero or the all-ones
vector. Either gives lambda_y^m=1 at even m, and theta_A>=1. Thus the same
rank-event obstruction can already apply at t=M-n. In the uniform-even
limit, t=M-n, and n growing with M>=2n, the independent-word rank probability
tends to one, not zero: its failure is at most sum_(i=0)^(t-1) 2^(i-L)
<2^(1-n). This observation explains the counterexample; it is not a claimed
complete classification or a newly certified replacement theorem.

### Actual Quantified Quietness Condition

The corollary actually licensed by the displayed theorem is:

```
B_t := t(2^n-1) sum_(k=0)^t C(t,k) tau(m(k+1))
       + sum_(k=1)^t C(t,k) tau(mk).

B_t <= epsilon  =>  TV(Planted_t,Null_t) <= epsilon.
```

For asymptotic statistical indistinguishability require B_t(lambda) negligible,
or another valid quantitative bound with that conclusion. At even m the cube
return probabilities are nonincreasing along even times, yielding the simpler
sufficient condition

```
[t(2^n-1)2^t + (2^t-1)] tau(m) <= epsilon.
```

In particular fixed t and negligible `(2^n-1)tau(m)` suffice for n>=1;
arbitrary growing t do not follow. This is a conservative sufficient bound,
not a necessary condition and not a sharp threshold. Single-sample error,
rank failure, parity dimension, and the actual t dependence must be tracked.
The word 'sharp' in the intake prose and ledger is rejected, not silently
replaced by a claim that M-n-1 is always sufficient.

### Public Versus Generated Libraries

Planting chooses all t words before generating A; exact sampling of each row
of V-perp is Gaussian elimination plus fair bits. It outputs a joint object,
and A's marginal is generally not uniform. A7(1) bounds that marginal change
too, by data processing, but does not change how the algorithm is called.
It is not given an externally supplied matrix A. Re-running setup generates
a different library; it is not a mechanism to answer later independent sample
requests under the old A. Nor does A7 provide online adaptive sampling, a
trapdoor, unbounded outputs, or a reduction from ordinary LPN to word-level
uniformity. A repeated-sample cryptographic interface must fix which of these
is required and its joint reference law. A7 does not authorize replacing the
fixed-public-library research goal with a generated-library one.

## Exact Sampling Primitives And A8

Sampling an integer uniformly below Q can be done exactly with rejection from
ceil(log_2 Q) fair bits, accepting with probability greater than 1/2. A rational
Bernoulli(a/b) uses such an integer below b. BRIDGE therefore has an expected
polynomial bit implementation with O(m min(m,M)) table integer operations and
integer sizes O(1+m log(M+1)); sampling and input/output work must be added.
Sets/complements can be handled by ordinary finite-list selection or the
implementation's rejection method. None of this proves bounded fair-bit
worst-case exact sampling.

**R2-FAIR-BITS:** A=I_3,m=2 has exactly three identity words (00,11,22).
Uniform probability 1/3 is not dyadic; no bounded-depth fair-bit computation
can produce that exact law. Thus an exact polynomial-time claim here means
expected time or a stronger random-integer primitive. A strict PPT sampler
can truncate rejection with an explicit negligible error, but is then not
literally exact. Seeded Python PRNG smoke tests do not prove this ideal law.

A8's cube Fourier bound is correct for m satisfying its stated eps<1
condition, including odd m. The omitted middle spectral term when M is even
is zero because m>0 in this regime. Given a nonempty augmented affine space,
acceptance proportional to W_m(|c|) and then BRIDGE produces the exact target.
The stated lower acceptance bound follows from the relative cube bound.

However its envelope uses `eps=exp(M exp(-2m/M))-1`, generally irrational.
An exact-real Bernoulli algorithm could in principle be specified using
certified precision, but neither such a primitive nor its bit cost is part
of the submitted algorithm. Floating-point exp is not an exact Bernoulli
implementation. Also an empty affine space cannot be uniformly sampled.
This is an implementation/specification gap, not a refutation of the
conditional probability identity.

**Proposed repair A8-R, REPAIRED-PENDING-RECHECK:** check consistency of the
augmented system by binary elimination; if inconsistent report infeasible.
Otherwise choose uniform affine c using a basis and fair bits. Compute the
integer envelope `C=max_(d congruent m mod 2) W_m(d;M)` and accept with the
rational probability W_m(|c|)/C. This gives the same accepted parity law;
saturation gives the same lower acceptance bound. All operations use integers
of polynomial bit size, and the threshold in A8 keeps the expected number
of trials bounded by a constant. The independent finite harness checks this
conditional law on 114 affine systems, including odd m and zero libraries.
This checks a proposed repair, not the exact submitted irrational-envelope
primitive, and is not fresh-review certification.

The author code in fact uses wmax, not the submitted analytic envelope, for
its finite acceptance checks. It also compares float(eps) to a floating-point
analytic exp bound. Consequently the banner 'every asserted fact is exact'
is too strong: the counting and TV fractions are exact, but that analytic
inequality assertion is floating-point. This distinction is not repaired by
the fact that all existing tests pass.

## D3 Dictionary And Planted Relation

For A9 set a_i=A_(i,0)+A_(i,1) and b=sum_i A_(i,0). Translation by b gives
the exact identity `Z+b = sum_i x_i a_i + e`. Under iid uniform public pairs,
the transformed a_i are iid uniform, and the residual public A_(i,0) data
are independent auxiliary randomness. If x is uniform and e consists of n
independent Bernoulli(eta) bits, this is ordinary decision LPN with k secret
bits and n samples after subtracting b. These are additional distributional
hypotheses, not consequences of having unit-vector generators.

D3 in definitions.md is a template explicitly allowing other public-element
and noise laws. Hamming-weight-bounded noise is not generally iid Bernoulli
noise. For example a deterministic weight-one error in two coordinates has
no iid Bernoulli law; a distribution supported on A_(i,0)=A_(i,1) yields
zero a_i rather than a random code. Even iid random n-by-k matrices have
rank deficiency with positive probability; k>n cannot give an [n,k] code.
The correct algebraic dimension is rank of the a_i. Thus the ledger's
'assumptions: none' and the unconditional exact-LPN wording are rejected.
No LPN hardness or decoding algorithm is certified by the algebraic identity.

A10's relation is correct in any group with the stated product convention:
replace E by an existential T-word for E, then multiply the structured Z
by Z^-1. This gives a word of length `k+ell_T(E)+1` in the enlarged labeled
alphabet. It need not be efficiently recoverable; T generating G ensures
existence. The word is not necessarily unique, uniformly selected, or the
only relation. Fresh uniform Z also admits such a relation with unrestricted
noise length because T generates G. The restriction to the declared short
noise law and the actual public-element distribution are what define D3;
mere existence of some identity relation does not define hardness.
This planting is not identified with the orthogonal-complement setup in A7.

## Dependencies, Regressions, And Repair Status

Dependency graph checked within scope:

```
A1 -> A2 / A2' ; A1 + characters -> A3
A1 + kernel weight -> A4 / A5 -> inherited Lemma P for pseudo-mixing
A1 + A3(even nonnegativity) -> A6 -> specified LCS hardness -> A6c
A1 + conditional independence of F coins -> A6'
A1 + A3 + exact conditional row law -> A7(1,2,3)
A1 + cube Fourier estimate + affine feasibility -> A8
declared D3 distributions + XOR identity -> scoped A9
declared D3 product + existence of T-factorization -> A10
```

The general C-dense, computational-equivalence, density/window and invariant
lemmas in c-dense.md were read fully as dependencies. They are not freshly
certified by R2. In particular a later coordinator finding about nonuniform
adversaries, reductions, or resource classes can reopen downstream programme
claims. None of those general lemmas is needed for the literal finite
planting likelihood-ratio calculation. No literature hardness theorem is
imported as proved. The previously labeled conditional irreducibility and
mixing claims are outside this abelian audit and receive no new status.

Historical mandatory regressions are retained. Independent finite checks
reproduce S4 mirror-bridge TV=2/15 and unequal equal-product pair masses
1/216,1/108,1/72 (exchangeability is not pair-uniformity). CP-1 gives initial
incidences 1/10,121/2000,21/2000, total two-hit probability 21/2000>1/100,
and second residual incidence 21/221<1/10. Support restriction and Bayes
normalization cause the failed old product bound. A7 survives this issue
because it conditions explicitly on all words and uses likelihood ratios
and union bounds, not multiplied marginal estimates. No cache-hit status
is inserted into an algorithmic filtration here.

Proposed repairs, each separate from frozen T0 and each pending fresh review:

| Repair ID | Precise proposed restriction / replacement | Status |
| --- | --- | --- |
| A2'-R | Lower bound only n>=3; theta=0 for n=1, and theta=1 at n=2,m=0 / 0 at positive even m. Explicit expected fair-bit runtime and feasible fibers. | REPAIRED-PENDING-RECHECK |
| A3-R | Retain mean sufficient bound, use Markov for library probabilities, and state a superlinear M regime before claiming n/log n onset. | REPAIRED-PENDING-RECHECK |
| A5-R | Require at least two feasible parity classes, and quantify a nonnegligibly biased efficient event for pseudo-mixing. | REPAIRED-PENDING-RECHECK |
| A6'-R | Keep explicit collision success bound; require it contradict a specified LCS success threshold before declaring factorization impossible. | REPAIRED-PENDING-RECHECK |
| A7-R | Retain exact finite (1)-(3); replace sharp-budget prose by the explicit B_t<=epsilon corollary. No universal threshold is proposed. | REPAIRED-PENDING-RECHECK |
| A8-R | Nonempty augmented affine space; integer maximum envelope and rational Bernoulli; expected-time cost. | REPAIRED-PENDING-RECHECK |
| A9-R | Distributional XOR identity always; ordinary LPN only for iid uniform pairs, uniform secret, iid independent Bernoulli noise, and actual matrix rank. | REPAIRED-PENDING-RECHECK |

The first unproved premise of the conditional impossibility theorem is a
specified average-case LCS hardness assumption in a useful quantitative
regime. The first missing inference for the factorization obstruction is a
nonvacuous collision bound. For an assumption-grounded repeated-sample
construction, the setup/public-vs-generated target and its joint security
interface are also unresolved. These gaps precede any claim of a certified
construction; the intermediate Gibbs sampler problem is not their substitute.

## Reproduction And Evidence Limits

Run from the repository root:

```sh
python3 -B experiments/20261113-computational-moves/scripts/check_l0.py --out experiments/20261113-computational-moves/reviews/20261114-audit/r2-abelian/regressions-baseline.jsonl
python3 -B experiments/20261113-computational-moves/reviews/20261114-audit/r2-abelian/regressions.py --out experiments/20261113-computational-moves/reviews/20261114-audit/r2-abelian/regressions-final.jsonl
```

Python 3.12.3, standard library only. The first command was run once to its
new output file; the author script opens outputs in append mode, so reruns
should use a new role-local destination. Its original seeds 17,29,43,101,202
and additional recorded library-search seed 100029 are preserved. The
independent checker uses no randomness or seeds. It imports no author code;
counts are full parity-state DP and literal word enumeration. It checks
2,618 matrix/length cases (n=0..2,M=1..4,m=0..6), all endpoints, plus eight
exact planting cases including t=3,4, the concrete budget counterexample,
rank recurrences, the 114 proposed rational-envelope systems, and inherited
regressions. Its final run took approximately 1.60 seconds and all assertions
passed. The author suite passed too. Passing finite checks is not an
asymptotic completeness proof.

An initial R2 harness run failed its own reachability fixture: it used
I_3,m=2,g=111, which is parity-inconsistent, while asserting a consistent
but too-heavy target. The fixture was corrected to I_4,m=2,g=1111. The
partial output is retained as regressions.jsonl (no run_done); the complete
result is regressions-final.jsonl. This was a harness premise error, not a
repair of any submitted input or erasure of a mathematical counterexample.

| Artifact | SHA-256 |
| --- | --- |
| regressions.py | e551b1330942f6a3f12e8ae95a6cf7258a739ce68f3562b0eaa1b6c9731b85a5 |
| regressions-final.jsonl | 99300ae5c54fcddb308899aeb2fc43e83e39c158938e276402a91fd0aee02fd8 |
| regressions-baseline.jsonl | 5ae8b24f13d8ec23772c43fb88d66592d77a893cd2eef48840bcc10a00b607bb |

Only these role artifacts were created: input-manifest.md, halfway.md,
report.md, regressions.py, regressions.jsonl (partial),
regressions-final.jsonl, regressions-baseline.jsonl. Other audit-directory
files belong to the coordinator or sibling reviewers and were not edited.
Final integrity/status checks follow.

### Final Integrity And Workspace Status

After all calculations, `sha256sum` of definitions.md, l0-abelian.md,
c-dense.md, check_l0.py, results.jsonl and claim-ledger.md matched every
intake hash in input-manifest.md. A final exact Fraction comparison confirmed
the R2-BUDGET lower bound is strictly greater than decimal 0.6103096260;
both completed output files have `run_done: all assertions passed`.
No computation session needed for this task remains running.

`git status --short` reports only:

```
?? experiments/20261113-computational-moves/reviews/20261114-audit/
```

All seven R2-created files are enumerated above. For completeness,
`git ls-files --others --exclude-standard` also observed the following
shared, non-R2 untracked paths under that audit root. They are not R2 edits;
their contents were not read except plan.md and the already exposed R1
statement-only input path was only listed, not read:

```
coordinator-general-v1.md
coordinator-regressions.json
coordinator_regressions.py
plan.md
prior-reviewer-rerun.txt
r1-blind/checkpoint.md
r1-blind/checks.py
r1-blind/freeze.sha256
r1-blind/input.md
r1-blind/plan.md
r1-blind/report.md
r1-blind/results.json
r1-clarifications-v1.md
r3-source/checkpoint.md
r3-source/input-hashes.json
r3-source/plan.md
r3-source/proof-notes.md
r3-source/regressions.jsonl
r3-source/regressions.py
r3-source/report.md
r3-source/workspace-status.txt
r3-source/wp2-rerun.jsonl
target-options-v1.md
```

This is the complete observed untracked file list at the final check, split
into R2-created artifacts and shared work. The coordinator may continue
writing other role artifacts after this report's status snapshot.
