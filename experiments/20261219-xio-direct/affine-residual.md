# Q93. A different choice in every row, with a shared residual

20 December 2026. **Author proof, unconditional on a restricted
class.** [December B](plan.md). This is also a way of paying for
a correction in [the phase construction](phase-contrasts.md).
No cryptographic assumption, fitted models, or independent choice
of a low-rank decomposition for each input spelling is required.

Given just a bit table, we can allow exponentially many choices
in each row and an *unknown common residual space*. The choices
need not be identified. We combine the idea of growing a common
space in the [rooted review, Section 2](review-q9-q11/rooted.md)
with an affine membership test. Here the actual offset of each
space is the truth row to be compiled, not a set of labelings
or a promised list of points in a common space.

## 1. Simultaneous affine choices

All spaces in this section are over F2. Let f_i be J-bit rows,
1<=i<=I. For each i there is one reference row b_i and a list
d_it of k_i other J-bit rows. Write V_i for their span and
a_i=f_i+b_i. Consider the minimum

    r = min rank of the rows (a_i+v_i)_i,       v_i in V_i.      (93.1)

A list of k_i+1 predictors suffices as input: use its first
as b_i and differences from it as d_it. Now (93.1) is no larger
than the minimum over choosing just one predictor in each list.
Nothing requires the best choices to have a short description
as a function of i. Let

    G(s) = max_{|D|<=s} dim sum_{i in D} V_i.

**Lemma.** In deterministic polynomial time in the explicit data,
one can produce coefficients on the supplied d_it and a binary
factorization of the resulting residual of rank at most

    min(I,J,r+G(r)) <= min(I,J,(1+max_i dim V_i) r).            (93.2)

No numerical r, G or witness is needed. The bound also holds
with any upper bound on r on the right. It can be sharper to
use the sum of the r largest individual dimensions, or a common
space of dimension u plus k extra directions per row, which
gives G(r)<=u+k r.

Start with U=0. When a_i is outside U+V_i, take the first such
i, and enlarge U to U+V_i+span(a_i). At termination write each
a_i as u_i+v_i in U+V_i, using first pivots and zero free
coordinates in the displayed order. Use the resulting coefficients
of v_i and factor the rows u_i by the same rule.

For the proof only, fix any witnessing space W of dimension r
meeting each a_i+V_i. At an enlargement, a point of W in that
coset is in the new U and outside the old U. Thus dim(U intersect W)
increases strictly. There are at most r enlargements, never twice
at the same row. The total dimension added by their a_i is at
most r; the rest is at most G(r). The selected u_i lie in the
final U. This proves (93.2), including zero lists, r=0, repeated
vectors and the case U is all of F2^J. Ordinary elimination
achieves the claimed time. This is not a minimum-rank algorithm.

The bound suffices even if e rows make no promise at all: increase
the witnessing r by e. Arbitrary columns confined to a common set
of s positions cost at most s additional dimensions. This does
not charge an arbitrary scattered error by its maximum row weight.

## 2. Literal cost and a useful public library

Use h input bits, I=2^floor(h/2), J=2^ceil(h/2). Whole five-state
products act rightmost first and equal the identity or the same
specified 5-cycle on all five states. Assume common lists padded
to k and let L0,...,Lk be the actual lengths of the given public
programs for b_i(j), d_i1(j),...,d_ik(j) on the *pair* i,j.
They can depend on the table through bounded deterministic public
preprocessing. In particular supplying arbitrary long tables with
no such price is not free.

Let R be the actual residual rank returned above. There is a
deterministic bit program for f of price at most

    poly(h+1) [1+sum_t L_t + k I + R(I+J)].                    (93.3)

Read each coefficient by a row scan, AND it with its d_it(j),
and XOR these products with b_i(j). Add R products of one row
and one column scan for the residual. Each scan is a concatenation
over the true addresses, using equality tests by balanced trees.
For long XOR convert all true 5-cycles to the same fixed double
transposition, concatenate, and convert the parity back, using
the constant whole-product tests of [Q9 Section 6](common-affine.md)
and [array Section 4](binary-route/array.md). No branching on
a private evaluation occurs at generation. This counts every
instruction, copy and inverse. A single AND and the conversions
cost constant multiples, not a depth multiplied by log R.

**Example.** Supply a public query W(i,j) of c bits, each with a
poly(h)-length program, and a public base b. Suppose

    f(i,j) = b_i(j) + g_i(W(i,j)) + sum_{l=1}^r p_l(i) q_l(j)  (93.4)

for arbitrary g_i,p_l,q_l, none given. Use the 2^c equality
predicates on W. The program price, besides b, is at most

    poly(h) (1+r) 2^c (I+J).                                   (93.5)

A different argument is needed for an arbitrary row lookup
inside W: evaluating a lookup a polynomial number of times
costs poly(h) I, still allowed per equality predicate. For
example arbitrary affine maps j -> B_i j+z_i chosen by a
deterministic public table rule are allowed. The same proof
applies to a sum of several such terms: use the **sum**, not
the product, of the numbers of bins. Neither the rows nor
the selected bins have to be disjoint.

The residual need not have low rank before making the choices.
For h=2a and W(i,j)=1[i=j], the equality matrix has full rank
I, but its corrected rank is zero. More generally the matrix
diag(s_i)+P Q has rank at least wt(s)-r for arbitrary s and a
rank-r perturbation. Neither s nor the factors of P Q are needed.
This example illustrates the distinction from factoring f; it
is not an assertion that equality itself is a difficult function.

## 3. From scalar bits to positive reversible words

Use [Q32 Sections 1-4](fixed-subcubes.md) and its [internal
review](review-q9-q11/cylinders.md), not the separate array
security assumption. The following constants give a specific
unconditional application. Fix rational 0<theta<1/2, z=floor(n/3),
eta=theta/4. Use the first z live bits in each direction for
simplicity. Form the table P of the supplied n-wire positive
NOT/CNOT/Toffoli word of length <=s(n), and P^(-1), by enumeration.
For every coset and output bit in both directions consider (93.4)
on h=z live bits. Use b of length <=poly(n) 2^((1-theta)z) and
the above W price including the row-lookup variant. Require

    2^c (1+r) <= 2^((1/2-theta)z).                              (93.6)

The public b,W rules may depend on the bit, direction and
coset. It suffices to enumerate a poly(N,s) menu from P alone
and take the first shortest result on each bit, with fixed ties.
The same is true of the general (93.3) price <=poly(n)
2^((1-theta)z). Neither a successful menu index nor a witnessing
decomposition is an extra input. One may use the sum criterion
below instead of a uniform bound, which permits literal slices.

By (93.3)-(93.6) the sum of lengths plus number of programs per
direction is at most poly(n) 2^(n-theta z), within Q32 (32.1).
Indeed z<=(1/2-eta)n and theta z>=eta n eventually. Thus on
qualifying inputs the Q32 compilation yields the same positive
word of length 2^floor((1-eta/64)n) on the original n wires for
every spelling, even with unequal original lengths. Computation
and the checks of programs and of the final permutation are
bounded poly(N,s); rightmost acts first. Exact action holds on
every input and tape. Since the result is a deterministic
function of P, the gap is zero for every number of fresh calls
given both inputs. Use Q32's common finite convention; if a
price or verification check fails, the public length fallback
can preserve action but carries no comparison claim outside
the class. The same reasoning works if the sum bound, not
(93.6), holds directly.

## 4. What to try to prove

The useful new freedom is to choose a *linear combination* from
a different list at each row, and to pay for a shared unknown
residual only after these choices. It is the **existence** of
one good assignment that matters. Merely relaxing the comparison
for a private heuristic that tries to find that assignment would
not have justified issuing identically distributed words.

This does not prove (93.6) for arbitrary polynomial-size input
circuits. Nor may the menu depend on a private spelling unless
one supplies a joint comparison of the whole rule. The next
[construction](phase-contrasts.md) provides a concrete way to
build the lists from numerical publications and to bound the
residual using only arithmetic at the honest endpoints.
