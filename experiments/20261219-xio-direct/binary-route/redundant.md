# Q47 review: redundant frames

20 December 2026. **Verdict: keep, conditional.** No blocking gap
found in [Q47](../redundant-frames.md) Sections 1-3 as reviewed at
[T0](redundant-checkpoint.md). Sections 2-4 below are new internal
proofs, not an external certification. In particular **1/50** in
place of 1/2000 in (47.1) suffices by changing the local reader.
At the original rate there is a simpler linear list of row blocks.
Only operations on the public bit arrays and ordinary outside data
are used. No assumption on error independence beyond the ordinary
sampling model; no statement about a supplied individual vector.

Use the [December B](../plan.md) target, [Q45](../row-transfer.md)
addresses and [Q46](../rectangular-transfer.md) one-bit format.
This is the conditional [SC](array.md) handoff on n/4<=h<=n-3,
not the outer theorem or a uniform-fiber claim. The generated
complete-program comparison (46.4) and short publisher are **open**.
Retain the same black-box generator input, no other premise.

## 1. Audit and explicit charges

Write d=50, w=d+n^2, b=floor(h/2), I=2^(h-b), J=2^b, T>=1
as in Q45 (allow a dummy identity if needed). Fix a deterministic
ordinary root, one row and one j, before sampling. The full ordinary
descriptions of the w left and w right vectors of a matrix are
independent, including the individual public columns. On any cyclic
diagonal, those descriptions and the fresh publication tapes are
disjoint by entry. This is independence **before** testing frame
balance, conditioning on a public column, or selecting anything.
It is not independence on the w^2 entries. For example, errors
depending only on a left description may repeat across an entire
row of a matrix. No conditional product estimate is needed.

Let p be the pointwise upper bound on the ordinary marginal error,
e>p the matrix threshold, and write

    f = w eta + 2^(d+1) exp(-.02^2 w 2^(-d)/3),
    a = w exp(-2 w (e-p)^2),
    F = I J (2(T+1) f + (2T+1) a).

For f use the Q46 black-box replacement on that one frame's
frequency predicate, followed by the binomial tail on the uniform
side. For a use the independent bounded-sum tail on each diagonal
and sum: if every diagonal passes, their mean passes. No generator
replacement is made for this latter event. F bounds failure at
one ordinary endpoint, counting 2(T+1) frames and 2T+1 matrices.
Both errors are negligible in N at fixed d and fixed positive
slack, even after the IJ and T factors. The estimated .49 minimum
weight follows by summing the lower type frequencies on a halfspace.

The precise publication count is I(2T+1)w^2, replacing the older
2ITw^2 estimate. In fact C_0,C_T and the clear X_0,Y_T can be
omitted: only the clear Y_0,X_T matter. This reduces the count
to I(2T-1)w^2. At T=1 just the one transition suffices. Changes
are still at internal boundaries only. In each of two directions
there are w vector changes with <=2w individual uses per vector,
plus programming and restoration. End partners are ordinary and
their clear use is covered by the fixed partner data in (46.4).
Thus for T0 and also for Section 3 below the one-call bound is

    2^(h+o(n)) 2w (2 eta + 2w beta) + 2 F.                       (A)

No correctness charge along the path. Totalize every step even
on inconsistent matrices. Verify exactly on all addresses and all
five states and fall back only at the two ordinary endpoints in
the comparison proof. A polynomial number of fresh calls adds
the same factor with enlarged test size. Uniformity over public
bounds and ordinary root slots (and identity) is as in Q45-Q46.

For T0 the representative mean <=e/.98 follows by weighting
each type with its actual frequency first. Distinct column labels
differ on half the types, so a nearest choice can be wrong only
at sample error >=1/4 (including ties). Thus V has column error
<=4e/.98, retaining minimum weight >=.49-4e/.98>.45. Fitting U
gives distance <=e+4e/.98<6e. For any retained pair, product
distance to truth is <=7e. The bad-row and four-term argument
works as stated: 4(.10)<.45, density >=1-.07/.98>2/3 permits
three simultaneous translates, and the column cost is >=.42.
In particular .007/.42=1/60<.017. The aligned transition is
within .088 and distinct words differ by >=.42(.45)=.189>.176.
The order P_(i-1)^(-1) B_i P_i telescopes, also for T=1.

The A5 readout assumes well-formed A5 letters even on error;
only the product's value may be arbitrary. The fixed reading is
a public function on 60 elements. The normal-closure construction
in Q47 works: prescribe the root cycle, propagate required cycles
down the commutator tree by relabeling, and use the respective
conjugate products at leaves. Any one identity leaf forces identity
at every ancestor. This is constant overhead. First-choice tests
among polynomially many candidates, counts by carry-save and
comparisons, and constantly many fitting stages take O(log n)
fan-in-two depth at fixed d. The balanced product of d-dimensional
matrices then adds O(log(T+1)); it does not multiply the two depths.
With g=min(gamma,1/2), endpoint evaluation costs poly(n) 2^floor(b/2)
per bit before packing. Q45 packing including fixed index controls
therefore costs at most

    2^o(n) (I+J) J^(1-g) = 2^(h-g b+o(n)).

This leaves every fixed saving xi<g/2. Work, space and fair-bit
budgets remain bounded poly(N) at the enlarged sizes. Use Q45's
small-prefix and padding conventions.

## 2. Simpler alignment by averaging sums

This deterministic lemma also permits larger errors. All distances
are relative. At an inner boundary suppose Y and X have the type
frequencies of Q47. Suppose U,V have the same shapes and

    dist(UV,YX) <= Delta,     min_(z!=0) wt(z V) >= mu.

For the proof only, for each row type y choose one pair of true
and fitted rows y,u(y) with smallest row discrepancy r(y) between
yX and u(y)V. Under uniform y, mean r(y)<=Delta/.98. For every
z there exists y with r(y)+r(y+z)<=2 Delta/.98. Hence some L(z)
satisfies

    dist(L(z) V,z X) <= 2 Delta/.98.

Choose any such row. If 6 Delta/.98<mu, the three rows for z,t,z+t
sum to zero: their sum times V has weight <mu. Thus L is linear.
If 2 Delta/.98<.49 it is injective by the minimum weight of X.
Write L(z)=z P, P invertible. No construction of P is needed.

Let kappa be the fraction of different columns in PV and X,
rho the fraction of different rows in U and YP. Averaging the
display over uniform z gives kappa/2<=2 Delta/.98. Moreover

    Delta >= rho (.49-kappa) + kappa (.49-rho).                 (B)

Indeed the first term counts wrong rows on correct columns; the
second counts wrong columns on correct rows. These rectangles
are disjoint. If kappa<.245 then (B) gives kappa<=Delta/.49;
the first rectangle alone gives rho<=Delta/(.49-kappa) when
kappa<.49. As soon as rho<.245,
(B) gives rho<=Delta/.49 as well. This avoids extending a map
from a dense partial domain. It also checks the T0 alignment with
Delta=.007, mu=.45.

## 3. Stronger pointwise utility: p=1/50

**Conditional implication proved here.** Keep the same whole-list
task, lengths, and ordinary independence. Set p=.020, e=.021 in
(A). The following fitting rule suffices with the same endpoint
failure bound. It is not a request for stronger utility of any
individual key. All enumerations have constant exponents.

For an observed C, take m=2^30. Enumerate ordered m-tuples of
row indices with replacement, and all d-bit row labels at those
positions. At each column take the label minimizing the sample
error on that column. These labels give V. Fit U row by row to
the observation using V. Keep the first pair with

    min_(z!=0) wt(z V) >= .40,       dist(UV,observed C) <= .022.

Use fixed defaults on failure. The number of trials is <=w^m 2^(dm),
astronomical but polynomial in n. A smaller list option is below.

**Existence on every good matrix.** Consider only in the proof
independent uniform sample indices with the true labels there.
For a fixed column and candidate d-bit label, the empirical
disagreement with that observed column estimates its full-row
disagreement against Y. This is sampling a fixed table, regardless
of how its errors arose. Over all 2^d labels the expected maximum
absolute deviation for that column is at most

    .0004 + 2^(d+1) exp(-2 m (.0004)^2) < .0005.

Indeed split at .0004, use the bounded-sum tail, and bound the
maximum by one. Average over columns; some single tuple has mean
maximum deviation <=.0005. On each column the empirical minimizer's
full disagreement is at most that of its true X label plus twice
the maximum deviation. Hence dist(YV,observed C)<=.022. It follows
dist(YV,YX)<=.043; each wrong column costs >=.49, so V has minimum
weight >=.49-.043/.49>.40. Fitting U can only help the observed
distance. This proves existence with no additional failure term.

For **any** retained pair use Section 2 with Delta=.043, mu=.40.
Then 6 Delta/.98<.264, kappa<=4 Delta/.98<.176 and
rho<=.043/(.49-.176)<.137. By (B) both kappa and rho are at most
.043/.49<.088. Use exact frames at the ends with P=I.

**Transition in two nearest fits.** Fit each observed E_i row
to a row of the form a V_i; collect the d-bit a's as a matrix H.
The target for H is Y_(i-1) B_i P_i. On a row of observation
error x the target label costs <=x+kappa_i. Any other costs at
least .49-x-kappa_i by comparison on the true X_i. Thus a wrong
row needs x>=.245-kappa_i>=.157. The fraction of wrong H rows is
<=.021/.157<.134. Now fit each column of H to U_(i-1) times a
d-bit column. The target columns of P_(i-1)^(-1) B_i P_i cost
<=.134+.088=.222. All alternatives cost >=.49-.222=.268 by
comparison on Y_(i-1) P_(i-1). The second fit is unique and exact
even with ties in the first. This replaces enumeration over 2^(d^2)
matrices by two rounds with 2^d labels each. Multiply as in Q47.

**Optional smaller trial list.** Independently of all publications
use n^2 public tuples of m indices, shared over all matrices and
addresses. For each index use ceil(log2 w)+20 fair bits reduced
modulo w. This changes every single empirical target mean by at
most 2^(-20), so the expected mean maximum deviation is <.00041
by the same tail bound around the new mean. For each fixed observed
good table a tuple works with probability >=1-.00041/.0005=.18
by Markov. Conditional on the entire original arrays, tuple draws
are fresh and mutually independent. Charge at most
I J (T-1) (.82)^(n^2) more per endpoint. Regenerate the same
independent public choice in all contexts. This uses only n^2 2^(dm)
trials with no variable-time search.

## 4. Smaller deterministic list at the original rate

At e=.001 one can instead test only floor(w/d) candidates. Partition
the rows of the observed C in consecutive disjoint d-blocks, ignoring
the remainder. At least w/(4d) corresponding blocks of Y have full
rank except with negligible probability. For uniform independent
rows each block succeeds with probability

    product_(j=1)^d (1-2^(-j)) >= (1/2)(3/4)(7/8)(1-1/8)
                               = 147/512.

Use the sum of omitted powers to bound the tail product. Eventually
w/(4d) <= .26 floor(w/d), so add per inner boundary and address
w eta + exp(-2 floor(w/d) (.027)^2) to the endpoint failure bound
by the same single-event replacement and independent-block tail.
No conditioning on any errors is needed.

For each block use its observed rows as a preliminary V. Fit U
rowwise, then V columnwise, then U rowwise again. Test Q47's
original .45 and 6e thresholds on the final pair. To see existence,
one full-rank block has sum of its row errors <=4d e=.20. In
the basis given by its true rows the preliminary V has at most
.20 wrong columns. The first fit misses at most
.001/(.245-.20)<.023 of rows. The next misses at most
.001/(.245-.023)<.00451 of columns, by the same nearest-fit
inequalities as in Section 3. This preserves weight >=.45, and
the true aligned rows would give observed discrepancy at most
.001+.00451<6e. The last fit can only improve it. Any passing pair
works by Section 2. No representative-type enumeration is needed.

## 5. Retain the original types even at p<1/16

**Additional composition with the parallel review.** On seeing the
[alternating-panel construction](../review-q9-q11/rectangular.md)
Sections 2-4, its stronger fixed-address rate p<1/16 and saving
xi<gamma/2 (gamma<=1) also work with utility only for the original
root types and identity. No inverse-transposes of the original
root slots need utility. This uses that note's recursive proof,
not the single-chain reader of Sections 1-4 here.

Pad T to at least 2 by identity. Make a path of length 2T-1 with
private slots B_1,I,B_2,I,...,I,B_T. Write its successive panels as

    Y_0^T, X_1, Y_1^T, X_2, ..., Y_(T-1)^T, X_T.

Its alternating products on ordinary layouts are exactly

    E_1, C_1^T, E_2, ..., C_(T-1)^T, E_T.

Issue each even edge in the original C order and transpose the
observations by wiring. Thus an identity edge of the finite
relation uses precisely the ordinary I distribution (reversing
the roles of its independent panels), and the ordered endpoint
product remains B_1 ... B_T. Apply the cited recursive sampling
and majority to this longer path, sharing the two outside panels
over rows as there. Fixed-end error bounds on the transposed
edge just interchange the two conditional directions. Its outer
values cost J-entry column tables, so the clear evaluation cap
1/2 from Section 1 need not be paid. The extra identity positions
need not be part of any Q35 path theorem.

For comparison a move at i first changes all X_i occurrences at
the cut following B_i, as in Q46: the E_i programs go A -> Ag
and the C_i programs I -> g. Restore ordinary public columns
after each vector everywhere it occurs. Then change all Y_i
occurrences at the next cut: C_i and E_(i+1) both go g -> I.
Crucially use the C publisher order even on the intermediate g,
then transpose its bits. No type at a partially changed link
needs utility. No two copies of a single cut are adjacent; the
neighboring cut is handled only after the first cut is ordinary.
Therefore every individual comparison has an ordinary fixed
partner, and a copied link entry is changed at most twice.

With R=2n^2+1 and K<=3*6^ceil(log2(2T-1)) edge occurrences per
package as in the parallel proof, the graph is connected, so the
two sets of changed panel occurrences **combined** have size at
most K+1. For the vector task replace (A) by the bound

    2^(h+o(n)) R [2 w (K+1) eta + 2 w^2 K beta]
        + 2 I J exp(-Omega(n^2)).

Here w is that proof's sufficiently large constant. Its depth
and prepadding price formulas just use 2T-1 instead of T.
Only the wiring transposes the link; the publisher argument
order never changes. The optional one-component
task in that note still works as a separate task: at the first
cut use the component affected by g and at the second the one
affected by g^(-T), with the unchanged component data stipulated
there. The right comparison on C uses A=I.

**Scope.** The calculations do not prove the missing issued-program
comparison or require utility under programmed columns. The
statements here are pointwise in j and do not audit the separate
average-address extension.
