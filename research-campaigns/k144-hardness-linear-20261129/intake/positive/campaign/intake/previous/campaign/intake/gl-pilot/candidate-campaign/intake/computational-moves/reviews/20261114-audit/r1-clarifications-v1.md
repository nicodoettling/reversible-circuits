# R1 Clarifications v1: Two Explicit Scope Statements

These are separate replacements for surrounding interpretations at intake
733b264, not silent changes to the frozen original proof. Status on creation:
REPAIRED-PENDING-RECHECK. The final reconciliation records the later verdict.

## G1: Perfect Refresh Uniqueness

On a finite fiber Omega with uniform law U, suppose a kernel R has exactly
equal output laws for every two inputs, and R(U)=U as distributions. Then
R(x)=U for every x. Proof: all rows of the kernel are the same distribution Q;
averaging those rows under U gives Q=R(U)=U.

Equivalently, one may test these equalities using any measure-determining
class of tests, in particular all singleton indicators. The quantitative
Stat+Forget and HB advantage inequalities in Lemma H remain valid for any
fixed class with common pairwise bounds. Zero advantage against an arbitrary
restricted class does not give distributional equality or uniqueness.

Counterexample: the length-three identity fiber of Z2 with symbols0/1 is
{000,011,101,110}. A refresh that ignores its input and outputs000 or101
equally has perfect Forget for all tests and perfect Stat for the test class
{constants, first symbol}. Its TV distance from the exact heat bath is1/2.
Thus the original uniqueness sentence must be interpreted using exact laws,
not only the fixed test class mentioned in the preceding inequalities.

## G2: Size Eligibility Does Not Supply Mixing

The dense-regime counting inequality makes small log|G| a necessary size
condition for polylogarithmic-length output under succinct encodings. It is
not sufficient for any chosen generator walk to reach density at such length.
Each proposed group/library needs a separate quantitative walk theorem or a
direct sampler that does not use density.

Counterexample: G=Z_N, N=2^n,n>=3, with steps+1/-1 acting regularly on N
points. It has log2|G|=n and efficient gate descriptions/products/evaluation.
The even-step subgroup has size N/2. If j<N/2, the j-step endpoint support
has exactly j+1 points. Cauchy-Schwarz therefore implies

    theta_(2j) = (N/2) sum_x p_j(x)^2 - 1 >= N/[2(j+1)] - 1.

If theta_(2j)<=1/4, then m=2j>=4N/5-2. If j>=N/2 then m>=N already.
Consequently density at error parameter1/2 requires Omega(N) output length
despite logarithmic group size. The broad Track-A reachability sentence in
definitions.md is rejected without an extra walk hypothesis. This does not
refute a short mixing theorem for a specific GL/Sp/transvection library.

## Security Scope Retained

Bounds use nonnegative real error parameters, nonempty feasible fibers and
the explicit coset/symmetry hypotheses of each statement. Efficient
postprocessing proofs must permit the randomized tests and time overhead
actually composed. The bridge reduction and PF-game equivalences remain
conditional tools, not a new hardness foundation or a sampler construction.
