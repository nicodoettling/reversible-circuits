# Q181. Change the read, not the masking space

21 December 2026 on 146675c with the direct drafts.
[Q178](span-noise.md), [Q179](private-spans.md),
[ordered flags](discovery-resume/visit-module.md),
[Q167](direct-cross.md), [contract](plan.md).
**Forward construction and conditional reduction. No general
success proof.** This uses the triangular calculation from the
visit note, but does not require the two visit spaces to coincide
or either public weight dictionary to be invariant. The private
generators are used before issuance, with possibly quite large
coefficients. The final mask uses the public columns alone.

## 1. Scalar parameters and interface

Use the full December B target for every fixed polynomial bound on
the source, N=2^n, positive distinct-wire n-wire NOT/CNOT/Toffoli
words, unordered controls, rightmost gate first. The target is a
bounded poly(N) issuer, same n wires, exact same permutation on
all inputs and tapes, common public length Theta(N^(1-eps)) at
constant eps>0. Compare complete printed words and all public
data given both equivalent spellings, including unequal lengths,
at nonuniform poly(N) size and poly(N) fresh calls with negligible
gap in N.

Use the Q178 one-pair scalar for h in [n/4,n-3], M=2^h and
D=floor(n/ceil(log2(n+2))^6). In particular q=2^ell and
ell is the largest odd integer at most floor(2 ceil(n^4/2)/6).
The public bit matrix Y has w<=2^floor(h/8) columns of
literal bit cost <=2^(h/4+o(n)) each, on **both** positions.
Include at least the two top reading blocks of (178.5).
Write U=col_R(Y). Use a common fixed template and fixed order;
no change in Y on the basis of which position is selected.
Selections using public data have to include the dummy case.

The selected genuine position has the following *supplied*
forward identities, over the M addresses and with the same k
as its ordinary evaluation. They are calculated by its own
issuer from its own description and tapes:

    Y h_a = s_a f + g_a mod q,     Y d_b = G_b mod q.           (181.1)

Here f is the answer bit column, s_a are scalars, and the
signed integer columns g_a,G_b are actual expressions including
the private evaluation errors. One possible list of s_a is all
2^t, 0<=t<ell. The indices on h_a do not refer to different
documents. G_b need not be small or matched by the other
position. None of the private columns is printed. Section 3
derives them and their witnesses with literal cost accounting.

## 2. A nonzero signal is enough

Suppose the selected side has integer coefficients c_a, u_b
and a real column t with

    sum_a c_a g_a - sum_b u_b G_b = Y t,
    S=sum_a c_a s_a != 0 mod q.                                (181.2)

Only this one identity is required, not the whole individual
error family in the span. All scalar coefficient and table
bit lengths are bounded by poly(N). One may take t rational
by ordinary elimination; polynomial bit length follows by
minor bounds applied to the displayed equation. This is a
statement about the supplied forward expansions. No estimate
of the distribution of any underlying assumption is needed.

Put m=2^(ell-1-v_2(S)), where v_2 is the exponent of two
dividing the nonzero integer (also for negative integers).
Use this base coefficient, taken modulo q:

    H = m (sum_a c_a h_a - sum_b u_b d_b) - floor(m t).         (181.3)

The floor is **after** the multiplication, on each entry, with
the usual convention on negative rationals. Since m S is an
odd multiple of q/2,

    Y H = (q/2) f + Y (m t - floor(m t)) mod q.                 (181.4)

This congruence is between integers: in particular the last
displayed error is integral by (181.2). It belongs to U and
has norm <=w regardless of the norms of the coefficients or of
the original error expressions. Replacing floor by reduction
of rational coefficients modulo q would not prove this.
Neither f nor the expression for t needs to be read online.

For instance, suppose that just the low power, s_0=1,
has an error representation by G_b and Y over the rationals.
Only the coefficients of the G_b require denominator clearing.
If their common positive denominator d has v_2(d)<ell, take
c_0=d, u_b the cleared coefficients on G_b. The rational
coefficients on Y do not contribute to d. More generally
s_a=2^j works with v_2(d)<ell-j. Thus high powers can be
worse for the identity even though they are easier to read
directly. A denominator can be huge and odd with no cost in
signal. Clearing an unrestricted even denominator can lose
the signal completely.

**General rule for generating a certificate.** On the supplied
private expressions form the rational linear space of pairs
(c,u) for which the first line of (181.2) holds. This is an
ordinary homogeneous linear system, e.g. project onto the
annihilator of Y over the rationals. Use a basis of rational
columns, clear its denominators, and use independent row
positions giving a nonsingular maximal minor. If a nonpivot
row interpolates on those positions with some even reduced
denominator, replace the corresponding pivot by that row.
The absolute determinant of the minor changes by the absolute
value of that nonzero coefficient, so its exponent of two
strictly decreases. This is the row form of the exchange in
[the visit note](discovery-resume/visit-module.md) Section 5.
The initial determinant bit bound is polynomial and therefore
so are the number of replacements and bit complexity.

At termination normalize on these rows to the identity.
Each normalized basis column now has only odd denominators.
Clear them by an odd integer separately for each column.
Use any resulting column with S!=0 mod q. This succeeds
whenever (181.2) is possible within this specified list:
an integral pair is the combination of normalized columns
with its integral pivot entries as coefficients. If S vanishes
mod q on each cleared column, multiply that combination by
the product of the odd denominators to see that q divides S
on the pair as well. If the space is zero there is no success.
This proof uses the selected side's own genuine error data;
it does not require the unused side's witnesses. It applies
also when some of the columns of (181.1) are redundant.

**Issuance.** Use H on success. On failure use the ordinary
top block on the selected track. Always add a fresh Q178
mask (178.4), with X=2^floor(ell/2), zeta=2^(-n^2); release
only the public ingredients and resulting coefficient. No bit
identifies a fallback. Utility holds on every tape since the
unmasked error is at most max(w,2^(2 n^2)) and the additional
one at most w(X+1), in total <q/8 eventually. Thus testing
the open interval (q/4,3q/4) is exact. Use the Q167 finite
conventions as usual.

In a two-genuine comparison with the same f, if both selected
positions succeed, the two errors in (181.4) differ by an
element of U of norm <=2w. Apply (178.2) with the difference
of **whole** base coefficients. Inserting and erasing the
unselected ciphertext arrays are the same two ordinary changes
as in Q178; every new calculation is available from the active
coins and the supplied public arrays. Hence the scalar gap is at
most

    2 Ebox(u0 m0,B) + p_fail + 2 w^2/X + 2 zeta,                (181.5)

where p_fail is the probability that at least one of the
**two actual positions** fails with the two genuine arrays
coupled as in Q178. The probabilities in (181.5) can include
extra common public randomness. There is no conditioning of
the ordinary input on success. A success proof need not use
the same columns, cancellations or powers on both sides.
This does not assume a negligible value of p_fail.

## 3. Ordered corrections with a growing depth budget

Here is a concrete public layout producing (181.1). Write d1
for the universal AND/NOT depth of Q167, L for its number of
encrypted leaf occurrences in left-to-right order, and A=u0 m0
for the number of initial error coordinates, counting a given
input just once even if used more than once. We have
log2(A+2)=O(d1+log n), L<=2^d1, and d1 log n=o(n).
If there are no encrypted leaves the errors are zero. Otherwise
consider each position independently with identical layout.

Take all ell powers of the terminal first gadget block as
in [semantic columns](discovery-resume/semantic-edges.md) (A1).
Number them j=0,...,ell-1. Set s_j=2^j. Use the root column
of index j in every terminal path calculation below. Denote by
rho_v the true visit bit at encrypted occurrence v (all true
left siblings on right turns). For a weight array w on addresses
and occurrences use

    F(w)(z) = sum_v rho_v(z) w_v(z).

With e_a the signed scalar initial errors, the path expansion
(178.9) gives

    g_j = F(r_j),       r_j=sum_a e_a R_(a,j).                  (181.6)

R_(a,j) is the corresponding signed entry of the *public*
right matrix product at each occurrence, zero for a different
initial input. Each R is a column of L integer functions.
Read the products in leaf-to-root order; NOT changes sign.

For every occurrence v separately evaluate its flag, ordering
the required left siblings from root down, ANDing each into
the running value **on the left**, i.e. old AND next. Start at
the constant one. Let y_v be the low column of the first gadget
block of that evaluation. These public columns obey, on a
genuine side,

    k y_v = rho_v + sum_a e_a sum_(u<v) rho_u C_a(u,v) mod q.

Only earlier leaves u inside the listed siblings contribute;
all other entries are zero. Within such a sibling the flag
formula visits u precisely when the siblings preceding its
own subtree succeed and its internal prefix succeeds. This
is the original visit to u.
There are no later sibling conditions because the running
value is always the left operand. Apply the same signed path
calculation inside that flag formula to get the public C_a,
using the signs of **this** formula. Refer to (V1)-(V3) for
the detailed derivation. The C_a are strictly upper triangular
L by L integer matrices pointwise at every address.

Write T=sum_a e_a C_a. The key on the active position now gives

    k (sum_v w_v y_v) = F((I+T) w) mod q.                       (181.7)

For any public weight w include the digits of the vector
sum_v w_v y_v mod q in Y. Thus we have d_w supported on those
digits, with entries the powers of two times the corresponding
key coordinates, and G_w=F((I+T)w) in (181.1). Each use is a
**forward** reading with the known selected key. On a dummy
only evaluate the public expressions, not the right hand side.
The issuer can use active-side integer combinations of such w
without printing any of those combining coefficients.

Let K=floor(h/(16 ceil(log2(A+2)))). For each terminal j and
each 1<=m<=K take all the weights

    C_(a_m) ... C_(a_2) R_(a_1,j),           1<=a_i<=A,         (181.8)

including R itself for m=1. In particular w=T^b r_j is an
integer combination of the bank when 0<=b<K, using coefficients
that are products of b+1 known initial errors. Distributivity
suffices; different coordinates need not vary independently.

For 0<=p<=K correct h_j by subtracting the witness for

    w_p = sum_(b=0 to p-1) (-T)^b r_j.

Take zero at p=0. The remaining error has the exact lift

    g_j - F((I+T) w_p) = F((-T)^p r_j).                        (181.9)

Consequently at **any one** p a residual in U suffices,
since s_j is nonzero modulo q. More generally one may use
integer combinations of different p and powers, or individual
weights in (181.8) instead of all terms of the same order with
fixed coefficients, using (181.2). There is no requirement
that the errors in (181.9) stay small as p grows. Do **not**
use them as final errors without the check in Section 2.

This gives a particularly concrete joint sufficient condition.
For each p form the linear map on ell columns

    x -> sum_j x_j F((-T)^p r_j)    modulo U.

It suffices for its rational kernel to contain a column x
with integer entries and sum_j x_j 2^j nonzero mod q. In
particular, **any nonzero relation with coefficients in
{-1,0,1}** suffices. The last nonzero power outweighs the
sum of all smaller distinct powers, and the total absolute
sum is <=q-1. A repeated residual at two different powers
is an example. Rank deficiency alone, without checking
divisibility, need not do this. One can use the more general
test in Section 2 directly without selecting p.

**Price.** There are at most
2 m0 ell (1+sum_(m=1 to K) A^m) basic and added digits
across the two positions, <=2^(h/16+o(n)), fitting the stated
cap with padding. The depth of each public formula for a flag
or terminal ciphertext bit is O((d1+1) log n). The signed
matrix entries in R,C have O(1+d1 log m0) bits, since every
path is a product of at most 2d1+1 public binary matrices.
Ordered matrix products on that path take O(log^2 n) more
bit depth by a balanced tree with polynomially many bits
per entry. Compute (181.8) on residues mod q for printing.
Each matrix product of dimension L costs O(log n+log(L+1))
depth, by partial products, parallel triples for the whole
sum and a final carry. Multiply in order by a balanced tree
of height O(log(K+1)), then sum against y_v once. These
additional depths are o(n) since d1 log n=o(n). This gives
2^o(n) five-state bit cost by the Q167 conversion. Integer
expressions for the proof and generation have polynomial
bit lengths: each factor adds at most O(n^2+d1 log m0+
log(A+L+2)) bits before summing over indices. All tables
and elimination steps therefore use bounded poly(N) time.

The final literal cost remains at most 2^(33 h/40+o(n))
by the Q178 calculation including the total over all w digits.
Pad to 2^floor(7h/8). Allowing extra weight columns is legitimate
up to the original width and bit cost bounds. In particular
one can use the actual number of input slots in (181.8);
the shortcut of charging only one position, or printing any
of the true flags, is not being used.

For these parameters K tends to infinity, at least of order
(log n)^6 eventually, but L may be as large as 2^d1. If
K>=L then T^K=0 suffices by strict triangularity. Without
that inequality the same conclusion need not follow from the
order. We do not have a general bound on the test in Section 2
or even on the first p at which one of the sufficient
conditions in (181.9) holds. The first unproved step for this
version is a uniform negligible upper bound for p_fail in
(181.5) on equal-function descriptions, not an ordinary premise.
The separate Q167 ordinary terms and upper transfers are still
needed for eps=1/9360, with all polynomial factors on the
actual comparison bounds.

## 4. Examples and finite checks

Use Q179 Section 5's binary recurrence with ell>=4 and a
disjoint 4 by 4 block having ones off the diagonal and zeros
on the diagonal. Set f to the first row unit vector of the
recurrence. For s=2 and 4 use z_j=(s+2)2^(j-1) and the two
companion variables at each level equal to -z_j. The middle
rows vanish and the last row vanishes mod q since s+2 is
even. On the disjoint block take zero coefficients at s=2
and four copies of plus or minus the inverse of 3 mod q at
s=4, with one common sign. The errors are 2f, and 2f plus
a signed all-ones vector on the disjoint block. Neither
belongs to U by the recurrence. Their difference does: use
a signed third on each extra column. Thus (181.3) applies
with S=2 or -2, m=q/4, and the fractional remainder after
floor gives a final error of 1 or 2 on the extra block.

For a divisibility boundary use Y=(1,1)^tr, f=(0,1)^tr,
two signal powers s=1,2 and h=0 at each. Use errors -f,-2f
respectively and no subtractions. The kernel condition holds
for a nonzero pair, e.g. (2,-1), but every such pair has
S=0. The issue is not bit length. This example separates a
signal check from bare rank deficiency; it does not purport
to be the full layout with a useful top power.

From the repository root at 146675c with the drafts, Python
3.14.4, standard library and deterministic inputs:

    python3 -B experiments/20261219-xio-direct/check_corrected_read.py

[Output](corrected-read-results.json) covers 26,244 partial
correction identities and 196,830 ordered terms for 3 by 3
strictly upper triangular arrays with two letters. Comparing
as vectors also checks the identity after any F. The check
uses 388 fractional corrections in the example and all 29,514
nonzero signed combinations up to nine powers. These are
checks of arithmetic only, not comparisons of security laws.

## 5. What a successful correction implies for a public table

There is a useful exact reinterpretation of (181.2). From
(181.3)-(181.4) one obtains

    f + 2 b in U for some b in Z^M.                             (181.10)

Indeed subtract the real error, lift the congruence to an
integer equality, and divide by q/2. Conversely given (181.10)
one can compute a reader without any private data, as explained
in [Q182](phase-labels.md). As a purely formal converse to
(181.2), if a top-power reading is present, one can allow the
unprinted nuisance columns q times every row unit with witness
zero. Then (181.10) gives (181.2): take the top power alone
and subtract from its error the appropriate q multiples to
land in U. These nuisance columns need not meet Q179's height
bound because they are used **only** in (181.2), not as short
generators for that mask. This converse need not hold for a
specific smaller collection of allowed subtractions.

Thus the corrected-read calculation suggests a different goal:
construct affordable common tables directly admitting (181.10),
or the more flexible labels of Q182. Neither the general Q179
operation with extra private directions nor comparison B itself
is asserted to require (181.10).
