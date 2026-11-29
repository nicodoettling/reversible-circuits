# R3 Algebra and Probability Notes (T0 Review)

These are independently reconstructed arguments, not certifications of paper
proofs. They repair the identified interpretations only under the hypotheses
stated here. Coordinator integration and any repaired canonical version still
require a fresh exact-version recheck.

## P1. Universal first moment and unique decoding

**Proved here.** Let n >= 1, 0 <= k <= n, V = F_2^(2n), and Omega the matrix
[[0,I],[I,0]]. Let A be uniform among ordered full-column-rank isotropic
2n-by-k matrices. Let C = im A. Every k-dimensional isotropic subspace has
the same number of ordered bases, so C is uniform among these subspaces.
Define wt(v) as the number of nonzero qubit pairs and
Vol_n(r) = sum_{j=0}^{min(r,n)} binom(n,j) 3^j for integers r >= 0.

The symplectic group is transitive on V minus {0}, without a finite-dimension
restriction. For nonzero u != v with u odot v = 1, T_(u+v) sends u to v.
If u odot v = 0, the two linear functionals u odot (-), v odot (-) are
independent: nondegeneracy and independence of u,v imply this over F_2.
There is z satisfying u odot z = v odot z = 1. Two of the preceding
transvections send u to z to v. Equality u=v needs the identity map.
The transvection preservation argument is in P2 below, not a literature input.

Uniform C is invariant under every symplectic map. Thus Pr[v in C] is
constant on nonzero v. Summing these probabilities gives 2^k-1, hence

    rho_(n,k) = Pr[v in C] = (2^k - 1)/(4^n - 1), v != 0.

For every integer r >= 0, linearity of expectation, not independence, gives

    E[#{c in C minus {0}: wt(c) <= r}] = rho_(n,k) (Vol_n(r)-1).

The zero vector must be subtracted. The original checker's docstring asserting
rho Vol_n(r) as an equality is false already for n=k=1,r=0: actual 0,
claimed 1/3. Its computed expression is nevertheless a valid upper bound.

For any integer 0 <= w <= n, if C has no nonzero vector of weight at most
2w, every received b has at most one pair (x,e) with b=Ax+e and wt(e)<=w.
Indeed two distinct pairs produce nonzero A(x+x')=e+e' of weight <=2w;
full column rank is needed to infer x=x' when A(x+x')=0. Markov gives

    Pr_C[bounded-weight decoding is not globally unique]
       <= min(1, rho_(n,k) (Vol_n(2w)-1)).

Here "globally unique" means at most one decoding for every b, not existence
for every b. This uniform-in-b bound needs no noise independence. For a
planted b=Ax+e with wt(e)<=w, it bounds the chance of a spurious pair.
If e is fixed independently of A with wt(e)<=w, the sharper exact expectation
of the number of spurious pairs is rho_(n,k)(Vol_n(w)-1): enumerate e' in
the radius-w ball except e and test whether the nonzero e+e' belongs to C.
This sharper assertion cannot be transferred to an adversarially A-dependent
e. Neither assertion is a pointwise posterior guarantee conditioned on (A,b).

For the paper's PKE regime k=n and p(n)=Theta(n^(-1/2)), take a fixed
K larger than an eventual upper constant in p(n)*sqrt(n), and set
w=ceil(K sqrt(n)). For large n, 2w<=n and

    log_2 Vol_n(2w) = O(sqrt(n) log n) = o(n).

For example, bounding each term by (3n)^j yields this estimate. The collision
probability is at most 2^(-n+O(sqrt(n)log n)). For W~Bin(n,p),
Pr[W>w] <= exp(-c sqrt(n)) for some fixed c>0. This follows directly from
Pr[W>=w] <= exp(mu(exp(t)-1)-tw), mu=np, by taking a constant t>0
such that the exponent is negative of order sqrt(n); p=Theta(n^(-1/2))
and w/mu is bounded away from one. A similar lower-tail estimate establishes
W=Theta(sqrt(n)) with overwhelming probability, not deterministically.
The sum of these two error bounds is negligible in n, the declared security
parameter here. Other parameterizations must recompute negligibility.

The historical table uses w=ceil(np) or ceil(np+6 sqrt(np)). Its numbers
are correct as loose collision bounds. The second is a Poisson-standard-
deviation proxy, not exactly six binomial standard deviations. Neither cap
itself makes the overflow probability negligible asymptotically: a mean cap
has about half the mass and a fixed six-sigma cap has a nonzero limiting tail.
Use an explicit larger cap such as K sqrt(n) for an overwhelming statement.

**Statistical separation, proved here.** For any fixed full-rank A with k=n,
the set S_A=C+B_w has size at most 2^n Vol_n(w). A uniform b belongs to
S_A with probability at most 2^(-n)Vol_n(w), whereas planted b belongs with
probability at least 1-Pr[W>w]. The joint (A,b) laws therefore have TV at least
1-Pr[W>w]-2^(-n)Vol_n(w)=1-negl(n) for the preceding cap. This is an
information-theoretic event; finding it efficiently is not proved.

**Literal unique words are refuted.** Already take n=2, A=(e1,e2), b=e1+e2,
and w=0. Exactly one decoding pair exists, but (a1,a2,b) and (a2,a1,b)
are distinct ordered words with identical endpoint and the same empty
T-part. Reordering persists for arbitrary n and ordinary random secrets;
additional doubled letters create still more words if length is not frozen.
Even at a fixed length reordering suffices. A unique pair yields a unique
*encoding* only after canonical subset and qubit order, one use of b, and
one permitted nonzero Pauli per noisy qubit have been imposed explicitly.

## P2. Transvection dictionary and its exact scope

All vectors are columns; matrices act on the left, rightmost first. Put
N_v=v v^T Omega and T_v=I+N_v. Because the form is alternating,
N_v^2=0, so T_v^2=I (including v=0). Expanding the pairing after applying
T_v cancels the two mixed terms and the remaining v odot v term vanishes;
T_v is symplectic. For symplectic C, C^T Omega=Omega C^(-1), so
C T_v C^(-1)=T_(Cv).

If u odot v=0, N_u N_v=N_v N_u=0, so the transvections commute. Conversely,
if the pairing is one, u,v are independent and
N_u N_v=u v^T Omega, N_v N_u=v u^T Omega are unequal: for instance their
values on u differ. This proves the iff, also allowing zero labels.
The right Hurwitz rule is (T_a,T_b)->(T_b,T_b T_a T_b), hence the label
formula (a,b)->(b,a+(a odot b)b). For fixed b this is linear in a.
It is not jointly linear as a map V x V -> V x V. The historical wording
"linear on labels" should be replaced by the displayed explicit formula.

For pairwise orthogonal labels, all cross terms vanish, giving

    product_i T_(a_i)^(x_i) = I + S Omega,
    S = sum_i x_i a_i a_i^T,   diag(S) = sum_i x_i a_i = Ax.

Omega is invertible, so this product is I iff S=0. A full nonzero-vector
product for a k-dimensional isotropic subspace has S=0 for k>=3, while
for k=1,2 it does not: in coordinates, diagonal sums are 2^(k-1) modulo
two and off-diagonal sums are 2^(k-2) modulo two (handle k=1 separately).
The empty k=0 product is I. This proves the general statement independently
of the n<=3 enumeration, including its minimal cases.

Let L be a Lagrangian with basis matrix P. All products using labels in L
are I+P B P^T Omega for symmetric n-by-n B. The *full* family of labels
generates every symmetric B: e_i e_i^T gives diagonal matrix units, and
(e_i+e_j)(e_i+e_j)^T+e_i e_i^T+e_j e_j^T gives the off-diagonal symmetric
unit. This group is additive Sym_n(F_2), because P^T Omega P=0.
It has dimension n(n+1)/2. An arbitrary selected set of labels spans only
the subspace of Sym_n generated by its rank-one outer products. With just
n independent basis labels the dimension is n, not n(n+1)/2 (for n>=2).
For full-column-rank paper A, diag(S)=Ax also shows that S=0 forces x=0;
the seven-label relation uses a dependent label set, not the paper's basis.

The label of the zero Pauli is not a nontrivial transvection: T_0=I.
Thus nonzero vectors, rather than all vectors literally, label the
nontrivial transvection class. The diagonal projection is a group
homomorphism only on the commuting subgroup just described, not on Sp.

Since P is injective and P^T Omega is surjective,
rank(P B P^T Omega)=rank(B). If *both the code and the noise* lie in this
same shear subgroup, multiplication becomes addition and noise rank is
matrix rank in Sym_n. Only with this noise/ambient-law restriction is W7
literally an additive rank-metric decoding identification. Arbitrary Sp
noise need not remain in this subgroup, and applying diag does not preserve
rank or send arbitrary low-rank errors to the paper's depolarizing law.
No hardness implication follows from this algebraic identification.

## P3. Rank length in GL, rank separation in Sp, and limits

**Proved here, GL only.** In GL_d(F_2), using all nontrivial transvections
I+u c with u!=0, c!=0, c(u)=0, word length equals rank(g-I). The lower
bound follows by rank subadditivity under products. For the upper bound,
if g!=I let F=Fix(g), choose a not in F, and put u=g(a)+a. On V/F,
[a] and [g(a)] are both nonzero, since g preserves F. They are either equal
or independent over F_2. Thus a linear functional c vanishing on F can be
chosen with c(a)=c(g(a))=1. It has c(u)=0. The transvection I+u c
fixes F and sends g(a) to a, so (I+u c)g has one more fixed direction than
g. Its rank defect decreases by exactly one (the rank-one update cannot
decrease it by more). Induction proves the bound. For d=1 only I occurs.

This proves the GL equality in O1 without relying on a recalled theorem or
extrapolating GL_2-GL_4. It proves neither generic additivity probabilities
nor the peeling success rates. Even with k+t strictly below diameter,
take GL_3, public T, secret x=1, noise E=T. Then Z=T*T=I and left T
increases rank, so the algorithm outputs 0. Repeated generators/noise have
positive mass in the stated distribution. Keep W4 empirical.

**Sp equality is false.** In Sp_4(F_2), the product T_e1 T_e2 T_(e1+e2)
has columns (1,2,6,9) in the script's bit convention. Its defect has rank
two; its length in *all symplectic* transvections is three. Exhaustive BFS
over the 720-element group with all 15 generators verifies this exact
counterexample. This is not a counterexample to the GL equality: the
symplectic generating set is smaller than all GL transvections.

**Proved here, rank separation under explicit noise.** For any commuting
isotropic product P in dimension 2n, rank(P-I)<=n. Since
PE-I=(P-I)E+(E-I), rank(PE-I)<=n+rank(E-I). No independence is needed.

For uniform g in Sp_(2n)(F_2), transitivity on nonzero vectors implies
Pr[gv=v]=1/(4^n-1) for each v!=0. Therefore

    E_g[2^(dim Fix(g))-1]=1,
    Pr[dim Fix(g)>=s] <= 1/(2^s-1), 1<=s<=2n.

Consequently, if rank(E-I)<=t<n always, the rank-threshold test at n+t
accepts every PE, but accepts uniform Sp with probability at most
1/(2^(n-t)-1). A failure probability eta for the noise-rank cap subtracts
eta from this advantage. Negligible error needs n-t=omega(log lambda) for
the chosen parameter lambda, plus negligible eta. In particular t=o(n)
suffices when lambda=n. For t>=n the inequality is vacuous. This repairs
the missing quantitative step of O2; it does not certify the unqualified
original conclusion for arbitrary noise.

**W6 remains unresolved.** Knowledge of a public commutative matrix algebra
gives membership and coordinate linear algebra, not a general noisy decoder.
For any binary code C in F_2^d, embed v as
N_v=[[0,diag(v)],[0,0]]. Then (I+N_u)(I+N_v)=I+N_(u+v), and the
span of {I+N_c:c in C} is the commutative square-zero algebra spanned by
I and the N_c. Noisy multiplication by I+N_e gives exactly the binary
decoding equation y=c+e, with rank(N_e)=wt(e). A general efficient noisy
decoder here would solve the corresponding binary decoding task. This is
an algebraic implication, not an endorsement of any hardness conjecture.
Without even a uniqueness promise, C={00,11}, y=01, wt(e)<=1 already
has two valid decompositions. No torus/Gabidulin decoding theorem has been
checked or imported in this review.
