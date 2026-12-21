# Coupled rank allocation by opposite flags

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](tile-morphisms-checkpoint.md), [bilinear
bottom (4a),(5)](../constructive-resume/bilinear-bottom.md).
**Unconditional forward identity on the morphisms below.
No claim for unrestricted dictionaries.** Binary arithmetic,
no assumption, no experiments. This is one algebraic step,
not the comparison B compiler.

## 1. Interface

Write V for the direct sum of m=M/W^2 binary W by W tile
spaces. H:F_2^d -> V is public. A call receives **one**
coefficient vector a and one list of factor pairs

    E_t = U_t V_t^tr,        U_t,V_t of shape W by R_t.

The value to read is H a+E. The bounds R_t are public,
including any zero bounds. A second possible call receives
b,F with the same bounds and H b+F=H a+E. Only this
identity is required, not separate identities at any
tiles or any relation on factor coordinates. In particular
we do not assume rank-preserving changes to each side
of each product. The output will be deterministic and
**identical** on these calls, including all coefficient
and factor bits, order and padding. No random basis or
group change is needed.

Partition tiles into public ordered chains. The following
notation refers to one chain of length q. Give linear
maps L_t:F_2^W -> A, D_t:F_2^W -> B, and put

    C_t=im L_t,             G_t=im D_t,
    C_1 subset ... subset C_q,
    G_1 superset ... superset G_q.

Equalities, singular maps, arbitrary public bases and
zero-dimensional spaces are allowed. The public morphism
for this chain is

    Pi(E)=sum_(t=1)^q L_t E_t D_t^tr in A tensor B.             (T1)

Use the direct sum over chains. Each input tile may
also have a fixed transpose convention. The main
hypothesis is the one global equality

    im H = ker Pi.                                              (T2)

For explicit matrices, inclusion and dimensions test
(T2) by elimination. In particular a dense recombination
of all dictionary columns, even across different chains,
is allowed. Take the smaller ambient A=C_q and B=G_1
when convenient. All public linear algebra must have
bounded poly(N,s) dimensions and work, N=2^n as in
[December B](../plan.md). The reader need not see Pi,
the flags, or matrices used solely in elimination.

**Result.** With (T2), publish d coefficient bits and
exactly 2 W sum_t R_t factor bits, with the original
read rule. More generally one can select different
public *output* slot bounds by Section 3. This preserves
the original per-tile price, not just the sum of ranks.
A forward reduction for additional global columns is
given below. Neither procedure is a procedure on an
answer in lieu of the required supplied data.

## 2. A rank profile of the contracted tensor

Choose ordered bases with C_t the first c_t coordinates
and G_t the first g_t coordinates. Complete bases by
fixed elimination. In these bases each summand of (T1)
is supported in the upper left c_t by g_t rectangle.
Compute

    Z=sum_t (L_t U_t)(D_t V_t)^tr.

This is the only use of the original factors for the
allocation step. By (T2), Z is exactly common. It does
not specify a distinguished product at any single tile.

While the current matrix Z0 is nonzero, find its **last**
nonzero row i and the **last** nonzero column j **in
that row**. Write u=Z0[:,j], v=Z0[i,:]^tr. Record u,v
and replace Z0 by Z0+u v^tr. Row i and column j vanish
and the rank drops by one by ordinary pivot elimination.
Already zero rows and columns stay zero. The two supports
are contained in [1,i] and [1,j].

For every a,b the number of recorded pivots in the
bottom-right submatrix rows >a, columns >b equals the
rank of that submatrix of the original Z. In fact if
the pivot is outside, the subtracted outer product
vanishes there by the support bounds. If inside, the
same elimination drops the submatrix rank by exactly
one. This holds simultaneously for all a,b, including
zero thresholds and cuts at the full dimensions.
One may instead order the B basis in reverse and use
the first nonzero column and bottom-left submatrices;
the column order must match the convention.

## 3. Allocate the pivots

For a pivot (i,j), set

    l(i)=first t with c_t>=i,      r(j)=last t with g_t>=j.

Its legal slots are exactly the tiles in [l(i),r(j)]:
the whole term fits there, and its pivot coordinates
are nonzero. Put c_0=g_(q+1)=0. No reversed interval
can occur. Indeed for any cut t the block of rows
>c_t and columns >g_(t+1) in Z is zero. Every summand
up to t vanishes on those rows and every later summand
on those columns. A reversed interval would give a
pivot in this block at t=r(j), contradicting Section 2.

For 1<=a<=b<=q the number of pivot intervals wholly
inside [a,b] is exactly

    rank Z[rows >c_(a-1), columns >g_(b+1)]
       <= sum_(t=a)^b rank E_t
       <= sum_(t=a)^b R_t.                                     (T3)

Only the middle summands can reach that submatrix.
This is where being given a low-rank **decomposition**
of Z guarantees the success of the new allocation.
The algorithm can use any other output slot numbers
satisfying the same interval inequalities on the
left. The original slot counts always suffice.

Match every pivot to a different copy of an eligible
tile, with R_t copies of t. For any subset of pivots,
the union of its intervals is a disjoint union of
integer intervals. Each pivot lies wholly inside one
component, and (T3) bounds the count there by the
number of slots. Therefore the neighborhood has at
least the subset size, even with zero capacities.
Start from an empty matching and augment using fixed
orders. If a free pivot has no path to a free copy,
its alternating-reachable pivots have only matched
neighbors paired back to them. They include the free
pivot, contradicting the subset bound. This proves
the construction in polynomial work.

On assignment to t solve L_t u'=u and D_t v'=v by
fixed public linear sections on the respective images.
Use u',v' as the two new factor columns in the matched
slot, both zero for each unused slot. Call the resulting
tuple E*. It has Pi(E*)=Z, with exactly common factors.
This procedure uses the tensor only to create *fresh*
rank-one terms. It makes no identification between its
pivots and any private columns.

## 4. One global coefficient translation

Fix a public linear section J of H on its image. From
the supplied representation form

    a* = J H a + J(E+E*).                                      (T4)

The second argument is in im H by (T2). Equivalently
translate a by any solution to the global change and
eliminate the kernel of H on the resulting coefficients.
Then H a*+E*=H a+E. For another supplied representation
b,F the allocated E* is identical and the sum of the
two new coefficients is J(H(a+b)+E+F)=0. Thus the
entire printed distributions are point masses on
the same record. Input coefficients in ker H and
arbitrary factorizations of a zero matrix cause no
exception. Only the **final residual difference** is
sent through J. Applying J to an isolated tile of
that difference need not make sense.

All calculations apply to a single supplied tape in
bounded polynomial time. No branch enumerates alternative
descriptions, chooses coins of another issuer or receives
both inputs. Simultaneous application to polynomially
many promised changes uses the same identities with
public bases fixed. This is not a simulator from V alone.

## 5. Nonlinear and genuinely coupled

Even for two tiles and L_t=D_t=identity the allowed
dictionary change is a *common* arbitrary matrix added
to both. A nonzero isolated change is never legal.
With W>=2 and one slot per tile the common tensor Z
may have rank two. For two distinct unit diagonal
matrices the two single-pivot inputs both allocate to
the first tile under lexicographic slot order. Their
sum allocates one to each. In particular this section
of the tensor map is not linear. The sum is admissible
as two separate rank-one products.

For **W>=3** no linear section works on this example
at the same exact one-slot price. The two projected
output blocks would be linear functions adding to
the input on all matrices of rank <=2. For each
fixed left vector u all inputs u v^tr have
rank <=1, and the sum of any two rank-one inputs
still has rank <=2. The images of *all* rank-one
inputs in either output therefore have pairwise
rank-at-most-one sums, forcing one common line on
one side: two independent left factors require a
common right line since otherwise the sum has rank
two. Every third nonzero member then shares that
right line, and conversely. Their span has
dimension <=W; rank-one inputs span dimension W^2.
The two outputs together have dimension <=2W<W^2,
impossible. The argument for W=2 would be false;
there the specified pivot rule is nonlinear but a
different linear section exists.

## 6. Passive blocks and changes of coordinates

The full flag kernel in Section 1 may have **large**
dimension. The following extensions control both costs.

**Partial blocks.** In public local bases, split each
tile into an upper-left w by w square and the rest.
Take all the rest as separate identity components of
Pi and use the flag map on the squares. Only the
squares change under the dictionary. For the passive
part with the square zeroed use at most 2R_t factors:
all rows outside, then the inside rows with the outside
columns. Each is a rectangular restriction of rank <=R_t.
Canonical factors for a passive product are obtained
by ordered independent columns of that product and
their coordinate rows, with fixed zero padding. These
are factors of an invariant component of the supplied
tensor, not a reconstruction of any supplied private
coordinates. Use up to R_t more slots for the square
and apply inverse local bases to the factors. One can
also use any fixed rectangular partition, adding the
charges on the pieces. E.g. on two-tile chains, the same
w by w shift on both squares needs w^2 dictionary bits
per pair instead of W^2. The preceding example now
applies on the active block with its own one-slot budget.
For w<=W/T and the local bases equal to identity,
the coefficient count is <=M/(2T^2). The active entry
is a single addressed bit, so a scan over those
coefficients suffices.

**Global change of coordinates.** More generally choose
an invertible public linear transformation G on tuples
of tiles. Require a supplied factor transformation of
known rank cost, for example

    (G E)_t=sum_j L_tj E_j D_tj^tr                             (T5)

with transposes also allowed. Concatenation gives the
sum of the ranks of the included source tiles as a
public upper bound per new tile, truncated at W.
Truncation if used is by ordered column elimination on
the new product. In (T2) now require im(G H)=ker Pi.
Run Sections 1-4 on G E, with dictionary G H. Publish
the resulting coefficient a* and new factors B_t.
The read is

    H a* + G^(-1) B.                                          (T6)

In particular J in (T4) is now the section for G H,
and the residual difference is taken **after** G.
Only forward images of the supplied representation,
common invariant computations and a section on a
known dictionary element are used.

If G is scalar mixing on the tile index, a read at
(t,x,y) sums the factors of every transformed tile j
gated by (G^(-1))_tj. A fixed whole-product scan of
the two factors at (j,x) and (j,y) for each j and
slot, one AND and the inverse-incidence predicate,
then parity, costs

    poly(n) (W+P0) sum_j R'_j                                 (T7)

global options in the five-state convention of bilinear
bottom Section 7. Here R'_j are the transformed slot
bounds and P0 is a **literal** bound per j on an
inverse-incidence test with variable t. For example
unions of polynomially many bit patterns cost poly(n);
a prefix interval costs poly(n) by dyadic decomposition.
Use the common double swap for long XOR and the
constant-copy AND rule at the bounded number of levels.
Charge any public tables used by the predicates too.
A dense inverse given just as an arbitrary table does
not automatically meet this bound. Sparse inverse rows
also permit lifting the factors back to physical tiles
directly with the corresponding rank sum.

## 7. A class in the actual (4a) shapes

Write t=(s,l), l=(f,u), so there are S tiles per l,
and c=(l,x,y) up to public reordering. The dense
dictionary is

    (H a)_(s,l,x,y) = sum_i X_si a_(i,l,x,y).

Use the same invertible S by S scalar G on each l.
Partition its S output positions into chains. Assume
the column space of G X is precisely the space of
vectors having zero sum in each chain. This is a
condition on a subspace, **not** on the presented
basis: X may have repetitions, zero columns and dense
global combinations. It is tested by ranks and sums.
The flag maps on each chain now have L_t=D_t=identity.
Thus each syndrome is a sum of W by W products, not
a projection of each tile to a fixed factor space.
Apply the allocation independently at all l and use
the **one** coefficient translation. This is exactly
(T2) after G, including the case of singleton chains.

For illustration take q+1 anchor positions with q
up to the number of columns of X, q+1<S. Use one
chain on the anchors and singletons elsewhere. Leave
anchors fixed by G; at each other position add one
anchor, chosen by a fixed easy rule, e.g. its index
modulo a power-of-two number of anchors. Then G^2=I,
every row has weight <=2 and the inverse-incidence
tests are polynomial in n. Before G, any change on
the anchors propagates to all their assigned positions;
outside positions cannot change alone. The free q
matrix shifts among anchors are coupled by one sum.
One possible dense presentation uses columns spanning
the inverse images of all pair differences from the
first anchor. This allows support on **all S positions**
even when q is a small fraction of S. With a single
slot at each untransformed tile the general transformed
budget here is two slots per position, not one.

Another example uses (G z)_1=z_1 and (G z)_i=z_i+z_(i-1)
for i>1. Its inverse sums all predecessors. Choose any
chains of the difference indices and use X spanning
the cumulative sums of the within-chain pair differences.
The reader's inverse predicate is j<=s (and equality of l),
so the long prefixes in this example cost one test per
transformed tile, not a separate table of full tiles
for every destination.

Under the scales of bilinear bottom with R1 columns of
X, d=R1 M/S and public X size S R1, a row of (4a)
with ranks <=R has transformed factor charge
O(c0 R M/W) up to polynomial factors if the row
weight of G is <=c0 and P0=poly(n). The dense part
uses the original (S+M/S)R1 scans, not a new H for
every output coordinate. Thus for R1<=2^(b/5+o(n)),
c0 R<=poly(n) T^a with a fixed a<1023 and
W=2^floor(b/64), T=2^floor(b/65536),

    poly(n) [(S+M/S)R1 + c0 R M/W] = o(M/T).

This includes R=poly(n) T with constant c0. If an
additional factor T is to be paid, reduce the allowed
a by one. Fixed layouts, row-specific action choices,
the common X, any G labels and all copies are charged.
This statement does **not** assert the G condition for
arbitrary inherited X. In particular systematic form
by an arbitrary dense change on S positions need not
give the required forward slot or inverse read cost.

## 8. Additional global columns and supplied capped terms

The following extension is about **jointly supplied
coefficients** in the equality of readings. It is not
a method for producing missing coefficients. Let the
new reading be

    H a + D p + E,

where D has e columns and p is supplied in this call.
Write L(2R) for the set of physical tile tuples with
rank at most 2R_t on tile t, before any G. Suppose

    D z in im H + L(2R)  implies  z=0.                        (T8)

For two readings that agree, D(p+p')=H(a+b)+E+F,
and the last two terms together are in L(2R).
So **the given p's already agree**. Include p verbatim
and apply the construction to (a,E). The proof also
works if the conclusion of (T8) is only D z in im H:
keep a fixed basis among D modulo im H, split each
other public column in that basis plus an H term, and
apply the same coordinate change to the supplied
coefficients. The retained columns satisfy (T8).

For example, there can be one passive tile per new
column on which H and the other columns vanish and the
column has rank 2R_t+1<=W. More generally the following
**discrete count** applies for every fixed H of rank d0:
among all M by e binary matrices D, the fraction not
covered by (T8) is at most

    (2^e-1) 2^(d0 + 4 W sum_t R_t - M).                      (T9)

Indeed L(2R) has at most 2^(4 W sum R_t) members by
freely choosing both W by 2R_t factors per tile.
For each fixed nonzero z, the linear map D -> D z has
equal fibers on all M-bit strings, by freely choosing
all but one column. Sum the resulting bounds. This
guarantee is simultaneous for **all** supplied pairs
at a covered matrix. It is not claimed to be a cheap
membership test, nor does the publisher use one.
The branch that copies p is exact in read even without
(T8); its agreement argument requires the promise.

In (5) with (4a), first append the two **given** capped
terms as unit pairs (one pair per marked position,
with zero padding), increasing R2 to R=R2+2n. For T
such lists added together use R=T(R2+2n), sum the
supplied linear coefficients when the columns coincide,
and concatenate the other columns when needed. For a
common inherited X and the common pair of bottom
matrices, D=[D_- | D_+], e=2k, d0<=R1 M/S. Thus (T9)
is bounded by

    2^(2k + R1 M/S + 4 R M/W - M) = 2^(-M+o(M))

for the uniform independent choices of D at those
dimensions. No randomness of the supplied factors
is used. The extra linear charge is 2k shared length-M
columns with 2k coefficient choices per row, in the
same convention as (5). This accounting **requires**
the columns shared at that scale. It does not pay for
arbitrary fresh length-M controls per output row.

The count removes only independent additional columns.
In particular it says nothing about a new column
defined using the sum of two representations. It
does not supply the needed rank allocation for an
arbitrary X, or a call receiving an answer without
the stipulated factor lists. The first open algebraic
step here is to replace the flag-kernel condition for
the inherited dictionary while retaining shortness
and literal agreement on each supplied representative.
The [binary forms variant](tile-alternating.md) gives
another class, not that general step.
