# Tape-compatible prices: a missed word exposes a two-position extension

Role 2 on 146675c with direct drafts.
[Q199](../selector-chains.md), [Q200](../advice-factors.md),
[whole contest](../whole-history.md), [state coupling](state-couplings.md).

**A different bounded-state procedure for the same positive
whole-word contest.** It either prints a real word or finds
a specific unpriced joint state at a physical cut. The
extension of a tested bag costs at most two gate positions,
not a new copy of the full hidden history. Repeated extension
is a remaining issue. No premise or supplied advice.

## 1. Common state of the tape and one physical entry

Use Q199's ordinary pairing, f=[P]_w, b=[id]_w,
c=( [P]-d )/2; w_x denotes the positive row probability.
N=2^n, h>=2 the fixed polynomial source bound, G the
positive distinct-wire NCT symbols and no-op, g=|G|.
Tapes a in G^h act chronologically; printed products are
rightmost first. The unknown reversed padded source is a
tape whose total column action takes f to b. Let L_i
at tape a send entry (x,z) to (x,a_i(z)), and act on
distributions by that permutation at the same a.

The hidden trajectory is never named. At cuts 1,...,h-1
use **separate** probability laws D_i(a,l) on tape and one
physical entry l. At cut h use one law pi(a) and set

    D_h(a,l)=pi(a) b(l).

The last product is crucial: a tape distribution depending
on x at the terminal would not justify extracting a single
word. Put

    J = <c, L_1^T D_1>,     R_i = D_i - L_(i+1)^T D_(i+1).

The notation for J sums over the tape as well as over l.
The pricing identity is

    J - sum_(i<h) <v_i,R_i>
      = sum_(i<h) E_(D_i)[(L_i v_(i-1)-v_i)(a,l)]
             + E_pi sum_l b(l) (L_h v_(h-1))(a,l),              (T1)

where v_0=c. At a genuine single tape with its actual graph
occupancies this quantity is 1/2 for **every** list of
prices. Thus one may take local prices of either sign and
scale them polynomially. This is a new online game on
the actual tape alphabet; it does not assume the previous
box-game prices have this larger range.

For any current laws, pulling back one layer at a time
and using ||c||_infty=1/2 gives

    E_pi score_D(inverse tape) >= 2J - sum_(i<h) ||R_i||_1.      (T2)

In fact (T2) holds before summing over the tape, with
the score of an individual tape multiplied by its pi
mass. We will use a factored lower bound to extract
without computing the left side.

## 2. A reference algorithm with controlled scope

Use a supplied public tree of m>=1 bags of the h positions,
covering every position and with the connectedness property
in Q200 Section 2. Take m polynomial in n and each bag
of size <=k=floor(C n/ceil(log2(n+2))) for fixed C>0.
A fixed interval partition works. Start each D_i
uniform over the tape and the N^2 entries; pi is uniform
over the tape. For every i<h measure

    r_i = max_B || (R_i)_(B,l) ||_1,

the maximum l1 norm of the **joint signed marginal** on
the letters of bag B and l. At a maximizing bag C_i choose

    v_i(a,l) = A sign((R_i)_(C_i,l)(a_(C_i),l)),    A=64m,

using zero at equality. Thus the payoff in (T1) is exactly
J-A sum r_i. Compute the lower certificate in Section 3
as well.

At each stage use the following exits in order:

1. If the certificate permits, print a literal word
   (the work details are below).
2. If J-A sum r_i >=3/8, produce the certificate in
   Section 3 and stop on this tree.
3. Otherwise update the distributions as follows.

Let C0=2A+1 and eta=1/(64 h C0). Update each D_i with
two multiplicative factors

    (1+eta L_i v_(i-1)/C0) (1-eta v_i/C0)

followed by normalization. Update pi with the single
factor

    1+eta sum_l b(l) (L_h v_(h-1))(a,l)/C0

and normalize. All are positive. Separate factors
**avoid joining both neighboring read sets in a single
table**. There is a small second-order charge.

Indeed each scalar increment before eta has magnitude
<=1. For the two-factor row with current probability
law Q and any comparator Q*, the decrease of relative
entropy in nats is at least

    eta (E_(Q*)-E_Q)(u+v) - 3 eta^2

for increments u,v. Expand the two logarithms using
ln(1+x)>=x-x^2; bound the log normalizer by
eta E_Q(u+v)+eta^2. The single-factor version also
meets that bound. Compare to the genuine tape and
its pushforward graphs, including the point mass for
pi. The initial sum of divergences is <=

    U=h (h ceil(log2 g)+2n).

By (T1) each non-exiting round decreases the sum by
at least eta/(8C0)-3h eta^2 >= eta/(16C0). Thus
floor(16 C0 U/eta)+1 stages suffice. The algorithm
does not attempt to guess that tape and does not
choose a different comparator at each round.

## 3. What is witnessed, including an actual magnitude

Fix cut i<h. Both D_i and L_(i+1)^T D_(i+1) factor
on the same tree with each bag enlarged to

    (B union {i,i+1}, l).                                      (T3)

Indeed unshifted D_i uses earlier prices at cut i on
one bag, and incoming prices at i-1 on one bag plus
letter i. Pulling D_(i+1) back substitutes the symbol
i+1 into its entry, adding at most that position.
At i=h-1 the pi factor itself requires only a bag
and the last letter, and b after substitution uses
only that letter and l. The normalizers are constants.
This is the reason for using separate factors and
one **common** tree for the recorded price reads.

For two normalized laws Q,R factoring as nonnegative
products on a common tree, one has

    ||Q-R||_1 <= 2 sum_B ||Q_B-R_B||_1.                          (T4)

Root the tree. Conditional on the parent separator,
each child subtree can be drawn from its own conditional
law independently of the rest, by factoring and
summing subtree products. Hence sample bags top down,
introducing just the new variables of each bag. Replace
conditionals from leaves to root, so a changed row uses
the separator marginal under Q. Its averaged l1 change
is <=||Q_B-R_B||_1 + ||Q_sep-R_sep||_1 by adding and
subtracting the same conditional with the other separator
weight. This holds also on zero-mass separators by
arbitrary completion. The root costs one bag distance.
The triangle inequality proves (T4); there is no
amplification by an inverse small marginal or by the
height of the tree.

**Pointwise, factorized version.** Write both laws as
products of their normalized tree conditionals, counting
the root marginal as one conditional. Take S_i to be the
product of the minimum of the two conditional probabilities
at each node. Then S_i is a subprobability, lies pointwise
below both laws, and

    B_i = Q+R-2 S_i >= |R_i|,   sum B_i <= 2 sum_B ||Q_B-R_B||_1.

For the second inequality, start with the product for Q
and replace its factors by the minima in top-down order.
The mass lost at a replacement is at most the Q-separator
average of half the conditional l1 difference: ancestors
have only decreased, and the remaining descendants still
sum to one. The argument for (T4) therefore bounds
2(1-sum S_i). This is in general an upper bound on the
l1 discrepancy, not an equality. S_i is still a product
on the enlarged bags (T3). The conditional tables needed
to form it are obtained from bag and separator marginals
using any normalized completion on null separators.

Define the signed tape function

    Z(a) = 2 sum_l (L_1 c)(a,l) D_1(a,l)
                    - sum_(i<h,l) B_i(a,l).

By pointwise (T2), Z(a)<=pi(a) score_D(inverse tape).
Thus if sum_a Z(a)>=1/64, select letters successively
keeping the ratio of restricted Z mass to restricted
pi mass at least as high as before. This is possible
by averaging (pi has full support). At the final tape
print its inverse in the required product convention.
All sums are sums of polynomially many tree contractions,
not the score contraction along a chronological point
trajectory.

On exit 2 we have J>=3/8 and sum r_i<=1/(8A).
By the failed certificate test,

    sum_(i<h) sum B_i > 47/64.

Let d_i be the largest l1 norm of the residual marginals in
(T3), including l. By the factorized bound, sum d_i>47/(128m).
Consequently

    sum_(i<h) (d_i-r_i) > 187/(512m).

In particular some **computable** cut and bag gain
>1/(4hm) in l1 upon adding at most the two displayed
letters. They cannot both already lie in that bag. In particular,
if a single bag containing the whole word fits, exit 2
is impossible; a singleton-bag tree for a long word
has no such guarantee.
The arithmetic uses the sum of residuals at the **same
current round**, not an average of factored laws from
different rounds (which might not factor). The witness
is independent of the unknown maximizing selector
indices in Q197.

## 4. Polynomial work and scope of use

For one fixed entry, sum a stored product over a tree
as in Q200, with any additionally fixed assignment
imposed by individual unary tests. To get every listed
and enlarged marginal repeat over the polynomial
number of assignments. There are g^(k+2) word
assignments per enlarged bag. An extra entry variable
has N^2 values. The physical permutations of the
entry are determined by the indicated one or two
letters, so no extra tape lookup is assumed. The
only non-dyadic coefficients needed beyond fixed
eta,C0 include the original rival law. The learned
prices use **just signs** with fixed magnitude. For
each distribution store unnormalized products and
recompute normalization. Clearing the finitely many
denominators per factor and summing over at most
g^h N^2 terms gives polynomial bit lengths.

The ratio extraction only adds unary restrictions on
tape letters. Even the term L_1 c requires just the
entry and the first letter. The products S_i use
conditional ratios of polynomial-bit marginals; their
denominators can be cleared once per table. They are
never fed into the next density update. A small tree
alone need not support a joint chronological point
chain, but no such chain is used in this extraction.

One may allow a moving tree with a common certificate
for all earlier price reads and the current ones.
For example after exit 2 on a tree one can instead
insert the exposed enlarged bag if the tree certificate
and size caps still fit, and choose maximizing
prices on the enlarged tree in that same round.
Use a fixed upper bound m on bag count, also in A
and the stage cap. Each insertion in the round
strictly increases a retained maximum by >1/(4hm)
if all old bags are retained (or every old bag is
contained in a new one). Therefore only polynomially
many such retries can occur before a normal update,
a score exit or a blocked enlargement. Equations
(T3)-(T4) apply to the current certificate since
each historical factor still fits after adding the
indicated index. The bit bound and genuine-path
regret proof are unchanged.

**Limit.** Persistently adding the two neighbors can
overrun a fixed width or bag count. This result narrows
the missing consistency to specific joint reads,
not to an arbitrary test
on the tape. It does not show these reads can all
be retained. A score exit contributes a real positive
word to Q198, with its exact identical-word conclusion
only if all required contests succeed. No security
premise is used.
