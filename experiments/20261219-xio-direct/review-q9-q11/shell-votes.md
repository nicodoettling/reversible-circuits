# Selecting two tables of local permutation choices

20 December 2026. **Proved deterministic transfer, coverage open.**
[December B](../plan.md), positive n-wire NOT/CNOT/Toffoli with
distinct wires, rightmost acts first, N=2^n, any fixed polynomial
input bound s(n). Use [Q110](../sorted-mixture.md) Sections 1-3,
including Q108. This is a compiler on the known table. No external
premise, test or supplied witness is used.

The point is to optimize two coupled, exponentially long lists of
local choices. A middle permutation can scatter a block across
many opposite blocks. This is not a partial matching of blocks as
in [mix-paths](mix-paths.md) Section 6. Even a consistent distribution
over whole choices is unnecessary. The price for this flexibility
is a bound on local ambiguity **at the true records only**.

## 1. Menus and theorem

Fix rational 0<alpha<=1/4, kappa=alpha/10^6, tau=2^(-floor(kappa n)),
m=1/tau. From the endpoint table alone list poly(N,s) menus.
Each gives a known middle word R and partitions into input blocks
a and output blocks b. Each input block has a list of permutations
U_(a,i) within the block; each output block has a list V_(b,j).
Lists, tables and printed implementations are polynomial in N,s.
Write U,V for arbitrary simultaneous choices, one per block. A
block on either side may abstain. A vote for x is V R U(x) if its
input block and the output block reached are both active, and
blank otherwise. Require that a vote can be printed using <=3
positive same-wire words of length <=N^(1-alpha) each, the first
providing the image and their equality testing activity. Only
this elementary format is needed; see Section 4.

For each x,y define the list of compatible pairs

    C(x,y) = { (i,j): R U_(a,i)(x) = V_(b,j)^(-1)(y) },
    a=block(x), b=block(y).

Decline menus with |C(x,P(x))|>m anywhere. No bound m is needed
for incorrect y. All these are explicit finite scans.

Here is an **existential sufficient condition** on the remaining
menus. In each menu allow real vectors h_(a,i), k_(b,j) with

    sum_i ||h_(a,i)||^2 <= 1 per a,   sum_j ||k_(b,j)||^2 <= 1 per b,
    <h_(a,i),k_(b,j)> >= 0.

Write F(x,y) for the sum of those inner products over C(x,y).
Suppose some convex mixture of such scores (including different
menus) has

    Fbar(x,P(x)) - Fbar(x,y) >= tau   for all x and y!=P(x).       (1)

For instance any unknown distribution over whole assignments with
this plurality gap suffices: for a single assignment take scalar
indicators, all zero at abstentions. Or use square roots of weights
times indicators as coordinates to combine a distribution within
one menu. General vectors need not describe compatible assignments.
The generator never fits these vectors.

**Conclusion.** On passing endpoints the Q110 length
2^floor((1-alpha/20000)n) suffices for identical complete words
across spellings and exact action on the same wires. Generation
is deterministic bounded poly(N,s). Outside the class use the
same verified fallback and finite conventions. In particular
this is not a claim that the input word itself is a public menu.

## 2. Selecting one vote on weighted records

Take any rational distribution w on comparisons (x,y), y!=P(x).
For a menu form a rectangular matrix A whose rows are (a,i) and
columns (b,j). For each comparison add w to each compatible entry
of (x,P(x)), subtract w at each compatible entry of (x,y). Keep
the positive contributions separately before cancellation. A
rectangle taking at most one option per block on each side has
sum precisely the weighted difference of active votes: it is
legal to take no option at a block.

Some menu has vector score sum A_uv <h_u,k_v> >=tau. For each
side in each menu prune to the K=64(m/tau)^2 options of largest
**positive contribution mass** within each block (or all if fewer;
fix every tie by list order).
In the witnessing menu the deleted true terms on the row side
cost at most m/sqrt(K). Indeed in one block with positive masses
p_i totaling p, the discarded p_i are <=p/K. Hence

    sum_deleted p_i ||h_i|| <= sqrt(sum_deleted p_i^2) <= p/sqrt(K).

Sum over the blocks, using total positive mass <=m and ||k_v||<=1.
The other side is identical. Removing rival terms only helps by
nonnegativity. Thus the retained matrix has vector score >=tau/2.
This step would not follow from a mere bound on the number of
true block pairs without counting compatible options.

Fix an option order separately within each block. Split the matrix
into K^2 submatrices by the two local option numbers, padding with
zeros. We will apply the rounding below **to the whole matrix
before splitting**. Its sum of absolute entries is <=S=2K^2:
for each actual x and proposed y the incident blocks are fixed.
The rounding gives an ordinary rectangle of absolute sum >=c tau^3/S^2,
where c=2^(-26) suffices. Splitting it by local option numbers
gives one legal rectangle of absolute sum >=

    beta = 2^(-28) tau^3 / K^6.                                    (2)

Use the sign of its sum as a global +1 or -1 on that vote. Search
all menus and retain the best verified signed vote. Negative votes
are a selector convention, not negative gates. Empty options on
a side indicate abstention. The next section needs no supplied
certificate that a matrix is the good one.

## 3. Elementary rectangular rounding on the actual score table

Here are details to avoid requiring an optimization oracle. Use
initial absolute row and column sums r_u,c_v, discarding zero
ones. Repeatedly take disjoint row and column sets. Until their
combined removed mass (both sides counted) reaches tau/4, the
remaining submatrix A still has vector score >=tau/4: each deleted
entry costs at most its absolute value. Keep the **original**
weights throughout. Set lambda=tau/(4S).

With diagonal matrices D_r,D_c on remaining indices, the largest
singular value of D_r^(-1/2) A D_c^(-1/2) is at least lambda.
Indeed apply its bilinear bound to each coordinate of the witness
vectors and sum by Cauchy-Schwarz, using total weighted squared
norms <=S on either side. Its norm is <=1 by Cauchy-Schwarz with
weights |A_uv|. Find rational f,g with

    sum r_u f_u^2 <=1,   sum c_v g_v^2 <=1,   f^T A g >= lambda/8.

For explicitness use the rational matrix
M=D_c^(-1) A^T D_r^(-1) A, similar to a symmetric positive
semidefinite matrix. Try g=M^h e_j for all columns j, h=ceil(log2
(2+number of columns)). One nonzero g has weighted Rayleigh
quotient >=lambda^2/4: the denominator-weighted average, with
extra weights 1/c_j, is tr(M^(2h+1))/tr(M^(2h)). Eigenvalues
below half the largest contribute at most half the denominator
by counting them against the largest term. Use f=D_r^(-1) A g;
rescale both by powers of two to weighted norms in (1/2,1].
The normalized correlation before rounding the scales is the
square root of the quotient. Only rational operations on explicit
table entries are used. Skip a menu if a required step fails.

Bin nonzero coordinates by 2^(i-1)<|f|<=2^i and similarly j for
g. Take l=ceil(log2(128/lambda)). Terms with |i-j|>l have total
absolute contribution <=2*2^(-l), by charging the square of the
larger coordinate and its original row or column mass. Thus the
near bins give >=lambda/16. If r(I_i),c(J_j) denote bin masses,

    sum_(|i-j|<=l) 2^(i+j) [r(I_i)+c(J_j)] <=64 * 2^l,

by geometric summation and the two squared norm bounds. Hence
some pair has bilinear contribution divided by 2^(i+j) at least
lambda^2 [r(I_i)+c(J_j)] / 2^18. This quotient is realized in
expectation by independent signs of means f/2^i and g/2^j in
the two bins. Fix signs successively maximizing the conditional
sum; it is linear in each remaining mean. Keep this signed block,
remove both bins and continue. All exponents of nonempty bins
have polynomial bit length and only occupied bins are needed.

Assemble the disjoint signed blocks by flipping both sign vectors
of each block together. Independent fair flips kill all cross terms
in expectation; fix greedily as above. Put zero elsewhere. The
resulting bilinear score is >=lambda^2 tau/2^20. Split by the two
signs into four ordinary rectangles, one with absolute sum at least
lambda^2 tau/2^22 = tau^3/(2^26 S^2). The algorithm
only removes nonempty bins, so the number of iterations is at most
the total matrix dimensions. Powers, scaling and expectations
have polynomial bit cost: use common denominators per matrix,
O(log N) successive products for the powers, and fresh calculations
from the restricted original matrix at each removal.

## 4. Boosting and a literal application

Use beta from (2). Start all comparison weights
at one. At each round normalize for selection, let g in {-1,0,1}
be the signed difference of active votes for the true and rival
images, and multiply original weights by 1-(beta/4)g. Use
T=ceil(64(n+1)/beta^2) rounds. The total is then <=N^2 exp(-T beta^2/4).
Any comparison with cumulative signed difference <=0 has weight
>=exp(-T beta^2/16), by log(1-z)>=-z-z^2 for |z|<=1/4.
This is impossible. Common dyadic denominators use O(T n) bits.
The same reasoning works if the finite selection checks alone
pass, without (1).

Add an always-active zero-score identity candidate if necessary
for bookkeeping, but rank the **candidate images** by signed
counts of active votes with that image, using first index on ties.
The true image occurs: otherwise its score is zero and every rival
must have strictly negative score, impossible since T<N-1 eventually.
Even a negative vote still supplies its image. Use q<=3T+1 words
including activity helpers. The selector of Q110 Section 4 uses
the same depth bound up to O(log n)+O(1): for a negative term
replace minus its indicator by the complemented indicator, adding
the same constant to every candidate's score. Since K=64 tau^(-4),

    log2 q <=54 kappa n + O(log n),

so 1024 log2(q+2)+O(log n) < alpha n/16 eventually, and
q<=N^(alpha/1000). There are zero selector errors. Q110 now
gives the claimed compiler, including verification and padding.

For a concrete family use blocks indexed by n-l high bits, with
l>=2 alpha n and at least two low bits. At each input and output
block permit **every translation** of the low l bits separately.
Use arbitrary fixed public coordinates on the two sides with cheap
literal changes. Take any listed middle word R. Require the price
of R and the coordinate changes together <=N^(1-alpha)/2. Each
whole translation list costs poly(n) 2^(n-l) by bin-controlled
flips with a spare. Toggle a fixed low bit on inactive input
blocks before the completed word, or on inactive output blocks
after it, as two separate helper words (in the corresponding
coordinates). Equality of both with the original detects activity
exactly by injectivity. Thus all three words fit. Compatibility
count at a true pair is exactly the number of R edges joining its
two blocks: each such edge specifies exactly one translation
per side. This allows different points of a single block to
scatter to exponentially many blocks. No ordering, matching of
whole blocks, or per-block translation is supplied. For example
with 2l<=n, exchanging the low bits and an l-bit high subfield
gives multiplicity one on every occupied pair; one may compose
with arbitrary cheap permutations preserving the two respective
block partitions. The selection proof also permits noisy pluralities
and different middle words in the witnessing mixture.

## 5. Even the middle can be omitted for affine mixing

Here is a separate exact construction in the translation example.
Allow an arbitrary **unlisted invertible affine** middle, with
arbitrary block translations before and after, without any bound
on the number of edges per block pair. Write w=n-l. In the proof
the observed map has the form

    b=A a+B(x+u_a)+c,    y=C a+D(x+u_a)+e+v_b,

with a,b of width w and x,y of width l. The compiler reads B by
differencing the observed b at fixed a. Put r=rank B. Use fixed
linear coordinates x=(p,t), b=(g,j), with p,j of width r,
such that B(p,t)=(0,p). Thus g depends only on a, and j=p+h_a
with h_a read directly. Each g has exactly 2^r incident a's by
bijectivity. Reorder a by a lookup to (g,i), numbering these
incident blocks in fixed order. The map from (i,t) to y at fixed
(g,j) is bijective, and

    y = E t + F_(g,i) + G_(g,j)

by substitution p=j+h_a. Here E is injective, being the restriction
of D to ker B. Read E by differencing on t. Choose fixed coordinates
y=(k,z) carrying E t to (0,t). For each g take the base i=0 and
j=0. Read z=t+f_(g,i)+q_(g,j) by the base column and differences
on the base row at t=0. Likewise k=K_g(i)+d_(g,j). For each g,
K_g is a permutation by bijectivity at j=0.

Now on (g,i,p,t) add h_a to p and f_(g,i) to t, producing
(g,i,j,t'). Replace i by K_g(i) through one permutation of the
w high wires, swap the i and j positions, then add d_(g,j)
and q_(g,j) to the two low fields. Undo the output coordinate
change. Empty fields cause no operation. All lookups cost
poly(n) 2^w and high-register permutations cost the same by
string swaps borrowing a low bit as in Q24 Section 1. Check
the candidate on every record. Thus one Q110 word suffices
with slack for l>=2 alpha n (in ordinary block coordinates).
The argument actually allows arbitrary bijective numbering
K_g and g-fibers, not merely the affine witness. No unknown
global affine basis is enumerated.

**Remaining step.** For arbitrary polynomial-size input words
I have not proved how to list table-only middle words and local
options giving (1) at the ambiguity and price bounds. Taking the
original spelling as the middle is not an allowed selection rule.
The proved step is the removal of both coupled choice tables,
including when they are witnessed only by fractional scores;
it is not a universal coverage theorem.
