# Join two lists of partial addresses before reading the expensive bits

20 December 2026. [Checkpoint](ports-checkpoint.md),
[December B](../plan.md), [Q109](../weak-reversible.md),
[Q110](../sorted-mixture.md). **Unconditional transfer and restricted
compiler.** It removes the square-root multiplier on a full bit reader
of price N^(1-alpha) for any fixed alpha>0, with two auxiliary lists
of cheaper *partial* predictions. Neither list has to say which entry
is right. In one version only **one** additional partial list is needed.
I do not obtain the general result from two high-price full readers alone.

## 1. Statement

Take N=2^n, any fixed polynomial bound on n-wire positive NOT/CNOT/
Toffoli words (distinct wires, rightmost acts first). Use the given
table P. Take a fixed rational 0<lambda<=1/8 and put

    b=floor(lambda n/10^6),    M=2^b,    a+c=n-b,    a,c>=1.

On the records y=P(x) use two invertible affine charts

    x -> (A,U,t),     y -> (B,V,s),
    lengths (a,c,b)       (c,a,b).

We require the following data, always built in bounded poly(N) work
with fixed parameters (including the fixed polynomial source bound).

1. On x a list of r_+ proposals for **B**, on y a list of r_- proposals
   for **A**. Each size is between 1 and M^(1/16). In each direction
   at most N/sqrt(M) addresses miss the true partial address.
2. In just one orientation a prediction of the **whole** image, also
   with at most N/sqrt(M) wrong records. Without loss write this
   orientation as forward, exchanging sides and inverting the result
   if necessary.
3. Bit prices L_+, L_-, L_* >=1 for these three kinds of data satisfy

       2^c L_+ + 2^a L_- + L_* <= N^(1-lambda).                  (1)

   As in Q109, price means printing a specified conditional triple
   on the local wires for the bit on any affine injection of the
   remaining context, with at least three local wires. Charge every
   copy. A whole-product five-state program also suffices at polynomial
   overhead, as does a permutation bit word after including Q108's
   probe cost. The predictions are fixed functions, consistent over
   the different injections. No inverse of a prediction is needed.
4. An elementary second moment check on the **true** chart (Section 2).
   In particular this is automatic after choosing one free chart when
   only the opposite projection is prescribed and the free projection
   can be computed by linear combinations of a whole prediction.

**Conclusion.** Deterministically from this data print an exact word
on the original n wires, eventual common length
2^floor((1-lambda/10^9)n), in poly(N) work. All choices use only
the data and the common table. Thus table-only inputs give identical
words. For compared data the complete-word comparison passes through
by ordinary deterministic composition; the entire input record, not
just each bit separately, must be comparable. Use the Q109 finite
conventions and verified padded fallback outside the claimed class.

**Example with one extra list.** Suppose a full inverse bit reader
costs <=N^(1-alpha) with 0<alpha<=1/4 fixed, and a list on x
predicts c=n-b-floor(alpha n/2) prescribed independent affine output
bits with price <=N^(alpha/4) per bit. Take lambda=alpha/8,
a=floor(alpha n/2). Complete the prescribed bits to any affine
output chart. Choose the input chart freely by Section 2; compute
its A bits by linear combinations of the inverse prediction. This
meets (1), including polynomial slack, with the full selection made
on y. There is no full forward reader requirement. More generally
the two partial lists can both have price N^(.5-eta) for balanced
dimensions, with an arbitrarily high fixed-saving full price. In
this case the second moment check matters for prescribed projections.

## 2. Route a slice, allowing even arbitrary wrong proposals

Fix a candidate function f(x) for B and one slice t. Its proposed
addresses at times i=0,...,c are

    (A, f(x)[1..i], U[i+1..c]).

At transition i to i+1, the common address (pile) omits position i+1,
so is (A,f(x)[1..i],U[i+2..c]). It has n-b-1 bits. The two values
of the changing bit and the b low bits are the 2M physical slots.
In reverse use a proposal for A with (B,V,s) in the same fashion.
At the end put A,B in the same order on both sides.

For the true pile counts use B(y) in place of f(x), or A(x) in
reverse. Let p index transition, slice and common address, on both
sides. With true counts h_p the required check is

    sum_p h_p^2 <= 64 (n+1) N.                                   (2)

For a fixed output chart choose an independent uniform unconditioned
binary input matrix. In a forward transition the B prefix of length i
restricts the ordered pairs to <=N^2/2^i by bijectivity. For distinct
records the input chart's A, remaining U suffix and t impose n-i-1
independent fair equalities. This gives <=2N expected nondiagonal
contributions. In reverse, the fixed output bits including s give
n-i-1 equalities and the random A prefix contributes probability
2^(-i). Add the N diagonal terms at each step. The matrix is invertible
with probability at least 1/4. Minimize

    [singular] + sum_p h_p^2 / (64 (n+1) N)

by fixing columns one at a time as in Q32: initial expectation <1,
pair events are linear and conditional invertibility is given by
basis completion. This proves the free-chart assertion. Exchange
sides for the other case.

For a proposed f compute the actual loads g_p of its piles, not
requiring (2) for g. Across all slices of f they sum to cN.
Call a pile heavy if g_p>M-2. At most O(nN/M) are heavy, and

    sum_(heavy p) h_p <= O(n N/sqrt(M))                         (3)

by Cauchy-Schwarz and (2). Every record with f(x)=B(y) is in
its true pile at every transition. Thus (3) bounds all losses of
correct candidates due to congestion, even for adaptively placed
wrong ones. Merely requiring balance of the true endpoint buckets
without the intermediate positions would not justify (3).

For this f choose a binary linear tag on x of 4b bits. On light
piles the sum of numbers of distinct pairs over all occurrences
is <=M c N. Independent uniform rows give expected tag collisions
<=c N/M^3. Fix a minimizing tag greedily by conditional expectation
of this count (linear equalities). Discard in the analysis all
light piles with any collision, losing <=c N/M^2 records of f.
There is **no printed heavy or collision predicate**.

## 3. Print each route without a per-bucket table

For each fixed f,t build an n-wire permutation W_(f,t), starting with
the input chart and translation of the b slot bits by t. Original
slice records start in slot zero in distinct buckets. At each next
boundary their intended slot is their zero-based rank by tag among
all f records of that slice in that bucket. This definition agrees
on the two sides of a boundary whenever the incident piles are good.
On a good pile all tags are distinct and the largest rank is <=M-3.

For any specified tag and specified old and new bits of the changing
position, query the parity of that event in the pile. To implement
it, enumerate the 2^(i+1) choices of U[1..i+1]. More precisely,
for each fixed string z of i+1 bits set these coordinates to

    z XOR (the i external prefix bits padded by a zero).

The other coordinates are the supplied A and U suffix and constant
t. After inverse input chart this is an affine injection of the
whole external context. On each external address it is just a
reordering of all completions. Check the actual prefix against f,
the tag, and the two pile bits. The depth above the proposal bits
is O(log n). Linear-price XOR of the conditional double swaps as
in Q109 gives each event at price poly(n) 2^c L_+. The true P
and full prediction have **not** been read. The reverse bound is
poly(n) 2^a L_-.

These event bits specify a partial matching of physical slots on a
good pile. Rank each present tag within its old and new bucket by
counting the earlier tags there (initial old slot zero on the
first transition). There are M^4 tags and four bit pairs. Work with
two fixed reserves at the end of the upper pile, never needed by
these ranks. As in [row-route Sections 4-5](row-route.md), give
each matched old slot and its new slot the same key (0,old slot);
each other nonreserve gets (1,own slot). Sort both sides by key,
then use the old sort followed by the inverse new sort. At an
insertion count earlier original keys less than the current one,
breaking ties by original slot. Each possible count selects one
fixed run of adjacent swaps, paired with a swap of the reserves.
All tests use only the external address. On bad piles use the
same formulas with first ties and total defaults; the operations
are still even permutations. Thus every record avoiding bad piles
follows its address to the end by induction. A failure elsewhere
cannot spoil a single good transition's prescribed action.

Here is a loose explicit bound for this local computation. Use the
Q109 Section 4 carry-save count at depth <=100 log2(H+2)+O(1)
for H input bits. Ranks of the tags cost at most 400b+O(log n)
depth over the events. To identify the key bits of any physical
slot, test rank equality and OR over tags and the four bit pairs;
one can use bitwise OR with a default on no hit even on bad piles.
This adds <=30b+O(log n). The key comparison and insertion counts
add <=100b+O(log n); testing a fixed count is logarithmic depth.
Even 1000b+O(log n) suffices altogether. Convert at 4^depth literal
cost and charge O(M^3) controlled double swaps per transition,
including all insertion and position cases. The whole route costs

    |W_(f,t)| <= poly(n) M^2100 2^c L_+.                        (4)

Write Z_(g,s) for the corresponding reverse route with 2^a L_-.
There is no O(N/M) table term in (4): we never corrected a route,
used a table to specify offsets, or forced unassigned slots into
a particular order. That saving is important when reusing the words.

## 4. A list of genuine permutations and final selection

Take every product, with translations T_j on the b slot bits,

    Z_(g,s)^(-1) T_j W_(f,t),     j in {0,1}^b.                 (5)

Use the matched order (A,B) after both routes. If both lists
cover a record and its two correct routes avoid bad piles, some
product maps x to y: the slots need not agree, only the bucket
addresses. The number of products is

    q=M^3 r_+ r_- <= M^(3+1/8).

By summing (3) and the collision losses over proposals, adding
the list misses and the full prediction errors, the number of
bad records is <=poly(n) N M^(-7/16) <= N M^(-3/8) eventually.
The sum in (3) already includes all slices, so there is no extra
M on this error. On the full reader's orientation select the
first product agreeing with that prediction, default first, using
inverted products if the reader is for P^(-1). On good records
the selected answer is correct even with ties.

To check the literal cost, use Q108 with eta=lambda/16 for the
word bits of (5) at either pinned input in a Q110 comparison.
The full prediction is read directly at that injection. Equality,
first hit, default and order by index use balanced tests of
depth <=40 log2(q+1)+O(log n) over the probes, including the
OR over all pairs of selected indices. From (1),(4) each comparison
costs at most

    poly(n) M^2500 N^(1-lambda+lambda/16) <= N^(1-lambda/2).

Apply the *construction* in Q110 Sections 2-3 with separate
parameters: sort bin bits 8b, k=floor(b/4), d=floor(k/100),
D=2^d. The actual sort costs <=poly(n) M^40 N^(1-lambda/2).
For each low flip the price of its exact conjugate is at most

    poly(n) [ q (M^2100 N^(1-lambda) + M^40 N^(1-lambda/2)
                  + N/M^8) + N M^(-3/8) + (q+1) D N/M^8 ]
       <= poly(n) N/2^k.

This counts the selection errors once over all kept blocks and
the omitted blocks as in Q110. In particular no restriction tying
the exponent of q to the exponent of the error bound in the
black-box statement of Q110 is being used. The Q24 Section 2
assembly then costs poly(n)(N/D + D^28 N/2^floor(k/2)), fitting
the claimed length with slack. Verify the complete word, invert
if needed, and pad. Every count and tag construction and every
printed repetition takes poly(N) work. This proves the claim.

## 5. How little is needed of the expensive reader

It suffices to read **one 4b-bit linear projection** of the whole
answer chosen after the list (5), in either orientation. For every
record and product giving a wrong image take their nonzero image
difference. For a uniform linear map to 4b bits the expected number
of these occurrences killed by the map is <=N q/M^4<=N/M^(7/8).
Fix rows greedily halving the surviving count at each step. Use
first agreement on just these bits, and add this many potential
errors. The price and all final bounds are unchanged. This version
requires comparable projection readers at the chosen map; it is
automatic from a full reader by whole-product XOR. It also permits
a table check of the actual collision count for a given projection.
There is no assumption of independence from the wrong proposals.

**Unconditional semantic example.** Fix 0<alpha<=1/4 and the
one-extra-list parameters of Section 1. The following two conditions
on the table suffice, with no programs, degrees of the actual choice
functions, or witnesses supplied.

* On x, the c prescribed output bits jointly are any pointwise
  choice among d unknown degree-floor(gamma n/d) binary vector
  polynomials, with d polynomially bounded and H_2(gamma)<alpha/4,
  0<gamma<1/2. No condition on the other output bits or the
  relationship between choices at different x is imposed here.
* On y, use [Q115](../implicit-folds.md) on the **inverse only**,
  with its polynomial equation degree bound D and coefficient degree
  changed from floor(n/16) to floor(p n) for any fixed 0<p<1/2
  with H_2(p)<1-alpha. Require its same exposure check at every
  visited cut. One simple sufficient instance has all inverse
  output bits of degree <=floor(p n): every scalar fold preserves
  this upper bound, and Y minus that folded value is an equation.

Indeed apply [Q114 Sections 2-3](../profile-folds.md) on the first
projection at **cut zero only**, hashing c-bit vectors. The
separators for absent bits are products of at most d polynomials
and have degree <=floor(gamma n); there is no exceptional set
requiring the extra separator. This gives a polynomial list at
price poly(n) N^H_2(gamma). In reverse Q115's coefficient probes
now cost poly(n) N^H_2(p); the root uses poly(n) N^(1/4) gates.
The shallow arithmetic and path selection therefore cost
N^(max(H_2(p),1/4)+o(1)) <= N^(1-alpha), and Q114's N^.99
error bound suffices. Use this inverse reader also for the free
input chart. The conclusions follow by (1)-(5). All exponents
are fixed before the input; the two procedures can be run and
coverage checked directly on the common table. For example p can
approach 1/2 by decreasing alpha and gamma. The inverse reader
need not meet the N^(.5-eta) price required for using it directly
in the middle of Q109. This is not a separation of semantic
classes: there might be other cheap readers for the same table.

## 6. What remains with two arbitrary full readers

Directly taking both partial predictions from full readers of
price L gives the completion charge

    max(2^a,2^c) L >= sqrt(N/M) L.

The M factors of (4) and (5) then erase even the apparent sqrt(M)
gain. More generally (1) needs complementary cheap information:
the product of the two allowed partial prices is at most
M N^(1-2 lambda). Merely having both high-price full readers does
not give this estimate. These are facts about the displayed
construction's accounting, not lower bounds for other compilers.
The removed step is **selecting** the right partial address inside
the completion sum. The remaining step is to supply much cheaper
unranked projections there, or avoid enumerating their preimages.
