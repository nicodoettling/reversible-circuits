# Statement-Only General Bridge Review T0

Work only from this file and ordinary finite probability/group theory. Do not
read the parent experiment's definitions, proofs, reports, ledger, checkers,
other reviewer directories or current coordinator notes. Preserve that exposure
boundary until your complete report is frozen. Write report.md and any new
finite checks in this r1-blind directory only. No source edits, commits, pushes,
descendants, packages or campaign operations. Independently prove, refute, or
state the missing hypothesis for the statements below. Supply exact finite
counterexamples where possible; enumerate small/degenerate boundary models.

## Definitions

Finite nonempty symbol set S, finite group G, ev:S->G, uniform symbols nu.
Words are ordered, rightmost-first action, p_j is the product law of j iid
uniform symbols. Omega(j;g) is the fiber, U(j;g) its uniform law when nonempty.
Assume a normal subgroup G0 and a in G with ev(S) subset aG0. Set C_j=a^jG0,
u_j=Unif(C_j), delta_j=|G0|p_j-1 on C_j, chi_j=||delta_j||_2,u_j,
d_j=||delta_j||_1,u_j/2, epsinf_j=max_Cj |delta_j|.
For m>=1,0<=r<=m,k=m-r and p_m(e)>0, Q(m,r) draws an iid prefix W of k
symbols and a uniform r-symbol completion with endpoint eval(W)^-1. If none
exists it outputs one failure symbol, shared by all infeasible prefixes.

## Statistical Statements

T1. TV(U(m;e),Q(m,r)) equals TV(the k-prefix marginal of U,Unif(S^k)), and
equals (1/2)sum_g p_k(g)|p_r(g^-1)/p_m(e)-1|.

T2. If epsinf_r=eps<1, Q never fails, U(w)/Q(w) lies between
(1-eps)/(1+eps) and (1+eps)/(1-eps), and TV<=eps/(1-eps).
If eta=chi_k chi_r<1, TV<=(d_r+eta(1+d_k))/(1-eta).

T3. chi_j is nonincreasing; epsinf_(j1+j2)<=chi_j1 chi_j2. For symmetric nu,
|G0|p_(2j)(e)-1=chi_j^2. For symmetric nu, even m0<=m and
|G0|p_m0(e)-1<=eps^2<1, TV(U(m;e),Q(m,m0/2))
<=(eps/2+2eps^2)/(1-eps^2).

T4. Every cyclic window of m-r symbols of U has the same distance from iid
as T1, and shorter windows have no greater distance. chi_j<=eps implies
|S|^j>=|G0|/(1+eps^2). For symmetric nu and even m with
|G0|p_m(e)-1<=eps^2, infer m>=2log(|G0|/(1+eps^2))/log|S| when |S|>1.

## Computational Statements

Families indexed by lambda; efficient=PPT in lambda. When needed, eval has an
efficient canonical representation, F is an efficient factorizer with
F(h) in Omega(r;h) always for reachable h, and inverse symbols form an efficient
involution. F' denotes independent coins. For uniform B in S^r let h=eval B
and B'~U(r;h) with conditionally independent coins. PF0 compares F(h) with B
(optionally include h, since it is efficiently recoverable). PF1 compares
(B,F(h)) with (B,B'). PU2 compares (F(h),F'(h)) with (B,B').

T5. For any completion Comp and Samp=(iid W,Comp(W)), for every test D,
|adv_D(Samp,U(m;e))-adv_D(Samp,Q(m,r))|<=TV(U,Q).

T6. Against a distinguisher class closed under the efficient randomized maps
used, PF0 error e0 and PU2 error e2 imply PF1 error<=e0+e2. PF1 error e1
implies PF0 error<=e1 and PU2 error<=2e1. Classify whether these statements
themselves ground a sampler in a distinct computational assumption.

T7. On one fixed nonempty fiber, a refresh R that preserves the product has
Stat error e1 if R(U) is e1-indistinguishable from U, and Forget error e2
if R(B0),R(B1) are e2-indistinguishable for every pair in that fiber, with
one common bound. These imply sup_B adv(R(B),U)<=e1+e2. Conversely a common
HB error e implies Stat<=e and Forget<=2e. State exactly which distinguisher
quantifiers support any uniqueness claim for perfect Stat and Forget.

T8. If a Markov kernel M has stationary pi and A has pi(A)>0, define
Phi(A)=Pr_pi(.|A)[X1 notin A]. If initial mu<=C*pi(.|A) pointwise, then
Pr_mu[X_T notin A]<=CTPhi(A), giving the indicator-A distinguishing bound
pi(A^c)-CTPhi(A). For an almost-sure invariant I, its marginal stays fixed.
State efficiency conditions on the tests before inferring computational
nonmixing. Also classify what an efficient stationary postprocessing map
can/cannot imply for computational indistinguishability.

Check m0=0, r=0,m, odd/period-two infeasibility, trivial/repeated symbols,
rare fibers, uniform versus nonuniform adversaries and finite security classes.
Do not infer theorem truth from tests. Freeze full report before any unblinding.
