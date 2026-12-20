# Q46. A binary inner product per entry suffices

20 December 2026. **Author proof of a reduction. Open construction.**
Same [target](plan.md), conventions, padding, I,J,h,b,T, root layouts
and local paths as [Q45](row-transfer.md). This is an alternative to
Q45, not a way to use its unconstructed publisher. It reduces the
remaining comparisons to those for a single bit on two independent
private strings. With the ordinary NC0 generator premise from
[Q9 Section 2](common-affine.md), this bit is a function of a
**constant** number of selected private bits at each column. No
hidden matrix inversion, rejection indices, large group sampling,
or approximation of a group law occurs. The general construction
still needs a publication algorithm. The array and outer proofs
retain their independent inputs.

## 1. Local comparison to realize

Write d=50. Use column vectors over F2; e_i denotes a coordinate
vector. H takes a seed of length k=2^floor(b/2) to d J bits
viewed as vectors H(s)(j) of d bits. Use the uniformly specified
polynomial-stretch NC0 generator of Q9, with constant-many
compositions and truncation (seed length N^Omega(1), stretches
bounded polynomially in N). Each bit reads at most t0 seed bits
at public positions depending on j. Write eta for the ordinary
gap to uniform at the enlarged nonuniform size; Q9's hybrid gives
negligible eta in N. No further property of the generator is used.

A vector has its own independent uniform public column W of d J
bits and per row its own independent private uniform seed s and
bit a. Its value is

    v(j) = H(s)(j) + a W(j).                                      (46.1)

An outside vector may instead be a specified constant e_i. The
private slot B is as in Q45 on the live column address. Seek a
bounded publisher on two such vector descriptions u,v and B for

    f(j) = u(j)^T B(j) v(j),                                      (46.2)

one bit. This entire program has the same five-state whole-product
contract as one entry in Q45, including J^(1-gamma) letters for
some fixed gamma>0 up to poly(n) factors, with inputs j and the
two public vectors at j. In particular there is no requirement
to publish the other entries at the same time. Ordinary all-j
error p must be negligible in N, uniformly in the public bounds,
slot B and endpoint types. Always use fresh publisher coins.

For a changing vector take two independent seeds s,t and uniform
a, and specify a pointwise invertible linear operation D. Program

    a=0: W = H(t) + D H(s);
    a=1: W = H(s) + D^(-1) H(t).                                  (46.3)

Changing key (s,a) to (t,1-a) changes the vector to D times its
old value on every j. Compare whole programs in just these cases:

    right: v changes, D=g,       B=A  becomes A g;
    left:  u changes, D=g^(-T),  B=g  becomes 1.                   (46.4)

Here g=g^(-1) is one elementary transvection, constant or
literal-controlled, and the supports of A,g together have size
<=2. The other vector is ordinary, independent and fixed, or
an allowed constant. The tester gets both changing keys, both
slot tables, all public data and the other key if present.
The equalities in (46.4) are exact. Require negligible gap beta
in N for nonuniform poly(N) tests. This is a task, not a premise
on a cryptographic problem. A proof for the generated comparison
suffices; it need not cover all equal presentations of f.

The local function reads at most 2d t0 seed bits, two mode bits,
2d public bits, and a slot table on at most two address bits
at any one j. There is a short ordinary evaluation: look up
the needed seed bits by their public dependency indices, with
cost poly(n) k each, and combine a constant number of them.
Here one must **also** allow fixed public column controls for
the O(poly(n)) bits describing these indices and local truth
tables at j. They are identical across all rows, and cost O(J)
times poly(n) each when packed exactly as in Q45 Section 4.
The issuer may use these controls. This ordinary evaluation
does **not** prove the comparison of issued programs.

## 2. Rectangular link

At each inner boundary take w=d+n^2 independent vector columns of
one kind and w of a second kind. For a fixed row and j write X
for the d by w matrix of the first kind as columns and Y for the
w by d matrix of the second kind as **rows**. These families have
independent public columns and keys down to the individual vector;
each public column as usual is shared over the I rows. At the two
outside boundaries take X=Y=I_d with specified coordinate vectors.

For slot i=1,...,T publish all entries separately by (46.2) of

    E_i = Y_(i-1) B_i X_i.

Also publish at each inner boundary all entries separately of

    C_i = Y_i X_i.

These are the only publications. The latter is not a request for
a different primitive: use B=1 on independent vectors at the
same boundary. If X has full row rank and Y full column rank then
C has rank d. Pick a nonsingular d by d minor C[R,S] with fixed
ties. For coordinate inclusions L_R,L_S from d to w use

    K(C) = L_S (C[R,S])^(-1) L_R^T.

Since C[R,S] = Y[R,:] X[:,S] is invertible, both square factors
are invertible. Therefore **X K(C) Y=I_d**. On a missing minor
take K=0. The ordered product

    E_1 K(C_1) E_2 ... K(C_(T-1)) E_T

is the desired matrix at full ranks. The cyclic order of the
indices matters; K is computed only from the published product.
For T=1 there is no correction.

All ranks hold simultaneously except with negligible probability.
For a fixed address and matrix, replace its w independent seed
outputs one at a time by uniform vectors, keeping each public
column. This costs <=w eta for the rank predicate. A fixed nonzero
binary d-vector annihilates all w uniform vectors with probability
2^(-w), so the failure bound per matrix is

    r <= w eta + (2^d - 1) 2^(-w).

This is just a use of the ordinary black-box comparison, not a
claim of statistical uniformity of entire seeded arrays. Sum over
at most 2 I J T matrices. No independence over addresses is needed.

## 3. Entire publication under a move

Fix one row and a move (A,g) -> (A g,1) at boundary i. We intend
to set X_i' = g X_i and Y_i' = Y_i g^(-1). The three affected
matrix values E_i,C_i,E_(i+1) remain identical. More precisely,
perform the following changes to individual publications:

1. For each column v of X_i, one at a time, change all its uses
   in E_i by the right rule A -> A g. Change all its uses in
   C_i by the **same right rule** with A=1, hence 1 -> g.
2. Now every entry of C_i is being issued with private slot g.
   For each row u^T of Y_i, one at a time, change all its uses
   in C_i and E_(i+1) by the left rule g -> 1.

The resulting ordinary instructions use the new two slots and
the usual identity slots for C_i. Different entries can have
different private B during these hybrids; this is precisely why
the one-bit contract suffices.

For one vector, program its W by (46.3) at cost eta. Given a
uniform or seeded challenge in place of H(t), no part of the old
publication needs t; both maps of a uniform challenge are
bijections even given s,a. Generate the same full context across
all rows using this W. Change at most 2w affected bit programs
individually at cost beta each, using the supplied keys to
regenerate the other publications with their own fresh coins.
Every partner vector in such a comparison is ordinary or constant:
after the last change of each vector we immediately restore
ordinary W, this time using a challenge in place of H(s) at cost
eta. The new key has the right law. The intermediate stages never
require two programmed public columns simultaneously. This gives
cost <=2w (2 eta + 2w beta) per move including the extra C_i.
All column bits are fair, with no rounding loss.

## 4. Costs

There are <=2 I T w^2 programs. Apply Q45's packing independently
per entry, including the fixed public column controls of Section 1.
The choice of a first invertible minor is a Boolean formula of
poly(n) size and O(log n) fan-in-two depth: enumerate the
w^O(d) candidates, using constant d, prefix OR and fixed finite
inversion tables. Obey the product order using matrices of size
**d** above these selectors: at each boundary independently insert
L_S, the d by d inverse and L_R^T. Each E between two such maps
uses only a selected d by d submatrix. Set one zero factor for
a missing minor. Thus the depth above entries is
O(log n + log(T+1))=o(n), not O(log n log(T+1)). The resulting
scalar length before padding is 2^(h-gamma b+o(n)). All verification
and contextual regeneration fit poly(N). Use Q45's exact verification
and fallback. For a single call, one sufficient complete gap bound is

    2^(h+o(n)) 2w (2 eta + 2w beta)
          + 4 I T w^2 p + 4 I J T r.

The ranks are charged **only at the two ordinary endpoints**.
Ordinary errors and all polynomial enlargements are uniform in
the external scalar address range. Repetition and the remaining
handoffs work as in Q45.

**Status.** The proof removes the need to issue an inverse of a
secret mask or a whole tuple of correlated entries as the missing
local algorithm. It does not derive (46.4) from generator security.
In particular, although the two evaluations in each transition
agree bitwise, their selected seed bits and formulas need not agree.
No construction at the required beta and length is claimed.
