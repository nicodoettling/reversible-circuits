# Q91. One random phase bit and a neighboring input

20 December 2026. **Author reduction; missing short publisher.**
[December B](plan.md), [Q90](plain-pivot.md). This is an
alternative implementation target for the missing column step.
There is no need to compare Q90's naked column tables directly,
to give out their entries, or to compute full residues. Only
the new publisher below is missing at the scalar stage. It is
a construction task, **not an assumption**.

The fresh query is uniform. The accuracy test asks for positive
correlation at one random position in an entirely independent
random matrix. The comparison test is for one change of a
uniform query by a supplied vector (one of two step sizes).
It includes that vector and both queries. Both experiments have
one mode, no circuit descriptions inside the algorithm and no
lists of points. The conclusion would handle all the shallow
formulas of the [array handoff](binary-route/array.md), not
only a subclass with a public branch dictionary.

## 1. Short program to construct

Use n/4<=h<=n-3, I=2^floor(h/2), J=2^ceil(h/2), N=2^n,
d=n^C as in Q29 for sufficiently large fixed C. Set

    ell = 2 ceil(n^4/2),        q = 2^ell,
    p = 2^floor(ell/4),         M = q/p,        B = 2^(n^2).

All address products use standard representatives unless
indicated. A W-box is uniform on the integers [-W/2,W/2).
Write top(z) for the leading bit of the residue modulo q.
Multiplication by M embeds the *additive* group modulo p
in that modulo q. The matrix comparison modulus for selection
is now the raw one q, with no second primitive modulus.

A public input is an I by (d+1) matrix Z over Z/q. The private
input is a single (d+1)-column x over that ring. Construct a
bounded poly(N) issuer P(Z;x) of a fixed-length five-state
list on a row i. All tapes should produce a valid bit on
consistent public inputs (identity or the fixed 5-cycle as
a whole permutation, rightmost acts first). Arbitrary Boolean
output via a fixed cheap conversion is equivalent here. Allow
the [Q10 Section 6](point-slot.md) public input convention:
a common schedule reads row index bits, bits of Z_i, or bits
of a poly(N)-time public table computed from Z alone. The
schedule must not depend on x or vary by column. The choice
pairs of even permutations are the program. Price at most
I^(1-gamma) letters for some fixed 0<gamma<1, with subpower
overheads admissible by reducing gamma.

* **Accuracy.** Take Z and x independently uniform, i uniform
  in [I], and fresh issuer coins. For an explicit
  1>=delta>=2^(-o(n)), require

      E (-1)^(P(Z;x)(i) XOR top(Z_i x)) >= delta.                (91.1)

  This is a joint average. No lower bound at every Z or x,
  and no accuracy on a specially prepared matrix, is required.

* **Comparison.** Fix a row a and step b in {1,p}. Draw the
  first d columns L of Z independently uniform, t uniform of
  length d, and eta an independent I-column of B-boxes. Set

      Z = ( L | L t + eta - M e_a ),    v=(t;-1).
      Z v = M e_a - eta.                                         (91.2)

  For independent uniform x compare the complete programs issued
  on x and x+b v, with Z,v,eta,a,b,x and both queries supplied
  to the observer. Seek gap beta negligible in N at each enlarged
  nonuniform poly(N) size, averaged over this exact generation.
  This is not a request for indistinguishability of the two
  queries themselves. The issuer receives none of v,eta,a,b
  or the other query. It never has to decide whether there is a
  change. Reversing a step is free by translating uniform x.

The two step sizes address small errors and carries respectively.
Their contractions with Z are small modulo q for quite different
reasons. One cannot charge p single steps: p is superpolynomial
in N. It is permissible instead to ask for a uniform random a,b
disclosed in the test. Loss 2 I restores the displayed form by
testing only the desired choice and otherwise returning a constant.
Shared public preprocessing may be deterministic; fresh public
tapes independent of Z,x also work when covered by both tests.
Price the preprocessing table via the actual bit lookups in
Section 5, not by giving it to a five-state machine for free.

## 2. A small coefficient and a small carry

Use [Q29 Section 2](shift-bit.md) with its unencoded publication
P0 alone. Its raw comparison cost is b_raw=(29.3). The standard
inputs to that proof are ordinary decision LWE at (d-1,d) with
modulus q, error mass proportional to exp(-pi z^2/d^2),
(k+1)ell+4 n^2 samples at each dimension k, and gap negligible
in N at each enlarged nonuniform poly(N) size. Raw arithmetic
gives public U_i(j), w_j and private d-rows alpha_i with

    U_i(j)=alpha_i w_j+(q/2) f(i,j)+e0_ij  mod q,
    |e0_ij|<=2^(2 n^2) eventually.

The raw comparison does not expose alpha_a. It permits generating
other rows with known coins on the received public matrices.
Use the binary rounding idea of [the Q89 review, Section 4](
review-q9-q11/two-column-shift.md), here with exact dyadic scales.
Put r=d ell, X_i=bits(alpha_i) in little-endian blocks and let

    A_j(u,l) = floor( (2^l w_j(u) mod q) / M ),      0<=l<ell,
    T_i(j)   = floor( U_i(j) / M ),
    Y_i(j)   = T_i(j) - (p/2) f(i,j).

The first two are public; the last uses the common truth table
in the proof. In ordinary integers write

    Y_i(j) - X_i A_j = e_ij + p c_ij,
    |e_ij| <= r+2,      |c_ij| <= r+3.                           (91.3)

Indeed replace each selected coefficient and U by M times
its floor plus its remainder before dividing the raw identity
by M. The remainders cost less than r+1 and |e0_ij|/M<1
eventually. The remaining multiple of p is an integer; use
the least centered remainder for e. The carry bound follows
from 0<=X_i A_j<=r(p-1) and -p/2<=Y_i(j)<p. Thus **both**
coefficients needed to translate a mask are polynomial in n,
even at wraps. No truth bits are needed by the actual rounding.

## 3. One record, one vote

Issue P0, draw Z uniform as in (91.1), and sample a uniform
(d+1) by r matrix S modulo q. Set D=p^2. Draw independent
D-box r-rows D_i and publish

    R_i = M X_i - Z_i S + D_i     mod q.                          (91.4)

Independently for each column j draw a uniform (d+1)-column
x_j. Publish

    K_j = S A_j - x_j      mod q,     P(Z;x_j).                  (91.5)

No standalone x, X, S or errors. At (i,j) XOR the published
program's bit with

    top( M T_i(j) - R_i A_j - Z_i K_j ).

The argument of top equals

    Z_i x_j + (q/2) f(i,j) + M e_ij - D_i A_j    mod q.           (91.6)

The signed error has magnitude <=E=M(r+2)+r D p. Thus the
leading bit agrees with top(Z_i x_j) XOR f unless the first
term is near one of the two endpoints. Given x_j with an
odd entry and a uniform row Z_i, that term is uniform modulo
q. Allowing all exceptional x_j, the probability of a bad
boundary is at most

    nu=2^(-(d+1)) + (4 E+4)/q.

Both terms are negligible in N. This does not assume that
the boundary event and the issuer's prediction are independent.

To obtain the accuracy average for **every** fixed address,
use an independent uniform cyclic shift of the row names per
record. Work in the shifted order for (91.4)-(91.5) and the
query; the actual row in P0 and the truth table is unchanged.
The shift uses log2 I fair bits. Thus at every fixed (i,j)
the sign against the true bit has mean >=delta-2 nu>=delta/2
eventually. The two inputs of (91.1) are exactly independent
uniform, even conditional on the raw record. There is no
need to infer conditional accuracy on an atypical query.
The estimate uses the actual correct truth row, not a row
of any comparison distribution.

## 4. Whole-record comparison

Change only the spelling at row a, preserving its truth row;
fix the row renaming in the comparison. Program Z as in (91.2)
at the resulting row. The total price to do so is b_sel from
[Q90 Section 1](plain-pivot.md) with Q replaced by q and m0
by (d+1)ell+4 n^2. The ordinary comparison supplies L and the
last column before the known subtraction. All X_i are still
known in this change. Neither v nor any error from (91.2) is
needed to issue the mask programs or any public data.

Restart with the numerical variables of (91.2). Keep K_j
unchanged and switch each private mask program to the query

    x'_j = x_j + v (e_aj + p c_aj).                              (91.7)

For each j use r+2 slots for signed unit moves and r+3 for
signed p moves. Idle slots do nothing. For one used slot the
base supplied by (91.2) is its earlier query for a positive
move or later query for a negative one. Conditional on the
other coins chosen before x_j, both queries are uniform. The
reduction knows the total earlier displacement, v and both
queries, so can recompute the original x_j to generate K_j.
It can generate the remaining programs from their current
queries and all other fields. This includes the raw formulas
and both full input descriptions. The choice of signs and
number of active slots uses (91.3) on the genuine data only,
independently of Z,x. Fixing those independent data and using
the appropriate sign, then averaging, costs at most

    J (2r+5) beta.

In particular no comparison conditioned on the success of the
other programs is required. No information about the coins
of the challenged issuer is needed.

Now sample x'_j first, independently uniformly, conditional on
everything except the query-generation and issuer coins.
Substitute the original x in (91.5) and use the exact reindexing

    S = S0 + v X_a.

This is a translation of the full uniform matrix at fixed raw
data, program direction and query values. The changed record is

    K_j = S0 A_j + v Y_a(j) - x'_j,
    R_i = M 1[i!=a] X_i - Z_i S0 + eta_i X_a + D_i.               (91.8)

Indeed x_j=x'_j-v(Y_a(j)-X_a A_j), so the two occurrences
of v X_a A_j in K cancel. In R the sign of eta is positive
because Z_i v=M 1[i=a]-eta_i. Remove the eta_i X_a terms by
translating the independent D-boxes at total cost <=I r B/D,
since all X entries are bits. There is **no** box translation
in the columns. On the modified law the simulated columns use
the known common f and public arithmetic on the received P0.
The row data outside a use their own known secrets. No X_a
remains. Apply the raw comparison b_raw, with the same formulas
on arbitrary intermediate transcripts, and reverse the changes
on the other spelling. The single-record gap after all rows is

    I (2 b_sel + 2 J (2r+5) beta + 2 I r B/D + b_raw).           (91.9)

Use the enlarged test sizes covering every other issued field,
public calculations, any additional fresh samples, postprocessing,
and given descriptions, all polynomial in N. The b_sel and
b_raw terms are independent ordinary input bounds, not statements
about secret-dependent additional issuances.

## 5. From weak bits to a verified scalar program

Issue the next odd number at least 32 n^2/delta^2 of independent
records. A conservative explicit dyadic lower bound on delta
suffices. Use independent shifts, publications and coins.
At each address Hoeffding's inequality bounds majority failure
by exp(-4 n^2) eventually; union bound over at most N addresses.
One may implement majority by carry-save counting, final addition
and comparison, at bounded fan-in depth O(log n+log(1/delta))=o(n).
This repetition is for **correctness**. It costs its multiplicity
times (91.9) in comparison by telescoping independent records,
before any verification or fallback.

For each record use the fixed shared instruction schedule from
Section 1. At one instruction position look up its two even
permutation choices by j at cost poly(n) J and the public input
bit by the actual row at cost poly(n) I. Both are whole-product
Boolean lookups: concatenate mutually exclusive equality tests,
each a balanced tree with polynomial five-state cost. Use the
constant-size rule of Q10 Section 6 to apply the selected even
permutation, including all products of 5-cycles. Only one public
bit table is needed at that position, and the column entries
are used as literal public data. No table of size I J is
addressed by the emitted program. The total price is

    poly(n) (I+J) I^(1-gamma) = 2^((1-gamma/2)h+o(n)).

The other operand of the XOR, including Z_i K_j, uses just
public row/column scans with poly(n) arithmetic and the raw
P0 computation of depth o(n) above scans. Consistent lookup
inputs are used even on wrong predictions. XORS and majority
above these calls cost a further 2^o(n) factor by unfolding
and the whole-product commutator construction. Count inverse
copies and all literals. Retain any fixed strict slack in
the exponent, e.g. gamma/4. Use fixed padding for every
instruction including inactive choices.

Exhaustively verify the resulting scalar program on all
addresses and all five states. On any failure use the direct
shallow formula conversion of the actual input, with the same
public length. This costs at most twice the honest failure
bound in comparison; intermediate programs in Section 4 need
not verify. A finite initial range can use direct public truth
tables. All procedures have bounded poly(N) generation, including
the supplied issuer, verification, conversion and all coins.
Fresh scalar calls telescope at their requested multiplicity.

**Scope.** This is a sufficient computational construction target,
not a new security premise. The short issuer in Section 1 with
both properties remains to be constructed. Pointwise accurate
plaintext addition does not provide its joint comparison, and
a constant program that ignores x supplies no positive bias.
The existing Q90 proof for preselected rows does not provide
this issuer. Even a successful scalar step would still require
checking the [array](binary-route/array.md) and [same-wire](
review-q9-q11/outer.md) stages against the full goal.

## 6. Alternative: one kind of move, no marked output displacement

Here is a second sufficient problem, **not an implication about
the unconstructed issuer in Section 1**. Spend one extra column
and allow a second, narrower relation in the comparison. The
translation on which programs have to compare now has iid
centered errors at *every* row, with no distinguished position,
multiplier, or carry. Only the narrower relation still has a
distinguished position. The following reduction bounds the
complete comparison cost by two calls per column even when the
discrepancy is large.

Use width d+2 throughout the new issuer, (91.4) and (91.5).
Keep the same independent accuracy requirement, program price
and quantification as (91.1). For the new comparison draw
L,t,eta as in (91.2). Independently sample a uniform d-column
t2, uniform scalar s and I independent W-box entries zeta, with

    W = M 2^(2 n^2) < q eventually.
    y = L t + eta - M e_a,        z = L t2 + s y + zeta,
    Z = ( L | y | z ),            v=(t;-1;0),       w=(t2;s;-1).

Thus Z v=M e_a-eta, Z w=-zeta. For independent uniform x
the sole desired comparison is

    P(Z;x)    versus    P(Z;x+w).                                (91.10)

Give the test both queries and **all** the displayed generation
data, including both relations. The issuer receives Z and its
one query, no extra mode. Write beta2 for the actual gap one
would have to bound by construction. The new comparison does
not follow simply by omitting the narrow relation from the test.

To program Z for this proof, first program y as in Section 4
while keeping z uniform. Then use an ordinary input on L for
the z response with W-boxes and add the known s y. At this
step regenerate the whole first response on the supplied L
with known t,eta. The same binary sample expansion works with
W instead of B. Call that bound b_wide. No hidden numerical
secret of either comparison is needed by its context. Nothing
in the real implementation requires generating either relation.

At column j write b=e_aj+p c_aj. Replace the single program by

    P(Z;x)  -->  P(Z;x+w)  -->  P(Z;x+b v),                     (91.11)

keeping K and every other field unchanged. For the first move
the comparison is literal. For the second set

    x' = x+b v,     t2'=t2-b t,     s'=s+b,
    w' = w-b v,     zeta'=zeta+M e_aj e_a-b eta  mod q.

Then x'+w'=x+w and

    L t2' + s' y + zeta' = z.

Indeed the non-noise part changed by b(y-L t)=b(eta-M e_a)
and b M=M e_aj modulo q. At fixed narrow data and raw tapes,
x',t2',s' remain independent uniform by translation. The cost
of replacing zeta' by fresh W-boxes is at most

    tau = ((r+2) M + I (r+3)(1+p) B) / W.

Use this cost on **both** endpoints of the second move. It
is negligible in N. The first summand has no factor p despite
the large carry, and only one row contributes to it. Box shifts
are performed on the circle; no assumption on conditioning
after observing the shifted response is needed.

Now apply (91.10) backwards using x',w'. Reconstruct x=x'-b v
for K, and use the given v for all masks previously shifted.
The intermediate w from (91.11) is not retained anywhere
else, nor is any earlier program retained alongside a changed
one. In particular there is no need to apply a comparison in
the presence of an additional unsupplied relation. The total
cost of the two moves is <=2 beta2+2 tau. Reindex S and the
private queries as in (91.8); v has the same contraction.
The full alternative to (91.9) is

    I (2(b_sel+b_wide) + 4 J (beta2+tau) + 2 I r B/D + b_raw).

The reading argument and output price are unchanged up to the
dimension and a smaller exceptional probability for even queries.
The proof also works for a supplied deterministic discrepancy
b whose product b Z v has total centered one-norm o(W) with
the necessary negligible rate, provided b is available at the
specified pre-program stages and independent of the wide coins.
In our application (91.3) ensures exactly this. This last
reduction uses only forward changes of the generated records.
It does not posit a new auxiliary-input hardness assumption.
Constructing either short issuer remains open.
