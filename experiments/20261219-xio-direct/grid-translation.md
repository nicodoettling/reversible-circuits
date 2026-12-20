# Q62. Cubic bits on a rectangular grid

20 December 2026. **Conditional reduction, author proof.** [December
B](plan.md), N=2^n, rightmost acts first. This gives another route to
SC of the [array handoff](binary-route/array.md). It does not supply
SC by itself. The one unresolved algorithm below is a construction
target, **not an assumption**. Compared with [Q48](xor-translation.md)
the new local operation does not encode a universal formula or even a
public circuit topology. Its private data are a single bit, at most
three independent pairs of vectors, and two more pairs for masks.
Only one pair is needed on the second side. Neither Boolean local
generators nor the linear translation from Q9 are required here.

## 1. One independent generator

Use n/4 <= h <= n-3, b=ceil(h/2), I=2^(h-b), J=2^b. Within the
J addresses j=(r,c) split the bits into floor(b/2) and ceil(b/2).
Write A,B for the two resulting dimensions. This grid is **inside
one row** of the I by J input array.

For this reduction use ordinary decisional Diffie-Hellman as a black
box. More precisely use efficiently sampled public cyclic groups with
generator g, prime order p >= 2^(n^2), unique poly(n)-bit encodings,
bounded poly(n) public operations and parameters. Write [x]=g^x.
Use the ordinary gap eta in comparing ([a],[b'],[a b']) with
([a],[b'],[d]) for independent uniform exponents a,b',d mod p and
the public parameters. Require eta negligible in N at every enlarged
nonuniform poly(N) size, with the indicated size scaling, not merely
inverse-polynomial in n security. This is a quantitative conditional
statement, not a choice or assessment of a concrete group.

A grid key X consists of A+B independently uniform exponents u_r,v_c.
Choose one public uniform binary hash vector rho of the encoding
length independently per grid instance (sharing between keys is fine).
Define

    R(X)_j = [u_r v_c],      D(X)_j = rho dot enc(R(X)_j) mod 2.

Comparing R to J independent uniform elements costs at most J eta.
Hybridize one cell at a time: use [a],[b'] for its row and column,
raise the appropriate one to the known other exponent on any
unreplaced incident cell, and use the third challenge at the cell.
Choose all other vectors' entries and replaced cells independently.
No grid key or side factor of this grid is released in this step.
For independent uniform group elements, the expected square of the
one-bit sign bias over rho is 1/p, by cancellation for distinct
encodings. Given rho these bits are independent. Thus the comparison
for D to J uniform bits, including the public rho, costs at most

    e = J eta + J/(2 sqrt(p)).                                     (62.1)

All bounds use the random public parameters. No conditioning on a
particular good group or hash is necessary. For bounded fair tapes
take ceil(log2 p)+2n^2 bits per sampled exponent and reduce mod p.
The aggregate change from ideal draws in any experiment is at most
poly(N) 2^(-2n^2); include this throughout, including in the bounded
simulations of the hybrids. All other comparisons below are on
ordinary draws unless explicitly programmed.

## 2. Two calls to compare

For fixed d in {0,1,2,3} and public q(j) either 1 or a single specified
address bit, consider a private bit z and independent keys
X_1,...,X_d,U,V,T. Define over F2

    Y_j = z q(j) product_i D(X_i)_j + D(U)_j + D(V)_j.

Empty product means 1. A type specifies d and q, **not z**. Public
parameters include the group, rho, type and one bit column W of length J.
The calls have two interfaces of the same public length:

    ordinary(W; z,X_1,...,X_d,U,V)  with desired reading Y,
    marked(W; T)                    with intended reading W + D(T).

The task is to construct a publisher with these two properties:

* **Reading.** For independent uniform W and keys on the ordinary
  side, each fixed j has error <=p0, for either fixed z. No correctness
  demand on marked calls.
* **Comparison.** Set W=Y+D(T) with the independent keys above.
  Given **all** those keys, z, W, parameters and type, require
  negligible-in-N gap beta between the complete ordinary and marked
  publications for either fixed z. The calls themselves receive only
  their indicated inputs. The two tables really do agree.

Use bounded poly(N) generation, length <=2^o(n) J^(1-gamma) for fixed
gamma>0, and the five-state letter and whole-product reading conventions
of Q48, including a common list of <=2^o(n) public columns per instance
computed from the public data alone. Allow bounded output on every
tape. Keep the error and comparison bounds uniform in the public
dimensions, d,q and address as applicable; the probability includes
fresh parameters. Full-table publication would give identical outputs
in the comparison, but has the wrong price. Equation (62.1) is **not**
a comparison in the presence of the keys and does not prove this task.

## 3. Factoring the private formula

Use the public binary formula and the perfectly decodable garbling of
[Q9 Sections 2-3](common-affine.md). Its private leaves are source
constants or bits of the fixed input row i; its public leaves are
individual j bits. Pad to E=2^o(n) garbled bit positions per j and
<=E raw coin positions per j. Generate each raw coin position over
the J addresses by its own independent D key. Within a row and
repetition use the same raw key wherever that coin occurs.

Each garbled bit is the XOR of a bounded number P of terms of the form

    z q(j) product_i D(X_i)_j,       d <= 3.                        (62.2)

Indeed for an internal gate the masked output bit y is the XOR of
a fixed two-input truth table evaluated on shifted child masks
and the parent mask. It has degree at most two. A payload bit is
S(0)+y(S(0)+S(1)), of degree at most three. The two incoming pad
halves contribute linearly. At a leaf replace y by a single source
or address bit plus a mask; its product with a payload contributes
at most one such coefficient. The clear root mask is linear.
Expand before substituting the source constants; replace repeated
variables inside a term by one occurrence. All chosen raw variables
of a term are then distinct. The list, types, order and padding are
public even when z=0. One can take P=128: there are at most seven
binary arguments per bit and <=2^7 squarefree monomials. Use z=0
for unused positions, d=0,q=1. Public constant coefficients are
allowed by taking the private bit equal to a constant.

Arrange the P terms at each bit position on a cycle. Give each
edge its own independent grid key and take the two incident keys
as U,V at a vertex. Adjacent vertices therefore share one pad.
XOR of all P values Y gives exactly the desired garbled bit on
every tape. Each vertex by itself has precisely the ordinary key
law conditional on the fixed source, despite the correlations
across records and slots.

## 4. Accuracy, hybrid and size

Use L=2n^2+1 repetitions. **Redraw the entire garbling**, all grid
keys, parameters and public W columns independently each time. Use
one common group and hash within a repetition and separate W for
each (bit position, vertex) shared across the I rows. All ordinary
keys are independent between rows. For each fixed (i,j) the chance
of even one wrong reading among the P E bits in one repetition is
<=P E p0. Require

    p0 <= 1/(4 P E).                                               (62.3)

Decode each garbling separately, then take majority of the final
answers. The error at a fixed (i,j) is exp(-Omega(n^2)); the union
bound over I J suffices. Majority before decoding would not work
for independently randomized garblings. Conversely one cannot
fix a single garbling and use a bound averaged over its grid keys.

Change one row i at a time between two equal source functions.
For one repetition of this row:

1. Program W=Y+D(T) for each vertex separately with an independent
   fresh T. Until the change of publisher, T occurs nowhere else.
   Given a challenge column, add Y and regenerate **every row**
   with the resulting W. The price is <=P E e.
2. Switch each ordinary publisher to its marked version at cost
   <=P E beta. The comparison includes all selected raw keys
   and both incident edge keys. Put these into their slots,
   use them in every other occurrence, and sample all remaining
   slots independently. The selected z is determined by the
   source. Compute the other programmed W's with fresh T's.
   This gives the exact comparison context, including the other
   rows that see the same public W. No conditioning on hashed
   values, verification, or successful outputs occurs.
3. No selected-row ordinary keys are now used except via the
   values Y in W. Replace every incident edge stream by uniform
   bits at both ends, at cost <=P E e. At each bit position
   the P resulting Y tables are uniform subject to one constraint
   on their XOR: the garbled table for that bit. Indeed the
   incidence map of a cycle has kernel the constant edge labels
   and image all even vertex vectors, independently at every j.
   Simulate the first P-1 tables uniformly and the last by this
   constraint, and form W as before.
4. Replace the raw coin streams, each in all its occurrences, by
   uniform columns for <=E e. There is now one independent Q9
   garbling at every j. Its joint law depends only on the correct
   output row. All selected-row publications, common preprocessing
   and other rows can be generated from this law. Reverse the path.

Across all rows and repetitions the one-call comparison costs at most

    2 I L E ((2P+1)e + P beta)
      + 2 I J exp(-Omega(n^2)) + poly(N) 2^(-2n^2).               (62.4)

This includes verifying the intended scalar everywhere and taking
the bounded short fallback on failure as in Q48. Charge failure
only on the two actual distributions. For polynomially many fresh
calls pay their multiplicity and regenerate the remaining calls.
All tests and reductions are bounded by poly(N) after full context
is included; every use of a generator challenge lacks its secret
key in the retained context.

By [Q45 Section 4](row-transfer.md) charge 2^o(n)(I+J) per letter
for joint table selection. XOR of P bits, decoding the formula
and majority together have bounded fan-in depth o(n), hence incur
2^o(n) physical copies. The scalar length is at most

    2^o(n) (I+J) J^(1-gamma) = 2^(h-gamma b+o(n)).

Every fixed final SC saving less than gamma/2 works. The distinct
ordinary terms and padding of the [array](binary-route/array.md)
and [outer](review-q9-q11/outer.md) reductions remain necessary.
No claim of a complete sampler or of any security test.

## 5. A single type is enough

In fact use a grid key with an extra independent uniform vector a
of b+1 bits, and replace D by

    D*(X,a)_j = D(X)_j + a dot (1,j).

Equation (62.1) is unchanged: independently add the affine column
to either challenge. Use D* everywhere. Only require the publication
problem for the **one** function

    Y = D*(X_1) D*(X_2) D*(X_3) + D*(U) + D*(V),                 (62.5)

where each argument denotes a whole augmented key. The five
ordinary keys and the single marked key are individually independent
in the comparison. Neither branch takes a source bit or a type.
To see sufficiency, the only d=3 terms of Section 3 come from
internal payloads and have coefficient 1. For a lower-degree
term fill each unused factor by the XOR of two dummy D* columns
with the same fresh base X. Use independent uniform a on the
first, and a plus the public affine coefficient vector for the
desired factor on the second. In the first unused slot this factor
is z q(j); in all others it is 1. Use distinct draws per slot.
The XOR in each pair is exactly the required factor. This also
implements zero, including any padding, using identical twins.

Distribute the product, using all 2^(3-d) choices, one per vertex;
take a fixed public total P' per bit by filling the original lists
to constant length using zero terms **before** expansion, or choose
the full list of all potential monomials of degrees 0 through 3
with the actual public wiring. For precision, for each bit reserve
128 slots; use the actual monomials of its public formula followed
by zero slots of d=0. Expand each slot as above. The number P' for
this bit is public, in [128,1024]; it need not be the same at
different bits. Use P=1024 for the bounds in Sections 3-4.

Within one expanded vertex there is at most one key from any
dummy pair and all five keys are independent uniform. To simulate
the context given these keys, recover the other member of each
selected pair simply by toggling its known affine vector. Supply
every repeated occurrence consistently. The offsets are fixed by
the source and public position. Once the cycle pads are replaced
and summed, dummy keys disappear algebraically, **before** the
raw coin comparison. No security property for correlated grid
keys is used. This yields (62.4) under the single task (62.5).
