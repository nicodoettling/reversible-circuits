# Exact expansion of ordinary lookups for Q21

20 December 2026. **Keep, partial; author proof.** [December B](../plan.md),
not uniformity in a fiber. Positive NOT, CNOT and two-control Toffoli
on the original n wires (distinct wires, unordered controls), products
rightmost first, N=2^n, any fixed polynomial source bound. This is a
construction at [Q21](../balanced-pool.md) Section 1. No cryptographic
premise. The remaining issue is **coverage** for arbitrary sources.

The main conversion is local. Suppose a cheap ordinary computation
looks up a table of 2^b entries at the XOR of two expensive words.
Instead of substituting their bit programs 2^b times, one can pay

    poly(b+1) 2^(3b/4)

times the price of an **arbitrary one-bit question** about either
child. The table and the children can be completely nonlinear. This
bound holds for every question about the result, so it iterates down
a DAG. It is exact; it does not allocate accuracy across the printed
copies. A weaker saving works even for different two-input gates at
every address bit. Sections 3-4 give a way not to release the ordinary
description at all: use only locally indexed partitions on the known
table, without a common global choice of indices or wiring.

## 1. Cost convention

Work on the a-bit address z of Q21. A state is any known function of
z with finitely many values. Its price L>=1 bounds the literal length
for **each** requested binary predicate of that state, including all
labels. At a leaf depending on m specified linear forms of z the price
is poly(a+1) 2^m by tabulating the predicate itself, regardless of
how expensive the original computation on the m bits was. Ordinary
table values, sets of classes and predicates on them can all be
manipulated in poly(2^a) time. Below b=O(a), and only reachable child
values need be considered.

Use the Q21 five-state whole products: identity for zero and the fixed
5-cycle for one on all states, constants or one-bit A5 choices. Recall
the cost rules of [PS](../review-q9-q11/pooled-slices.md) Section 3.
For clarity, any nonidentity true element can be converted to any other
one with constantly many copies, inverses and conjugations: the normal
closure is A5 by simplicity. Use noncommuting true elements and the
commutator for AND; complement by inverting and multiplying by the
true element. Convert to one fixed double transposition before a long
XOR, concatenate, and convert back **once**. Thus XOR costs a constant
times the sum of lengths plus a constant. A fan-in two circuit of
depth O(log(b+2)) over predicate leaves costs poly(b+1) times the
largest leaf, including all unfolded copies. This includes weight
and prefix-count comparisons on b bits: compress triples of binary
summands to two by parallel full adders for O(log(b+2)) rounds, then
add the two O(log(b+2))-bit numbers even by ripple. All uses here are
at ordinary evaluation time, not unit-cost RAM gates in the output.

## 2. Two children, expensive postcomposition

Let U,V denote the two child states, of prices L_U,L_V. All formulas
below allow them to depend on overlapping sets of the original bits.
Write L=max(L_U,L_V). Let X=X(U), Y=Y(V) be arbitrary b-bit words.
For a table T, a question about its lookup is just a binary table F
of the same address, by postcomposition at generation time.

**XOR lemma (proved).** Every F(X+Y) has price

    poly(b+1) 2^(3b/4) L.                                      (1)

Here and below + on bits means XOR. First construct a fixed covering
of K-bit strings by balls of radius K/3, K a sufficiently large
absolute multiple of 3. If H is binary entropy in bits, a ball has
size at least 2^(K H(1/3))/(K+1): the term at K/3 is a mode of
Bin(K,1/3). Greedily take a translate covering at least the average
fraction of the points still uncovered. By geometric decay this takes
at most

    (K+2)(K+1) 2^((1-H(1/3)) K)

centers. Fix the first covering center for every string. We can take
K=3072, since

    1-H(1/3)+H(1/6) + log2((K+2)(K+1))/K < 3/4.

The large constant is only for transparency of the bound. Pad with
zeroes to b' a multiple of K, b<=b'<b+K, and ignore padding in F.
Take all products of these covers. **Selecting** a particular product
center c means testing the prescribed center independently on each
K-bit block of X+Y and ANDing the tests. These are fixed finite
functions followed by a balanced tree, so this costs poly(b+1)L per
center. Testing a globally first good center in an exponential list
would not give this accounting.

For c, take the multilinear polynomial over F2 of t -> F(t+c) and
drop terms of degree >b'/3. At t=X+(Y+c) with c selected this is
exact: t has weight <=b'/3. Expand its monomials in X and Y+c.
Each term X_A (Y+c)_B has |A|+|B|<=b'/3. Collect terms with
|A|<=b'/6 by A; collect the others by B. This gives at most

    2 sum_(i<=b'/6) binom(b',i) <= 2 * 2^(b' H(1/6))

products of one predicate of U and one of V. The binomial sum bound
follows by weighting with Bernoulli(1/6), since every listed set
has mass at least 2^(-b'H(1/6)). In particular a long coefficient
polynomial on one side becomes **one** predicate of that child, not
a printed sum of queries. Compute the XOR of the products, gate it
by the center test, and XOR across centers. Exactly one test fires.
The displayed strict inequality for K proves (1); padding costs
only an absolute factor. Polynomial expansion, collecting, truth
table evaluation and the cover construction are bounded 2^O(a)
work with absolute constants. For b=0 just print a constant.

**Coordinate-gate variant (proved).** For arbitrary binary functions
g_i the same conclusion for F((g_i(X_i,Y_i))_i) holds with exponent
8b/9 in place of 3b/4. The b functions and child predicates can
be different at every gate. A nonlinear binary gate over F2 is a
product of two possibly complemented bits plus a constant, by expanding
its algebraic normal form. Affine ones are XORs allowing constants and
unary predicates. Output constants can be absorbed in F.

For j product coordinates alone use threshold t=floor(7j/9).
If X has weight >t, enumerate these X values and, for each, gate
one predicate of V by the X equality. This costs <=2^(H(2/9)j)
terms, H(2/9)<7/9. Otherwise enumerate strings s of t bits. Read
the Y bits at the one positions of X in order, padded with zeroes
to length t. Test equality of this string to s and weight <=t by
prefix counts, parallel comparisons and balanced Boolean gates of
depth O(log(j+2)). For this s, the product vector is now a function
of X alone: place the first |X| bits of s at those one positions,
zero elsewhere (use the zero vector if |X|>t on this inactive
branch). The value of F on that vector is one predicate of U.
Thus this case costs <=2^(7j/9) terms and again exactly one fires
in the applicable branch. This also handles X=0 and t=0.

Use the better rule on a block of at least b/2 coordinates of one
type. Enumerate the outputs of the remaining coordinates with exact
equality guards; specialize F separately for each pattern. Even the
worse savings of 2/9 on the large block saves b/9 overall. No assumed
independence or sparsity of the actual addresses enters either proof.

## 3. No common numerical labels are needed

Represent a state by the partition of the 2^a input positions into
equal-value classes, canonically numbered by first occurrence. Even
when the ordinary computation uses spelling-dependent numerical words,
the following step can discard them. Let A,B,C be three such known
partitions, where A,B are the children. Write A(z) etc. for the class.
Use the full space of triples of binary class predicates satisfying

    p(A(z)) + q(B(z)) = r(C(z))    for every z.                  (2)

This is just a linear space on three **known** class tables. Compute
a deterministic basis by elimination. Label each C-class by its
vector of r values across the basis. Require that these vectors
separate the C-classes. For instance this is automatic if an ordinary
transition computes an XOR of arbitrary words of the two states, then
relabels the reachable words injectively: each coordinate of the XOR
is a witness to (2). The number of original address bits need not
be small. If the relabeling merges addresses, use the partition of
the address **before** the merge; any subsequent unary operation can
be absorbed in predicates. One must have that partition available,
or establish separation on the merged partition itself.

**Unlabeled transition lemma (proved).** With separation, let M be
the number of C-classes, b=ceil(log2 M). Every predicate of C has
price

    poly(b+1) 2^(3b/4) max(L_A,L_B).                            (3)

For M=1 use a constant. For M>=2 make several linear bucketings of
the basis labels, each to b+1 bits. Keep a set S of as yet unassigned
classes. Count ordered colliding pairs (i,j) with i in S, j any
different class, including classes already assigned. At each bit,
halve the remaining pair count or better with one linear functional.
A random functional does this in expectation by separation. Fix its
coefficients successively to minimize conditional expectation: a
pair with a nonzero difference on an unfixed coordinate contributes
1/2, otherwise its contribution is determined. After b+1 bits fewer
than |S|/2 pairs survive. Assign every i in S now isolated from
**all** other classes to its bucket in this bucketing and remove it.
Repeat with fresh bucketings; <=b+1 rounds suffice.

For any requested predicate, put its value at each assigned bucket
in the corresponding table, with all unassigned buckets zero. XOR
the lookups. Each input gets exactly its own assigned contribution:
none of the other occupied buckets can contain its class. Every
address bit is still an XOR of one predicate per child by (2).
Apply (1) at width b+1. This proves (3) deterministically; the price
does not depend on the dimension of (2). If C consists of all pairs
of child values, separation always holds, but tabulating the smaller
child and asking a predicate of the other is often cheaper there.

## 4. Local choices instead of globally guessing a circuit

Here is an unconditional table algorithm. It permits independent
choices of O(a) bits **per node**, without enumerating their Cartesian
product. It does not infer a source spelling. Specify a dictionary of
partitions using a fixed bounded poly(2^a) procedure on the common
table, public parameters, J and optionally coins. Allow up to 2^O(a)
entries. For example include any partitions obtainable by running a
fixed such procedure on one extra O(a)-bit local index, by trying all
indices. The dictionary need not specify any directed wiring. On a
dictionary fixed this way, run the following algorithm.

* Initialize leaf prices from specified supports, or find the
  translations fixing every class setwise by trying all 2^a shifts:
  require A(z+v)=A(z) for every z. They form a binary subspace; a
  basis of its annihilator gives m linear forms through which the
  class factors. Use the leaf price of Section 1.
* For **every** ordered triple try (2)-(3). Also if C is any function
  of the pair (A,B), try enumerating the smaller child, which costs
  a fixed constant times min(#A,#B) max(L_A,L_B): gate one predicate
  of the other child at each equality. Optionally include publicly
  indexed recipes of Section 2; verify on the actual tables that the
  recipe address determines C and form the unary table by scanning.
  Empty address slots are set to a default. Only these optional
  recipes require the numerical predicates of the address bits.
* Relax the prices by height, retaining a minimizing construction.
  For instance charge (3) by

      2^ceil(3b/4) D (b+2)^D max(L_A,L_B)

  for an absolute integer D>=2 dominating the constructions, and
  analogously for the other rules, always charging a factor >=2.
  Use the previous height's prices for the children and allow
  retention of the old price. Discard costs >2^(2a). For a>=1,
  2a rounds suffice for every tree below that cap, by the factor
  two. Prices are for **all** predicates, so replacing a child by
  a cheaper implementation is always valid, even if the request
  to it changes. This proves optimality for the charged recurrences
  by induction on height, not optimality among five-state programs.
* Accept a root determining the known H_J. More generally try any
  publicly listed bundles of roots; for a bundle permit an XOR of
  arbitrary predicates of its members. Test membership of H_J in
  the linear span of their class indicators and use deterministic
  coordinates in that span. Charge a constant times one plus the
  **sum** of member prices. There is no need to specify predicate
  tables using the O(a) bits of a local index. No search for a
  sparse linear representation over an oversized bundle is claimed.
  Compile a fitting choice, verifying length and all products, or
  return failure. Fix every ordering and tie independently of the
  spelling.

All work is bounded poly(2^a). The numbers of partitions, triples,
classes and basis vectors are bounded by fixed powers of 2^a, and
the recursive printer unfolds only a tree bounded by the charged
cost, doing poly(2^a) work per request. Use the indicated size caps
also on failures. For small widths one may simply print a full
lookup when cheaper. The asymptotic savings do not require the
large constant cover to be practical at those widths.

The same printer works on a supplied ordinary DAG by using its
state tables directly. In either version, for paths of lookup depth
d with widths b_i=O(a) and leaf supports m, the log price per root
is at most

    max_paths [m + sum_i rho_i b_i + O(sum_i log2(b_i+2))]
      + O(log(a+2)),                                               (4)

where rho_i=3/4 for XOR or (3) and 8/9 for the coordinate variant.
For (3) the width is the log class count rounded up. For the direct
smaller-child rule use log2 min(#A,#B)+O(1) as the entire local
charge. Small binary gates cost O(1) per level. One can at any node
use a leaf instead, ignoring its ancestors in the ordinary computation
if the state is already available by a cheap support lookup. Thus a
chain of adaptive lookups is permitted, and both fan-out and depth
are accounted for; (4) is not just the log size of an ordinary DAG.

For example take m<=ceil(a/2), XOR widths summing to <=5a/8 on
every path, depth o(a/log(a+2)), and a bundle of <=2^(a/128)
roots. Then the log price is <=(125/128)a+o(a). This works with
unrelated leaf tables even in different subtrees and arbitrary
nonlinear postprocessing of each address. The direct substitution
estimate m+sum b_i can reach 9a/8. One level of mixed binary gates
of width floor(17a/32) above two half-size leaves instead gives
<=35a/36+O(log(a+2)) for one root. These are lookup calculations,
not bounds on the number of source gates.

## 5. Q21 interface and limit

Use the uniform affine injection J and the parity table H_J of (21.1).
The table compiler has exactly the same entire candidate law, including
failure, on both input spellings, by coupling dictionary coins. The
ordinary computation witnessing the bound may differ everywhere:
its equality partitions only have to occur **somewhere** on the
common list, with admissible transitions and an eligible root or
bundle. For example in the first numerical regime take xi=1/128.
If for >=1/100 of J the list so qualifies with probability >=2^(-ca)
for fixed c, this gives the Q21 candidate with zero error on success.
One may use (21.4) on the public event E and obtain the roots for
the individual restricted coordinates separately: count the extra
2^u factor in the bundle, with u<=5 xi h/256. With the above numbers
even adding u to (125/128)a+o(a) fits. In this application the
success event must cover the whole requested XOR, not merely have a
good marginal probability for each summand. Q21 supplies the other
steps to the same-wire comparison conditional on that coverage.

Alternatively if using an ordinary helper produced from the given
description, the only law needed by Section 4 is that of the data
actually used: e.g. J and the list of canonically numbered partitions
and root bundles, **not** the wires, numerical state labels or internal
tables of the ordinary computation when just (2)-(3) and the direct
rule are used. A proved single-uniform-J comparison of that joint
object with gap beta passes unchanged through the bounded compiler
at polynomially enlarged test size. The test can obtain H_J from
either given spelling. Include all failure symbols and all optional
public recipe data, and do not condition on utility. This is just
postprocessing, not a proposed security premise. A comparison of
individual partitions separately would not justify this step.

**First open step.** For the unrestricted polynomial source bound,
produce the qualifying dictionary on the required fraction of
queries, or actually construct a jointly comparable helper with
the corresponding prices. A short ordinary description by itself
does not supply O(a)-bit local indices for all its intermediate
partitions from the common table, nor a bound on (4). In particular
assigning arbitrary gate numbers as indices requires the same
interpreter on both spellings. Simply feeding the actual internal
tables to the printer only proves a length statement when (4) fits;
it proves no comparison. No general solution of this last step or
of comparison B is claimed here.
