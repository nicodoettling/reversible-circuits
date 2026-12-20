# One XOR of three hashed cells, with a separate marked parameter

20 December 2026. **Keep, conditional reduction; author proof.**
[Checkpoint](grid-checkpoint.md), [December B](../plan.md), positive
same-wire NCT, rightmost first. Use [Q62](../grid-translation.md) and
[Q63](../grid-correction.md). No new security premise or group result.
The short publisher is a remaining construction task, not assumed
secure. The result here concerns the scalar step, not the other array
or outer requirements.

**What is linear.** The ordinary task below has no product of grid
bits, address factor, private selector, or affine augmentation. It
uses only XOR of three single-cell linear hashes, with the *same*
uniform public hash in all three positions. I choose a fixed expanded
encoding of an element and scale the Q62 parameter. This moves the
cubic computation into the public representation of **one** element.
It is not a degree-one identity on Q9's original independent coins,
nor a reduction for a mandated unexpanded bit representation. All
ordinary public data, even the correlations between different hashes,
are identical in law across source descriptions and shared across
the I rows. Section 7 also gives a simpler improvement to Q63 alone
that does not require the expanded representation.

## 1. Sufficient single task

Use the Q62 dimensions: N=2^n, n/4<=h<=n-3, b=ceil(h/2),
I=2^(h-b), J=2^b, A=2^a, a=floor(b/2), B=J/A, j=(r,c).
Use the public universal formula and [Q9](../common-affine.md)
Section 3 garbling, with E=2^o(n) bounding both its coins and output
bits per address. Pad both counts to E. Draw the ordinary public
group with Q62's parameter scaled to n0=n+E. Write w for the length
of its given unique binary representation enc. The following is
itself a fixed public unique representation, length O((w+1)^3):

    phi(g) = all squarefree monomials of degrees 0,1,2,3 in enc(g).

Use one ordinary public uniform hash rho of this length. Write
D_rho(X) for the J-bit column obtained by dotting rho with phi at
each Q62 grid cell of key X. All vector and mask additions below
are XOR. The ordinary task is

    Y = D_rho(X) + D_rho(U) + D_rho(V).                           (G1)

Draw **separate independent** public marked parameters as in Q63.
For example D' may be the original one-bit Q62 grid at parameter n
with its own group and hash; no feature lift is needed on that side.
The marked target is W+D'(T). All four keys are independent in this
one-call task. Use Q62's bounded poly(N) generation, length
J^(1-gamma) 2^o(n) for fixed gamma>0, complete-program comparison,
packed controls and public syntax. Require the following two properties
to be proved for the eventual algorithm:

* With W=Y+D'(T), the ordinary and marked publications compare with
  negligible-in-N gap beta given both parameters, all keys and W.
* With W independent uniform, the ordinary sign correlation with Y
  is >=delta at every fixed address as in (63.1), delta>=2^(-o(n))
  with an explicit bound. No marked utility is needed.

The marked reader, code and its bank depend only on its separate
parameter, W, marked key as applicable and fresh independent coins.
They do **not** use ordinary hashes, other W columns, corrections or
ordinary parameters. Public data for an ordinary call do not include
the other slots' private keys. The test can of course regenerate
contexts as explained below.

Scaling uses exactly the indexed black-box quantitative premise of
Q62 Section 1 at n0>=n. Its allowed nonuniform sizes include poly(N),
its negligible bound in 2^n0 suffices in N, and public operations
and lengths poly(n0) are 2^o(n). This is not a demand that the
publisher run in time poly(2^n0): it must run in poly(N) and meet
the displayed length at the actual J. Only bounded preprocessing
needs the group operations in this reduction. Use Q62's bounded draws
and aggregate rounding convention, adding poly(N) 2^(-2n^2).

## 2. Simultaneous raw coins and source-independent hashes

Take one public independent uniform E by w binary matrix H for the
whole array. For each row draw one master grid key K, independently
between rows. At j take as the E coins

    H enc(cell(K,j)).

Keep this one garbling for all repetitions. Write F_t(j) for output
position t of that garbling in the current row. When K is used only
via the coins, replacing the whole coin array by uniform costs at most

    J eta(n0) + (J/2) sqrt(2^E/p),                                 (G2)

where p is the ordinary order (use its lower bound for a uniform
estimate), and eta is Q62's enlarged-size black-box gap. Indeed first
use Q62's ordinary grid comparison. For a uniform cell the expected
collision probability after hashing is <=2^(-E)+1/p: distinct
encodings collide with probability 2^(-E). Subtract 2^(-E), apply
Cauchy-Schwarz and average to bound one-cell variation by
sqrt(2^E/p)/2. Conditional on H the uniform cells are independent;
sum the conditional errors and then average. The bound includes H,
and hence arbitrary public postprocessing of it. The same proof for
one or two uniform independent rows on phi gives respectively
sqrt(2/p)/2 or sqrt(4/p)/2 per uniform cell. Use the actual joint
two-row estimate, not two independent single-bit comparisons on the
same element.

Expand Q9's bits as in Q62 Section 3, **before evaluating any private
leaf**. Each of at most 128 slots per bit is

    d(j) times a formal monomial in <=3 raw coins,

where d is a fixed constant, one private bit z (including a row bit),
or one public bit of j. In particular no slot needs both a public
address bit and a private leaf: internal gates have fixed truth
tables, and each leaf uses just its own input. Complemented inputs
can be handled by the fixed universal formula. Pad with public zeros.
The monomial, including the empty one, equals

    lambda dot phi(cell(K,j)).

Compute lambda by expanding the specified product of rows of H
and reducing squares, or use the constant coordinate for 1. Crucially
lambda depends on **only H and the public formal slot**. It is
unchanged if z changes; never use z lambda as a public parameter.
Use fresh uniform paired hashes s and s+lambda, both evaluated on
the same indicated key. Their sum gives the required monomial.
This is exact even at lambda=0 or for repeated coins. Public values
are drawn once across all I rows. The formal slots, their number,
order, public selectors and all hash positions are fixed in advance.

## 3. Remove a private selector by publishing differences

For each coordinate l of r let pi flip bit l of r and leave c fixed.
Work separately for each (t,l), targeting

    G(j) = F_t(j) + F_t(pi j).

The final scalar program also prints the root strip F_t(0,c) as
charged lookups on (i,c) for all t. This is **not** free common
preprocessing or a bank supplied to a publisher. The underlying
table costs I B E bits, not I J E. The whole system of
differences and the strip is a public deterministic function of
the one garbling. Recover any F_t(r,c) by clearing the a bits in
order: include the corresponding G at the current address if the
bit is one, and add the root value. This takes at most a reads,
with each query address obtained by zeroing fixed earlier bits.

For a private slot z use two legs, both with the **same prescribed
monomial**, with separate paired hashes on each leg. The first
uses K. The second uses K if z=0 and pi K if z=1, where pi K
permutes the first exponent vector by pi. Consequently the XOR is
zero or the desired monomial difference. Every individual payload
key has the uniform law; the private choice is *only* reuse versus
permutation, not a change to any public hash. For the empty monomial
this gives zero, correctly. A public constant can be treated the
same way. For a public-address slot use K and pi K on its two legs
and enable them respectively at d(j) and d(pi j). These public
selectors depend on only one grid axis, possibly complemented.
Use the switch in Section 4 for each hash of an enabled leg. Thus
there are four payload requests per formal slot, each specifying one
uniform public hash u, a key K or pi K, and an optional public switch.
Every leg and request is retained, including zeros and repeats.

## 4. A connector using only (G1)

For one difference column in one repetition let m be the number of
payload requests (m=512 with the padding above). Choose a common
independent uniform hash h0. For every request with hash u take
two triangles of ports numbered 0,1,2, each with respective hashes

    u, h0, u+h0.

Put its payload at port 0 of the first triangle. All other ports
are fillers. Use one fresh row-specific grid key V shared at all
three ports of a triangle. Its three hash contributions sum to zero.
Give every port a pair partner with identical hash and share a
fresh row-specific pair key U at the two ends:

* Pair the two copies of port 0, and likewise port 2, within the
  request.
* Pair port 1 in the second triangle to port 1 in the first triangle
  of the next request, cyclically.

This is connected. Each port issues (G1) with its own hash on all
three keys. At a filler the first key X is a fresh independent
**array-wide** key, common across I rows for that port, redrawn for
every filler, difference position and repetition. At each address
XOR the active fillers' payloads into a correction Z(j). Print its
one shared J-bit table. It depends only on source-independent data.
It is important that this table is charged once, not once per row.

**Public switch.** If the payload is enabled only on a public
one-axis set, replace its port by two calls with the same hash and
triangle key. The 1-call has the requested X, the 0-call has another
fresh array-wide filler X. Select the corresponding call in the
reader, counting the 0-call in Z when active. At the pair edge with
this port use a doubled grid along the selector axis: keep the
ordinary U at the nonswitched partner and draw a fresh second vector
on the switched axis, retaining the opposite vector. Give the
active call the ordinary entries and the inactive call the extra
entries at each axis index. Equivalently splice the two independent
vectors by the fixed selector and use the complementary splice for
the other call. Each resulting key has the ordinary law. There is
only one switched endpoint per such edge. This accounts also for
constant selectors if used. No test of a private bit selects a
public branch.

At each j there are exactly P=6m active calls and at most 7m total
calls per difference position. The active calls' ideal XOR is
G(j)+Z(j) on every tape by cancellation. Use its XOR with Z(j) as
the corrected reading. In each call X,U,V are independent ordinary
keys, independent of its own uniform hash. In particular fillers
need no special publisher branch. The whole public hash law uses
H, the formal slot list and independent fair bits only.

## 5. Whole-publication comparison

Use one ordinary group and H, independent row masters, and for each
difference position and repetition fresh connector coins as above.
Give every actual call position its own independent uniform W and
independent separate marked public parameter, shared across the I
rows. Take fresh publisher coins. Include the root strip, Z tables
and all public data in the comparison.

Change one row. First program each W by Y+D'(T) with a fresh T,
regenerating every row seeing that W. This costs the Q62 marked
grid bound e' per position. Then switch all its calls at beta each.
Here are the context checks for an individual switch:

* Given its public ordinary hash, sample H unconditionally. For a
  paired member set its mate by the known lambda. A port at h0
  fixes h0; at u+h0 sample h0 uniformly and set u by the sum;
  at u sample h0 independently. Sample all other pairs freely.
  Complete every occurrence across all I rows. This works also
  if some hash values happen to coincide. The supplied marked
  parameter is independent and used at only this position.
* A supplied master occurrence fixes K by the known permutation or
  identity in Section 3 for this source. A supplied filler X fixes
  that filler for every row and for Z. The supplied V fixes its
  triangle. A supplied pair key fixes the ordinary or spliced
  entries seen by that particular call; sample the unused entries
  independently and complete both vectors. The three key families
  are independent. This is completion of **given** challenge data
  by public indexing and fresh samples, with no inference from
  hash values. Generate the strip, all other programmed W's, calls
  and corrections using these choices and the two given sources.

After all switches no row-specific connector key remains except via
the Y values. Replace the pair streams by uniform, including the
extra cells in a doubled grid. Replace each triangle by a uniform
even triple: the first two hashes u,h0 are jointly independent
uniform, the third is their XOR. Apply the two-row extraction in
Section 2 after the ordinary grid comparison. These replacements
are for one independent key at a time; the public hashes can be
correlated across other occurrences. The extraction bound averages
over their indicated marginal, with all public context retained.

At each j an inactive call at a switched port has its own unused
uniform extra pair bit, so is independently uniform even given the
active calls. On active ports the triangle spaces supply all pair
differences inside each triangle, and the pair edges supply the
remaining links. In a connected graph these span all even vectors:
sum differences along a path to any chosen root. Uniform independent
inputs give the uniform law on this image. Thus the active Y values
are uniform subject only to XOR G(j)+Z(j), independently across
addresses conditional on the target and public data. Neither sharing
of the masters nor the use of fillers affects this statement.

Now the selected-row tables can be generated from its one garbling
and source-free masks. Other rows retain their fixed sources and
are regenerated with the common programmed W's. Use (G2) **once** for
that row, including its strip and all differences and repetitions.
The Q9 independent-coin simulator then applies jointly for every j.
Equivalent sources give the same entire law at this point. Reverse
the steps on the other side. No endpoint verification or correctness
conditioning is included in these hybrids.

## 6. Weak readings, losses and packing

For the separate marked law write

    f_j(y) = E (-1)^(marked(y+D'(T);T)_j + y_j),    m_j=E_y f_j(y)

for uniform y in the second expectation. Average over fresh marked
parameters, bank coins, T and publisher coins. As in Q63 Section 2,
program the ordinary reading by D'(T), switch and then replace one
ordinary D stream by uniform in the target. For a common upper bound e
on each grid replacement below this gives

    m_j >= delta - 2(e' + beta + e) - negligible >= delta/2.

Crucially f_j is independent of every ordinary parameter, even h0.
No assertion of conditional utility at a fixed ordinary key is made.

For accuracy take a single row error event, evaluating the whole row
against the source. It is a bounded poly(N) test of the actual
readings. Discard other rows. Apply the programming, switches and
connector replacements of Section 5, but keep the one fixed master
garbling. Only now, **for accuracy alone**, replace the D column of
one always-active filler per difference position and repetition by
uniform, including its occurrence in Z. For instance use port 1 of
the second triangle of the first request. Its key is no longer
needed. This is possible because there is no other row in this test
and no separate key-dependent code in the marked branch. The filler
column can be supplied directly to the split and correction. Never
make this replacement on the shared complete description.

Consequently Z is uniform and fresh at each such position. Conditional
on the master garbling and ordinary hashes, all Y columns, including
the inactive entries, are now independent uniform strings: the
one prescribed sum at each address is itself uniform. Do not
condition on Z. Each marked call has its own independent parameters
and coins. At fixed j the sign of correctness of the corrected XOR
is the product of the P active correctness signs. This remains true
for address-dependent active sets; the independence is of *whole*
Y columns. Its conditional expectation is m_j^P>=(delta/2)^P.

Take alpha=(delta/2)^P, and the next odd L>=8 n^2/alpha^2.
This is 2^o(n). Repetitions are independent in this last law given
the common garbling and ordinary group and H. Majority for each
difference bit before reconstructing F and decoding has error
<=exp(-4n^2) by the bounded independent signs inequality. Charge a
union over a E J before transferring the single row event back.
This is why the marked side must not use a bank depending on a
shared ordinary parameter, even when both branches have that
parameter available to a comparison test.

For explicit bookkeeping one can use

    e = 2J eta(n0) + 2J/sqrt(p),
    e0 = J eta(n0) + (J/2) sqrt(2^E/p),
    R = a E L,        C = R [7m(e'+beta) + 5m e].

Here e' is (62.1) for the separate marked generator. Use lower
bounds on orders, and include Q62's bounded-tape loss throughout.
There are <=7m actual calls, 3m pair keys (some doubled) and 2m
triangle keys per repetition of a difference position. The
pre-verification comparison is <=2 I (C+e0). Each actual failure
probability is <=I(C+R e+a E J exp(-4n^2)). Add both failure
probabilities and poly(N) 2^(-2n^2) for the checked compiler.
All losses are negligible in N at the stated enlarged sizes.
For multiple fresh releases pay their polynomial multiplicity at
the corresponding enlarged test sizes.

Use [Q45 Section 4](../row-transfer.md) as in Q62. Every W, hash,
public selector, correction and auxiliary column is common across
the I rows, even with the two paired hashes and their correlations.
There are 2^o(n) bits per j of these data. Each packed position
costs 2^o(n)(I+J), including lookup into its selected controls.
Substituting the path addresses uses precomposed public columns or
zeroed controls. The strip uses direct lookups on (i,c) only.
Majority, XOR, the a queried differences and Q9 decoding add
bounded fan-in depth o(n), hence physical copies 2^o(n). Thus
total scalar cost before padding is

    2^o(n) [(I+J) J^(1-gamma) + I B].

Any fixed saving xi<min(gamma/2,1/4) in h works. Generation,
including all enlarged encodings, is bounded poly(N); exhaustive
verification and the original short fallback give correctness
on every tape as in Q62. If a=0 the strip is the table and there
are no differences; this is only a bounded-size case in the given
asymptotics. Empty and repeated monomials, both private bit values,
inactive public selectors and collisions of public hashes need no
rejection. The remaining array and outer bounds are unchanged.

## 7. A separate direct simplification to Q63

**Proved at the same conditional scope, independent of Sections
2-4.** In Q63 Section 3 itself, for each bit position and repetition
choose the two exposed endpoint mask keys *once for the I rows*.
Give every row those same two keys at the respective end vertices,
but keep the internal edges row-specific. Draw independently across
positions and repetitions. Publish the XOR of the two end tables by
one direct J-entry common column. Its charged price is J poly(n),
not I J; no group computation is done by the reader. Both keys
are independent of each other and of the other keys at each
individual vertex. At a supplied end challenge reuse its given
end key at every row and compute the correction from it and the
other fresh end. This is a valid complete-description context
because the comparison supplies every key at that vertex.

In the complete comparison keep both endpoints unchanged. Conditional
on them the internal-edge uniform split (63.3) is exactly as before,
even including all the other rows. In the **single-row accuracy
test only**, discard every other row, switch to marked, and replace
one endpoint column in the correction and split by uniform. Its key
is then unnecessary. The marked reader does not use this correction
or the ordinary parameter. Q63's independent uniform tables, mean
and repetition count follow without any exact short unprotected
reader and without the additional rank-one masks of Section 4.
The same common-column price fits Q62's original saving.

**Verdict.** The separation of marked parameters and the uniform
public hashes survive the reduction. The first unproved step is
the short publisher for (G1) with the two properties of Section 1.
The reduction does not give that publisher or a proof for an
immutable original encoding. No security or finite tests performed.
