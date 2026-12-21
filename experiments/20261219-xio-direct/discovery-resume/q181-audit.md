# Q181 Section 3: order, lift, and printed cost

21 December 2026 on 146675c with the direct drafts.
[Q181](../corrected-read.md), [visit module](visit-module.md),
[Q178](../span-noise.md), [contract](../plan.md).
**Verdict: no blocking error in Section 3.** This
is a forward proof check, not an all-input success
claim or a review of any computational premise.

## 1. Orientation

At each AND the left error is multiplied on the
right by Bits of the right argument, while the
right error is gated by the true left bit. This
gives (181.6) at every selected first-block power:
only the final unit column changes. NOT contributes
a sign, with the path ordered leaf to root. A
repeated input bit uses the **same scalar error
coordinate** in all its occurrences, hence the
sum over a, not independent occurrence variables.

One wording qualification: an earlier encrypted u
is relevant to the flag of v **only if** it lies
inside one of the selected left siblings. All
other entries C_a(u,v) are zero. Inside sibling i,
visiting u in the left-associated chain requires
the preceding siblings to be true and the internal
conditions down to u. These are exactly the original
conditions: the path to u follows the path to v
until turning left at sibling i. The later siblings
are right operands and impose no visit condition
on u. They do enter its matrix weight. This gives
strict upper triangularity with u the row, v the
column. An unconditional or empty list gives
the flag one with zero error. Arbitrary rebalancing
or copying NOT signs from above the selected
sibling would not be justified.

For integral w the right side of (181.7) is
the actual chosen integer lift; only the
coefficient-witness evaluation takes residues.
Multiplication by w and summing are legitimate
for signed w. In particular with one AND of
encrypted leaves, F(w)=w_1+a w_2 and the second
flag contributes the first leaf's low error times
w_2 to the coefficient of the **first** visit,
not the other way round.

## 2. Cancellation

Expanding T^b r_j selects b matrices and one R,
in exactly the order of (181.8), with product of
b+1 integer errors. Thus p=K only requires lists
through m=K, not K+1. For p=0 the subtractand
is zero. Over the integers,

    (I+T) sum_(b=0)^(p-1) (-T)^b = I - (-T)^p,

so the residual sign in (181.9) is correct.
At p=1 the residual is -F(T r_j); T^L is zero
also when L=1. The pth power itself is needed
only in generation and can have large entries.
When using (181.2), the u coefficients include
the same linear combination of all the subtracted
weights. A nonzero {-1,0,1} relation indexed by
**distinct** powers has integer signal with
absolute value in [1,q-1]. This statement does
not apply unchanged to a list with duplicated
signal powers. Combining different depths at
the same power requires checking the net signal.

The handoff to Section 2 uses exact equality with
Y t for a possibly large integral residual, then
the floor of m t. Its fractional part has entries
in [0,1), and its image under the binary Y is
integral by the certificate and bounded by w.
The use of the original top column on failure
is essential; the unverified corrected lift has
no such guarantee.

## 3. Size

With A=u0 m0 and L<=2^d1, the mth family uses
A^m ordered choices per j, including repeated
choices. The observed vector is d0+1 residues,
so m0 binary functions. Across two positions
the displayed upper bound

    2 m0 ell (1 + sum_(m=1)^K A^m)
       <= 2^(h/16+o(n))

includes the entire terminal and correction
banks. Indeed A^K<=2^(h/16) when A>=1, and
the factor K+1 is polynomial. The true L=0
case has no corrections. For the actual Q167
depth bound log(A+2)=O(n/log^6 n + log n),
so K=Omega(log^6 n) eventually, but that is
not a bound on L by K.

Both ordinary and flag ciphertext bits have
depth O((d1+1) log n). Each signed R or C entry
comes from a product on at most 2d1+1 levels,
of log height O(1+d1 log m0). A balanced tree
over these levels has O(log n) levels at
O(log n) depth each. For the subsequent
L-dimensional products, one output entry
uses L sums of polynomial-bit partial products
in the sense of a single sum over L indices.
Parallel triples and the final carry cost
O(log(L+1)+log n) depth, with log L extra
places sufficient for the index sum. Reducing
to the low ell bits after an operation is exact
for the printed vectors. There are O(log(K+1))
product levels, hence total o(n) depth. Over
the integers a chain adds only polynomially
many bits by the triangle inequality at each
factor and the polynomial value of K. The
explicit arrays and one linear solve have
polynomial bit cost in N. Q178's dense price
still fits; for this bank alone the literal
cost is even <=2^(23h/80+o(n)) using w^(23/5)
and the 2^o(n) bit bound.

The unproved task remains inducing a relation
with nonzero modular signal for each selected
side, with the requisite uniform total success.
