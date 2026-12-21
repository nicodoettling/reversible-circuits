# Projected masks and a rank penalty on simultaneous certificates

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Plan](../plan.md), [checkpoint](mask-checkpoint.md),
[omission](omission.md), [four-stream leaf](four-stream.md).
Author proof. **Partial. Unrestricted B remains open.**

I tried the proposed independent coefficient masks. There is
a way to finish an actual asymmetric joint comparison **before
clear overflow** without charging for every address of a modified
residual. It uses a random price per dimension of linear constraints,
not a new assumption. The price for which I can prove the comparison
is higher than the price for which I can guarantee utility.
There is a quantitative tradeoff, including a different sufficient
bound in terms of actual addresses needing repair. This is a new
issuer and simulator, not an amplification of the early interval.

Results:

* Independent masks preserve the unrestricted column solvability
  estimate. In the proof, the one extra rank-one perturbation from
  an ordinary noisy selector gives **identical joint certificate
  spaces** on both sides except with negligible probability.
  Neither endpoint needs to compute that perturbation. Merely
  absorbing the independent masks does not remove the selector
  error at an endpoint.
* The procedure in Sections 4-6 discards unsupported equations
  **jointly across all columns** before choosing the printed row
  coefficients. The probability of a different printed result in
  the paired comparison is at most (2 D T M p + 1)/L0 plus
  ordinary terms, for a parameter L0 of our choice. In particular we can
  meet the required comparison budget without asking the missing
  slot for even one error site.
* At the comparison price the open step is the excess-repair
  probability, equation (16). At the lower price giving exact
  utility on every consistent system, the comparison bound is
  insufficient. See also the deterministic alternative in Section
  7. These are construction questions, not suggested premises.

## 1. Data and sizes

The target remains comparison B on positive n-wire NOT/CNOT/Toffoli
words (distinct wires, unordered controls, rightmost acts first),
N=2^n, every fixed polynomial source bound s(n). Require bounded
poly(N,s) compilation, exact on every tape, same n wires, length
Theta(N^(1-eps)), no setup. Give all public fields, both equivalent
spellings including unequal lengths, and poly(N) fresh whole words
to nonuniform poly(N) tests. Gap negligible in N uniformly; not a
uniform word law.

Use [omission Sections 1-3](omission.md) including the ordinary
quantitative generator and binary LPN inputs there. Recall

    n/4<=h<=n-3, a=floor(h/2), b=h-a, I=2^a, J=2^b,
    w=2^floor(b/2), L=least power of two >=J n^2,
    E=2^o(n) the frame power of two, M=E L, u=4 E w.

F on u bits is the product of two independent generator streams
plus two other streams over F2; each stream is E independent
length-L blocks on w bits apiece. Its m-th bit is a public
function f_m of a set J_m of <=D=4t0 distinct indices, t0>=1
bounding the fixed composed locality. Take

    v=floor(b/(1024(D+1))), k=2^(8v), p=2^(-4v),
    r=2^(2v), T=2^v, K=sum_{j=0}^D binom(k,j), d=2+(r+1)K,
    g=2^(2 floor((v-3)/2)),     T/16 <= g <= T/8,
    Rcap=floor(M^(7/8)).

Use large n with v>=5. In particular g is a power of four,
and r,T,g are polynomially related to N.

**Reference pair for the geometry only.** Section 3 replaces
Real from the outset; only that implementation is used in
Sections 4-8. Actual answers Y_i=F(s_i) for i in [r]. At Sim's missing
slot t take the supplied Y_t instead. Real samples uniform U
of length M and omits 0. Sim samples a fresh uniform helper
s_0, sets U=F(s_0)+sum_{i>0}Y_i, and omits t. It uses all
companion keys, not just their tables. In either case define
Y_0=U+sum_{i>0}Y_i. All additions of bits in this note are XOR.

For each projection l in [T] and index j in {0,...,r} use a
fresh fair u by k matrix A_{jl}, and at each nonomitted j use

    B_{jl}=s_j + A_{jl} x_{jl} + e_{jl},

with independent uniform x_{jl} and independent rate-p error bits.
At the omitted index use independent fair B. Use the same public
d-column H_l(m) as in omission (2): a one, U_m, and per j the
squarefree coefficients through degree D of the Boolean polynomial

    f_m((B_{jl}[q] + A_{jl}[q,:] z)_{q in J_m}).

For nonomitted j put P_{jl} equal to the d-row selecting the
monomials of x_{jl} in block j, zero elsewhere. Let b_U select U.
Initialize the r by d coefficient matrix Z_l as follows:

    Z_l[i,:] = P_{il}               if i>0 and i not omitted,
    Z_l[t,:] = b_U + sum_{j!=t} P_{jl}                  in Sim.  (1)

No real helper secret, simulated missing key, omitted x or
omitted e is used. Retain U,A,B for the eventual syntax and
comparison. Never issue (1) separately.

## 2. Field and joint column geometry

For the entire bank sample one fair r by g matrix V. For every
projection l sample a g by d matrix R_l with fresh independent
uniform bits for **each** coefficient, independent between l's.
Form the masked field

    W_l = Z_l + V R_l.                                           (2)

Use the actual W in constructing the following subspace at m:

    L_m = ker [ W_l H_l(m) + Y(:,m) ]_{l=1..T}   in F2^T.         (3)

Here the brackets give r by T, and Y(:,m) excludes 0. An odd a
in this kernel is a simultaneous column certificate. The masks
carry through evaluation as V C_m where C_m[:,l]=R_l H_l(m).
Thus their rank charge is <=g at each m, even though changing
to a fresh V for each coefficient would not give this proof.
We charge the realized matrices, without any independence
claim between addresses. Only (3), Y and the public H's are
needed to finish. Neither R, W, V nor (3) is appended to the
publication. In particular (2) is not a claimed comparison of
the raw masked fields.

Couple as in omission Section 3: install the helper, keep all
r+1 sets of projections genuine for the middle step, then erase
t. Fix all keys and the uniform target as appropriate; the
middle proof works for a fixed t. Write

    E_{jl}(m)=P_{jl} H_l(m)+Y_j(m),
    D_l=b_U+sum_{j=0}^r P_{jl},     delta_m[l]=D_l H_l(m)
                                    =sum_{j=0}^r E_{jl}(m).

The coefficient change in (1) is precisely unit_t D_l. With
omission o the unmasked r by T residual G^o_m has row span

    span{ E_j(m) : j!=o }.                                     (4)

For o=t the row at t is the sum of all the nonomitted errors,
including the helper's. The companion rows give the latter
back by subtraction. For o=0 the assertion is immediate.

A projection is called dirty at m for the proof if any of the
r+1 genuine masks has an input hit in J_m. Put

    q=(r+1)D p,    zeta=M 2^T q^(T/4).

Off an event of probability <=zeta, every m has <=T/4 dirty
projections by independence over projections at fixed m and a
union bound. This uses the genuine masks only in the analysis;
a bound by the same zeta applies directly to the real law using
its r nonomitted masks. The row rank of G^o_m is <=T/4, and
its rows are zero at every clean projection.

We need more than a statement of low rank. Except with probability

    tau = zeta + 2 M 2^(g+T-r) + M 2^(g-3T/4),                 (5)

simultaneously for all m and both omissions,

    L_m^o = ker C_m intersect ker G^o_m,                        (6)

and even the intersection of the two L_m^o contains an odd
vector. To prove (6), fix the projection coins. For each
nonzero g-vector v', V v' is uniform on r bits; a union bound
shows that col V intersects col G^o_m nontrivially or V loses
injectivity with probability <=2^(g+T-r). With this direct sum,
G^o_m a + V C_m a=0 implies both parts vanish. Next, conditional
on H and the projections, C_m restricted to the clean l's
has iid fair g-columns at fixed m, because H starts with one.
The all-ones vector on those >=3T/4 coordinates is outside
their matrix's row span except with probability <=2^(g-3T/4),
again by a union over linear combinations. The kernel there
has an odd vector, which we extend by zero. No conditional
sampling on this event is performed. The estimates are negligible
in N. In (5) and below loose probability bounds can be clipped
to one.

This proves unrestricted utility for the *untrimmed* system.
Importantly, there is only one possible extra equation between
either side and the common intersection:

    L_m^0 intersect L_m^t = L_m^o intersect ker delta_m.         (7)

This uses (4)-(6). For a single column the two equations lost
by deleting different indices need not be the same.


## 3. One-sided change from the outset

**Preferred version, using the user's simplification.** Take
U=F(s_0)+sum_{i>0}Y_i already in Real, with a fresh uniform
s_0 and all r+1 projections genuine. Still use the original
r coefficient rows in (1). In Real use the spaces

    L_m^* = ker C_m intersect intersection_{j=0}^r ker E_j(m).

Sim uses the same generation of U with the supplied answer and
all companions, but uses only

    L_m^- = ker C_m intersect intersection_{j!=t} ker E_j(m).    (8)

At t it has only dummy public B's. Both formulas refer solely
to available private masks. Throughout, ker E_j(m) denotes
the kernel of its length-T row. They can be used directly, with no
V needed, and R_l is simply a private independent mask per
coefficient. Drawing all of (2) and computing the masked system
with the extra known helper constraint in Real gives the same
spaces off (5). For (8) used directly there is no need to
charge the direct-sum exceptional probability.

The whole comparison now runs as follows. In the proof use
genuine projections at t on both sides. Change only the
postprocessing from L^* to L^-. Then replace the t projections
by fair fields, at cost <=T eps_L, exactly as in omission
Section 3 step 4. In that last reduction form H from the supplied
challenge matrix and response translated by s_t. Compute L^-
from C and the other projections; specifically do **not** use
(1) with a genuine t row, delta, or any error test at t.
The new U may be computed from the actual Y_t. Neither the pad
switch nor any installation of helper projections is needed.
There is no loss E eta_R in this leaf argument. The separate
uses of the generator higher up are unchanged.

This is also an implementation of the joint middle law of the
following independent-mask calculation. I include the calculation
to specify what the low-rank perturbation actually buys.

**Optional noisy middle.** Use (2) for the two original omissions
in the fully populated step. For each of them consider adding
e D_l to W_l, with **one** common independent r-vector e of
Bernoulli(g^(-1/2)) bits. The two noisy laws, including the
masked fields, have gap <=2 eps_g for the ordinary binary input
at dimension g and r samples. Indeed, given V,y with response
either V x + e or uniform, take fresh R_l^0 and output

    Z_l^(0) + V R_l^0 + (y + b unit_t) D_l,    b=0 or 1.

On the true branch the substitution R_l=R_l^0+x D_l
preserves the independent uniform law of **every** coefficient
mask conditional on x and all projection coins. On the other
branch translating y is immaterial. The reduction knows D
because it generates all projection coins in this step.
It does not output the old mask coordinates or make a claim
about a response given its errors.

In fact for the column spaces there is a direct coupling.
At fixed m, the extra row direction e is outside the column
span of V and the two G's except with probability at most

    2^(g+2T) (1-g^(-1/2))^r.

Use a union bound and the maximum atom of e. Also
col G^0 + col G^t has dimension <=2T; V is injective modulo
this sum except with probability <=2^(g+2T-r). Thus, outside
the sums of these two bounds over M and the exceptions in (5),
the noisy kernels are literally

    ker C_m intersect ker G_m^o intersect ker delta_m = L_m^*.

The bounds vanish negligibly: r/sqrt(g) grows faster than
g+2T+log2 M. The noisy term costs **one direction**, not a list
of erroneous addresses in the emitted word. But (2) alone
cannot be charged this middle-law comparison without an endpoint
argument. Directly producing L^* in Real avoids one endpoint.
What remains is exactly removal of the t constraint in (8).

## 4. Reissuing without publishing the private spaces

Here is a rule that handles the one-sided change without
insisting on equality of (8) at all m. Let n0=T d+r and write

    x_m(a) = (a[1] H_1(m), ..., a[T] H_T(m), (sum_l a[l])Y(:,m))
                                                          in F2^n0.
    X_m = {x_m(a): a in L_m}.                                  (9)

Use L^* or L^- as appropriate. These are simultaneous linear
equations, including the right sides. The linear map on a
is injective since each H_l starts with 1. In the matched
coupling X_m^* is contained in X_m^- with codimension at most
one, including when both are zero. Equality holds whenever
E_t(m) is zero, or the deleted condition was redundant. This
uses no conditioning on success. Write bdiff for the number
of unequal address spaces, so for fixed keys

    E bdiff <= M T D p.                                        (10)

To prove this only union over t's input hits. In particular
there is no r factor. No issuer computes bdiff.

For a rational price s>=0 choose the **least** maximizing
subspace K_s of F2^n0 for the function

    f_X(K) - s dim K,    f_X(K)=#{m:X_m subset K}.              (11)

This K_s is not the previous K counting monomials. At price
zero take the span of all bundles. Rules for computing (11)
are in Section 5. All elements of K_s are linear combinations
of complete bundles inside it. In particular K_s is a consistent
system of equations: (1) applied across l sends the first T d
coordinates to the last r coordinates on every element.
For (8) in Sim this follows from the helper parity identity,
not from any genuine projection at t.

Solve for one r by T d matrix Z' realizing K_s by a deterministic
common rule, using only K_s. In particular the solution must
not use (1) as a tie breaker. On every m, recompute from
scratch an odd column satisfying

    Z' (a[1] H_1(m),...,a[T] H_T(m))^tr = Y(:,m).              (12)

Use all possible a, **not** membership in either private L_m.
Use the first solution by common elimination, or zero and
restore that column by an address and the actual r bits. Pad
the list to Rcap entries with disabled flags. On more than
Rcap missing columns use a common bounded dummy. Let B_s denote
the count requiring restoration before the cap. A sufficient
bound when every L_m has an odd vector is

    B_s <= M-f_X(K_s) <= s rank(span_m X_m) <= s T d.           (13)

The middle inequality compares (11) to the span of everything,
and the last uses the graph of (1). The actual B_s can be
smaller: only one odd a is needed, and it need not have appeared
in a retained bundle. The final choice of (12) rather than an
old solution is essential to the coupling. Real may substitute
a clear answer on excess for exactness; that event is charged
separately. An optional first-phase dummy if any L_m lacks
an odd vector is **not** used in the comparison. Just run
(9)-(12) also on such inputs.

Output all programs and, if desired, U,A,B and s. Never
append K_s, the original private certificate choices, or a
list of bundles discarded in (11). The new Z', new column
solutions, final repair list, flags and any programs choosing
these actions are common functions of K_s,Y,H. This is not
a table-only algorithm: the input to (11) was constructed
with genuine keys in r slots or more.


## 5. Deterministic bounded implementation of the price rule

For any bundle X_m its containment indicator is supermodular
on subspaces: its values on A and B sum to at most the sum
on A+B and A intersect B. Check containment in neither, one
or both. Dimension is modular there. Therefore maximizers
in (11) are closed under sums and intersections, in particular
there is a least one. If s>0 a maximizing subspace cannot
contain extra dimensions outside the span of the bundles
contained in it. The same is true of the least one at s=0.

For implementation take a nonnegative rational s with
polynomial-in-N numerator and denominator. For a subset Q
of addresses put r(Q)=dim(sum_{m in Q} X_m). The minimum of

    s r(Q) - |Q|

is the negative of (11)'s maximum. Passing from Q to its span
can only improve the score, and conversely take all bundles
inside a maximizing subspace. At an optimum one must include
every bundle in the span. Thus the least minimizing set gives
the desired span. The function r is submodular by the dimension
identity and containment of the span of the common addresses
in the intersection. Values take polynomial time by elimination.

Here is a self-contained bounded minimization algorithm so no
oracle for an optimization problem is required. Clear denominators
and, to choose the least minimizer, multiply that integer
function by M+1 and add |Q|. Minimum cardinality among minimizers
gives the least since they are closed under intersection. Call
the result g0, with g0(empty)=0. Its values are integers of
polynomial magnitude. Work in the cube [0,1]^M, starting at
zero. At x order the coordinates in decreasing order, ties
lexicographically. Let Q_j be its prefixes and put

    a[index j]=g0(Q_j)-g0(Q_(j-1)).

For every set S, a.1_S<=g0(S): sum the increments on S,
using diminishing returns compared to adding to just the earlier
elements of S. Moreover a.x is a convex combination of the
prefix values including the empty prefix, by successive
coordinate differences with the final coordinate followed by
zero. Record the best prefix encountered. Project x-a/B
coordinatewise back to the cube, with B an integer upper
bound >=1 on every such squared norm a.a. A polynomial bound
follows directly from M and the bound on |g0|.

Until a minimizing prefix has occurred, against the indicator
x* of a minimizer one has a.(x-x*)>=1 by integrality. The
squared distance therefore drops by at least 1/B per update;
clipping can only help. More than M B updates suffice. All
coordinates stay on the grid of denominator B. This handles
duplicates and zero bundles as well. In particular the issuer
can use the rational prices in the next section in fixed
polynomial bit time.

## 6. One-sided comparison at a random price

Use a positive power of two L0 polynomial in N and the least power of
two Q0>4(n0+1). Draw the price uniformly from the L0 Q0 points

    s=L0+(j+1/2)/Q0,   0<=j<L0 Q0.

Use the same price on the two sides. Condition on the entire
matched generation before the price draw. Form a **proof-only**
base problem dropping the bdiff addresses where the two
bundles disagree. The actual issuer need not know which
addresses these are. For each of the two actual optimizations
the difference of its reward from the base reward is an
increasing function of the candidate subspace between 0 and
bdiff. This argument uses a base with the changed bundles
**omitted altogether**; the difference of two containment
indicators for nested bundles need not be increasing.

At any price the base least optimizer is contained in the
actual least optimizer for each side. Indeed let A be the
former, B the latter. Apply supermodularity of the base
score to A,B and use monotonicity of the extra reward
from B to A+B. The sum of the optimized scores is at most
the base score on the intersection plus the actual score
on the sum. Both must attain their maxima, so leastness
gives A subset B. Hence different optimizers on the two
sides require a strict dimension increase on at least one.

For real price s the optimized score is a continuous piecewise
linear maximum of functions with slopes minus the candidate
dimensions. Away from the finitely many breaks its derivative
is minus the dimension of the least optimum. In fact at tied
price the **right** derivative gives that dimension with
negative sign, since it is the smallest dimension. For either
side subtract the optimized base score. This difference
stays in [0,bdiff] and has nonpositive derivative. Integrating
on [L0,2 L0] bounds the integrated excess dimension by bdiff.
The integration is only a proof, not sampling a real.

For each dimension function, monotonicity bounds the error
of the grid average relative to the integral average by
n0/(L0 Q0), using upper and lower rectangles. Consequently

    Pr_s[ K_s^* != K_s^- ] <= (2 bdiff + 1)/L0.                 (14)

The +1 covers both sides and the two uses of the base. In
particular correlations of millions of column constraints
reusing the same key cost no independence premise. This is
a comparison of the **one** chosen subspace for the entire
bank. If it agrees, (12), all overrides and even a joint
unchecked dummy agree. With (10), (8) and the t replacement,
the full Boolean gap before the honest clear fallback is

    beta <= T eps_L + (2 M T D p + 1)/L0.                      (15)

The optional noisy argument of Section 3 is not charged in
(15). Equations (14)-(15) are unconditional finite inequalities
in the ordinary term. They do not require any response with
an auxiliary disclosure or any assumption on a sparse shift.
They are useful even when there can be many nonzero delta_m.

For the comparison scale take L0 the least power of two
>=256 C0 (1+M T D p), with C0 from omission Section 1. Recall
d0=2 max(1,t0), P0=5(2^(2d0+1)-1), C0=2^(10 P0+30).
This gives beta<=1/(64 C0) eventually under the ordinary bound.
The first unresolved estimate at this scale is

    Pr_Real[ B_s > Rcap ] <= 1/(64 C0) eventually.              (16)

This concerns the realized recomputed columns in (12), under
iid keys as in the actual leaf. For example, it would suffice
to bound the mean number of such columns by Rcap/(64 C0).
The stronger all-address mass guarantee (13) does **not**
give (16) with these parameters. For orientation, L0 has
order M 2^(-3v) with constants depending on D and C0, whereas
T d>=T r k=2^(11v). Multiplying these two budget estimates
does not give a saving.

Conversely, using L0 the largest power of two <=Rcap/(2 T d)
gives B_s<=Rcap on joint success by (13) and also in Real
except for the negligible slack failure. This price exists
eventually, but (15) then does not provide the required
small gap. The real clear fallback on (16)'s event gives
every-tape correctness for either choice and increases the
comparison bill by at most that probability. No such fallback
is used in Sim. The missing estimate is **not** a premise.

## 7. A deterministic sufficient criterion at lower price

There is a second way to use the same issuer, potentially with
a smaller price than (15) suggests. In the matched proof let
G be any set of addresses on which the spaces X_m on the two
sides agree, and K the span of just these common bundles.
For a fixed price s suppose:

1. For every proper subspace J of K, the number of m in G
   whose bundles are not inside J is strictly greater than
   s (dim K - dim J).
2. On each side, for every W containing K, the number of
   bundles inside W but not K is <=s (dim W - dim K).

Then both least optimizers are K. The first condition makes K
the least optimum using G alone: intersecting any candidate
with K cannot lose a G bundle, and a proper intersection is
worse. The monotonicity proof above forces both full optima
to contain K. By condition 2 no superset improves on K.
On success of (5), even |G|>=M-Rcap suffices for repairs
here. This is a sufficient algebraic calculation only; the
algorithm need not find G or test the two criteria. I have
not proved such a density separation for unrestricted
templates. One may also take G to include columns with
nonzero delta_m whose spaces nevertheless agree.

Boundary checks: for zero price all bundles are retained,
giving utility, with no stability bound from (14). If bdiff
is zero the same price always gives identical outputs, even
at ties. For a common constraint plus one extra independent
direction repeated at b addresses the extra dimension earns
b-s; equality selects the smaller space. Thus a multiplicity
can matter even when the change at each column is rank one.
Repeated addresses are counted as repeated decisions in (11)
and are not sampled as independent events in (10).


## 8. Price of the whole publication and verdict

The bit to print is the parity of the T evaluations of the
new rows, gated by the T bits from (12), with disjoint
restorations at the zero choices. (Set the choice at a
restoration to the zero vector.) Keep the [omission Section
9](omission.md) printer. To be explicit:

* Use one batch table for U and one per solved coefficient
  of the column a, i.e. T such tables, not r T. For a feature
  of H other than 1 and U expand f_m in algebraic normal
  form. In each of its constant-arity products assign each
  factor the constant or a variable in S, retaining unions S.
  At most 2^D(D+1)^D terms suffice per requested coefficient.
  Each access to A or B scans u positions with public global
  position tests and row-constant action choices. Copies of
  other slots' fields are paid in those scans. Dense H is
  compiler workspace. The Z' bits are genuine row actions.
* The address and live flag for each restoration, and that
  row's answer there, use row actions and global address-bit
  tests. This is poly(n) global cost per entry, not a new
  batch table per entry. Fix all slots, flags and padding.
  The clear branch for Real uses the original s_i scans and
  f_m, including its branch marker, at O_D(u+1) up to
  polynomial factors. It publishes only bounded fields;
  fill disabled positions by fixed values. On this branch
  no hiding claim is needed separately from (16).
* Use the five-state products of [certificates Section 4](
  certificates.md): convert the true cycle to a fixed double
  transposition by a constant product of conjugates and
  inverses, concatenate to take parity, convert back by two
  conjugates, and use constant commutators for AND. There is
  a bounded number depending on D of these parity and AND
  levels. Actions are on all five states. Include the same
  normalization and correction positions as in omission.

Thus the option counts and the underlying fields, respectively,
are bounded by

    global  poly_D(n) [ T d (u+1) + M^(7/8) ],
    batch   poly_D(n) (T+1),
    bits    O(T(r+1)u(k+1) + M(T+1) + r T d
              + Rcap (log M+r+1) + poly(n)) per bank.

The last line includes the raw public fields even if retained,
not a bound in place of the literal program bill. The sampled
price takes O(log N) bits. No private V,R, initial rows,
errors, training systems, or optimization traces are public.
All draws above use bounded fair tapes, and all routines,
including the exact optimizer, cost poly(N,s(n)). The estimate
T d (u+1)<=2^(b/2+(8D+3)v+o(n)) shows that the global term
is at most M^(7/8) 2^o(n). With r dividing I the scalar price
including all copies in [four-stream](four-stream.md) and
[the two-hole proof](report.md) is consequently

    2^o(n) [ (I+J) M^(7/8) + (I/r)(r+J) T ]
       <= 2^(h-v+o(n)).

The elementary proof of (15) needs only the indicated ordinary
binary decision input at k, with u samples and nonuniform
poly(N) size including every postprocessing step. It applies
for fixed genuine keys and fixed target. The optional selector
calculation uses the same ordinary input separately at g,
with r samples, and is not on the dependency path. The
auxiliary Sim remains total on arbitrary supplied strings.

**Conditional interface only.** If (16) were proved as well,
the two charges would total <=1/(32 C0), at the leaf scale,
not negligible in N. The honest two-hole and four-stream
arguments, including their other ordinary generator terms,
would still be required. At the interface of [omission Section
9](omission.md) and [tracks Section 8](tracks.md) the slack
xi=1/(4096(D+1)) and eps=xi/[144(8+xi)] are unchanged. The
separate [array](../binary-route/array.md) and [outer](
../review-q9-q11/outer.md) dependencies there include the
ordinary decision LWE and analytic shuffle inputs, **not**
used to establish (15) or utility here. No new comparison
is taken as a hypothesis.

For that conditional transfer use 2^floor((1-eps)n) symbols,
or divide by 2+3 ceil(log2(n+1)) label bits and round down
for serialized size. Check the common budget with surplus
>=6 eventually. Double NOTs and, for odd surplus first,
X_a CX_ab X_a CX_ab X_b (a controls) pad exactly. At fixed
small n>=2 a shortest representative with fixed ties and
padding to s(n)+6 works; n=0 empty, n=1 respect endpoint
parity. These are positive gates on the original wires.
Compare the whole released object including every alternative,
correction, inversion and pad, and telescope fresh calls only
after the outer negligible bound, with both spellings supplied.

**Verdict:** retain the one-sided rule and estimate (14).
They implement removal of all private dependence on P_t at
one choice of price in the unchecked law, without an extra
noise premise. At that price I have no unrestricted proof of
(16); at the utility price I have no small enough comparison.
Neither the independent masks nor the noisy selector by itself
proves unrestricted B.
