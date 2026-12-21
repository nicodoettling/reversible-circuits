# Moving sparse panels by independent one-bit words

Role 2 on 146675c with direct drafts. [Checkpoint](slice-assembly-checkpoint.md),
[contract](../plan.md), [Q134](../component-probes.md),
[Q109](../weak-reversible.md), [Q193](../shared-read.md),
[Q24](../orbit-copies.md). **Author assembly and algorithmic
reduction, not an unrestricted solution.** No new premise. In
particular, nothing about the previous product residual or its
distribution is used.

The reason to use the extra input copies in Section 3 is that the
program of a single switch only has to make sense on a **specified
sparse set**. It will never have to apply to the unselected part of
the graph. In contrast with [Q183](../slice-pairs.md) there is no
requirement that the different bits be supplied by a single reversible
map of pairs. In contrast with [Q185](../sparse-routes.md) we can
afford a response of length above sqrt(N) at *every* switch. The
price paid here is that the functional witness can itself be about
sqrt(N) long, not poly(n).

## 1. Precise sufficient algorithmic task

Use positive n-wire NOT/CNOT/Toffoli, distinct wires, unordered
controls, rightmost gate first. For definiteness use the following
powers of two, asymptotically:

    N=2^n, k=floor(3n/4), B=2^k, c=n-k, a=c-3,
    J=2^floor(23n/32), p=2^(-floor(n/64)),
    H=2^floor(17n/32), L=2^floor(21n/32).

Give a procedure J distinct points of the (n-r)-cube, r=3 or 4,
with one label bit per point. Promise that some n-wire word of
length <=H flips the last of r local wires by a function of the
other n-r wires realizing these labels, with no other net changes.
Seek a word W of length <=L with a specified output bit (allow
a polarity) with absolute signed correlation >=p with the labels
on these J points, evaluated with the r wires set to zero.
Blank is allowed. Accept after actual inspection, with probability
>=N^(-C), C a fixed positive integer. No restriction on values
at other inputs, including other local registers. Bounded poly(N)
time. A procedure using only these labeled points suffices.

Alternatively supply the promised shear itself as **private input**
to the procedure. Require uniform negligible-in-N comparison of the
whole accepted answer or blank for equivalent shears, with both
spellings and the labeled set given, for nonuniform poly(N) sizes,
including unequal lengths. No comparison conditioned on acceptance.
It suffices to do this on the specific calls constructed below,
including the current labeled set. These are sufficient *construction
goals*, not assumed cryptographic facts. There is no cost or gap
credit for printing the private shear. Its designated bit always
passes the functional test, since H<L.

**Implication if achieved.** For every fixed polynomial bound on
the original n-wire source, full comparison B with eventual common
length 2^floor((1-1/12800)n), bounded poly(N) generation, same
permutation everywhere on every tape and no extra wires, negligible
gap in N for the whole words with both original spellings given
and polynomially many fresh calls. In the labeled-points-only
case the conclusion is statistical. All requirements below apply
to the forward table of an arbitrary such source.

## 2. A chart for each slice separately

For each fixed prefix u of c bits let X consist of the B inputs
x=(u,d), |d|=k. Choose invertible linear output coordinates, writing

    Y(x)=A P(x)=(b_1,...,b_a, e_1,...,e_k, t_1,t_2,t_3).

Wire order in the construction is (a positions, k positions,
three tags); initially permute the wires and zero the c fixed
bits by NOTs **on this slice**, using the same actual gates on
all inputs. Make a separate word for each u. The contexts of
the k central switches are

    R_i(x)=(b, e_1,...,e_(i-1), d_(i+1),...,d_k),    1<=i<=k.

Also use R_*(x)=(b,e). At R_i the switch position and the
three tags are local, and at R_* just the tags are local.

Call any record bad if any of these k+1 contexts collides
with another record of X. A chart can be found with

    bad <= (16 k + 8) B^2/N.                                  (1)

For the i-th context there are at most B 2^i ordered distinct
pairs with equal input suffix. For such a pair the nonzero
output difference under a uniform linear chart has its first
a+i-1 bits zero with probability <=2^(-(a+i-1)). This gives
16 B^2/N. For R_* the bound is 8 B^2/N. An ordered count
pays for all bad endpoints. For a deterministic choice one
needs no field construction: choose each next row outside the
previous span by enumerating the <=N choices. Conditional on the
chosen rows, a difference already nonzero there cannot give
a longer zero prefix. For a difference annihilated so far after
s rows, the next row kills it with probability
(2^(n-1)-2^s)/(2^n-2^s). Multiply these fractions up to each
required prefix length. Minimize the conditional expected sum of
ordered counts. All denominators have polynomial bit length
and all choices are table-only, with lexicographic ties.

Discard bad records from the training panels, **not** from
any test of which completion to use in Section 3. Every
remaining record is unique against the entire X. There are
>=B/2 remaining, in particular >J eventually.

## 3. The panels and the literal functional witnesses

In chronological order prescribe the following bit flips on the
surviving records. Test points in each row are the indicated
contexts; the prescribed label is the bit by which to flip.

1. For j=1 through a write b_j into the j-th zeroed position.
   Use the other n-4 nonlocal positions, namely d together with
   b before j and zeros in the other prefix positions. Label b_j.
2. For i=1 through k use R_i and label d_i XOR e_i.
3. For each of the three tags use R_* and label the corresponding
   bit of t, without using any tag as a context bit.

The first panels are distinct by d, the others by (1).
The generator knows all the panel labels and may check the
answers. Here is why the promise on each panel, and thus also
on every J-subset, holds with an *ordinary* n-wire witness.

For a fixed context use XOR of the contributions described below.
In step 1 enumerate c missing input bits to complete d, retaining
only x with prefix u. Contribute b_j of the computed Y(x).
For step 2 there are two alternatives. Use the smaller count,
with a fixed tie.

* Forward: complete d after i by n-(k-i)=c+i missing input
  bits. Test x in X and equality on the a+i-1 displayed Y bits
  using Y(x). Contribute d_i XOR e_i on passing records.
* Backward: complete the Y prefix by k-i+4 bits. Compute
  x=P^(-1) A^(-1) Y by reversing the original word and applying
  the inverse chart first. Test x in X and equality on the
  k-i displayed d bits. Contribute d_i XOR e_i on success.

In step 3 enumerate eight completions of the Y prefix, retaining
those whose computed x is in X and contributing the indicated
tag. In all three cases use zero on rejection. Unique matching
on each surviving context proves the claimed labels. This also
defines the entire extension by a computation on **P**, not on
its spelling, even off the panel.

Here is the physical cost and a necessary rank precaution. In
each enumeration some of the context bits are already coordinates
of the completed side; the rest, say v bits, do not directly
determine that side. The number of missing coordinates is exactly
v+r. Into the first v missing coordinates of each constant
completion index XOR those v context bits. At fixed context this
permutes the list and at fixed index the n-bit argument is now
an affine injection of **all** n-r context bits. In particular
the check x in X is after this change. Enumerating just the
missing d bits in the forward case while fixing u would not
be justified by Q134.

Apply Q134 (134.1) to the supplied polynomial length words in
either direction, after the appropriate affine changes, for
the needed bits as conditional triples on the r local wires.
The remaining equality tests and XOR of two bits have depth
O(log n) over binary AND and unary NOT, so the Q109 Section 3
commutator rules cost polynomially many copies. Convert each
answer to the same conditional last-wire flip on *all* r-bit
settings: 2^(r-1) swaps, even and a constant number of triples.
Concatenation XORs their effects and restores every other bit.
One can permute the r wires for this private question; nothing
depends on their starting values. The maximum number of indices
is bounded by

    max(2^c, 8, max_i 2^min(c+i,k-i+4)) <= 2^(n/2+2),

since the two middle exponents sum to n+4. Thus the literal
witness costs <=2^(n/2+o(n))<=H. This is a use of the original
source to **generate a question**, not an invocation of an
already compared oracle. The private word is not in the output.

## 4. Fitting the true contexts

For each of the O(n) panels in each X, keep weights of total one
capped at 1/J on the surviving contexts, starting uniformly.
Use the precise capped update and rounding of Q109 Section 2,
recalled here to specify what utility is needed. A vote's sign
g is +1 on a correct label, -1 otherwise.

Round J times the current weights to a J-subset by pairing
fractional entries, moving in opposite directions to an endpoint
with the probabilities preserving their expectations. For any
set of coordinates the product of factors 1+z_i(exp(t)-1)
over that set is a supermartingale, by concavity in this move
when both entries participate and linearity otherwise. Here z_i
are the current inclusion probabilities. The exponential moment
bound and |exp(t)-1-t|<=t^2 for |t|<=1 give failure probability
<=2 exp(-p^2 J/64) for error >p/2 in the signed average of
any fixed vote, by applying it to its correct set. The natural
log count of all allowed votes, including polarity and bit, is
O((L+1) log(n+2)), whereas p^2 J=2^(22n/32+O(1)). Thus the
same draw works for every possible answer with negligible failure.
This is needed even for a deterministic but data-dependent vote.

Take ceil(16(n+1)^2 N^C) independent attempts on this set.
Choose the first success, orient its sign and require weighted
mean >=p/2, or declare failure. Update by 1-(p/8)g, normalize,
and clip to the cap by common upward rescaling of the
unsaturated entries. For a comparator v under the same cap,
the change in relative entropy from v is at most

    (p/8) E_v g + (p/8)^2 - (p/8)(p/2).

Indeed the normalization uses the actual weighted advantage.
Clipping does not increase relative entropy: the log ratio of
the clipped to the normalized weight is constant on unsaturated
coordinates and lower on saturated ones, where the comparator
has no more mass than the clipped law. Its comparator mean is
therefore at least its clipped mean, which is nonnegative.

After D=ceil(256(n+1)/p^2) rounds fewer than J contexts are
wrong or tied for majority. Otherwise take v uniform on J such
contexts and sum the changes. The decrease exceeds log N, above
the initial relative entropy. Count ties as zero for the actual
majority. Rational updates under a common denominator gain O(n)
bits per round: to clip, freeze the selected entries at 1/J
and normalize the integer numerators of the rest to the remaining
mass. Rounding retains the denominator for the inclusion
probabilities. Cap sampling of each rational coin at n^2
attempts using the next power of two range; exhaustion is
negligible over polynomially many uses.

To print a conditional flip use Q134 on each answer at the
affine injection appending r zero bits to the context. Apply
the physical majority construction of [Q193 Section 3](../shared-read.md)
or [the counter proof](../discovery-resume/physical-majority.md)
above these conditional triples. Only the exact threshold part
is used, not a correlation transfer from Q193. Explicitly, the
largest prime powers <=4 ceil(log2(D+1)) give counters of
polynomial size whose joint modulus exceeds D. For each residue
a conjugated triple tests the counter shift; summing the fixed
Chinese remainder representatives and checking the threshold
intervals has depth O(log n). To realize the larger counter
alphabet borrow O(log n) more context bits, enumerating their
original settings, pinning these in the vote injections and
localizing the resulting action back to each original setting
as in the counter proof. Q134 still applies to every such
injection. This costs poly(n) copies besides the actual D votes,
not an exponent of D. The returned action can flip any one
chosen local wire on all settings, including the last three
writes with the preceding tags already set. Total per switch is

    D (L+1) 2^o(n) <= N^(22/32+o(1)).

## 5. Why incorrect off-panel behavior is free

Undo the output chart on the resulting word. For each record
good in (1) and correct at every prescribed switch, induction
on the actual operations proves its path ends at P(x). This
argument never evaluates a vote on the path of a previously
incorrect record. Per X the number of incorrect images is at most

    E=(16k+8) B^2/N + n J.

Compute the actual images of X under the provisional word.
Map the incorrect images to their desired ones, fixing the
correct ones. This partial bijection on the union of the two
incorrect sets extends to a permutation there by matching
the unused domain and range in order. If odd, add a swap on
two points outside both full sets of B images (2B+2<=N).
The sparse even rule of Q24 Section 1 costs poly(n)(E+1)
positive gates. Thus a literal W_X of length N^(23/32+o(1))
is exact on X. Its actions off X need not agree with anything.

Let T be a flip in a free input coordinate. Write T_X for
its restriction to X, fixing all else. This is a controlled
flip with k-1 other free wires and has polynomial positive
cost by the borrowed-bit rule, using NOT conjugations
for zero controls. Print

    product_X W_X T_X W_X^(-1) = P T P^(-1).

The supports P(X) are disjoint, exactly, and rightmost-first
conjugation has the indicated direction. In particular there
is **no multiplication of the W_X in sequence as proposed
partial maps**. The resulting cost for each coordinate is
<=N^(31/32+o(1)). One collection of fitted panels serves
every chosen coordinate, with the printed repetition charged.

Use Q24 Section 2's D2 and D2.1 assembly on P^(-1) with
lambda=1/64, k0=floor(n/64), d0=floor(k0/100), D0=2^d0.
There are at least d0 independent free input directions, and
the above conjugates cost <=N/2^k0 eventually. This uses
the assembly with supplied exact conjugates, **not** its
component-isomorphism sufficient condition. The cost there is

    poly(n)(N/D0 + D0^28 N / 2^floor(k0/2)),

below the length of Section 1 with room to spare. Reverse the
result to obtain P. The cited input is the deterministic Q24
assembly as recorded there, not a prior campaign security
statement. No new cryptographic dependency is used.

## 6. Comparison and what is missing

Every choice except making the private question words is a common
polynomial-time computation on the endpoint, the answers and
coins. At matched histories, Section 3 makes equivalent questions
for both input spellings, on the same panel and the same sampled
subset, including when their lengths differ. A single-switch
hybrid may produce the previous history with one spelling, use
the current comparison, then run all subsequent postprocessing
and calls with the other. Uniformity over questions is needed:
conditional on a prefix one may fix that prefix and all original
inputs as polynomial advice. No assumption on agreement of
histories *after* a switch is made. For the sample-only version
all the ordinary computed data can instead be coupled identically.
All loops, enumerations, word lengths before checking and bit
sizes have fixed polynomial bounds in N for the fixed source
bound and task constants.

Verify the full permutation, check lengths and pad with positive
identities, using the Q109 Section 4 finite conventions (the
two parities at n=1, empty n=0, canonical finite enumeration
through the public bound at startup). On any failure use the
padded source. Every tape is correct. Compare with a common dummy
for failure first; restoring fallback in the two honest laws
costs at most their negligible failure probabilities by the
preceding bounds and a union bound. Polynomially many fresh
whole words telescope, with both source descriptions given.
This compares all gates and padding, with no public advice
outside the word.

**First gap.** Construct the Section 1 procedure even for the
actual subsets reached. A perfect private answer exists at the
lower price; this does not prove a comparison for its spelling,
or supply a table-only answer at the higher price. In particular
the collision estimate (1) applies to moving the true records,
not to fitting their labels. The initial k=floor(n/4) idea
would have a classical parity scan of size B^(1/2+o(1)), but
the fixed prefix was not free in a same-wire Q134 witness.
Sections 2-3 correct both the price and the use of distinct
contexts. The assembly and the entire analysis above are
constructive implications only.
