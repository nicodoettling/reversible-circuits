# Write labels from both ends, with staged prices

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](two-fronts-checkpoint.md), [audit](q194-q195-audit.md),
[Q194](../prefix-routes.md), [Q195](../split-prediction.md),
[Q186](../uniform-word.md), [Q185](../sparse-routes.md),
[Q110](../sorted-mixture.md), [contract](../plan.md).

**Conditional transfer for arbitrary short sources.** This
changes the prediction tasks. No premise or assertion that
the predictions can always be found. There is no restriction
on how often the original word uses any controls.

## 1. Parameters and examples

Use the Q195 source, word and comparison conventions. In
particular N=2^n, 0<beta<=1/128 fixed rational, alpha=beta/4,
r=floor(beta n), d=floor(r/2^28), p=2^-d, H=2^(3r). Use

    h=floor(alpha n/2^18),  delta=alpha/8192,   T0=N^(2 delta).

Choose nonnegative integers a,b, k=a+b, m=n-k, with
either m>=n/2 or m=0. Partition a and b separately into
<=8 positive chunks, with none for a zero part. Each chunk
must leave at least two other wires. Require the displayed
length budgets below to exceed H eventually. Floors, public
ties and all choices are common. Use coordinates

    input  x:   (D_1,...,D_s, K, X)       lengths (a_1,...,a_s, b, m)
    output y:   (L, E_1,...,E_t, Y)       lengths (a, b_1,...,b_t, m).

Letters D,E here denote old coordinate blocks, not gates.
Partition L into chunks L_i of lengths a_i, and K into
K_j of lengths b_j. Fix any linear output basis. Section 2
chooses the input basis by the permutation table **before**
requesting any predictors. For y=P(x) we aim to meet at the
common label (L(y),K(x)). In particular some label bits are
already present on each side.

Use Q195's *individual* Q186 question (independent uniform
affine chart and uniform binary mask on that projection's row
of 2^r records) with expected absolute uniform correlation
>=2p for each of the following tasks. The masks never have
to span a whole concatenated row. Responses must be ordinary
n-wire positive NCT words or blank with the same bounded
generation and complete-response comparison as in Q195.

Set

    B = floor((n+k)/2)-2r     if m>=n/2,
    B = n-ceil(r/2)           if m=0.

For each chunk task use the following **log2 lengths**:

    L_i P:       B - sum_(j=i)^s a_j - ceil(17(s-i+1)r/16),
    K_i P^(-1):  B - sum_(j=i)^t b_j - ceil(17(t-i+1)r/16).    (1)

If m>0 also request Y P and X P^(-1), each at log length
B. These each have only m output bits. To make the final
selector, require Q194's V, or the following explicit supply:
for each output bit not already in L or Y use the individual
one-bit-output Q186 question for that bit of P at log length
n-2r. These are b further questions of different types,
not a single task with b joint outputs. If the original
projection guarantee applies also to other choices of
output blocks, the missing bits can instead be covered by
such blocks, using only Q186 Section 5 on each. There is no
extra selector task when b=0.

**Result given these supplies.** Comparison B with Q195's
same asymptotic length 2^floor((1-beta/2^26)n), exact all
tapes and same wires for every fixed polynomial source bound.
Examples, ignoring O(1) rounding in log lengths:

* a=k, b=0, one chunk, k as in Q195. Only the m-bit X
  projection of the inverse is needed. The first log budget
  is (n-k)/2-3.0625r, versus (n-k)/2-4r there. The two
  residual budgets are unchanged. This works in particular
  at the smaller first budget of Q195.
* a=b=k/2, one chunk each, 0<k<=n/2. Both first projections
  have log budget n/2-3.0625r; both residual projections
  have log budget (n+k)/2-2r. There is no k/2 subtraction
  from the first budget. The price is a cheap projected
  task in **both** directions and the selector provision.
* m=0, a and b as equal as possible, two chunks per side
  as equal as possible. On each side only the first quarter
  of the output is asked at log budget n/2-2.625r; the
  next quarter has log budget 3n/4-1.5625r. There is no
  middle search. The other forward bits are still needed
  for selection as above. With four chunks per side the
  first eighth instead costs n/2-4.75r, still above Q186's
  log budget, and later chunks gain n/8+17r/16 each.

The later predictions are of the **original** short source
in the original chart, never of a newly built long word.

## 2. Simultaneous choice of coordinates

Define the true full state after front i on the x side by
replacing D_1,...,D_i by L_1(y),...,L_i(y), leaving every
other coordinate unchanged. On the y side replace E_1,...,E_i
by K_1(x),...,K_i(x). These mathematical tables need not be
permutations. For each of the s+t tables let n_z be its
fiber sizes over true edges. Choose the input basis so that

    sum_z n_z^2 <= 2(s+t) N                                    (2)

for every table. The choice need not know any predicted
values. When s+t=0 there is no condition.

Indeed choose a uniform nonzero field multiplier on the
input, in a public binary basis as in Q191 Section 1. Each
nonzero input difference has uniform nonzero image. For
an x-side table with u coordinates replaced, the equalities
on the u fixed output coordinates allow at most
N(2^(n-u)-1) ordered distinct true pairs. The probability
of agreement on the remaining n-u input coordinates is
<=2^(-(n-u)). For a y-side table with v replaced, count
N(2^v-1) pairs equal on the n-v unreplaced output coordinates
and bound agreement on the v input coordinates by 2^-v.
Including the N diagonal pairs gives <=2N in expectation
per table. Enumerate the N-1 options and minimize the sum
over tables. This uses full bijectivity only as indicated.
The multiplier is a binary linear change with polynomial
gate price. The basis works simultaneously for the two
ends, and its selection is independent of every supply.

## 3. Fixed candidate records and heavy cells

Apply Q186 Sections 2-4 to each chunk or residual task.
Obtain <=2^h maps per task, each predicting that block of
the original endpoint. Section 5 gives the required V from
the forward projections including the selector-only tasks;
combine their bits by the inverse output basis. As in Q195
the list size uses 3d+O(log n)<h, and the total uncovered
true inputs, including inverse-side exceptions pulled back
by P, cost at most N^(1-alpha/50) eventually, except with
negligible probability. Polynomially many selector-only
tasks still give this bound separately for V. Their price
is <=2^(n-r+400d+o(n))<=N^(1-alpha). Fix successful supplies.

For one side, fix one map index per chunk. Define its
**predicted state table** after front i by overwriting the
first i chunks of the original point with those maps'
values at the **original** point. This table is independent
of all routing choices. For that index prefix set aside
true edges whose true state after i falls in a cell with
more than T0 predicted preimages. There are <N/T0 such
cells. By (2) and Cauchy their true mass is bounded by

    sqrt(2(s+t)) N / sqrt(T0).

Union over stages on both sides and their index prefixes
costs <=O(1) 2^(8h) N^(1-delta). This still gives a saving
strictly greater than alpha/16384 since

    1/8192 - 8/2^18 = 24/2^18 > 1/16384.

Do **not** union over the random words produced by the
earlier stages. The test in Section 4 is what permits
this fixed count. The compiler need not identify the
discarded points. Fix a remaining true edge and witnessing
indices. Follow its actual tags, trying all possibilities.

## 4. One overwriting step

Let l be the current chunk length, z=(v,c) the current side
coordinates with v the l old bits and c the other n-l bits.
Write T for the already completed prefix permutation from
the original point into the current coordinates, including
the initial linear chart. Other chunks still have their old
coordinates unless explicitly overwritten. Treat the two
ends identically, using the reversed original for y.

Use two specified bits of c as a tag. Try all four values
in separate words. Apply a fresh invertible affine chart
A to v, and use an independent invertible affine chart D
on the new l-bit prediction. Leave c alone. For j from
1 to l, write the transformed new chunk using the prefix
of j-1 already written bits and the suffix of l-j old
bits as in Q194. A candidate is a completion of the old
chunk v' at the specified c. Undo A on the old chunk,
then undo T on that whole completed address, obtaining
its proposed original point. Require:

* every earlier overwritten chunk at this address agrees
  with its previously chosen predictor at that original
  point;
* the current prediction, transformed by D, agrees on
  the written prefix;
* an independent affine hash of the **original point**
  gives zero, the same test throughout this stage.

XOR the old/new bit differences of passing records by
the same double swap on the active tag and one other
fixed tag, using the switch bit as the third local wire.
The completion injections XOR the j-1 written prefix
bits into j of the missing positions (one distinct place
per bit), exactly as in Q194. The remaining context bits
are the l-j suffix and n-l-2 unpinned c bits, so rank
is n-3. Undo D on the completed chunk. These operations
give an actual permutation fixing c on every path.

Conditional on all earlier choices carrying the true edge
correctly, its original point passes every nonhash test.
At this fixed c there are only 2^l possible old chunks
and T is bijective. A competitor has a different old
chunk. For a different predicted label the probability
of the two matches is <=2^(-(l-j)) 2^(-(j-1)); hence
<=2 expected competitors. For an equal label, earlier
predictor checks imply that the original competitor
maps under the **fixed predicted state table** to the
true after-state of this stage. Thus there are <=T0 of
them even conditional on the earlier choices. This uses
the preimage bound in Section 3, not any independence
of T from the supplies. Without the earlier checks this
last inference would be unjustified.

Take q=2^(-w), w=ceil(2 delta n)+ceil(log2(1024(n+1))).
Condition on admission of the true address; each other
original address passes with probability q. All current
chart and hash coins are fresh. A union bound over l
layers gives failure <=l(2+T0)q<1/2. Hence this stage
has conditional success probability at least q/2.
This includes the first and last layers and l=1.

Perform all s and t stages on the two sides. After fixed
wire permutations their successful images have coordinates

    (L(y), K(x), X(x))    and    (L(y), K(x), Y(y)).

Call the two actual front words U and W, from x and y
respectively, including charts and reordering. When m=0
the desired trial is just W^(-1) U. In particular we need
not invoke an inverse of a map supplied by the predictor.

## 5. Residual scan if m>=n/2

For each shared k-bit label z use Q185's switches on the
m residual coordinates. The two maps inside that label are

    x0 -> predicted Y P      at U^(-1)(z,x0),
    y0 -> predicted X P^(-1) at W^(-1)(z,y0).

The notation denotes the selected residual maps from
Section 3, not an evaluation of P in the physical circuit.
Rechart the m residual bits at each end by independent
fresh affine bijections, the same pair for all labels.
Use two tag bits within these m bits, 16 tag pairs, and
one common pair mask on (z,x0,y0). The common label z
is untouched, included as straight copies among the
external address bits in **both** injections. No loop over
2^k labels is present. The precomposition in a forward
completion undoes the residual chart, then U; in a
backward completion it undoes its chart, then W. Compose
the resulting residual word J as W^(-1) J U.

There is a subtle full-fiber issue here. For fixed fronts
each map has 2^m inputs per z, but the maps and their
heavy outputs can depend on previous successes. To get
a uniform exceptional set, in **both** scans check the
earlier predictions on that side as in Section 4. That
is, all overwritten chunks of the corresponding address
must agree with their selected predictions on the
original point. A record with label z and predicted
residual y0 in the forward graph then belongs to a
fixed table of the form

    original x' -> (all predicted L, actual K, predicted Y),

and in reverse to the analogous table

    original y' -> (actual L, all predicted K, predicted X).

For the true cells at these two ends the fiber second
moment is bounded by (2), or N when no chunk was changed
on the corresponding destination side. The two tables
have <=2^(9h) choices each. Discard true edges landing
in a predicted fiber larger than 2^floor(m/4). By Cauchy
this costs <=O(1) 2^(9h) N 2^(-floor(m/4)/2), negligible
relative to the allowed error **count**. The preimage
cutoff is an analysis device, not a physical test.

For a remaining edge conditional on successful fronts,
distinct competitors on both ends contribute <=8 before
thinning per layer, as in Q185 in dimension m. Coincidence
on one end adds <=2^(floor(m/4)-floor((m-2)/2))=o(1).
The fresh common pair mask can have acceptance
q0=2^(-ceil(log2(256(n+1)))). Conditional success is
>=q0/2. In particular there is no use of random charts
on an n-bit space **after** conditioning on earlier routes.

## 6. Physical repetitions and final assembly

At stage i let M_i be the largest allowed response length
among its own side's first i tasks. These lengths are
nondecreasing by (1). For a prefix length Z_(i-1), every
earlier or current prediction on a completion has price
at most

    2^(r+400d+o(n)) (1 + Z_(i-1) + M_i).

Use Q195 Section 3 literally: concatenate the inverse
prefix, chart changes, slot shifts and the response at
each leaf before Q134. Probe the slot and hash inputs
likewise. All comparisons of earlier predictions, of
prefixes and tags and the affine bits cost only poly(n)
extra copies. There are <2^(l+1) completions in total
on an l-bit stage. Including the forward prefix itself,

    Z_i+1 <= 2^(l+17r/16) (Z_(i-1)+1+M_i)                       (3)

eventually. In fact one can replace 17/16 by 33/32 here,
since 400d/r<=400/2^28 eventually and all remaining
losses are o(n) at fixed beta. This strict slack absorbs
the constant sum over <=8 stages on unfolding (3).
The initial linear chart is polynomial, below the first
M_i. Thus each completed front has length <=2^B.
This is a repeated-inverse cost, not one inverse per
stage regardless of completions.

For m>=n/2 the residual price including the earlier checks
is at most

    2^(ceil((m-2)/2) + r + 400d + o(n)) (2^B+1)
        <= 2^(n-r+400d+o(n)).

Adding both fronts fits N^(1-alpha). For m=0 the sum of
the two front prices fits directly. These are literal
word prices on the original n wires. The H bound for
questions uses original linear blocks of P or its inverse
only, as in Q195; the prefixes are compiler postprocessing.

Try all index tuples, <=2^(18h) including both residual
choices if needed, and all tag sequences per trial.
Conditioning successively on earlier stages, one trial
covers any eligible witnessed edge with probability at
least (q/2)^(s+t) times q0/2 if m>0, with the last factor
omitted otherwise. Repeat independently at least 8n^2
divided by that lower bound, rounded up. The full union
over N points fails with negligible probability in N.
Capped chart sampling adds only negligible failure over
polynomially many choices. Since s+t<=16, the number R
of printed candidates satisfies

    log_N R <= (18/2^18 + 32/8192) alpha + o(1) < alpha/200.

This last bound is **larger** than Q194's list allowance.
Use its proof with this count. The sorting overhead above
1-alpha is at most

    alpha (5/16 + 1/16 + 2/16 + 8/200) + o(1) < 2 alpha/3

since the first-match selector still has depth
<=4 log2(R+2)+O(log n)<alpha n/16. The combined errors
including V are <=N^(1-alpha/16384) eventually by Sections
3 and 5. In Section 4 of the [audit](q194-q195-audit.md)
replace 1/1000 by 1/200 in the three repeated costs and
the omitted blocks. All the indicated savings still
exceed 1/65536. The k0,d0 assembly and hence common
length are unchanged.

As in Q195, compute from the joint supplies, common table
and public coins, with bounded loops, full verification,
padding and original fallback on failure. The two honest
failures have negligible probability. Uniform comparison
given the two descriptions even at unequal lengths follows
by Q186's single-call switches over polynomially many
responses, and then over polynomially many fresh outputs.
Small n uses the inherited feasible-length conventions.

## 7. Remaining gap

The arbitrary-source contribution is a reallocation of
prediction budgets and **which output projections** must
be supplied. It is not a production algorithm for those
projections. Even in the four-chunk example it remains
necessary to find a comparable weak reader for the first
eighth on each side, readers for the later chunks, and
the selector-only bits. No automatic comparison follows
from the fact that the original word implements all of
these functions. Neither the label tables nor an inverse
of them is given to the final circuit.
