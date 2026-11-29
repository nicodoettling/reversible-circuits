# Exponential sparsity of the linear-length ambient return event

Author version 001, 2026-11-29. Scope is the K144-M1 model at every integer s >= 15, with d=144 equally weighted, distinct involutions, rightmost-first products and m=36s. Let Z_s(j) count literal j-letter returns. No hypothesis on expansion, mixing of bridge words, or computational hardness enters. This author proof is pending nonauthor review.

**DENS.** Define rho=2 sqrt(2)/3, alpha=(1+rho)/2, a=1/(49 d^2), k=floor((s-1)/10). Then

    Z_s(36s) / d^(36s) <= (rho/alpha)^(2k) + (1-a(1-alpha))^(18s).

In particular this probability is O(exp(-c s)) for some absolute c>0. The bound at small s may exceed one. The proof identifies a few single-axis words used for comparison and counts returns of the original uniform walk.

## A locally free comparison

Fix axis 0 and use the first two of its three blocks. Write U(f)=1+E_01(f), L(f)=1+E_10(f) over F2[t], and substitute the cyclic shift B for t to get actual M1 actions. Denote A=U(t), D=U(t^2), C=L(t). These names are local matrix abbreviations; the M1 coefficient named A is unused. K144 lengths are 1, 4, 1 respectively: D is the commutator of e_02(B) and e_21(B). All three are involutions. H={1,A,D,AD} consists of U(f) for f=0,t,t^2,t+t^2. Each nonidentity f has positive degree. The generators

    u=C,   v=A C A,   w=D C D

are three involutions. Over F2[t] they generate a copy of C2*C2*C2. To verify this, an alternating product of upper U(f) with f nonzero in {t,t^2,t+t^2} and lower L(t) has degree precisely the sum of the degrees of its factors. The product of their leading matrices alternates E_01 and E_10, so it is a nonzero matrix unit. Lower terms have smaller degree. This site of the argument concerns the nontrivial 2-by-2 block of an invertible 3-by-3 block matrix. Any nonempty word on u,v,w with consecutive symbols distinct can be written h_1 C (h_1 h_2) C ... C h_r, with h_j respectively 1,A,D. Consecutive h differ, each interior product is a nonidentity H-element, and possible identity end factors may be omitted. The resulting polynomial product has positive degree and hence is nonidentity. No claim about a globally free subgroup of a finite group follows.

An unreduced product of j comparison generators has matrix degree at most 5j. Every polynomial of degree <s is faithfully evaluated at B, since B is one cycle of length s and I,B,...,B^(s-1) send a basis vector to different basis vectors. Consequently if j <= 2k the formal product is identity exactly when the actual product is identity. Necessity uses that an unequal constant-coefficient invertible map on an axis moves a nonzero vector on every line where its matrix is nonidentity; all other coordinates can be chosen valid. Sufficiency is direct substitution. Valid point semantics suffices since invalid encodings are fixed. Cancellation of equal consecutive comparison generators is legitimate in both models. This proves local equality of all closed-walk counts at length 2k.

Let Q be the normalized Cayley average of u,v,w in the regular representation of the finite K144 group. Its normalized trace at exponent 2k equals the return probability of the simple walk on the infinite 3-regular tree. To bound this probability without a spectral citation, assign weight f(x)=2^(-dist(root,x)/2) on that tree. The expectation of f after one step from a nonroot vertex equals rho f(x); at the root it is 1/sqrt(2) <=rho f(root). Iterating the pointwise inequality gives E_root[f(X_j)]<=rho^j, and the return indicator is bounded by f. Thus tr_norm(Q^(2k))<=rho^(2k).

## Comparing the original walk

Let P=d^(-1) sum_g T_g in the same finite regular representation, over the individual M1 literals. Its square averages d^2 two-letter translations and is self-adjoint positive semidefinite. Each of u,v,w has a literal word of odd length 1,3,9. Append the true length-five word X Y X Y e_01(I), taking X=e_02(I), Y=e_21(I) on axis 0. The elementary commutator gives XYXY=e_01(I). These three even representatives have at most seven two-letter factors.

For any vector f and any product h=b_1 ... b_r of r<=7 two-letter factors, unitary telescoping, then Cauchy--Schwarz, gives

    ||f-T_h f||^2 <= r sum_j ||f-T_(b_j) f||^2
                    <= 2 r^2 d^2 <f,(I-P^2)f>.

The last inequality bounds a single nonnegative term in the sum over all d^2 literal ordered pairs. The order of translations may be reversed under a right-regular convention; the same telescoping bound holds along the reversed factorization. Averaging over u,v,w and dividing by two yields the quadratic form inequality I-P^2 >= a (I-Q).

Write p_i,q_i for the decreasingly ordered eigenvalues of P^2,Q. The min-max theorem gives p_i <= 1-a(1-q_i) for every index, with 0<=p_i<=1 and -1<=q_i<=1. The fraction of indices with q_i>alpha is at most tr_norm(Q^(2k))/alpha^(2k). The normalized trace of (P^2)^(18s) is consequently at most (rho/alpha)^(2k) plus (1-a(1-alpha))^(18s). In a regular Cayley representation this trace is exactly the uniform literal return probability at length 36s, proving DENS. This comparison does not presume commutation of P and Q.

## Finite-envelope obstruction

Take X,Y independently uniform on the d^(18s) literal half-words and let w=X rev(Y). Its ambient return probability is the DENS quantity. A deterministic one-pass recognizer for some literal envelope L has at most W distinct states after X. For each midpoint state i, let a_i be the ambient probability mass of half-words y in that state for which y rev(y) belongs to L. If an x and such a y both reach i then x rev(y) is accepted. Thus Pr_ambient[L] >= sum_i a_i^2 >= (sum_i a_i)^2/W. If L contains an alpha_0 fraction of mirrors, its ambient density is at least alpha_0^2/W. In particular a complete envelope containing every return has density at least 1/W. Exactly uniform draws in such an envelope hit genuine returns with probability at most W times the DENS bound. This also applies to a one-way deterministic communication protocol with W possible midpoint messages. No polynomial-time space or width bound is claimed for an arbitrary rank/unrank algorithm. A polynomial-memory recognizer can have exponentially many states.

The qualification about containing mirrors matters. Their U_s probability is d^(18s)/Z_s(36s). Independently of the known m=4 histogram, on every Dyck path of semilength n=18s one may push with >=d-1 choices and pop by repeating the top. Unique deterministic free reduction recovers the path. Hence Z_s(2n)>=Cat_n (d-1)^n and every mirror collectively has U_s mass <=(n+1)(2n+1)(d/(4(d-1)))^n. An envelope need not retain any mirrors to contain a 1-negligible fraction of U_s. This obstruction is scoped to the declared retention property.

**Falsification checks to perform.** At s=15, k=1, only words of comparison length two are used, so no long girth extrapolation is needed. At comparison length >=s/5 the argument permits a wrap and makes no prediction of faithful substitution. A long product of A and D without alternating C would not acquire the sum of degrees; the free-word argument explicitly multiplies adjacent H factors first. The trace comparison bounds individually sorted eigenvalues by min-max; replacing it by an inequality of noncommuting powers would require a different proof. Quantitative constants are asymptotic, and no practical small-s rejection rate follows from this upper bound. No stochastic independence or CP-1 product estimate is used.
