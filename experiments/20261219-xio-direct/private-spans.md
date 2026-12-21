# Q179. Private short generators, common real space

21 December 2026 on 146675c with the direct drafts.
[Q178](span-noise.md), [Q167](direct-cross.md),
[contract](plan.md). **Unconditional statistical transport
lemma and conditional construction. No proof of the required
spaces on general inputs yet.** The short extra columns used
here need not be public, computable without the active coins,
or affordable to print. They are never evaluated in the final
program. They can differ on the two sides, and do not have
to generate the same integer subgroup. Even the number of
columns can differ.

## 1. Statement

Let q>=2 be an integer. Let Y be the public integer M by w
matrix of reading functions, w>=1. Let a be a common integer
answer column, e.g. (q/2) f. On side i there are:

* a private integral w-column h_i with Y h_i = a+e_i mod q,
  where e_i is an actual signed integer lift, ||e_i||<=E;
* any private list of columns g with integral witnesses d_g
  such that Y d_g = g mod q, ||g||<=H. Also require the
  columns of Y to have norm <=H. All norms on entries are max.

Define V_i=span_R(Y,private list i). Fix an even integer X
with X>4 M H and dyadic 0<zeta<1. There is a bounded fair-bit
algorithm using its own data only, returning **just one** w-column
L_i of residues. Work is polynomial in the actual data lengths,
M,w, the two public bit bounds log X and log(1/zeta), with a
fixed public polynomial cap on every supplied input list.
The number of random bits may be padded to a public bound.

**Utility on every tape**, with r_i=dim V_i:

    Y L_i = a+e'_i mod q,
    ||e'_i|| <= E + 2 r_i (X/2 + r_i H + E).                   (179.1)

**Comparison.** Suppose

    V_0=V_1=V,           e_1-e_0 in V.                          (179.2)

Then for r=dim V,

    TV(L_0,L_1) <= 4 r^2 H/X + 2 zeta.                         (179.3)

In fact equality of the subspaces is not checked using the
private data of the other side. The implication is pointwise
for any fixed pair. No estimation of the distributions is
part of the procedure. In (179.2) the two errors need not
individually lie in V. Neither is required as a reader input.

## 2. A common group even with different private lists

Suppress the side index. Write V_Z=V intersect Z^M. Consider

    Lambda = Y Z^w + q V_Z.                                     (179.4)

This is a subgroup of V_Z. Every private g belongs to Lambda:
g-Y d_g is an integer multiple of q and already in V. Thus
Lambda spans V and admits r independent **short** vectors.
Those vectors need not be a basis over Z. At (179.2) we also
have e_1-e_0 in Lambda: subtract Y(h_1-h_0) and divide by q.
Thus the affine sets e_i+Lambda are identical. These conclusions
would not hold for the two possibly smaller groups generated
by the given short lists alone.

At rank zero output a nearly uniform residue column directly;
Y is zero. This satisfies both bounds. Otherwise index r
independent rows by B, with restriction to B one-to-one on V
and with interpolation matrix J, so that x=J x_B on V and
||J||<=2. Use **the same** choice whenever V is the same:
begin with the transposes of the nonzero rows of the reduced
row echelon form of the transpose of the generating list.
Alternatively take the first independent rows B in coordinate
order on any rational spanning basis, then compute J, which
is intrinsic to (V,B). Apply the deterministic exchanges of
Q178 using J and fixed coordinate ties. One can use the
initial independent integer columns for the determinant
growth bound and all subsequent computations, irrespective
of which basis gives J. A change of column basis multiplies
all row minors by the same nonzero determinant. Polynomial
bit complexity follows as in Q178; the rank can now be as
large as M. The subscript B means restriction in the chosen
order, also on vectors outside V.

Generate Lambda_B, the restricted group, as follows. Keep
the columns Y[B,:]. For V_Z restricted to B, use the integer
vectors x with J x integral. Take Delta the absolute determinant
of the restriction of any independent integer columns to B.
Compute generators modulo Delta by (178.3), lift them to integer
representatives and append Delta I_r. These columns generate
**all** x with J x integral, by first reducing any such x
modulo Delta. Multiply these columns by q and append them
to Y[B,:]. Call the resulting r by k matrix U. With every
column retain a coefficient preimage mod q under Y: the
corresponding unit for a Y column, or zero for a q multiple.
The extension of every generator in U back to M coordinates
is precisely J times that generator. Thus U is a generating
list for Lambda_B with valid preimages, not just a collection
of coordinatewise congruences. U itself need not be the same
matrix in the two runs.

Select r independent columns among Y and the private list,
and let P be their restriction to B, also retaining their
known preimages. Write D=|det P|. Then

    P Z^r  subset  Lambda_B  subset  Z^r,
    D Lambda_B  subset  P Z^r.                                 (179.5)

The last assertion follows from the integer adjugate of P;
there is no bound required on the index except its bit size.
Thus U l with independent uniform entries l_j mod D hits a
uniform coset of P Z^r in Lambda_B. Indeed the induced map
from (Z/D)^k onto that finite quotient is a surjective
homomorphism, and every fiber is a translate of the kernel.
No enumeration to D or index calculation is necessary.

## 3. Algorithm and distribution

Use ideal finite uniforms first, independently at each step.
Draw l as above, and z a uniform integer point of the box
[-X/2,X/2)^r. Compute, with exact componentwise floor,

    a0 = e_B+U l,        t=floor(P^(-1)(z-a0)),
    p = a0+P t.                                                 (179.6)

Return h plus the indicated preimages for U l and P t,
plus a uniform element of ker(Y mod q). Use the same
generator algorithm as (178.3) on rows of Y with modulus
q and w generators, then a uniform combination modulo q.
This gives a uniform coefficient preimage, rather than a
choice disclosing the particular decomposition used in
(179.6). No input a, e, p, l, P, t or list of generators
is sent to the reader.

The lift after translation is

    e' = e + J(p-e_B).                                         (179.7)

In fact all changes lie in Lambda, and the preimages give
exactly their residues. Since z-p is in P [0,1)^r,
||z-p||<=r H. This proves (179.1) on every tape, even for
an ill-conditioned P. If (179.2) holds, (179.7) as a
function of p is **identical** on both sides: the difference
of the initial e's is in V. Conditional on the same p the
releases therefore have exactly the same ideal distribution
by the uniform kernel step, whether or not the decompositions
agree. It remains to compare p.

The support of p lies inside e_B+Lambda_B. In the common
interior box

    [-X/2+r H, X/2-r H)^r

every point of this affine lattice has the same probability
on a fixed side. To see it, first choose the unique coset
containing that point, at the uniform probability just proved.
The choices of z returning this p are all the integer points
of p+P[0,1)^r. This follows by the **half-open** floor rule
and is independent of the chosen representative a0 of the
coset. The whole set lies inside the sampling box. Its
cardinality is independent of p by integer translation and
is nonzero since z=p works. We do not even need equality of
the two sides' cell volumes.

If z lies in [-X/2+2r H,X/2-2r H)^r then p is in the common
interior. Hence its complement has mass at most 4 r^2 H/X
by the union bound (take H integral). The restrictions of
both laws to the interior, normalized there, are uniform
on **the same finite set** by (179.2) and (179.4). Their
overlap is at least the smaller of their interior masses.
This proves (179.3) for the ideal laws without comparing
the numbers of private cosets. If the bound is vacuous
one may of course use one.

Use the Q178 reduction of fixed-length fair draws modulo
the required positive integers with error zeta divided by
the number of scalar draws or a public upper bound. Count
k+r+w here, not just the old Q178 count. Rounding the
samplers does not change admissible supports, so (179.1)
is unchanged; each side incurs at most zeta in total
variation. All entries handled by (179.6) have polynomial
bit lengths: log D<=log(r! H^r), the same bound holds
for Delta, and rational inversion, the products including
large signed t and the final reduction modulo q are all
bounded. In particular there is no decision on floating
point thresholds or an unbounded sampler for a lattice
distribution.

## 4. Application to the complete scalar

Follow Q178 Section 2's two positions, one active, one
unused, for the common h-bit scalar. Keep q=2^ell,
n/4<=h<=n-3, d0=n^c0 for fixed c0>=3, ell the largest
odd integer <=floor(2 ceil(n^4/2)/6), m0=(d0+1)ell,
the common evaluator depth, and B=2^(n^2) for the ordinary
arrays. Use the same public Y with w<=2^floor(h/8) and
the same bounds on literal readers. Write a=(q/2)f
for the common signal. For the selected track its h_i
and lift g_i in (178.5) play the roles of h_i and e_i
here. They and the public columns are available using
only one description and its genuine coins.

In addition to arbitrary certified small changes using
the same available data, always put the following one
on the private list:

    d=2 h_i,          Y d = 2 g_i mod q.                       (179.8)

Indeed the desired signal disappears on doubling. The
private generator is the **integer** column 2 g_i.
There is no payment in reader size for this M-row
column. No key of the unused side is needed. It follows
that each e_i individually belongs to V_i, so now the
only matching requirement in the two-genuine experiment
is V_0=V_1. In particular with (179.8) alone this says

    span_R(Y,g_0) = span_R(Y,g_1).                             (179.9)

It suffices that both projected errors be zero or that
the two nonzero projections be proportional in the quotient
by col_R(Y). It is not enough for just one projection to
vanish. No knowledge of the proportionality is needed.
Q178's equality of projections implies (179.9) but is not
necessary. More generally one may use any polynomial number
of private changes, requiring only that their **combined**
spaces with Y agree. Applying the lemma does not increase
the number of printed summands even when the private
dimension is much greater than w.

Use E=2^(2 n^2), H=2^(3 n^2), X=2^floor(ell/2),
zeta=2^(-n^2). These choices allow all of (179.8) and
leave room for further columns of that height. Cap the
private work, checking all further proposed generators
against their witnesses and bounds using only the actual
selected coins. Drop any that fail; matching is for the
resulting actual lists. No favorable event is needed for
utility. Since r<=M<=N=2^n, (179.1) is <q/8 eventually,
and 4 M^2 H/X is negligible in N. Use the exact interval
reader of Q178 on the residue L returned by Section 3.
All wires and printed data are as in Q178; the pivot,
coset choices, private lifts and generators are generation
work only, of bounded poly(N) cost with the indicated caps.

Let p_space be the probability of V_0!=V_1 using the
actual two genuine tracks on equivalent descriptions with
the same fair assignment as Q178. Use common public coins
and any prescribed coupling of the extra local coins
that has the correct marginals. The complete scalar
bound is now

    2 Ebox(u0 m0,B) + p_space + 4 M^2 H/X + 2 zeta.             (179.10)

Here u0 is Q178's description width. Install the unused
side with the ordinary input, conditioning on the active
track coins; the new pivot algorithm is defined on a
dummy and uses no other opening. At the two genuine
positions, condition on all prior data and compare the
**whole** returned coefficient via (179.3) on space
agreement. Pay one otherwise, then erase the unused
side by the other ordinary change. This proves (179.10)
including both descriptions. Equality of V is a design
goal to prove, not a new indistinguishability assumption.
The Q178 cost 2^(33 h/40+o(n)) still fits the literal
2^floor(7h/8) cap. The same small-input conventions and
separate Q167 upper dependencies apply, including the
ordinary quantitative assumption at the enlarged sizes.
With these verified and p_space negligible uniformly,
one would retain eps=1/9360 in the December contract:
for every polynomial source bound on n-wire positive
NOT/CNOT/Toffoli words (distinct wires, rightmost first),
exact on every tape, same n wires, length Theta(N^(1-eps)),
bounded poly(N) generation, negligible gap for nonuniform
poly(N) tests with both equivalent spellings including
unequal lengths and poly(N) fresh entire words. This
conclusion is not established by the mask lemma alone.

## 5. Strict improvement and an interface for further work

Here is a test of (179.9) even for a binary Y. For
ell>=3 let q=2^ell. Use ell coefficient variables z_j,
and for each j<ell two more variables b_j,c_j. Use
the following rows of the binary matrix Y:

    z_1;
    z_j+b_j, z_j+c_j, z_(j+1)+b_j+c_j    (1<=j<ell);
    z_ell.

For h_0 put z_j=2^(j-1), b_j=c_j=-z_j. Put h_1=3 h_0.
The read has a one just on the last row and the error
columns are the first unit and three times that unit.
The first unit is **not** in the real image: zero on
the middle rows forces z_(j+1)=2 z_j and zero on the
last forces z_1=0. Thus the original Q178 criterion
fails. Both augmented spaces are the whole row space
of outputs by (179.8), and the private columns 2 and
6 times the first unit need not generate the same
integer subgroup even after including Y. The bounds
with H=6, E=3, X=2^floor(ell/2) are favorable as ell
increases. This example separates the two lemma
hypotheses, not the general compiler problems.

One available source of further private directions
arises whenever the public layout contains the bit
columns of other evaluated encrypted bits on the
active side: doubling their private decryption vectors
gives their full small error lifts. If two such
evaluations return identical bits, subtracting before
doubling is also legal. Layouts have to pay for the
**public** bits they introduce. A particularly relevant
case is to include the evaluated columns for each
subformula, not the full table of each lift; the number
of gates times the bit expansion is still 2^o(n).
The private span may then be enlarged at **all** gates
at once. There is still no guarantee of equality
with the analogous span obtained from the other
track. Matching a single generator does not suffice
while other private columns remain unmatched.

## 6. Entire powers and products along a path

There is more freedom than just (179.8). Use Q178's fixed
universal tree. For a chosen node v include all ell columns
in the first gadget block of its public evaluation on
**both** tracks, as binary digits. At an active node of
Boolean value x_v (an M-column) they give private vectors
h_t with

    Y h_t = 2^t x_v + g_t mod q,    0<=t<ell,   ||g_t||<=E.

The vectors here are padded by zeros outside the indicated
digit columns. Include the following private list with the
obvious active coefficient witnesses, as in [bank shear](
constructive-resume/bank-shear.md) Section 3:

    x_v+g_0,       2 g_t-g_(t+1) for t<ell-1,       2 g_(ell-1).

All are integer lifts of size <=3E+1. Their real span is
**exactly** span_R(x_v,g_0,...,g_(ell-1)): divide the last
entry by two and work backwards, then subtract g_0 from
the first. No fractional coefficient was used as a modular
witness. In particular every intermediate Boolean value
can be included in the private span at the price of
also including its errors. This is not a way of issuing
that value separately.

For an explicit product construction, take the paths p
of (178.9) and the set of sibling occurrences v whose
true bits multiply to b_p. This set has size <=d1.
At each such v take the space U_(i,v) spanned by:

* one and the public digit columns of **both** positions
  for all powers at v;
* the above short list of the selected position i.

Take the product of these spaces to mean the real span
of pointwise products, one factor from each, with empty
product space the constants. Use each integer coordinate
function Q of W_p e_last of **either** position as a
multiplier. Also allow Q=1. For each p,Q include in the
public Y **all** products of Q with choices from just
the public lists (including one). The private generator
list uses products with at least one short private factor
as well. Formally the resulting real space, before (179.8),
is the sum of the public columns and

    sum_(p,Q) Q product_(v in p's sibling set) U_(i,v).       (179.11)

Include the basic digit columns for all the nodes used to
construct these products and the original output digit
columns in the public part. To see the required preimages,
a private factor is congruent mod q to an integer linear
combination of its public digits. Multiply these expansions,
leaving the public factors and Q unchanged. The resulting
sum uses exactly the included public products, and only
residue coefficients are needed. The selected issuer knows
all these witnesses including when Q is computed on the
dummy position. No derivative or label of a genuine value
on the unused position is needed. Conversely the elementary
multilinear expansion in a spanning set proves (179.11).

**Power saving.** There are 2^o(n) paths, polynomially many
multipliers per path, and at most poly(n) choices at each
of d1 sibling positions. Even distributing every private
product out separately costs 2^O(d1 log n)=2^o(n) times
a polynomial in M, since d1 log n=o(n). Public products
are Boolean factors times an integer of size <=m0^d1.
They have the 2^o(n) bit programs of Q178 Section 3
including the final balanced conjunction. For this
version take H=2^(4 n^3) instead of 2^(3 n^2):
m0^d1 (3E+1)^d1 is smaller, and H/X still decays
negligibly even after every polynomial-in-N multiplier.
Thus the larger private lifts do **not** make printed
tables or large reader digits necessary.

By (178.9) the selected terminal error belongs to
(179.11) plus the public columns, so (179.8) is
redundant. A sufficient condition for this compiler
is equality of the two spaces **after summing** in
(179.11) and adding the public columns. Individual
sibling spaces need not coincide. With equality there
is no requirement that either error difference have
a public-only expansion. Conversely membership of
the terminal errors alone does not imply the needed
space equality; the added directions matter. One
can take fewer paths, smaller products or linear
combinations and keep (179.8), checking the same
precise space goal for the resulting lists. The
first unproved step is how to obtain equal spaces
on the two genuine positions uniformly, not whether
the known coefficients can be printed.

## 7. Checks

From the repository root at 146675c with the drafts,
Python 3.14.4, standard library, deterministic inputs:

    python3 -B experiments/20261219-xio-direct/check_private_spans.py

[Output](private-spans-results.json) covers 234,928
integer cell assignments and 49,216 interior point
equalities using two different short subgroup indices
in each comparison. In three output coordinates the
test uses V={(x,y,x)} and initial errors differing
by a vector in V but individually outside V. It
also verifies 156 instances of the binary recurrence
of Section 5 and 19,656 power lifts from Section 6,
including reverse substitution for each error and
the bit. These are arithmetic checks of the couplings
and lifts, not tests of any cryptographic premise.
