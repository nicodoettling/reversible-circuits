# Finding affine bank charts from the endpoint

20 December 2026. **Keep, partial; author proofs.** Direct table-only
[December B](../plan.md), N=2^n, any fixed polynomial bound on positive
n-wire NOT, CNOT and two-control Toffoli with the usual distinct wires.
Rightmost acts first. The comparison is equality of the complete
printed lists, not uniformity on a fiber. No cryptographic premise.

[Q31](../bank-routing.md) tries coordinate banks, independently on
the two ends. There are too many arbitrary linear decompositions for
the same enumeration. Here are results allowing arbitrary invertible
affine changes on **both** ends.

* Sections 1-4: a deterministic way to list charts, and a family where
  the list contains the original rank split with high probability. The
  interior can be **any** graph passing (31.1), even at its original
  rank threshold. The family uses independent polynomial-size local
  relabelings around that interior before the arbitrary affine changes.
  The probability is over the definition of the endpoint family. The
  compiler itself never needs the relabelings, their coins or the
  two-bank computation. This is not a reduction from worst-case
  endpoints to random ones.
* Section 5: **every** direct product of two arbitrary permutations
  with linearly large banks, before arbitrary affine changes. No
  probability or spread hypothesis. A small additive interface is
  allowed too.
* Section 6: one-way communication with an affine block condition
  on the receiving bank. Here nearly the entire sending bank can
  be communicated. This uses a different, worst-case argument.

## 1. A list from frequent differences

Fix rational 0<lambda<=1/8, k=floor(lambda n), a+c=n, A=2^a, B=2^c.
Use sufficiently large n. In some bank coordinates write the graph
as a set of N four-field records

    (x,y,u,v),          (u,v)=P(x,y),
    x,u of a bits,      y,v of c bits.

Let M be its binary matrix, indexed by (x,u) versus (y,v), of rank
r satisfying

    r^2 2^k <= min(A,B).                                         (1)

The compiler may see arbitrary affine changes of the two input
fields together, and independently of the two output fields
together. Use the same letter P in the visible coordinates where
unambiguous.

For any 2n-bit vector d count the ordered pairs of records with
XOR difference d. Retain the vectors with count >=T=2^floor(k/2).
Project to the input n bits to get a set D; do the same separately
for the output. Both sets contain 0. For every nonzero w in the
respective set put on the list the space

    span( D intersect (D+w) ).                                   (2)

Try all complementary pairs of the required sizes on each end,
independently, and use any fixed bases in the four spaces. Test (1)
on the actual graph using these coordinates. If the underlying spaces
occur, changing bases inside either bank just permutes the corresponding
indices of M, so the rank is unchanged. Biases in the external affine
changes do not affect any counts or the rank. Every operation here
commutes with the linear parts of the external changes up to the
choices of basis and order of testing.

Here is the key situation. Suppose **no retained vector changes
three or four fields** in the bank coordinates. A nonzero difference
changes at least one input and at least one output, by bijectivity.
Thus each D lies in the union of the two corresponding bank spaces.
It need not be known which input bank goes with which output bank.
In particular frequent differences changing x and v, or y and u,
cause no difficulty. For w nonzero in one bank, (2) is contained in
that bank: adding w to a nonzero vector in the other bank leaves the
union. To get the full bank it suffices to find w for which the
intersection spans it. The next step ensures a large intersection;
we subsequently ensure spanning.

## 2. Many witnesses at the original binary rank

For each x select one u whose row in M has at least B/r ones. Indeed
the nonzero rows for fixed x have disjoint supports by functionality,
so there are at most r of them, with B ones in total. The same
argument uses injectivity for fixed u, and works on the other side
with A in place of B. Make these choices in the original coordinates,
**before** any of the local relabelings below. They are proof witnesses
only.

On the A selected rows join two vertices when they have >=T common
one positions. An independent set has size <=r: among r+1 such rows
each would have a one not shared with any other, since r T < B/r
eventually by (1). This forces linear independence over F2.

Some closed neighborhood has size >=A/r, since otherwise a maximal
independent set could not cover the graph by closed neighborhoods.
Call its center x0. In its open neighborhood use the same argument
to find x1 with at least (A/r-1)/r vertices in its closed neighborhood
there. The common neighbors of x0 and x1 therefore include a fixed
set S of >=A/r^2-2 distinct x values. They are at least 2^k-2 in
number. In particular x0 and x1 are adjacent. For any adjacent pair
of these selected rows the full difference (x+x',0,u+u',0) has
count >=T by varying the common column. This remains true under
**any** independent relabelings within the four fields: common
positions remain common.

Consequently, if pi denotes the relabeling of x, w=pi(x0)+pi(x1)
belongs to the input D, and

    {pi(x)+pi(x0) : x in S} subset D intersect (D+w).

Use the same argument choosing rows by u, columns by y and columns
by v. There are just four fixed large sets whose respective images
should affinely span. If they do and no three- or four-field
difference passes the threshold then (2) lists the exact four bank
spaces. This is also a deterministic sufficient condition without
any randomization.

**Partial spaces still work (proved).** Even without the spanning
condition, assume no retained vector changes three or four fields.
The same compiler with the following extra list step succeeds if

    18 log2 r + 8 + k <= min(a,c).

Indeed the successful partial space on an a-bit field lies inside
that field with dimension at least a-2 log2 r-1, by the cardinality
of S. Likewise for the other three fields. Try pairs of disjoint
partial spaces from (2) on each end, completing each pair to a
direct splitting with the desired dimensions by any fixed basis
extension. No enumeration of completions is needed. Passing from
the new input coordinates to the original ones requires transmitting
at most 2 log2 r+1 bits in each direction: the basis vectors of
the retained partial spaces send nothing to the other bank.
Passing from the original output coordinates to the new ones
costs the same by their common subspaces. More precisely only
the two off-diagonal linear contributions need be sent, in bases
of their images; biases cost nothing. The graph of each such
change thus has binary rank <=2^(4 log2 r+2) by the rectangle
argument. Composition multiplies the rank bounds by expanding
the sum of tensor products and composing locally on each side,
as in [chunks Section 3](../review-q9-q11/chunks.md). Hence the
visible completed chart has rank <=16 r^9, which fits (1) at
the displayed stronger threshold. This step alone does not handle
frequent mixed differences.

## 3. Local relabelings of polynomial circuit size

The following elementary device is used only to exhibit a large
family meeting the preceding conditions. Fix l=ceil(128/lambda).
On a bank of b bits, m=2^b, use the following random permutation.
Split into two halves (sizes differ by at most one), and perform
three successive additions to the first, second, first half. Add
to a half a fresh vector of random binary polynomials of degree
<=2l-1 on the other half, with independent fair squarefree
coefficients for each coordinate. Repeat the triple 12l times
independently. These are positive reversible circuits of polynomial
size in n for fixed lambda: write each monomial as a controlled
flip with spare bits by [Q24 Section 1](../orbit-copies.md).
The inverses have the same size. No bits are initialized.

For any ordered tuple of <=2l distinct bank values, the resulting
images have total variation <=m^(-2l-2) from the uniform ordered
distinct tuple for large b. To see the claim, on any <=2l distinct
arguments the polynomial evaluations are independent fair bits:
for each argument multiply at most 2l-1 literals separating it
from the others to obtain a singleton indicator. Thus the linear
evaluation map is onto. After the first addition the first halves
are distinct except with probability O_l(2^(-floor(b/2))): for
two points equal on the second half there is no possible collision,
and otherwise use the two independent evaluations. Given distinct
first halves, the second addition makes second halves independent
uniform, and if these are distinct the third makes first halves
independent uniform. Coupling to independent draws, then charging
duplicate whole values as well, gives one-triple distance
O_l(2^(-floor(b/2))) to the uniform distinct tuple. Uniform distinct
tuples are stationary since each draw is a permutation. The maximum
distance between two one-triple laws is at most twice that bound,
eventually <=m^(-1/3). Couple at each triple, using identical
continuations after agreement. After 12l triples the asserted
bound follows.

In particular, for l disjoint ordered pairs of bank values and
any prescribed nonzero displacement, the probability of that
displacement on every pair is <=(3/m)^l. For the uniform tuple
reveal images pair by pair; the second image has at most one
acceptable value among at least m-2l+1. Add the above variation
bound.

**Spanning.** Any fixed set of s>=2^k-2 values has image affinely
spanning its bank except with probability 2^(-Omega(n)). For any
nonzero linear form sum its signs on the images to obtain Z.
Under a uniform permutation E[Z^(2l)]<=C_l s^l. In the expansion,
if a term has d distinct indices of which j occur oddly then its
expectation in absolute value is at most C_l m^(-j/2): the signed
average on j distinct samples is the coefficient of z^j in
(1-z^2)^(m/2) divided by binom(m,j). There are O_l(s^d) such
terms and d-j/2<=l. For the actual relabeling add at most
2 s^(2l) m^(-2l-2) to this moment, term by term. Constancy of
the linear form forces |Z|=s. Divide by s^(2l) and union over
<m forms. Our choice of l and k gives the bound including for
all four sets in Section 2.

## 4. Excluding frequent mixed differences

**Theorem (proved).** Start with *any* fixed P satisfying (1) on the
indicated two banks. Choose four independent relabelings as in
Section 3, one on each input field and one on each output field
(apply the inverses of the input relabelings before P). With
probability 1-2^(-Omega(n)) the resulting endpoint has the exact
rank chart on the list in Section 1, **simultaneously for all further
invertible affine input and output changes**, even if those changes
are chosen after the relabelings. For each endpoint with this
property, the deterministic [Q31](../bank-routing.md) conclusion
applies with its original lambda. The rank may be achieved by
any means; in particular this includes the 2t+k<=min(a,c)
communication regime of Q31, with no restriction on the local
computations. Neither a source split nor a protocol is supplied.

**Proof.** The following count itself does not use (1).
Fix a prescribed difference in relabeled coordinates with three
or four nonzero fields, called active. An ordered pair of records
must agree on each inactive field. Prescribe also, on any subset
of active fields, the actual ordered pair of original values in
that field. Let J be the remaining active fields, of cardinality
j, with field sizes m_f. Before imposing the random differences
on J, the number of candidate ordered pairs is at most

    product_(f in J) m_f.                                        (3)

Here are the cases; all assignments can only decrease the bounds.

* Four active, none prescribed: N^2. With x prescribed there are
  at most B^2 choices, and similarly for any one field. With x,u
  prescribed at most B^2 suffice; analogously y,v. With x,v
  prescribed at most min(A,B)^2<=AB suffice by choosing y or u
  on each record. The other crossed pair is the same. Prescribing
  both inputs or both outputs leaves at most one pair.
* Three active: by bank interchange and reversal of the graph
  it suffices that x,y,u are active and v is shared. With none
  prescribed choose v,u,u' in B A^2 ways. Prescribing the ordered
  u-pair leaves at most B choices; the y-pair leaves at most A^2
  via x,x'. With x prescribed choose y for the first record,
  thereby fixing v, then u' for the second, in <=BA ways.
  With x,u prescribed choose v. With y,u prescribed choose x,
  hence v, hence the second record by its output. With x,y
  prescribed the pair is fixed. These bounds prove (3).

In fact no rank bound was needed in these cases. There is deliberately
no assertion of (3) for just two crossed active fields.

Let C be the actual successful count for such a specification,
imposing the relabeled difference also in the prescribed fields.
Use thresholds T_j=(16l)^j 2^floor(k/4), j=0,...,4. By (3)
there is no violation C>T_0 at j=0. If any threshold is violated
choose a violation with smallest j. In a remaining field f, the
ordered pairs of values among successful records are disjoint or
equal up to reversal: the prescribed nonzero XOR displacement
matches each relabeled value to just one other. Fixing an ordered
pair leaves <=T_(j-1) successes by minimality. Thus after choosing
one success at most 2j T_(j-1) choices conflict with it in any
remaining field. There are at least

    (T_j/2)^l

ordered l-tuples of successful pairs disjoint in every remaining
field, by greedy counting. This step handles repeated field values;
the tuple estimate alone would not have done so.

For a *fixed* specification the expected count of these disjoint
tuples (without conditioning on any threshold) is at most

    (product_(f in J) m_f)^l product_(f in J) (3/m_f)^l
      = 3^(j l)

by (3), independence between fields and Section 3, even ignoring
the relabeling tests in the prescribed fields. There are <=16 N^6
specifications: N^2 differences, a subset and <=N^4 pairs of
field assignments. Markov's inequality and a union bound give
probability at most

    16 N^6 3^(4l) (2/2^floor(k/4))^l = 2^(-Omega(n))

of any violation. Eventually T_4<T. Thus the original four-field
coordinates after local relabeling satisfy Section 1. The spanning
estimate of Section 3 simultaneously gives all four required
spaces by Section 2. External affine changes carry those spaces
along, with no union bound over linear bases. This proves the
theorem.

**Scope of the probability.** The starting graph is arbitrary
but fixed independently of the four draws. The output comparison
is zero for *each* qualifying endpoint, on any two spellings;
there is no statistical error floor from a bad draw in that
statement. The probability above is a coverage theorem, not an
issuer failure estimate for every fixed endpoint. In particular
the compiler cannot apply independent nonlinear field relabelings
in a bank basis it has not been given. In the proof, once the
banks are found there is no need to undo those relabelings:
they only permute rows and columns of the Q31 matrix.

## 5. Worst case: splitting additive computations

This section does **not** require random changes, small displacement
counts, or any of the hypotheses on large intersections in Sections
1-4. In particular identity and linear components are allowed.

**Theorem (proved).** Every affine change at both ends of a direct
product of two arbitrary permutations of a and c bits, with
min(a,c)>=k, has the Q31 conclusion. There is also the following
extension. Subtract the known origin so P(0)=0. Suppose there is
an input splitting X=X1+X2 (direct sum, dimensions a,c) such that

    P(x+y)=P(x)+P(y)                  (x in X1, y in X2).          (4)

Set D_i=span P(Xi), h_i=dim D_i-dim Xi and h0=h_1+h_2. Assume
2h0+k<=min(a,c). Write Delta_z for binary difference. The extra
separation condition for the extension is:

    For u,v on opposite sides in either order, if Delta_v P is
    affine but nonconstant, the image of its linear part is not
    contained in the span of pairwise differences of Delta_u P.    (5)

For a direct product h0=0 and (5) holds automatically. More generally
the condition is automatic if neither computation has any affine
first differences except constants.
The compiler is not given X1,X2,D_i or the changes of coordinates.

**Finding candidate splits.** From the table compute

    V_z = span { Delta_t Delta_z P(x) : t,x in X },
    K_z = { t : Delta_t Delta_z P is constant as a function of x },
    w(z) = dim V_z + codim K_z.

The constant-difference directions of any function form a subspace
by the composition rule for translations, so K_z is a subspace.
Moreover K_z=X exactly when Delta_z P is affine: after subtracting
its origin the constant differences give additivity. Work modulo

    L={z: Delta_z P is constant}={z:w(z)=0}.

The weights are well defined modulo L. Under (4) the space L
splits over the two summands: a sum of functions on disjoint
variables is constant only if both are. For u in X1 and v in X2,

    V_(u+v)=V_u+V_v,        codim K_(u+v)=codim K_u+codim K_v.

Indeed the first difference is a sum on separate variables, so
the second difference can be taken in either variable separately;
it is constant precisely when both separate terms are.

On X/L retain all nonzero z not expressible as a sum of two vectors
of strictly smaller weight w. These vectors span by descent. They
are pure: if z=u+v is mixed modulo L, adding v to u increases
codim K when Delta_v P is nonaffine, and otherwise increases dim V
by (5). Interchanging u,v gives the other strict inequality. Merely
having unequal variation spaces would not suffice in the affine
case, since they could be nested.

Join retained vectors when their mixed second difference of P is
not identically zero. This does not depend on the representative
modulo L. Under (4) each connected component lies on one side.
The component spans are in direct sum. Indeed the property of
having zero mixed second difference extends from two sets to their
spans: for each fixed first difference its period directions
form a subspace, and one can exchange the two differences. So if
a vector belongs to one component span and to the sum of the others
it has zero mixed second difference with every component, hence
with all directions. It is zero modulo L. There are thus <=n
components. Try every assignment of them to the two sides and
every allocation of dim L dimensions between the two sides, checking
the specified dimensions. This takes poly(N) time, including the
pair scans for the weight test.

**Printing, including arbitrary radical directions.** On L the
map z -> P(z)=Delta_z P is linear injective. Choose any linear section
of X/L and split off P(L) in the output, using corresponding bases.
In the correct component grouping P in these coordinates has form

    (x,y,z) -> (U(x)+V(y), z+p(x)+q(y)),                          (6)

where x,y index the two subspaces in X/L and z indexes L. This
follows also for arbitrary linear lifts since changing lifts contributes
only in P(L). The quotient map is bijective, since P carries full
L-cosets to full P(L)-cosets. All functions are the corresponding
restrictions, obtainable from the table. Perform the additions to
z first with equality-controlled flips on x alone or y alone;
this costs poly(n)(A+B) even if dim L is large. There is a spare
bit for each such flip eventually by min(a,c)>=k.

Put a'=dim x, c'=dim y. Then span U has dimension at most a'+h_1
and span V at most c'+h_2, since P(L intersect Xi) is in D_i
and disappears on passage to the quotient.
Let the actual excess dimensions be b_1,b_2; they are nonnegative
by injectivity. Their sum is the dimension of the intersection
of the two spans, since together they span the quotient output.
Take complements of the intersection in each span, then allocate
b_2 dimensions of the intersection to the first bank and b_1 to
the second. This gives bank sizes a',c'. Each side sends only
its contribution in the other side's intersection coordinates,
in total b_1+b_2<=h0 bits. Put the z bits, now unchanged by the
remaining map, into the banks to restore sizes a,c. The graph
rank of this remaining map is <=2^h0 by the rectangle argument
of Q31, so (1) holds. The earlier shear on z is a separate
printed step, not charged to the rank. Origin, basis choices and
all tests are deterministic on the table. A zero-dimensional
quotient or one empty summand in it causes no difficulty.

## 6. Worst case: one-way communication and one closed direction

Assume now that in some affine input and output coordinates

    P(x,y) = (F(x), G_(m(x))(y)),                                (7)

where F and the G_s are arbitrary permutations, and m has at most
2^t values. This permits any internal computation on both banks.
Require t+k<=a. On the receiving bank suppose one nonzero input
direction generates a common block of dimension >=k under the rule
below for the actually used G_s. No origin, split, or message table
is supplied. For instance this holds if the only common input/output
subspace pairs on the receiving bank, with cosets carried to cosets
by all the G_s, are the trivial pair and the full pair, with c>=k.

**Closure rule.** From an input direction take its span K and start
the output space H at zero. Adjoin to H all differences of images
of points differing by an element of K. Adjoin to K all differences
of preimages of points differing by an element of H. Repeat, taking
spans until stationary. In the hypothesis apply this rule to all
the G_s at once, taking differences **within** a single permutation
at a time. In the compiler apply it just to P and try all nonzero
directions. Both spaces grow monotonically, and at termination P
carries each K-coset onto one H-coset by the two inclusions, so
their dimensions are equal. Starting in the true receiving bank,
every step stays in the corresponding banks and is precisely the
common rule on the G_s. For the inverse step this uses bijectivity
of F. Thus some tried pair lies entirely on those banks and has
dimension b>=k.

**Alignments and price.** Use canonical coordinates for a candidate
pair, labeling both cosets and their internal points by linear
coordinates. P pairs whole cosets by a permutation pi; each restriction
is a permutation on b bits. For each such local table take the first
representative under independent pre- and post-XOR translations,
enumerating all 2^(2b) choices. The two sets of translations are
cheap: at most one per coset, on each side, by controlled additions
of constants. They are essential because an arbitrary complement
may select different origins in the true receiving coordinates for
every value of x.

For the successful pair the number of different representatives is
at most

    2^t 2^(c-b).                                                  (8)

Indeed before the change of origins a restriction depends only on
the message and the receiving input coset in Y/K. Linear identifications
of the internal b-bit coordinates on each end are common to all
cosets and hence do not increase that number. This proves (8)
without finding the larger receiving bank.

The aligned graph has rank at most the number of representatives:
take one tensor term per representative, using the restricted graph
of pi on one bank and the representative on the other. When this
is too high for (1), the special form still suffices. Group whole
cosets by representative, transpose each v by 2^b rectangle for v
copies, permute its 2^b intervals of length v once, and transpose
back. Order the output cosets, incorporating pi. By
[Q25 Section 2](../rooted-types.md) the cost with discrepancies is

    poly(n) (2^(n-b) + 2^b * number of representatives)
      <= poly(n) (2^(n-b) + 2^(t+c)) <= poly(n) N/2^k.

Use the actual computed size in this test. Correct once at the
end by the sparse even rule. As in [the transport note](transport.md),
neither an arbitrary odd intermediate ordering nor a spare clean
wire is assumed available. If all common closures have small
dimension the argument does not guarantee a large enough block.

## 7. Cost, comparison, and gap

Use the first successful table construction with fixed ties and
verification. All lists, tuple lengths, component assignments,
linear basis choices and scans cost bounded poly(N,s) work, for
fixed lambda. The only probabilistic analysis is of an explicit
family in Sections 3-4; it is not part of the compiler. Affine
changes use poly(n) positive NCT letters. Q31 supplies its same-wire
assembly, including the dependencies stated there, at eventual
length 2^floor((1-lambda/400)n). In Section 5 the separate shear
cost is <=poly(n) N/2^k, absorbed in the same budget using the
unpadded Q31 estimate poly(n) N/2^floor(floor(k/2)/100); pad
only once. Section 6 fits directly. Use Q31's finite conventions:
allow six positions of slack, at least s(n)+6 before the eventual
length for n>=2, fixed finite enumeration, n=0 empty and n=1 the
shortest spelling with its parity exception. For n>=4 the original
letters are even. Outside the qualifying class use the padded
original on failure, with correctness and length only. On the
qualifying endpoints the full list including padding is identical
for every spelling and any number of fresh calls.

**First open step.** For an arbitrary endpoint even the existence
of a low-rank split with affine changes is not established. For a
worst-case low-rank interior behind unknown affine changes, the
remaining chart issue in Section 1 is to handle frequent differences
involving both banks on one side, or, at the full (1) threshold,
a failure of the large sets in Section 2 to span. For example
identity has many frequent mixed differences although it is easy
by Section 5. There is no claim of an arbitrary-endpoint
compiler or a strict separation from all previous sufficient tests.
