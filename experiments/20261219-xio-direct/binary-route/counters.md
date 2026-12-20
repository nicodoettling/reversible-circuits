# Independent check of Q54 and Q55

20 December 2026. **Keep, conditional.** [December B](../plan.md),
not uniform sampling; same positive NCT and rightmost-first A5
whole-product conventions. Internal proof audit of [Q54](../counter-product.md)
and [Q55](../counter-recursion.md). I find no blocking comparison,
utility or rate error. One interface clarification is needed for
the claim of *exactly* Q18: use the **shared public preprocessing
extension** below. It suffices in the actual assembly. No new
premise or security test. I do not have the bottom issuer.

## 1. Correlated signs

**Proved.** Q54 (54.2) holds; in fact one can replace
4 rho+2/(Q+1) by rho+1/(Q+1).

Write X=(A,rest), Y=(B,rest) for the visible records. Let E
denote the incident edge context. Conditional on the public
labels and E, the two signed channels must factor, with each
channel using only its own label. Further fields may be computed
from E,X,Y and fresh coins without the challenge signs. Put

    g(X)=E[T D(X,Y,E)|X].

The target is E[S g(X)] since S is conditionally independent of
the other channel and edge given X. Generate ghat using Q fresh
signed incident samples from X with fresh contexts. Expected
absolute error is <=1/sqrt(Q). Consider the **single** event

    H={|ghat|>b},    sigma=sign(ghat),    p=Pr(H).

Use fresh coins for H and sigma, in particular no incident edge
shared with the outer D. With h(Y)=Pr(H|Y), conditional independence
gives h(Y)=E[f(A)|B] where f(A) averages H over the entire first
channel at A and its new coins. Thus E|h-p|<=rho by (54.1).

At Y sample up to Q independent incident (E,X) trials conditional
on Y. For each, generate H,sigma as just specified from X alone.
On the first hit return sigma D on the **incident edge of this
trial**, not any edge used in ghat. Return zero on no hit. Given
Y,T the mean is s(Y)(1-(1-h)^Q), where s(Y) is the conditional
mean of sigma D on a hit (zero at h=0). Neither s nor h is
computed. Compare this test times p with the target weight h:

    |h-p(1-(1-h)^Q)| <= |h-p| + h(1-h)^Q
                     <= |h-p| + 1/(Q+1).

Hence E[1_H sigma g(X)] <= p b + rho + 1/(Q+1). The independent
coins matter for replacing g in this expression by its defining
conditional expectation. Now

    E[(|ghat|-b)_+] = E[1_H (sigma ghat-b)]
                    <= rho + 1/(Q+1) + 1/sqrt(Q).

Replacing g by ghat in E[S g] costs another 1/sqrt(Q); clipping
ghat to [-b,b] leaves a term bounded by b^2 by the X comparison.
This proves the sharper bound, including b=0. One need not assume
that a sign chosen for ghat maximizes the score for g. In Q54
lines 76-89 the second, exact estimate is the one to use; the
preceding informal excess-of-|g| sentence can be deleted.

It suffices to do this for sign D, with zero outputs implemented
by an independent fair sign. Integer thresholds and mixtures of
threshold signs implement the clipping bound nonuniformly. Sampling
the other record uses a freely chosen sign, not an observed one.
At most Q searches each with Q estimates of the original D,
plus counters and the conditional samplers, are needed. No power
of the input circuit size is taken. For two law differences and
a Boolean observation the conversion factor really is two:
the difference product is four times E[ST times the Boolean
observation], and E[ST]=0. An orientation depending on the edge
can multiply the sign observation; its product with ST still has
mean zero before observation. It must not be used to change a
channel conditional on its label.

**Label calculation.** At fixed S0 the change (A0,X0) to A in
(54.4) is invertible. Thus S0 is fresh uniform given A. With a
row permutation P, draw it too and put A0=P^(-1) A U. X0 is the
last block of A. This samples the parent and the other incident
lift exactly. The reverse sampler is identical. In general the
two given bare endpoints are **not** used to sample a connecting
edge. A test seeing a full parent sampled this way is legitimate;
making that parent a field of the single-record label would not
be justified.

For fixed P and two independent lifts from the reverse kernel,
the rank exception modulo two is bounded by
(2^d-1)2^(-3d) for d parent columns: subtract the U blocks.
Outside the exception a unit minor over the residue ring makes
the two projections of a uniform lifted matrix independent
uniform, row by row. Even on the exception each projection is
uniform, so the centered second moment is bounded by the
exception probability times the original second moment. This
gives operator norm <=2^(-d); averaging over P preserves it.
The conditional expectation from one label to the other factors
through the parent by the operator and its adjoint, giving
rho<=2^(-2d). For the extra column in utility the difference
of the two r's, after eliminating its top d coordinates, has
uniform independent lower 3d coordinates conditional on the
two S matrices. The union bound becomes
(2^(d+1)-1)2^(-3d), proving the stated variance bound. This is
a marginal average over the parent, not a per-parent assertion.

## 2. Q55 comparison

Use Q55's indices and t,M0,D_i,H_i; write b for a counter bit
and b'=b XOR f. All following changes are proof couplings on
supplied data. For each trial

    b=f+k b',  theta'=k 2^j U theta+rho,  e'=k 2^j P e+h.

Given the parent, translate the independent e' boxes to centered
H_(i+1)-boxes and determine the **printed** h by subtraction.
The variation bound per trial is <=L 2^t H_i/H_(i+1)
=L 2^(-3t). This compares the whole data because h is the same
deterministic function of parent, lift flags and e' in both
laws. Use full residue fields, with all descendants and every
other use recomputed. Keeping an old h or independently redrawing
the shared bank here would fail to give the asserted law.

Given the counters, translating the u_cj to v_cj is a bijection.
Direct substitution gives

    r0 = u-sum v_cj + w M0 theta,
    u' = v' - b' theta',       v'=U v_cj+V-f 2^j U theta.

In the first equality the parent input is u-a theta, not u.
Both theta' and v' have independent fresh uniform masks, even
between repetitions sharing v_cj. Conversely the simulation sets
rho=theta'-k 2^j U theta and V=v'-U v_cj+f 2^j U theta.
Neither public value needs the challenged bit. With nonnegative
counter representatives w is zero exactly for r1<=a; at a=0
this has probability 1/M0 and at a=1 it is 2/M0. Replace w by
one in **both** fields w,r0. Off these events this changes
nothing. It is not a change to the actual compiler.

Now all common data can be sampled before the counters. Conditional
on them for algebra, the forward difference of the convolution
at zero has the sign and weights of (55.7): the square of a
forward difference is Delta_(2s)-2 Delta_s, and a difference
can be placed on either factor by reindexing cyclically. At
t=1 this is -1/2 times the product convolution of the two
unit differences. For larger t the final difference Delta_M0
vanishes. No counters are revealed by the telescoping order.
The average over r can be taken after bounding each telescoped
pair, without making M0 copies in the comparison budget.

**Application of Q54.** Uncondition the neutral data before
applying the gap. For fixed r,j and selected changed trials the
edge consists initially of the common A, both P,S lifts and
the other independent parent randomness. The labels are only
the A' matrices. Each channel at A' contains fresh independent
theta',v',e', its y', and its issued record including its own
descendant bank. Its signed bit chooses (v',0) or (v'-theta',1).
The shared v_cj, all f's and the parent theta,e,u can be drawn
as edge randomness; the reconstructed h,rho,V use the visible
neutral fields as above. Treat those reconstructions as context
postprocessing, not as additional child labels. For a selected
repetition reuse the supplied descendant bank, populating all
other calls on it with fresh private coins. The other repetitions
sharing its v_cj use their own fresh masks and their prescribed
hybrid bit, not the selected sign. This works from either end.
A falling bit or f=1 changes an orientation in the test as in
Section 1. The counter telescope therefore needs no advantage
conditioned on the parent A, a derivative bit, a successful
reading or a shared preprocessed bank.

For nonroot m_k=K(k+1)+1 the changed-count L2 norm is at most

    (K+1)(j+1) sum_(u>=0) (u+1) 2^(-u/2) <=24 K(j+1).

Each flip probability uses only its own uniform starting
counter; the second starts at -r and need not be independent.
The geometric second moment is six, so Cauchy-Schwarz gives
3456 K^2 pairs after weighting. Even using the original Q54
bound, 2/(Q+1)<=1/sqrt(Q) and the factor two above fit C0.
The box costs on both sides, the two wrap charges and all rho
terms fit 2^(-t/2) eventually since log L=O(n), t grows as
n^(3/2), D_i>=N^Omega(1), and the number of immediate trials is
polynomial in n. For the linear bound couple the first counters
identically and telescope the second by an increment, allowing
all changed repetitions up to the stated P(n).

With the Q55 proof sample choices, sum_j log(Q_j+1)=O_c(n).
The circuit copy bound c1(Q+1)^3(S+A(N)) suffices, even counting
the fresh two-level sampling above. The deepest j0 layers fit
strictly below the root eventually; 2^j0<2(c+4)n ensures that
the error floor is below a_(j0)/(4C0) eventually. The remaining
loss 2^O(log^2 n) is N^o(1), including additions of that floor.
No dependence of the actual algorithm on c results.

## 3. Utility and implementation

At P l the corrected child value is A_l u_cj+b 2^j y_l
plus b' h_(P l), using k b'+f=b. The sum of the bit weights
is a+w M0 as an integer, hence the residual correction has
the stated **minus** sign. The strict-majority circular rule
adds at most three single-trial radii: intersect the selected
neighborhood with the good majority and use the circle metric.
Thus E_i=6t(E_(i+1)+H_(i+1)) suffices. Here 4td=o(n^2) and
d log(12t)=o(n^2), so H_d<=E_d, E_0<J' and all the radii
are <q/8 eventually.

For utility, with fixed P,f the column k 2^j P y+h is uniform
independently of P A: h covers the low j bits exactly because
2^j divides H_(i+1). The remaining lifts use independent S,X,rho.
Conditional on the chosen private u_cj, V still makes the
child private vector uniform independently of its public data.
Use the one-extra-column variance bound from Section 1. The mean
given A,y averages this lifted conditional mean over h and then
P,f. Jensen gives variance <=2^(1-2D_i) about the averaged global
mean, which is <=1/3 since the address and bit are randomized
independently. The margin to 3/8 is 1/24. For a fixed l the
2t possible (j,b) suffice; the two counters have identical
trial distributions. The majority tail exp(-m_j/32) uses fresh
public branches including their descendant banks. It would not
follow from repeating private calls at one fixed child bank.
This verifies (55.5). The ordinary nonroot sum is at most
2 exp(-16)/(1-exp(-16)); the root gains exp(-16 n^2), enough
even after the L union. Reuse by predetermined marginal calls
costs a union bound, not an assertion for adaptively chosen keys.

**Interface clarification.** [Q18 lines 32-34](../plain-linear.md)
literally name address bits or bits of that public row. Q55
uses additional rows computed from the public instance and
independent shared tapes, including permuted rows. I would say
it supplies *Q18 with the Q10 Section 6 shared-preprocessing
convention*, not literally a reader restricted to the unaugmented
row of A,y. This suffices without a further assumption:

1. For each bucket, axis and Q18 counter position prepare one
   Q55 tree below (18.3). Include it and its public tapes in
   the challenge. Store addressed rows indexed by the **original**
   local address l, composing the path's XOR translations in
   advance. The schedule identifies the node, public field and
   bit, not an index chosen by the private invocation. In (18.2)
   and Q18's embedding reuse the supplied tree and regenerate
   all private uses on it; for the other positions sample their
   trees freshly. All outside public changes can generate the
   trees directly. The root utility applies marginally by the
   exact uniformity of (18.3), for both fixed bits.
2. Count the additional stored fields explicitly: at most
   2^O(log^2 n) (I/B) L D up to poly(n) factors for all public
   trees, since D_d=D poly(n) and D_d^2<=L D_d eventually.
   This replaces the smaller *incremental* storage estimate of
   Q18 lines 199-203, not the number of private key uses.
   By [Q10 Section 6](../point-slot.md) each fixed public bit
   needs one whole-row lookup. The private pair of labels uses
   the unchanged bucket, column and opposite local coordinate
   lookup of [Q17 Section 5](../rectangle.md). No selection from
   the entire control bank at every instruction is required.
3. Keep all A r0, A' V computations parallel to descendant
   readings; V is released, not an L-entry private table.
   Each width D poly(n) dot product costs 2^o(n) D^128, at
   most 2^o(n) L^(1/4) since D<=L^(1/512). The remaining
   arithmetic adds O(log n) Boolean depth per layer above each
   dot product or normalized child bit. Fixed whole-product
   normalization on **every** input avoids a validity failure
   on a discarded bad trial. The tree and all copying cost
   2^O(log^2 n). Thus take any constant g<min(gamma,3/4)
   positive for Q18, absorbing the subexponential factors.

With negligible root eta0,beta0 this gives (18.5),(18.6)
unchanged and the J'' error allowance, then e.g. g_eff=
min(g,3/4)/2 in Q17. The slot cost stays
poly(n)((I/B) M L+I)(L^(1-g_eff)+1), retaining the saving
g_eff m/2 in log length on the leading term. The Q9 and outer
comparisons, all separate independent inputs, endpoint-only
verification and same-length fallback, finite prefix and fresh
call hybrids are still required. This audit verifies the
substitution, not those external premises or the missing
Section 1 publication algorithm.
