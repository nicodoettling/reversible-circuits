# Fitting a different anticut table on each word, in one solve

21 December 2026 on 146675c with direct drafts.
[Checkpoint](path-gram-checkpoint.md), [two fibers](two-fiber.md),
[Q205](../unlabeled-pairs.md), [Q24](../orbit-copies.md).
**Constructive search with a computable sufficient test. No
all-panel guarantee.** No premise. This takes just the matching
and fixed public parameters. No tests of a private sign, target
label, endpoint table or input distribution are needed.

Use the opposite version of (F1): J disjoint pairs, unordered,
N=2^n, a promised sign of polynomial length opposite on every
pair. For a literal sign H write

    gain(H) = -sum_{pairs x,y} H(x) H(y) / J.

We need gain >=tau at length <=L. Use the vanishing-score regime
tau=o(1/n) of (F1), L large enough to hold the programs below.
For example the third parameter choice there works. A letter is
a positive distinct-wire n-wire NOT/CNOT/Toffoli or internal
no-op. Products act rightmost first. Time bounds are polynomial
in N for fixed caps; no list of all candidate words is built.

## 1. The search variables

Use a public finite path law of word length h<=L/2, in particular
the product of h uniform draws from the entire alphabet, with h
at least the original fixed polynomial bound. The algorithm also
allows nonuniform weights and bounded-width rational Markov
paths, including arcs printing fixed word fragments with bounded
total length. Let W be the printed permutation of a path w.
Choose an output wire t, and a disjoint k-bit bank of m=2^k
labels, allowing m=1. Use e.g. m the largest power of two
<=L/n^10. The heading wire t defines b_x=(-1)^W(x)_t
and the bank defines i_x in [m], both functions of w. Try any
polynomial-in-N family of choices, including all t and subsets
of coordinates. No readout table is fixed.

Take a list of path features phi(w) of dimension r polynomial
in N. Each is a rational weighted automaton on the same path
letters, i.e. a row times one letter matrix per step times a
column, with polynomial dimension and coefficient bit bounds.
For example include one, every arc indicator, and every
predicate that a given address reaches a given state at any
given layer. Include also a fixed number of products, full
length or interval computations, or an automaton for the gain
of any nominated fixed readout. Propagating the two points of
a summand costs N^2 states. Products of a fixed number of such
computations use tensor products; sums can use direct sums.
The cap is on the represented sizes, **not** on the number of
nonzero path values. Use the same variable order in a solve.

Compute C=E phi phi^T, keeping a basis modulo zero norm.
Orthogonalize in this metric, scaling by powers of two to
give I<=C<=4I for the resulting coordinates. These are exact
rational operations: solve for each residual against the
original preceding independent features. All moments here
and below use the path prior, not any hidden genuine word.

Use an mr by mr real symmetric PSD matrix X, blocks X_ij of
size r. Write

    Y_ij(w) = phi(w)^T X_ij phi(w),       D(w)=Y_11(w).

Impose

    E D = 1,           Y_ii(w)=D(w) for all i and paths w.      (G1)

Here and below paths are in the support of the prior. Maximize

    S(X) = E G(w,X),
    G(w,X) = -sum_{pairs x,y} b_x b_y Y_(i_x,i_y)(w) / J.       (G2)

This is not one sign search per label or a fit on the mean
pair graph. A feasible matrix gives a family of vector tables
with equal lengths at a given path but potentially unrelated
lengths between paths. It can put zero length on almost all
paths. It need not give the same cut, even up to complement,
on any two of the remaining paths.

The pathwise constraints are **linear and enumerable**.
For every i take the inner products of Y_ii-D with all
phi_a phi_b and set them to zero. Since the difference belongs
to that span, its squared norm is zero. This uses fourth
moments. The objective requires second moments times two
joint address transitions, including the two bank labels
and terminal polarities on the same w. All are contractions
of a fixed number of automata with the prior; they remain
computable when a prefix of arcs is fixed. Clear denominators
once per layer when summing over words. Products of polynomial
bit integers over polynomially many layers and the bit log of
the path count are polynomial in N. Ordinary rational
elimination and the basis changes have polynomial bit cost
by the minor bounds.

## 2. A finite algorithm for the Gram test

Put B=16 ceil(sqrt(n)), delta=16 B^2 tau. Eventually
delta<=1/4. The following bounded calculation outputs a
feasible rational X with S(X)>=delta whenever the optimum
is >=2 delta, or can give blank when the guarantee does
not apply. It avoids an appeal to exact semidefinite
optimization on a thin face.

Let A be the affine space (G1), and X0=I_(mr)/tr(C).
It belongs to A. For any feasible X,

    tr X<=m,      |G(w,X)|<=D(w),       |S(X)|<=1.

The first follows from tr(C X_ii)=1 and C>=I. The second
uses the PSD Gram entries Y with common diagonal. The
Frobenius norm of the objective matrix is <=4r since the
absolute coefficients over pairs sum to one on each path
and E ||phi||_2^2<=4r. If the high optimum holds, mix a
maximizer with fraction delta/4 of X0. The mixed target Z
has S(Z)>=3 delta/2 and least eigenvalue >=delta/(16r).

Start at X0 and put e=delta/(64r). At a current X in A,
test X>=e I and S(X)>=delta. If both pass return X.
Otherwise take a direction F of Frobenius norm <=1:

* If the matrix test fails, take vv^T/(v^T v) for a
  rational v with v^T (X-e I) v<0.
* Otherwise take the symmetric objective matrix divided by
  4r.

In the high case <F,Z-X>_F>=3e: in the second case the
gap is at least delta/(8r). For the first test use symmetric
elimination: a negative diagonal suffices; a zero diagonal
with nonzero off-diagonal gives a negative direction in its
two-coordinate restriction; drop a zero row or take a
positive pivot and pass to the Schur complement. Lift a
negative direction back by minimizing the pivot coordinate.
The pivots, complements and lift are ratios of minors or
solutions to the corresponding linear system, with polynomial
bit cost.

Round F symmetrically to dyadics with Frobenius error
<=e/(8m), and project this rounded matrix onto the
homogeneous parallel space of A. Add e/2 times that projection
to X. As long as ||Z-X||_F<=2m the new direction has norm
<=2 and inner product >=2e with Z-X. Squared distance drops
by at least e^2. The starting distance is <=2m, so use at
most ceil(4m^2/e^2)+2 tests. The projection is a fixed
rational matrix (remove dependent equations before forming
it). Dyadic precision, step and this matrix have fixed
polynomial bit bounds independent of the current witness v.
Consequently even on an unsuccessful run no recursive growth
of denominators is required. This proves the claimed finite
test.

## 3. Get an actual word, then balance all table entries

Use conditional means of G(w,X)-(delta/2)D(w). Its expectation
is strictly positive. At each step fix a possible arc of at
least the current conditional mean, computing all continuation
values by the same contractions. At the end D(w)>0 and

    U=Y(w)/D(w) is PSD with unit diagonal,
    -sum_{pairs x,y} b_x b_y U_(i_x,i_y) / J > delta/2.         (G3)

No sample count proportional to 1/Pr(w) enters the cost.
The division is only on this selected path. In particular
it is legitimate for a score ratio to select a very rare
path. It would not be legitimate to use an unweighted mean
of Y as the final table.

Represent U as the Gram matrix of m real unit vectors v_i in
m dimensions. For a vector g of independent fair signs put

    t_i=<v_i,g>,    z_i=clip(t_i/B,[-1,1]).

Then E t_i t_j=U_ij, |t_i|<=sqrt(m), and
Pr(|t_i|>B)<=2 exp(-B^2/2) by multiplying cosh bounds.
Clipping changes any expected product after division by
B^2 by at most 4(m+1) exp(-B^2/2). This is o(tau)
by (F1). For computation use exact rational symmetric
elimination of U with zero pivots dropped, followed by
square roots of the nonnegative pivots for a Gram factor.
Approximate by dyadic bisections to give z_i within 2^(-3n).
The multipliers are rational with polynomial bit length
and so that precision costs polynomial time.

The z_i are not generally signs. A single random sign per
bank label does **not** implement their products for repeated
labels. Instead, put a=n-2-k and draw one uniform affine
binary map R from the other n-1 bits (all except t) to a
bits, with unrestricted matrix. Interpret its output as
an integer. For each label i set c_i to the nearest integer
to 2^a (1-z_i)/2, endpoints allowed. Print, after W, the
literal operation

    flip t iff R(other bits) < c_(bank).                        (G4)

Its expected sign multiplier at a point is z_i up to
2^-a+2^(-3n). Here 2^-a=4m/N=o(tau) by (F1) and m<=L.
For two distinct other-bit values the hashes are independent
uniform by the affine constant column. For equal other-bit
values the two points of the pair must already have opposite
t, since W is a permutation. Their gain is exactly one,
at least the intended z_i^2. It follows from (G3) that
the mean gain is >=delta/(2 B^2)-o(tau) >=4 tau eventually.
The gain is <=1. Hence one trial succeeds with probability
at least tau, with actual score checked on the matching.
Repeating ceil(n^2/tau) times gives negligible exhaustion.

To print (G4), split each strict integer interval into at
most a+1 disjoint binary prefixes. Bank equality and a
prefix together impose at most k+a=n-2 affine equations
off t. Delete inconsistent terms, reduce redundant tests,
and conjugate each conditional toggle by linear elimination
and offsets on the other wires. There is a borrowed bit
for the mixed controls as in Q24 Section 1. The disjoint
terms XOR to the desired flip. The cost is O(m poly(n))
with additive, not multiplicative, h: e.g. O(n^2) for
linear elimination and O(n^3) for mixed controls per
term suffice (split the controls into halves with a
borrowed bit and use the four toggles recursively).
Thus m<=L/n^10 and h<=L/2 suffice eventually. Unused
inputs are automatically balanced by this permutation;
there is no extra register or fractional sign in the answer.

This gives a direct poly(N) algorithm on arbitrary matchings
with a literal success test. The optimum criterion is
sufficient, not a condition the algorithm is promised by
the problem. If the high case can be ensured on the
required laws, [two fibers](two-fiber.md) applies.

## 4. What the search can capture

A useful certificate for (G1)-(G2) is a real path amplitude
u, E u^2=1, and sign functions s_i(w) such that **each**
u s_i belongs to the feature span. No requirement that
u itself belong, or that the s_i be separately specified
by the search. If the u^2-weighted gain of b_x s_(i_x)
is >=2 delta, take X the outer product of the concatenated
coefficient vectors of the u s_i. This gives a feasible
rank-one solution. The actual solver allows sums of
such products and more general common-norm Gram entries.
When m=1 this reduces to maximizing a scalar ratio; the
variable table is the extra freedom. In particular one
can include direct sums of candidate automata and
reoptimize their linear combinations, without enumerating
a sign pattern across the m labels.

**Cancellation check.** Let m>=2 be a power of two, e.g.
of order n. Use the bank, one heading bit, and enough free
bits. The path consists of independent fair choices of
whether to flip the heading on each of the m bank values.
Write w_i in {+1,-1} for the resulting multipliers. Include
features 1,w_1,...,w_m. For any fixed signs g_i, form the
matching with one edge for each distinct unordered pair
of bank labels i,j, choosing the original heading signs
b_i^0,b_j^0 of its ends to satisfy

    b_i^0 b_j^0 g_i g_j = -1.

Use distinct free strings for endpoints as needed. Repeat
the entire pattern with fresh strings as desired while
space permits. An even sample size is obtained by taking
two copies. A fixed readout table after the random word
has mean gain zero, since i!=j. Even reweighting by the
square of any scalar linear combination
u=a_0+sum a_i w_i of norm one gives at most

    sum_(i<j) 2 |a_i a_j| / binom(m,2) <= 2/m

for a fixed sign table, by summing a_i^2+a_j^2. In
contrast the joint search has optimum one by taking
u=1 and s_i(w)=g_i w_i. The algorithm does not know g_i.
This is a check on the distinction between the two
objectives, not an unrestricted success proof.

**First gap.** With the uniform gate law the actual
promised sign is present, and in the space of **all**
path functions one could take the normalized indicator
of its spelling. The moment contraction requires a
polynomially represented *public span*, not the existence
of one short automaton if its coefficients were supplied.
The current features need not span that indicator. I do
not have a proof that some full-length solve reaches
2 delta on every promised matching, or even on every
two-fiber law needed in the transfer.
