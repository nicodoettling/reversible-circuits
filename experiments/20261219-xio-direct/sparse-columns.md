# Q154. An encoded row with an ordinary bit test

21 December 2026 on 146675c with the experiment delta.
[Contract](plan.md), [two-column argument](two-column-shift.md),
[one-sided rule](constructive-resume/projected-masks.md),
[leaf](constructive-resume/four-stream.md).
**Partial construction, author calculation.** This is a different
use of the two-column argument. At a correct address the group
output is exactly the identity or the generator. There is no need
to interpret an approximate exponent. A sparse change of two
*plaintext* columns still needs a short stable implementation.
No new distributional comparison is assumed.

## 1. Data

Use the four-stream leaf dimensions in Section 1 of the one-sided
rule, but write p for a prime, delta=k^(-1/2)=2^(-4v) for the
trigger rate, r=2^(2v), T=2^v and K=binom(k+D,D). Work over
F_p, with cyclic group notation [z] for the z-th power of a
fixed generator of order p. Use Q89's ordinary DDH term at the
corresponding nonuniform poly(N) sizes. We need *no* interval
version, since all scalar masks here are uniform.

For each projection independently use a common uniform u by k
matrix A and, for each actual slot i, form

    B_i = s_i + A x_i + e_i

where s_i is its binary input embedded in F_p, x_i uniform
independent in F_p^k, and the e_i have independent Bernoulli(delta)
triggers with an independent uniform field value at each trigger,
zero otherwise. The M desired bits Y_i(m)=f_m(s_i) use the
same public lists J_m of <=D distinct positions. Extend each
Boolean f_m by its multilinear polynomial over the prime field,
e.g. by the literal truth-table expansion. Define the d=rK
features H(m) as the concatenation of the coefficient vectors of

    f_m(B_i - A z),       i=1,...,r.

These are ordinary monomials through degree D, **not** squarefree
monomials in z. Let L_i be the row evaluating its block at x_i,
zero elsewhere. Then

    L_i H(m) = Y_i(m) + E_i(m),

where E_i(m)=0 whenever e_i has no trigger on J_m. An arbitrary
field reading at a hit is allowed. The only possible field mask
input is the *unconditioned* ordinary decision field-LPN term
eps_F at these exact k,u,p,delta (transpose of the initial law
in the prior arithmetic/conditioned-lpn-v1.md Section 1, same
worktree as [plan](plan.md)). It is not the binary term. We
carry an explicit gap throughout, not a transfer between rates,
modulus families or input types. Other B_i using the same A can
be generated from A and independently chosen coins.

## 2. Positive issuer

Independently per projection draw uniform scalar a,b_i and two
uniform independent d-rows P,Q. Use c_i=a b_i and form

    tags [b_i],[c_i],        row [Z_i]=[L_i + b_i P + c_i Q],
    C_0=P H,                 C_1=Q H,                            (154.1)

where H is the d by M matrix of features. Include A,B and the
tags and rows. Apply a bounded column routine to C_0,C_1 which
can use A,B,H, all Y, and the tags and encoded rows. Its output
for now is two plaintext M-vectors R_0,R_1. It must not need
a,b_i,c_i,P,Q or the x_i coins or input keys. Do not retain
C if changed. One example is R=C. For a position m compute

    [Z_i H(m)] [b_i]^(-R_0(m)) [c_i]^(-R_1(m)).                  (154.2)

All operations use a public scalar on a group element or an
ordinary group product. Test for equality with [1] to get a
bit. If R=C, (154.2) is [Y_i(m)+E_i(m)]. In particular the
reading is exact outside the triggers, *even at slot i=t*.
Combine T independent projections by strict majority with ties
zero. For the direct routine the probability of any wrong bit
is at most r M 2^T (D delta)^(T/2), by a subset bound at a
fixed cell and then a union bound. Correctness requires no
condition on the group elements on bad projections. For a new
routine write gamma for its probability of any wrong answer
after majority. Check the entire bank against Y; Real uses
the clear program on failure. Sim can use a bounded dummy.
Do not condition either proof on a successful check.

## 3. What the ordinary changes actually give

Fix designation t. First change just c_t to a b_t+1 including
in Z_t in one projection; keep generating the two plaintext
columns as in (154.1). Cost <=2 eps_DDH. Indeed the generator,
[a],[b_t],[z] give all the tags with either offset using known
b_i for i!=t. Compute [Z_i] by powering the tags by known
entries of P and Q, multiplying by known [L_i]. The two
columns require neither hidden scalar. Uniform z hides the
offset exactly. Apply this one projection at a time; the
entire column routine can be included.

At the changed tag reparameterize with W=P+aQ and Q'=Q+L_t.
Conditional on the mask data and scalar tags' exponents these
are two independent uniform rows. The encoded rows now use

    Z_i = L_i + b_i W       for i!=t,
    Z_t = Q' + b_t W.

The exact plaintext columns at this point are

    C_1 = Q' H - Y_t - E_t,       C_0 = W H - a C_1.

Replace them in the column routine by

    C'_1 = Q' H - Y_t,            C'_0 = W H - a C'_1.            (154.3)

The change is exactly (-a E_t,E_t). Charge the probability
rho of different *published results* with the same coins on
this paired computation, for all T projections together.
Even before modifying a routine the displacement in (154.2)
has coefficient a b_i-c_i, hence affects only the designated
row. Equality elsewhere is not a comparison of the columns.

After (154.3) nothing needs L_t, e_t or x_t. Draw W,Q' directly,
compute H including the selected supplied responses, and run
the entire postprocessing including the checks. Replace the
T responses at t with independent uniform vectors one at a
time by the ordinary field term. Translate the challenge by
the actual s_t; the reduction knows Y_t. The resulting Sim
needs only the supplied Y_t and the companions. At arbitrary
supplied Y_t or intermediate fields the expressions are total.
With one clear-fallback charge the joint Boolean gap is bounded by

    2 T eps_DDH + T eps_F + rho + gamma + tau_draw.              (154.4)

This includes all retained fields and entire programs, given
the genuine keys and designation. Use common group metadata
and uniform bounds at the enlarged test sizes. Drawing ell+2n^2
fair bits modulo p at ell=ceil(log2 p) costs <=2^(-2n^2) per
draw, so tau_draw is negligible by bounded polynomial count.
The independent proof does not supply a small value of rho.

## 4. A column routine with an exact charge

Take h independent uniform addresses with replacement per
projection. For each of the two input columns C solve for a
coefficient row agreeing with C on those h addresses. Use the
same first solution rule on each side, returning zero on
inconsistency. Issue its entire evaluation on H as the new
column. No fits, input columns, or training outcomes are also
retained. In Real the equations are consistent. Conditional
on a fixed H,C the expected fraction of columns outside the
sampled feature span is at most d/(h+1): among h+1 independent
columns at most d are outside the span of all the others,
and all indices are exchangeable. Both predictions are exact
on that span. To ensure the same per-cell bound for the
majority, one can instead **choose a basis of feature columns
by elimination** and train on the basis. This gives exact
columns everywhere in Real; a deterministic basis may depend
on the noise, so its price below is the actual hit probability.

For either variant, if E_t vanishes on all training positions
in the coupled change the whole refit agrees, on *all* m.
For independent training rho<=T h D delta. For basis training
rho is bounded by the probability of an actual hit in the
selected data. If a fixed public set of h positions spans
all the columns except with probability zeta, the direct
estimates gamma<=zeta+r M 2^T (D delta)^(T/2) and
rho<=T h D delta hold, taking zeta for the entire bank.
Repeated training addresses may be charged by distinct input
coordinates. The full rank d is too large for this elementary
union estimate. In particular switching to an adaptive basis
does not by itself solve the problem.

A tempting alternative is to insert S=sum_i E_i already in
(154.1) as C_1=Q H+S, C_0=P H-a S. The matched algebra of
(154.3) then cancels the t term using S-E_t only. This is
**not** the DDH proof above: a S is a field vector and the
challenge supplies [a], not a. Including a public column
sum_i Y_i in H puts S in its row space. Rewriting Q as
Q+sum L_i-selector and P with the opposite a-multiple
then also changes the encoded rows by (a b_i-c_i) times
that same coefficient direction. It vanishes for honest tags
but not for the changed tag. One cannot keep the old Z formula
in both branches after this substitution.

## 5. Separate obligations

This is a construction of records and group evaluations, not
yet a five-state implementation at the required price. With
ell=poly(n), the literal counts per projection are O(d) group
elements per row, two plaintext field tables per bank, and
u(k+r) field elements for the masks. The coefficient features
at an address can be computed by scanning u positions and
expanding the fixed-arity products. To claim the leaf transfer
one must **also** price the group product, scalar actions,
equality and majority in the actual five-state menu model.
A polynomial-size group circuit is not that proof. One must
use compatible parameters for group operations and the two
independent ordinary terms; no assertion here that an earlier
modulus-size convention implies another. No extra assumption
about encoded corrections is proposed.

Open: a small joint rho and gamma at short physical price.
The statements above preserve the comparison B target of
[plan](plan.md), not a different user goal requiring only
encoded outputs. No cryptanalysis or hardness assessment.
