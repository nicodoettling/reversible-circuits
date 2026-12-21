# Independent check of Q194 and Q195

21 December 2026 on 146675c with the direct drafts.
[Q194](../prefix-routes.md), [Q195](../split-prediction.md),
[Q186](../uniform-word.md), [Q185](../sparse-routes.md),
[Q110](../sorted-mixture.md), [Q24](../orbit-copies.md),
[Q134](../component-probes.md), [prior insertion check](q185-audit.md),
[checkpoint](two-fronts-checkpoint.md), [contract](../plan.md).

**Verdict: no blocking error found in either transfer.** Keep
the restriction on precomposition in Q195: this uses the proof
of Q194 on particular inverse words, not its black-box statement
for every short preword. Neither gives the missing predictors.
The [two-front variant](two-fronts.md) is a separate proposal.

## 1. Prefix isolation

Use the Q194 notation throughout; letters act rightmost first.
All estimates are eventual. With supplies fixed, fix a true edge
and witnesses before drawing the charts. For a map to k bits
there are fewer than 2^k/D0 heavy labels. Each accounts for
N/2^k true inputs, by surjectivity of L and bijectivity of P.
This proves the discard bound even for heavy **false**
predictions of the right label. The analogous count with
full fibers costs <=2^(h+1) N/2^floor(n/4). No conditioning
on tags or isolation is needed.

For j<=k, different labels contribute at most

    N 2^(-(m-j)) 2^(-(j-1)) = 8.

The equal-label case is not governed by the second factor.
Its bound is

    D0 (N/2^k) 2^(-(m-j)) = 4 D0 2^(j-k) <= 4 D0.

These are valid also at j=1 and j=k. For distinct points
the appropriate affine probability in dimension l, imposing
t equal coordinates, is (2^(l-t)-1)/(2^l-1)<=2^-t.
It is the independence of the *charts*, not of coordinates
within a chart, that gives the products.

Put s=m-k. On the forward side of the second route the
competitor domain can be expanded by ignoring U entirely.
Every retained candidate must at least have the true label
under L F_a. For different outputs of that label the Z
coordinates are different. The probability bound is now
2^(-(m-j)) 2^(-(j-k-1))=2^(-(s-1)), giving <=8 D0 after
the count. Identical outputs cost at most
2^(floor(n/4)-ceil(s/2)) by j<=k+floor(s/2). On the
backward side, count only the N/2^k possible y' of that
label. The two-factor cost gives <=8. An equal input
costs <=2^(floor(n/4)-floor(s/2)). Both single-factor
terms are o(1) even for gamma=1/4. The estimates include
the two middle layers when s is odd.

The passing event of the fixed edge consists of one
first-hash constraint and **one** pair-hash constraint,
not two independent pair tests. It has probability q^2
and leaves charts unconditioned. Competitors in the
enlarged sets do not depend on either hash. First-stage
addresses differ from x; second-stage pairs differ from
(x,y), even at a repeated endpoint. Since affine offsets
are used, the two distinct evaluations are independent
within each hash. Thus the conditional failure bound is
<=16m D0 q<1/2 eventually. Do not separately condition
on success of U. The success exponent after repetitions
is >=4n^2 in natural exponential units before the union
over true edges. There is no factor 1/16: all tag pairs
are tried. The list count has log to base N at most

    (3/2^18 + 2/8192) alpha + o(1) < alpha/1000.

## 2. Inversions and activation

Each layer has three local bits and m-1 external bits.
The first route uses 2^j completions, with j-1 distinct
missing places used to copy the prefix by XOR. Each
address is an injection for fixed completion, a bijection
of the missing strings for fixed context. Every completed
double swap fixes the tags. The second active tag must be
different from c. The first route U, as a whole, fixes
all positions >k on **every** input, not just good ones.

In the later forward layers insert the known label and
the unchanged suffix into a post-U address. The j-k-1
remaining prefix bits are XORed into j-k free positions.
This gives rank k+(j-k-1)+(m-j)=m-1. Undo U, then A.
Conversely every source meeting the U test occurs once
because U is bijective and preserves the tag and suffix.
At j=k+1 the enumeration has two entries, with an empty
copied prefix. The number of inserted inverse-address
choices over this whole half is exactly

    sum_(t=1)^floor(s/2) 2^t = 2^(floor(s/2)+1)-2.

This counts completions, **not** literal copies of U^(-1).
Each bit and each Boolean expansion charges the composed
reader anew. Backward enumeration uses m-j+1 free output
places, including at the join and at j=m. The total there
is 2^(ceil(s/2)+1)-2. Only original coordinates are needed
from G_b. A backward U test is unnecessary. The high-level
XOR is concatenation of the same conditional involution,
not a tree of depth proportional to the count.

First-route length including the additional affine inverse
is bounded by N^((1+gamma)/2-3 alpha+o(1)), inside the
specified precomposition budget. For Q194 the later price
is N^((1-gamma)/2+(1+gamma)/2-2 alpha+o(1)), plus U.
This proves (194.1). The inverse is not pulled outside
the completion sum or silently applied to a noninjective
external address.

## 3. Q195 and actual repeated leaves

The mask shift, flat incidence and orienting step of Q186
require only a table of output bits on the input points,
not a permutation of the smaller output space. Each
requested bit after an affine embedding is an actual
Q134 probe of a full original word with the linear output
change. The inverse task uses the reversed original word,
not a rectangular inverse. In the list proof the true
guessed signs are used as random variables, not conditioned
on; pairwise independent uniform mask combinations suffice.
The product of two independently indexed lists uses
<=6d+O(log n) log bits; 6/2^28<1/2^20. The union of the
three point exceptions costs <=3N 2^(-r+2d), below the
required budget. Pulling back the inverse exception uses P.

The full-table term in V has exponent n-r+400d+o(n) in
bits, with no factor 2^r multiplying that term. Even
the other term from L_plus has exponent only
(n+k)/2-r+400d+o(n). Both fit. In the cheap route the
C price has exponent (n-k)/2-3r+400d+o(n), including
the factor 2^r for slot selection. Consequently |U| and
|W| for W=A_source^(-1) U^(-1) have exponent at most

    (n+k)/2-3r+400d+o(n) < log2 L_plus.

At each later forward completion Q134 is used on the
word W followed by the inverse question chart, shift
and response, or on its appropriate prefix for a slot
or sign bit. The affine injection is **before** W. The
occurrences are paid at 2^(r+400d+o(n)) per completion
including the majorities and the two linear blocks.
Even the repeated inverse contribution over the whole
forward half is at most

    2^((n-k)/2 + r + 400d + (n+k)/2 - 3r + 400d + o(n))
      = 2^(n-2r+800d+o(n)).

The response contribution is <=2^(n-r+400d+o(n)).
Both fit (194.1). This does **not** prove the same
reader price for an arbitrary preword as long as
N^((1+gamma)/2-5 alpha/2): multiplying that larger
cap by 2^r need not fit. Section 3 correctly uses only
the actual W. The numerical examples in both files agree
with their stated exponents.

## 4. Sorting and exact assembly

Off the good sets, bound the selected error by the union
of the two ordinary exceptions and the two load terms.
In particular delta-alpha/2^18=31 alpha/2^18 exceeds
alpha/16384. With slack for constants this gives
e<=N^(1-alpha/16384). This is **not** the unmodified
Q110 hypothesis.

Take b=floor(alpha n/16), J=2^b. As in the prior insertion
check each comparison uses original slots and three
temporary bin bits, fixed before probing; V is not read
at a moved input. First-match and comparison overhead
together are <=8 log2(R+2)+O(log n). Even charging Q110's
larger depth and leaf budget, J^5 times one comparison
adds <=(.3125+.0625+.125+.008) alpha+o(1) to exponent
1-alpha. In particular |W_sort|<=poly(n) N^(1-alpha/3).
Insertion counts use original indices; counter increments
cover all eight temporary assignments. Reversing the
sort has the same length.

Take k0=floor(alpha n/65536), d0=floor(k0/100), D=2^d0.
For each fixed low direction at most e kept pairs meet
bad addresses; each displacement of one transposition
costs <=4 disagreements. Even if different actual images
overlap the total is **4e**, not 4Re. At most R+1 blocks
per bin are omitted. Interval actions use another low
bit as spare. In units of alpha the exponent savings are
at least, up to o(1),

    1/16384                        for errors,
    1/16-1/6553600-1/1000          for omitted blocks,
    1/3-1/1000                     for repeated sorting,
    1-1/1000                       for repeated routes,
    1/16-1/1000                    for repeated intervals.

Every number exceeds 1/65536. The sparse correction is
even; the resulting exact words are the required
conjugates for tau=(P W_sort^(-1))^(-1). Subset products
still cost poly(n) N/2^k0. The independent directions,
not a further commuting-space hypothesis, are the input
to D2.1's recovery. The P7, D2, D2.1 files at the path
in the plan still have the three digests in the prior
check and Q24. I checked the D2.1 recovery interface
again, not a new proof of all the earlier primitives.

Here floor(k0/2)>=50d0 and d0>=2 eventually. Hence
D^28 2^(-floor(k0/2))<=D^(-22) and the phase and final
assembly cost is poly(n) N/D. Since

    d0/n -> alpha/6553600 > alpha/2^24,

the asserted length absorbs polynomials, floors, final
sort, verification reserve and padding. Substituting
alpha=beta/4 gives the Q195 saving beta/2^26. The
verified exact fallback uses the original only at the
honest endpoints of comparison. The table, choice of
basis, public randomness and joint responses suffice
for all intermediate postprocessing. Polynomially many
hybrids for equivalent queries and fresh calls preserve
the uniform negligible gap; the finite and one-wire
exceptions of the cited conventions are unchanged.
