# Three compact publishers for weighted overlaps

20 December 2026. **Keep, partial; author proofs.** The problem here
is publication for known input tables, not finding any input. No
cryptographic premise. These are three different sufficient regimes,
not a general solution of [December B](../plan.md).

## 1. Interface

Let n/4<=h<=n be even, I=J=2^(h/2), N=2^n, r<=poly(n), q=2^L,
1<=L<=poly(n). Let X be I by r binary and let the public r by J
matrix W have entries

    W_lj = sum_(t=0)^(L-1) 2^t Y_(j,t),l,           y = W/q.

The requested bit B_ij is the MSB of (XW)_ij mod q, equivalently
floor(2 (Xy)_ij) mod 2. Residues without a centering convention are
nonnegative. Compare the **entire printed program** for two supplied
inputs with W fixed, including in the presence of both descriptions.
This is not a uniformity claim. Equal answers suffice in Section 2
and in the two-center case of Section 3. Section 4 has an explicit
additional promise about the change of one row, and does not require
either issuer to have the other input.

Use the [Q21](../balanced-pool.md) scalar five-state whole product on
(i,j), rightmost first: fixed 5-cycle on one, identity on zero, constants
or single-bit choices in A5. All compilers are bounded poly(N) for the
fixed input bounds. For concreteness allow

    p <= 2^(h/2048)                                              (1)

terms in a printed dot product of two lists of poly(n)-bit integers
indexed separately by i and j. A sign, a residue bit of the result,
or a comparison costs at most poly(n) (I+J) (p+2)^128. Indeed each
operand bit is an equality-list lookup on a single axis, then the
carry-save bound of [Q10](../point-slot.md) gives depth at most
64 log2(p+2)+O(log(n+2)) above these lookups. For signed entries
use two's complement with enough extra bits for the products and
sum. Unfold with the A5 commutator rule, or see [the cost
convention](lookups.md) for whole-product Boolean operations. XOR
of a list of disjoint repairs costs a constant times the sum using
a double transposition. Thus even allowing 2^floor(3h/4) point
repairs, these results fit 2^floor(7h/8) instructions eventually.
All labels, coefficients and public data needed for reading are
included via these lookups. One can verify, pad with identity
instructions, and use direct evaluation from the actual X,W on
failure. That fallback costs poly(n)(I+J); it has no comparison
claim on a nonqualifying pair. For finite small inputs one may use
the canonical full answer table with a larger public budget.

## 2. Equal answers only: a signed polynomial and a canonical reader

Here is a condition involving **ordinary, not modular**, widths of
sums. The printed coefficients will be formed from B and W alone.
Fix public integers d,w>=0. For each column choose publicly a set
D_j of <=w exceptional coordinates, lifts u_lj congruent to y_lj
modulo one, and a center c_j. Use dyadics of poly(n) bit length
and absolute value <=poly(n), with fixed public rules independent
of X. For the actual rows suppose

    | sum_(l not in D_j) X_il u_lj - c_j | <= d                  (2)

everywhere. For example take centered lifts and half their sum
outside D_j for c_j. Then a bound 2d on their absolute sum suffices
for every X. Condition (2) also allows cancellations even when that
absolute sum is much larger. The identities of D_j need not be
the same across columns. Put

    t = w + 4d + 8,          p = sum_(s<=t) binom(r,s).

Assume (1) and d+w=O(n/log(n+2)), or the explicit norm and
progress bounds below. For r<=n^A this permits d,w of order h/log n with
small enough constants depending on A. The construction also works
with t>=r when the actual p fits.

**Margin.** In the short version L=h/2+O(log n), add b0=1/(2q)
to the unwrapped sum. This preserves the bit, even at 0 and 1/2,
and gives distance >=1/(2q) to every half-integer. More generally
take a public shift 0<=b0<=1/2 preserving the bits and a known
margin mu=2^(-O(n)) in (0,1/4]. For L=n^4 one can use b0=0 with
the stated gap to the cuts. In fact one can allow up to
floor(2^floor(3h/4)/2) cells below mu if the shifted sums do not
give the opposite sign (zero at a boundary is allowed).

**Proved.** There is an exact deterministic issuer on these inputs
with identical complete outputs whenever B agrees. No closeness
between phases on the two inputs is needed.

*Public features.* For column j and each assignment a to D_j, put

    v(x) = sum_(l not in D_j) x_l u_lj - c_j,
    alpha = fractional_part(c_j + b0 + sum_(l in D_j) a_l u_lj).

On [-d,d] the desired sign for this assignment is the sign of
sin(2 pi (v+alpha)), positive for output zero off the cuts. Form
the polynomial

    +/- product_(k : -d-1 <= k/2-alpha <= d+1)
                         (v + alpha - k/2).

Choose the overall sign by checking one interior nonroot of the
extended interval using floor(2(v+alpha)) mod 2. The two signs
change at exactly the same simple roots. There are <=4d+5 factors.
Multiply by the binary assignment indicator and add over a,
reducing x_l^2=x_l. Let F_j be the vector of the resulting public
coefficients in the p squarefree monomials through degree t.
Let m(x) denote their values. Then for sigma_ij=(-1)^B_ij,

    sigma_ij <m(X_i), F_j> >= 0

and the bound is >=g=mu 4^(-(4d+5)) except at the allowed
low-margin cells. Indeed all but at most one factor have magnitude
>=1/4. The extra interval avoids endpoint ambiguities, including d=0.
For bookkeeping one can always cap d,w by O(n) for the indicated
regime; if r is so small that all 2^r monomials fit, simply tabulate
the column function on the r-bit cube instead.

The vectors have norm <=U=2^O(n) with an effectively calculable
common bound: bound the sum of absolute coefficients before binary
reduction by 4^w times a poly(n) bound to power 4d+5. Here use
d+w=O(n/log(n+2)) or, more generally, require log U=O(n).
The general bounds needed for the following bounded update count
are log U, log(1/g)=O(n). Use a public dyadic lower bound for mu
and round U up to a power of two. All denominators are dyadic of
poly(n) bit length. Expansion
can multiply the affine factors successively in the squarefree
basis, then add all 2^w assignments; no enumeration over r bits
is needed in the large-r case.

*Canonical synthesis.* For each row start a vector V at zero. At
each round let S be all columns with sigma_ij <V,F_j> <=0. Record
the iterate with the smallest |S|, breaking ties by time. Stop if S
is empty; otherwise update

    V <- V + (1/|S|) sum_(j in S) sigma_ij F_j.

If k cells in this row have insufficient margin, every step with
|S|>2k increases the dot product with m(X_i) by >=g/2. Squared norm
increases by <=U^2 since the cross term is nonpositive. As
||m(X_i)||<=sqrt(p), more than 4p U^2/g^2 successive such steps
are impossible. The issuer need not know k. Run the fixed bound
rounded up plus two rounds and keep the best iterate. This argument
uses the source vector only to prove a bound; the updates use only
the public columns and the known signs.

There is a precision issue with the displayed average: its exact
denominators could grow across rounds. Use instead, for each size
s>=1, the dyadic weight 2^(-ceil(log2 s)). The update norm remains
<=U, and the progress bound is now >=g/4. Use **16p U^2/g^2**
in the round count. Thus V and the features can be scaled to
poly(n)-bit integers by fixed common powers of two: the update adds
dyadics with <=ceil(log2 J) extra denominator bits and there are
only 2^O(n) rounds. This is the actual algorithm.

Print the sign of <V_i,F_j>, fixing a default at zero, with the
actual disagreements found by enumeration XORed back. There are
at most 2 sum_i k_i such disagreements. All operations and repair
lists are functions of W,B and common parameters. Coupling complete
programs therefore gives gap zero, including across fresh calls.
Outside the stated conditions one may still compare the resulting
answer and price and accept whenever they fit. This is a sufficient
width bound, not a proof of (2) for arbitrary weights.

## 3. Near phase centers: no bound on the number of wraps

Take M=2^m>=2, m<=poly(n). Let G_ij=floor(M (Xy)_ij) mod M,
so its top bit is B. Suppose all the actual phases are near the
centers of their respective M cells:

    | M (Xy)_ij - 1/2 - floor(M (Xy)_ij) | <= eta,
    s=r+1,   A=M r+1,   b=ceil(log2(2s A)),
    T=16 s b,           eta=1/(8 sqrt(T)).                       (3)

In particular eta need only be inverse polynomial even for an
exponential number of cells. It is measured in **cell widths**.

**Proved.** A canonical exact program of length poly(n)(I+J)
exists on these inputs. It has identical outputs on equal G.
In particular for M=2 this needs only equality of the requested
bits, with phases near 1/4 or 3/4. For larger M equal G follows,
for example, from (3) on both inputs and circle changes <=1/(4M):
distinct centers are at least 1/M apart. No restriction on D_j,
on the number of wraps, or on prior knowledge of the cell labels.

Write K=floor(M Xy) **before** modular reduction. Decompose this
integer matrix into M Xy minus the constant 1/2 (real rank <=s,
entries bounded by A) plus an error of entrywise size <=eta.
In any T by T minor expand by multilinearity of columns. At least
T-s error columns are needed in each nonvanishing term. Bounding
volume by the product of column norms bounds the absolute determinant
by

    2^T (sqrt(T) A)^s (sqrt(T) eta)^(T-s)
      = 2^(-2T) (8 sqrt(T) A)^s < 1.

Indeed log2(8 sqrt(T) A)<=5+2b<32b using log2 b<=b and
log2(s A)<=b. The determinant is an integer and vanishes. Thus
rank over the rationals is <T, also if either dimension is <T.

Apply deterministic pivot elimination **to G alone**, over
Z/MZ. Choose a nonzero pivot of least 2-adic valuation, scale
its odd part out by a unit, clear its row and column since the
pivot divides all remaining entries, and recurse. The diagonal
form has <T nonzero pivots. Indeed K factors over the integers
through its rational rank: its columns span a free abelian subgroup
of that rank (alternatively take a gcd generator in the first
nonzero coordinate and recurse on the kernel of that coordinate).
Therefore the column module of G has a generating set of at most
that size. More explicitly the integer basis vectors reduce to
generators since each was itself an integer combination of columns.
The quotient of a diagonal image by twice itself has dimension over
F2 equal to its number of nonzero pivots, proving the bound even
for nonunits. Undo the invertible operations to write G as a product
of two tables of this inner dimension. Read its top bit as in
Section 1. In the M=2 case this is just binary elimination on B.

This proof uses concentration near an **entire grid**, not merely
closeness to a second spelling. For example, an arbitrary constant
phase 1/8 can agree exactly with its counterpart and be far from
both half-cell centers. The determinant argument does not assert
a rank bound from agreement alone.

## 4. A single changed row: mask carries on the change only

Here use L=n^4 and the power-of-two window

    P=2^(L-4n^2),       F=2^(n^2)

at sufficiently large n. More generally the calculation below
displays the required slack. Allow **arbitrary** messages at
issuance. For correctness require distance >=mu=2^(-O(n)) from
each unrounded phase to the cuts 0,1/2 on the circle. The rest of
the conditions concern only the pair compared.

Take a change delta=X'_i-X_i in {-1,0,1}^r. Assume

    delta W = e mod q,               |e_j|<=P/8.                 (4)

Choose public sets D_j by any fixed rule from W and parameters,
and set a_lj to the centered residue of W_lj modulo P, with ties
negative. For every j require

    |D_j intersect supp(delta)| <= w,
    |sum_(l not in D_j) delta_l a_lj| <= P/8.                    (5)

One choice is all l with |a_lj|>P/(8 max(1,r)), making the second
condition automatic. Another is D_j=[r] for arbitrary W and
changes of support <=w. Neither the messages nor the supports of
their high digits need be sparse. Different columns may have
unrelated exceptional coordinates. In particular with <=w large
low residues per column under the first rule every change meeting
(4) qualifies, including dense ones. Use

    p = 2r + sum_(1<=s<=w) 2^s binom(r,s)

subject to (1), and take w<=r. This allows w of order h/log n for
polynomial r, or one may keep just those signed subsets occurring
inside some D_j if their union is small. The sets are public and
do not use the change.

**Proved.** There is an exact short issuer on the margin promise.
For (4)-(5) the statistical distance of its **entire publication**
is <=p/F, negligible in N. No row pair or change is supplied to
the issuer. The construction is an application of an image mask
as in [the batch note](batch.md), but here a concrete dictionary
supplies the signed carries; no carry identity is left as a premise
in the stated regime.

### Public columns for the carries

For each nonempty S of size <=w and sign assignment b on S form
the integer row

    C_(S,b),j = 1[S subset D_j] sum_(T subset S) (-1)^(|S|-|T|)
                      round( sum_(l in T) b_l a_lj / P ).

Use any fixed nearest-integer convention at half ties. These are
just public truncations of small signed sums. Values have magnitude
<=2^w (w+1). Let H consist of the r rows a_l and the rows P C_(S,b).
The table has p-r rows and is computed independently of X.

**Identity for the proof.** There exists a signed row c of length
p-r, entries in {-1,0,1}, with

    e = c H                                                     (6)

as actual signed integers, not merely modulo P. Indeed
sum_l delta_l a_lj = P k_j + e_j for an integer k_j because
P divides q. By (4)-(5) the contribution on D_j alone, divided
by P, differs from k_j by at most 1/4. Its nearest integer is k_j.
For a fixed j put U=D_j intersect supp(delta). Summing C_(S,delta|S),j
over nonempty S contained in supp(delta) of size <=w is the same
as summing over nonempty S contained in U. By subset inversion
this equals the rounded value on U: each proper T cancels by
the binomial identity, and the empty-input value is zero. This
works for U empty as well. Thus in (6) use delta on the first r
rows and -1 for each indicated signed subset, zero otherwise.
Crucially these coefficients work **simultaneously** for all j.
No issuer computes them.

### Joint release and comparison

Use the public linear map on row vectors over Z/qZ

    Phi(v,z) = v W + z H.

Independently for each message sample z with independent uniform
integer entries in [-F/2,F/2). Issue the p coefficient entries

    (X_i,z) + uniform element of ker Phi.                        (7)

Use fresh independent kernel coins. A bounded exact sampler follows
by the same diagonal reduction as Section 3: on a pivot 2^t take
a uniform multiple of q/2^t, take uniform free variables, then
undo the changes of coordinates. All choices use binary coins,
including the trivial kernel. This is a public homogeneous map.
The printed program evaluates Phi on the issued row and takes its
MSB. The kernel cancels, leaving X_i W + z H. Its added error in
each column has magnitude at most

    p F P 2^w (w+1) < q mu

eventually, since log2 p,w=O(n) under (1), and log2(F P/q)=-3n^2.
This proves every-tape correctness, including entries wrapping at
zero under the ordinary nonnegative residue convention.

In the changed row couple z' to z-c. The prescribed uniform boxes
and their translate differ by at most sum_l |c_l|/F <=p/F. On
agreement the two unmasked tuples have identical Phi image by
(4),(6). The uniform kernel translates are identical coset laws,
so couple the whole issued vectors identically. All other rows
may use the same coins. This compares even the full arrays in (7)
and hence the actual program, not just its answers. Public W,H
and all indexing are fixed. Fresh calls and a polynomial in N
number of qualifying changes cost the sum of these bounds. At
e=0 one can alternatively omit H altogether and release a uniform
translate of the kernel of v -> v W, with exact comparison and
no margin requirement.

The margin may also fail on <=2^floor(3h/4) cells of the full
table if B agrees on the two inputs. Print the actual disagreements
with B as a sorted list of point repairs as in Section 1. Errors
can occur only in those cells, and this whole list is a function
of (7), the public fields and B. Thus the comparison is unchanged;
the set of low-margin cells itself need not agree or be released.

The window argument needs room between the comparison scale and
the correctness margin. It does not by itself give a nonzero-error
version at L=h/2+O(log n). Also, if U is large, truncating subset
inversion at w is unjustified: for two equal positive residues
near 0.46 P their individual rounded contributions vanish but the
sum rounds to one. The short sign program of Section 2 instead
requires a width condition on the **values**; it does not depend
on this window.

**Relation to [Q29](../shift-bit.md).** Take the *unrounded*
weights there, including its last shift, with L=ell (the same
proof for L=n^4+O(1)). In (29.6) the two given sums differ on
the circle by at most 2^(3n^2) in integer units, which is <P/8.
The shift gap used for (29.5) gives room for the error here:
one unit of the short grid as a fraction of the circle is
2^(-h/2-O(log n)), much larger than p F P 2^w (w+1)/q.
The unrounded columns are available in the arithmetic generating
the operands; this is not a transformation that recovers low
digits from the shorter operands. An odd h only changes I,J to
2^floor(h/2),2^ceil(h/2), leaving the bounds unchanged up to
constant factors. These checks cover (4) and the precision budget,
**not** (5). In particular expanding a coefficient into powers
of two makes the highest shifts vanish modulo P but gives no
such support count here for the other shifts. No claim about
the outside comparisons is needed for this calculation.

**First open step.** For arbitrary polynomial r and dense arbitrary
weights neither the signed width bound, grid concentration nor the
local carry bound follows from equal MSBs and a margin. Even for
very close comparisons, Section 4 would still need a small common
bounded dictionary for the simultaneous carries without (5), or
a different joint mask. Thus these are actual publishers under
extra honest structure, not a general issuer or a new assumption.
