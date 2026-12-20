# Q117 audit, linear public histories and a parallel coefficient formula

20 December 2026. [Checkpoint](compact-checkpoint.md),
[Q117](../compact-parity.md), [Q116](../random-parity.md).
**Keep Q117 at its stated scope.** No blocking gap found. Sections
2-4 below are additional forward transfers, not the missing predictor.
All use the [December B](../plan.md) and Q116 Section 1 convention:
positive same-wire NOT/CNOT/Toffoli words, distinct wires, rightmost
acts first, arbitrary fixed polynomial source bound, N=2^n.

## 1. Independent audit

**Line law.** Fix the history, the current smooth weights, the
address x (drawn before this trial), and phi, hence u,i,z. Off Z=i,
every normalized V has exactly q-1 equally likely choices of t_*.
For each fixed t_* the map (s,form position) to
(t=s t_*,actual form) is bijective. Conditional on the form-order
randomizers and after reindexing, the law is the product over
(t,lambda) of the response laws on (phi,i+t V,lambda) followed
by their own uniform orientations, shifts and blank coins. These
laws need not be identical for different t. The product is the
same for each t_*; it remains so after forgetting the randomizers.
In particular t=t_* is not omitted. The argument also covers r=1.

At Q117 lines 194-197 read "all the reindexed readings" as **only
that slot's** array at the fixed address (or its full reindexed
response words), not sibling-slot arrays, the original ordering,
the reference data, or trial acceptance. Only this marginal is
needed. Use one fresh fair abstention bit per trial shared across
addresses, sampled independently of all decisions to abstain. No
table of coins indexed by x is needed.

**Scores.** Before dropping Z=i, each s!=0 gives a uniform point,
the forms average over all nonzero forms and the shifted ignored
bits are uniform. Thus the mean at fixed phi depends only on u,
with uniform row mean the conditional expected score. Apply
(116.2) before the line argument. With mean >=7 rho/8, the
probability of a nondegenerate line of observed mean >=rho/2
is >=3 rho/8-q^(-r), hence >=rho/4 eventually. The form-square
sum is q/(q-1); the list cap 32/rho^2 and agreement fraction
rho/4 follow by squaring and boundedness respectively.

**Interpolation.** For W=floor(rho q/64), the monomial count
dominates the area (W+1)^2/(2r), strictly greater than
rho^2 q^2/(8192 r)>32q/rho^2. The agreement count exceeds W.
If the true graph factor repeats, deleting one copy preserves
all the imposed zeros and lowers weighted degree by r. Thus
minimal weight indeed makes the derivative nonzero *on that
curve*, including in characteristic two. The simple-root lift
works over the truncated series ring, since the correction
is divisible by the old precision and its square vanishes
at the doubled precision. For a wrong nonabstention the easier
bound in Section 2 below also suffices.

**Recursion.** The expected signed correctness with true references
is >=rho/4-2W/(q-1). Subtracting l delta=rho/128 afterwards leaves
>rho/8. This does not assert positive correlation conditional on
the basis or on viable children. The stated viable-history recursion
gives b_0<1 by a geometric sum. Given the parent data and viable
child histories the fresh child runs fail with probability at most
l times the inductive negligible bound. Thus rho/32 per try and
the Q116 capped update with rho'=rho/8 suffice. Its denominator
need not be dyadic here: the numerator and denominator of the
fixed rational update have O_c(log n) bits, and the previous common
denominator cancels exactly as in Q116. Each bad child address has
one preimage under the *common* bijection (phi(v),z). No factor J
belongs in the recursion for errors.

**Cost.** The binary rank construction in [project Section 2](
project.md) applies also to the augmented systems: expand every
coefficient of each candidate polynomial in a fixed binary basis,
so a prescribed coordinate is one **binary bit**. The first
feasible coordinate and first independent column basis are
deterministic. Dropping each basis column tests the corresponding
solution bit. The bivariate array, formal series and all rank
matrices have polynomial dimension for the stated fixed c.
O(log n) lifts at polylogarithmic depth each still give
2^o(n) literal expansion. At fixed (t,lambda) select the appropriate
response across slots by linear-price XOR *before* decoding.
The l descendants are inputs of the common decoder, not of its
J switched leaves. The response term before expansion is

    J 2^(alpha n/8)(L+1) <= O(1) N^(1/2-3 alpha/4).

Since 3n/4-D <= Dr <= (3/4+alpha/8)n, the terminal term is
<=poly_alpha(n) N^(1/4) and m>=n/5 eventually. With D constant
the printed bound N^(1/2-alpha/2) follows. Likewise
E sum_{i<D}(T_rounds l)^i <= N^(1-alpha/32) eventually. The
Q109 graph repair is after the sum, so its two query charges are
at most poly(n) times N^(1-alpha/2) and N^(1-alpha/32); both fit.
The **mask** costs O_c(n log n) bits in Q117, the full history
O_(alpha,c)(n^2) including affine charts.

**Comparison.** Preallocate every response before applying a
test of trial success. A fixed path only specifies one basis
member per ancestor. Completing a uniform ordered basis with
that vector fixed by successive choices outside the growing
span is exact; the numbers of continuations do not depend on
the vectors. At the final position s!=0, so its point fixes
Z and its form fixes the scalar permutation for that enumeration.
Recreate all sibling requests using those public choices and
fresh response tapes. No conditional response sampler is used.
Capped public sampling can be coupled before any such switches.
All preallocated counts are polynomial in N and the fallback
charge is negligible.

## 2. Two simplifications at the original parameters

**One public randomizer.** Fix one ordered basis of forms and
one enumeration of all nonzero forms. At a trial draw one common
uniform mu in K^*, replacing every form lambda in both lists
by y -> lambda(mu y). This is still a basis and each named
position is uniform nonzero by the free transitive action.
The children need only these marginals and a union bound, not a
uniform basis. Each challenged form along a preallocated path
now determines the entire local randomizer. This changes neither
the individual query law nor the line argument. Keep response
coins fresh.

**No minimum-weight search or final identity test.** Let H be
the full space of polynomials of weight <=W vanishing on the
list constraints. It is nonzero and independent of t_* with
the conditioning of Section 1. Write p for the true line
polynomial. At the reference pair (t_*,y_*) do the following:

1. Require that **every** Q in H vanish at this pair. Test by
   rank, adding the evaluation equations to the defining system.
2. Find any Q in H with Q_Y(t_*,y_*)=1 by an affine linear
   system. If either step fails, abstain.
3. Use the Q117 simple-root extension to order r. Evaluate the
   resulting polynomial at zero and return that bit if binary,
   otherwise abstain.

If some Q_0 in H does not vanish identically on p, fix one
such witness *before* exposing t_*. Step 1 can pass only at the
<=W zeros of Q_0(T,p(T)). If all of H vanishes on p, some member
has simple factor Y-p(T): divide out redundant copies from any
nonzero member, remaining in H. Its derivative has <=W zeros
on p, so step 2 succeeds elsewhere by scaling. Every successful
choice gives the true p by uniqueness. On a high-mean line all
of H vanishes on p by interpolation. This proves the original
probability bounds even though step 2 can depend on the reference.
For Q117's original fixed Q alone one can just bound false acceptance
by roots of Q(T,p(T)) when this is nonzero, omitting the same
final identity test.

## 3. Linear-bit complete histories

**Additional result.** Change the public random question, retaining
the source, bit, orientation, score, (117.2), complete random-query
comparison and length conclusion of Q117. Keep alpha,r,J,a,E,D,L.
For rho=(n+1)^(-c), or the rates of Section 4, let

    g=ceil(log2((n+2)/rho)),  h=ceil(r/g),
    l=ceil(log2(2^22 (n+1) 2^g rho^(-4))),  q=2^l,
    delta=rho/(128 l).

Split the slot into h symbols of lengths g_j<=g, positive and
summing to r. Embed each alphabet as a fixed set S_j of 2^g_j
distinct elements of K=GF(q), e.g. by zero padding. Denote the
embedded slot by i. Replace (117.1) by

    F_u(Z) = sum_i f(phi^(-1)(u,i))
                    product_j product_{b in S_j, b!=i_j}
                                (Z_j-b)/(i_j-b).

Here phi^(-1) uses the binary labels of i. This interpolates the
data at every slot. Draw Z uniform in K^h and a uniform nonzero
binary form as before. On any line the degree is bounded by

    R = sum_j (2^g_j-1) <= n 2^g.

Use R instead of r in the interpolation weight and lift only,
not in the chart dimensions. The monomial and probability bounds
in Section 1 hold since q>=2^22 R rho^(-4); the degenerate point
cost is q^(-h)=o(rho). Each Z -> i+s(Z-i) is still bijective.
Thus the new mask descriptor has (h+1)l=O(n) bits for g=o(n),
since l=O(g). Individual entries take poly(n) time at the
original inverse-polynomial rho, and 2^O(g) poly(n) in general.

The chart itself can also use O(n) bits. At live dimension m,
draw a uniform Toeplitz binary (m-r)-by-m matrix A conditioned
to have full row rank, and complete its rows deterministically
to an invertible linear phi. No bias is needed. Before conditioning
each nonzero difference z has Az uniform: in row order, the first
nonzero column of z introduces a fresh diagonal bit, with the
other terms having smaller diagonal indices. By transposition
the same holds for nonzero left vectors. The probability of rank
failure is therefore at most (2^(m-r)-1)/2^m < 1/J.

For H=2^(m-r), preconditioning collision probability is 1/H.
The expected squared row discrepancy of Q116 is <=sum_v p_v^2.
Condition this nonnegative quantity on full rank, then use
Cauchy-Schwarz, to obtain

    E sum_u |p'_u-1/H| <= sqrt(2^a/(J-1)) <= rho/8

eventually. All other uses of phi require only invertibility and
an ordinary query marginal. Capped rejection is sufficient. There
are D constant stages, giving O_alpha(n) extra bits for a whole
history, including the charts. This is a new sufficient question
law, not a comparison of the two laws.

## 4. Parallel coefficients and a smaller correlation target

The packed version also works with rho=2^(-s(n)), where here
s(n) denotes a nonnegative, computable integer **rate exponent**
o(sqrt(n)), distinct from the original source length bound.
Assume its computation takes bounded poly(N) time. For example
take floor(n^(1/3)). In particular g=o(sqrt(n)). Keep (117.2)
with this rho and the new l. The following explicit parallel
calculation avoids paying a sequence of O(g) lifting rounds each
of depth O(g^2).

Use the all-kernel test of Section 2. In the case where some
member fails to vanish identically on p, step 1 already limits
**any** nonabstention to <=W positions. For the other case,
after step 2 set

    A(X,U) = Q(t_*+X, y_*+U),
    A(0,U) = U h(U),    h(0)=1,    B=A-A(0,U),
    z(X) = p(t_*+X)-y_*.

Then A=(U-z(X)) S(X,U), with S(0,0)=1 and z(0)=0. In formal
Laurent series in U over K[X]/(X^(R+1)) the latter factor S is
a power-series unit and (U-z)^(-1) is the finite sum of
z^j U^(-1-j), 0<=j<=R, since z is nilpotent. Logarithmic
differentiation here is just the product rule and division:

    A_U/A = 1/(U-z) + S_U/S.

The coefficient of U^(-2) is exactly z(X); the second term has
no negative powers. Independently expand the same quotient as

    sum_{j=0}^R A_U (-B)^j U^(-j-1) h(U)^(-j-1)

since B is divisible by X. Consequently the following polynomial,
computed **without** p, equals z through all its coefficients:

    sum_{j=1}^R [U^(j-1)] A_U (-B)^j h(U)^(-j-1)  mod X^(R+1).

Compute h^(-1) by the geometric sum of (1-h)^i through i=R
modulo U^(R+1). Only nonnegative powers through R in each
variable are needed in the displayed coefficient calculation
after taking the derivative and extracting h. Evaluate the result
as an ordinary degree-<=R polynomial at -t_* and add y_* to
obtain p(0). Use a total default on inactive branches. There
is no division by a positive integer in characteristic two.

Every array is of dimension poly(n,q), including the binary
linear systems. A truncated bivariate convolution uses depth
O(log(nq)) by parallel field multiplication and balanced sums.
All powers, shifts and coefficient extractions above use only
constantly many layers of balanced products of poly(n,q)
factors, at depth O(log^2(nq))=O(g^2). The binary ranks have
the same bound by [project Section 2](project.md). Threshold
counts, branch selection, basis inversion and the majority
at a node also fit. Since D is fixed, the total expansion
through Boolean tests and all polynomial-in-(n,q) factors is
2^O_alpha(g^2)=2^o(n), still multiplying the two terms in
Q117 Section 5 rather than multiplying J at every level.
The error multiplier is 2^O_alpha(g)=2^o(n) and the preallocated
work is J times 2^O_alpha(g) response positions, each poly(N)
work. The same n^2 caps and the factors in the trial counts
absorb all failure unions. Thus the original final length and
comparison conclusion remain valid at these rates.

Even a single packed mask entry can be computed in poly(n)
operations after fixing the field basis. Take S_j to be the
zero-padded binary subspace. Its vanishing polynomial H_S(T)
can be evaluated by adjoining basis vectors e starting at
H_{0}(T)=T. The next one is

    H_{S+<e>}(T) = H_S(T) (H_S(T) + H_S(e)).

This follows by splitting the two cosets and inductively proves
binary additivity. The derivative is a nonzero constant multiplied
at each stage by H_S(e). Precompute all these values by the same
recursion on the basis vectors, in quadratic field work. The
Lagrange factor at Z_j!=i_j is
H_S(Z_j)/((Z_j-i_j) H'_S(i_j)), and at Z_j=i_j it is one.
The exposed common basis can be specified by its irreducible
polynomial of O(l) bits, chosen by Q115's poly(N) construction.

**Limit.** Neither variant produces a response for arbitrary short
sources. The shorter law and weaker quantitative target are
alternative sufficient tasks. The displayed depth accounting does
not cover a rate exponent linear in n.
