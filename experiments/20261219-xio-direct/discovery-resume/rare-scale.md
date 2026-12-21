# Why repeated sharing needs extra structure

21 December 2026 at 146675c. [Q146](../rare-rows.md),
[bank](rare-bank.md). **Counting calibration for arbitrary
row data. Not a statement about short programs.**

Keep all Q146 parameters as in the bank note. On one fixed
injective frame, allow arbitrary J-bit strings x_u as the
raw rows. Keep exactly Q146's polynomial evaluation and form
law. For some such tables **no** bank of the allowed literal
words has more than O(L log(n)/rho^2) good rows. This matches
the constructive order. In particular removing any assumption
on the row labels *other than* their being evaluations of
these chunk polynomials does not permit a general exponential
gain. The proof does not apply to a union limited to short
source endpoints. No assertion about a universal bank shared
across different tables is required.

## 1. Sampling the question space economically

For each raw row x let c_x be its sign function on uniform
questions omega=(Z,v). For distinct x,y,

    |E c_x c_y| <= R/q + 1/(q-1) =: eps,

where R is the Q146 degree bound. Indeed the polynomial
difference is nonzero at some grid point. A nonzero
polynomial of total degree R on independent uniform field
inputs vanishes with probability <=R/q by induction on the
variables, separating the leading nonzero coefficient in
the last variable. Off that event the nonzero forms give
mean -1/(q-1). In particular eps<=rho^2/1024 eventually.

Let C be the convex hull of all 2^(J+1) signed versions
+/-c_x. Take m=ceil(2^20 (J+1)/rho^2) independent uniform
questions with replacement. With probability >=3/4,

    sup_(f in C) (empirical mean |f| - E|f|) <= rho/4.           (S)

Here is the bound in detail. By replacing E by the mean
on an independent copy before taking the supremum, then
independently swapping the pairs, the expected supremum
is at most

    (2/m) E sup_(f in C) sum_i e_i |f(omega_i)|,

where e_i are independent fair signs. For fixed sampled
points remove absolute values one at a time. Conditional
on the other signs, twice the one-sign expectation is

    sup_(f,g in C) [A(f)+A(g)+|f(omega_i)|-|g(omega_i)|],

with A the remaining sum. Replace the last difference by
|f(omega_i)-g(omega_i)|, then drop the absolute value by
symmetry of the ordered pair in the supremum. This is
twice the expectation without that absolute value. Finally
a linear maximum over C is attained on one of the signed
functions. The exponential moment on each is <=exp(m t^2/2)
at parameter t by cosh(t)<=exp(t^2/2). Sum over the signed
functions and optimize in t to get the upper bound

    2 sqrt(2 (J+1) ln(2) / m)

on the original expected supremum. The supremum is nonnegative
since zero lies in C. Markov gives (S). In particular one
does not need to estimate all the pairwise correlations to
precision rho^2 on this shorter sample.

Consequently on a sample satisfying (S), for **any** m-vector
a of readings in [-1,1], at most ceil(64/rho^2) raw rows x
can have absolute empirical correlation >=rho/2 with a.
Otherwise take that many distinct functions, signed for
positive correlation, and average them to f. The true L2
norm squared is at most rho^2/64+eps by pairwise near
orthogonality. Thus (S) bounds the empirical mean of |f|
strictly below rho/2, contradicting its correlation with a.
For literal words a may be the exact average over **all**
ignored input addresses, so no independence of those bits
across rows or questions is needed.

## 2. Counting with the bank chosen after the table

Choose the H raw row strings independently uniformly. A
sampled bank is a sequence of m words, designated bits or
constants included. The number of such sequences is at
most 2^(8 m L log2(n+2)) eventually, by counting literal
gate choices. Fix a sample satisfying (S). For each such
sequence and each of the H named rows, its readings vector
is fixed, hence the chance that this raw row passes the
empirical rho/2 test is at most

    ceil(64/rho^2) 2^(-J) <= 2^(-J/2).

For any fixed subset of rows these events are independent.
Union over the sequences and at most H^b choices of b
rows, with b=ceil(64 m L log2(n+2)/J). Since log2 H=o(J),
the probability of even one sequence passing b rows is
o(1), uniformly over the sample satisfying (S).

Now for each full table admitting a bank with >=2b good
rows, first fix one such bank and 2b of its good rows,
**before** drawing the sample. In every such row the
sample mean of the z-averaged signed product has variance
<=1/m. Thus the probability it drops below rho/2 in
absolute value is at most 4/(m rho^2). Markov on the
number lost gives probability >=3/4 of retaining b rows
eventually. Intersect with (S) to obtain probability >=1/2.
This would imply at least half the probability mass of such
tables in the preceding sampled-bank event. Its o(1) bound
therefore proves the claim. The sample need not be fixed
for every table and bank simultaneously. Since m=O(J/rho^2),
the stated arbitrary-table scale follows.

The conclusion leaves open making decisive use of a
polynomial source or other cross-row compatibility. Neither
the single-frame count above nor the list count in the
[Q145 construction](bundle-codebook.md) bounds what is
achievable on that promised input class.
