# Q169. Refit matching histories across one cut

21 December 2026 on 146675c with the direct drafts. [Contract](
plan.md), [price](discovery-resume/signed-powers.md), [history
rewrite](discovery-resume/history-rewrite.md). **Unconditional
finite search step with a quantitative success condition.**
No proof yet that the step or the other moves always suffice.
This is the unconditional track of comparison B and uses no
cryptographic inputs.

## 1. What to preserve

Keep the history rewrite notation. There are l choices (including
blank) at each of T=max(1,s(n)) time slots, B=T ceil(log2 l)
and a rational amplitude A on whole words, initially one. It
is stored as a product of matrices depending individually on
the slots, with all internal dimensions <=D, a chosen power
of two polynomial in N=2^n and s. The separate pre-rounding
size of a trial is allowed to be a larger polynomial. Write
M=sum_w A(w)^2 in **counting** measure. Use the same price
z and exit (R4); finding one word with |z|>=theta is enough.
All uses here are on a public permutation P with at least one
genuine description. No spelling is needed for the search.

At a cut write a word as prefix u and suffix v. Choose any
polynomial family of labels b with indicators p_b(u),q_b(v)
partitioning each side, given by explicit polynomial-width
rational matrix products. Require

    p_b(u)=q_b(v) for every b on every genuine word uv.

For example, take b to be the forward state at the cut from x
and the backward state from P(x). For permutations, the latter
can be computed in chronological order by testing that the
suffix maps b to P(x). Thus a mismatch is exactly a miss on x,
independent of which cut is chosen. A tuple of any fixed number
of records, or any coarsening of its state tuple, works too.

Regard A as an exponentially large matrix, indexed by u,v.
Split it into blocks A_bc by these labels. A change to **all
off-diagonal blocks at once** is legal: every genuine amplitude
is preserved by keeping A_bb for all b. A matrix product across
the cut factors through D coordinates, so the same is true
of every diagonal block. There is freedom to choose a
*different factorization* in each block. This is a joint
change of the two ends of the cut. In general it is not a
single linear least-squares fit of one side with the other
side fixed.

## 2. A computable price for the new off-diagonal blocks

For each b take any rational factors A_bb = L_b R_b, zero-padded
to D intermediate coordinates. Keep the row/column supports
on their respective label sets. Define

    m_b = ||A_bb||_F^2,     l_b = ||L_b||_F^2,   r_b = ||R_b||_F^2.

There is a polynomial list of choices of signed permutations
G_b on these D coordinates, containing a trial

    A'_bc = L_b G_b G_c^tr R_c

whose squared mass is at most

    H = sum_b m_b + sum_(b!=c) l_b r_c / D.                   (169.1)

Every trial preserves each diagonal block literally and has
rank at most D across this cut. In particular H counts
*ordered* off-diagonal blocks; the denominator is D, not D^2.
The formula is independent of the numbers of prefixes and
suffixes.

**Proof.** Independently for each b choose a uniform cyclic
shift on D coordinates followed by a random diagonal sign with
entries (-1)^(t dot j), where t is uniform in log2 D bits and
j is the coordinate in binary. For distinct b,c these choices
need only be pairwise independent **across labels**. For a fixed
row h, the entries of h G_b have pairwise zero cross-moments
by character orthogonality and each has second moment
||h||^2/D by the shift. Make the order of factors correspond
to row multiplication. Conditioning on G_c proves the squared
entry formula ||h||^2 ||k||^2 / D for a fixed column k of
R_c. Sum. The same proof works at D=1. For a polynomial
deterministic list, index the labels by distinct p-bit strings.
For a label b use a pairwise independent 2 log2 D bit string
given by the binary Toeplitz map on b plus a common uniform
string. A Toeplitz matrix has a fair independent bit for each
diagonal. Its product with any nonzero binary column is uniform:
expose the bit at the first nonzero coordinate in a row after
all earlier diagonals in that row, in increasing row order
(diagonal indexed by row minus column). The independent offset
then gives uniform independent outputs at the two labels.
Enumeration takes at most 2^(p+4 log2 D) trials, choosing
p=max(1,ceil(log2(number of labels))). D=1 needs one trial.
In the one-label case no change is needed.

An alternative costs only D^2 trials **per label**, greedily
fixing labels in order to minimize the conditional expectation
of the squared mass. Each pair with an unfixed endpoint still
has the original mean, even if the other endpoint is already
fixed. Each fixed pair is evaluated by contracting D by D
Gram matrices. This gives a specific trial attaining (169.1)
without constructing all label tuples. Other choices may
fit the storage caps better.

## 3. Rational balance without decomposing a huge matrix

All squared norms and diagonal ranks are computable by contractions
of the displayed matrix products. Here is a sufficient bound
depending only on diagonal ranks d_b and masses:

    H <= sum_b m_b
           + (1+eps)/D sum_(b!=c) sqrt(d_b m_b d_c m_c),       (169.2)

for any chosen rational 0<eps<=1. This bound is for a particular
choice of factors. Use **the rational value (169.1)** to make
decisions. If m_b=0 use zero factors on both sides, even if the
incoming factors were nonzero.

To see (169.2), start with the actual coefficient rows and
columns of A at this cut, restricted to b. Their Gram matrices
are available exactly by contracting the prefix or suffix
with its copy and the label indicator. Choose a basis of
the column space of A_bb as follows: take the span of the
restricted right columns from their D by D Gram matrix, map
it through the restricted left matrix and select independent
images using the left Gram form. Orthogonalize these d_b
columns over the rationals using that form. This gives
orthogonal columns u_j of positive rational squared norms a_j.
Write

    A_bb = sum_j u_j v_j,      v_j = u_j^tr A_bb / a_j,

where v_j is a row. Both factors are linear combinations of
the original factors, and sum_j a_j ||v_j||^2=m_b. In exact
real arithmetic rescale each u_j to have squared norm
sqrt(m_b/d_b), and inversely rescale v_j. Then l_b and
r_b both equal sqrt(d_b m_b). Instead round **the positive
scaling factors only** to rational numbers between their ideal
values and 1+eps/4 times those values. Compare fourth powers
by rational arithmetic and dyadic bisection. The inverse uses
the exact same rounded factor. Thus l_b grows by at most
(1+eps/4)^2<=1+eps and r_b does not grow. This proves (169.2).
The Gram solves, projection factors and scaling comparisons
use polynomial bit size: the Gram entries sum products of
polynomial bit length over <=2^B words; exact basis projections
can use minors of polynomial order, including for all initial
segments of the orthogonalization. The rational scale search
takes polynomial time in those bit lengths and log(1/eps).

For two labels with comparable ranks, the diagonal mass matters
more than the total size of the diagram. For many labels,
a useful coarser sufficient condition follows by Cauchy-Schwarz:

    H <= (sum_b m_b) (1 + (1+eps) sum_b d_b / D).              (169.3)

The actual price (169.1) can be lower, including when exactly
one diagonal block is nonzero.

## 4. Permanent storage is a separate test

Compute new prefix coefficients as the sum of the label-restricted
prefixes transformed by the chosen constant matrices. Use the
analogous sum for the suffixes. At the middle keep the D matched
coordinates rather than a separate bond for each pair of labels.
Away from it this gives only a polynomial **trial** bound, by
direct sums and synchronous products. The sums use the original
letters; there is no duplication of independent trajectory choices.

Check every cut of the proposed result. A product with temporary
dimension d gives a flattening L R there; compute the actual
rank by the two Gram matrices as in Section 3. If all ranks
are <=D one can rebuild a representation at the cap: at each
depth choose independent prefix rows as functions of the
remaining suffix. Extend the previous basis by one letter and
keep a basis by the suffix Gram form. A dependency as a
function remains a dependency after fixing the next letter.
Express each extended row in the selected basis. These
coefficients are the new transition matrices. Each basis
prefix is an actual word segment of the original trial, so
the needed evaluations and solves have polynomial bit lengths
without repeatedly substituting already rounded coefficients.
Handle the zero function with a zero representation. If a
rank is above D, a nonsingular (D+1)-minor can also be found:
use independent prefix and suffix evaluations, by the same
extension in either direction, and pivot on their actual
entry matrix. The failed rank is not a bound for other
representations of the desired permutation.

Use J,delta,gamma and the bit rounding of [history rewrite](
discovery-resume/history-rewrite.md) Sections 4 and 7. Check
the true price exit first. Try the finite frame moves before
declaring a failed update. Accept **only** when the actual
mass is <=(1-gamma)M and the actual ranks pass. Rounding
at absolute norm error <=delta as there suffices: for these
moves there is no change on genuine words before rounding.
Hence (R7) still holds in mixed sequences of that algorithm's
moves and these. Exact compression alone is not the bit
rounding step. At a failed iteration the following alternative
holds for each cut and partition tried:

* the computed H exceeds (1-gamma)M; or
* the specific trial attaining that upper bound has a rank
  above D elsewhere in the word.

In the second case the same rank obligation applies to
**each** tested trial of sufficiently low mass. It does not
apply to untested trials. The comparison may stop on a rank
obstruction even if some other gauge choice would fit.

## 5. A guaranteed initial step and the remaining gap

Use the full distribution d_x/D0 of history rewrite (R1), with
positive price mass mu and theta<=1/4. For A=1 and a missed
exit, more generally for any failed (R4), under weights A^2/M
we have E z <= sqrt(E z^2)<theta. Thus some x has miss
probability >=mu(1-theta)/D0 >=3 mu/4. Find one by trying all
x. Coarsen its two states to a bit by a binary linear form
of the state. Distinct states disagree under half these forms.
Try all N forms. One partition therefore has

    sum_b m_b <= (1-3 mu/8) M.

This argument holds for any chosen cut. Initially each of
the two diagonal blocks has rank <=1, regardless of l,T.
With eps=1 and D>=32/mu, (169.3) gives
H <= (1-3 mu/8)(1+mu/8) M <= (1-mu/4) M.
Moreover in this initial case each nonzero block has constant
factors on its label sets, up to scale. The full trial has
a two by two table on the two labels, so the two prefix
indicators and two suffix indicators give actual ranks
<=2N away from the cut. In particular with D>=2N the
move passes for gamma<=mu/4. Use dyadic choices uniform in
mu via mu>1/(256r+1) in the positive-price case. A one-letter
search is finite by direct enumeration; for T>=2 use any
interior cut. Empty labels require no special coin.

At later iterations the same two-label argument still bounds
the retained mass. It gives the same progress estimate if
d_0+d_1 <= mu D/16 and the new ranks elsewhere fit. More
generally for this partition and eps=1, gamma<=mu/4, failure
without an excess rank elsewhere implies d_0+d_1 > mu D/16.
This is a statement on actual **diagonal-block ranks** of
the current search amplitude; the matrix at the cut may
have full rank even on a successful move.

What is missing is a way always to keep enough low-rank
cuts or a different move for the case of high ranks. The
algorithm has polynomial cost even if that is not possible:
it stops with a specific failed optimization. It does not
claim a polynomial solution for all source lengths. Were
the price responses always found, the signed search and
physical transfer of [signed powers](
discovery-resume/signed-powers.md) would still be needed,
with their own proof dependencies and finite checks.
No restricted word class replaces the original B contract.

## 6. Finite checks

Run from the root of commit 146675c with the drafts, Python
3.14.4, standard library and deterministic inputs:

    python3 -B experiments/20261219-xio-direct/check_history_frames.py

[Output](history-frames-results.json) includes 48 ordered label
pairs across D=1,2,4, 8,736 map instances and 79 nontrivial
two-label counts for (169.3). The last case shows why one
must check cuts **other** than the one being refit. Split a
six-bit word as (b,u | v,c) with b,c two-bit labels and u,v
bits. Let the old matrix entries be 2^(b-c) [u=v].
Use the two standard basis vectors on each matching block
and the four signed cyclic shifts (sign character times
ordinary shift) indexed by b and c. Each diagonal block stays
the identity. The mass falls from 7225/32 to 32; the five ranks
go from (1,1,2,1,1) to (2,4,2,4,2). This is an example of a
particular trial on an abstract partition, not a lower bound
for its alternative completions or for any circuit class.
