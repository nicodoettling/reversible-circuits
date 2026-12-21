# Q206 followup: reoptimize the old zero terms at every cut

Role 2 on 146675c with direct drafts. [Audit](corrected-checkpoint.md),
[Q206](../corrected-tests.md), [contract](../plan.md).
**Constructive proposal, uniform sufficient bound and dual
alternative. Not unrestricted coverage.** No new premise.

The change here is to run the width selection on a quotient,
including *during* a boundary, and allow arbitrary suffix
coefficients until the next boundary. It is not a projection
of the original Y followed by subtracting old terms from a
frozen answer. A candidate prefix may lose almost everything
in ordinary norm yet be nearly perfect after correction.
There is no lower bound required on the angle between a
candidate and the old zeros. The calculation uses neither
a sign assignment to the pairs nor a true gate trajectory.
The [two-coordinate variant](corrected-lift.md) lets even
unreserved old terms enter the same calculation at a price.

## 1. Data, and which old zeros are free

Use n wires, N=2^n, any fixed polynomial length bound h>=1,
positive distinct-wire NOT/CNOT/Toffoli (unordered controls,
rightmost first), blanks internal, counting inner product
on chronological words Omega=G^h. On each designated wire
use the Q206 opposite matching, J=2^floor(63n/64), centered
opposite score S in [-1,1], tau=2^(-ceil(15n/32)).
Fix a positive integer k independent of n, put T=S^k acting
by multiplication, lambda=tau^k. Work at an arbitrary
actual Q206 round, not just at the initial product law.
Take I=I_(2k)(B), U=I_k(B), Y=(Id-P_I)1 as there.
Stop the wire on Y=0.

Before any compression compute the following fixed reserve:

    W = {z in I : Tz in I}.                                      (R1)

It includes U by (206.4). On an independent basis z_i of I
take the nullspace of the Gram matrix of
(Id-P_I) T z_i. This costs a fixed additional power of S
in **temporary** calculations, not in the stored tests.
It permits cancellations among the highest levels of I;
there need not be a strict enlargement. It is the largest
subspace of I with this one multiplication guarantee, not
a claim that W is T-invariant.

Use W in place of U in (206.6)-(206.7). Indeed for any
g in span(B,C), (1-T)(g-P_W g) lies in I_(2k)(B union C).
Consequently the same score exit and measured energy proof
hold with exactly the same caps. One may even enlarge W
at the *final* test to {z in I:Tz in I_(2k)(B union C)}
for that C; it still pairs to zero with Y. Enlarging the
reserve cannot reduce the projection gain since for any L

    ||P_((Id-P_W)L) Y||^2 = ||P_(W+L) Y||^2,                   (R2)

where Y is orthogonal to W. This equality is about the
optimal joint fit, not the norm of an arbitrary representative.
We use just (R1) in the construction. Retain the original
proposal as a separate option if desired.

## 2. A prefix with unrestricted completion

Group letters into m consecutive blocks with lengths at most
max(1,floor(c n / ceil(log2 |G|))) for fixed positive integer
c. The alphabets have polynomial size in N. Use both reading
directions, transposing cores if needed. Let D>=1 be a fixed
polynomial-in-N integer cap, not chosen from the resulting
width of Y. Start at the empty prefix with basis {1}.
After boundary i keep a space P_i of prefix functions of
dimension <=D. Denote by L_i its product with the **entire**
remaining suffix space, i.e. arbitrary sums of its basis
functions times arbitrary functions on the remaining letters.
L_0 is everything. Each P_i lies in P_(i-1) tensored with
the next block alphabet space. Use

    q_i = P_(W+L_i) Y,     F_i=||q_i||^2,     q_0=Y.

Every q_i is perpendicular to W. The projected spaces are
nested, so <Y,q_i>=F_i, <q_(i-1),q_i>=F_i and
||q_(i-1)-q_i||^2=F_(i-1)-F_i. A representative of q_i
in L_i may have very large norm; it will **not** be fed
back as a stored core.

For a proposed prefix span P let L denote its extension
by arbitrary suffixes. The following formula is exact:

    R_L = Id-P_L,
    P_(W+L)Y = P_L Y + P_(R_L W) R_L Y.                        (R3)

The last term projects onto a space orthogonal to L.
Compute P_L on any input matrix product by the ordinary
prefix Gram and contractions against P, leaving suffix
products. Compute the second term by a Gram solve on a
basis of R_L W obtained from (R1). No suffix enumeration
is involved, nor is the suffix free in the final circuit.
In particular, giving columns of Y an ordinary low-rank
fit at this point would optimize a different objective.

At the last boundary i=m-1 the remaining suffix alphabet
is just one block. Propose as C the basis of P_(m-1)
times all last-block indicators. If m=1, use all block
indicators. Therefore the final L is represented by actual
fresh tests, with no arbitrary suffix advice. Equation
(R2) and inclusion of the old B in the final test imply

    ||P_V Y||^2 >= F_(m-1) = ||Y||^2 product_i r_i,
    r_i = F_i / F_(i-1).                                       (R4)

Stop the proposal at zero energy. It suffices that the
product reach 4 lambda^2. The tests C use bounded cores
even if the optimal coefficients in (R3) do not.

## 3. Greedy choice with correction inside each comparison

At a boundary write q=q_(i-1), F=||q||^2>0. Fix a
polynomial menu A of nonzero vectors in the extended old
prefix space. Include its coordinate basis (old basis
times a block symbol indicator). For instance also include
bounded-grid mixtures, or columns obtained by contracting
Y or old zero generators with chosen suffixes and expressing
their prefix projections in these coordinates, rescaled
and rounded to a fixed grid. The theorem below compares
against the **actual** vectors used. A further adaptive
choice independent of this fixed menu is in Section 5.

Starting at P=0, repeat up to D times. For every p in A
score the change in (R3) on replacing P by P+span(p),
with unrestricted remaining suffixes. Take a maximum-gain
extension, using fixed ties and allowing any extra candidate
with larger gain. Use the actual rational squared energies.
Skip dependencies. If q has been recovered stop; if fewer
than D independent vectors are available the basis option
suffices to recover q. At the end keep this P as P_i.

For a current choice write

    K=W+L,    R=q-P_K q,    E=||R||^2.

Since K is inside the previous space, P_K q=P_K Y. For
p in A and *every real suffix function* v, the gain from
adding p is at least

    <R,p v>^2 / ||(Id-P_K)(p v)||^2                              (R5)

when the denominator is nonzero. A zero denominator implies
a zero numerator. Indeed add even just that one vector to
K and use orthogonality. Formula (R3) computes the optimum
over the whole suffix, including possible simultaneous
adjustment of all previously selected columns and W. In
particular, making the comparison on the original Y and
normalizing by ||p v||^2 instead would lose both advantages.

## 4. Discounted cost and the simultaneous alternative

At this boundary, allow an arbitrary retrospective decomposition

    q = z + sum_j p_j v_j + e,
    z in W,   p_j in A,    ||e|| <= delta sqrt(F),               (R6)
    sum_j dist(p_j v_j,W) <= C sqrt(F).

Here C is a scalar cost, unrelated to the final proposal list.
One can allow repeated atoms. The cost is **after subtracting
a separate best old zero for every summand**. It does not
charge z or any size of its coefficients. In particular P_L Y
need not be close to q. No implementation is given these
suffixes or the decomposition. A common shift of q by W does
not change feasibility.

At any inner step with greedy gain g, (R5) gives

    E = <R,q> <= delta sqrt(E F) + C sqrt(g F).                  (R7)

Indeed R is perpendicular to W, and the denominator norm in
(R5) is at most dist(p_j v_j,W). This proves, for instance,

    1-r_i <= max(4 delta^2, 1/(1+D/(4 C^2)))                    (R8)

for C>0. While E>4 delta^2 F, a step subtracts at least
E^2/(4 C^2 F) from E, so 1/E increases by at least
1/(4 C^2 F) unless the residual vanishes. For C=0 use
(R7) directly. These are inequalities on the actual
successive q, not on independent fits of the initial Y.

There is an even simpler product guarantee. If q was not
recovered, choose the inner step of smallest greedy gain,
and return its R as well. Then E>=F(1-r_i) and
g<=F r_i/D by summing the gains. Consequently

    1-r_i <= delta sqrt(1-r_i) + C sqrt(r_i/D)                   (R9)

when sqrt(1-r_i)>=delta, by monotonicity of t^2-delta t
for t>=delta. If sqrt(1-r_i)<delta the inequality is
automatic. This single R certifies the bound simultaneously
against all choices in (R6), even mixtures not computed by
the algorithm. The energy comparison can be replayed exactly.
For example at zero error, every such representation costs

    C >= (1-r_i) sqrt(D/r_i).                                   (R10)

Thus a boundary where even a tiny retention fails forces
a large price **in the quotient**, not just large raw
unfolding rank. For arbitrary nonzero error replace 1-r_i
in the numerator by its positive part after subtracting
delta sqrt(1-r_i).

For a uniform explicit sufficient condition take delta<=
1/(4 sqrt(m)) and C^2<=D/(16m) at every reached boundary.
Then the total loss is <=1/4 by (R8), so the retained
product is >=3/4. One may instead use (R9) to permit a few
much worse cuts. For example on at most s exceptional cuts,
s a fixed integer, let delta<=1/4 and C<=N^a sqrt(D)
for a fixed a>=0. If r_i<1/2, (R9) implies
r_i>=N^(-2a)/16. Thus the product is at least
(3/4) 16^(-s) N^(-2as). For fixed k>32as/15 this reaches
4 lambda^2 eventually, provided these bounds apply to the
actual rounds **at that k**. No uniformity in k is inferred.

## 5. Freely varying prefix directions at bounded bit cost

Here is a separate chain if a fixed menu is inconvenient.
It replaces the discounted cost in (R6) by the **ordinary**
cost sum_j ||p_j v_j|| and allows arbitrary p_j in the extended
prefix space. Equivalently a lift of q modulo W in that space
can be charged by its matrix nuclear norm at this cut, by
using its singular expansion. The **algorithm** uses only
rational contractions. It still measures every chosen prefix
with all old zeros reoptimized by (R3).

At an inner step let M be R projected on the whole extended
prefix times all suffixes, as a prefix by suffix matrix.
It is perpendicular columnwise to the already chosen prefixes
because R is perpendicular to L. If M=0 then R=0:
R is in the sum of W and this extended space and perpendicular
to both. Otherwise put gamma=||M||_op. We can choose a
prefix whose actual gain is at least gamma^2/16. Then
|<R,p v>|<=gamma ||p v|| for all eligible p,v, so
(R7)-(R10) apply to the ordinary-cost variant with 4C
in place of C in the upper estimates. Indeed the sole
needed inequality is gamma <= 4 sqrt(g). This also gives
a dual statement against **all** approximate lifts, without
searching their coefficients or choosing a suffix dictionary.

To check the gain claim, write d0 for the dimension of
the extended prefix and use A=M M^T acting on its physical
coordinates. Compute A by contractions on the suffix
and prefix Grams. Take l=ceil(log2(2d0)) and an orthogonal
basis of that space by rational Gram-Schmidt, not necessarily
normalized. Try A^l on each basis vector, discarding zero.
The best Rayleigh quotient is at least gamma^2/4. Indeed
it is at least tr(A^(2l+1))/tr(A^(2l)), by considering the
implicitly normalized basis. Eigenvalues below gamma^2/2
contribute at most d0 2^(-2l) of the denominator, since
it includes the largest eigenvalue to that power. Thus
the higher ones suffice. This is a polynomial-size matrix
power at a **single cut**, not another growing power of S
on paths. The selected vector is physically orthogonal to
all already chosen prefixes.

For bounded precision maintain, at every completed boundary,
all singular values of the prefix basis as a column map
between 1/4 and 2, starting with {1}. Tensoring by letters
preserves the bounds. Rescale a candidate by a power of
two to physical norm in [1/2,1], round each coefficient
on the extended basis to the dyadic grid of step

    2^(-ceil(log2(4096 (D+1)(d0+1)))).

By the old basis bounds the exact coefficients have norm
<=4, and the change in physical norm of the **difference**
is <=1/(512(D+1)). The normalized direction changes by
<=1/32 by the triangle inequality. Hence ||M^T p||/||p||
on the rounded vector is >=gamma/4. Adding that prefix
with all suffixes gains at least this squared by (R5),
even ignoring the discount. The new column differs by
<=1/(512(D+1)) from a vector perpendicular to all earlier
rounded columns, of norm in [1/2,1]. Consequently all actual
squared column norms are between 1/5 and 2 and each
off-diagonal inner product is at most 2/(512(D+1)) in
absolute value. Bounding cross terms by 2|ab|<=a^2+b^2
proves the asserted basis bounds for up to D columns.
They do not deteriorate over the m boundaries. This chain
can use just these columns, or maximize the measured gain
over more columns chosen with the same orthogonalize,
normalize and round convention. In the latter option do
not assume the exact fixed-menu guarantee for pre-rounding
vectors. Both chains may be supplied in the same final C.

## 6. Work, useful distinctions and remaining gap

In Section 3 take the actual fixed menu at each boundary
with bounded dyadic entries (or polynomial-bit entries
with fixed caps). Do not rebase the winners using unbounded
coefficients of the fitted q. Use the actual chosen
independent coordinate columns as the new transition
matrix; the next extension just tensors with an identity.
In Section 5 the bounded dyadic output already has this
form. In either case all prefix spaces are specified by
a chain of these cores, not by gigantic arrays indexed
by words. In (R3) solve from scratch from Y, the fixed W
and the stored prefix cores; R can be obtained as a
difference of **two** such projections instead of updating
a projected rational amplitude recursively. Powers of a
d0-dimensional rational operator above have only logarithmic
exponent in d0 and polynomial bit length by clearing a
common denominator before powering. Orthogonal basis vectors
may be obtained by projecting each original basis column
off the preceding original columns using a Gram solve.
All ranks, zero tests and gain comparisons thus cost
polynomial bit time as in the [checkpoint](corrected-checkpoint.md).
The final indicator tests use at most D times a block
alphabet's size in width after expanding into letters.
The fixed input precision and width caps must accommodate
the actual output cores for the chosen polynomial D.
They do **not** have to accommodate W or Y as fresh cores.

There are at most mD greedy choices per chain, polynomial
work per candidate, and a polynomial number of candidates
and chains. Trying a combined list of chains does not
require selecting a winning suffix before solving (206.6).
If the fresh tests also give further zero corrections, retain
only the fresh tests themselves on acceptance and recompute
all spaces at the new round. At zero Y abandon this wire;
if m=1 the algorithm tries all words. A stopped nonzero
round on a promised wire has (R4) below 4 lambda^2 on every
chain and the dual certificates (R7)-(R10) on actual cuts
losing energy. Since the coordinate basis is included in
the fixed-menu variant and Section 5 has positive gain when
needed, every nontrivial ratio on a nonzero chain is positive.

One distinction from raw truncation can be seen with one
cut, a unit prefix-suffix matrix e supported in one entry
and a unit matrix Z supported on disjoint rows and columns,
orthogonal to e. For t>0 put W=span(e-t Z) and
q=(t e+Z)/sqrt(1+t^2). The projection of q onto the
prefix row of e times all suffixes retains only t^2/(1+t^2)
of its energy. That single row **with W** retains all of
it. A lift using e alone has ordinary norm sqrt(1+t^2)/t
but discounted cost one. Z may be spread over arbitrarily
many equal singular values; by taking t very small the
raw leading directions can all lie there. This is a
linear-algebra illustration, not an asserted Q206 history.
At W=0, (R3) reduces to ordinary prefix fitting.

**First remaining step.** Force sufficient discounted
retention on some chain or another actual exit on all
needed rounds on enough panel draws. In (R6) the old zero
shifts are free, but one still needs inexpensive corrected
pieces. Even a very small ratio on a single cut does not
suffice for a negative conclusion about other candidate
lists. Conversely the presence of the exact path and the
mere fact that Y=1 modulo the full I do not give the needed
cost estimate modulo (R1). I have not established the
unrestricted correlation or B.
