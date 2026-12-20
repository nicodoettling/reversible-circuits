# Q90. A plaintext reader with a noisy row selector

20 December 2026. **Exact scalar functionality; partial proof of
comparison only.** [December B](plan.md), with the input and length
conventions of [Q29](shift-bit.md), [array](binary-route/array.md).
No group elements. This is a different issuer, not a way of reading
the group outputs of [Q89](two-column-shift.md). In particular
there is no use of DDH, SEI, or group operations here.

What is new is that the row selection need not be exact. Its noise
can be absorbed entirely at the row end. This gives a direct
five-state bit program in the honest experiment; selecting a row
of that program costs only an ordinary matrix comparison. A second,
independent calculation gives a spelling comparison with one extra
rank-one term in the column table. **These statements have different
endpoints.** The gap between them has not been closed. No comparison
of related input and output experiments is taken as a premise.

## 1. Two precisions

Fix h between n/4 and n-3, I=2^floor(h/2), J=2^ceil(h/2),
N=2^n, and the common padded scalar formulas of Q29 Section 2.
Use its raw transcript P alone. In particular P includes the
unencoded labels. Write ell=2 ceil(n^4/2), p=2^ell and d=n^C,
with C sufficiently large as in that proof. Use the numerical
values

    T_i(j) = U_i(j),        A_j = v_j,        X_i = alpha_i.

Use **standard representatives** modulo p. P determines T,A, and
generation knows X. The formula induction gives, for some integers
e_ij,

    T_i(j) = X_i A_j + (p/2) f(i,j) + e_ij    mod p,              (90.1)
    |e_ij| <= E0 = 2^(2 n^2) eventually.

The raw P without X admits an arbitrary one-row change at cost
b_raw given by Q29 (29.3), even with other rows regenerated on
the supplied common matrices. That change is made **only** at
the end of Section 4. In the earlier changes every X is known.
Here and below the fractional representatives of the bit centers
are integers; all moduli are powers of two.

Introduce a separate ring of modulus Q=2^(4 ell), with

    M=Q/p,    D=2^(2 ell),    F=2^(3 ell),
    B=2^(n^2),                H=2^(4 n^2).

Thus F=M is allowed: the final ring has another factor p of room.
All further identities use Q unless indicated otherwise. Multiply
(90.1) by M to embed it additively: a discarded multiple of p
becomes a multiple of Q. No multiplicative ring embedding is used.
Multiplication by A_j below uses the *small representatives*, not
the scaled ones. A W-box means the integers [-W/2,W/2) uniformly.

Use ordinary decision LWE also at modulus Q and dimension d with
the parameters of [array Section 2](binary-route/array.md) at
this modulus, width d and m0=(d+1)4 ell+4n^2 samples. This is an
explicit additional modulus choice, not a theorem transferring
security between moduli. For I samples with B-box errors write

    b_sel = eps_d(Q) + I 2^(-2n^2) + 10 m0 exp(-pi n^4/2)
                          + I m0 d n^2 / B.

Indeed multiply the supplied matrix and vector on the right by
m0 by I independent fair bits and add fresh B-box entries to the
vector. In the real branch remove the old projected error at the
last two charges, then replace the projected matrix by uniform.
For the uniform branch use the stacked matrix with d+1 rows.
Each binary projection estimate costs at most I 2^(-2n^2)/2
by the unit difference coordinate of distinct binary vectors.
The ordinary terms are at enlarged nonuniform poly(N) sizes
including the whole generated context. Negligibility in N of
these ordinary terms is required for the comparisons actually
proved below. There is no hardness assessment.

## 2. Actual output and functionality

Use k=(d+1)4 ell and G the (d+1) by k block powers-of-two
matrix. Sample independent uniform rows w_i=(a_i,y_i) over Q
with d+1 entries. Let Z_i be the k-bit row with Z_i G^T=w_i.
Draw an independent uniform k by d matrix S, independent d-rows
D_i of D-boxes, and k-columns F_j of F-boxes. Print

    P,      Z_i,      R_i=M X_i - Z_i S + D_i,
                       C_j=S A_j + F_j.                          (90.2)

The schedule does not depend on a pivot. Neither S nor X nor
any separate noise values are given out. Compute in plaintext

    b_ij = M T_i(j) - R_i A_j - Z_i C_j
         = (Q/2) f(i,j) + M e_ij - D_i A_j - Z_i F_j.             (90.3)

Read one on [Q/4,3Q/4) in standard residues and zero elsewhere.
The error has an integer lift bounded by

    M E0 + d D p + k F < Q/4

eventually, on **all tapes and at all addresses**. The term
d D p is why representatives and the second precision matter.
The formula is defined also on zero data, on repeated rows and
at wraps of (90.1). All draws outside the proof use fair bits
exactly. Public padding and the direct scalar fallback suffice
for the finite range where the displayed margin is not met.

The extra bits are O((I+J) poly(n)). Above individual address
lookups the arithmetic costs bounded fan-in depth o(n): Q29's
raw operations have this depth, and products, sums and truncation
of polynomially many polynomial-bit numbers take O(log^2 n)
depth by parallel partial products and balanced addition. Test
the interval by the leading two bits. Unfold above the lookups,
use the whole-product five-state construction of Q29 Section 1
with the same constant 5-cycle, identity at zero, and implement
each bit lookup by mutually exclusive equality tests. Each costs
poly(n)(I+J) letters and the number of copies is 2^o(n). This
gives 2^(h/2+o(n)) letters eventually, poly(N) bounded generation.
Only the final known program, not any issuer tapes, is needed.
A comparison of all records would transfer by deterministic
postprocessing. No such conclusion for (90.2) is asserted.

## 3. Selecting one row

Fix a. In (90.2) draw a common uniform d-column t, all a_i
uniform independently and independent B-box scalars eta_i. Set

    y_i = a_i t + eta_i - M 1[i=a],      u=G^T (t;-1).
    Z_i u = M 1[i=a] - eta_i.                                   (90.4)

This changes the **whole record** by at most b_sel. Use the
ordinary comparison for the a_i and unshifted responses, subtract
the known vector and bit-decompose. Everything else in (90.2)
uses sampled S and fresh coins and already known source data.
In particular no part of C_j here needs t. The tag is numerical:
there is no encoding in a group and no equality constraint on
the errors at the other rows. Call the resulting law L_a.

## 4. What a further column translation would give

Consider a different law L_a^+ obtained by sampling independent
H-boxes h_j and D-boxes l_j and using

    r_j = h_j + p l_j,     C_j = S A_j + u r_j + F_j.             (90.5)

There is no publication of r. At every address the additional
term of (90.3) has lift bounded by (M+B) H + B p D, by
(90.4) and M p=Q. Even this augmented law reads
the correct bit on every tape eventually.
The same is true of L_a, in which no such term occurs.

**Proved comparison for L_a^+.** Change the spelling of row a
only, preserving its truth row. All other rows can have arbitrary
fixed spellings in both distributions. The cost is at most

    b_raw + 2 (I d B p/D + J (E0/H + (d p+3)/D)).                (90.6)

To prove this, restart with the numerical variables of (90.4).
For an independent uniform S0 let S=S0+u X_a. This is an exact
reindexing even given all raw data, their private coins, tags
and u. Inspect both printed blocks:

    R_i = M 1[i!=a] X_i - Z_i S0 + eta_i X_a + D_i,
    C_j = S0 A_j + u (X_a A_j + r_j) + F_j.                       (90.7)

In R remove the terms eta_i X_a by translating all D_i. The cost
is <=I d B p/D. There is no assumption that the coordinate
errors of the noisy selector vanish. For C use integers

    T_a(j) - (p/2) f(a,j) = X_a A_j + e_aj  mod p.

Multiplication by u does not annihilate p in general. Use the
integer difference

    T_a(j) - (p/2) f(a,j) - X_a A_j = e_aj + p c_j.

The chosen representatives give |c_j|<=d p+3. Translate h_j
by e_aj and l_j by c_j for each address. These two box costs
give the J term of (90.6) before any multiplication by u. One
must not give out either box separately. The modified procedure
has columns

    C'_j = S0 A_j + u (T_a(j) - (p/2) f(a,j) + r_j) + F_j.

It needs P, the common truth row, the known coins of the selector
and the other rows, and its own independent coins. It needs no
X_a. On the supplied P use the standard residue convention even
when (90.1) is no longer valid. Apply the raw comparison at cost
b_raw and reverse both translations on the new spelling. This
proves (90.6). No cancellation of a large carry was inferred
from agreement modulo p.

## 5. The remaining step and a proved subcase

For a fixed test and spelling let rho denote the **actual**
difference in its expected acceptance between L_a and L_a^+
in absolute value. No claim is made that rho is small. Summing
the proved estimates and the two unbounded terms gives, for
one row switch,

    2 b_sel + rho_left + rho_right
        + b_raw + 2 (I d B p/D + J (E0/H + (d p+3)/D)).          (90.8)

Thus the unproved step concerns changing just the columns,
not which circuit they describe. Everything inside rho has
the same spelling; neither t nor the private coefficients of
r are exposed. A proof must address the **complete** context
P,Z,R,C. In particular (90.4) only bounds the contraction of the
added matrix against Z. A box-translation argument on each F_j
would instead need to control u r_j itself. The ordinary
comparison of Section 3 does not supply u for (90.5). This is
a missing proof step, not a proposed additional assumption.

Here is a precise extent to which the missing column change can
be done unconditionally. Write A for the d by J matrix. Given
the numerical coins except S,D_i,F_j, take any d-row v over Q.
For the law with columns shifted by u v A, use S'=S+u v.
This gives the unshifted columns using S'. The row discrepancy
is exactly (M 1[i=a]-eta_i) v. Thus even a random v chosen
from the available coins costs at most

    sum_i ||(M 1[i=a]-eta_i) v||_(Q,1) / D                       (90.9)

in joint variation, averaged over those coins. The norm is the
sum of absolute centered residues. For example v=p b for b with
coordinates of magnitude <=2^(n^2) costs <=I d B p 2^(n^2)/D.
There is no J cost and no small factor required from u. This
proves an insertion for *correlated* column changes. It does
not represent the independent r from Section 4.

**A second exact extent: simultaneous selected rows.** For a
fixed public set of s rows one can implement (90.5) from the
outset for every one of them: in (90.4) take s independent
secret columns on the same a_i, one response per selected row
with its own negative M offset, and the corresponding gadget
for d+s coordinates. Each u_b has t_b at the top and -1 in
its own response slot before applying the gadget. Replace u r
by the sum over b of u_b r_b with fresh private boxes. This
is an actual, bounded issuer independent of which selected
spelling may later be changed. Each selected comparison uses
Section 4 with its own direction, leaving every other term
untouched. No b_sel or rho is needed. The honest additional lift
is at most M H + s B(H+p D), since there is at most one pivot
per row. The same asymptotic margin holds for s<=I, with
k=(d+s)4 ell. This proves comparison among spellings that differ
only on the specified rows; it does not allow choosing the set
*after* generating the record. At s=2^o(n) the short-program
price is unchanged. At s=I just storing the k by J numerical
columns in this construction already exceeds the target. So
this unconditional-in-the-column-step solution does not give a
uniform saving for all rows.

At the intended scale (90.2), obtaining a joint proof or changing
the issuer to avoid that step at subtable price remains necessary.
A complete raw one-row bound would telescope over I and over the
polynomial number of independent records with the same enlarged
test convention as Q89. The separate [array](binary-route/array.md)
and [physical](review-q9-q11/outer.md) proofs would still require
verification. There is no concluded comparison B sampler here.
