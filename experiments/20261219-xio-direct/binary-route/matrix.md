# Q35 review and prefix projections for local comparison

20 December 2026. **Keep, partial.** [December B](../plan.md),
N=2^n, any fixed polynomial input bound, positive same-wire NCT,
rightmost acts first. This is the scalar comparison of
[Q35](../local-matrix.md), not a uniform fiber law. The local
construction below is unconditional and deterministic for a fixed
partition. No external premise is checked or added. The downstream
dependencies of [SC](array.md) are separate.

## 1. Review of Q35 Sections 1-3

**No blocking gap found.** I would make the following conventions
explicit, in particular the first two.

* Carry out the proof one level above (35.1), with bounded local
  equalities on a **combined** support of at most two positions.
  Invert a derivation by inverting the bounded equalities, not by
  treating the inverse of an individual move as another single move.
  The assertion about commuting single slots in Section 1 should
  retain this support restriction. Commuting arbitrary pairs of
  two-position slots is not needed. In the marker algebra two
  leaves see at most one position apiece; the distribution of D in
  (35.3) uses one position for D and one for the original leaf.
  Inverting, inserting, or deleting a single slot with its own
  inverse always fits.
* Reserve blanks on the **right** of each root. An isolated blank
  before a general slot is not by itself a workspace for expanding
  that slot. Keep every logical slot expanded into elementary
  letters between bounded equalities.
  First unpack the root right to left into the padded suffix:
  the processed suffix is stored at the far right and is all
  elementary, so slide each new expansion there. Pack all
  elementary letters to the left when finished. To implement one
  bounded equality, open a constant gap by moving only elementary
  letters, contract the old fragment to one slot and reverse the
  contraction for the new fragment. Both empty and identity
  fragments contract to a blank. Restore the packed elementary
  convention. Reverse the root unpacking at the end. Use a constant
  times maximum logical length plus constant slack. This costs
  O(layout length) per equality and at most quadratic length cost
  to unpack/repack a root. None of the logical slot delimiters
  have to be printed: they are bookkeeping for constructing a path.

**Marker induction.** At dyadic m the larger in a pair of positive
dyadic lengths of sum <=m is <=m/2. For the split, at most eight
channel names are forbidden. In the shared contraction it is only
the *contracted* index sets that have to be preserved: replacing
the free index of a boundary matrix by a new channel does not
change its numerical entries. This includes a half of length one
with a rectangular outer end. Smaller pair commutations therefore
apply even when an inherited end is doubled. In the base case the
cross terms vanish as full matrices (not necessarily off-diagonal
before the vanishing check). A repeated inverse commutation may
use a single forward commutation inside inverse-pair insertions:
e.g. to pass V through U^(-1), insert U U^(-1) on the other
side of V and commute the positive pair. No larger pair is needed.

The doubled-port argument does not require arity three: the
duplicated port is the new middle end of a half, previously single.
The other end can already have width two. With the wider coloring,
zero padding literally leaves each elementary block matrix at the
leaf unchanged after dropping the added zero indices. Opposite
halves commute because their middle indices differ and the two
outer ends are disjoint. Thus K_j K_k=I; using three different
indices gives K_j=K_k=K_l and the square relation by free
cancellations. For the left-sum identity the object that commutes
through [A,B] in the reordering step is **[A',B]**, after changing
its middle, not A in general. Make the pronoun explicit. Each
of the boundedly many half-pair comparisons has total edge length m.

For complexity, the pair recursion has depth <=2 log2 m and at
most O(m^4) nodes with the four subcalls. Each invokes only a
bounded number of lower-scale color comparisons; inversion at the
fragment level preserves their cost. Even a larger constant fanout
would be polynomial. The two same-scale rules run in order, and
the three-index and reordering arguments reuse only boundedly many
derivations. Thus a bound F(m) for the larger of logical moves and
peak space satisfies F(m) <= poly(m)(1+F(m/2)), after enlarging
the polynomial. This justifies the claimed quasi-polynomial bound.

**Guarded step.** For the two-color-region choice, each internal
junction is chosen once at its split; only its own interval's two
end labels can exclude colors. The auxiliary action on 2,3,4
commutes with a recolored expansion avoiding these channels, not
necessarily the original expansion. On recoloring back, distribute
the full D using inverse pairs. This transforms inverse letters as
well as positive letters. For t=1 no internal colors are needed.
Only the crossing leaf sees U without its inverse on the other
end, and its coefficient is zero when the bit disagrees. In the
induction on P, C(C^(-1)UC) converts to U(w_r)C with the order
as printed. Replacing the next outer letter before making this
change would not follow from (35.3). Constant letters need only
constant multiplication. The depth-first guard traversal holds
one sibling per ancestor, and the geometric tree size times the
per-node cost, including transport, is 2^(h+o(n)). All finite
preallocations can be increased to cover the same derivation for
small h>=1; a direct lookup instead handles just the scalar
conclusion. The interval for h is empty for very small n.

**Section 4 as now posted.** I get the same 3/h ideal bound.
The right block starts with g, so R'_i=g^(-1)R_i gives the same
two masked products in the indicated order, even at either extreme
internal cut. The no-cut event is independent of the live set.
Dropping irrelevant arguments and printing only canonical products
are essential. The reader pays 2^o(n) times lookup cost, not one
copy per distinct table; this fits the stated slack. The fair-bit
loss is negligible uniformly in h. Neither the path bound nor
independent repetition amplifies (35.5).

## 2. A deterministic extension for omitted-bit moves

Here is a different sufficient condition for **zero** complete-list
change at a cut. It is local to one column of one prefix. It does
not require the prefix, its inverse, the neighboring blocks, or
even any whole slot to have that column's structure.

Fix a common set of m=Omega(h) omitted bits w, freezing all other
bits y separately. Use any fixed partition into consecutive blocks
of <=b=max(1,floor(m/32)) slots. Let B_i be their products and
P_i=B_1 ... B_i the prefixes in displayed order. Work over F2.
Set d=floor(m/512) and take sufficiently large h. At each internal
cut and y use any prescribed dictionary C of q<=2^(m^(1/3))
tables on w, including 1. They must be common to both layouts
and constructible in bounded poly(N) time, for example from their
common full product. Dictionaries may differ across cuts and y.
The entries of C need no short readers. Write

    V_j = span { w^J C_l(w) : |J|<=j, 1<=l<=q }.

**Proved.** There is one deterministic exact issuer of length

    2^(h-m + H_2(1/4)m + o(h))                                    (M1)

or less, where H_2 denotes binary entropy. It gives identical
whole programs across a move (35.1) if any of the following hold:

1. The transfer is internal to a block.
2. The transfer at cut i is constant or reads only y.
3. The transfer at cut i is g=I+ell(w) E_(a,c), a!=c, with
   ell a literal. For every y, **the 50 entries of column a of
   P_i belong to V_(d-1)**. Here P_i is on the side with g at the
   start of the right block. The column is the same on both sides.

The simplest case C=(1) permits the transferred column to depend
on all omitted variables through arbitrary degree <=d-1 polynomials.
The other 49 columns can be completely arbitrary. For example even
a column involving the common scalar F(w) multiplied by an arbitrary
polynomial of degree <=d-1 is allowed by C=(1,F), regardless of
the degree of F. There is no requirement that the issuer supply a
reader for F at an intermediate stage.

### 2.1 Prefix coordinates

At each internal cut, reduce the 2500 entry tables of P_i modulo
V_d, using a fixed linear normal form on truth tables. Let H be
the canonical row-reduced basis of the span of their remainders,
of size r<=2500. Represent the prefix as a matrix of linear forms

    L_i(w,z,t) = sum_l A_l(w) z_l + sum_j D_j t_j,                (M2)

with deg A_l<=d, D_j constant, so that L_i(w,C(w),H(w))=P_i(w).
All decompositions use ordinary linear elimination on the finite
tables. Here z and t are **formal** bits, different at each cut.
Let K_i(w) be the space of z satisfying every equation

    sum_l p_l(w) z_l=0,    deg p_l<=d,    sum_l p_l C_l=0
                                             as a full table.    (M3)

Then C(w) belongs to K_i(w). Any two choices of coefficients in
(M2) with the same H agree on K_i(w) and all t: the D_j are unique
modulo V_d and remaining differences give (M3). In particular the
constant dictionary coordinate need not be imposed equal to one
on all formal solutions.

Under (35.1) only one prefix can change, to P'_i=P_i g.
In case 3 the added column ell P_i[:,a] lies in V_d, so every
remainder, H and D_j is literally unchanged. Use any degree d-1
expression for column a, multiply it by ell and add to column c.
On K_i(w) this gives

    L'_i(w,z,t) = L_i(w,z,t) g(w)                                 (M4)

for **every** t. Indeed the old expression for column a has zero
remainder and agrees with the low-degree expression there by
(M3). For a constant g (including after fixing y) the span of
remainders is preserved by invertibility, so H is unchanged;
ordinary constant column operations on all coefficients give (M4).
This argument never chooses low-degree expressions from one layout
to print on the other.

### 2.2 What is actually printed

Set L_0 and L_last both identically I, not the last prefix.
At each internal cut form det L_i. For each block form

    U_i = L_(i-1) B_i adj(L_i).                                    (M5)

Use the two incident sets of formal variables separately. These
are Boolean polynomials of degree <=50 in the combined formal
variables and degree <=D=50d+2b in w: a slot table has degree
at most two and the adjugate uses minors of order 49. Eventually
D<=m/4. The polynomials are only needed on assignments satisfying
the incident (M3)'s, with all t free. **Canonicalize each polynomial
on this domain**, not as a raw expression. Under (M4) all these
functions agree there. Indeed det g=1 and
adj(Lg)=g^(-1) adj(L) even for singular L, by the minors identity
(equivalently over a polynomial ring first, then specialize).
In (M5) one incident B acquires g on its right, the next loses g
on its left. This proves equality without a nonsingularity proviso.

Canonicalization is bounded poly(N): take the monomials through
the two degree bounds as candidate columns. For each w substitute
a fixed basis parametrization of the one or two spaces K_i(w),
leaving t free. Compare multilinear coefficients after Boolean
square reduction, through degree 50 in these parameters and t.
These are linear equality constraints on the candidate coefficients,
with at most 2^m (2q+5001)^O(50) rows per scalar polynomial.
Multilinear coefficients characterize Boolean functions by
successive evaluation at zero and one in each variable. Choose the
fixed elimination representative of the resulting coset; a solution
exists by (M5). Thus neither the bases H nor L_i are printed.

At run time obtain a spanning list for K_i(w) from the common
equations (M3), and append the free unit vectors on t. Enumerate
sums of at most 2500 of these list entries, with zeros allowed.
At least one gives det L_i=1: the linear image in 2500 matrix
entries contains P_i(w), and a basis of that image has <=2500
members of the spanning list's image. Select the first nonsingular
candidate by determinant tests. Use the same candidate at both
incident blocks. Evaluating (M5) now telescopes to the true ordered
product, since adj(L_i)=L_i^(-1) in this case. The reader uses only
canonical expressions and common controls. With C=(1) one can
instead simply set its formal coordinate to one and try all
2^r constant assignments to t, since H(w) is one of them.

### 2.3 Printed length and scope

Use [project Sections 1-2](project.md) for (M3): compress the rows
to <=(m+1)q preserving all pointwise spans by conditional expectations.
The resulting binary matrix has a kernel spanning list computable
in depth O(log^2((m+1)(q+1))) above its entries. Explicitly find
independent columns by ranks of all prefixes in parallel; mask
out the others. Express each dependent column in those independent
columns by testing span after deleting each chosen column. A tested
coefficient is one exactly when deletion loses membership. Attach
the dependent column's own unit vector to this expression to give
one kernel vector; return zero for the independent columns. This
uses only constantly many successive layers of the rank circuit.

All coefficient tables in w are polynomials through degree D.
Each can be printed as a whole-product parity of its monomials
for poly(m) 2^(H_2(1/4)m) letters by the parity rule used in
project. Above these coefficient readers, all evaluations, the
kernel computation, candidate selection and balanced final matrix
product take fan-in-two depth O(log^2((m+1)(q+1)) + log(layout
length+2))=o(h). In particular there are only (q+2501)^O(2500)
candidates per cut and bounded formal degree. Unfold by the
whole-product commutator rule at cost 2^o(h). Gate by equality
to the frozen y and concatenate the mutually exclusive cases.
This proves (M1) including repetitions. All formation, elimination,
unfolding and full verification costs are poly(N), with large
absolute constants. Pad at any strictly smaller fixed saving than
(1-H_2(1/4))m/h, uniformly over h, using the SC convention and
finite full lookups. The length here is for scalar programs, not
the final same-wire NCT conversion.

Using random cut offsets and random y-coordinate sets as in Q35,
the ideal local loss is at most the probability of a cut **and**
an omitted-bit move failing case 3 somewhere. Bounded fair-bit
sampling costs the same negligible adjustment as Q35. The fixed
version is already exact if all needed moves qualify. One can
choose **independently per cut** to use instead of P_i in (M2)
any invertible matrix Q_i(w) P_i(w) for a prescribed common
table Q_i, with no degree bound on Q_i. It still transforms on
the right by g and invertible choices still telescope. In
particular taking Q_i to be the inverse full product gives the
inverse suffix. The column criterion then concerns the chosen
frame. These choices must be fixed in common, not picked separately
after seeing a changed move. As a basic application, cuts within
floor((d-1)/2) slots of **either** endpoint can always be handled
for every g, using the nearer side and C=(1): each slot and its
inverse has degree <=2. The same issuer can use the general
criterion at the other cuts.

**Limits and boundary checks.** At r=0 the formal t list is empty;
at a singular candidate the determinant test skips it, while (M5)
is still well defined. With a single block the endpoint gauges are
both I. Merely putting the desired output into C gives no equation
for computing it. Only the existence of *some* true solution at
each cut is used; arbitrary invertible choices telescope. The proof
does not identify the prefixes of two arbitrary roots or assume a
degree bound on their entries. In particular a long partial product
inside D_0(P) in Section 3 of Q35 can still contribute a column
for which no low-degree representation from a common dictionary
is supplied. The remaining step is to arrange comparison paths
and common dictionaries covering those transfers (or bound the
total loss on uncovered moves). No negligible bound for all Q35
moves, or amplification by repetition, is established.
