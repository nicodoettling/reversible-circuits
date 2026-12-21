# Q194. Pay for a short label, then scan fewer coordinates

21 December, 146675c with direct drafts. [Contract](plan.md),
[Q185](sparse-routes.md), [Q110](sorted-mixture.md),
[Q134](component-probes.md), [Q186](uniform-word.md).
**Author transfer. It is not known how to get all the supplies
on arbitrary short inputs.** This is a trade between costs,
not a blanket improvement of every square-root scan.

## 1. Interface and conclusion

Use comparison B for any fixed polynomial size bound on
positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost letter acts first). Write N=2^n, P the endpoint.
Take rational 0<gamma<=1/4, 0<alpha<=gamma/16, and put

    k=floor(gamma n), h=floor(alpha n/2^18),
    delta=alpha/8192, D0=N^delta, m=n-2.

All claims hold eventually. Fix k independent linear output
bits L(y) and complete them to invertible coordinates
(L(y),Z(y)). The following data are produced jointly by a
common bounded poly(N) procedure with comparable complete
descriptions as in Q185, or just by the common table.

* Lists of <=2^h maps of each kind: C_i:x -> k bits,
  F_a:x -> n bits and G_b:y -> n bits. Off at most
  N^(1-alpha/50) inputs x, for y=P(x) there are indices with

      C_i(x)=L(y),    F_a(x)=y,    G_b(y)=x.

  There is no requirement of agreement between these maps
  elsewhere, no injectivity and no supplied index choices.
* Use the exact conditional triple bit readers of Q185,
  on every affine injection of the context, with prices

      C_i: N^((1-gamma)/2-3 alpha),
      F_a,G_b: N^((1+gamma)/2-2 alpha).

  For F_a only, also allow precomposition with any supplied
  n-wire word of length <=N^((1+gamma)/2-5 alpha/2)
  before applying the map (after the affine injection),
  at the same stated price. If a bit is an output of a
  word of length <=N^((1+gamma)/2-3 alpha), precomposition
  and Q134 suffice: concatenate before probing. The same
  works with a poly(n)-size collection of such leaves and
  O(log n) Boolean depth above them. This is **not** an
  automatic closure property of a general affine reader.
* As in Q185, a possibly much more expensive map V of bit
  price <=N^(1-alpha) agreeing with P off <=N^(1-alpha/50)
  inputs. It is used only after assembling actual candidate
  permutations. There is no precomposition requirement on V.

**Conclusion given the supplies.** A bounded poly(N)
compiler with comparison B, exact on all inputs and tapes,
on the same n wires with eventual common length
2^floor((1-alpha/2^24)n). The whole printed word is compared
given both input spellings even at unequal lengths, against
nonuniform poly(N) tests and for poly(N) fresh calls, with
negligible gap in N, provided the supplies have this
comparison. There is no additional security premise.

For example with gamma=1/8 and alpha=1/512 the full readers
may cost N^(0.55859375), above the old square-root boundary.
Only the first k output bits are needed at lower price,
N^(0.431640625), in one direction. Exchanging P and its
inverse exchanges directions, reversing the printed word.
The small positive saving is intentional. The interfaces can
be mixed with other transfers; this lemma does not replace
all their hypotheses.

## 2. Two sparse routes in one word

For each index triple perform independent trials. Choose
an independent uniform invertible affine source chart A
and independent uniform invertible affine charts B on k
bits and E on n-k bits. Write

    A(x)=(c,X_1,...,X_m),    Y_1..Y_k = B(L(y)),
    (d,Y_(k+1),...,Y_m) = E(Z(y)).

Here c,d are two-bit tags. This defines an invertible output
chart. Try all 16 tag pairs in every trial. Independently
use two affine binary hash maps with zero as acceptance:
one on x, one on (x,y). Each uses w independent rows and
offsets, so accepts with probability q=2^(-w), independently
on distinct addresses for any two of them. Take

    w=ceil(delta n)+ceil(log2(1024(n+1))).

Use the same pair hash through **both** views of the second
route. The first hash need not know y. All choices of
charts are made after fixing the supplies.

Apply A and keep tag c on intended paths. The operations
below act within tag c and one extra fixed tag by a double
swap on the switch bit and the two tag bits. The extra tag
makes the local action even. All other bits are its context.
At every step XOR the indicated difference bits over the
passing candidates with the specified tags and context,
as in Q185; these are actual reversible switches with no
assumption about other records.

**First route U.** For j=1 through k, the context is the
already written label prefix of length j-1 and the unchanged
X suffix after j. Scan x' with tag c whose chart suffix and
B(C_i(x')) prefix match those bits, passing the first hash.
Use the difference of X'_j and bit j of B(C_i(x')). The
whole word U is a permutation in source coordinates, not
including A. It leaves tag and X_(k+1)..X_m alone.

**Second route.** For j=k+1 through m the context is
(Y before j, X after j). In the first floor((m-k)/2)
of these positions use forward records

    x', y'=F_a(x'),  with A(x') of tag c,
    U(A(x')) having ordinary prefix Y_1..Y_k,
    y' having tag d and output prefix Y before j,
    X' matching the suffix after j.

In the rest use backward records

    x'=G_b(y'), y',  with the same original tags c,d,
    y' matching the output prefix Y before j,
    X' matching the suffix after j.

In either case require the pair hash and use the difference
X'_j + Y'_j in F_2. The backward view does **not** test U.
For an intended mutual edge isolated at every switch which
passes both hashes, the first route writes its correct label
and the second finishes its output. Translate the tag c to
d and undo the output chart.

### Cost and why the direction matters

In U, enumerate the j unknown bits of X' through j. XOR
the observed j-1 label bits into a fixed j-1 of them, a
permutation of the choices for each context and an affine
injection in the context per choice. Thus

    |U| <= poly(n) 2^k N^((1-gamma)/2-3 alpha)
         <= N^((1+gamma)/2-5 alpha/2)

eventually, including enough slack for A^(-1).

In a later forward layer enumerate only j-k bits:
put the observed k label bits of Y in the first k
positions of a *post-U* address, the observed X suffix
in its last m-j positions, and try every completion of
positions k+1 through j. XOR the observed j-k-1 remaining
prefix bits into distinct completion bits, for injectivity.
Apply U^(-1) then A^(-1) to obtain the proposed x'. This
enumerates precisely the required source addresses before
testing F_a. The extra condition on U(A(x')) is automatic.
The bits of x' itself for the hash and differences are
also available by Q134. No non-affine substitution was
silently made in a bare affine reader.

In a backward layer simply enumerate m-j+1 output bits,
using the X suffix to make the substitution injective
as before. Evaluate G_b on the resulting original y'.
Only original X bits in positions >k are needed for
suffix comparisons and differences. The tags and hash
use G_b(y') directly. Thus neither U after a nonpermutation
nor a test on the unknown inverse of a true edge is needed.

Both enumeration lengths are <=2^ceil((m-k)/2). With the
five-state Boolean operations and XOR of the common
double swaps as in Q185, the actual length per trial word
is at most

    |U| + poly(n) 2^ceil((m-k)/2) N^((1+gamma)/2-2 alpha)
       <= N^(1-alpha).                                         (194.1)

This charges the U inverse again inside *every* forward
candidate. The gain comes from using the label to avoid
guessing k already overwritten input bits.

## 3. Collisions, without conditioning on a successful first route

Discard from the guarantee the true edges whose label
lies in a fiber larger than D0 N/2^k under any C_i or
any L composed with F_a. There are at most
2^(h+1) N/D0 such edges: each map has <2^k/D0 heavy
labels and L(P(x)) is balanced on all labels. Also set
aside true edges whose output y has more than 2^floor(n/4)
preimages under any F_a, or whose input x has more than
that many under any G_b. Their count is at most
2^(h+1) N/2^floor(n/4). These sets are only for analysis.

Fix a remaining true edge and witnessing indices. Its actual
tags occur among the trials; do not condition on specific
tag values. For distinct points under a random invertible
affine chart, agreement on t specified coordinates has
probability <=2^(-t), since a nonzero difference maps to
a uniform nonzero difference. Ignore tag filters for upper
bounds.

* In layer j<=k, different labels collide with probability
  <=2^(-(m-j)) 2^(-(j-1)) by independence of A,B. There
  are <N competitors. Equal labels leave only the first
  factor but there are <=D0 N/2^k such records. Thus
  the expected count before thinning is <=8+4 D0.
* In a later forward layer, drop the U test entirely
  when bounding competitors. This is critical: U depends
  on the charts and the first hash. Different labels
  cannot collide. For distinct outputs of the same label,
  distinct source points have collision probability
  <=2^(-(m-j)) 2^(-(j-k-1)) by A,E. There are at most
  D0 N/2^k of them, for expectation <=8 D0. At an
  identical output use just the first factor and the
  full-fiber bound. Since m-j >=floor((m-k)/2), this
  adds o(1) even at gamma=1/4.
* In a backward layer, there are at most N/2^k output
  points of that label. For a distinct input the same
  two factors give expectation <=8. At an identical
  input use the second factor and the G_b fiber bound;
  j-k-1>=floor((m-k)/2) there. This again adds o(1).

Condition only on the two hashes admitting the fixed true
edge. This has probability q^2 and leaves the charts
unchanged. All first-stage competitors are different x'
and all second-stage competitors are different pairs.
After dropping the U condition the expected number
passing on any layer is bounded by 16 D0 q eventually.
A union bound gives simultaneous isolation with conditional
probability >=1/2. There was no conditioning on success
of U when bounding the second route. Each full trial
therefore covers the target with probability >=q^2/2.

Use ceil(8n^2/q^2) independent trials per index triple.
A union bound over N points gives negligible failure
in N. Chart bases use the capped trials of Q185; across
polynomially many draws exhaustion is negligible as well.
The total list count is

    R <= 16 2^(3h) ceil(8n^2/q^2) <= N^(alpha/1000)

eventually since 3/2^18 + 2/8192 < 1/1000.

## 4. Finish on the original addresses

As in Q185 choose the first actual word agreeing with V(x)
and default to the first. On the good event the number of
errors is bounded by

    2 N^(1-alpha/50) + 2^(h+1) N/D0 + 2^(h+1) N/2^floor(n/4)
       <= N^(1-alpha/16384)

eventually. The general final error bound here is **worse**
than Q110 Section 1 allows. Use its proof with a smaller
final dimension; do not invoke its statement unchanged.

Keep its sorting bin parameter b=floor(alpha n/16) and
the above bound on R. The equality and first-occurrence
selector has depth <=4 log2(R+2)+O(log n) above its leaves.
As in Q185 only the literal words are conjugated; V is
available on original addresses during sorting. Consequently
the sort still has cost poly(n) N^(1-alpha/3) with the
stated reader prices. In Q110 Section 3 instead take

    k0=floor(alpha n/65536),  d0=floor(k0/100),  D=2^d0.

The Hamming error term 4e is now <=poly(n) N/2^k0.
The boundary term (R+1)D N/2^b also fits this budget,
as do R times the word, sorting and interval costs, by
(194.1) and the displayed exponents. Thus each exact
translation conjugate costs poly(n) N/2^k0. Q24 Section 2's
assembly costs poly(n)(N/D + D^28 N/2^floor(k0/2)),
which fits 2^floor((1-alpha/2^24)n) eventually. This
uses Q185's verified deterministic dependencies and
finite padding conventions; it does not depend on a
new mixing assertion.

Validate the entire endpoint and pad; on any failure use
the padded original. Every tape is correct. All trial
choices, charts, verifications and the joint use of V
are common postprocessing of the supplies and P. The
Q185 dummy-output comparison, removing the dummy only
at the two honest experiments, costs negligible failure
probability. Polynomial fresh calls telescope as there.
All loops and table computations are bounded poly(N).
The first open issue is obtaining comparable label lists
at the lower price together with the other supplies.

## 5. Check

[Script](check_prefix_routes.py), [record](prefix-routes-results.json).
From the root on 146675c plus drafts, Python 3.14.4, standard
library:

    python3 -B experiments/20261219-xio-direct/check_prefix_routes.py

Use chart coordinates directly, n,k pairs (5,1), (6,2),
(7,2), (8,3), seeds 194*n+0,1,2, both consistent data and
maps with conflicting witnesses and large fibers. Compared
148,608 individual completions in context sums to direct
scans, including 11,860 changes from undoing U and 1,958
records filtered by the label. Verified 576 permutations
on 69,120 inputs and all 152 isolated mutual occurrences.
These are checks of the routing rule, not estimates of the
asymptotic collision bounds or a full Q110 compilation.
