# Full banks, signal powers and a table-trained nonlinear read

Role 2 on 146675c with direct drafts.
[Checkpoint](full-bank-checkpoint.md), [private bank](private-bank.md),
[Q179](../private-spans.md), [Q167](../direct-cross.md),
[contract](../plan.md). **Partial.** I give a full integer bank
calculation and then a different construction of the decoded signals.
The latter has a deterministic polynomial-time alternative: an exact
nonlinear read at the saved price, or explicit cell weights with
a quantitative upper bound for **all** the factor choices of the
specified model. I have not proved the desired outcome for all
unrestricted scalar inputs. The alternative concerns only finite
real fitting problems on a supplied truth table. There is no new
cryptographic premise or testing.

Target B means every fixed polynomial source bound on n wires, positive
NOT/CNOT/Toffoli words (distinct wires, unordered controls, rightmost
first), bounded poly(N=2^n) time, same permutation everywhere on every
tape, same n wires, common length Theta(N^(1-eps)), constant eps>0.
Compare all public data and the entire words given both equivalent
descriptions even at unequal lengths with negligible-in-N gap at
nonuniform poly(N) size and poly(N) fresh calls.

## 1. Integer rather than parity factors

Use the scalar dimensions n/4<=h<=n-3, t=floor(h/7),
T=2^t, M=2^(h-t) of private-bank. Keep its GSW parameters
d=n^c for c>=3, l0=2 ceil(n^4/2), Z=2^l0, ell largest odd
<=floor(l0/6), q=2^ell, m0=(d+1)ell, and
L=2^(n ceil(log2(log2(n+4)))), B=L^2, J=L^4.
Use a *common* signal power Delta=2^p, p<ell, in the first
gadget block. Take both tracks' digit columns Y_i for power p,
so b0=2m0. With active coefficient k_i and actual bit f_i,

    Y_i k_i = Delta f_i + g_i mod q,     ||g_i||<=L^3/2.

Here and below max norms are entrywise unless indicated. The
Q167 recursion applies to every power. For a switch at i write
v for the centered coefficient difference, Y_i v=E+q c0,
||E||<=L^3, since f_i is the same at every address.

Let C=P Q over the integers, with Q of shape r by T, P of shape
u by r; for simplicity r,u<=N and entries of P,Q at most N^2
in absolute value. They are common through this switch. With
Y=[Y_1|...|Y_T], k the stack of k_i, form private tables

    b_l = [Y a_l - e_l]_q,

where a_l are independent uniform residue columns of length T b0
and e_l independent J-box M-columns. In the reading matrix append
the binary digits of each b_l to Y. Use the following base
coefficient for output j (before expanding the b_l):

    on block i of Y:   C_ji k_i + sum_l P_jl a_{l,i},
    on b_l:            -P_jl.                                  (1)

Here a_{l,i} denotes block i. Multiply the last coefficients
by the corresponding bit weights. The exact read has lift
around Delta sum_i C_ji f_i given by

    sum_l P_jl ( e_l + sum_i Q_li g_i ).                        (2)

The *unweighted* bank inside parentheses is itself available as
a private generator after multiplying by q/Delta, using
(q/Delta) times the witness with Y blocks a_{l,i}+Q_li k_i and
-1 on b_l. Its signal vanishes. For polynomial-size output
ranges take q/Delta<=N^10, so these still have norm <=N^20 L^5.
Give all these private generators to Q179 for every j; keep
just its resulting coefficient columns. During a switch use

    a_{l,i}'=a_{l,i}-Q_li v mod q,       e_l'=e_l-Q_li E.

The public tables b_l stay put, the private generators stay
identical over the integers, and **every** (2) stays identical.
The box cost <=r M N^2/L is negligible. In fact (1) itself
is unchanged mod q under the translation, block by block.
In this exact-factor case the pivot is optional. No modulo-two
inverse of P or Q is involved.

With Q179 take X=2^floor(ell/2), zeta=2^(-n^2),
H=Ebound=N^20 L^5. The tape error is at most
Ebound+2 M(X/2+M H+Ebound)<Delta/4 eventually; the exact
residue of each sum mod q/Delta follows by nearest rounding.
The total scalar charge including cold track installation
and erasure is at most

    T [ 2 Ebox(u0 m0,B) + r M N^2/L
                     + u(4 M^2 H/X+2 zeta) ],                   (3)

with u0 the common tree description length and Ebox precisely
private-bank Section 3, at the enlarged sizes. Initially unused
track data enter only through the public columns, and neither
bank nor coefficient needs the missing opening at those two
ordinary steps. These formulas allow arbitrary bounded integer
mixing, not just routing individual f_i. With multiple powers
one can also group separately by power and charge the tables
and changes separately.

There is a useful simplification when the f_i themselves are
common and the decoder and factors are available from common
data: compute [Q f] mod q/Delta from the actual truth table at
generation and issue those r address tables instead. P and the
nonlinear decoder recover the desired signals directly. This
avoids every cryptographic term in (3). It is **not** an
instruction to disclose the intermediate values of an unknown
source formula. Common data here means obtainable in bounded
poly(N) work from the same scalar table, not a witness chosen
by the source. It is also not a price bound for arbitrary
r or arbitrary decoders. In particular a code separating all
<=M observed column patterns need not come with a cheap lookup
of their T output bits.

## 2. A nonlinear family allowing entirely different slices

I pursued a constructive way to choose the common auxiliary
signals rather than a fixed parity decoder. It allows a change
of address per lookup. For each h-bit input x (equivalently row
and address) write F(x)=+1 on true and -1 on false. Let
A be a deterministic family of K>=1 triples

    (phi_l(x), a_l(x), b_l(x)),     l=1,...,K,

where phi_l is a sign, and both a_l and b_l take at most M
values (pad to M). These names are local to Sections 2-6,
not the coins in Section 1. Require K=poly(N), bounded
poly(N) construction from the truth table alone, and charge
each actually used phi or selected-table lookup by at most
M 2^o(n) five-state instructions. A sufficient condition is
that the bit functions of the two indices and the sign have
2^o(n)-length bit programs, by disjoint equality tests over
all M addresses. The main elementary predictors are

    phi_l(x) A[a_l(x)] B[b_l(x)],                               (4)

for completely arbitrary sign tables A,B of length M each.
No enumeration of the sign tables is used.

Examples of permissible indices include any two overlapping
projections deleting t input bits each. One can include *all*
such projection pairs and flip any subset of input bits,
with K<=2^O(h). More generally compose with an invertible
linear change of input bits from any poly(N)-sized explicit
list (matrix-vector multiplication costs poly(n) here).
One can include the original row/address split and the masks
(-1)^(row^tr D address) for every binary Toeplitz D: there
are only 2^(h-1) of these matrices, and a single mask is
computed by parallel Boolean arithmetic in depth O(log n).
Thus the read can use the address as a variable, not just
as the name of a codeword. On a projection, each table is a
new *branch signal* broadcast to every input in the slice.
In an aligned split these are one-address-bank signals
and row constants. With different splits charge the different
calls literally. No basis completion of the original T row
vectors is needed.

Set

    mu=2^(-floor(t/128)),    gamma=mu/(8 n^2).

I get the following finite alternative, for sufficiently large
n, by a deterministic bounded poly(N) algorithm:

* An odd list of at most 2 ceil(4(h+1)/gamma^2)+1 predictors
  (4) whose majority equals F **everywhere**.
* A rational distribution w on the 2^h input cells such that
  for every l,A,B the absolute correlation
  |sum_x w(x) F(x) phi_l(x) A[a_l(x)] B[b_l(x)]| is at most
  2 mu.

This is not a dichotomy of mutually exclusive properties; the
algorithm certifies one of the two. A sufficient condition to
force the first is that for every w some predictor has
correlation >2 mu in absolute value. This condition is about
ordinary finite truth-table structure. It is not adopted as
a premise for the unrestricted compiler.

## 3. Exact rational fitting or the weight certificate

Use the real inner product on vectors and symmetric matrices
with the full Frobenius sum (both off-diagonal positions).
Put d'=2M, D=d'+K+3. Use variables p_l and symmetric d' by d'
matrices G_l. The target inequalities are

    sum_l p_l <=1,     p_l>=0,     (G_l)_ii<=p_l,    G_l psd,
    F(x) sum_l phi_l(x) (G_l)_{a_l(x),M+b_l(x)} >= mu
                                                 for every x.    (5)

The two index sets are disjoint, numbered from 1. In particular
a single pair of sign tables at weight 1 gives a permissible
structural point with p_l=1 on that template and the outer
product of the concatenated signs there; all other blocks zero.
Its norm is <=D. Each last-line inequality has normal N_x
given by the half entries in the two symmetric positions in
each block with sign F(x)phi_l(x). Norms are <=D.

Start the variable vector X at zero. Orient inequalities as
<N,X> >= c. On a violation add N/sqrt(S) to X. Check deterministic
ties. For semidefiniteness use the following specific rule:
if G_l+epsilon I is not positive semidefinite,
epsilon=1/(4K), produce a rational v of max norm one with
v^tr G_l v < -epsilon. This is elementary elimination. If a
diagonal of the shifted matrix is negative take its unit.
For zero diagonal with nonzero off-diagonal a in column j,
use e_i - a e_j/(1+|G_jj+epsilon|) before scaling. Otherwise
delete zero rows and complete a square at a positive diagonal,
lifting a negative direction of the Schur complement by
setting the completed square to zero. If all rows disappear
there is no negative direction. Normalize after lifting. The
entries in elimination are ratios of minors, and the lift
solves the eliminated nonsingular principal system, so their
bit lengths are polynomial.

For the update replace v by a dyadic vector in [-1,1] close
enough that its quadratic form on G_l is still negative.
Use a grid step <=epsilon/[8(d')^2 (1+S)], where

    S=the least power of four >=(64 K D^2/mu)^2

is the iteration cap. Every entry at any step is <=S in
absolute value because each update has entry bound one.
The change of form is at most 2(d')^2 S times the grid step.
Use the outer product of this rounded vector as the normal,
with c=0. One can retain a grid norm at least 1 by keeping
a max coordinate equal to +1 or -1. Thus the normals remain
valid on the **exact** structural set, all have norm <=D,
and variables have bounded dyadic lengths independent of
elimination history. The sum constraint uses c=-1; all
other structural c are zero.

If there are S updates and m of them are cell updates, compare
against any fixed Z0 of norm <=D. Summing the changes in
||X-Z0||^2 and using the strict violation at each update gives

    sum_{updates} (<N,Z0>-c) <= D^2 sqrt(S) =: A0.              (6)

Indeed the initial squared distance is <=D^2 and the sum of
squared steps is <=D^2. The signed constant -1 in the sum
constraint is included in (6). At the special structural point

    p_l=1/(2K),      G_l=I/(4K)     for all l

each structural slack is >=1/(4K) (including the outer-product
updates of trace at least one), and each cell slack is -mu.
This point has norm <=D. Hence

    (S-m)/(4K) <= mu m + A0,     A0 <= mu S/(64K),

which implies m>=S/(8K). Now use in (6) any single-template
sign-table point. All structural slacks are nonnegative, so
the empirical distribution on the m cell updates has correlation
at most mu+A0/m<=2 mu. Negating the first sign table covers
the opposite sign. This proves the claimed weight certificate
without enumerating these points. The very same bound holds
against a single template with arbitrary inner products of
unit-ball vectors in place of its two signs: the corresponding
Gram matrix has entries bounded by one and the same norm bound.

Otherwise take the first stopping point. Each G_l+epsilon I
is positive semidefinite; put w_l=p_l+epsilon. After normalizing
by the w_l sum (at most 5/4) we have a distribution on templates,
and in each template a unit-ball vector for each table index,
obtained from the Gram matrix (G_l+epsilon I)/w_l. The expected
signed inner product times phi_l at every cell has margin at
least mu/2, since the added diagonal does not enter any score.

## 4. A bounded deterministic rounding

Here are details to avoid an exactness or sampling caveat. Use
rational square completion with symmetric permutations on each
positive semidefinite Gram matrix to get a rational lower
triangular factor times a diagonal times the transpose (skip
zero pivots after checking their rows). Multiply each factor
column by the positive square root of the corresponding diagonal.
Round to a common dyadic grid of step at most mu/(1024 d'),
choosing an approximation with entry error at most two steps.
This uses rational comparisons of squares, since each entry
is rational times a square root and has magnitude <=1.
Choose the coarsest grid satisfying the bound. The coordinate
denominator is polynomial in N. Every row vector now has
norm <=2, and the change in each inner product is <=mu/32
by the norm inequality. Write U,V for the two resulting
vectors at a fixed pair of indices.

In one ideal rounding draw the template by the normalized
weights; take d' independent fair signs R. At each index
of either table generate a sign independently given R with
mean clip(<U,R>/n,-1,1) for its own vector. Before clipping,
the conditional-mean product has expectation <U,V>/n^2.
For ||U||<=2,

    Pr(|<U,R>|>n) <= 2 exp(-n^2/8),

by multiplying cosh(t U_i)<=exp(t^2 U_i^2/2) and taking
t=n/4. The absolute product before clipping is at most
4 d'/n^2. Thus clipping changes the expectation by at most
4(1+4 d'/n^2) exp(-n^2/8), negligible relative to mu/n^2.
For sufficiently large n this gives signed correlation at
least gamma at **each** cell in expectation.

Given any current rational nonnegative weights on the cells,
one can deterministically attain their weighted average bound.
First choose the best template by exact expected score, then
fix the signs R one at a time by conditional expectations.
For each cell the two as-yet-unfixed dot products have a
two-dimensional sum distribution on the above dyadic grid.
Each sum has absolute value <=2 d', and each step of the
distribution adds or subtracts one prescribed pair with equal
probability. A dynamic program using integer counts computes
the joint law in poly(N) work, including any fixed offsets.
Integrate the clipped product on that grid. The counts have
at most d'+1 bits. Once R is fixed, fix the two sign tables
by the same conditional rule, replacing an unfixed entry by
its current mean. The two tables are separate even at equal
numeric indices. All choices use deterministic ties. Nothing
in this construction samples until a favorable event.

Start all cell weights at one. With s_x=F(x) times the current
chosen prediction, replace each weight by w_x(1-gamma s_x).
Their sum falls by a factor at most 1-gamma^2 each round.
If some cell has nonpositive total signed vote after m rounds,
its own weight is at least (1-gamma^2)^(m/2), by multiplying
the two possible factors. This contradicts the total bound
2^h(1-gamma^2)^m for the stated odd m. Thus the majority is
exact. These weights have polynomial bit lengths since m
is polynomial in N and gamma is rational of polynomial bit
length. This proves both constructive outcomes in Section 2.

## 5. A high-rank case, including many different patterns

For any listed split, suppose the truth sign after removal of
its template is a product of an arbitrary sign on each index
and k signs of the form

    (-1)^[u(a_l(x))=v(b_l(x))],

with arbitrary functions u,v into a finite set for each test.
No description of those functions need be given to the fitter.
Encode the set by equal-length binary labels. For labels y,z,
the indicator of equality is the average, over all binary
strings r of the same length, of
(-1)^(r dot y) (-1)^(r dot z). This follows by cancellation
if the labels differ. Consequently the equality sign, one
minus twice the indicator, is a signed sum of separated signs
of total absolute weight at most three. Multiply out. The
truth sign is a signed sum of (4) with total absolute weight
at most 3^k. For **every** cell distribution some predictor
therefore has absolute correlation at least 3^(-k), by taking
the weighted inner product with F. Whenever 3^(-k)>2 mu the
first outcome is guaranteed, even though no such expansion
is enumerated. The same proof works for arbitrary mixtures
of such terms with their absolute weights charged.

For a concrete family write the address as six t-bit blocks
z_1,...,z_6 and at most six leftover bits. Identify the row
i with a t-bit string. Take the truth bit

    i dot z_1  XOR  [i=0]  XOR  XOR_{j=1}^6 [i=z_j].

Use the template (-1)^(i dot z_1) on the row/address split.
Here k=6, as the [i=0] term is a row sign. The function has
depth O(log n) with bounded fan-in and is in the actual depth
budget for large n.

When z_2 through z_6 are zero the bit submatrix on the first
block is I+X X^tr over F2 where X lists all t-bit rows. For
t>=3 one has X^tr X=0 by counting the T/2 and T/4 entries,
so I+X X^tr is invertible. Even the real sign submatrix
has full rank for T>4: the character matrix has all singular
values sqrt(T) by orthogonality and the diagonal toggles
are a diagonal perturbation of norm two. Moreover there are
Omega(M) **different** column patterns. For each fixed z_1
choose five distinct other nonzero blocks avoiding z_1, in
increasing order. This gives at least binom(T-2,5) patterns.
Different z_1 differ on T/2 entries before the equality
toggles and cannot coalesce when T/2>14. Since M<128 T^6
this proves the claim. Thus neither a low bit-matrix rank
nor a small dictionary of observed patterns is used by this
positive construction.

## 6. Smooth alternative and several index widths together

The following is my preferred version. It allows mistakes in
the fit but **none** in the final answer. It is also possible
to use more than one index width in a single run without
charging the largest width for every vote.

First put

    Q=2^floor(13 h/15).

Instead of checking all the cell constraints in (5), check
the average constraint on the Q lowest current signed scores,
with fixed ties. This minimizes over all Q-element subsets,
so no enumeration is required. Add its averaged normal in
case of a violation. This preserves the norm and entry bounds
and its slack at the special structural point is still -mu.
If there are S updates, the witness is now the average of
the uniform laws on the selected subsets. Therefore

    max_x w(x) <= 1/Q.

The same correlation bound holds. If the fit stops there
are fewer than Q cells with individual score <mu; determine
them by the exact rational scores before truncating or rounding
the Gram matrices. Perform Section 4 on the other cells.
On the exceptional cells store an XOR correction if required,
computed from F and the resulting predictions. This costs
Q poly(n) by disjoint full-input equalities outside the
majority, using the involution convention. Here 13/15<7/8.

In particular for **balanced** index lengths ceil(h/2) one
may use M'=2^ceil(h/2) instead of M in Sections 2-4, and

    mu'=2^(-floor(h/25)).

Nothing in the fitting proof uses the earlier row dimensions;
only the bit cost of evaluating one predictor changes. The
new majority length is at most

    2^((1/2+46/125)h+o(n))=2^(217h/250+o(n)).

Both this exponent and 13/15 are strictly below 7/8. This
version permits weaker correlation than the original split,
in exchange for shorter individual tables. All address maps
still need the stated cheap evaluation. It is a stand-alone
scalar layout, not a change to the GSW parameters of Section 1.

To combine the two widths, partition templates into the two
classes before fitting. Write mu_l for the threshold (mu or
mu') of a template. In the average constraints use the score
sum_l phi_l (G_l)_{a_l,M_l+b_l}/mu_l, times F, and require
average >=1. Use D=2 max M_l+K+3, d'=2 max M_l, and put
delta=min_l mu_l. Equivalently **multiply this inequality by
delta** so all normal entries and norms obey the previous
bounds. In (6) use delta for mu, including in S. Then failure
gives one common Q-smooth w with the individual absolute
correlation bounds 2 mu_l: test (6) on a sign table in
template l and divide by delta/mu_l.

For success, one must not simply round this mixture with the
original vote counts. The following independent stratified
rounding is sufficient. Drop the fewer than Q failing cells.
The normalized and clipped ideal scores of Section 4, with
each prediction divided by mu_l, have signed average
>=1/(4 n^2) at every remaining cell: use the common coordinate
rounding bound with delta in place of mu, then divide the
individual errors by at least delta. Split the expectation
between the two classes of total mixture masses p_c. Omit
zero-mass classes. In class c use

    m_c=ceil(2^16 n^6 / mu_c^2)

independent predictors from its conditional law. For each
cell the empirical average of signs deviates from its mean
by at most mu_c/(16 n^2) except with probability
<=2 exp(-m_c mu_c^2/(512 n^4)). Indeed the log moment
generating function of a centered sign has value and
derivative zero at zero and second derivative at most one
(a variance in the tilted law); apply the exponential
inequality to the sum in each direction. The union bound
over both classes and all cells is below one eventually.

This last sampling can also be deterministic. Track the sum
of conditional probabilities of the stated bad events. In
each class the remaining unstarted votes for a fixed cell
have the binomial law from its rational sign mean (computed
by the two-sum program in Section 4). For the single vote
being fixed, mix the two possible binomial tails using the
conditional sign mean from the same program, first fixing
its template, then vector signs, then table signs. No joint
independence between cells is used. This sum never increases
and ends integral below one. All binomial counts, rational
means and tails have polynomial bit cost in N. The final
weighted sum of class averages, weights p_c/mu_c, retains
strict signed margin >=3/(16 n^2). Round each weight to a
multiple of 2^(-ceil(log2(128 n^2))) before printing, at
loss <=2/(128 n^2), since each average has absolute value
<=1. This keeps only O(n+log n) bits per printed weight.
Compute each class total separately, cross-multiply the two
known counts and use a final poly(n)-cost signed comparison.
The total price is the sum of the two majority bounds and
the correction price, times poly(n), **not** the larger
sample count multiplied by the longer tables.

Thus it suffices that for every Q-smooth set of weights
**some** allowed split, possibly depending on those weights,
has an atom of absolute correlation >2 mu_l at its own rate.
The scalar fitter need not be told which branch to use.

## 7. Price, gap and remaining obligation

The algorithm in Sections 2-4 consumes only the common truth
table. One sign (4) costs M 2^o(n), including both literal
lookups and the fixed sign operation. The selected index is
computed from the actual scalar input, not a free address
oracle. Use the Q167 Section 4 carry-save and final comparison
bound on the m Boolean votes, with at most poly(n) m^(23/5)
copies total, not that price per vote. Here m<=poly(n) T^(1/64).
The total including all signs, masks, constants and tests is

    2^o(n) M T^(23/320)
       <= 2^((6+23/320) h/7 + o(n)) < 2^floor(7h/8)

eventually since 6+23/320 < 49/8. Products and majorities
are whole five-state programs with the Q167 fixed gates.
All choices and padding use common deterministic ties. No
fitting state, coefficient list from (1), source description,
or unexpanded circuit is a reader input. The table, weights,
fits and all maps are generated in bounded poly(N) time.

Where this fitting succeeds, equivalent descriptions, even
of different lengths, give **identical** scalar programs
on every run. The same is true of the alternative weight
certificate. It is not a scalar output. Thus this does not
by itself give a compiler on every input. Small sizes use
the common Q167 finite conventions. The separate Q167
array and outer transfers would retain xi0=1/8, alpha=1/65,
eps=1/9360 subject to their own hypotheses and a complete
scalar result; polynomial fresh calls multiply any actual
nonzero comparison terms. The nonlinear construction here
uses no cryptographic premise.

The first remaining general step is to force the first
outcome on the required shallow tables, or give another
saved-price synthesis on the second outcome. One sufficient
statement is the weak correlation condition of Section 2 for
some deterministically available polynomial family of cheap
indices and phases. The fit allows different overlaps,
arbitrary table factors and the full supplied address; I
have not proved that condition for the unrestricted family.
The integer calculation in Section 1 likewise does not make
an arbitrary nonlinear decoder cheap. **No unrestricted B
claim.**
