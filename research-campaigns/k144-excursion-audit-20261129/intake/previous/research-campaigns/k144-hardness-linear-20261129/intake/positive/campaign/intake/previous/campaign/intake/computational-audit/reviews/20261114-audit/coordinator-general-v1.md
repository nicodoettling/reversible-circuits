# Exact Current General Proof: Coordinator Review v1

Date2026-11-14. Intake733b264; current original definitions SHA256
6abcb4b74f0c065578508862dc3c5a1ec9ffc4dfe0c998f54bd9f4ef4850875a,
c-dense proof SHA256e10366fd88456ad7f3e7c42c5c13882f5e9eb4586a2fd8a2ae61556a07aa5f6d.
This is nonblind review of the complete current general proof and definitions,
not external certification. The separate statement-only referee has not seen
this note. Final acceptance must await its report and reconciliation. No
original input version is edited here.

## Scope and Dependencies

The statistical lemmas use finite equal-weight symbol libraries, a normal
subgroup/coset containing the steps, rightmost-first group products and a
nonempty identity fiber. The computational lemmas require correct factorizer
outputs, efficient product representations and explicit closure of test classes
under the randomized maps used. Distinguish worst-case tests from average
endpoint conditioning. Bounds on test advantages are mathematical distribution
statements, not algorithms to sample the ideal conditional laws.

Elementary dependencies: counting, Cauchy-Schwarz, Jensen, convexity of total
variation, stationarity and triangle inequalities. No literature mixing bound
or unproved Hurwitz classification is used. The old mirror-law and unequal
pair-weight counterexamples are mandatory surviving regressions.

## Claim-by-Claim Proof Inspection

L1: the prefix mass under the uniform bridge is
|S|^-k p_r(g^-1)/p_m(e). Conditional extensions agree with the completion
law on feasible prefixes. Every infeasible prefix contributes a nonnegative
amount to the same failure atom, so pooling those prefixes does not invalidate
the half-L1 identity. The endpoint convolution and exact TV formula follow.
This is a direct conditional-law calculation, not a product of marginals.

L2: inversion is a bijection between the relevant normal cosets because
a^m belongs to G0. The normalized convolution is an inner product of the two
mean-zero deltas. Pointwise mixing bounds its denominator away from zero.
In the L2 bound, Cauchy-Schwarz controls the absolute convolution error by
eta; expanding the numerator gives 2d_r+2eta+2eta d_k before division by
2(1-eta). The stated loose bound is valid. No conditional independence of
prefix and suffix endpoints is assumed.

L3: convolution of the two centered densities, followed by Cauchy-Schwarz,
gives the pointwise estimate. For symmetric steps, inversion leaves p_j
unchanged; symmetry also places e in the even reachable coset. The return
identity follows from sum_g p_j(g)^2. Monotonicity follows by Jensen under
right translations between cosets. These justify the stated dense corollary
when its hypotheses and feasible m are retained.

L4: cyclic rotation is a bijection of the identity fiber, not of a general
fixed nonidentity endpoint fiber. Marginal contraction proves the shorter
window claim only at identity as stated. Wrapping a window does not change
the ordered product convention. No assertion of independence of disjoint
windows follows.

L5/L6: Cauchy-Schwarz on the endpoint support gives the counting lower bound.
The logarithmic rearrangement needs |S|>1; the singleton case is handled
separately. Stirling yields the stated transposition asymptotic and the
polynomial-alphabet S_N/A_N lower bound. This is a necessary output-length
bound in the specified statistically dense regime, not a lower bound for
all short-word computational targets. Succinct gate encoding alone does not
make a factorial-sized group statistically mixed in polylogarithmic length.

L7: the two signed acceptance differences share the same sampler term;
the reverse triangle inequality bounds the difference of their absolute
advantages by TV(U,Q). The result is an equivalence up to an additive error,
not a security reduction to an unrelated decoding assumption. Nonnegligible
TV(U,Q) cannot silently be discarded in a cryptographic conclusion.

L8: with h sampled as eval(B), the exact pair probability is
1/(|S|^r |Omega(r;h)|). Exchangeability is valid, uniformity over all pairs
with equal product is false. Apply the efficient randomized map
X -> (X,F(eval(X))) to PF0, then the pair-game comparison, to obtain the
forward e0+e2 bound. The reverse comparison uses projection, a fresh F call,
and triangle inequality, giving e1 and2e1. A concrete time-bounded adversary
must budget for those calls/projections; a fixed circuit class not closed
under them does not automatically inherit the result. Correctness of F is
essential for the challenge endpoint to be preserved.

L9: no efficient reduction from the unaided game alone to the true-sample
game is supplied. An arbitrary conditional ideal-factorization sampler is
not an allowed efficient reduction. Leave this implication unresolved.

L10: for a stationary efficient postprocessing kernel M, acceptance under
D after M equals acceptance under the randomized test D composed with M.
Thus an existing computationally secure sampler stays secure. This does
not prove that M repairs an insecure sampler, chooses global orbit weights,
or mixes from a mirror initialization.

L11: the Stationarity+Forget inequalities follow by averaging the common
pointwise pair bound over the ideal input and applying triangle inequality.
The averaging is a proof calculation, not an efficient reduction that must
generate an ideal sample. Uniform common quantifiers are essential. For
information-theoretic equality (all indicator tests), perfect conditions
uniquely specify the exact heat-bath law. For an arbitrary fixed restricted
test class, perfect advantages alone do not imply equal laws; see below.

L12: stationarity dominates the law started from pi(.|A) by pi/pi(A) at
every time, giving the union bound T Phi(A). Initial pointwise domination
multiplies this by C. No reversibility is needed. An invariant statistic
alone need not be an efficient distinguisher: the test of its value-set Z
must be efficiently decidable, and its probability gap must be nonnegligible
at the declared security scale. A low-conductance set of tiny mass need not
give a useful warm start. The exact assumptions in the lemma cover this.

## Two Scope Corrections Needed in the Surrounding Narrative

G1, perfect restricted-test uniqueness: on the Z2 identity fiber of length3,
R ignores its input and outputs000 or101 equally. The uniform fiber is
{000,011,101,110}. For the test class consisting of constants and the first
symbol, Stat and Forget are both exactly zero, but TV(R(U),U)=1/2. Therefore
the proof's unqualified uniqueness sentence following Lemma H must refer to
all tests/exact equality of distributions, not an arbitrary fixed class.
This does not refute the advantage inequalities.

G2, small group size does not imply short mixing: let G=Z_(2^n) act regularly
on N=2^n points, with S={+1,-1}. Representations, products, inversion and
application are efficient in n, and log|G|=n. For j<N/2, the j-step support
has j+1 points in a coset of size N/2, hence
theta_(2j)>=N/[2(j+1)]-1. A1/2-dense length therefore needs
m>=4N/5-2 (or is already at least N). The blanket Track-A sentence that a
polylogarithmic log-group-size makes density reachable in polylogarithmic
length is false without a separate walk theorem. It is an eligibility
criterion, not a sufficient mixing theorem.

## Executed Exact Checks

coordinator_regressions.py independently implements permutation multiplication,
conditional pairs and a literal shared-failure model, without importing either
prior checker. It reproduces TV=2/15 for S4,r2, exchangeability with unequal
pair masses, TV=failure=4/9 for S4,m4,r1, the restricted-test counterexample
and finite cyclic density defects. Output is coordinator-regressions.json.

The first draft of the cyclic test used an overly strict >1/4 assertion at
N8,m6; equality occurs there. The exact result is retained and the test now
uses >=1/4, with strictness only for the larger tested cases. This test-only
boundary correction is not an asymptotic or source-proof repair.

No sequential marginal product bound occurs in these general proofs; the
cached-prefix regression is inapplicable to their exact disintegration and
triangle inequalities. R2 separately checks multiple-sample conditioning.
Finite evidence corroborates or refutes the enumerated statements only.

## Interim Verdict

The numbered statistical bridge statements and quantitative game implications
survive this exact-current-proof inspection at their stated scope. G1/G2 need
explicit versioned clarification and fresh recheck. No computational sampler,
decoding-to-sampling reduction or universally efficient short completion is
produced by this package. Await the blind report before final reconciliation.
