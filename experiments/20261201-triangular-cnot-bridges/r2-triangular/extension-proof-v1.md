# Exact column lifts and a counting reduction, version 1

Author proof frozen 2026-12-01 under plan T0. Write b=n−1, n≥2. The terminal
symbol is g_b. Full matrices act rightmost first. Angled brackets below
denote coefficient extraction in a formal power series over the rationals.

## EX1. The target law of the projection

Delete g_b from a literal word to obtain a base z=(z₁,…,z_h) on the first
b wires. The remaining information is a vector x of h+1 nonnegative gap
multiplicities summing to K=L−h. Every pair (z,x) determines a distinct
literal word. Write P_t=z₁⋯z_t, P₀=I_b, and v_t=P_t e_b. Split the full
matrix into its b×b block and last column above the diagonal. Multiplication
of blocks (P,c)(Q,d)=(PQ,c+Pd) shows that the full endpoint is
(P_h, Σ_t (x_t mod 2)v_t). Thus P_h=I_b is necessary. For each closed base,

    C_z(K) = Σ_{a∈ker[v₀ … v_h], |a|≤K, |a|≡K mod 2}
                  binom(h+(K−|a|)/2,h).

Indeed a fixes the parities of x, leaving (K−|a|)/2 freely distributed pairs.
When the global law exists its base marginal is C_z(L−h)/Σ_w C_w(L−|w|),
summing over closed bases of all lengths ≤L. At fixed h the denominator is
restricted to that h. Uniform x among successful lifts completes an exact
sampler if the correct base was already drawn. For a fixed n and L the two
stages together give each admissible literal word exactly the same weight.

In extension_v1.py define F_t(k,u) as the number of nonnegative allocations
from gap t on, total k, with XOR of odd columns equal to u. F_{h+1}(k,u)
is 1 for k=0,u=0 and zero otherwise. Skipping gap t or first adding one
g_b gives F_t(k,u)=F_{t+1}(k,u)+1_{k≥1} F_t(k−1,u+v_t). The two branches
are disjoint even when the outcome has many identical g_b letters. Ordered
integer unranking, using these branch counts, is a bijection. The global
enumerating version gives each ranked fixed-base fiber its consecutive
interval of ranks. Uniform fair binary integer rejection needs <2 proposals
in expectation (one for a singleton). Mapping m=ceil(log₂ M)+p bits to
floor(Mx/2^m) for a fiber of size M perturbs uniform by at most 2^{-p}.
Both outputs remain exact identities.

The explicit table takes (h+2)(K+1)2^b integer cells, each of O(L log(n+1)+1)
bits; polynomial arithmetic per cell, decoding O(L) comparisons, plus output
bookkeeping. Listing the candidate bases is exponential for growing n and L.
Even a rank-compressed version may have rank b: visit e_b and each e_b+e_i,
i<b, and return after each via the adjacent word for I+E_{i,b} and its
reverse. The length is polynomial by the remote formula below. Choosing all
subsets of these b independent gap vectors produces 2^b syndrome values
over budgets ≤b. This is a state lower bound for an explicit reachable-
syndrome implementation retaining every reachable value. It makes no
unrestricted complexity assertion.

## EX2. Equal prefix invariants, different extension masses

For n=4,h=4,K=2 use z=(2,2,1,1) and z'=(2,1,1,2). Both are closed and
each contains two copies of symbols 1 and 2. Their gap columns are
(4,6,4,4,4) and (4,6,6,6,4), using bit value 1 for e₁. The spans coincide.
Two terminal insertions may occupy one of five single gaps twice, or two
distinct gaps with equal columns. The respective counts are
5+binom(4,2)=11 and 5+binom(2,2)+binom(3,2)=9. The base endpoint, length,
gate totals and full gap-column span together cannot determine C_z(K).

## EX3. A polynomial-time counting reduction

**Statement.** An oracle that returns the exact integer C_z(K) for every
explicit closed base z and integer K computes, with polynomial time and
queries, the number of exact covers by triples of an explicitly listed
family. This is a limitation of that particular arbitrary-base exact
primitive. The reduction concerns neither the global randomized sampler
nor approximate, average-case or promised-base evaluation.

Let the ground set have 3k elements. For even k append three new elements
and the single triple consisting of these three. Every cover extends
uniquely, and k is now odd. The empty original ground set can be handled
directly. Index elements 1,…,m with m=3k, set b=m+1, n=b+1, and K=k+1.
For each ground subset A define H_A=∏_{a∈A}(I+E_{a,b}) in UT_b; in
particular H_A e_b=e_b+χ_A. The factors commute. For b>a+1, the literal
word for I+E_{a,b} is (X g_{b−1} X⁻¹)(Y g_{b−1}Y⁻¹), with
X=g_a⋯g_{b−2}, Y=g_{a+1}⋯g_{b−2}. X e_{b−1} and Y e_{b−1} differ
precisely by e_a. Both conjugates have covector e_bᵀ and zero cross term.
This is ≤4b letters. At distance 1 use the literal generator g_a.

Given integer t,u≥0, concatenate a block H_A (g₁g₁)^t H_A⁻¹ for every
listed triple A, followed by H_[m] (g₁g₁)^u H_[m]⁻¹. Write C(t,u) for its
C_z(K). All these bases end at identity. Each of the 2t extra gaps created
by the dwell at A has value v_A=e_b+χ_A since g₁ e_b=e_b (b≥4) and
g₁²=I. At the final block 2u extra gaps have value v_*=e_b+χ_[m].
All other gap columns, with multiplicity, agree with the t=u=0 baseline.
This follows also by inserting a pair in a base path and observing that its
two additional positions have the same terminal column. Batches are
distinct even when two triples coincide or an intermediate base gap also
has that vector.

Now C(t,u) is the value of a bivariate polynomial of total degree at most K.
For r insertions into a batch of 2t slots the stars-and-bars count is
binom(2t+r−1,r), a polynomial of degree r for r>0 and 1 for r=0. This
formula holds also at t=0. The contribution's XOR is (r mod 2)v_A and is
independent of how the r identical gates are split. Sum products of these
polynomials over totals assigned to the batches and the fixed baseline gaps,
with total K and XOR zero. The same reasoning applies to u.

A term in [t^k u]C reaches total degree K. It must use exactly k insertions
in triple batches and one in the final batch; none remain for baseline gaps.
Their XOR in the bottom coordinate is zero since k+1 is even. Each of the m
ground elements must have odd incidence among the selected k triples counted
with repetition. Total incidence is 3k=m. Positivity forces incidence exactly
one at every element. Thus no triple can repeat and the selected indices are
an exact cover. Every such cover contributes (2t)^k(2u) to that monomial.
Since a forward difference in u removes the pure t^{k+1} term, k forward
differences in t give the coefficient exactly:

    #covers = Σ_{a=0}^k (−1)^{k−a} binom(k,a) [C(a,1)−C(a,0)] /
              (2^{k+1} k!).

There are 2(k+1) explicit queries. Each base has polynomial length in m and
the number of triples, with a_i≤k. Every answer is at most binom(|z|+K,K),
with polynomial bit length. Reconstruction and the forced-triple step also
use polynomial bit time. The conclusion needs only the proved reduction;
no invocation of an external classification of counting problems is needed.

## Scope of the first remaining obligation

An exact all-length sampler following this deletion would need a polynomial
procedure for the *jointly tilted* random choice of h,z,x. EX3 shows what
is encoded if arbitrary hand-specified base weights are computed exactly.
It leaves open a method that samples the aggregate measure directly, avoids
arbitrary base queries, or only approximates weights on typical histories
under a proved change-of-measure bound.

