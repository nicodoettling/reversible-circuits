# Q185. Route from two lists and read a large selector only at the end

21 December, 146675c with direct drafts. **Author compiler lemma,
no assumption.** [December B](plan.md), [Q109](weak-reversible.md),
[Q110](sorted-mixture.md), [Q134](component-probes.md). For use
below with full-register predictors. This separates the price
of proposing a path through a permutation from the price of
recognizing which paths to use. It does not infer a comparison
for any of the supplies.

## 1. Interface

Use n-wire positive NOT, CNOT and two-control Toffoli with
distinct wires, rightmost acts first, N=2^n, a fixed polynomial
source bound and true permutation table P. Take a fixed rational
0<alpha<=1/64, h=floor(alpha n/2^18). A **bit reader** of
price C for a Boolean function f on n bits means:

* For any r>=3 physical local wires and injective affine map
  of the n-r other bits into n bits, print a given three-cycle
  of local patterns controlled by f at that map, exactly on
  all inputs, at cost <=C. No initialized bits.
* Its supplied description is used by a **common** bounded
  poly(N) generator; all arithmetic, descriptions, gate prices
  and generation bounds are for fixed parameters. For example
  Q134 gives such a reader at price (L+1)2^o(n) from one
  output bit of an ordinary length-L permutation word.

Given are:

1. At most 2^h forward maps F_a, and at most 2^h backward
   maps G_b, each n to n bits with individual bit readers of
   price <=N^(1/2-2 alpha). They need not be injective. For
   all but <=N^(1-alpha/50) inputs x, with y=P(x), some
   a,b satisfy F_a(x)=y and G_b(y)=x. No data specifying them.
2. One map V with bit readers of price <=N^(1-alpha).
   It agrees with P off <=N^(1-alpha/50) inputs. It need not
   have cheap inverse or even be a permutation.

Then bounded poly(N) work gives a literal exact word for P
of eventual length 2^floor((1-alpha/20000)n) with negligible
probability of needing the original spelling as fallback.
For comparison require the joint supplies comparable given
both input descriptions with uniform negligible gap at every
nonuniform poly(N) size, including unequal lengths. They can
also be functions of the table alone. Use fixed bounds and
common failure handling as in Section 4. In the application,
(1) and (2) are *built together* from a collection of much
shorter words; comparing separate marginals would not suffice.

## 2. A sparse forward and backward scan

Fix a,b, writing F,G for the maps. Use independent uniform
invertible affine charts A,D on the n-bit spaces. Write each
charted label as two tag bits and m=n-2 ordinary bits. Use all
16 pairs of prescribed tags c,d, one word for each. The
intended edge (x,y) has A(x)=(c,X), D(y)=(d,Y). Use a common
mask on pairs: an independent random affine binary map on 2n
bits to w=ceil(log2(256(n+1))) bits must give zero. Its
acceptance probability q=2^(-w) is pairwise independent on
distinct pairs. Do not separately mask the two views.

Start by applying A. Keep tag c throughout the following m
layers for an intended path. In layer j=1,...,m the target wire
is position j of the ordinary bits. The other ordinary bits
are interpreted as (Y before j, X after j). Compute a switch
bit on these m-1 bits:

* If j<=floor(m/2), XOR over the pairs (x',F(x')) with the
  prescribed tags, matching these other bits and passing the
  mask, of the difference X'_j + Y'_j in F_2.
* Otherwise XOR over the pairs (G(y'),y') with the same tests
  and difference.

Conditionally flip bit j in tag c **and one other fixed tag**;
this is a double swap on three wires and does not change tags.
After the layers translate c to d and apply D^(-1). Every word
is a permutation on all inputs. There is no condition on the
other tags. If a mutual edge y=F(x), x=G(y) passes, and at
every layer there is no other passing edge of the scanned
view with its tags and common address, induction gives exactly
the path X -> Y. Neither consistency of the rest of the two
graphs nor a guarantee that every edge is isolated is needed.

**Price per layer.** In a forward layer enumerate j missing
ordinary X bits including the switched one. To preserve rank,
XOR into a fixed j-1 of them the observed Y prefix of length
j-1. Thus for each fixed completion index, x' is an affine
injection of *all m-1 context bits*. At a fixed context this
only permutes the completion list. In a backward layer use the
same rule with m-j+1 missing Y bits and the observed X suffix
of length m-j. Only one view is tested per layer. There are
<=2^ceil(m/2) completions and all tests above its supplied
output bits have binary Boolean depth O(log n): the chart,
mask and comparisons are affine or balanced conjunctions.
Using the five-cycle rules of Q109 Section 3, convert to a
common conditional double swap, then concatenate to XOR.
Including the two affine maps, each resulting word costs

    poly(n) 2^ceil(m/2) N^(1/2-2 alpha) <= N^(1-alpha).           (185.1)

In particular **V is not read** during these scans.

## 3. Why the true edges survive

Discard from the guarantee any true (x,y) with >2^floor(n/4)
preimages of y under any F, or of x under any G. Their total
count is at most 2^(h+1) N / 2^floor(n/4) because P is a
bijection. The compiler does not need to detect or delete
those edges in the words.

Fix one remaining mutual true edge for its a,b. Each trial
prints *all* tag pairs, so follow its actual tags; do not
condition the chart draws on them. At a forward layer j a
distinct competitor with both ends different collides before
masking with probability <=2^(-(m-1)): the chart differences
on the two sides are independent and uniform nonzero, and
m-j specified X bits and j-1 specified Y bits must vanish.
Ignoring tags only increases the bound. There are <N such
competitors. If the images coincide, the bound is instead
2^(-(m-j)), but there are at most 2^floor(n/4) such competitors.
The backward calculation exchanges the roles and uses j-1
for the restricted side in the latter case. Both exponents
in these one-sided bounds are >=floor(m/2). Thus in either
view the expected number of collisions per layer before
thinning is <=8+o(1).

Conditional on the true edge passing, the mask for each
competitor still has success probability q. Conditioning does
not change the charts. A union bound over layers gives failure
probability <=9mq<1/2 eventually. Therefore one trial covers
this edge with probability >=q/2. With ceil(8n^2/q) independent
trials per map pair, a union bound over the N true edges gives
negligible failure. Every nonexceptional true edge that has a
mutual witness is realized by some literal word on the list.
The list length R<=16*2^(2h)*ceil(8n^2/q) is <=N^(alpha/1000)
eventually.

## 4. Read the expensive answer after routing

Use as selector on x the first list word W_i with W_i(x)=V(x),
defaulting to the first word on no match. A dummy identity may
be added for an empty list. Exact equality and first occurrence
have depth <=4 log2(R+2)+O(log n) over binary AND and unary NOT
above the bits. The selected value differs from P in at most

    2 N^(1-alpha/50) + 2^(h+1) N / 2^floor(n/4)
       <= N^(1-alpha/100)

locations on the good event. This can be checked directly.
Do not attempt to learn the candidate index by examining the
order of a traversal.

Apply [Q110](sorted-mixture.md) Sections 2-3 with the following
explicit adaptation. In each comparison of original slots,
the W_i bits come from Q108 at eta=alpha/16 as there; alternatively
use Q134. The affine substitutions fix the slots and three
temporary bin bits, leaving injective maps of the other bits.
Thus the V bits are available directly as conditional triples
of price <=N^(1-alpha), below the same leaf charge. The
first-index selector fits depth <=alpha n/16 eventually. Only
the W_i labels participate in sorting, not V. The Q110 bound
for the price of sorting stays poly(n) N^(1-alpha/3):
with J=2^floor(alpha n/16) it charges J^5 times the comparison
price, which includes the 4^depth leaf copies. This is the
only change to Q110. No call to V at an output of a nonlinear
word is required.

In particular Q110's single-index block conjugations, sparse
even correction and [Q24 Section 2](orbit-copies.md) assembly
use genuine permutations W_i, not the candidate *functions*.
With k=floor(alpha n/128) they have the stated slack for the
common length. The only previous-campaign inputs are the
deterministic P7 insertions and D2/D2.1 operations as referenced
in Q110 and Q24. As there, verify the entire table, pad with
positive gates and on any failure use the padded original,
with the same finite conventions (including n=1). All tapes
are exact. Sample independent chart columns outside the prior
span by <=n^2 trials per column, using fallback on exhaustion.
This contributes negligible failure. All tables, loops and
verification have bounded polynomial cost in N.

Complete words up to a common dummy on failure are a common
polynomial-time function of the supplied joint data, P and
public coins. Restore the original-dependent fallback at cost
bounded by the two actual failure probabilities. This argument
also permits the supplies to miss their requirements with
negligible probability. Telescope over polynomially many fresh
calls with both inputs given. This proves Section 1 without a
premise about the distribution of any random route.

## 5. Checks and provenance

The files publisher/charts-v1.md, direct/orbits-v1.md and
direct/orbits-v2.md at the uncommitted campaign path and
1172f72 base in the plan were checked again at the P7, D2
and D2.1 SHA-256 values recorded in [Q32](fixed-subcubes.md)
and [Q24](orbit-copies.md) on 21 December. This identifies
the deterministic dependencies, not an external certification.

[Finite record](sparse-routes-results.json), from the repository
root at 146675c with direct drafts, Python 3.14.4, standard
library, deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_sparse_routes.py
```

For n=4,5,6 the checks compare direct scans in chart coordinates
with the two affine completion lists (including injection and
coverage), apply the two-tag switch and check each permutation
and every isolated mutual edge. There were 26,880 evaluations
of 720 permutations, 477 isolated and 244 nonisolated eligible
edges, and 413 forward-only occurrences. This checks the
switch logic, not the asymptotic probability estimate, the
prior assembly or any security statement.
