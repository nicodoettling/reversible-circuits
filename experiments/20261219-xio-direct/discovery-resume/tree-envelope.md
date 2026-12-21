# Arbitrary columns by a tree of enlarged kernels

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](tree-envelope-checkpoint.md), [opposite
flags](tile-morphisms.md), [Q159](../balanced-quotient.md)
Section 2, [Q160](../fair-tiles.md) Section 4.
**Proved forward identity with a width-dependent price.**
The dictionary may be arbitrary; no alignment hypothesis
is used for correctness. The price bound gives a regime
of short issuance, not the full Q160 parameters.

## 1. Statement

Over F2 let M=m W^2 and W=2^L. Each call receives
one list of products E_t=A_t B_t^tr with W by R
factors, t=1,...,m. Take arbitrary global columns
D_1,...,D_e of length M and one arbitrary length-M
batch column U. Put H=[D | U]. Use the same P_H as
Q159: linear, killing im H, with v+P_H(v) in im H.
In particular write

    P_H(E) = E + D a(E) + U b(E),       b(E) in F2.            (1)

The desired read is Y=P_H(E). For an original supplied
representation H a+E one can instead ask to read that
exact value Y; the same proof works. Only one such
representation is ever supplied. Compare any two
calls with the same Y. There is no need to know how
their coefficients or factors are related.

For each tile and row x let

    K_(t,x)=span { D_i[t,x,:] : 1<=i<=e }  inside F2^W,
    d >= max_(t,x) dim K_(t,x).

Use any fixed d<=W satisfying the bound, e.g. min(e,W).
The following is a bounded deterministic publisher with
**identical full strings** for the compared calls. In
the five-state option convention, it uses at most

    poly(n) (M/W) [ R(1+d) + d + 1 ]                          (2)

global options and **one** batch control U up to fixed
copies. This includes the conversion back to Y. Here
L,log M=O(n), N=2^n, all input dimensions poly(N).
Treat the original public D as given; if it is also
charged separately add e global columns. All added
global columns are functions only of D, not of U or
of any supplied list. Additional controls are charged
as length-M columns, not as free auxiliary tables.
Only the projection in (1) is needed in private work;
no dense P_H is included as a reader operation.

## 2. Why a tree

Enlarge im D to K, the space of independent changes
of each (t,x) row inside K_(t,x). This costs at most
m W d linear coefficients. But simply reducing each
row modulo its own span applies different right maps
to different rows, so a rank-R product need not stay
rank R. The tree avoids paying for a full matrix of
these separately changed rows.

Form d public global columns G_j by putting in row
(t,x) the jth member of a fixed ordered basis of
K_(t,x), padded by zero. Choose first independent
generators. Drop t in the next definitions. Take the
complete dyadic tree on the W row indices. For node
C let K_C be the sum of K_x for x in C. Take any
fixed public linear projection Q_C onto K_C acting
on row vectors, identity on K_C. Implement these by
ordered elimination in private work. No compatibility
of the complementary spaces is necessary.

Define a linear list Z(E) of rectangular matrices
as follows. At the root include

    Z_root(E) = E (I+Q_root),                W by W.           (3)

For each child C of a node P take the |C| rows of

    E[C,:] (Q_P + Q_C).                                       (4)

They lie in K_P. Express each row by the same fixed
linear section into the |P| d generators G_j[z,:]
for z in P and j<=d. The matrix of these coefficients
is Z_C(E) of size |C| by |P| d. Use zero coordinates
on all discarded dependencies. Zero spaces, repeated
rows and d=0 are allowed.

Three simultaneous properties are essential:

1. Every matrix has rank <=R on a supplied product.
   Each operation restricts rows and applies a single
   linear map to all remaining rows. For example (4)
   and its generator conversion are computed directly
   by transforming the right factor and restricting
   the left factor.
2. The list kills K. For a row change in K_x, every
   projection along its ancestor path fixes the change,
   so both occurrences in each difference cancel.
3. There is a public synthesis S: expand the generator
   rows and sum along each path including its root.
   Telescoping gives

       S Z(E)[x,:] = E[x,:] (I+Q_{x}),                       (5)

   where Q_{x} denotes the single-leaf projection.
   In particular E+S Z(E) belongs to K. This proves
   ker Z=K, not merely one inclusion.

The morphism in the earlier tile note took a sum on
fixed spaces. Here its replacement is a **list**
whose synthesis is short because each level uses
parent generators only once per child. A single
fixed-size strip would instead send a W-column
right factor on every strip or enlarge even the
correction coefficients to a whole strip span.

## 3. One arbitrary batch column without readdressing it

The enlargement K did not include U. Use this rule:

* Form the list Z(Y). If every component has rank
  <=R, use this list.
* Otherwise use Z(E), formed on the supplied factors.

Call the chosen list F. The decision is common because
Y is common. On the first branch F is common. On the
second branch, suppose two allowed calls have different
b in (1). Then

    Z(Y) = Z(E) + b(E) Z(U)
         = Z(E') + b(E') Z(U).

One of these two b's is zero. Its supplied factors
certify the bound for **every** component of Z(Y),
contradicting the branch. Thus b agrees and Z(E)
agrees. Equivalently, on the second branch every
allowed representation has b=1. The proof uses
only that the coefficient is a **single binary bit**.
There is no need to find an alternative representation
or to decide which changes are actually realizable.

As a result F is always common and has the advertised
ranks. Print ordered, zero-padded factors of F: take
first independent columns and their coordinate rows
with unused slots zero. These are new factors of the
common transformed rectangles. No private coordinates
are sought or identified. In particular the first
branch uses only a linear transformation of the given
representation and the public columns, not a procedure
for producing the missing inputs of a second call.

For the conversion, let b*=0 on the first branch and
1 on the second. By (1) and (5),

    Y + S F + b* U  belongs to K.                              (6)

Take the coordinates gamma[t,x,j] of this **common**
element in the padded row bases G_j. Print gamma and
b*. Read

    S F[t,x,y] + sum_j gamma[t,x,j] G_j[t,x,y]
               + b* U[t,x,y].                                 (7)

This is Y exactly, even for dependent H and U=0. No
original coefficient, selector of an input list, or
intermediate data used to choose the factors is
printed. In particular one must **not** substitute
b(E) for b* in (7). The proof is pointwise for all
supplied lists; randomness and independence are not
required. All elimination, multiplication and fixed
padding are bounded polynomial in N and input sizes.

## 4. Literal costs

At each split level the sum of child heights is W.
The sum of their generator widths is 2 W d, because
each parent is used twice. Thus a sufficient bit
budget for the printed data before read copies is

    m [ 2 W R + L R (W+2 W d) + W d ] + 1.                    (8)

This is not a bound obtained by ignoring the cost
of multiplying a coefficient row by a dense basis.
For clarity, at a fixed level and rank slot use
the product of the selected left bit and the sum

    sum_(z in P(x), j<=d) V[C(x),z,j] G_j[t,z,y],              (9)

with V the right-factor data at that level, tile
and slot, C(x) the child on the path and P(x) its
parent. A scan over (t,C,z,j) with z in the parent
of C gates the stored bit by tile equality, x in C,
and the single global column

    G_(z,j)'[t,x,y]=G_j[t,z,y].

These are W d public readdressings in total; even
counting a literal occurrence per scan option takes
only 2 m W d per level per rank. There is no loop
over y within the scan. The left scan costs m W,
the root uses the usual two scans by (t,x),(t,y),
and the gamma term in (7) takes m W d options.
Include the original d padded G_j's. The one term in
U uses U itself, never G-like readdressings of U.
The levels are summed in parallel by XOR, **not**
evaluated by following a depth-L sequence of nested
products. With dyadic prefix and index tests of
price poly(n), the bounded nesting of AND and XOR
therefore has the usual constant-copy five-state
implementation of [bilinear bottom Section 7](
../constructive-resume/bilinear-bottom.md). This
proves (2) with fixed structure on all tapes.

## 5. Price regime and first gap

In the dimensions of Q160 put R=T(R2+2h0), h0=n^2.
This is a deterministic upper bound, since switch
bits may be multiplied into the given left factors.
Take W=2^floor(b/64), T=2^floor(b/65536). For
example **every** D with e<=W/T^3, of any column
contents, and **every** U fit o(M/T) global cost
and O(1) batch controls. Indeed (2) is then at most
poly(n) M/T^2, which is o(M/T). More generally
d<=W/T^2 gives poly(n) M/T. Arbitrarily many global
columns subject to the same effective row bound and
the global input budget work too, even if different
bases are needed at every row. There is no assumption
of a tilewise dictionary shift in the input equality.

For the full e=2 k_b, k_b=2^(2 floor(b/8)), these
bounds **do not** give the desired price. A row can
have d=W. Indeed when every K_x is the whole row
space the tree is zero and (6) alone may cost M
bits. The needed next step is a smaller enlargement
that keeps shared coefficients across many rows or
tiles while preserving cheaply factored common
rectangles. The single-U step already works for any
such linear list annihilating D, with synthesis
modulo a cheap correction space, and the same
componentwise rank bounds. This result is neither
a Q160 solution at the stated width nor a general
comparison B construction.

## 6. Many columns with two-sided common directions

The raw row width can be reduced **before** the tree.
Choose public spaces A_t,B_t of dimensions <=p,q in
the left and right W-spaces per tile. The choices must
be common functions of D only. Let L_t,R_t be projections
with these kernels, and use the tilewise map

    J(E)_t = L_t E_t R_t^tr.

Compute the row widths on J(D_i), not D_i, and use
the list Z J in place of Z. On supplied arguments J
transforms the two factors separately without increasing
rank. The single-U proof is unchanged. For the common
conversion apply (5) with J(Y+b*U). The full correction
is a sum of the row-basis correction from that application
and a term in ker J because J^2=J. The latter is a sum
of matrices with columns in A_t and matrices with rows
in B_t: write

    X + L_t X R_t^tr = (I+L_t) X + L_t X (I+R_t)^tr.

In the first term expand columns in the A_t basis,
in the second expand rows in the B_t basis. Use this
on the common X=(Y+b*U)_t. This adds at most
m W (p+q) coefficient bits. A global M-bit control
per padded basis vector reads its entry on (t,x) or
(t,y), and a scan on the opposite index reads the
coefficient. The added price is poly(n) (M/W)(p+q),
**without** an R multiplier. No such change of basis
is ever applied by the reader to a batch column.

For example a dictionary may include all W column
stripes and all W row stripes repeated simultaneously
on every tile, and any number of additional columns
in the sum of those two spaces with arbitrary independent
coefficients per tile. Every individual row and column
span is full. Taking A_t and B_t each spanned by the
all-ones vector removes all those columns, with p=q=1.
One can add W/T^3 arbitrary full columns (round down)
and globally recombine the columns without affecting
the bound. Thus even e=2k_b is possible for some
full-row-width dictionaries. More generally
p+q<=W/T and the residual d<=W/T^2 suffice at the
poly(n) M/T price. These are checkable sufficient
conditions for specified common spaces, not a claim
for the unstructured law of D in Q160.
