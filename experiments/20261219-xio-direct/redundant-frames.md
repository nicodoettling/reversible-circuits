# Q47. Constant average bit error at every address suffices

20 December 2026. **Author proof of a further reduction. Unresolved
publisher.** Same [target](plan.md), orientation, paths, parameters
and generator comparison as [Q46](rectangular-transfer.md). The
following changes only the utility required of the one-bit publisher.
There is no assumption of independent errors between entries. In
particular, the rates below do not shrink with the number T of
slots, the number J of addresses, or n.

Use (46.1)-(46.4) with **both** vectors ordinary, never constants.
The new utility condition is: for each allowed ordinary B and every
fixed j, over both independent ordinary vector descriptions,
including the public columns, and fresh publisher coins,

    Pr[printed bit differs from u(j)^T B(j) v(j)] <= 1/2000.       (47.1)

Read one fixed bit of the issued five-state permutation on which
the two desired permutations differ (complement if necessary).
Thus even a malformed whole product on this address is allowed
if this reading is correct. Convert the output to the required
whole-product predicate by a constant-size relabeling construction
as detailed below, or require identity or Z even on erroneous
answers. The comparison beta remains on complete programs with
the Q46 side information, not on this single reading. **No
condition given any individual vector or seed is imposed.**
It suffices for (47.1) to hold on the ordinary root slot types
and identity; no utility at intermediate slots is used.

## 1. Sampling and concentration

Take w=d+n^2 as in Q46. Use both random frames Y_i (w by d)
and X_i (d by w) at *all* boundaries i=0,...,T, including the
two ends. Compile the w by w arrays of bit programs for

    E_i = Y_(i-1) B_i X_i      (1<=i<=T),
    C_i = Y_i X_i              (0<=i<=T).

Denote the observed bit matrices by hats. In addition make X_0,Y_0
and X_T,Y_T available for exact use as frames. Their keys never
change under a Q35 move. At the ends the clear evaluation in Q46
Section 1 costs poly(n) k per bit before packing, so use the
smaller of gamma and 1/2 for the length saving. No inner keys
are printed. There are no outside constant-vector comparisons.
The proof of Q46 Section 3 applies unchanged, including when a
changed publication has an end partner: the partner key is given
in that comparison. All arrays and programs are bounded and
totalized irrespective of passing any test.

Fix one row and one j. Each true frame contains each d-bit vector
with frequency in [0.98,1.02] times 2^(-d), except with negligible
probability. Indeed substitute w independent uniform vectors using
<=w eta for this event on that frame alone, then use a binomial
tail and union bound over the constant 2^d types. For a type with
probability 2^(-d), a relative .02 deviation costs at most
2 exp(-.02^2 w 2^(-d)/3). In particular every nonzero linear
combination of the d coordinates has weight at least .49 w.
Constants here are asymptotic and very large at d=50.

Every observed matrix has relative Hamming error <=e=.001 except
with probability <=w exp(-2 w (.0005)^2). For each separately,
partition the w^2 entries by column minus row modulo w. Within
any one class the w entries use disjoint independent vector data
and independent tapes, so (47.1) and the bounded-sum tail apply.
A union bound over these classes suffices; no independence across
classes, matrices, compiler rows or j is used. This step uses
the matching argument of the [Q45 review](review-q9-q11/transfer.md)
but needs no selection of a good path. The whole failure bound
is the sum over <=2 I J (T+1) frames and <=2 I J (T+1) matrices,
negligible in N. We now argue deterministically on this event.

## 2. A local binary code calculation

Use relative Hamming distance throughout. Write C=Y X at one
inner boundary. Given just its noisy matrix, construct a frame
U,V of shapes w by d and d by w as follows. Ties in this
algorithm and below are deterministic.

1. Enumerate ordered choices of one row index of the observed
   matrix for each of the 2^d binary row labels y. For each
   column separately, find the v minimizing disagreements
   of y v with the chosen entry over these 2^d indices. Use
   these v as the columns of V. Require every nonzero linear
   combination of its coordinates to have weight >=.45 w.
2. With this V choose each row of U to minimize discrepancies
   with the corresponding observed row in U V. Retain a pair
   with distance from U V to the observed C at most 6e.
   On no such pair use a fixed default.

**Existence.** For the proof only choose a minimum-error row
of each true type y in Y. Their mean row error with equal types
weighted uniformly is <=e/.98. The 2^d candidate dot products
for a fixed column label v form a word indexed by y; two distinct
labels disagree on exactly half the y's. Thus an incorrect v
requires that column's sample error to be >=1/4. The resulting
V differs from X in <=4e/.98 of its columns. This preserves the
.45 weight bound and gives distance from Y V to the observation
<=e+4e/.98<6e. Minimizing row by row cannot increase that distance.

**Alignment.** For any retained pair there is an invertible linear
map P on row coordinates such that

    U agrees with Y P on at least .93 of its rows,
    V agrees with P^(-1) X on more than .983 of its columns.      (47.2)

Indeed U V differs from Y X on at most 7e. Call a row good if
their row distance is <.10. At most .07 of rows are not good.
On good rows the correspondence y -> u is a well-defined
injection. Equal y with unequal u would give distance >=.45
between the two predicted rows, whereas they are at distance
<.20. Equal u with unequal y similarly contradicts .49.
More generally any zero sum of at most four good y's maps to
a zero sum of the corresponding u's, since the total error is
<.40. The set D of good types y has density >=1-.07/.98>2/3.

Here is the extension argument to avoid assuming a change of
basis. For any z write z=y+y' with y,y' in D, possible by
density. Set L(z)=u(y)+u(y'); four-term preservation proves
well-definedness. For any z,t choose a with a,a+z,a+z+t in D,
possible by the strict density bound. These three representatives
give L(z)+L(t)=L(z+t). The three-term relation gives L(y)=u(y)
on D. Injectivity there and density >1/2 make L invertible:
a nonzero kernel shift would have a pair of endpoints in D.
Write L(y)=y P. This proves the first part of (47.2). Every
column where P V differs from X contributes errors on at least
.49-.07=.42 of the rows, by the first part and the weight
bound on Y. Their fraction is <=.007/.42<.017. This proves
the second part. In particular every nonzero combination in U
has weight >=.42 w. There is no need to identify P.

At boundaries 0,T use the true frames U=Y,V=X with P=I.

## 3. Correct the transitions first

At slot i choose a binary d by d matrix D_i minimizing distance
of U_(i-1) D_i V_i to the observed E_i. By (47.2) the matrix

    P_(i-1)^(-1) B_i P_i

attains distance <=.07+.017+.001=.088. Two distinct choices
have relative distance at least .42 times .45 = .189 from each
other: a nonzero difference maps at least .45 of V's columns
to nonzero vectors, each of weight >=.42 w after applying U.
Since .176<.189 the displayed matrix is selected uniquely.
Multiply **these** d by d matrices in order. The unknown changes
of basis telescope exactly, with identity at the two ends.
There is no sum of T local approximation errors in the output
and no choice of bases coordinated by enumerating a length-T path.

To turn an arbitrary observed A5 product into a whole-product
indicator at constant cost, regard that product as a variable Z0.
For distinct p,q in A5, the normal closure in A5 of p q^(-1)
is A5 by simplicity. Thus a bounded product of conjugates of
Z0 q^(-1) and their inverses gives a specified 5-cycle at p
and identity at q. To get an indicator of equality to p, take
the iterated balanced commutator over all q!=p, choosing the
target cycles bottom-up or by relabeling as in Q45. At p it
has the prescribed cycle, and at any other point one identity
leaf forces identity at the root. Concatenate disjoint indicators
of the desired reading. The needed normal closure fact can also
be checked by a fixed enumeration; the group never grows.
Each occurrence can use the original list or its reversed inverse.

Enumeration of w^(2^d) representative tuples and all choices
over d-dimensional vectors or matrices takes polynomial work
in n at fixed d. The tests and selections have O(log n)
bounded fan-in depth: use binary trees of carry-save counts,
a final parallel addition and comparison by first differing bit,
and parallel first-passing-index tests. There are only constantly
many dependent rounds before the balanced ordered product.
Thus the depth on top of entry programs is O(log n+log(T+1)),
and Q46's bound and comparison, with the new endpoint failure
sum, still yield SC for any fixed saving below
min(gamma,1/2)/2. The exact full-address check and endpoint
fallback, all polynomial enlargements, repeated calls and
downstream obligations are as in Q45-Q46.

**Remaining gap.** (47.1) is pointwise in the address, but only
an average over ordinary inputs and publisher coins. It need not
hold for each key, conditional on any mask value, or on every
address simultaneously for a single call. No proof here gives a
short publisher satisfying (46.4) even at this relaxed utility.
The decoder uses only the issued arrays and ordinary outside
data. It performs no computation on cryptographic secret keys.

## 4. Even address-averaged error, at a constant price

The following variant avoids a worst-address guarantee. It uses
the particular **root** syntax of Q35 (not its path syntax).
Root letters are constants or one-bit choices: constants, the
embedded five-state choices of a letter or its inverse at one
position, and padding. Use a fixed finite set of constant types
and a fixed finite set of one-bit types, closed under complement
of the tested bit and substitution of a constant. These sets
do not grow with b apart from the choice of position. Include
the identity for every C. Write p_B(j) for the left side of
(47.1) on an ordinary pair. Define

    p0(j) = maximum over constant types of p_B(j),
    p_l(j) = maximum over one-bit types at position l of p_B(j).

Put gamma0=min(gamma,1/2), choose a rational 0<z<1/2 with
H_2(z)+z<gamma0, and suppose

    mean_j [p0(j) + (1/b) sum_l p_l(j)] <= z / 32000.            (47.3)

This is a fixed positive tolerance independent of n, for every
fixed positive gamma. In particular vanishing mean error per
type uniformly over positions suffices, without any specified
rate. The same holds for mean over positions for each one-bit
type, since the finite maximum is bounded by the sum. The local
comparison in Q46 is **unchanged**.

Estimate these probabilities from independent ordinary *utility*
evaluations, without the source descriptions, at all J addresses
and all root types. Use e.g. ceil(10^10 n^2) repetitions per type.
The bounded-sum tail and union bound over J times O(b+1) events
give simultaneous error <=1/16000 except with negligible
probability. This is bounded polynomial work in N. It is not a
test of any computational security premise. A type is bad at j
if its estimate exceeds 1/4000. Discard addresses with a bad
constant type or more than floor(z b) positions having some bad
one-bit type. When estimates are accurate the discarded fraction
is <=1/6: every discarded address contributes more than
3 z /16000 inside the mean. Every retained type used below has
actual error at most 5/16000<1/2000.

Independently choose n^2 uniform bit offsets t. For every original
column j designate the first offset for which j'=j+t (binary XOR)
is retained, if any. The probability of any missing designation
on accurate estimates is <=J (1/6)^(n^2). The offset, bad-position
set and bits there at j' depend only on public parameters, fresh
data and j. They are **independent of the supplied description**.

For each offset, each subset E of at most floor(z b) positions
and each valuation a of E, compile the scalar function at
(r, j'+t) after substituting j'_E=a. Keep b as the full internal
address width even for a restriction. Substitution changes a
one-bit letter at a bad position to a constant; the addressing
of H is not restricted. Use independent frames and issuances
per copy. Each pair of restricted functions agrees on its entire
b-bit domain. Thus the usual paths and comparison apply to the
**unverified** outputs of *all* copies. Use the Q47 decoding,
and at j take the designated copy with E the bad positions at j'
and a=j'_E. All its root types meet (47.1) there. Concentration
in Section 1 need only be applied at designated addresses: given
the preliminary data the fresh publications are ordinary. No
accuracy on other addresses of these copies is needed.

Reindex the bit lookups in each copy by the fixed XOR offset
(swapping appropriate branches). To select exactly one copy
use the public designation indicator on j, costing poly(n) J
letters, and whole-product AND with that copy's result, then
concatenate. Define a default for missing designations. Verify
and fall back only after assembly. In particular do **not** check
or replace a restricted program based on its unused addresses.
There are at most

    n^2 2^((H_2(z)+z)b)

copies. The one-call gap is bounded by their number times the
polynomial Q46 comparison cost per copy, plus the endpoint
failure bounds above. Time and test sizes remain polynomial
in N, and the final pre-padding length is at most

    2^(h - (gamma0-H_2(z)-z)b + o(n)).

This leaves a fixed positive saving. The tolerance does not
itself yield an issuer: in particular a table good on a small
random sample of addresses alone need not satisfy (47.3).

## 5. Stronger combined variant

Use the [independent alternating-dual proof](review-q9-q11/rectangular.md)
Sections 2-4 instead of Sections 1-3. Its fixed-address tolerance
is any fixed p_0<1/16, with gamma0=gamma (take gamma<=1). It
also permits independent scalar keys and a change to just one
component as specified there. This is a separate comparison
task with the same scope, not an inference about descriptions
using other keys.

**Combining the two proofs.** Retain the construction of Section 4
with these changes. Include inverse-transposes of the finite
root types and constants. Replace the right side of (47.3) by
z/128. Use estimation error .005 and classify at threshold .05.
The discarded fraction is <1/5 because every discarded address
contributes more than .045 z. Every retained type used there
has error <=.055 <1/16. Use p_0=.055 in the alternating proof.
At fixed designated j' the conditional recursion requires only
these types. The changing intermediate layouts need no accuracy
and the ordinary public selectors do not use any of their data.
All compilation and comparison losses remain polynomial and the
length exponent in Section 4 uses gamma0=gamma. This covers a
positive *address-averaged* error, with the choice of z charged
against the saving; it does not assert an address-averaged 1/16.

**Coordinator check.** In that proof, B -> B^(-T) preserves
the order of factors. At a cut adjacent to an even slot, the
other slot uses the opposite transvection orientation, not the
same (generally nonsymmetric) matrix. For the edge relation,
if alpha<D/2 and beta>=D/2, then

    D alpha + beta (D-2 alpha) >= D^2/2 > 2 p_2.

This proves propagation for *every* passing pair. In recursion,
good relations share the same true boundary panels; their
compositions and a majority of which two are good preserve both
acceptance of the true pair and rejection of all forbidden pairs.
All children have length >=2, so no base edge has two already
fixed panels. Three trials are independent conditional on the
two given regular panels; the proof uses a union bound (not
independence) on the two subintervals sharing the same middle.
One may choose a public constant width by first replacing
1/2-eta-D in the tail bound by (1/2-D)/2 for all sufficiently
large n, so it is independent of any unknown negligible rate.
There is no amplification of the comparison beta here. Both
versions still need a publisher and proof of security.
