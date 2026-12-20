# Derivative masks and locally projected line votes

2026-12-20. Independent author argument, **keep, partial**. Target:
the whole programmed-square comparison and honest symbol accuracy
of [Q15](../resilient-shares.md), under [December B](../plan.md).
This is a bit release, not a sampler of uniform words.

* **Proved:** one mask law, independent of which row changes, can
  absorb *all* changes of the nonconstant line coefficients. There
  is a particularly small factored version. The remaining coefficient
  has an explicit common-coordinate formula (Section 2).
* **Proved:** a stratified issuer can absorb dense simultaneous changes
  at some columns and tolerate unrelated changes at others. Its length
  and honest accuracy hold for arbitrary common choices of the strata.
  The sufficient comparison condition involves only projected flag
  parities at potentially critical columns (Sections 3-4). The
  stronger implementation in Section 5 allows arbitrary common
  per-address choices and even odd sums of projected majorities
  without a table of strata at the reader.
* **Unresolved:** a common choice giving the required comparison on
  the unrestricted programmed draws. Neither a per-address accuracy
  estimate nor the coupling of nonconstant coefficients proves this.

## 1. Coordinates

Use the inputs and large-size conventions of [W1](weak.md), with
N=2^n, n/4 <= h <= n, a=floor(h/2), b=h-a, I=2^a, M=2^(b+o(n)),
M' <= M 2^(12P+O(log n)), m=floor(b/(512(d+1))), k=2^(8m),
Q=2^floor(m/2), B=Q^2, P=floor(m/2^20), r=O_d(k^d).
Within each square of B rows use distinct fixed slopes on F_Q^2.
Initially take D=64 and R=2D-1=127 slopes. All polynomial
calculations are over F2 with Boolean reduction of powers. Use X
for r formal dictionary bits, C for formal incident parity bits;
at j substitute H_j and the XORs of the actual G on the lines
through i. The public dictionary H includes the relative pad blocks.

For either supplied representation G_ij = u_i H_j + E_ij put

    b_iv = XOR of u_w for w != i on the v line through i,
    Y_v  = C_v + b_iv X,
    z_iv(j) = XOR of E_wj for the same other points.

Thus Y(j) = G_ij 1 + z_i(j). Let F=e_D be the elementary symmetric
polynomial on R bits. It is majority (the D's bit of the weight),
so F(y+c 1)=F(y)+c. In these coordinates W1 is simply F(Y).
In particular a change of u_i itself has no effect, even formally.
The [Q12](../square-switch.md) programmed coupling keeps A0,W,V,G
and H common, with E on the other side replaced by Z. Only the
current side's own tuple is used by the issuer. For t != i there
is at most one incident line v containing t. On that line the
change in Y is l=(u_t+u'_t)X; on all other lines it is zero.

For S a set of slopes let F_S be the iterated Boolean difference
in those bits, including F_empty=F. Thus F_S=e_(D-|S|) on the
remaining variables for |S|<=D, and zero above D. For nonempty S,
F_S is complement invariant by differencing the complement identity.
All statements about coefficients use the unique squarefree expansion
(by induction, split a function into its value at a bit zero plus
that bit times its difference).

## 2. A closed reindexing up to one coefficient block

For each row independently take f_empty=1. For 1<=|S|<=q<D use
independent uniform Boolean polynomials f_S(X) of degree <=|S|.
Form the single expanded coefficient vector of

    T_q = sum_{|S|<=q} f_S(X) F_S(Y).                            (D1)

Do not release the f's, b's, or separate summands. At an honest
column this agrees with G_ij whenever wt(z_i(j)) < D-q: each
nonempty derivative vanishes there. For any fixed q this gives
per-bit error at most

    binom(R,D-q) ((Q-1)d 2^(-4m))^(D-q).                          (D2)

Indeed conditional on A0 the other rows in distinct directions
are disjoint independent sets, each containing any flag with
probability at most (Q-1)d 2^(-4m). Do not condition on V, G or
the flags elsewhere. Even q=63 leaves O_d(2^(-3.5m)) error.

For a change on v reindex the second side's masks by

    f'_S = f_S + 1[v in S] l f_(S minus v)    (nonempty S).

This is a bijection: the added term has allowed degree, and its
source is unchanged. For v not in S, F_S(Y+l e_v) =
F_S(Y)+l F_(S union v)(Y); for v in S it is unchanged. Pairing
terms cancels everything in the difference except

    l sum_{|S|=q, v not in S} f_S F_(S union v)(Y).               (D3)

In particular, at q=63 the remaining polynomial involves **X only**.
The same law worked for every v. No choice of a distinguished
changed row was built into the release.

Here is the simultaneous normal form. Write x=b_i X for the vector
of linear terms. Draw the same family of masks g as above at q=63,
independently of b, and put

    L(C,X) = sum_{|S|<D} g_S(X) F_S(C).

Then (D1) has exactly the law of

    L(C,X) + L(x,X).                                              (D4)

In fact expanding around C gives, through order D-1,
g_U = sum_{S subset U} f_S prod_{v in U minus S} x_v, including
S=U. This triangular change is bijective even if some of the
derivatives are linearly dependent. Terms of order D are constant
in C. Substitution C=x in (D1) gives zero, fixing that constant
as L(x,X). Also L(0,X)=0. Thus the entire part containing any C
can be coupled identically for *every* switch at once.

**Factored alternative.** Choose independent uniform r-bit rows
m_v. In (D1) take f_S=prod_{v in S}(m_v X), through order 63.
Taylor expansion gives exactly

    F(Y+mX) + F(mX) = F(C+cX) + F((c+b_i)X),   c=m+b_i.          (D5)

The empty product and order-64 correction are essential. One may
issue just uniform c and the X-only coefficient vector of the last
term, even though (D5) no longer has the independent-mask law.
The bound (D2) at q=63 still holds. In common c coordinates the
one-line change of the last term is precisely

    l e_63( ((c_w+b_iw)X)_{w != v} ).                            (D6)

This uses only R random linear forms, not uniform polynomials of
degree 63. Coupling c is exact, but (D6) has mask factors, **not**
63 sparse flags. No full comparison for (D4) or (D5) is claimed.
For example the formal boundary q=0 in (D3) gives exactly the
original single tie, whereas adding an unrestricted independent
constant-in-C mask at order 64 would not give (D2).

## 3. Project before taking derivatives

Here is a different issuer with a full comparison on a restricted
event. Use R0=381 fixed raw slopes (or any fixed R0>=127), Q>=R0.
For each square g and column j choose a binary 127 by R0 matrix A
from the following constant family:

1. each row has odd weight;
2. different rows have disjoint supports.

Unused slopes are allowed. A may be an arbitrary bounded common
function of public parameters, independent coins, H and that square's
actual G. It need not be independent of flags. It is one lookup per
square-column, **not** per row-column. Even a lookup returning a
function from the R0 incident parity bits to this family is allowed:
the function has constant size. In this variant write A_ij for
its value on i's actual parities. The same rule is used on both
sides, including when G is supplied to the alternate issuer.

Keep the raw line tables. With W a formal selector for the finite
matrix family, expand the single function

    T_i(C,X,W) = F(W (C+b_i X)).                                 (D7)

Use a separate block per possible matrix, multiplied at evaluation
by its selector indicator. The public feature columns Phi_i(j) are
the active block of squarefree C,X monomials of total degree <=64,
zeros elsewhere. Expand (D7) in **all** blocks, giving w_i. Publish

    w_i + uniform z in {z : z Phi_i(j)=0 for every j},             (D8)

fresh per row. Only the homogeneous kernel of a common matrix is
needed. Neither the unmasked blocks nor the internal expansion is
released. There is no erasure, check-address sampling, or conditional
branch on accuracy. Read by evaluation. An equivalent mask interpretation
on a single block is to add to b_i arbitrary coefficient arrays whose
columns lie in ker W: all such shifts disappear identically from
(D7). The final homogeneous mask lets the allowable shifts vary
with j, without requiring a single coefficient change in all those
kernels, and also hides discrepancies between equal readings.

**Honest accuracy, proved.** At j the result is

    G_ij + F(A_ij z_i(j)).

Since A_ij 1=1 and wt(A_ij z)<=wt(z), an error requires at least
64 distinct raw directions with flags. The very same unconditional
disjoint-set argument gives at most

    p_* = binom(R0,64) ((Q-1)d 2^(-4m))^64 = O_d(2^(-224m)).

This holds even with the adaptive common choice just described.
One honest symbol uses at most 2^(12P+O(log n)) inner bits in a
row, hence its error is o(1) uniformly. No assertion about a union
over all M' positions is needed for accuracy.

## 4. Whole switch, with local strata

On the joint programmed draw write z,z' for the two other-point
flag vectors at i,j and s=z+z'. In particular s_v is the sum of
the supplied coefficient changes evaluated on H_j on that line,
excluding i. This notation is for the proof, not an issuer input.
At each address it suffices to have **either**

    A_ij s=0,                                                     (D9a)
    or both wt(A_ij z), wt(A_ij z') < 64.                         (D9b)

One can also accept both weights >=64. In other words exact equality
is needed only of the two threshold bits, not agreement on which
case applies or a common list of difficult positions. Equivalently
the full derivative difference is

    sum_{1<=|S|<=64} (prod_{v in S} (A_ij s)_v) F_S(A_ij z).

This is zero under (D9a) at every order, including the terminal
one. Under (D9b) its total is zero without a restriction on the
individual shifts. If one raw direction changes, it is either
discarded or reaches exactly one projected direction, giving the
usual tie on the other 126. No row-by-row telescope is required.

**Comparison, proved.** Let Bad be existence of any i,j in the
selected square with unequal projected threshold bits. Off Bad,
w_i+w'_i belongs to the public kernel in (D8) for every row.
Translate the corresponding uniform masks by those differences.
This is a joint bijection conditional on both draws, the common
layout and all public context. The line and selector tables coincide.
Other squares can use identical coins. Thus the whole middle
discrepancy, including A0,W_pads,V,G and all subsequent public
compilation, is at most Pr[Bad]. This argument covers zero-dimensional
kernels and unused blocks. No announcement of Bad is made.

**Concrete restricted issuer.** Use public classes, each specifying
a partition of the 381 directions into 127 triples. At an address
where the two flag patterns may be dense it suffices that the parity
of the changes is even within every selected triple. Elsewhere only
the two projected loads matter. The class may depend on the target
via its incident parity bits. A way to specify many partitions cheaply
is to number the slopes by three lists of length 127 and use the
triples (v,v+p,v+q), one index in each list modulo 127, with p,q
arbitrary common functions of g,j. For example, at one address
z=0 and z' equal to one on the first two lists only give equal
projected readings, even though W1 on the first list alone changes.

**Whole-square check.** Here is an explicit deterministic binary
instance, not a distributional assertion about Q15. Take 382 raw
slopes, a vertical line outside those directions, and a point o off
it. Let f be the indicator of the 127 distinct intersections of
that vertical line with the first 127 lines through o. At one column
take G=f, flags 0 and f respectively, using a dictionary bit equal
to one at that column and zero elsewhere with coefficients f and
zero respectively. Take all other bits zero. At o, ordinary W1
on the first 127 directions changes from zero to one.

Use the following fixed rule of the incident C alone. When there
are at most 127 ones, pair the one directions in order, discarding
one if necessary, give each pair a distinct zero as third member,
then fill up to 127 triples with disjoint triples of zeroes. This
fits: with w ones one needs 381-2 floor(w/2) zeroes and has
382-w. Otherwise use any fixed 127 disjoint triples. At every
point off the vertical line, C has weight <=127 since the raw
lines meet it at distinct points, and s=C there. The rule gives
A s=0. On the vertical line s=0 since all the other points on
each selected line have zero flags. Thus (D9a) holds *everywhere*
despite the original changed majority. In contrast s=1 on all
raw slopes gives A s=1 by oddness, so this check does not justify
arbitrary changes. No such restriction is imposed by Q15.

## 5. Arbitrary joint strata without selector lookups

**Stronger projected issuer.** Take any fixed finite nonempty
family of matrices as in Section 3, say t of them. Use the same
raw slopes. Let w_i now be the tuple of all t coefficient blocks
of (D7), and let phi_i(j) be the C,X monomial column with no
selector. Write eval_j(w_i) for the t-vector obtained by applying
this same column to every block of row i. At each i,j choose
**any odd row** lambda_ij of length t by a bounded common rule
given H, the square's G, public parameters and common coins. There
is no requirement that this rule be cheap in the reader or constant
across i. In particular it may pick a single projection per address.

Use the common homogeneous space

    U_i = {z : lambda_ij eval_j(z)=0 for all j}.

Publish n^2 independent copies w_i+z with z uniform in U_i, with
the raw line tables. No selectors, space bases or check outputs
are printed. At each address evaluate all t blocks of each copy.
For each block take the AND of its n^2 results, then OR the t
answers **if only unit selectors were used**. For general odd
selectors use all 2^(t-1) odd rows instead: take the indicated
XOR of the t results in each copy, AND over copies, OR over rows.

Put f(z)=(F(A z))_A for raw flag vector z, in the same fixed
order. The complete comparison bound is now the probability of

    exists i,j in the selected square:
       lambda_ij ( f(z_i(j)) + f(z'_i(j)) ) != 0.                 (D10)

Indeed eval_j(w_i)=G_ij 1+f(z_i(j)). Off (D10) the tuple difference
is in U_i, giving the same joint translation proof as (D8) for
**all copies**. There is no loss proportional to their number.
With unit selectors this is exactly Section 4's comparison for
arbitrary address-dependent choices. With odd selectors even a
pair of changed projected threshold bits can cancel.

For accuracy, on wt(z_i(j))<64 **all** t unmasked results equal
G_ij. The selected odd row is unaffected by every mask. For any
other tested row its mask parity either vanishes identically on
U_i or is fair by translation by an element of parity one. In
the latter case the n^2 copies are independent conditional on
all data and choices before drawing the masks. Thus if G_ij=1
the selected test accepts; if G_ij=0 the probability of any false
acceptance on this low-load event is at most 2^(t-1-n^2). Adding
p_* gives uniform o(1) symbol error as before. There is no claim
that the reader identifies the selected row. The rank or dimension
of U_i does not enter the guarantee. The issuer uses only its
own expansion and homogeneous linear constraints on public features.

**Degree-one specialization.** The same idea has a low-degree
version that sheds the projection family entirely.

Choose per i
a public binary subspace U_i of R0 by r matrices by a bounded
common rule as in Section 3. Let L_ij={m H_j : m in U_i}. Require
1 not in L_ij at every address. Issue n^2 independent copies
of b_i+m, uniform m in U_i, together with the common raw lines.
No U_i or evaluation-image table need be printed. The full law is
identical whenever b_i+b'_i belongs to U_i for every i, by direct
translation. In particular one may specify U_i by homogeneous
constraints m H_j in K_ij for arbitrary public subspaces K_ij
avoiding 1, using all columns and no knowledge of the changes.
Membership then just asks s in K_ij simultaneously. This does
not require a low-cost lookup of K_ij.

At i,j evaluate each copy as C+(b_i+m)H_j. For every odd binary
row lambda of length R0 take the AND of its parities on all
copies, then OR over lambda. Indeed there exists an odd row
annihilating L_ij: extend a basis by 1 and give this extra vector
value one. Each annihilating row gives the true bit if z=0;
every nonannihilating row gives n^2 independent fair bits by
translation on U_i, conditional on the supplied data and subspace.
No independence between different lambda is used. Honest error
is at most R0(Q-1)d 2^(-4m)+2^(R0-1-n^2), still o(1) after the
symbol-width charge. This variant needs neither a prescribed
unmasked direction nor a majority of such directions.

## 6. Price and first open step

All derivative versions have degree <=64 in X,C before any
selector. In (D5) one can expand the printed data before compilation.
For (D7)-(D8) the selector family is constant for fixed R0, and a
selector table has IM'/B addresses. For each block group by the
subset of C before multiplying the H-monomial sum by the line
lookups, as in [(6)](report.md). Multiply each block result by
its selector once. Any incident-bit decoding of the selector costs
only constantly many extra line lookups. Section 5 uses a fixed
number of blocks of the same or lower degree, no selectors, and
a constant number of odd tests with O(log n) depth for their
repeated ANDs. Thus all prices fit

    poly_d(n) [(I+M') O_d(k^(64d)) + IM'/Q + IM'/B].

The implicit constants for enumerating all subsets or matrices are
large but independent of n. The [binary report](report.md) parity
and commutator constructions give entire five-state products, identity
or the prescribed 5-cycle, rightmost acting first, even on inaccurate
tapes. With b-512dm>=512m and the Q15 1024P+o(n) charge the log
length fits h-m/3+o(n), hence its stated saving and padding. All
compiler operations, including elimination, are bounded poly(N)
for fixed parameters and bounded common rules. Use the Q15 canonical
small branch before enough slopes and the other cutoffs are available.

**First open step.** Construct a bounded common rule for the odd
rows in Section 5 for which Pr[(D10)]=o(1) uniformly on the actual
programmed inputs. This allows unconstrained shifts on every safe
pair of raw loads. The fixed-column p_* estimate does not certify it:
M' may be exponentially larger than 1/p_*. This is an algorithmic
obligation, not a proposed premise. No external assumption is used
in these internal lemmas; invoking the remaining Q14-15 reductions
would still be conditional on this step and their own dependencies.
