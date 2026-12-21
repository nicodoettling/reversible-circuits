# Free synthetic equations and a recursive fit of the last dimensions

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Contract](../plan.md), [one-sided projections](projected-masks.md),
[Q152](../last-fit.md), [leaf](four-stream.md). Author argument.
**Partial. Unrestricted B is open.**

Here is an actual private core which the two sides can install at
zero dimension price. It can include arbitrary linear combinations
of output *products*, separately for each slot, without adding those
functions to the online dictionary. It uses no private information
at the omitted slot. There is also a way to stop the private fit
early: the algorithm **does not have to resolve the last dimensions
or find the addresses depending on them**. It factors the residual
in the answer direction, trades rank against outliers by a second
subspace optimization, and reuses the same correction columns down
a partition tree. This handles, for instance, a different low-rank
suffix at each of many intervals even if the global suffix rank is r.

I give a joint comparison with adaptive selection, a deterministic
sufficient suffix bound and a construction with no estimate of the
private price chain needed if the very first suffix test succeeds.
None of the bounds assumes security of training or of a noisy law
with attached errors.

## 1. Parameters and protected coordinates

Use [projected masks Section 1](projected-masks.md), with the
one-sided Real of Section 3 and the following changes. Write
k=2^(8v), p=2^(-4v), r=2^(2v), T=2^v as there. Use just **one**
projection; T now budgets residual tables. Use large n, so k<u,
v>=5, T divides r. The M addresses are consecutive binary strings.
Set

    K=sum_{i=0}^D binom(2k,i),  d=2+(r+1)K,
    Rcap=M/T,     alpha=Rcap/T=M/r,     Lcap=M/r.

These are integers for large n. Use the larger list
price as in [omission Section 8.1](omission.md). Disable unused
positions. Only Real must always be correct.

Choose a set W of k input indices before the projections. It can
be chosen privately using the fresh independent helper, never the
missing slot. For example rotate the u indices by the integer
given by the first floor(log2 u) bits of the helper seed and
take the first k. The argument allows a different such W_j per
slot. For each actual j draw an independent fair k-bit x_j and
an independent fair k-bit a_j. At positions outside W_j use

    B_j = s_j + A_j x_j + e_j

with a uniform (u-k) by k matrix and ordinary iid rate-p errors;
inside W_j use B_j[W_j] = s_j[W_j]+a_j in fixed order. Equivalently
write B_j=s_j+A'_j z_j+e_j on u bits, with z_j=(x_j,a_j),
the two parts of A'_j block diagonal A_j and I_k, and e_j
zero on W_j. Use the same protected rule at the helper, W_0 fixed. One
can take all W_j fixed as well. Include the layout in A' when
emitted. The oversampling to 2k does not change p.

Form U=sum_{j=0}^r Y_j, Y_j=F(s_j), in **both** issuers, using
the supplied Y_t in Sim. At t in Sim use an independent uniform
B_t. All other slots use their actual private coins. The final
one-sided ordinary switch costs just eps_L at dimension k with
u-k samples: in the proof condition on the keys and layouts,
supply the translated challenge at the unprotected positions
and independent uniform bits at the protected ones. No private
a_t is subsequently used. This is the ordinary comparison of
[omission Section 1](omission.md), with fewer samples, obtainable
also by prefix truncation. No assumption on forced errors is
needed. Crucially, a_t is an *additional* mask and K pays for it.

Use the feature H(m)=(1,U_m,(h_j(f_m))_{j=0}^r) with

    h_j(g) = coefficients through degree D of g(B_j+A'_j z).

Here g is a Boolean function of u input bits represented by
its multilinear polynomial of degree <=D; substitution and
reduction are in the Boolean ring. Embed each block in d
coordinates. Write P_j for the row evaluating block j at z_j,
b_U for the selector of U. On genuine slots

    P_j H(m) = f_m(s_j+e_j).

Use graph equations (x,y) in F2^d x F2^r, meaning Z x=y.
The initial rows are P_i at the actual slots, except that
after dropping the t test take row t to be

    b_U + sum_{j!=t} P_j,                                      (C1)

including j=0. Oblivious to s_t, this realizes every equation
described below for the omitted case. Neither initial matrix
nor any selected subspace is printed.

## 2. A core computable on both sides

Use the following private graph C. The leading 1 feature is
sent to zero. For **every** helper-block vector h include

    ( h + (P_0 h) b_U^tr, 0 ).                                 (C2)

In expressions like (C2), h denotes the embedded column.
Only K basis vectors need be processed. These equations charge
the whole helper block at zero price, even when the helper has
errors. Real has zero helper support in all rows. In (C1) the
two terms cancel, without a test at any actual slot.

Fix an integer c>=1 independent of n, for example c=2. For
each actual j separately use **all** polynomials g in the
following intersection of spaces of functions:

    span{ product_{m in S} f_m : |S|<=c }
       intersect span{ squarefree monomials on W_j
                       of degree <=D }.                         (C3)

Include the empty product. By elimination in the monomial basis
through degree cD, obtain a basis of the intersection together
with its expressions on the left. For each basis element compute
y=g(s_j) from its expression in the supplied answer string Y_j,
not from any guessed input. Add

    ( h_j(g) + y b_U^tr,  y unit_j ).                            (C4)

The blocks and the right sides differ with j. There is **no**
intersection over slots in (C3). In particular one need not
find a single common set of real addresses to protect, or have
a public address for a synthetic polynomial. Even at c=1,
f_a=x_1+x_2 and f_b=x_2+x_3 with 1,3 protected and 2 not
protected give the equation for x_1+x_3 although neither address
is protected. At c=2, with f_a=x_1+x_2 x_3, f_b=x_2, f_d=x_3,
protecting just 1 among these gives x_1=f_a+f_b f_d.

**Proof.** At genuine j, P_j h_j(g)=g(s_j+e_j)=y. Other
direct rows read zero on that block. In Sim, when j!=t
the t row of (C1) reads y+y=0. When j=t it reads y from the
U position alone, independently of h_t(g). Thus these are
consistent equations on every tape, even for an arbitrary
supplied Y_t: for the missing slot fix the computed expression
for each chosen basis element, without inferring any further
identities of Y_t. This proves consistency, and identical C in
the genuine one-sided coupling before the ordinary switch.
C2 is genuinely private; in particular this is not a procedure
constructing the bank from r arbitrary answer tables.

If q_j denotes the dimension of (C3), the exact free dimension is

    dim C = 1+K+sum_{j=1}^r q_j.                                (C5)

Indeed projection to each separate block is injective on its
own generators. For (C4) translation by B_j on W_j and use
of independent variables a there is an invertible Boolean
substitution on functions of W_j; no rank assumption on A_j is
needed. Equations on different blocks and the leading feature
are independent. Moreover every core equation is killed on
its feature part by

    D0 = b_U + sum_{j=0}^r P_j

in the fully populated coupling. This last assertion uses
genuine Y_t. It is the property needed to start a chain from
C, not just the equality of the two cores.

Both matrix sizes in (C3) are polynomial in N (at most
sum_{i<=c} binom(M,i) and sum_{i<=cD} binom(u,i) respectively).
There is no online cost per polynomial. A statement that
q_j is large would require a further argument; in particular
q_j<=sum_{i<=D} binom(k,i), not K automatically.

### Private companion extension

The certain core above can be augmented in a way which really
uses the actual keys of the companions too. This version costs
one small **comparison** probability and still zero dimension
price. Choose for each actual slot j a set L_j of at most
2^(3v) input positions outside W_j before drawing its noise,
for example the next such positions in the rotated list.
Use (C3) with W_j union L_j. Extend the old basis to a basis
of this new space with fixed ties and fixed expressions in
the output products. At genuine j use **all** additional
equations (C4) if P_j h_j(g)=y for every additional basis
element. Otherwise use only the old basis. At omitted t
always include the full extension at t, with y computed
from Y_t. Formula (C1) still verifies it, on arbitrary tables.

In the genuine comparison the two cores agree unless the t
block failed its additional test. Its failure probability is
at most p |L_t| <= 2^(-v) by the input union bound. There
is no union over slots or synthetic equations. On agreement
the enlarged core still lies in ker D0. Do not condition the
final ordinary switch on agreement. Unlike (C5), the extra
dimension gain here is the rank of the additional embedded
vectors modulo the previous core; do not assume injectivity
of the larger substitution.

One can also add individual address equations (C4) with
g=f_m at up to 2^(3v) prescribed addresses per slot, not
necessarily the same addresses for all slots. Fix these
locations from the layouts and helper, independently of
the corresponding noise. At genuine j add each if its own
test passes. At omitted t add all of them at t. This costs
at most D 2^(-v) more by the same reasoning. These private
rules need no table of positions in the read. In particular
the extra constraints may be trained on r times as many
slot-address pairs as the number charged at a single slot.
The claims below first use the certain core; Section 5 gives
the bound with both extensions.

## 3. Price only the remaining equations

For m propose X_m=(H(m),Y(:,m)), with the r actual answers
as right side. Retain m in A in Real if **all** slots including
0 read their own answers. Retain in B_t after omitting just the
test at t. Both rules give consistent graphs together with C by
(C1)-(C4). In the matched coupling

    A = {m in B_t : D0 H(m)=0}.

For either index set S and price s choose the least maximizing
space K_S(s) **containing C** for

    #{m in S:X_m in K_S(s)} - s (dim K_S(s)-dim C).              (C6)

At s=0 take the span of C and all the retained vectors. Equivalently
reduce the equations modulo C before calling the rank-price
optimizer. Use [Q152 Sections 1-3](../last-fit.md) with the
common price list 0, M+1 and all i/j with 0<=i<=M and
1<=j<=d+r. All costs are polynomial by [projected masks
Section 5](projected-masks.md): ranks in the quotient are
dim(C+span Q)-dim C, still submodular with value zero at empty.
Each chosen lift back is the span of C and contained equations,
so remains a graph. Use a fixed common linear extension Z_s of
that graph, with no reference to the incumbent.

For clarity, the scores in (C6) are supermodular in the candidate
subspace. Differences from adding indices or lowering the price
are increasing. Applying supermodularity to the two least optima,
putting the smaller problem on their intersection and the larger
on their sum, shows the smaller optimum is contained in the
larger. The two objectives coincide on spaces inside ker D0
(D0 acts only on x), and C lies there. Thus

    K_A(s)=K_Bt(s) iff K_Bt(s) subset ker D0.                    (C7)

In the reverse direction, the B_t maximum then equals the A
maximum, and the A optimum is also B_t optimal. Equality persists
for all larger prices. At M+1 the common optimum is C. None
of this requires computing D0 after dropping the t test.

## 4. Correcting a quotient without choosing its lift privately

Do **not** ask that the public refit alone leave at most Rcap
wrong columns. Form its actual residuals

    b_m = Y(:,m) + Z_s H(m)     in F2^r.                         (C8)

The following algorithm uses only (C8) and the fixed budgets.
For each node S of the binary interval tree of the M addresses
minimize over row-output subspaces V of F2^r

    cost(S,V)=#{m in S: b_m not in V} + alpha dim V.              (C9)

This is exactly the same deterministic rank minimization on
a different ground set and in the opposite vector space.
Use the least minimizer, with canonical basis. If the cost is
<=Rcap, then dim V<=T. Store that basis as at most T columns
of r bits, padding by zero. At each m in S with b_m in V,
store its coordinates on the basis, filling the unused bits
with zeros. Otherwise store zero coordinates and put m,b_m
on a global correction list. Intervals are disjoint, so
**concatenate** coordinates, not bases, down the address axis.
The T coordinate strings in the whole bank have length M
regardless of the number of intervals.

Choose the best pruning of the tree to at most Lcap leaves
by additive cost (C9). For each node and allowed leaf count
take the minimum of keeping that node and all splits of the
budget between its children. Exclude children at depth log2 M;
use fixed ties. Reject the price if the root minimum exceeds
Rcap. This is bounded polynomial time, e.g. O(M Lcap^2)
additional integer operations after the individual rank fits.
The paper calculation never has to identify the best leaves
in advance. Intervals and coefficients are all part of the
actual comparison. At accepted prices the resulting read is

    (Z_s H(m))_i
      + sum_{j=1}^T V_{S(m)}[i,j] coordinate_j(m)
      + list_i(m),                                              (C10)

where S(m) is the selected leaf containing m. For an outlier,
the list contribution is the residual bit, not the original
answer. This gives exact answers at **all** m. If no price
is accepted, Real uses the clear program and Sim a bounded
dummy.

### A bound in terms of just the missing dimensions

Take a Real price and let J be the projection of K_A(s) onto
its feature part. For each leaf S of any admissible pruning
choose any subset G_S of Real-retained addresses in S. Set

    h_S = dim(J + span{H(m):m in G_S}) - dim J.                  (C11)

Let Z_old be the actual P rows. The difference Z_old+Z_s
vanishes on J. On G_S its values on H(m) are exactly b_m.
They therefore lie in a space of dimension <=min(r,h_S).
In particular a sufficient test for acceptance at this price is

    sum_S [ |S minus G_S| + alpha min(r,h_S) ] <= Rcap.          (C12)

This version charges the rank per leaf additively. A stronger
version, given below, reuses the full rank allowance independently
on every leaf. The calculation does not assume that outliers
are marked to the public procedure. It uses no sparsity or
independence of the **answers**.

### Avoiding an additive rank bill across leaves

At node S try every lambda=j/k,
0<=j<=|S|+1, 1<=k<=r+1, as well as |S|+1. Keep the candidate
of dimension <=T with the fewest outliers, using common ties.
Then for any reference V0 of dimension <=T/2 with e outliers
at S there is an available option with <=2e outliers:

* For e=0 use lambda=0. The whole span has dimension <=T/2.
* For e>0 use lambda=2e/T, present as e/(T/2). Its optimum
  costs <=2e, so the selected dimension there is <=T and
  its outliers number <=2e.

This list has polynomial length and keeps **one** option per
node before the tree recursion. Use its number of outliers
as the node cost, and accept a minimum total <=Rcap subject
to the same leaf cap. The zero space at |S|+1 is always an
available width choice, possibly with too many outliers. Use this last variant for
the rest of the note. For every admissible pruning we now have
the sufficient bound

    max_S h_S <= T/2,       sum_S |S minus G_S| <= Rcap/2.       (C13)

This permits a global residual of full row rank, and even
a nonzero residual at every address. It includes a single
interval with up to T/2 unseen dimensions. Neither the sets
G_S nor the dimensions (C11) are used by the issuer. In (C13)
one may further replace h_S by the rank of the image of the
quotient under Z_old+Z_s on G_S. The practical criterion is
the actual comparison-independent computation on (C8).

At zero private price every retained m already has b_m=0;
the zero subspace is an option at price M+1 on the root.
Consequently no clear branch is needed if at most Rcap
addresses were not retained. The expected number unretained
is <=M(r+1)Dp by a union bound, regardless of template reuse.
The same upper bound applies to the expected number of genuine
addresses not retained simultaneously in both laws. No tail
event conditions an ordinary hybrid.

## 5. Whole comparison and utility

Run decreasing private prices in (C6) and take the first
accepted by the local-price version of (C8)-(C10). Only its
refit, tree, factors and outliers are used. Schedules are fixed,
and no training equations, raw mask keys, initial readers or
rank decisions are emitted. If retaining input fields, include
U, layouts, A' and B for every block.

In the genuine one-sided comparison define F0 to mean Real
fails at every price. Otherwise let s_A be its largest accepted
price, and set

    Bad = {t : K_Bt(s_A) not subset ker D0}

on that event, empty on F0. At an index outside Bad on success,
(C7) gives identical graphs at s_A and all larger prices. The
entire suffix procedure there, including its outlier decision,
is identical from (C8); no monotonicity of acceptance is needed.
Thus the first successes coincide. Now erase t as in Section 1.
For the whole bank including all fields, keys and index in the
comparison as specified in the leaf, this gives

    beta <= eps_L + Pr[F0] + E[ |Bad|/r ],
    Pr[F0] <= M(r+1)Dp / Rcap <= 2D 2^(-v).                    (C14)

The last line uses Markov and the simultaneous zero-price fit.
All genuine slots are sampled before averaging over the
independent uniform t. The same argument works if the core
and suffix use arbitrary helper randomness fixed in the two
coupled steps. It does not claim exchangeability for the helper
or conditional on given secret keys. The successful table is
exact by (C10), and the clear replacement on F0 restores
all-tape exactness. In Sim even a failed fit stays bounded
on arbitrary supplied strings.

With both companion extensions use Bad as above on designations
with matching cores, and put all designations with different
cores in Bad on Real success. Keep Bad empty on F0. Equation
(C14) holds unchanged: the expected fraction added in this
way is <=(D+1)2^(-v). The estimate for F0 is unaffected since
all of Real's private equations are still consistent with its
actual reader. Sim uses neither a test nor a mark at t when
generating those extensions after the switch.

There is a direct sufficient calculation with **no** private
price chain. Fit on C only, taking G_S from the retained
addresses for the proof. If (C13) holds for some pruning, the
issuer accepts at M+1 and Bad is empty for the certain core
(only core disagreements need be paid with the extensions). More generally, suppose
that for each designation t except a fraction b of them, there
is a price, possibly different for each, at which the cores match, (C13)
holds and (C7) gives equality. Then |Bad|/r<=b on that draw, by
the same last-success proof. In either statement it suffices
to pay only for **actual residual subspaces** at the suffix,
not the full feature dimensions. These are deterministic
sufficient calculations and not cryptographic premises.

## 6. Physical bounds, dependencies and limits

Keep the first projection printer of [projected masks Section
8](projected-masks.md). Expanding f_m into bounded arity terms,
a requested squarefree coefficient costs O_D(u+1) up to
poly(n): for each factor request a constant or one variable
in its support, with union of chosen variables equal to the
requested support. Position scans use fixed global address
indicators and row actions. No dense dictionary tables or
synthetic polynomials are read. Use one U table outside the
scans. For each of the T basis positions compute the selected
row bit by summing over at most Lcap padded intervals, testing
the prefix of the address and the live flag and using that
row's stored basis bit. Only then multiply by the corresponding
shared coordinate bit. Thus a coordinate table is used once
up to a constant number of copies, **not once per leaf**.
The residual list checks equality to the stored indices; all
interval and index tests use global address bits and row
actions. Parities and bounded arity products use the same
whole five-state products as in the cited printer, with balanced
prefix equality of depth O(log n). Disabled slots, genuine
branch flags, clear alternatives and normalization included,

    global <= poly_D(n)[d(u+1)+T Lcap+Rcap+M^(7/8)],
    batch  <= poly_D(n)(T+1).

Core and tree searches are polynomial in N and never printed
as separate menus. Even keeping input fields, the raw bit bill
per bank, in addition to the stated fixed program schedule, is

    O((r+1)u(2k+1)+M(T+1)+r d
       +Lcap(rT+n)+Rcap(r+n)+r u+poly(n)).

Layouts fit the A' blocks. Shared terms include all coordinate
tables, while rT bits per interval pay for all actual bases.
Since d(u+1)<=2^(b/2+(8D+2)v+o(n)) and T Lcap=Rcap=M/T,
the complete scalar price is

    2^o(n)[ (I+J) M/T + (I/r)(r+J) T ] <= 2^(h-v+o(n)).

In particular the leaf intervals can have length only r on
a uniform partition. The option count here uses revised global
slack, **not** the original nominal M^(7/8) cap. Exactly as
in omission Section 9 the larger part is for honest global
actions, not extra batch lookups. The thresholds from the
four-stream leaf remain applicable because the revised scalar
bound still has the same v saving after all copies.

The contract is comparison B: every fixed polynomial source bound
s(n), N=2^n, positive NOT/CNOT/Toffoli on n wires, unordered
distinct controls, all involved wires distinct, rightmost acts
first. Require time poly(N,s(n)), same wires, exact every fair
tape, common public length Theta(N^(1-eps)), no setup. Give
the full words, all public data and both equivalent sources,
including unequal lengths, to nonuniform poly(N) tests with
poly(N) fresh calls, requiring uniformly negligible gap in N.
No uniform word law. Only ordinary binary decision LPN at
the unchanged rate from omission is used in (C14). No further
decision input is used for either optimization, the exact
protected layout or the algebraic core.

If E[|Bad|/r]<=1/(32 C0) were **proved**, (C14) would meet the
constant leaf requirement eventually; here C0 is the threshold
constant of projected masks Section 6. Real has zero answer
error. The subsequent [two-hole](report.md) and four-stream
uses of the local generator and the separate array and outer
dependencies, including ordinary LWE and the analytic shuffle
estimate, would still be needed as in projected masks Section
8. That conditional composition keeps xi=1/(4096(D+1)),
eps=xi/[144(8+xi)], length 2^floor((1-eps)n) symbols or divide
by 2+3 ceil(log2(n+1)) and round down for serialized size.
The odd five-letter identity, doubled NOTs, surplus check and
finite startup conventions there are unchanged. Only telescope
fresh full publications after a negligible outer bound.

**Boundary checks and first gap.** With only constant functions
in (C3), q_j=1; there is no general lower bound here making
(C5) close enough to d. At empty suffix the zero subspace
works. If T/2 independent residual directions are needed in
each of 2r/T disjoint equal dyadic intervals, take disjoint
sets of T/2 unit vectors covering all r output coordinates and
cycle through that interval's set, with no zero columns. Then
the instance of (C8) has full rank r, no individually correct
column, and (C13)'s image version holds without exceptions.
The leaves fit Lcap eventually. This is a check of the suffix
algorithm, not a distributional statement about the leaf.
If a local rank is exactly T with no outliers, the zero price
still accepts it; T/2 allows room for the outlier estimate.
Taking coherent errors across addresses never invokes an
independent-address assumption.

**Verdict:** this supplies a free private core and a constructive
way to dispense with the last dimensions when locally cheap.
I have not proved that the suffixes at common prices are this
small, or otherwise bounded E[|Bad|/r] as required for arbitrary
incidence. Rank-one change of the private test and consistency
of the core alone do not provide that estimate. No new
assumption, no unrestricted B claim.
