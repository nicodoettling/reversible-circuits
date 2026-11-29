# Even bridge cancellation obstruction v1

Status: PROVISIONAL author derivation, awaiting fresh referee review. Frozen
at entry; applies to a symmetric iid walk on a finite group with uniform
involutory labeled generating set S, no identity labels required. Repeated
labels representing the same element would require a separate symbol count.
We use exact distinct transvection labels in GL_d(F_2). Rightmost-first
multiplication; no mixing assumption and no bridge-update kernel.

Let G=<S>, M=|S|, p_j(x)=Pr[s_1...s_j=x], and m=2k>=2.
Every such even identity fiber is feasible. Under its uniform word law, at a
specified cyclic position the probability of two adjacent equal symbols is
p_{m-2}(I)/(M p_m(I)). The cyclic union event therefore has probability at most
min(1,m |G|^(2/m)/M). This holds also at m=2 (the two cyclic tests coincide;
the union bound is still valid). At m=0 the event is absent and handled directly.
For odd m this lemma makes no claim, even when that fiber is nonempty.

Proof. The real symmetric Cayley transition matrix has eigenvalues
lambda_1,...,lambda_|G| in [-1,1], with lambda_1=1. Transitivity gives
p_{2j}(I)=|G|^-1 sum_i lambda_i^(2j). Set a_j=p_{2j}(I). Cauchy-Schwarz
applied to the nonnegative numbers lambda_i^2 gives a_j^2<=a_{j-1}a_{j+1}.
All a_j>=1/|G| and a_0=1. Thus r_j=a_{j-1}/a_j is nonincreasing, so
r_k^k<=product_{j=1}^k r_j=1/a_k<=|G|. For a specified adjacent equal pair,
remove its two involutions and choose its common label in M ways. This is a
bijection to S times the length-(m-2) identity fiber. Rotation of an identity
word is a bijection of its fiber: moving the first factor to the end conjugates
the product I to itself. Hence every cyclic pair has the displayed probability.
Summing indicators and using the ratio bound proves the result. No sequential
independence or product of marginal rare-event bounds is used.

For GL_d(F_2), d>=2, M=(2^d-1)(2^(d-1)-1) and |G|<2^(d^2). Thus for even
m>=d^2 the target cyclic-duplicate probability is at most 4m/M. For any fixed
polynomial m(d)>=d^2 this is negligible in d. A polynomial algorithm that
always inserts at least one adjacent identical pair and only conjugates all
symbols or rotates the word is distinguished from U_d,m with advantage at
least 1-4m/M. This rejects that recipe only; arbitrary product-preserving
scrambling need not preserve the event. For q repeated outputs the attack
already works on one output. The test runs in O(md) bit comparisons.

Dependencies: elementary finite-dimensional symmetric spectral decomposition,
Cauchy-Schwarz, exact deletion bijection, union bound, and transvection library
count (choose nonzero u, then nonzero c in its (d-1)-dimensional annihilator).
No assertion about the unknown bridge mixing rate or any hardness assumption.
The first unproved obligation for a padded candidate is removal of the visible
cancellation event; an unspecified pseudomixing hypothesis is not a repair.

Required finite falsification checks: GL2/GL3 even return ratios and exact
adjacent-equality probabilities; m=0,2; negative eigenvalue periodicity; compare
max bound to1 when tiny d makes it vacuous. Further finite test across several
symmetric walks should verify the spectral argument's boundary assumptions.
