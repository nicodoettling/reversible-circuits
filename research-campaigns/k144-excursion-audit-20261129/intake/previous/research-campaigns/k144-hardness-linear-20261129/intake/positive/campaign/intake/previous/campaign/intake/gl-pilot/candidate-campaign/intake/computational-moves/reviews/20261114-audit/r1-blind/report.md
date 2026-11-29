# R1 Statement-Only Blind Referee Report

## 1. Scope, Exposure, And Frozen Target

This is a complete bounded foreground review of the unchanged T1-T8 in
`input.md`, not a review of a candidate proof or a project-level certification.
The target is the uniform fixed-length identity bridge U(m;e), not a Hurwitz
orbit or another stationary distribution. All proofs below are independent
finite probability/group arguments. No literature dependency is introduced.

Frozen input SHA-256:
`042e4784afbf07fd5259ae815e1b557d8cb571eaccf242117bdccb9052c59c4e`.
Repository HEAD at intake:
`733b2649eabe9a59af5a000a614245023680a704`.

Experiment-source exposure: only `input.md`. Additional instructions read:
the supplied root AGENTS text, the project skill workflow file, and the
mathematical-proof-audit skill plus its audit-protocol and probability-regression
references. Those workflow references included an unrelated cached-prefix
probability counterexample; no parent-experiment source, candidate/current
report, proof, checker, ledger, sibling referee artifact, or coordinator note
was opened. No forced candidate/proof exposure occurred. The explicit blind
instruction superseded general requests to read project research navigation.
The report is frozen before any unblinding or exact-version comparison.

Only this role directory was written. No descendants, delegation, packages,
network/literature search, commits, pushes, or campaign operations were used.
`checkpoint.md` records the halfway state. The initial input is unchanged.

## 2. Executive Verdict And Dependency Ledger

The numerical finite statements T1-T8 are proved below with the qualifications
in this ledger. There is no residual mathematical gap in those qualified
statements. Claims about unspecified test classes or actual algorithmic
security remain conditional on the stated quantifiers, not inferred facts.

| Claim | Status | Assumptions / dependencies | Independent evidence / action |
| --- | --- | --- | --- |
| T1 | proved | finite model, p_m(e)>0, shared failure atom | direct common-conditional decomposition; 3,100 exact word checks |
| T2 | proved | T1; coset matching; respective strict error thresholds | direct likelihood ratio and Cauchy-Schwarz; also a stronger chi bound |
| T3 | proved with explicit parameter convention | nonnegative epsilon; induced group law symmetric where asserted; T2 | convolution contraction, return identity; exact checks |
| T3 with arbitrary signed epsilon | refuted | if no nonnegativity convention is adopted | trivial-group counterexample in section 6 |
| T4 | proved | T1; rotation; symmetry for return implication | counting/Cauchy-Schwarz, exact windows |
| T5 | proved | common output space and standard test advantage | reverse triangle; no security assumption established |
| T6 | proved | common class bounds, stated efficient closure, correct F, fresh independent coins | explicit reductions; 263 exact conditional models |
| T7 quantitative inequalities | proved | a state-uniform Forget bound for the tests in question | averaging; 226 exact kernels |
| T7 perfect distributional uniqueness | conditional | test class must determine probability measures at the relevant parameter | necessary/sufficient finite-space criterion below |
| T7 uniqueness for arbitrary finite classes | refuted | no measure-determining hypothesis | exact four-state example with TV=1/2 |
| T8 exit bound and invariant statement | proved | stationary pi, dominated start, invariant on visited support | path domination and union bound; 2,532 exact time checks |
| T8 computational nonmixing | conditional | efficient witness test in the chosen adversary model, nonnegligible lower bound | neither membership efficiency nor security parameters follow from conductance alone |
| T8 stationary efficient postprocessing | proved, forward only in general | shared efficient randomized map with K pi=pi | data processing; exact reset/identity countermodels to converse/mixing claims |

No verdict here endorses an unseen proof or application. Applying these lemmas
to an actual F, refresh, or chain requires its representation, runtime, security
class, and all numerical hypotheses to be supplied. Those application-specific
obligations are unresolved in the statement-only input. Suggested disposition:
keep the finite lemmas with the explicit conventions; reject the identified
overinterpretations. Do not promote an underlying sampler-security assumption
on the basis of the equivalence lemmas alone.

## 3. Probability, Composition, And Computational Quantifiers

Write n=|G0| and s=|S|. Uniformity is on symbol labels, so repeated evaluation
values retain their multiplicities. The empty word has product e. Products
t1...tj act rightmost first; thus a prefix of product g needs a suffix of
product g^-1. Convolution is (p*q)(x)=sum_y p(y)q(y^-1 x).

All statistical assertions are for every finite model in the input and every
integer m>=1, 0<=r<=m with p_m(e)>0, subject to each assertion's extra premises.
Whenever epsilon is a tolerance it is nonnegative. Norms are normalized by
uniform measure on the indicated coset. Supremum likelihood ratios concern
bridge words; a bridge assigns probability zero to the failure atom.

For tests use adv_D(P,Q)=|E_P D-E_Q D|, where a randomized test is represented
by its acceptance function D taking values in [0,1]. Results also hold with
signed advantage where applicable. A class error e is a common upper bound
for every test in the specified class. The finite quantitative T6/T7 bounds
are pointwise in lambda, not statements that a different negligible function
may be selected after choosing a bad state at that lambda.

For asymptotic uniform-PPT security the usual quantifier is: for every fixed
uniform PPT D there exists a negligible function n_D bounding its advantage.
The T6 reductions preserve this notion because each transformed test is PPT;
their quantitative errors belong to the transformed tests, not necessarily the
original D. Uniform common errors e_i imply the displayed e0+e2 and 2e1 bounds.
For nonuniform security replace PPT tests by polynomial-size circuit families,
including permitted advice. Do not interchange these models silently.

For T7 an adequate per-test quantifier is: for every D, there are bounds
e1_D(lambda), e2_D(lambda) with Stat bounded by e1_D and Forget bounded by
e2_D for every pair of states in that fiber at that lambda. Then the HB bound
is uniform over starting states for that D. A statement limited to pairs
produced by uniform efficient generators does not automatically supply this
pointwise premise, especially if sampling U itself is inefficient.

Efficient families additionally need polynomial-length representations and
outputs, efficient iid-symbol sampling and evaluation, and polynomial m,r
relative to lambda when materialized as words. T6 needs efficient recovery of
h from a correct output and a stateless F with independent fresh random tapes.
Its ideal B' is a mathematical conditional sample, not assumed efficient to
generate. None of T1-T4 makes exact conditional sampling efficient. No
polynomial claim here is in log|G| or a wire count unless separately specified.

## 4. T1: Exact Prefix And Failure Identity

Let k=m-r and let W be a specific k-word with product g. Put q_W=s^-k and
alpha_W=Pr_U[prefix=W]. Counting suffixes gives

    alpha_W = s^-k p_r(g^-1)/p_m(e).

If p_r(g^-1)>0, both U conditional on W and Q conditional on selecting W use
the same uniform suffix law. Their contribution to twice TV is therefore
|alpha_W-q_W|. If p_r(g^-1)=0, alpha_W=0 and Q sends q_W to failure. All such
q_W have the same sign against U, which has zero failure mass. Merging those
prefixes into one failure atom cannot cancel any variation. Thus

    TV(U,Q) = (1/2) sum_W |alpha_W-q_W|
            = TV(prefix_k(U), Unif(S^k))
            = (1/2) sum_g p_k(g)|p_r(g^-1)/p_m(e)-1|.

This proof explicitly accounts for every zero-probability completion branch;
there is no conditioning on a nonexistent suffix.

## 5. T2: Coset Normalization And Bounds

Since p_m(e)>0, e lies in C_m, so a^m belongs to G0. Consequently inversion
maps C_k bijectively onto C_r. Let

    b = E_{g~p_k} delta_r(g^-1) = n p_m(e)-1.

If epsinf_r=epsilon<1, every required endpoint in C_r has positive r-step
probability. Therefore Q never fails. Moreover |b|<=epsilon, and for every
bridge word w with prefix product g,

    U(w)/Q(w) = p_r(g^-1)/p_m(e)
              = (1+delta_r(g^-1))/(1+b).

The asserted ratio interval follows. By T1,

    TV(U,Q) = E_{p_k}|delta_r(g^-1)-b|/[2(1+b)]
            <= epsilon/(1-epsilon).

For the chi bound, uniform means of delta_k and of delta_r after inversion
are zero. Hence

    b = E_{u_k} delta_k(g) delta_r(g^-1),
    |b| <= chi_k chi_r = eta.

Also, using Cauchy-Schwarz on the absolute cross term,

    E_{p_k}|delta_r(g^-1)|
      = E_{u_k}(1+delta_k(g))|delta_r(g^-1)|
      <= 2 d_r + eta.

For eta<1 these give the slightly stronger general inequality

    TV(U,Q) <= (d_r+eta)/(1-eta)
             <= (d_r+eta(1+d_k))/(1-eta).

The chi premise alone does not promise that Q never fails; the epsilon premise
does. Failure remains included throughout this second proof.

## 6. T3: Norms, Symmetry, Return Probabilities, And Calibration

Multiplication by any symbol pushes u_j to u_(j+1). Each such translation is
an L2 isometry between the two cosets, so averaging translations contracts L2.
Equivalently, delta_(j+1) is an average of translates of delta_j. This proves
chi_(j+1)<=chi_j, including j=0.

More generally, for x in C_(j1+j2), expansion of p_j1*p_j2 around its uniform
coset laws gives

    delta_(j1+j2)(x)
      = E_{y~u_j1} delta_j1(y) delta_j2(y^-1 x).

The map y -> y^-1 x is a bijection of the appropriate cosets. Cauchy-Schwarz
pointwise gives epsinf_(j1+j2)<=chi_j1 chi_j2. This uses the normal-subgroup
model and does not require symmetry.

If the induced group law nu is symmetric, its nonempty support is contained
in both aG0 and a^-1G0; hence a^2 belongs to G0. In particular C_(2j)=G0.
The inverse of a product reverses its iid factors, so p_j(g^-1)=p_j(g).
Consequently

    n p_(2j)(e)-1 = n sum_g p_j(g)^2 - 1 = chi_j^2.

For even m0<=m, set r=m0/2 and k=m-r>=r. The return premise implies
chi_r<=epsilon and monotonicity implies chi_k<=epsilon. Thus
eta<=epsilon^2<1 and d_r<=epsilon/2. Applying section 5 gives the stronger

    TV(U,Q(m,r)) <= (epsilon/2+epsilon^2)/(1-epsilon^2)
                 <= (epsilon/2+2epsilon^2)/(1-epsilon^2).

There is no independent per-stage probability multiplication in this argument.
The only product of errors is an explicit inner-product Cauchy-Schwarz bound.
The cached-prefix sequential-product failure in the workflow reference is
therefore not a premise or a mechanism used here.

Sign convention: if epsilon in this last assertion is allowed to be negative,
the literal statement is false. Take the trivial group, one identity symbol,
m=1, m0=0, epsilon=-1/10. The premise is 0<=1/100<1, but the proposed upper
bound is -1/33 while TV=0. The minimal repair is epsilon>=0, the standard
tolerance convention used above. This is not a change to the frozen input.

At m0=0 the premise is n-1<=epsilon^2<1, so the integer n must equal 1.
All words of each length then have the same product a^j. For feasible m the
bridge is already iid and r=0 is exact. This boundary is not a nontrivial
zero-length mixing claim.

## 7. T4: Cyclic Windows And Support Lower Bounds

Rotating a product-e word preserves its product, since a cyclic rotation
conjugates the total product. Rotation is a bijection on words, even with
repeated symbols, and therefore preserves U(m;e). Every ordered cyclic
k-window has the same law as a k-prefix. Projecting to any shorter ordered
window contracts total variation and projects iid symbols to iid symbols.
This proves both window assertions, including the empty window.

Let t=|supp p_j|. By Cauchy-Schwarz,

    1 <= t sum_g p_j(g)^2 = t(1+chi_j^2)/n.

There are only s^j words, so s^j>=t>=n/(1+chi_j^2). If chi_j<=epsilon this
proves the stated lower bound. For symmetric nu and even m, use the return
identity with j=m/2 and take logarithms when s>1 to obtain

    m >= 2 log(n/(1+epsilon^2))/log s.

If the logarithm's numerator is nonpositive the conclusion is merely a
nonpositive lower bound. For s=1 division by log s is unavailable; the
support assertion instead says n<=1+epsilon^2 whenever its premise holds.
This is a counting obstruction, not a mixing-time or computational bound.

## 8. T5: Test Stability, Not A Completion Assumption

For any fixed test D, let a=E_Samp D, b=E_U D, c=E_Q D. The reverse triangle
inequality gives

    ||a-b|-|a-c|| <= |b-c| <= TV(U,Q).

The signed version is immediate as well. The argument applies to arbitrary
Comp, including inefficient, biased, or failing completions, once all laws
are placed on the same output space. This controls a change of reference
distribution. It does not establish that Samp and Q are indistinguishable.

## 9. T6: Explicit Computational Reductions

All laws in this section first choose h with distribution p_r, then choose
their stated samples independently conditional on h. Write

    P = (B,B')       with both samples U(r;h),
    H = (B,F(h)),
    J = (F(h),F'(h)).

Correctness ensures the endpoint h is recoverable from each word. Applying
the efficient randomized map x -> (x,F(eval x)) to the PF0 challenge maps
its U-word side to H and its F-word side to J. Therefore

    dist(H,P) <= dist(H,J)+dist(J,P) <= e0+e2

against the closed classes in the input. This is an efficient reduction even
if the ideal conditional distribution itself is not efficiently samplable.

Conversely, projection of the second coordinate of H versus P gives PF0<=e1.
Apply (x,y) -> (F(eval x),y) to H versus P. Its outputs are J versus the
coordinate-swap of H. A swap maps H versus P to swapped-H versus P, since P
is exchangeable. The triangle inequality gives PU2<=2e1. Every invocation of
F here uses a fresh tape independent of all existing samples conditional on h.

There is an additional useful projection: PU2 implies PF0<=e2. Thus PU2 alone
implies PF1<=2e2. At the level of negligible security these are equivalent
formulations (with the indicated closure), and PF0 adds no separate necessary
assumption once PU2 is granted. The reductions do not ground their truth in
a different cryptographic hardness problem. Assuming one holds is a security
assumption about F and the ideal fiber law, not evidence that it holds.

Important limits: the h distribution is p_r, not uniform over endpoints and
not a worst-case choice. No worst-case-fiber conclusion follows without a
further conditioning or pointwise guarantee. A rare-fiber example has 16
equally likely words, partitioned into fibers of sizes 14 and 2. Let F be
uniform on the first fiber and constant on the second. Exact full-test errors
are PF0=PF1=1/16 and PU2=3/32, whereas the bad fiber's single-output TV error
is 1/2. In general conditioning on a fiber can lose its reciprocal probability.

These reductions require no symbol-inverse operation. In other applications
inverse symbols can implement efficient word inversion, but that alone does
not implement an exact r-symbol completion or change this security conclusion.

## 10. T7: Refresh Bounds And Exact Uniqueness Quantifiers

Fix one nonempty fiber Omega and let q_b be the row law R(b). Write
bar q=|Omega|^-1 sum_b q_b. For a fixed test D and state b, the common Forget
premise gives

    |E_q_b D-E_bar_q D|
      <= average_c |E_q_b D-E_q_c D| <= e2.

Stat adds |E_bar_q D-E_U D|<=e1, proving HB<=e1+e2. Conversely, a common
HB error e bounds Stat by averaging and Forget by two applications of the
triangle inequality. This proves Stat<=e and Forget<=2e. No conditional or
adaptive independence is needed, and no averaging over states can replace
the stated common Forget premise.

For perfect errors, the exact conclusion for a specified class D is

    for every b and every D in the class, E_R(b) D = E_U D.

This does not generally assert q_b=U. Distributional uniqueness follows
precisely when the class determines measures on Omega. On a finite fiber this
is equivalent to the real linear span of the constant function 1 and the
test acceptance functions being all of R^Omega. In particular, all singleton
indicator tests suffice; that class is finite. It is incorrect both to infer
uniqueness from an arbitrary finite class and to say a finite class can never
give uniqueness.

Necessity for the unrestricted refresh claim: if that span is proper, choose
a nonzero real vector z orthogonal to it. Its entries sum to zero. Since U
has full support, q=U+t z is a different probability law for sufficiently
small nonzero t, but all tests have the same expectations under q and U.
The constant-row kernel R(b)=q is product-preserving on the fiber and has
perfect class-Stat and class-Forget without being the uniform refresh.

Explicit exact regression: take G trivial, S={0,1}, r=2, so Omega={0,1}^2.
Let the finite class contain constants and the first coordinate and its
complement. Let R ignore its input and output (Z,0) for a fresh fair bit Z.
Stat=Forget=HB=0 for that class, but every row is at TV distance 1/2 from U.
The omitted efficient test for the second coordinate distinguishes. This
counterexample does not purport to fool all PPT distinguishers.

Uniform versus nonuniform and exact versus asymptotic distinctions:

- If the claim is exact, for every lambda and every uniform PPT machine,
  singleton tests are available at each fixed lambda: a machine can hardcode
  that lambda and that finite word. Exact equality at every lambda against
  all such machines therefore determines the finite distribution, despite
  the uniform terminology. The order is exact universal quantification,
  not a single fixed time budget for every conceivable hardcoding.
- Likewise, all sufficiently large polynomial-size circuit classes include
  word-equality tests when the output has polynomial length. A finite class
  of all such circuits can therefore be measure-determining. A smaller or
  specially restricted finite class need not be.
- Negligible error is not exact zero. Nor may a test-dependent eventual
  zero-error threshold be silently exchanged for a common threshold applying
  to all point tests and all states at once. The above uniqueness proof needs
  exact equalities in the class at the parameter in question.
- For example, an efficient constant-row refresh that returns U except with
  probability 2^-lambda, when it returns a fixed word, has Forget=0 and
  negligible Stat/HB for all tests but is not exactly uniform on a nontrivial
  fiber. This uses no computational hardness assumption.
- Merely allowing efficiently generated starting pairs is weaker than the
  common pointwise pair bound used in the proof; an inefficient ideal U
  cannot be inserted as a Forget adversary without justification. Establish
  pointwise state-uniform security or supply an efficient sampling reduction.

## 11. T8: Dominated Starts, Invariants, And Postprocessing

Let T be a nonnegative integer. Pointwise mu<=C pi(.|A) implies mu is
supported on A and C>=1. Extend initial-law domination to complete trajectories
by multiplying both initial measures by the same transition probabilities.
Then

    Pr_mu[X_T outside A]
      <= C/pi(A) Pr_pi[X_0 in A, X_T outside A].

Any path in the last event has an exit transition from A by time T. Under
stationarity each transition has exit probability pi(A)Phi(A). A union bound,
without any independence assumption, gives the stated C T Phi(A) upper bound.
The indicator of A satisfies

    Pr_mu[X_T in A]-pi(A) >= pi(A^c)-C T Phi(A),

and its absolute distinguishing advantage is at least the nonnegative part
of that expression. The claim allows a vacuous negative lower bound. T=0,
A equal to the whole support, zero stationary masses, and Phi(A)=0 all behave
as the proof states. A point start in a rare state may require exponentially
large C; discarding C is unjustified.

If I(X_(t+1))=I(X_t) almost surely on every visited transition, induction gives
I(X_T)=I(X_0) almost surely. Thus I's entire marginal remains fixed. If the
invariance hypothesis holds only pi-almost surely, domination here suffices:
mu<<pi and its time marginals stay absolutely continuous with respect to pi.
For an arbitrary initial law outside stationary support, pi-a.s. invariance
alone would not suffice. An invariant-marginal difference gives the usual
data-processing lower bound on total variation.

To infer computational nonmixing in a family, require a uniform PPT test for
A (or a polynomial-size circuit family in the nonuniform model), and a
nonnegligible lower bound along the parameter family under consideration.
For an invariant, require an efficiently decidable event in its value or an
efficient test of it; abstract invariance does not imply efficient evaluation
or distinguishability. A polynomially realizable trajectory experiment also
needs efficient transitions, an efficient initial sampler, and polynomial T.
The mathematical output ensembles can be discussed without that sampler
efficiency, but then an efficient sampling-algorithm claim has not been made.
An arbitrary family of bottleneck sets can give only statistical evidence
until an appropriate efficient witness family is supplied.

For an efficient randomized map K with K pi=pi, any efficient D after K is
the efficient randomized test D composed with K before it. Consequently

    X computationally indistinguishable from pi
      implies K X computationally indistinguishable from pi.

The same statement is ordinary TV contraction without efficiency. It has no
general converse and supplies no mixing rate for K. On {0,1} with uniform pi,
the reset kernel which outputs an independent fair bit is stationary and
maps delta_0 exactly to pi, erasing an initially perfect distinction. The
identity kernel is also stationary and never removes that distinction.
Thus stationary postprocessing may repair a nonmixed chain, and a bottleneck
or invariant of M need not survive a different K. If K preserves the tested
invariant, the corresponding obstruction does survive. If K has an efficient
inverse or an efficient recovery reduction for every relevant test, a reverse
computational implication can be justified separately. For deterministic
finite pi-preserving maps on full support the map is a permutation and TV is
preserved; efficient invertibility still does not follow from efficient
forward evaluation. The reset counterexample is explicitly randomized.

## 12. Boundary Checklist

| Boundary | Classification |
| --- | --- |
| m=0 | Outside the declared m>=1 bridge statements; natural extension has the unique empty word, Q(0,0)=U, TV=0. Norm/support claims at j=0 remain meaningful. |
| r=m, k=0 | Q draws the exact nonempty full bridge; T1 distance is zero. No norm premise is needed. |
| r=0 | Q returns an iid full word if it is an identity and failure otherwise; TV=1-p_m(e). Empty suffix cannot repair a prefix. |
| m0=0 in T3 | With nonnegative epsilon<1, forces |G0|=1; feasible bridge is already iid, as proved above. |
| Odd m, transposition/period-two model | p_m(e)=0, so U(m;e) and the bridge comparison are undefined; this violates the standing premise, not the inequalities. No assertion that all odd m are infeasible in other models. |
| m=2 | Included explicitly; transposition bridges are equal transposition pairs. |
| N=2 transpositions | One evaluating transposition, even lengths feasible and deterministic in evaluation; symbol-label repetitions, if any, remain iid. Covered by the isomorphic C2 cases. |
| Trivial group | All words are bridges; statistical distances are zero. Fibers may still have many words, so computational/refresh examples remain nontrivial. |
| Singleton symbols | Every length has one word; feasible bridge laws coincide. Support/logarithm restriction in T4 is essential. |
| Repeated evaluations | Symbols are not identified; counts and uniformity are over words in labels, as in the enumeration. |
| Rare fibers | T6 averages over p_r; there is no free worst-case guarantee. T8's domination constant can be large. |
| Empty fibers | No U on an empty fiber. PF0/PF1/PU2 choose reachable h; Q reports failure when required. |
| Perfect finite security class | May or may not determine measures; the span criterion, not finiteness alone, decides uniqueness. |

Near-minimal connected transposition factorizations were not used as a
classification input. The general finite proofs cover them whenever the
bridge is nonempty. No Hurwitz transitivity, irreducibility, polynomial gap,
or asymptotic mixing assertion is made.

## 13. Exact Regressions And Reproduction

`checks.py` is new independent standard-library Python, not adapted from any
parent checker. `results.json` is its machine-readable raw summary. Command
from repository root:

```sh
python3 experiments/20261113-computational-moves/reviews/20261114-audit/r1-blind/checks.py
```

Runtime: Python 3.12.3. The `python` alias was unavailable; `python3` was used.
Nonstandard dependencies: none. Random seeds: not applicable, all checks are
deterministic exhaustive finite enumerations or explicitly stated exact
fixtures. Fractions are exact rationals; square-root inequalities are checked
by squaring only nonnegative sides. No numerical convergence inference is made.

Coverage and raw counts:

- 321 group/coset/symbol models: cyclic groups of orders 1 through 5 with
  symbol multisets of sizes 1 through 3 and compatible subgroups; S3 symbol
  multisets and its listed normal subgroups; all-transposition S3/S4 models.
- 3,100 T1 word-level checks, including 974 with positive failure mass;
  465 empty bridge cases recognized and excluded from undefined comparisons.
- 998 epsilon-bound cases and 1,475 chi-product cases for T2, including the
  stronger chi bound proved here.
- 2,889 monotonicity/support checks, 8,025 convolution checks, 705 symmetric
  return checks, and 325 final T3 calibration checks.
- 3,100 cyclic-window cases, checking every cyclic starting position and
  shorter-prefix contraction.
- 729 rational scalar T5 regressions, 263 T6 conditional models, 226 T7
  refresh kernels, 25 stationary small kernels and 2,532 T8 time checks.
- Explicit exact finite-class nonuniqueness, rare-fiber, signed-epsilon,
  invariant-block, reset-postprocessing, identity-postprocessing, and a
  nonuniform stationary-law fixture with a zero-mass state.

Selected exact bridge counts: S3 has 3, 27, 243 identity words at m=2,4,6;
S4 has 6, 120, 3936 at m=2,4,6. Products were checked by rightmost-first
permutation composition. For an elementary failure check, on C2 with symbols
evaluating to 0 and 1, r=0 and any tested m>=1 give failure mass=TV=1/2.
All assertions passed. These finite facts independently guard mistakes but
do not prove unrestricted theorems; the proofs are sections 4-11.

The requested sampler-report fields, insofar as applicable, are:

| candidate | claimed target | identity ok | crosses Hurwitz components | exact diagnostics | verdict |
| --- | --- | --- | --- | --- | --- |
| ideal Q(m,r), not a new implementation | compared with global uniform bridge | all successful outputs yes; failure explicit | not a Hurwitz-chain question; not inferred | exact prefix/failure TV and window laws | keep qualified finite lemmas; no algorithmic security promotion |

## 14. Freeze And Remaining Obligations

The full report, initial-input hash, code, and raw results are recorded before
any exact-version comparison. `freeze.sha256` records the artifact hashes;
the report does not attempt a self-referential hash. No unblinding has been
requested or performed. Subsequent comparison must identify this exact report
version and preserve it unchanged.

The blind task is complete: all qualified numerical assertions have proofs,
all requested boundary categories are classified, and exact countermodels to
overstrong uniqueness/sign/postprocessing interpretations are retained. The
unresolved obligations are application-specific: instantiate the computational
test/state quantifiers, prove the actual security premises of F or R, and
supply efficient bottleneck/invariant witnesses where computational nonmixing
is claimed. Those are not resolved by a statement-only review and are not
silently replaced by construction work.

Files created by R1: `plan.md`, `checkpoint.md`, `checks.py`, `results.json`,
`report.md`, `freeze.sha256`, all in `r1-blind`. No existing source is edited.
Repository status initially listed the shared audit directory as untracked;
other agents' files in that directory are not R1 changes and were not read.
